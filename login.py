# ==========================================
# login.py
# Student Result Management System
# ==========================================

import tkinter as tk
from tkinter import messagebox

from database import login_user
from gui import start_gui
from student_dashboard import start_student_dashboard

from theme import (
    INK,
    PAPER,
    CARD,
    BORDER,
    MUTED,
    GOLD,
    F_TITLE,
    F_SUBTITLE,
    F_LABEL,
    F_STATUS,
    apply_base_style,
    header_bar,
    card,
    styled_entry,
    make_button
)


# ==========================================
# Login Window
# ==========================================

def start_login():

    window = tk.Tk()

    window.title("Student Result Management System")

    window.geometry("480x560")

    window.resizable(False, False)

    apply_base_style(window)

    header_bar(
        window,
        "Result Portal",
        subtitle="Student Result Management System"
    )

    # ======================================
    # Login Card
    # ======================================

    outer, inner = card(window, title="Sign In")

    outer.pack(
        padx=40,
        pady=30,
        fill="both",
        expand=True
    )

    form = tk.Frame(inner, bg=CARD)

    form.pack(fill="both", expand=True, padx=30, pady=20)

    # ======================================
    # Username
    # ======================================

    tk.Label(
        form,
        text="Username",
        font=F_LABEL,
        bg=CARD,
        fg=MUTED
    ).pack(anchor="w", pady=(10, 4))

    username_entry = styled_entry(form, width=32)

    username_entry.pack(fill="x", ipady=6)

    # ======================================
    # Password
    # ======================================

    tk.Label(
        form,
        text="Password",
        font=F_LABEL,
        bg=CARD,
        fg=MUTED
    ).pack(anchor="w", pady=(20, 4))

    password_entry = styled_entry(form, width=32, show="•")

    password_entry.pack(fill="x", ipady=6)

    # ======================================
    # Hint
    # ======================================

    tk.Label(
        form,
        text="Students sign in with their roll number as username.",
        font=("Segoe UI", 8, "italic"),
        bg=CARD,
        fg=MUTED,
        wraplength=280,
        justify="left"
    ).pack(anchor="w", pady=(10, 0))

    # ======================================
    # Login Function
    # ======================================

    def login():

        username = username_entry.get().strip()

        password = password_entry.get().strip()

        if username == "" or password == "":

            messagebox.showerror(
                "Login",
                "Enter Username and Password"
            )

            return

        result = login_user(username, password)

        if result is None:

            messagebox.showerror(
                "Login",
                "Invalid Username or Password"
            )

            return

        role = result[0]

        # ==================================
        # Admin / User Login
        # ==================================

        if role in ("admin", "user"):

            window.destroy()

            start_gui(role)

        # ==================================
        # Student Login
        # ==================================

        elif role == "student":

            window.destroy()

            start_student_dashboard(int(username))

        else:

            messagebox.showerror(
                "Login",
                "Unknown User Role!"
            )

    # ======================================
    # Buttons
    # ======================================

    button_row = tk.Frame(form, bg=CARD)

    button_row.pack(fill="x", pady=(26, 0))

    login_btn = make_button(
        button_row,
        "Sign In",
        login,
        kind="primary",
        width=14
    )

    login_btn.pack(side="left", expand=True, fill="x", ipady=4, padx=(0, 6))

    exit_btn = make_button(
        button_row,
        "Exit",
        window.destroy,
        kind="neutral",
        width=14
    )

    exit_btn.pack(side="left", expand=True, fill="x", ipady=4, padx=(6, 0))

    # ======================================
    # Footer
    # ======================================

    tk.Label(
        window,
        text="© 2026 Student Result Management System",
        font=F_STATUS,
        bg=PAPER,
        fg=MUTED
    ).pack(pady=(0, 14))

    # ======================================
    # Enter Key + Focus
    # ======================================

    username_entry.bind("<Return>", lambda e: password_entry.focus())

    password_entry.bind("<Return>", lambda e: login())

    username_entry.focus()

    window.mainloop()


# ==========================================
# Start Program
# ==========================================

if __name__ == "__main__":

    start_login()
