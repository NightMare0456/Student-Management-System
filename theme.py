# ==========================================
# theme.py
# Shared visual design system for the
# Student Result Management System
#
# Every window in the app pulls its colors,
# fonts, and common widgets from here so the
# whole application feels like one product
# instead of five separate screens.
# ==========================================

import tkinter as tk
from tkinter import ttk

# ==========================================
# Palette
# ==========================================
# An academic, ledger-inspired palette: deep
# ink navy + parchment paper + a muted gold
# for accents (transcripts, honors, seals).

INK        = "#101B33"   # header bars, primary text
SLATE      = "#22314F"   # sidebars, table headings, footer
PAPER      = "#F5F3EC"   # app background
CARD       = "#FFFFFF"   # panels / cards
BORDER     = "#DEDACB"   # hairline borders on paper
MUTED      = "#5B6472"   # secondary text

GOLD       = "#C79A3E"   # signature accent
GOLD_DARK  = "#A97F2E"

SUCCESS,  SUCCESS_D  = "#2F8558", "#256E48"
DANGER,   DANGER_D   = "#C0392B", "#A5301F"
INFO,     INFO_D     = "#2563AC", "#1E4F87"
WARNING,  WARNING_D  = "#B7791F", "#96620F"
NEUTRAL,  NEUTRAL_D  = "#5B6472", "#454C58"

# ==========================================
# Type
# ==========================================
# A serif display face (institutional, like a
# transcript header) paired with a clean sans
# for data-dense entry and tables.

DISPLAY_FONT = "Georgia"
BODY_FONT    = "Segoe UI"
DATA_FONT    = "Consolas"

F_TITLE      = (DISPLAY_FONT, 22, "bold")
F_SUBTITLE   = (DISPLAY_FONT, 12, "italic")
F_SECTION    = (BODY_FONT, 10, "bold")
F_LABEL      = (BODY_FONT, 10)
F_ENTRY      = (BODY_FONT, 10)
F_BUTTON     = (BODY_FONT, 10, "bold")
F_TABLE      = (DATA_FONT, 10)
F_TABLE_HEAD = (BODY_FONT, 10, "bold")
F_STATUS     = (BODY_FONT, 9)
F_BADGE      = (BODY_FONT, 9, "bold")
F_STAT_VALUE = (DISPLAY_FONT, 18, "bold")
F_STAT_LABEL = (BODY_FONT, 9)

BUTTON_KINDS = {
    "primary": (INFO, INFO_D),
    "success": (SUCCESS, SUCCESS_D),
    "danger":  (DANGER, DANGER_D),
    "warning": (WARNING, WARNING_D),
    "neutral": (NEUTRAL, NEUTRAL_D),
    "gold":    (GOLD, GOLD_DARK),
    "dark":    (INK, "#000000"),
}


# ==========================================
# ttk Style (Treeview, Combobox, Scrollbars)
# ==========================================

def apply_base_style(window):
    """Call once per Tk root / Toplevel to make ttk widgets match the theme."""

    window.configure(bg=PAPER)

    style = ttk.Style(window)

    try:
        style.theme_use("clam")
    except tk.TclError:
        pass

    style.configure(
        "Treeview",
        background=CARD,
        fieldbackground=CARD,
        foreground=INK,
        font=F_TABLE,
        rowheight=30,
        borderwidth=0
    )

    style.map(
        "Treeview",
        background=[("selected", INFO)],
        foreground=[("selected", "#FFFFFF")]
    )

    style.configure(
        "Treeview.Heading",
        background=SLATE,
        foreground="#FFFFFF",
        font=F_TABLE_HEAD,
        relief="flat",
        padding=(8, 8)
    )

    style.map(
        "Treeview.Heading",
        background=[("active", INK)]
    )

    style.configure(
        "TCombobox",
        fieldbackground=CARD,
        background=CARD,
        foreground=INK,
        arrowcolor=SLATE,
        bordercolor=BORDER
    )

    for orient in ("Vertical.TScrollbar", "Horizontal.TScrollbar"):

        style.configure(
            orient,
            background=BORDER,
            troughcolor=PAPER,
            bordercolor=PAPER,
            arrowcolor=SLATE,
            relief="flat"
        )

    return style


