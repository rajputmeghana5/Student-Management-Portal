import os
from flask import Flask, render_template, request, redirect, url_for, flash
import sqlite3
from pathlib import Path

app = Flask(__name__)
app.secret_key = "change-this-secret-key"
BASE_DIR = Path(__file__).resolve().parent
DB_PATH = Path("/tmp/students.db") if os.environ.get("VERCEL") else BASE_DIR / "students.db"

def get_db():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    with get_db() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS students (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                email TEXT NOT NULL UNIQUE,
                course TEXT NOT NULL,
                year TEXT NOT NULL,
                phone TEXT DEFAULT '',
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)

@app.route("/")
def home():
    with get_db() as conn:
        total = conn.execute("SELECT COUNT(*) FROM students").fetchone()[0]
        courses = conn.execute("SELECT COUNT(DISTINCT course) FROM students").fetchone()[0]
    return render_template("index.html", total=total, courses=courses)

@app.route("/students")
def students():
    q = request.args.get("q", "").strip()
    with get_db() as conn:
        if q:
            rows = conn.execute("""
                SELECT * FROM students
                WHERE name LIKE ? OR email LIKE ? OR course LIKE ?
                ORDER BY id DESC
            """, (f"%{q}%", f"%{q}%", f"%{q}%")).fetchall()
        else:
            rows = conn.execute("SELECT * FROM students ORDER BY id DESC").fetchall()
    return render_template("students.html", students=rows, q=q)

@app.route("/students/add", methods=["GET", "POST"])
def add_student():
    if request.method == "POST":
        name = request.form.get("name", "").strip()
        email = request.form.get("email", "").strip().lower()
        course = request.form.get("course", "").strip()
        year = request.form.get("year", "").strip()
        phone = request.form.get("phone", "").strip()

        if not all([name, email, course, year]):
            flash("Please complete all required fields.", "error")
            return render_template("student_form.html", student=request.form, action="Add")

        if "@" not in email or "." not in email.split("@")[-1]:
            flash("Please enter a valid email address.", "error")
            return render_template("student_form.html", student=request.form, action="Add")

        try:
            with get_db() as conn:
                conn.execute(
                    "INSERT INTO students (name, email, course, year, phone) VALUES (?, ?, ?, ?, ?)",
                    (name, email, course, year, phone)
                )
            flash("Student added successfully.", "success")
            return redirect(url_for("students"))
        except sqlite3.IntegrityError:
            flash("That email address is already registered.", "error")
            return render_template("student_form.html", student=request.form, action="Add")

    return render_template("student_form.html", student={}, action="Add")

@app.route("/students/edit/<int:student_id>", methods=["GET", "POST"])
def edit_student(student_id):
    with get_db() as conn:
        student = conn.execute("SELECT * FROM students WHERE id = ?", (student_id,)).fetchone()
    if student is None:
        flash("Student not found.", "error")
        return redirect(url_for("students"))

    if request.method == "POST":
        name = request.form.get("name", "").strip()
        email = request.form.get("email", "").strip().lower()
        course = request.form.get("course", "").strip()
        year = request.form.get("year", "").strip()
        phone = request.form.get("phone", "").strip()
        if not all([name, email, course, year]) or "@" not in email or "." not in email.split("@")[-1]:
            flash("Enter valid details in all required fields.", "error")
            return render_template("student_form.html", student=request.form, action="Update")
        try:
            with get_db() as conn:
                conn.execute("""
                    UPDATE students SET name=?, email=?, course=?, year=?, phone=?
                    WHERE id=?
                """, (name, email, course, year, phone, student_id))
            flash("Student updated successfully.", "success")
            return redirect(url_for("students"))
        except sqlite3.IntegrityError:
            flash("That email address is already used by another student.", "error")
            return render_template("student_form.html", student=request.form, action="Update")

    return render_template("student_form.html", student=student, action="Update")

@app.route("/students/delete/<int:student_id>", methods=["POST"])
def delete_student(student_id):
    with get_db() as conn:
        conn.execute("DELETE FROM students WHERE id = ?", (student_id,))
    flash("Student deleted.", "success")
    return redirect(url_for("students"))

@app.route("/about")
def about():
    return render_template("about.html")

init_db()

if __name__ == "__main__":
    app.run(debug=True)
