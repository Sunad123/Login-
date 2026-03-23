
import tkinter as tk
import time
from math import pi, cos, sin

# Create the main window
root = tk.Tk()
root.title("Enhanced Digital and Analog Clock")
root.geometry("800x600")
root.configure(bg="#2c3e50")

# Global Variables for Theme
current_theme = "dark"
colors = {
    "dark": {"bg": "#2c3e50", "fg": "#f1c40f", "canvas": "#34495e", "ticks": "#ecf0f1"},
    "light": {"bg": "#ecf0f1", "fg": "#2c3e50", "canvas": "#bdc3c7", "ticks": "#2c3e50"},
}

# Update Colors Based on Theme
def update_theme():
    global current_theme
    current_theme = "light" if current_theme == "dark" else "dark"
    theme_colors = colors[current_theme]
    
    root.configure(bg=theme_colors["bg"])
    digital_clock_label.config(bg=theme_colors["canvas"], fg=theme_colors["fg"])
    date_label.config(bg=theme_colors["canvas"], fg=theme_colors["fg"])
    greeting_label.config(bg=theme_colors["bg"], fg=theme_colors["fg"])
    canvas.configure(bg=theme_colors["canvas"])
    update_analog_clock()  # Refresh analog clock to apply theme

# Digital Clock Function
def update_digital_clock():
    current_time = time.strftime("%H:%M:%S")
    current_date = time.strftime("%A, %B %d, %Y")
    digital_clock_label.config(text=current_time)
    date_label.config(text=current_date)
    update_greeting()  # Update greeting dynamically
    root.after(1000, update_digital_clock)

# Update Greeting Based on Time
def update_greeting():
    hour = int(time.strftime("%H"))
    if hour < 12:
        greeting = "Good Morning!"
    elif 12 <= hour < 18:
        greeting = "Good Afternoon!"
    else:
        greeting = "Good Evening!"
    greeting_label.config(text=greeting)

# Analog Clock Function
def update_analog_clock():
    canvas.delete("hands")
    now = time.localtime()
    sec = now.tm_sec
    minute = now.tm_min
    hour = now.tm_hour % 12
    
    # Clock hand lengths
    clock_center = 200
    second_hand_length = 120
    minute_hand_length = 90
    hour_hand_length = 60
    
    # Angles (convert to radians)
    sec_angle = pi / 2 - (2 * pi / 60) * sec
    min_angle = pi / 2 - (2 * pi / 60) * minute
    hour_angle = pi / 2 - (2 * pi / 12) * hour - (2 * pi / 12 / 60) * minute
    
    # Second hand
    sec_x = clock_center + second_hand_length * cos(sec_angle)
    sec_y = clock_center - second_hand_length * sin(sec_angle)
    canvas.create_line(clock_center, clock_center, sec_x, sec_y, fill="#e74c3c", width=2, tags="hands")
    
    # Minute hand
    min_x = clock_center + minute_hand_length * cos(min_angle)
    min_y = clock_center - minute_hand_length * sin(min_angle)
    canvas.create_line(clock_center, clock_center, min_x, min_y, fill="#3498db", width=3, tags="hands")
    
    # Hour hand
    hour_x = clock_center + hour_hand_length * cos(hour_angle)
    hour_y = clock_center - hour_hand_length * sin(hour_angle)
    canvas.create_line(clock_center, clock_center, hour_x, hour_y, fill="#2ecc71", width=4, tags="hands")
    
    # Draw Ticks
    theme_colors = colors[current_theme]
    for i in range(60):
        angle = pi / 2 - (2 * pi / 60) * i
        tick_length = 10 if i % 5 == 0 else 5
        x1 = clock_center + (140 - tick_length) * cos(angle)
        y1 = clock_center - (140 - tick_length) * sin(angle)
        x2 = clock_center + 140 * cos(angle)
        y2 = clock_center - 140 * sin(angle)
        width = 2 if i % 5 == 0 else 1
        canvas.create_line(x1, y1, x2, y2, fill=theme_colors["ticks"], width=width)
    
    root.after(1000, update_analog_clock)

# Labels for Digital Clock
digital_clock_label = tk.Label(
    root,
    text="",
    font=("Helvetica", 50, "bold"),
    bg=colors["dark"]["canvas"],
    fg=colors["dark"]["fg"],
    relief="raised",
    bd=10,
    padx=20,
    pady=10
)
digital_clock_label.pack(pady=20)

# Label for Date
date_label = tk.Label(
    root,
    text="",
    font=("Helvetica", 20),
    bg=colors["dark"]["canvas"],
    fg=colors["dark"]["fg"],
    relief="sunken",
    bd=5
)
date_label.pack(pady=10)

# Label for Greeting
greeting_label = tk.Label(
    root,
    text="",
    font=("Helvetica", 25, "italic"),
    bg=colors["dark"]["bg"],
    fg=colors["dark"]["fg"]
)
greeting_label.pack(pady=10)

# Analog Clock Canvas
canvas = tk.Canvas(root, width=400, height=400, bg=colors["dark"]["canvas"], highlightthickness=0)
canvas.pack(pady=20)

# Draw Clock Outline
canvas.create_oval(50, 50, 350, 350, outline="#ecf0f1", width=6)

# Theme Toggle Button
theme_button = tk.Button(
    root,
    text="Switch Theme",
    font=("Helvetica", 14),
    bg="#1abc9c",
    fg="white",
    relief="raised",
    command=update_theme
)
theme_button.pack(pady=20)

# Initialize Both Clocks
update_digital_clock()
update_analog_clock()

# Run the Tkinter Event Loop
root.mainloop()
