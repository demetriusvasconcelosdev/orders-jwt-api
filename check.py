import os

os.environ["DATABASE"] = ":memory:"
from app import app

app.testing = True
c = app.test_client()


def login(name):
    d = dict(email=name + "@example.org", password="demo-passphrase")
    assert c.post("/register", json=d).status_code == 201
    return {"Authorization": "Bearer " + c.post("/login", json=d).json["token"]}


a, b = login("a"), login("b")
assert (
    c.post("/orders", json=dict(product="Tea", quantity=1), headers=a).status_code
    == 201
)
assert c.get("/orders/1", headers=b).status_code == 404
assert c.get("/orders/1", headers=a).status_code == 200
assert c.get("/orders").status_code == 401
