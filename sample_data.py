# ==========================================
# sample_data.py
# Seeds the database with sample students,
# login accounts, courses, and results —
# matching the current schema in database.py
# ==========================================

from database import (
    add_student,
    add_user,
    add_course,
    add_result,
    student_exists,
    course_exists,
    get_user
)


# ==========================================
# Sample Students
# (roll, name)
# ==========================================

students = [

    (1092, "Asif Zyan"),
    (1093, "Nadia Islam"),
    (1094, "Tanvir Hasan"),
    (1095, "Sadia Rahman"),
    (1096, "Nusrat Jahan"),
    (1097, "Rakib Hasan"),
    (1098, "Taslima Begum"),
    (1099, "Shakib Al Hasan"),
    (1100, "Nabila Sultana"),
    (1101, "Ashraful Islam")

]

# ==========================================
# Courses
# (course_code, course_name, credit)
# ==========================================

courses = [

    ("CSE431", "Machine Learning", 3),
    ("CSE411", "Artificial Intelligence", 3),
    ("CSE432", "Data Mining", 3),
    ("CSE321", "Operating Systems", 3),
    ("CSE331", "Computer Graphics", 3),
    ("CSE313", "Computer Networks", 3)

]

# ==========================================
# Results
# (roll, course_code, marks)
# Only roll 1092 has full sample results here —
# add more rows for other students as needed.
# ==========================================

results = [

    (1092, "CSE431", 99),
    (1092, "CSE411", 94),
    (1092, "CSE432", 92),
    (1092, "CSE321", 88),
    (1092, "CSE331", 91),
    (1092, "CSE313", 96)

]


# ==========================================
# Insert Students + Student Login Accounts
# ==========================================
# Each student logs in with their roll number
# as both username and password (role="student"),
# matching what login.py / start_login expects.

for roll, name in students:

    if not student_exists(roll):

        add_student(roll, name)

    if get_user(str(roll)) is None:

        add_user(str(roll), str(roll), "student")


# ==========================================
# Insert Courses
# ==========================================

for course_code, course_name, credit in courses:

    if not course_exists(course_code):

        add_course(course_code, course_name, credit)


# ==========================================
# Insert Results
# ==========================================
# add_result() upserts, so this is safe to
# re-run without creating duplicates.

for roll, course_code, marks in results:

    add_result(roll, course_code, marks)


print("Sample data loaded successfully.")
print(f"Students : {len(students)}")
print(f"Courses  : {len(courses)}")
print(f"Results  : {len(results)}")
