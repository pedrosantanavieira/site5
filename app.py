import sqlite3
from flask import Flask, jsonify, request

app = Flask(__name__)

def init_db():
    conn = sqlite3.connect("database.db")
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT UNIQUE NOT NULL
        )
    """)

    conn.commit()
    conn.close()

@app.route("/users", methods=["GET"])
def get_users():
    conn = sqlite3.connect("database.db")
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM users")
    rows = cursor.fetchall()

    conn.close()

    users = [
        {"id": row[0], "name": row[1], "email": row[2]}
        for row in rows
    ]

    return jsonify(users), 200

@app.route("/users", methods=["POST"])
def add_user():
    data = request.get_json()

    if not data or "name" not in data or "email" not in data:
        return jsonify({"error": "Missing required fields"}), 400

    try:
        conn = sqlite3.connect("database.db")
        cursor = conn.cursor()

        cursor.execute(
            "INSERT INTO users (name, email) VALUES (?, ?)",
            (data["name"], data["email"])
        )

        conn.commit()
        conn.close()

        return jsonify({"message": "User created successfully!"}), 201

    except sqlite3.IntegrityError:
        return jsonify({"error": "Email already exists"}), 400

if __name__ == "__main__":
    init_db()
    app.run(debug=True)
