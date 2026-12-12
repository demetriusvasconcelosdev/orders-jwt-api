# API de Pedidos com JWT

Issue expiring JWTs and isolate customer orders by authenticated owner.

## Run locally

Use Python 3.12 in a virtual environment. Run `pip install -r requirements.txt`, `python check.py` and `flask --app app run`.

Local learning service. See [check.py](check.py) for sample requests. Set JWT_SECRET to keep sessions valid between restarts.

## Project structure

The service package separates orders rules from the web entry point. Database initialization is isolated in service/database.py.

## Verification

Run `python check.py` using the dependencies in requirements.txt.
