from flask import Flask, request

app = Flask(__name__)
import sqlite3, os

db = sqlite3.connect(
    os.getenv("DATABASE", "local.db"), isolation_level=None, check_same_thread=False
)
db.row_factory = sqlite3.Row

import jwt, secrets, time
from werkzeug.security import generate_password_hash, check_password_hash

secret = os.getenv("JWT_SECRET") or secrets.token_hex(32)
db.execute("create table if not exists users(email text primary key,password text)")
db.execute(
    "create table if not exists orders(id integer primary key,owner text,product text,quantity integer)"
)


@app.post("/register")
@app.post("/login")
def auth():
    d = request.get_json()
    email, password = d.get("email", ""), d.get("password", "")
    if "@" not in email or len(password) < 10:
        return {}, 400
    if request.path == "/register":
        try:
            db.execute(
                "insert into users values(?,?)",
                (email, generate_password_hash(password)),
            )
        except sqlite3.IntegrityError:
            return {}, 409
        return {}, 201
    row = db.execute("select password from users where email=?", (email,)).fetchone()
    if not row or not check_password_hash(row[0], password):
        return {}, 401
    return {
        "token": jwt.encode(
            {"sub": email, "exp": int(time.time()) + 1800}, secret, algorithm="HS256"
        )
    }


@app.route("/orders", methods=["GET", "POST"])
@app.route("/orders/<int:key>", methods=["GET", "DELETE"])
def orders(key=None):
    try:
        owner = jwt.decode(
            request.headers.get("Authorization", "").removeprefix("Bearer "),
            secret,
            algorithms=["HS256"],
        )["sub"]
    except jwt.InvalidTokenError:
        return {}, 401
    if request.method == "POST":
        d = request.get_json()
        if not d.get("product") or type(d.get("quantity")) != int or d["quantity"] < 1:
            return {}, 400
        return {
            "id": db.execute(
                "insert into orders values(null,?,?,?)",
                (owner, d["product"], d["quantity"]),
            ).lastrowid
        }, 201
    if key is None:
        return [
            dict(x) for x in db.execute("select * from orders where owner=?", (owner,))
        ]
    row = db.execute(
        "select * from orders where owner=? and id=?", (owner, key)
    ).fetchone()
    if not row:
        return {}, 404
    if request.method == "GET":
        return dict(row)
    db.execute("delete from orders where id=? and owner=?", (key, owner))
    return "", 204
