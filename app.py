from flask import Flask, render_template, request, redirect
import sqlite3

app = Flask(__name__)

DATABASE = "students.db"


# --------------------------------
# Database Connection
# --------------------------------
def get_db_connection():
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn


# --------------------------------
# Create Database Table
# --------------------------------
def init_db():
    conn = get_db_connection()

    conn.execute("""
        CREATE TABLE IF NOT EXISTS students (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            department TEXT NOT NULL
        )
    """)

    conn.commit()
    conn.close()


# --------------------------------
# Home Page
# --------------------------------
@app.route("/")
def home():

    conn = get_db_connection()

    students = conn.execute(
        "SELECT * FROM students"
    ).fetchall()

    conn.close()

    return render_template(
        "index.html",
        students=students
    )


# --------------------------------
# Add Student
# --------------------------------
@app.route("/add", methods=["POST"])
def add_student():

    name = request.form["name"]
    department = request.form["department"]

    conn = get_db_connection()

    conn.execute(
        """
        INSERT INTO students (name, department)
        VALUES (?, ?)
        """,
        (name, department)
    )

    conn.commit()
    conn.close()

    return redirect("/")


# --------------------------------
# Delete Student
# --------------------------------
@app.route("/delete/<int:id>")
def delete_student(id):

    conn = get_db_connection()

    conn.execute(
        "DELETE FROM students WHERE id = ?",
        (id,)
    )

    conn.commit()
    conn.close()

    return redirect("/")


# --------------------------------
# Initialize Database
# --------------------------------
init_db()


# --------------------------------
# Run Application
# --------------------------------
if __name__ == "__main__":
    app.run(debug=True)