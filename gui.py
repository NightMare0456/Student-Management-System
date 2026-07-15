# ==========================================
# gui.py
# Main Admin / Staff Dashboard
# ==========================================

from course_management import open_course_management
from result_management import open_result_management

import tkinter as tk
from tkinter import ttk, messagebox
import sqlite3
import matplotlib.pyplot as plt

from database import (
    add_student,
    get_students,
    search_student,
    update_student,
    delete_student,
    live_search,
    get_dashboard_statistics,
    calculate_gpa,
    get_student_position,
    get_student_results,
    top_students,
    close_database
)

from theme import (
    INK,
    PAPER,
    CARD,
    GOLD,
    GOLD_DARK,
    SUCCESS,
    DANGER,
    MUTED,
    F_LABEL,
    apply_base_style,
    header_bar,
    card,
    styled_entry,
    field_label,
    make_button,
    stat_tile,
    status_bar
)


# ==========================================
# Main GUI
# ==========================================

def start_gui(role):

    window = tk.Tk()

    window.title("Student Management System")

    window.geometry("1350x780")

    window.resizable(True, True)

    apply_base_style(window)

    header_bar(
        window,
        "Student Management",
        subtitle="Roll, GPA & class standing at a glance",
        badge_text=role
    )

    # ==========================================
    # Main Frame
    # ==========================================

    main_frame = tk.Frame(window, bg=PAPER)

    main_frame.pack(fill="both", expand=True, padx=20, pady=16)

    # ==========================================
    # Left Card — Student Information
    # ==========================================

    left_outer, left_frame = card(main_frame, title="Student Information")

    left_outer.pack(side="left", fill="y", padx=(0, 14))

    form = tk.Frame(left_frame, bg=CARD)

    form.pack(fill="both", padx=16, pady=(4, 16))

    field_label(form, "Roll").grid(row=0, column=0, padx=(0, 10), pady=10, sticky="w")

    roll_entry = styled_entry(form, width=22)

    roll_entry.grid(row=0, column=1, pady=10)

    field_label(form, "Name").grid(row=1, column=0, padx=(0, 10), pady=10, sticky="w")

    name_entry = styled_entry(form, width=22)

    name_entry.grid(row=1, column=1, pady=10)

    # ==========================================
    # Action Buttons
    # ==========================================

    button_frame = tk.Frame(left_frame, bg=CARD)

    button_frame.pack(fill="x", padx=16, pady=(0, 10))

    add_btn = make_button(button_frame, "Add", None, kind="success", width=12)
    view_btn = make_button(button_frame, "View All", None, kind="primary", width=12)
    search_btn = make_button(button_frame, "Search", None, kind="gold", width=12)
    update_btn = make_button(button_frame, "Update", None, kind="warning", width=12)
    delete_btn = make_button(button_frame, "Delete", None, kind="danger", width=12)
    clear_btn = make_button(button_frame, "Clear", None, kind="neutral", width=12)

    add_btn.grid(row=0, column=0, padx=4, pady=5)
    view_btn.grid(row=0, column=1, padx=4, pady=5)
    search_btn.grid(row=1, column=0, padx=4, pady=5)
    update_btn.grid(row=1, column=1, padx=4, pady=5)
    delete_btn.grid(row=2, column=0, padx=4, pady=5)
    clear_btn.grid(row=2, column=1, padx=4, pady=5)

    found_label = tk.Label(
        left_frame,
        text="",
        font=("Segoe UI", 9, "bold"),
        bg=CARD,
        fg=MUTED
    )

    found_label.pack(pady=(0, 10))

    tk.Frame(left_frame, bg="#EAE6D8", height=1).pack(fill="x", padx=16, pady=(0, 14))

    nav_frame = tk.Frame(left_frame, bg=CARD)

    nav_frame.pack(fill="x", padx=16, pady=(0, 16))

    graph_btn = make_button(nav_frame, "Marks Leaderboard", None, kind="gold", width=24)
    course_btn = make_button(nav_frame, "Course Management", open_course_management, kind="dark", width=24)
    result_btn = make_button(nav_frame, "Result Management", open_result_management, kind="dark", width=24)
    logout_btn = make_button(nav_frame, "Logout", window.destroy, kind="danger", width=24)

    graph_btn.pack(fill="x", pady=4)
    course_btn.pack(fill="x", pady=4)
    result_btn.pack(fill="x", pady=4)
    logout_btn.pack(fill="x", pady=(16, 4))

    # ==========================================
    # Right Card — Student Records
    # ==========================================

    right_outer, right_frame = card(main_frame, title="Student Records")

    right_outer.pack(side="right", fill="both", expand=True)

    # ==========================================
    # Search Box
    # ==========================================

    search_row = tk.Frame(right_frame, bg=CARD)

    search_row.pack(fill="x", padx=16, pady=(6, 12))

    tk.Label(
        search_row,
        text="Search",
        font=F_LABEL,
        bg=CARD,
        fg=MUTED
    ).pack(side="left")

    search_entry = styled_entry(search_row, width=40)

    search_entry.pack(side="left", padx=10, ipady=4)

    # ==========================================
    # Dashboard Stat Tiles
    # ==========================================

    dashboard = tk.Frame(right_frame, bg=CARD)

    dashboard.pack(fill="x", padx=16, pady=(0, 14))

    for i in range(4):
        dashboard.grid_columnconfigure(i, weight=1)

    students_tile, students_value = stat_tile(dashboard, "Students", 0, color=INK)
    courses_tile, courses_value = stat_tile(dashboard, "Courses", 0, color=GOLD_DARK)
    results_tile, results_value = stat_tile(dashboard, "Results Recorded", 0, color=SUCCESS)
    average_tile, average_value = stat_tile(dashboard, "Average Marks", 0, color=DANGER)

    students_tile.grid(row=0, column=0, sticky="nsew", padx=6)
    courses_tile.grid(row=0, column=1, sticky="nsew", padx=6)
    results_tile.grid(row=0, column=2, sticky="nsew", padx=6)
    average_tile.grid(row=0, column=3, sticky="nsew", padx=6)

    # ==========================================
    # Tree Frame
    # ==========================================

    tree_frame = tk.Frame(right_frame, bg=CARD)

    tree_frame.pack(fill="both", expand=True, padx=16, pady=(0, 16))

    scroll_y = ttk.Scrollbar(tree_frame, orient="vertical")

    scroll_x = ttk.Scrollbar(tree_frame, orient="horizontal")

    tree = ttk.Treeview(
        tree_frame,
        columns=("Roll", "Name", "GPA", "Position", "Completed"),
        show="headings",
        yscrollcommand=scroll_y.set,
        xscrollcommand=scroll_x.set
    )

    scroll_y.config(command=tree.yview)
    scroll_x.config(command=tree.xview)

    tree.heading("Roll", text="Roll")
    tree.heading("Name", text="Name")
    tree.heading("GPA", text="GPA")
    tree.heading("Position", text="Class Position")
    tree.heading("Completed", text="Results Recorded")

    tree.column("Roll", width=90, anchor="center")
    tree.column("Name", width=260)
    tree.column("GPA", width=100, anchor="center")
    tree.column("Position", width=140, anchor="center")
    tree.column("Completed", width=160, anchor="center")

    scroll_y.pack(side="right", fill="y")
    scroll_x.pack(side="bottom", fill="x")
    tree.pack(fill="both", expand=True)

    # ==========================================
    # Helpers
    # ==========================================

    def clear():

        roll_entry.delete(0, tk.END)
        name_entry.delete(0, tk.END)

        roll_entry.focus()

    def update_dashboard():

        total_students, total_courses, total_results, avg_marks = get_dashboard_statistics()

        students_value.config(text=str(total_students))
        courses_value.config(text=str(total_courses))
        results_value.config(text=str(total_results))
        average_value.config(text=f"{avg_marks:.1f}")

    def populate_tree(students):
        """Fill the table with roll/name plus each student's computed
        GPA, class position, and number of results recorded."""

        tree.delete(*tree.get_children())

        for student in students:

            roll, name = student[0], student[1]

            gpa = calculate_gpa(roll)

            position = get_student_position(roll)

            completed = sum(
                1 for row in get_student_results(roll) if row[3] is not None
            )

            tree.insert(
                "",
                tk.END,
                values=(roll, name, f"{gpa:.2f}", position, completed)
            )

    # ==========================================
    # View Students
    # ==========================================

    def view():

        populate_tree(get_students())

        found_label.config(text="")

        update_dashboard()

    # ==========================================
    # Add Student
    # ==========================================

    def add():

        try:

            roll = int(roll_entry.get())

            name = name_entry.get().strip()

            if name == "":

                messagebox.showerror("Error", "Name cannot be empty!")

                return

            add_student(roll, name)

            messagebox.showinfo("Success", "Student Added Successfully!")

            clear()

            view()

        except sqlite3.IntegrityError:

            messagebox.showerror("Error", "Roll Number Already Exists!")

        except ValueError:

            messagebox.showerror("Error", "Roll must be numeric!")

    # ==========================================
    # Search Student
    # ==========================================

    def search():

        try:

            roll = int(roll_entry.get())

            student = search_student(roll)

            if student is None:

                messagebox.showinfo("Search", "Student Not Found!")

                return

            clear()

            roll_entry.insert(0, student[0])
            name_entry.insert(0, student[1])

            populate_tree([student])

        except ValueError:

            messagebox.showerror("Error", "Enter a valid Roll Number!")

    # ==========================================
    # Update Student
    # ==========================================

    def update():

        try:

            roll = int(roll_entry.get())

            name = name_entry.get().strip()

            if name == "":

                messagebox.showerror("Error", "Name cannot be empty!")

                return

            if search_student(roll):

                update_student(roll, name)

                messagebox.showinfo("Success", "Student Updated Successfully!")

                clear()

                view()

            else:

                messagebox.showerror("Error", "Student Not Found!")

        except ValueError:

            messagebox.showerror("Error", "Invalid Input!")

    # ==========================================
    # Delete Student
    # ==========================================

    def delete():

        try:

            roll = int(roll_entry.get())

            student = search_student(roll)

            if student is None:

                messagebox.showerror("Error", "Student Not Found!")

                return

            answer = messagebox.askyesno(
                "Delete",
                "Are you sure you want to delete this student?"
            )

            if answer:

                delete_student(roll)

                messagebox.showinfo("Deleted", "Student Deleted Successfully!")

                clear()

                view()

        except ValueError:

            messagebox.showerror("Error", "Enter a valid Roll Number!")

    # ==========================================
    # Live Search
    # ==========================================

    def live_search_gui(event=None):

        keyword = search_entry.get().strip()

        if keyword == "":
            view()
            return

        students = live_search(keyword)

        populate_tree(students)

        found_label.config(text=f"Found : {len(students)} Student(s)")

    # ==========================================
    # Select Student
    # ==========================================

    def select_student(event):

        selected = tree.focus()

        if selected == "":
            return

        values = tree.item(selected, "values")

        roll_entry.delete(0, tk.END)
        name_entry.delete(0, tk.END)

        roll_entry.insert(0, values[0])
        name_entry.insert(0, values[1])

    # ==========================================
    # Marks Leaderboard
    # ==========================================

    def show_graph():

        top = top_students(10)

        if len(top) == 0:

            messagebox.showinfo("Leaderboard", "No Results Recorded Yet!")

            return

        names = [f"{row[1]} ({row[0]})" for row in top]
        marks = [row[2] for row in top]

        highest = max(marks)

        colors = ["#C79A3E" if m == highest else "#2563AC" for m in marks]

        plt.figure(figsize=(10, 6))

        bars = plt.bar(names, marks, color=colors, width=0.6)

        plt.title("Top Students by Average Marks", fontsize=16, fontweight="bold")

        plt.xlabel("Student")
        plt.ylabel("Average Marks")

        plt.ylim(0, 100)

        plt.grid(axis="y", linestyle="--", alpha=0.4)

        for bar in bars:

            height = bar.get_height()

            plt.text(
                bar.get_x() + bar.get_width() / 2,
                height + 1,
                f"{height:.1f}",
                ha="center",
                fontsize=10
            )

        plt.xticks(rotation=20, ha="right")

        plt.tight_layout()

        plt.show()

    # ==========================================
    # Wire Up Commands
    # ==========================================

    add_btn.config(command=add)
    view_btn.config(command=view)
    search_btn.config(command=search)
    update_btn.config(command=update)
    delete_btn.config(command=delete)
    clear_btn.config(command=clear)
    graph_btn.config(command=show_graph)

    # ==========================================
    # Status Bar
    # ==========================================

    status_bar(window, text=f"Logged in as : {role.upper()}")

    # ==========================================
    # User Permission
    # ==========================================

    if role == "user":

        add_btn.config(state="disabled")
        update_btn.config(state="disabled")
        delete_btn.config(state="disabled")

    # ==========================================
    # Events
    # ==========================================

    tree.bind("<<TreeviewSelect>>", select_student)

    search_entry.bind("<KeyRelease>", live_search_gui)

    # ==========================================
    # Keyboard Navigation
    # ==========================================

    roll_entry.bind("<Return>", lambda e: name_entry.focus())

    name_entry.bind("<Return>", lambda e: add())

    # ==========================================
    # Startup
    # ==========================================

    roll_entry.focus()

    view()

    # ==========================================
    # Main Loop
    # ==========================================

    window.mainloop()

    close_database()
