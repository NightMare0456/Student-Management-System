# ==========================================
# database.py
# Student Result Management System
# ==========================================

import sqlite3

# ==========================================
# Database Connection
# ==========================================

connection = sqlite3.connect(
    "students.db",
    check_same_thread=False
)

cursor = connection.cursor()

# ==========================================
# Users Table
# ==========================================

cursor.execute("""
CREATE TABLE IF NOT EXISTS users(

    username TEXT PRIMARY KEY,

    password TEXT NOT NULL,

    role TEXT NOT NULL

)
""")

# ==========================================
# Students Table
# ==========================================

cursor.execute("""
CREATE TABLE IF NOT EXISTS students(

    roll INTEGER PRIMARY KEY,

    name TEXT NOT NULL

)
""")

# ==========================================
# Courses Table
# ==========================================

cursor.execute("""
CREATE TABLE IF NOT EXISTS courses(

    course_code TEXT PRIMARY KEY,

    course_name TEXT NOT NULL,

    credit INTEGER NOT NULL

)
""")

# ==========================================
# Student Results Table
# ==========================================

cursor.execute("""
CREATE TABLE IF NOT EXISTS student_results(

    roll INTEGER NOT NULL,

    course_code TEXT NOT NULL,

    marks INTEGER,

    grade TEXT,

    PRIMARY KEY (roll, course_code),

    FOREIGN KEY (roll)
        REFERENCES students(roll)
        ON DELETE CASCADE,

    FOREIGN KEY (course_code)
        REFERENCES courses(course_code)
        ON DELETE CASCADE

)
""")

connection.commit()

# ==========================================
# Default Users
# ==========================================

cursor.execute("""

INSERT OR IGNORE INTO users

VALUES

('admin','admin123','admin')

""")

cursor.execute("""

INSERT OR IGNORE INTO users

VALUES

('user','user123','user')

""")

connection.commit()

# ==========================================
# Grade Calculation
# ==========================================

def calculate_grade(marks):

    if marks >= 80:
        return "A+"

    elif marks >= 70:
        return "A"

    elif marks >= 60:
        return "A-"

    elif marks >= 50:
        return "B"

    elif marks >= 40:
        return "C"

    elif marks >= 33:
        return "D"

    else:
        return "F"

print("===================================")
print(" Database Connected Successfully ")
print("===================================")

# ==========================================
# Login
# ==========================================

def login_user(username, password):

    cursor.execute("""

        SELECT role

        FROM users

        WHERE username=?

        AND password=?

    """, (

        username,

        password

    ))

    return cursor.fetchone()


# ==========================================
# Add User
# ==========================================

def add_user(

        username,

        password,

        role

):

    cursor.execute("""

        INSERT INTO users(

            username,

            password,

            role

        )

        VALUES(?,?,?)

    """, (

        username,

        password,

        role

    ))

    connection.commit()


# ==========================================
# Get User
# ==========================================

def get_user(username):

    cursor.execute("""

        SELECT *

        FROM users

        WHERE username=?

    """, (username,))

    return cursor.fetchone()


# ==========================================
# Change Password
# ==========================================

def change_password(

        username,

        new_password

):

    cursor.execute("""

        UPDATE users

        SET password=?

        WHERE username=?

    """, (

        new_password,

        username

    ))

    connection.commit()


# ==========================================
# Add Student
# ==========================================

def add_student(

        roll,

        name

):

    cursor.execute("""

        INSERT INTO students(

            roll,

            name

        )

        VALUES(?,?)

    """, (

        roll,

        name

    ))

    connection.commit()


# ==========================================
# View Students
# ==========================================

def get_students():

    cursor.execute("""

        SELECT *

        FROM students

        ORDER BY roll

    """)

    return cursor.fetchall()


# ==========================================
# Search Student
# ==========================================

def search_student(roll):

    cursor.execute("""

        SELECT *

        FROM students

        WHERE roll=?

    """, (roll,))

    return cursor.fetchone()


# ==========================================
# Student Exists
# ==========================================

def student_exists(roll):

    cursor.execute("""

        SELECT 1

        FROM students

        WHERE roll=?

    """, (roll,))

    return cursor.fetchone() is not None


# ==========================================
# Update Student
# ==========================================

def update_student(

        roll,

        name

):

    cursor.execute("""

        UPDATE students

        SET

            name=?

        WHERE roll=?

    """, (

        name,

        roll

    ))

    connection.commit()


