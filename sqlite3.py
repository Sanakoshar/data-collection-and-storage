import sqlite3
import random

conn = sqlite3.connect("college.db")

cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS students (
    student_name TEXT,
    course_enrolled TEXT,
    cgpa REAL,
    mail_id TEXT
)
""")


names = [
    "Aditya", "Rahul", "Aman", "Rohit", "Karan",
    "Neha", "Priya", "Sneha", "Arjun", "Vikas",
    "Pooja", "Ankit", "Riya", "Simran", "Manish",
    "Tina", "Yash", "Deepak", "Nikita", "Harsh"
]

courses = [
    "BCA", "MCA", "BTech", "MTech",
    "BSc", "MSc", "BBA", "MBA"
]


for i in range(1, 101):

    name = random.choice(names) + str(i)

    course = random.choice(courses)

    cgpa = round(random.uniform(5.0, 10.0), 2)

    mail = name.lower() + "@gmail.com"

    cursor.execute("""
    INSERT INTO students
    (student_name, course_enrolled, cgpa, mail_id)
    VALUES (?, ?, ?, ?)
    """, (name, course, cgpa, mail))

conn.commit()


cursor.execute("SELECT * FROM students LIMIT 10")

rows = cursor.fetchall()

for row in rows:
    print(row)

conn.close()