from flask import Flask, request, jsonify
import sqlite3

app = Flask(__name__)
DB = "db.sqlite3"


def get_db():
    conn = sqlite3.connect(DB)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    with get_db() as conn:
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                email TEXT NOT NULL UNIQUE
            )
            """
        )


@app.route("/health", methods=["GET"])
def health():
    return jsonify({"status": "ok"}), 200


@app.route("/users", methods=["POST"])
def create_user():
    data = request.get_json(silent=True) or {}

    name = data.get("name")
    email = data.get("email")

    if not name or not email:
        return jsonify({"error": "name and email required"}), 400

    try:
        with get_db() as conn:
            cur = conn.execute(
                "INSERT INTO users (name, email) VALUES (?, ?)",
                (name, email),
            )
            user_id = cur.lastrowid
    except sqlite3.IntegrityError:
        return jsonify({"error": "email already exists"}), 409

    return jsonify({"id": user_id, "name": name, "email": email}), 201


@app.route("/users", methods=["GET"])
def list_users():
    with get_db() as conn:
        rows = conn.execute("SELECT id, name, email FROM users ORDER BY id ASC").fetchall()

    users = [dict(r) for r in rows]
    return jsonify(users), 200


@app.route("/users/<int:user_id>", methods=["GET"])
def get_user(user_id):
    with get_db() as conn:
        row = conn.execute(
            "SELECT id, name, email FROM users WHERE id = ?",
            (user_id,),
        ).fetchone()

    if not row:
        return jsonify({"error": "user not found"}), 404

    return jsonify(dict(row)), 200


@app.route("/users/<int:user_id>", methods=["DELETE"])
def delete_user(user_id):
    with get_db() as conn:
        cur = conn.execute("DELETE FROM users WHERE id = ?", (user_id,))
        deleted = cur.rowcount

    if deleted == 0:
        return jsonify({"error": "user not found"}), 404

    return jsonify({"message": "user deleted", "id": user_id}), 200


if __name__ == "__main__":
    init_db()
    app.run(host="127.0.0.1", port=5000, debug=True)
