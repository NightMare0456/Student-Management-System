# ==========================================
# migrate_data.py
# One-time migration: pulls rows out of an
# OLD-format "students" table (roll, course,
# course_code, marks) and loads them into the
# CURRENT normalized schema used by database.py
# (students / courses / student_results).
#
# Run this against the *old* students.db before
# switching to the current database.py, or point
# OLD_DB_PATH at a backup copy of the old file.
# ==========================================

import sqlite3

from database import (
    add_student,
    add_course,
    add_result,
    add_user,
    student_exists,
    course_exists,
    get_user
)

# ==========================================
# Point this at the OLD database file.
# It is opened as a second, separate
# connection — never the same file that
# database.py itself is connected to.
# ==========================================

OLD_DB_PATH = "students.db"

old_conn = sqlite3.connect(OLD_DB_PATH)
old_cursor = old_conn.cursor()

# ==========================================
# Read Old Data
# ==========================================

old_cursor.execute("""
SELECT
    roll,
    name,
    course,
    course_code,
    marks
FROM students
""")

rows = old_cursor.fetchall()

old_conn.close()

# ==========================================
# Migrate
# ==========================================

students_migrated = 0
courses_migrated = 0
results_migrated = 0

for roll, name, course, course_code, marks in rows:

    name = name.strip()
    course = course.strip()
    course_code = course_code.strip()

    # --------------------------------------
    # Student + login account
    # --------------------------------------

    if not student_exists(roll):

        add_student(roll, name)

        students_migrated += 1

    if get_user(str(roll)) is None:

        add_user(str(roll), str(roll), "student")

    # --------------------------------------
    # Course
    # --------------------------------------

    if not course_exists(course_code):

        add_course(course_code, course, 3)

        courses_migrated += 1

    # --------------------------------------
    # Result (add_result computes the grade
    # and upserts, so re-running is safe)
    # --------------------------------------

    add_result(roll, course_code, marks)

    results_migrated += 1

# ==========================================
# Summary
# ==========================================

print("Migration completed successfully!")
print(f"Students migrated : {students_migrated}")
print(f"Courses migrated  : {courses_migrated}")
print(f"Results migrated  : {results_migrated}")