# ==========================================
# Header Bar (signature element)
# ==========================================
# A navy ribbon with a thin gold rule beneath
# it, used at the top of every window in the
# app so the product reads as one identity.

def header_bar(window, title, subtitle=None, badge_text=None):

    bar = tk.Frame(window, bg=INK)
    bar.pack(fill="x", side="top")

    inner = tk.Frame(bar, bg=INK)
    inner.pack(fill="x", padx=25, pady=(16, 6 if subtitle else 16))

    tk.Label(
        inner,
        text=title,
        font=F_TITLE,
        bg=INK,
        fg="#FFFFFF"
    ).pack(side="left")

    badge_label = None

    if badge_text:
        badge_label = tk.Label(
            inner,
            text=badge_text.upper(),
            font=F_BADGE,
            bg=GOLD,
            fg=INK,
            padx=10,
            pady=3
        )
        badge_label.pack(side="right")

    if subtitle:
        tk.Label(
            bar,
            text=subtitle,
            font=F_SUBTITLE,
            bg=INK,
            fg="#B9C0D4"
        ).pack(anchor="w", padx=25, pady=(0, 14))

    tk.Frame(window, bg=GOLD, height=3).pack(fill="x", side="top")

    return bar, badge_label


# ==========================================
# Card Panel
# ==========================================

def card(parent, title=None):
    """A clean bordered panel. Returns (outer, inner) — pack/grid content into inner."""

    outer = tk.Frame(parent, bg=BORDER)
    inner = tk.Frame(outer, bg=CARD)
    inner.pack(fill="both", expand=True, padx=1, pady=1)

    if title:

        tk.Label(
            inner,
            text=title.upper(),
            font=F_SECTION,
            bg=CARD,
            fg=GOLD_DARK,
            anchor="w"
        ).pack(fill="x", padx=16, pady=(14, 6))

        tk.Frame(inner, bg=BORDER, height=1).pack(fill="x", padx=16)

    return outer, inner


# ==========================================
# Buttons
# ==========================================

def make_button(parent, text, command, kind="primary", width=14):

    base, hover = BUTTON_KINDS.get(kind, BUTTON_KINDS["primary"])

    btn = tk.Button(
        parent,
        text=text,
        command=command,
        width=width,
        bg=base,
        fg="#FFFFFF",
        activebackground=hover,
        activeforeground="#FFFFFF",
        disabledforeground="#AEB4C0",
        font=F_BUTTON,
        relief="flat",
        bd=0,
        cursor="hand2",
        padx=6,
        pady=8
    )

    def _enter(event):
        if btn["state"] != "disabled":
            btn.config(bg=hover)

    def _leave(event):
        if btn["state"] != "disabled":
            btn.config(bg=base)

    btn.bind("<Enter>", _enter)
    btn.bind("<Leave>", _leave)

    return btn


# ==========================================
# Form Fields
# ==========================================

def styled_entry(parent, width=28, **kwargs):

    return tk.Entry(
        parent,
        width=width,
        font=F_ENTRY,
        bg="#FFFFFF",
        fg=INK,
        relief="solid",
        bd=1,
        highlightthickness=1,
        highlightbackground=BORDER,
        highlightcolor=INFO,
        insertbackground=INK,
        **kwargs
    )


def field_label(parent, text):

    return tk.Label(
        parent,
        text=text,
        font=F_LABEL,
        bg=CARD,
        fg=MUTED,
        anchor="w"
    )


# ==========================================
# Stat Tile (for dashboards)
# ==========================================

def stat_tile(parent, label, value, color=INK):

    outer, inner = card(parent)

    tk.Label(
        inner,
        text=str(value),
        font=F_STAT_VALUE,
        bg=CARD,
        fg=color
    ).pack(padx=18, pady=(12, 0))

    value_label = inner.winfo_children()[-1]

    tk.Label(
        inner,
        text=label.upper(),
        font=F_STAT_LABEL,
        bg=CARD,
        fg=MUTED
    ).pack(padx=18, pady=(0, 12))

    return outer, value_label


# ==========================================
# Status Bar
# ==========================================

def status_bar(window, text=""):

    bar = tk.Label(
        window,
        text=text,
        anchor="w",
        font=F_STATUS,
        bg=SLATE,
        fg="#D7DBE5",
        padx=14,
        pady=7
    )

    bar.pack(side="bottom", fill="x")

    return bar
