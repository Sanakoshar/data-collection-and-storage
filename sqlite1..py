import sqlite3

academic_conn = sqlite3.connect("academic.db")
academic_cursor = academic_conn.cursor()

academic_cursor.execute("""
CREATE TABLE IF NOT EXISTS subjects (
    subject_id INTEGER PRIMARY KEY AUTOINCREMENT,
    subject_name TEXT UNIQUE,
    description TEXT
)
""")

courses = [
    "BCA", "MCA", "BTech", "MTech",
    "BSc", "MSc", "BBA", "MBA"
]

for course_name in courses:

    academic_cursor.execute(
        "SELECT * FROM subjects WHERE subject_name = ?",
        (course_name,)
    )

    if academic_cursor.fetchone() is None:
        description = f"Course offering for {course_name}"

        academic_cursor.execute("""
        INSERT INTO subjects (subject_name, description)
        VALUES (?, ?)
        """, (course_name, description))

academic_conn.commit()

print("Data inserted successfully")

academic_conn.close()