import tkinter as tk
from tkinter import ttk
from datetime import date

main_color = "peachpuff"
accent1_color = "deep pink"
accent2_color = "light pink"

# -----------
# WHOLE WINDOW
# -----------
root = tk.Tk()
root.geometry("1000x650")
root.configure(bg="old lace")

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
    font = "newspaper 45 bold"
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
body.pack_propagate(False)  # Prevents the frame from resizing to fit its contents
body.pack(side="bottom", fill="both", expand=True)  # Body frame is placed at the bottom of the window and fills the remaining space
# SIDEBAR
sidebar = tk.Frame(
    body,
    bg="gray20",
    width=150,
    height=570
)
sidebar.pack_propagate(False)
sidebar.pack(side="left", fill="both", expand=True)
sidebar_title = tk.Label(
    sidebar,
    text = "Y O U R  P L A N S",
    bg = "gray20",
    fg = "white",
    font = "newspaper 15 bold"
)
sidebar_title.pack(pady=10)
daily = tk.Button(
    sidebar,
    text = "~ Daily Planner",
    fg = "pink",
    font = "newspaper 15 bold",
    relief = "flat"
)
daily.pack(pady=5, anchor="w", padx=5)
# MAIN
main = tk.Frame(
    body,
    bg="deep pink",
    width=700,
    height=570
)
main.pack_propagate(False)
main.pack(side="right", fill="both", expand=True)
# OVERVIEW (Amount of tasks, events, and notes)
overview_frame = tk.Frame(
    main,
    bg="yellow",
    width=725,
    height=70
)
overview_frame.pack_propagate(False)
overview_frame.pack(pady=5)
overview_date = tk.Label(
    overview_frame,
    text = date.today().strftime("%A, %B %d, %Y"),
    bg = "yellow",
    fg = "gray1",
    font = "newspaper 20 bold"
)
overview_date.pack(side = "top", pady=5, anchor="w", padx=5)
# SCHEDULE (Calendar, tasks, events, and notes)
schedule_frame = tk.Frame(
    main,
    bg="light pink",
    width=700,
    height=500
)
schedule_frame.pack_propagate(False)
schedule_frame.pack(pady=5)
root.mainloop()
