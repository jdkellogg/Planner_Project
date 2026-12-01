import tkinter as tk
from tkinter import ttk
from datetime import date



# -----------
# MAIN WINDOW
# -----------
root = tk.Tk()
root.geometry("1000x650")
root.configure(bg="ivory2")

# -----------
# HEADER
# -----------
header = tk.Frame(
    root,
    bg="mediumpurple1",
    width=900,
    height=80
)
header.grid_propagate(False)  # Prevents the frame from resizing to fit its contents
header.pack(side="top", fill="x") # Header frame is placed at the top of the window and fills the width
# TITLE
title = tk.Label(
    header,
    text = "p e r s o n a l      p l a n n e r",
    bg = "mediumpurple1",
    fg = "gray1",
    font = "newspaper 30 bold"
)
title.pack(pady=10, fill="x")  # Adds padding above and below the title
# SUBTITLE
subtitle = tk.Label(
    header,
    text = "a little space to organize your life",
    bg = "mediumpurple1",
    fg = "gray1",
    font = "newspaper 15 italic"
)
subtitle.pack(side="bottom")  # Adds padding above and below the subtitle

# -----------
# BODY
# -----------
body = tk.Frame(
    root,
    bg="ivory2",
    width=900,
    height=570
)
body.grid_propagate(False)  # Prevents the frame from resizing to fit its contents
body.pack(side="bottom", fill="both", expand=True)  # Body frame is placed at the bottom of the window and fills the remaining space
# SIDEBAR
sidebar = tk.Frame(
    body,
    bg="black",
    width=150,
    height=570
)
sidebar.grid_propagate(False)
sidebar.pack(side="left", fill="both", expand=True)
# MAIN
main = tk.Frame(
    body,
    bg="deep pink",
    width=700,
    height=570
)
main.grid_propagate(False)
main.pack(side="right", fill="both", expand=True)

root.mainloop()
