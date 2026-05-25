import sqlite3
import random

faculty_conn = sqlite3.connect("faculty.db")
faculty_cursor = faculty_conn.cursor()


faculty_cursor.execute("""
CREATE TABLE IF NOT EXISTS faculty (
    faculty_name TEXT,
    assigned_subject TEXT,
    experience INTEGER,
    salary REAL
)
""")

faculty_names = ["Dr. Smith", "Prof. Johnson", "Dr. Williams", "Ms. Brown", "Mr. Davis"]
subjects = ["Computer Science", "Mathematics", "Physics", "Chemistry", "Biology", "English", "History"]

for i in range(3):
    name = random.choice(faculty_names)
    subject = random.choice(subjects)
    experience = random.randint(3, 20)
    salary = round(random.uniform(50000.0, 150000.0), 2)

    faculty_cursor.execute("""
    INSERT INTO faculty
    (faculty_name, assigned_subject, experience, salary)
    VALUES (?, ?, ?, ?)
    """, (name, subject, experience, salary))

faculty_conn.commit()


faculty_cursor.execute("SELECT * FROM faculty")
faculty_rows = faculty_cursor.fetchall()

print("Faculty Data:")
for row in faculty_rows:
    print(row)


faculty_conn.close()