# ==========================================
# course_management.py
# ==========================================

import tkinter as tk
from tkinter import ttk
from tkinter import messagebox

from database import (
    add_course,
    get_courses,
    update_course,
    delete_course,
    course_exists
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
# Course Management
# ==========================================

def open_course_management():

    window = tk.Toplevel()

    window.title("Course Management")

    window.geometry("900x640")

    apply_base_style(window)

    header_bar(window, "Course Management", subtitle="Add, edit, and retire course listings")

    # ======================================
    # Main Card
    # ======================================

    outer, frame = card(window)

    outer.pack(fill="both", expand=True, padx=20, pady=16)

    form = tk.Frame(frame, bg=CARD)

    form.pack(fill="x", padx=16, pady=(12, 6))

    # ======================================
    # Course Code
    # ======================================

    field_label(form, "Course Code").grid(row=0, column=0, padx=(0, 10), pady=10, sticky="w")

    code_entry = styled_entry(form, width=20)

    code_entry.grid(row=0, column=1, padx=(0, 30))

    # ======================================
    # Course Name
    # ======================================

    field_label(form, "Course Name").grid(row=0, column=2, padx=(0, 10), pady=10, sticky="w")

    name_entry = styled_entry(form, width=28)

    name_entry.grid(row=0, column=3, padx=(0, 30))

    # ======================================
    # Credit
    # ======================================

    field_label(form, "Credit").grid(row=0, column=4, padx=(0, 10), pady=10, sticky="w")

    credit_entry = styled_entry(form, width=6)

    credit_entry.grid(row=0, column=5)

    # ======================================
    # Buttons
    # ======================================

    button_row = tk.Frame(frame, bg=CARD)

    button_row.pack(fill="x", padx=16, pady=(4, 16))

    add_btn = make_button(button_row, "Add", None, kind="success", width=12)
    update_btn = make_button(button_row, "Update", None, kind="warning", width=12)
    delete_btn = make_button(button_row, "Delete", None, kind="danger", width=12)
    search_btn = make_button(button_row, "Search", None, kind="primary", width=12)
    clear_btn = make_button(button_row, "Clear", None, kind="neutral", width=12)

    add_btn.pack(side="left", padx=(0, 8))
    update_btn.pack(side="left", padx=8)
    delete_btn.pack(side="left", padx=8)
    search_btn.pack(side="left", padx=8)
    clear_btn.pack(side="left", padx=8)

    # ======================================
    # Course Table
    # ======================================

    table_frame = tk.Frame(frame, bg=CARD)

    table_frame.pack(fill="both", expand=True, padx=16, pady=(0, 16))

    tree = ttk.Treeview(
        table_frame,
        columns=("Code", "Name", "Credit"),
        show="headings",
        height=14
    )

    tree.heading("Code", text="Course Code")
    tree.heading("Name", text="Course Name")
    tree.heading("Credit", text="Credit")

    tree.column("Code", width=160, anchor="center")
    tree.column("Name", width=420)
    tree.column("Credit", width=100, anchor="center")

    scrollbar = ttk.Scrollbar(table_frame, orient="vertical", command=tree.yview)

    tree.configure(yscrollcommand=scrollbar.set)

    tree.pack(side="left", fill="both", expand=True)

    scrollbar.pack(side="right", fill="y")

    count_label = tk.Label(
        frame,
        text="",
        font=F_LABEL,
        bg=CARD,
        fg=MUTED
    )

    count_label.pack(anchor="w", padx=16, pady=(0, 14))

    # ======================================
    # Load Courses
    # ======================================

    def load_courses():

        tree.delete(*tree.get_children())

        courses = get_courses()

        for course in courses:

            tree.insert("", "end", values=course)

        count_label.config(text=f"{len(courses)} course(s) on file")

    # ======================================
    # Clear Fields
    # ======================================

    def clear_fields():

        code_entry.delete(0, tk.END)
        name_entry.delete(0, tk.END)
        credit_entry.delete(0, tk.END)

        code_entry.focus()

    # ======================================
    # Select Course
    # ======================================

    def select_course(event):

        selected = tree.focus()

        if not selected:
            return

        values = tree.item(selected, "values")

        clear_fields()

        code_entry.insert(0, values[0])
        name_entry.insert(0, values[1])
        credit_entry.insert(0, values[2])

    tree.bind("<<TreeviewSelect>>", select_course)

    # ======================================
    # Add Course
    # ======================================

    def add_new_course():

        code = code_entry.get().strip().upper()

        name = name_entry.get().strip()

        credit = credit_entry.get().strip()

        if code == "" or name == "" or credit == "":

            messagebox.showerror("Error", "Please fill all fields.")

            return

        if not credit.isdigit():

            messagebox.showerror("Error", "Credit must be numeric.")

            return

        if course_exists(code):

            messagebox.showerror("Duplicate", "Course already exists.")

            return

        add_course(code, name, int(credit))

        messagebox.showinfo("Success", "Course added successfully.")

        clear_fields()

        load_courses()

    # ======================================
    # Update Course
    # ======================================

    def update_selected_course():

        code = code_entry.get().strip().upper()

        name = name_entry.get().strip()

        credit = credit_entry.get().strip()

        if code == "" or name == "" or credit == "":

            messagebox.showerror("Error", "Please fill all fields.")

            return

        if not credit.isdigit():

            messagebox.showerror("Error", "Credit must be numeric.")

            return

        if not course_exists(code):

            messagebox.showerror("Error", "Course not found.")

            return

        update_course(code, name, int(credit))

        messagebox.showinfo("Success", "Course updated successfully.")

        load_courses()

    # ======================================
    # Delete Course
    # ======================================

    def delete_selected_course():

        code = code_entry.get().strip().upper()

        if code == "":

            messagebox.showerror("Error", "Select a course.")

            return

        answer = messagebox.askyesno("Delete", "Delete this course?")

        if not answer:
            return

        delete_course(code)

        messagebox.showinfo("Deleted", "Course deleted successfully.")

        clear_fields()

        load_courses()

    # ======================================
    # Search Course
    # ======================================

    def search_course():

        keyword = code_entry.get().strip().lower()

        tree.delete(*tree.get_children())

        matches = 0

        for course in get_courses():

            if (keyword in course[0].lower()) or (keyword in course[1].lower()):

                tree.insert("", "end", values=course)

                matches += 1

        count_label.config(text=f"{matches} course(s) matched")

    # ======================================
    # Wire Up Commands
    # ======================================

    add_btn.config(command=add_new_course)
    update_btn.config(command=update_selected_course)
    delete_btn.config(command=delete_selected_course)
    search_btn.config(command=search_course)
    clear_btn.config(command=clear_fields)

    # ======================================
    # Keyboard Shortcuts
    # ======================================

    code_entry.bind("<Return>", lambda e: name_entry.focus())
    name_entry.bind("<Return>", lambda e: credit_entry.focus())
    credit_entry.bind("<Return>", lambda e: add_new_course())

    # ======================================
    # Status Bar
    # ======================================

    status_bar(window, text="Course Management")

    # ======================================
    # Startup
    # ======================================

    load_courses()

    code_entry.focus()
