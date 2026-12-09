import tkinter as tk
from tkinter import *

from datetime import date
from datetime import datetime
# ------------
# COLOR VARIABLES
# ------------
background_color = "#F7F3EC"  # Warm ivory
main_color = "#FFFFFF"        # Clean white
accent1_color = "#E6D9F2"     # Soft lavender
accent2_color = "#C4AED8"     # Dusty lavender
accent3_color = "#9275AD"     # Mauve purple
text_color = "#45364F"        # Deep plum
pink_accent = "#E9B8CE"       # Dusty pink
line_color = "#E9E1ED"        # Subtle grid lines
# ------------
# FONT VARIABLES
# ------------
heading_font = ("Georgia", 24, "bold")
subheading_font = ("Georgia", 16, "bold")
body_font = ("Arial", 11)
small_font = ("Arial", 9)
button_font = ("Arial", 10, "bold")
# -----------
# OTHER VARIABLES
# -----------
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
    text = "daydream",
    bg = background_color,
    fg = text_color,
    font = ("Georgia", 32, "bold")
)
title.pack(pady=10)  # Adds padding above and below the title
# SUBTITLE
subtitle = tk.Label(
    header,
    text = "a little space to organize your life",
    bg = background_color,
    fg = accent3_color,
    font = ("Georgia", 12, "italic")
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
sidebar.pack(side="left", fill="y")
sidebar_title = tk.Label(
    sidebar,
    text = "Y O U R  P L A N S",
    bg = accent1_color,
    fg = "white",
    font = (subheading_font)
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
    font = (button_font),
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
    font = (button_font),
    relief = "flat",
    activebackground = accent2_color,
    activeforeground = text_color
    command = show_tasks
)
tasks.pack(pady=5, anchor="w", padx=5)
goals = tk.Button(
    sidebar,
    text = "~ Goals",
    fg = text_color,
    font = (button_font),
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
# OVERVIEW
# -----------
overview_frame = tk.Frame(
    main,
    bg=background_color,
    width=725,
    height=65
)
overview_frame.pack_propagate(False)
overview_frame.pack(pady=5, fill="x")
overview_date = tk.Label(
    overview_frame,
    text=date.today().strftime("%A, %B %d, %Y"),
    bg=background_color,
    fg=text_color,
    font=subheading_font
)
overview_date.pack(side="left", padx=15)
overview_time = tk.Label(
    overview_frame,
    text=datetime.now().strftime("%I:%M %p"),
    bg=background_color,
    fg=accent3_color,
    font=body_font
)
overview_time.pack(side="right", padx=15)
# -----------
# SCHEDULE
# -----------
schedule_frame = tk.Frame(
    main,
    bg=main_color,
    width=700,
    height=485
)
schedule_frame.pack_propagate(False)
schedule_frame.pack(
    fill="both",
    expand=True,
    padx=5,
    pady=5
)
# SCHEDULE TITLE
schedule_title = tk.Label(
    schedule_frame,
    text="Today's schedule",
    bg=main_color,
    fg=text_color,
    font=subheading_font
)
schedule_title.grid(
    row=0,
    column=0,
    sticky="w",
    padx=15,
    pady=12
)
# TIMELINE CANVAS
timeline = tk.Canvas(
    schedule_frame,
    bg=main_color,
    width=700,
    height=420,
    borderwidth=0,
    highlightthickness=0,
    scrollregion=(0, 0, 700, 1440)
)
timeline.grid(
    row=1,
    column=0,
    sticky="nsew"
)
# SCROLLBAR
scrollbar = tk.Scrollbar(
    schedule_frame,
    orient="vertical",
    command=timeline.yview
)
scrollbar.grid(
    row=1,
    column=1,
    sticky="ns"
)
timeline.configure(yscrollcommand=scrollbar.set)
root.after(100, lambda: timeline.yview_moveto(7 / 24))
# GRID CONFIGURATION
schedule_frame.grid_columnconfigure(0, weight=1)
schedule_frame.grid_rowconfigure(1, weight=1)
# -----------
# DRAW TIMELINE AND TIME LABELS
# -----------
for minute in range(0, 1440, 15):
    # Determine whether this is a full hour
    is_hour = minute % 60 == 0
    # Draw timeline line
    timeline.create_line(
        60,
        minute,
        700,
        minute,
        fill=accent2_color if is_hour else line_color,
        width=2 if is_hour else 1
    )
    # Add timestamp every hour
    if is_hour:
        hour = minute // 60

        time_label = datetime(
            2000, 1, 1, hour
        ).strftime("%I %p").lstrip("0")

        timeline.create_text(
            8,
            minute + 3,
            text=time_label,
            anchor="nw",
            fill=text_color,
            font=small_font
        )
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
        font = (heading_font)
    )
    activity_label.pack(pady=10) 
    activity_entry = tk.Entry(
        activity_window,
        font = (subheading_font)
    )
    activity_entry.pack(pady=10)
    start_time_entry = tk.Entry(
        activity_window,
        font = (subheading_font)
    )
    start_time_entry.pack(pady=10)
    end_time_entry = tk.Entry(
        activity_window,
        font = (subheading_font)
    )
    end_time_entry.pack(pady=10)
    category_entry = tk.Entry(
        activity_window,
        font = (subheading_font)
    )
    category_entry.pack(pady=10)
    def save_activity():
        activity = activity_entry.get()
        start_time = start_time_entry.get()
        end_time = end_time_entry.get()
        category = category_entry.get()

        add_activity(activity, start_time, end_time, category)
        draw_activities()  # Draw the activities on the timeline
        print(activities)
        activity_window.destroy()  # Close the add activity window after saving
    save_button = tk.Button(
        activity_window,
        text = "Save",
        font = (button_font),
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
    font = (button_font),
    relief = "flat",
    bd = 0,
    highlightthickness = 0,
    padx = 15,
    pady = 7,
    command = add_activity_window
)
add_activity_button.grid(row=0, column=0, sticky="e", padx=15, pady=12)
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
def draw_activities():

    # Remove previously drawn activity blocks
    timeline.delete("activity")

    today = date.today().isoformat()

    for activity in activities:

        # Only show activities scheduled for today
        if activity.get("date", today) != today:
            continue

        start = time_to_minutes(activity["start_time"])
        end = time_to_minutes(activity["end_time"])

        # Draw activity block
        timeline.create_rectangle(
            75, start,
            680, end,
            fill=accent3_color,
            outline=accent2_color,
            tags="activity"
        )

        # Draw activity name
        timeline.create_text(
            85,
            start + 8,
            text=activity["activity"],
            anchor="nw",
            fill="white",
            font=body_font,
            tags="activity"
        )

        # Draw activity time
        timeline.create_text(
            85,
            start + 27,
            text=f'{activity["start_time"]} - {activity["end_time"]}',
            anchor="nw",
            fill="white",
            font=small_font,
            tags="activity"
        )
def time_to_minutes(time_string): # function to convert time string to minutes instead of using the datetime module
    time_object = datetime.strptime(time_string, "%I:%M %p") # convert time string to datetime object
    minutes = time_object.hour * 60 + time_object.minute # convert hours to minutes and add to minutes
    return minutes # return total minutes

# ----------
# TASK SCREEN
# ----------
task_frame = tk.Frame(
    main,
    bg=main_color,
    width=700,
    height=485
)
task_frame.pack_propagate(False)
# TASK SCREEN TITLE
task_title = tk.Label(
    task_frame,
    text="My Tasks",
    bg=main_color,
    fg=text_color,
    font=subheading_font
)
task_title.pack(anchor="w", padx=20, pady=15)
# TASK INPUT
task_entry = tk.Entry(
    task_frame,
    font=subheading_font,
    width=50
)
task_entry.pack(pady=10, padx=20, anchor="w")
# TASK LIST
task_listbox = tk.Listbox(
    task_frame,
    font=body_font,
    bg=background_color,
    fg=text_color,
    selectbackground=accent2_color,
    selectforeground=text_color,
    relief="flat"
    width=50,
    height=15
)
task_listbox.pack(fill="both", expand=True, padx=20, pady=10)
# ADD TASK FUNCTION
root.mainloop()