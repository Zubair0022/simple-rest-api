# Simple REST API (Flask + SQLite)

A minimal REST API that manages users with CRUD operations. Runs locally from the terminal and stores data in SQLite.

## Endpoints
- `GET /health` . quick health check
- `POST /users` . create a user
- `GET /users` . list users
- `GET /users/<id>` . get user by id
- `DELETE /users/<id>` . delete user

## Setup
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
