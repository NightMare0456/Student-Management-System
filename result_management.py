# ==========================================
# result_management.py
# ==========================================

import tkinter as tk
from tkinter import ttk
from tkinter import messagebox

from database import (
    get_courses,
    add_result,
    update_result,
    delete_result,
    student_exists,
    result_exists,
    get_student_results
)

from theme import (
    CARD,
    MUTED,
    F_LABEL,
    apply_base_style,
    header_bar,
    card,
    styled_entry,
    field_label,
    make_button,
    status_bar
)


# ==========================================
# Result Management Window
# ==========================================

def open_result_management():

    window = tk.Toplevel()

    window.title("Result Management")

    window.geometry("980x660")

    apply_base_style(window)

    header_bar(window, "Result Management", subtitle="Record and review student marks by course")

    # ======================================
    # Main Card
    # ======================================

    outer, frame = card(window)

    outer.pack(fill="both", expand=True, padx=20, pady=16)

    form = tk.Frame(frame, bg=CARD)

    form.pack(fill="x", padx=16, pady=(12, 6))

    # ======================================
    # Roll
    # ======================================

    field_label(form, "Student Roll").grid(row=0, column=0, padx=(0, 10), pady=10, sticky="w")

    roll_entry = styled_entry(form, width=16)

    roll_entry.grid(row=0, column=1, padx=(0, 30))

    # ======================================
    # Course
    # ======================================

    field_label(form, "Course").grid(row=0, column=2, padx=(0, 10), pady=10, sticky="w")

    course_combo = ttk.Combobox(form, width=32, state="readonly")

    course_combo.grid(row=0, column=3, padx=(0, 30))

    # ======================================
    # Marks
    # ======================================

    field_label(form, "Marks").grid(row=0, column=4, padx=(0, 10), pady=10, sticky="w")

    marks_entry = styled_entry(form, width=10)

    marks_entry.grid(row=0, column=5)

    # ======================================
    # Load Courses
    # ======================================

    course_dict = {}

    course_list = []

    for course in get_courses():

        code = course[0]

        name = course[1]

        course_dict[name] = code

        course_list.append(name)

    course_combo["values"] = course_list

    if course_list:

        course_combo.current(0)

    # ======================================
    # Buttons
    # ======================================

    button_row = tk.Frame(frame, bg=CARD)

    button_row.pack(fill="x", padx=16, pady=(4, 16))

    search_btn = make_button(button_row, "Search Student", None, kind="primary", width=16)
    add_btn = make_button(button_row, "Add Result", None, kind="success", width=16)
    update_btn = make_button(button_row, "Update Result", None, kind="warning", width=16)
    delete_btn = make_button(button_row, "Delete Result", None, kind="danger", width=16)

    search_btn.pack(side="left", padx=(0, 8))
    add_btn.pack(side="left", padx=8)
    update_btn.pack(side="left", padx=8)
    delete_btn.pack(side="left", padx=8)

    # ======================================
    # Results Table
    # ======================================

    table_frame = tk.Frame(frame, bg=CARD)

    table_frame.pack(fill="both", expand=True, padx=16, pady=(0, 8))

    tree = ttk.Treeview(
        table_frame,
        columns=("Course", "Code", "Credit", "Marks", "Grade"),
        show="headings",
        height=12
    )

    tree.heading("Course", text="Course Name")
    tree.heading("Code", text="Course Code")
    tree.heading("Credit", text="Credit")
    tree.heading("Marks", text="Marks")
    tree.heading("Grade", text="Grade")

    tree.column("Course", width=260)
    tree.column("Code", width=120, anchor="center")
    tree.column("Credit", width=80, anchor="center")
    tree.column("Marks", width=90, anchor="center")
    tree.column("Grade", width=90, anchor="center")

    scrollbar = ttk.Scrollbar(table_frame, orient="vertical", command=tree.yview)

    tree.configure(yscrollcommand=scrollbar.set)

    tree.pack(side="left", fill="both", expand=True)

    scrollbar.pack(side="right", fill="y")

    hint_label = tk.Label(
        frame,
        text="Rows with no marks yet show \u201cRunning\u201d — the course hasn't been graded for this student.",
        font=("Segoe UI", 8, "italic"),
        bg=CARD,
        fg=MUTED
    )

    hint_label.pack(anchor="w", padx=16, pady=(0, 14))

    # ======================================
    # Load Student Results
    # ======================================

    def load_results():

        tree.delete(*tree.get_children())

        roll = roll_entry.get().strip()

        if roll == "":
            return

        if not roll.isdigit():
            messagebox.showerror("Error", "Roll must be numeric.")
            return

        if not student_exists(int(roll)):
            messagebox.showerror("Error", "Student not found.")
            return

        rows = get_student_results(int(roll))

        for row in rows:

            course_name, course_code, credit, marks, grade = row

            if marks is None:
                marks = "Running"
                grade = "-"

            tree.insert("", "end", values=(course_name, course_code, credit, marks, grade))

    # ======================================
    # Add Result
    # ======================================

    def add_new_result():

        roll = roll_entry.get().strip()

        marks = marks_entry.get().strip()

        course_name = course_combo.get()

        if roll == "" or marks == "" or course_name == "":

            messagebox.showerror("Error", "Please complete all fields.")

            return

        if not roll.isdigit():

            messagebox.showerror("Error", "Invalid roll number.")

            return

        if not student_exists(int(roll)):

            messagebox.showerror("Error", "Student not found.")

            return

        if not marks.isdigit():

            messagebox.showerror("Error", "Invalid marks.")

            return

        marks = int(marks)

        if marks < 0 or marks > 100:

            messagebox.showerror("Error", "Marks must be between 0 and 100.")

            return

        course_code = course_dict[course_name]

        if result_exists(int(roll), course_code):

            messagebox.showerror("Duplicate", "Result already exists. Use Update instead.")

            return

        try:

            add_result(int(roll), course_code, marks)

            messagebox.showinfo("Success", "Result added successfully.")

            marks_entry.delete(0, tk.END)

            load_results()

        except Exception as e:

            messagebox.showerror("Database Error", str(e))

    # ======================================
    # Select Result
    # ======================================

    selected_course = None

    def select_result(event):

        nonlocal selected_course

        selected = tree.focus()

        if not selected:
            return

        values = tree.item(selected, "values")

        selected_course = values[1]

        course_name = values[0]

        marks = values[3]

        marks_entry.delete(0, tk.END)

        if marks != "Running":
            marks_entry.insert(0, marks)

        if course_name in course_list:
            course_combo.current(course_list.index(course_name))

    tree.bind("<<TreeviewSelect>>", select_result)

    # ======================================
    # Update Result
    # ======================================

    def update_selected_result():

        if selected_course is None:

            messagebox.showerror("Update", "Please select a result row first.")

            return

        roll = roll_entry.get().strip()

        marks = marks_entry.get().strip()

        if not roll.isdigit():

            messagebox.showerror("Update", "Roll must be numeric.")

            return

        if not marks.isdigit():

            messagebox.showerror("Update", "Marks must be numeric.")

            return

        marks = int(marks)

        if marks < 0 or marks > 100:

            messagebox.showerror("Update", "Marks must be between 0 and 100.")

            return

        update_result(int(roll), selected_course, marks)

        messagebox.showinfo("Success", "Result updated successfully.")

        load_results()

    # ======================================
    # Delete Result
    # ======================================

    def delete_selected_result():

        if selected_course is None:

            messagebox.showerror("Delete", "Please select a result row first.")

            return

        roll = roll_entry.get().strip()

        if not roll.isdigit():

            messagebox.showerror("Delete", "Roll must be numeric.")

            return

        answer = messagebox.askyesno("Delete", "Delete this result?")

        if not answer:
            return

        delete_result(int(roll), selected_course)

        messagebox.showinfo("Deleted", "Result deleted successfully.")

        load_results()

    # ======================================
    # Wire Up Commands
    # ======================================

    search_btn.config(command=load_results)
    add_btn.config(command=add_new_result)
    update_btn.config(command=update_selected_result)
    delete_btn.config(command=delete_selected_result)

    # ======================================
    # Keyboard Shortcuts
    # ======================================

    roll_entry.bind("<Return>", lambda e: load_results())

    marks_entry.bind("<Return>", lambda e: add_new_result())

    # ======================================
    # Status Bar
    # ======================================

    status_bar(window, text="Result Management")

    # ======================================
    # Startup
    # ======================================

    roll_entry.focus()
