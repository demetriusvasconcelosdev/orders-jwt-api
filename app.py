import os
from flask import Flask
from service.database import connect
from service.http import install


def create_app(path=None):
    app = Flask(__name__)
    install(app, connect(path or os.getenv("DATABASE", "local.db")))
    return app


app = create_app()
