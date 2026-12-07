import tkinter as tk
from tkinter import *
from tkinter import ttk

from datetime import date
from datetime import datetime
# ------------
# COLOR VARIABLES
# ------------
background_color = "#F7F3EC" # Warm white
main_color = "#FFFFFF" # White workspace"
accent1_color = "#E6D9F2" # Soft lavender
accent2_color = "#C4AED8" # Muted purple
accent3_color = "#9275AD" # Mauve
text_color = "#45364F" # Deep grayish purple
# -----------
# OTHER VARIABLES
# -----------
default_font = ("Georgia")
current_date = date.today()
current_time = datetime.now()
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
    text = "personal planner",
    bg = background_color,
    fg = text_color,
    font = (default_font, 32, "bold")
)
title.pack(pady=10)  # Adds padding above and below the title
# SUBTITLE
subtitle = tk.Label(
    header,
    text = "a little space to organize your life",
    bg = background_color,
    fg = accent3_color,
    font = (default_font, 15, "italic")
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
# -----------
# SIDEBAR
# ----------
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
    font = (default_font, 15, "bold")
)
sidebar_title.pack(pady=10)
# ----------
# SIDEBAR BUTTONS
# ----------
def show_daily():
    print("Daily Planner button clicked")
daily = tk.Button(
    sidebar,
    text = "~ Daily Planner",
    bg = accent1_color,
    fg = text_color,
    font = (default_font, 15, "bold"),
    relief = "flat",
    activebackground = accent2_color,
    activeforeground = text_color,
    command = show_daily
)
daily.pack(pady=5, anchor="w", padx=5)
tasks = tk.Button(
    sidebar,
    text = "~ Tasks",
    fg = text_color,
    font = (default_font, 15, "bold"),
    relief = "flat",
    activebackground = accent2_color,
    activeforeground = text_color
)
tasks.pack(pady=5, anchor="w", padx=5)
goals = tk.Button(
    sidebar,
    text = "~ Goals",
    fg = text_color,
    font = (default_font, 15, "bold"),
    relief = "flat",
    activebackground = accent2_color,
    activeforeground = text_color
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
# -----------
# OVERVIEW (Amount of tasks, events, and notes)
# ----------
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
    font = (default_font, 20, "bold")
)
overview_date.pack(side = "top", pady=5, anchor="w", padx=5)
overview_time = tk.Label(
    overview_frame,
    text = datetime.now().strftime("%I:%M %p"),
    bg = accent1_color,
    fg = "gray1",
    font = (default_font, 15, "bold")
)
overview_time.pack(side= "top", pady=5, anchor="e", padx=5)
# -----------
# SCHEDULE (Calendar, tasks, events, and notes)
# -----------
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
    font = (default_font, 20, "bold")
)
schedule_title.pack(pady=10)
# Scrollable timeline canvas
timeline = tk.Canvas(
    schedule_frame,
    bg = accent1_color,
    width = 700,
    height = 1140,
    borderwidth = 0,
    highlightthickness = 0
)
timeline.pack(side = "top", fill = "both", expand = True)
# Scrollbar
scrollbar = tk.Scrollbar(
    schedule_frame,
    orient = "vertical",
    command = timeline.yview
)
scrollbar.pack(side = "right", fill = "y")
timeline.pack(side = "left", fill = "both", expand = True)
timeline.configure(yscrollcommand = scrollbar.set, scrollregion = (0, 0, 700,1140))
for minute in range(0, 1141, 15):
    y_position = minute
    timeline.create_line(
        60, y_position,
        700, y_position,
        fill = accent2_color,
        width = 1
    )
# -----------
# ADD ACTIVITY FUNCTION
# -----------
activities = [] # List to store activities
def add_activity(activity, start_time, end_time, category): # Function to add an activity to the list of activities
    activity = {
        "activity": activity,
        "start_time": start_time,
        "end_time": end_time,
        "category": category
}
    activities.append(activity)
# -----------
# ADD ACTIVITY WINDOW
# -----------
def add_activity_window(): # Function to create a new window for adding an activity
    activity_window = tk.Toplevel(root) # Creates a child window of the parent window (root)
    activity_window.geometry("500x400") 
    activity_window.title("Add Activity")
    activity_label = tk.Label( # Label widget
        activity_window,
        text = "Add Activity",
        font = (default_font, 20, "bold")
    )
    activity_label.pack(pady=10) 
    activity_entry = tk.Entry(
        activity_window,
        font = (default_font, 15)
    )
    activity_entry.pack(pady=10)
    start_time_entry = tk.Entry(
        activity_window,
        font = (default_font, 15)
    )
    start_time_entry.pack(pady=10)
    end_time_entry = tk.Entry(
        activity_window,
        font = (default_font, 15)
    )
    end_time_entry.pack(pady=10)
    category_entry = tk.Entry(
        activity_window,
        font = (default_font, 15)
    )
    category_entry.pack(pady=10)
    def save_activity():
        activity = activity_entry.get()
        start_time = start_time_entry.get()
        end_time = end_time_entry.get()
        category = category_entry.get()

        add_activity(activity, start_time, end_time, category)
        print(activities)
        activity_window.destroy()  # Close the add activity window after saving
    save_button = tk.Button(
        activity_window,
        text = "Save",
        font = (default_font, 15, "bold"),
        command = save_activity
    )
    save_button.pack(pady=10)
# -----------
# ADD ACTIVITY BUTTON
# -----------
add_activity_button = tk.Button(
    schedule_frame,
    text = "+ Add Activity",
    bg = accent3_color,
    fg = text_color,
    activebackground = main_color,
    activeforeground = main_color,
    font = (default_font, 15, "bold"),
    relief = "flat",
    bd = 0,
    highlightthickness = 0,
    padx = 10,
    pady = 5,
    command = add_activity_window
)
add_activity_button.pack(side = "top", anchor="e", padx=25, pady=5)

root.mainloop()