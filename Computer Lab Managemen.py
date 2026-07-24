from flask import Flask, request, jsonify
import sqlite3

app = Flask(__name__)

DATABASE = "computer_lab.db"


def get_db():
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    conn = get_db()

    conn.execute("""
    CREATE TABLE IF NOT EXISTS computers(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        computer_name TEXT NOT NULL,
        lab_number TEXT NOT NULL,
        status TEXT NOT NULL
    )
    """)

    conn.commit()
    conn.close()


init_db()


# Add Computer
@app.route("/computers", methods=["POST"])
def add_computer():

    data = request.get_json()

    if not data:
        return jsonify({"error": "Data is required"}), 400

    computer_name = data.get("computer_name")
    lab_number = data.get("lab_number")
    status = data.get("status")

    if not computer_name or not lab_number or not status:
        return jsonify({
            "error": "computer_name, lab_number and status are required"
        }), 400

    try:
        conn = get_db()

        cursor = conn.execute(
            """
            INSERT INTO computers(computer_name, lab_number, status)
            VALUES (?, ?, ?)
            """,
            (computer_name, lab_number, status)
        )

        conn.commit()

        computer_id = cursor.lastrowid

        conn.close()

        return jsonify({
            "message": "Computer added successfully",
            "computer_id": computer_id
        }), 201

    except sqlite3.Error as e:
        return jsonify({"error": str(e)}), 500


# View All Computers
@app.route("/computers", methods=["GET"])
def get_computers():

    try:
        conn = get_db()

        computers = conn.execute(
            "SELECT * FROM computers"
        ).fetchall()

        conn.close()

        return jsonify([dict(computer) for computer in computers])

    except sqlite3.Error as e:
        return jsonify({"error": str(e)}), 500


# Get Computer By ID
@app.route("/computers/<int:id>", methods=["GET"])
def get_computer(id):

    try:
        conn = get_db()

        computer = conn.execute(
            "SELECT * FROM computers WHERE id=?",
            (id,)
        ).fetchone()

        conn.close()

        if computer is None:
            return jsonify({"error": "Computer not found"}), 404

        return jsonify(dict(computer))

    except sqlite3.Error as e:
        return jsonify({"error": str(e)}), 500


# Delete Computer
@app.route("/computers/<int:id>", methods=["DELETE"])
def delete_computer(id):

    try:
        conn = get_db()

        computer = conn.execute(
            "SELECT * FROM computers WHERE id=?",
            (id,)
        ).fetchone()

        if computer is None:
            conn.close()
            return jsonify({"error": "Computer not found"}), 404

        conn.execute(
            "DELETE FROM computers WHERE id=?",
            (id,)
        )

        conn.commit()
        conn.close()

        return jsonify({
            "message": "Computer deleted successfully"
        })

    except sqlite3.Error as e:
        return jsonify({"error": str(e)}), 500


if __name__ == "__main__":
    app.run(debug=True)