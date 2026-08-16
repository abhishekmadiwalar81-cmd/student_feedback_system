from flask import Flask, render_template, request, redirect
import sqlite3

app = Flask(__name__)


def get_db():
    return sqlite3.connect("feedback.db")


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/submit_feedback", methods=["POST"])
def submit_feedback():

    student_name = request.form["student_name"]
    usn = request.form["usn"]
    subject = request.form["subject"]
    faculty = request.form["faculty"]

    conn = get_db()

    conn.execute("""
        INSERT INTO feedback
        (student_name, usn, subject, faculty)
        VALUES (?, ?, ?, ?)
    """, (student_name, usn, subject, faculty))

    conn.commit()
    conn.close()

    return """
        <h2>Feedback Submitted Successfully!</h2>
        <a href="/">Go Back</a>
    """


@app.route("/admin")
def admin():

    conn = get_db()

    feedback = conn.execute(
        "SELECT * FROM feedback"
    ).fetchall()

    conn.close()

    return render_template(
        "admin.html",
        feedback=feedback
    )


if __name__ == "__main__":
    conn = get_db()

    conn.execute("""
        CREATE TABLE IF NOT EXISTS feedback (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            student_name TEXT,
            usn TEXT,
            subject TEXT,
            faculty TEXT
        )
    """)

    conn.commit()
    conn.close()

    app.run(debug=True)