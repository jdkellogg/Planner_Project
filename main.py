import tkinter as tk
from tkinter import ttk
from datetime import date

# MAIN WINDOW

root = tk.Tk()
root.title("Personal Plannner")
root.geometry("1000x650")

root.configure(bg="hot pink")

# -------------
# COLORS
# -------------

background_color = "hot pink"
sidebar_color = "#E8E0F0"


# -----
# SIDEBAR
# -----

sidebar = tk.Frame(
    root,
    bg=sidebar_color,
    width=200
)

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


# -------------------
# RUN APPLICATION
# -------------------

root.mainloop()