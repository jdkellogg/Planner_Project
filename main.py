import tkinter as tk
from tkinter import ttk
from datetime import date

# MAIN WINDOW

root = tk.Tk()
root.title("Personal Plannner")
root.geometry("1000x650")

root.configure(bg="deep pink")

# -------------
# COLORS
# -------------

background_color = "deep pink"
sidebar_color = "light pink"
text_color = "black"
accent_color = "deep purple"
white = "white"

# -----
# SIDEBAR
# -----

sidebar = tk.Frame(
    root,
    bg=sidebar_color,
    width=200
)

sidebar.grid(
    row=0,
    column=0,
    sticky="ns"
)
sidebar.grid_propagate(False)

logo = tk.Label(
    sidebar,
    text="Daily Planner",
    font=("Helvetica", 16),
    bg=sidebar_color,
    fg=text_color
)

logo.pack(pady=30)

# -------
# MAIN CONTENT
# -------

main_frame = tk.Frame(
    root,
    bg=background_color
)

main_frame.grid(
    row=0,
    column=1,
    sticky="nsew",
    padx=30,
    pady=25
)

root.grid_columnconfigure(1, weight=1)
root.grid_rowconfigure(0, weight=1)

# -------
# HEADER
# -------

header_frame = tk.Frame(
    
)

# -------------------
# RUN APPLICATION
# -------------------

root.mainloop()