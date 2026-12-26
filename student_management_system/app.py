
from flask import Flask, render_template, request, redirect, url_for, flash
import sqlite3
import webbrowser
from threading import Timer
from pathlib import Path

app = Flask(__name__)
app.secret_key = "student-management-secret-key"

BASE_DIR = Path(__file__).resolve().parent
DATABASE = BASE_DIR / "students.db"


# Database connection
def get_db_connection():
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn


# Create database and students table
def init_db():
    conn = get_db_connection()

    conn.execute("""
        CREATE TABLE IF NOT EXISTS students (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            roll_no TEXT UNIQUE NOT NULL,
            name TEXT NOT NULL,
            email TEXT,
            department TEXT,
            year TEXT
        )
    """)

    conn.commit()
    conn.close()


# Dashboard and student list
@app.route("/")
def index():
    conn = get_db_connection()

    search = request.args.get("search", "").strip()

    if search:
        students = conn.execute("""
            SELECT * FROM students
            WHERE name LIKE ? OR roll_no LIKE ?
            ORDER BY id DESC
        """, (f"%{search}%", f"%{search}%")).fetchall()
    else:
        students = conn.execute("""
            SELECT * FROM students
            ORDER BY id DESC
        """).fetchall()

    total_students = conn.execute(
        "SELECT COUNT(*) FROM students"
    ).fetchone()[0]

    conn.close()

    return render_template(
        "index.html",
        students=students,
        total_students=total_students,
        search=search
    )


# Add student
@app.route("/add", methods=["GET", "POST"])
def add_student():
    if request.method == "POST":
        roll_no = request.form["roll_no"].strip()
        name = request.form["name"].strip()
        email = request.form.get("email", "").strip()
        department = request.form.get("department", "").strip()
        year = request.form.get("year", "").strip()

        if not roll_no or not name:
            flash("Roll number and name are required.", "error")
            return redirect(url_for("add_student"))

        conn = get_db_connection()

        try:
            conn.execute("""
                INSERT INTO students
                (roll_no, name, email, department, year)
                VALUES (?, ?, ?, ?, ?)
            """, (roll_no, name, email, department, year))

            conn.commit()
            flash("Student added successfully!", "success")

        except sqlite3.IntegrityError:
            flash("This roll number already exists.", "error")

        finally:
            conn.close()

        return redirect(url_for("index"))

    return render_template("form.html", student=None)


# Edit student
@app.route("/edit/<int:student_id>", methods=["GET", "POST"])
def edit_student(student_id):
    conn = get_db_connection()

    student = conn.execute(
        "SELECT * FROM students WHERE id = ?",
        (student_id,)
    ).fetchone()

    if student is None:
        conn.close()
        flash("Student not found.", "error")
        return redirect(url_for("index"))

    if request.method == "POST":
        roll_no = request.form["roll_no"].strip()
        name = request.form["name"].strip()
        email = request.form.get("email", "").strip()
        department = request.form.get("department", "").strip()
        year = request.form.get("year", "").strip()

        if not roll_no or not name:
            conn.close()
            flash("Roll number and name are required.", "error")
            return redirect(url_for("edit_student", student_id=student_id))

        try:
            conn.execute("""
                UPDATE students
                SET roll_no = ?, name = ?, email = ?,
                    department = ?, year = ?
                WHERE id = ?
            """, (
                roll_no, name, email,
                department, year, student_id
            ))

            conn.commit()
            flash("Student updated successfully!", "success")

        except sqlite3.IntegrityError:
            flash("This roll number already exists.", "error")

        finally:
            conn.close()

        return redirect(url_for("index"))

    conn.close()
    return render_template("form.html", student=student)


# Delete student
@app.route("/delete/<int:student_id>", methods=["POST"])
def delete_student(student_id):
    conn = get_db_connection()

    conn.execute(
        "DELETE FROM students WHERE id = ?",
        (student_id,)
    )

    conn.commit()
    conn.close()

    flash("Student deleted successfully!", "success")
    return redirect(url_for("index"))


# Start application and open browser automatically
if __name__ == "__main__":
    init_db()

    url = "http://127.0.0.1:5000"

    Timer(1.5, lambda: webbrowser.open(url)).start()

    app.run(
        host="127.0.0.1",
        port=5000,
        debug=True,
        use_reloader=False
    )
