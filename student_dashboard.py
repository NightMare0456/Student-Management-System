# ==========================================
# student_dashboard.py
# Student Result Management System
# ==========================================

import tkinter as tk
from tkinter import ttk
from tkinter import messagebox
import matplotlib.pyplot as plt
import csv
import datetime

from database import (
    search_student,
    get_student_results,
    calculate_gpa,
    get_student_position
)

from theme import (
    INK,
    PAPER,
    CARD,
    GOLD_DARK,
    SUCCESS,
    INFO,
    MUTED,
    F_LABEL,
    apply_base_style,
    header_bar,
    card,
    make_button,
    stat_tile,
    status_bar
)


# ==========================================
# Student Dashboard
# ==========================================

def start_student_dashboard(username):

    student = search_student(int(username))

    if student is None:

        messagebox.showerror("Student", "Student record not found!")

        return

    window = tk.Tk()

    window.title("Student Result Portal")

    window.geometry("1200x720")

    window.resizable(True, True)

    apply_base_style(window)

    header_bar(
        window,
        student[1],
        subtitle=f"Roll {student[0]} \u2014 Student Result Portal",
        badge_text="student"
    )

    # ==========================================
    # Main Frame
    # ==========================================

    main_frame = tk.Frame(window, bg=PAPER)

    main_frame.pack(fill="both", expand=True, padx=20, pady=16)

    # ==========================================
    # Left Panel — Profile
    # ==========================================

    left_outer, left_frame = card(main_frame, title="Student Profile")

    left_outer.pack(side="left", fill="y", padx=(0, 14))

    profile = tk.Frame(left_frame, bg=CARD)

    profile.pack(fill="x", padx=18, pady=(6, 10))

    tk.Label(
        profile,
        text=f"Roll",
        font=F_LABEL,
        bg=CARD,
        fg=MUTED
    ).pack(anchor="w", pady=(8, 0))

    tk.Label(
        profile,
        text=str(student[0]),
        font=("Georgia", 14, "bold"),
        bg=CARD,
        fg=INK
    ).pack(anchor="w")

    tk.Label(
        profile,
        text="Name",
        font=F_LABEL,
        bg=CARD,
        fg=MUTED
    ).pack(anchor="w", pady=(12, 0))

    tk.Label(
        profile,
        text=student[1],
        font=("Georgia", 14, "bold"),
        bg=CARD,
        fg=INK
    ).pack(anchor="w")

    # ==========================================
    # GPA / Position Tiles
    # ==========================================

    stats_frame = tk.Frame(left_frame, bg=CARD)

    stats_frame.pack(fill="x", padx=18, pady=(16, 10))

    stats_frame.grid_columnconfigure(0, weight=1)
    stats_frame.grid_columnconfigure(1, weight=1)

    gpa = calculate_gpa(student[0])

    gpa_tile, gpa_value = stat_tile(stats_frame, "GPA", f"{gpa:.2f}", color=SUCCESS)

    position = get_student_position(student[0])

    position_tile, position_value = stat_tile(stats_frame, "Class Position", position, color=INFO)

    gpa_tile.grid(row=0, column=0, sticky="nsew", padx=4, pady=4)
    position_tile.grid(row=0, column=1, sticky="nsew", padx=4, pady=4)

    results = get_student_results(student[0])

    registered_label = tk.Label(
        left_frame,
        text=f"Registered Courses : {len(results)}",
        font=F_LABEL,
        bg=CARD,
        fg=MUTED
    )

    registered_label.pack(anchor="w", padx=18, pady=(6, 20))

    # ==========================================
    # Logout Button
    # ==========================================

    logout_btn = make_button(
        left_frame,
        "Logout",
        window.destroy,
        kind="danger",
        width=20
    )

    logout_btn.pack(padx=18, pady=(0, 18), fill="x")

    # ==========================================
    # Right Panel — Academic Results
    # ==========================================

    right_outer, right_frame = card(main_frame, title="Academic Results")

    right_outer.pack(side="right", fill="both", expand=True)

    total_label = tk.Label(
        right_frame,
        text="",
        font=("Segoe UI", 11, "bold"),
        bg=CARD,
        fg=GOLD_DARK
    )

    total_label.pack(pady=(10, 8))

    # ==========================================
    # Result Table
    # ==========================================

    table_frame = tk.Frame(right_frame, bg=CARD)

    table_frame.pack(fill="both", expand=True, padx=16, pady=(0, 10))

    scroll_y = ttk.Scrollbar(table_frame)

    scroll_x = ttk.Scrollbar(table_frame, orient="horizontal")

    tree = ttk.Treeview(
        table_frame,
        columns=("Course", "Code", "Marks", "Grade", "Credit"),
        show="headings",
        yscrollcommand=scroll_y.set,
        xscrollcommand=scroll_x.set
    )

    tree.heading("Course", text="Course")
    tree.heading("Code", text="Course Code")
    tree.heading("Marks", text="Marks")
    tree.heading("Grade", text="Grade")
    tree.heading("Credit", text="Credit")

    tree.column("Course", width=250)
    tree.column("Code", width=120, anchor="center")
    tree.column("Marks", width=100, anchor="center")
    tree.column("Grade", width=100, anchor="center")
    tree.column("Credit", width=100, anchor="center")

    scroll_y.config(command=tree.yview)
    scroll_x.config(command=tree.xview)

    scroll_y.pack(side="right", fill="y")
    scroll_x.pack(side="bottom", fill="x")
    tree.pack(fill="both", expand=True)

    # ==========================================
    # Load Student Results
    # ==========================================

    def load_results():

        tree.delete(*tree.get_children())

        results = get_student_results(student[0])

        completed = 0

        for row in results:

            course_name, course_code, credit, marks, grade = row

            if marks is None:

                marks = "Running"
                grade = "-"

            else:

                completed += 1

            tree.insert("", tk.END, values=(course_name, course_code, marks, grade, credit))

        total_label.config(text=f"Completed Courses : {completed} / {len(results)}")

    # ==========================================
    # Performance Graph
    # ==========================================

    def show_graph():

        results = get_student_results(student[0])

        courses = []
        marks = []

        for row in results:

            if row[3] is not None:

                courses.append(row[1])
                marks.append(row[3])

        if len(courses) == 0:

            messagebox.showinfo("Graph", "No completed courses yet.")

            return

        plt.figure(figsize=(8, 5))

        plt.bar(courses, marks, color="#2563AC")

        plt.title(f"{student[1]}'s Performance")

        plt.xlabel("Course Code")
        plt.ylabel("Marks")

        plt.ylim(0, 100)

        plt.grid(axis="y", linestyle="--")

        for i, value in enumerate(marks):

            plt.text(i, value + 1, str(value), ha="center")

        plt.tight_layout()

        plt.show()

    # ==========================================
    # Export CSV
    # ==========================================

    def export_csv():

        filename = f"{student[0]}_result.csv"

        results = get_student_results(student[0])

        with open(filename, "w", newline="") as file:

            writer = csv.writer(file)

            writer.writerow(["Course", "Course Code", "Marks", "Grade", "Credit"])

            for row in results:

                course_name, course_code, credit, marks, grade = row

                if marks is None:

                    writer.writerow([course_name, course_code, "Running", "-", credit])

                else:

                    writer.writerow([course_name, course_code, marks, grade, credit])

        messagebox.showinfo("Export", f"CSV saved as\n{filename}")

    # ==========================================
    # Refresh Dashboard
    # ==========================================

    def refresh():

        load_results()

        gpa_value.config(text=f"{calculate_gpa(student[0]):.2f}")

        position_value.config(text=str(get_student_position(student[0])))

    # ==========================================
    # Load Data
    # ==========================================

    load_results()

    # ==========================================
    # Button Frame
    # ==========================================

    button_frame = tk.Frame(right_frame, bg=CARD)

    button_frame.pack(pady=(4, 16))

    graph_btn = make_button(button_frame, "Performance Graph", show_graph, kind="primary", width=18)
    export_btn = make_button(button_frame, "Export CSV", export_csv, kind="success", width=18)
    refresh_btn = make_button(button_frame, "Refresh", refresh, kind="warning", width=18)
    close_btn = make_button(button_frame, "Close", window.destroy, kind="neutral", width=18)

    graph_btn.grid(row=0, column=0, padx=5)
    export_btn.grid(row=0, column=1, padx=5)
    refresh_btn.grid(row=0, column=2, padx=5)
    close_btn.grid(row=0, column=3, padx=5)

    # ==========================================
    # Status Bar / Clock
    # ==========================================

    status = status_bar(window, text="")

    def update_clock():

        now = datetime.datetime.now()

        status.config(
            text=f"Logged in as Roll {student[0]}    |    {now.strftime('%d-%m-%Y %I:%M:%S %p')}"
        )

        window.after(1000, update_clock)

    update_clock()

    # ==========================================
    # Keyboard Shortcuts
    # ==========================================

    window.bind("<F5>", lambda e: refresh())

    window.bind("<Escape>", lambda e: window.destroy())

    # ==========================================
    # Focus
    # ==========================================

    tree.focus()

    # ==========================================
    # Main Loop
    # ==========================================

    window.mainloop()