# ==========================================
# Delete Student
# ==========================================

def delete_student(roll):

    cursor.execute("""

        DELETE FROM students

        WHERE roll=?

    """, (roll,))

    connection.commit()

# ==========================================
# Add Course
# ==========================================

def add_course(

        course_code,

        course_name,

        credit

):

    cursor.execute("""

        INSERT INTO courses(

            course_code,

            course_name,

            credit

        )

        VALUES(?,?,?)

    """, (

        course_code,

        course_name,

        credit

    ))

    connection.commit()


# ==========================================
# Get All Courses
# ==========================================

def get_courses():

    cursor.execute("""

        SELECT *

        FROM courses

        ORDER BY course_code

    """)

    return cursor.fetchall()


# ==========================================
# Course Exists
# ==========================================

def course_exists(course_code):

    cursor.execute("""

        SELECT 1

        FROM courses

        WHERE course_code=?

    """,(course_code,))

    return cursor.fetchone() is not None


# ==========================================
# Search Course
# ==========================================

def search_course(course_code):

    cursor.execute("""

        SELECT *

        FROM courses

        WHERE course_code=?

    """,(course_code,))

    return cursor.fetchone()


# ==========================================
# Update Course
# ==========================================

def update_course(

        course_code,

        course_name,

        credit

):

    cursor.execute("""

        UPDATE courses

        SET

            course_name=?,

            credit=?

        WHERE course_code=?

    """,(

        course_name,

        credit,

        course_code

    ))

    connection.commit()


# ==========================================
# Delete Course
# ==========================================

def delete_course(course_code):

    cursor.execute("""

        DELETE FROM courses

        WHERE course_code=?

    """,(course_code,))

    connection.commit()


# ==========================================
# Live Course Search
# ==========================================

def live_course_search(keyword):

    keyword = f"%{keyword}%"

    cursor.execute("""

        SELECT *

        FROM courses

        WHERE

            course_code LIKE ?

            OR course_name LIKE ?

        ORDER BY course_code

    """,(

        keyword,

        keyword

    ))

    return cursor.fetchall()


# ==========================================
# Dashboard Statistics
# ==========================================

def get_statistics():

    cursor.execute("""

        SELECT COUNT(*)

        FROM students

    """)

    total_students = cursor.fetchone()[0]

    cursor.execute("""

        SELECT COUNT(*)

        FROM courses

    """)

    total_courses = cursor.fetchone()[0]

    cursor.execute("""

        SELECT COUNT(*)

        FROM student_results

    """)

    total_results = cursor.fetchone()[0]

    return (

        total_students,

        total_courses,

        total_results

    )


# ==========================================
# Close Database
# ==========================================

def close_database():

    connection.close()

# ==========================================
# Result Exists
# ==========================================

def result_exists(roll, course_code):

    cursor.execute("""

        SELECT 1

        FROM student_results

        WHERE roll=?

        AND course_code=?

    """, (

        roll,

        course_code

    ))

    return cursor.fetchone() is not None


# ==========================================
# Add / Update Result
# ==========================================

def add_result(

        roll,

        course_code,

        marks

):

    grade = calculate_grade(marks)

    cursor.execute("""

        INSERT INTO student_results(

            roll,

            course_code,

            marks,

            grade

        )

        VALUES(?,?,?,?)

        ON CONFLICT(roll,course_code)

        DO UPDATE SET

            marks = excluded.marks,

            grade = excluded.grade

    """, (

        roll,

        course_code,

        marks,

        grade

    ))

    connection.commit()


# ==========================================
# Update Result
# ==========================================

def update_result(

        roll,

        course_code,

        marks

):

    grade = calculate_grade(marks)

    cursor.execute("""

        UPDATE student_results

        SET

            marks=?,

            grade=?

        WHERE

            roll=?

            AND course_code=?

    """, (

        marks,

        grade,

        roll,

        course_code

    ))

    connection.commit()


# ==========================================
# Delete Result
# ==========================================

def delete_result(

        roll,

        course_code

):

    cursor.execute("""

        DELETE FROM student_results

        WHERE

            roll=?

            AND course_code=?

    """, (

        roll,

        course_code

    ))

    connection.commit()


# ==========================================
# Get Student Results
# ==========================================

def get_student_results(roll):

    cursor.execute("""

        SELECT

            c.course_name,

            c.course_code,

            c.credit,

            r.marks,

            r.grade

        FROM courses c

        LEFT JOIN student_results r

        ON c.course_code = r.course_code

        AND r.roll = ?

        ORDER BY c.course_code

    """, (roll,))

    return cursor.fetchall()


