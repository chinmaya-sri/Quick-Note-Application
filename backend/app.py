from flask import Flask, request, jsonify
import sqlite3

app = Flask(__name__)

DATABASE = "notes.db"

# Create database and table
def create_database():
    connection = sqlite3.connect(DATABASE)

    connection.execute("""
        CREATE TABLE IF NOT EXISTS notes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            content TEXT NOT NULL
        )
    """)

    connection.commit()
    connection.close()


# Get all saved notes
@app.route("/api/notes", methods=["GET"])
def get_notes():
    connection = sqlite3.connect(DATABASE)
    connection.row_factory = sqlite3.Row

    notes = connection.execute(
        "SELECT * FROM notes ORDER BY id DESC"
    ).fetchall()

    connection.close()

    return jsonify([
        {"id": note["id"], "content": note["content"]}
        for note in notes
    ])


# Save a new note
@app.route("/api/notes", methods=["POST"])
def save_note():
    data = request.get_json()

    if not data or not data.get("content", "").strip():
        return jsonify({"error": "Note cannot be empty"}), 400

    connection = sqlite3.connect(DATABASE)

    connection.execute(
        "INSERT INTO notes (content) VALUES (?)",
        (data["content"].strip(),)
    )

    connection.commit()
    connection.close()

    return jsonify({"message": "Note saved successfully"}), 201


# Allow frontend to communicate with backend
@app.after_request
def add_cors_headers(response):
    response.headers["Access-Control-Allow-Origin"] = "*"
    response.headers["Access-Control-Allow-Headers"] = "Content-Type"
    response.headers["Access-Control-Allow-Methods"] = "GET, POST, OPTIONS"
    return response


if __name__ == "__main__":
    create_database()
    app.run(debug=True)
