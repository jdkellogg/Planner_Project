import tkinter as tk
from datetime import date
from datetime import time


# ------------
# COLOR VARIABLES
# ------------
background_color = "old lace"
main_color = "purple"
accent1_color = "mediumpurple2"
accent2_color = "mediumpurple3"

# -----------
# ROOT WINDOW
# -----------
root = tk.Tk()
root.geometry("1000x650")
root.configure(bg= background_color)

# -----------
# ROOT WINDOW HEADER
# -----------
header = tk.Frame(
    root,
    bg= background_color,
    width=900,
    height=80
)
header.grid_propagate(False)  # Prevents the frame from resizing to fit its contents
header.pack(side="top", fill="x") # Header frame is placed at the top of the window and fills the width
# TITLE
title = tk.Label(
    header,
    text = "p e r s o n a l      p l a n n e r",
    bg = accent1_color,
    fg = "gray1",
    font = "newspaper 45 bold"
)
title.pack(pady=10)  # Adds padding above and below the title
# SUBTITLE
subtitle = tk.Label(
    header,
    text = "a little space to organize your life",
    bg = accent2_color,
    fg = "gray1",
    font = "newspaper 15 italic"
)
subtitle.pack(side="bottom")  # Adds padding above and below the subtitle

# -----------
# ROOT WINDOW BODY
# -----------
body = tk.Frame(
    root,
    bg=background_color,
    width=900,
    height=570
)
body.pack_propagate(False)  # Prevents the frame from resizing to fit its contents
body.pack(side="bottom", fill="both", expand=True)  # Body frame is placed at the bottom of the window and fills the remaining space
# SIDEBAR
sidebar = tk.Frame(
    body,
    bg=background_color,
    width=150,
    height=570
)
sidebar.pack_propagate(False)
sidebar.pack(side="left", fill="both", expand=True)
sidebar_title = tk.Label(
    sidebar,
    text = "Y O U R  P L A N S",
    bg = accent1_color,
    fg = "white",
    font = "newspaper 15 bold"
)
sidebar_title.pack(pady=10)
def show_daily():
    print("Daily Planner button clicked")
daily = tk.Button(
    sidebar,
    text = "~ Daily Planner",
    bg = accent1_color,
    fg = "pink",
    font = "newspaper 15 bold",
    relief = "flat",
    command = show_daily
)
daily.pack(pady=5, anchor="w", padx=5)
tasks = tk.Button(
    sidebar,
    text = "~ Tasks",
    fg = "pink",
    font = "newspaper 15 bold",
    relief = "flat"
)
tasks.pack(pady=5, anchor="w", padx=5)
goals = tk.Button(
    sidebar,
    text = "~ Goals",
    fg = "pink",
    font = "newspaper 15 bold",
    relief = "flat"
)
goals.pack(pady=5, anchor="w", padx=5)
# MAIN
main = tk.Frame(
    body,
    bg=background_color,
    width=700,
    height=570
)
main.pack_propagate(False)
main.pack(side="right", fill="both", expand=True)
# OVERVIEW (Amount of tasks, events, and notes)
overview_frame = tk.Frame(
    main,
    bg=accent1_color,
    width=725,
    height=70
)
overview_frame.pack_propagate(False)
overview_frame.pack(pady=5)
overview_date = tk.Label(
    overview_frame,
    text = date.today().strftime("%A, %B %d, %Y"),
    bg = accent1_color,
    fg = "gray1",
    font = "newspaper 20 bold"
)
overview_date.pack(side = "top", pady=5, anchor="w", padx=5)
overview_time = tk.Label(
    overview_frame,
    text = date.today().strftime("%I:%M %p"),
    bg = accent1_color,
    fg = "gray1",
    font = "newspaper 15 bold"
)
overview_time.pack(side= "top", pady=5, anchor="e", padx=5)
# SCHEDULE (Calendar, tasks, events, and notes)
schedule_frame = tk.Frame(
    main,
    bg=main_color,
    width=700,
    height=500
)
schedule_frame.pack_propagate(False)
schedule_frame.pack(pady=5)
schedule_title = tk.Label(
    schedule_frame,
    text = "S C H E D U L E",
    bg = accent1_color,
    fg = "gray1",
    font = "newspaper 20 bold"
)
schedule_title.pack(pady=10)

# -----------
# ADD ACTIVITY WINDOW
# -----------
def add_activity_window():
    add_activity = tk.Toplevel(root)
    add_activity.geometry("400x300")
    add_activity.title("Add Activity")
    acivity_label = tk.Label(
        add_activity,
        text = "Add Activity",
        font = "newspaper 20 bold"
    )
    acivity_label.pack(pady=10)
    activity_entry = tk.Entry(
        add_activity,
        font = "newspaper 15"
    )
    activity_entry.pack(pady=10)
    def save_activity():
        activity = activity_entry.get()
        print(f"Activity saved: {activity}")
        add_activity.destroy()  # Close the add activity window after saving
    save_button = tk.Button(
        add_activity,
        text = "Save",
        font = "newspaper 15 bold",
        command = save_activity
    )
    save_button.pack(pady=10)
add_activity_button = tk.Button(
    schedule_frame,
    text = "+ Add Activity",
    fg = "gray1",
    font = "newspaper 15 bold",
    relief = "flat",
    command = add_activity_window
)
add_activity_button.pack(side = "top", anchor="e", pady=5)




root.mainloop()