# ==========================================
# GPA
# ==========================================

def calculate_gpa(roll):

    rows = get_student_results(roll)

    points = {
    "A+": 4.00,
    "A": 3.75,
    "A-": 3.50,
    "B+": 3.25,
    "B": 3.00,
    "B-": 2.75,
    "C+": 2.50,
    "C": 2.25,
    "D": 2.00,
    "F": 0.00
}

    total = 0

    count = 0

    for row in rows:

        grade = row[4]

        if grade is not None:

            total += points.get(

                grade,

                0

            )

            count += 1

    if count == 0:

        return 0.00

    return round(

        total / count,

        2

    )
# ==========================================
# Student Position
# ==========================================

def get_student_position(roll):

    cursor.execute("""

        SELECT

            roll,

            AVG(marks)

        FROM student_results

        WHERE marks IS NOT NULL

        GROUP BY roll

        ORDER BY AVG(marks) DESC

    """)

    rows = cursor.fetchall()

    position = 1

    for student_roll, avg_marks in rows:

        if student_roll == roll:

            return position

        position += 1

    return "-"


# ==========================================
# Top Students
# ==========================================

def top_students(limit=5):

    cursor.execute("""

        SELECT

            students.roll,

            students.name,

            ROUND(AVG(student_results.marks),2)

        FROM students

        JOIN student_results

        ON students.roll=student_results.roll

        GROUP BY students.roll

        ORDER BY AVG(student_results.marks) DESC

        LIMIT ?

    """,(limit,))

    return cursor.fetchall()


# ==========================================
# Running Courses
# ==========================================

def get_running_courses(roll):

    cursor.execute("""

        SELECT

            course_name

        FROM courses

        WHERE course_code NOT IN(

            SELECT course_code

            FROM student_results

            WHERE roll=?

        )

    """,(roll,))

    return cursor.fetchall()

# ==========================================
# Live Student Search
# ==========================================

def live_search(keyword):

    keyword = f"%{keyword}%"

    cursor.execute("""

        SELECT *

        FROM students

        WHERE

            CAST(roll AS TEXT) LIKE ?

            OR name LIKE ?

        ORDER BY roll

    """,(

        keyword,

        keyword

    ))

    return cursor.fetchall()


# ==========================================
# Merit List
# ==========================================

def get_merit_list():

    cursor.execute("""

        SELECT

            students.roll,

            students.name,

            ROUND(AVG(student_results.marks),2) AS average

        FROM students

        JOIN student_results

        ON students.roll=student_results.roll

        GROUP BY students.roll

        ORDER BY average DESC

    """)

    return cursor.fetchall()


# ==========================================
# Student Summary
# ==========================================

def get_student_summary(roll):

    student = search_student(roll)

    results = get_student_results(roll)

    gpa = calculate_gpa(roll)

    position = get_student_position(roll)

    running = get_running_courses(roll)

    return {

        "student": student,

        "results": results,

        "gpa": gpa,

        "position": position,

        "running": running

    }


# ==========================================
# Dashboard Statistics
# ==========================================

def get_dashboard_statistics():

    cursor.execute("SELECT COUNT(*) FROM students")
    total_students = cursor.fetchone()[0]

    cursor.execute("SELECT COUNT(*) FROM courses")
    total_courses = cursor.fetchone()[0]

    cursor.execute("""

        SELECT COUNT(*)

        FROM student_results

    """)

    total_results = cursor.fetchone()[0]

    cursor.execute("""

        SELECT AVG(marks)

        FROM student_results

        WHERE marks IS NOT NULL

    """)

    avg_marks = cursor.fetchone()[0]

    if avg_marks is None:
        avg_marks = 0

    return (

        total_students,

        total_courses,

        total_results,

        round(avg_marks,2)

    )


# ==========================================
# Database Backup
# ==========================================

def backup_database():

    connection.commit()


# ==========================================
# Close Database
# ==========================================

def close_database():

    connection.commit()

    connection.close()


# ==========================================
# Test Database
# ==========================================

def test_database():

    print("========== DATABASE ==========")

    print("Students :", len(get_students()))

    print("Courses  :", len(get_courses()))

    print("Merit    :", len(get_merit_list()))

    print("==============================")


# ==========================================
# Run Test
# ==========================================

if __name__ == "__main__":

    test_database()