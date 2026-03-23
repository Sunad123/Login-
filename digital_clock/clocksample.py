import tkinter as tk
import time
import winsound  # Windows only
import speech_recognition as sr
import re
from datetime import datetime, timedelta
from math import pi, cos, sin

# Initialize main window
root = tk.Tk()
root.title("Enhanced Digital and Analog Clock with Alarm & World Time")
root.geometry("900x700")
root.configure(bg="#2c3e50")

# Global Variables
current_theme = "dark"
alarm_time = None
alarm_active = False
alarm_ringing = False

colors = {
    "dark": {"bg": "#2c3e50", "fg": "#f1c40f", "canvas": "#34495e", "ticks": "#ecf0f1"},
    "light": {"bg": "#ecf0f1", "fg": "#2c3e50", "canvas": "#bdc3c7", "ticks": "#2c3e50"},
}

# World Timezones with precise UTC offsets
world_timezones = {
    "India (IST)": 5.5,
    "Japan (JST)": 9,
    "Australia (AEST)": 10,
    "USA (New York, EST)": -5,
    "UK (GMT)": 0,
    "UAE (GST)": 4
}

# Extract time from voice input
def extract_time(command):
    command = command.lower().replace(".", "")
    time_match = re.search(r'(\d{1,2}):(\d{2})\s*(am|pm)?', command)

    if time_match:
        hour, minute, am_pm = time_match.groups()
        hour, minute = int(hour), int(minute)

        if am_pm:
            am_pm = am_pm.upper()
            if am_pm == "PM" and hour != 12:
                hour += 12
            elif am_pm == "AM" and hour == 12:
                hour = 0
        return f"{hour:02}:{minute:02}"
    
    return None

# Recognize voice input for alarm
def recognize_speech():
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        alarm_status_label.config(text="Listening...", fg="yellow")
        try:
            audio = recognizer.listen(source, timeout=5)
            command = recognizer.recognize_google(audio)
            set_alarm_voice(command)
        except sr.UnknownValueError:
            alarm_status_label.config(text="Couldn't understand, try again!", fg="red")
        except sr.RequestError:
            alarm_status_label.config(text="Speech Recognition Error", fg="red")
        except sr.WaitTimeoutError:
            alarm_status_label.config(text="No input detected!", fg="red")

# Set alarm using voice command
def set_alarm_voice(command):
    global alarm_time, alarm_active
    extracted_time = extract_time(command)

    if extracted_time:
        alarm_time = extracted_time
        alarm_active = True
        alarm_status_label.config(text=f"Alarm set for {alarm_time}", fg="yellow")
    else:
        alarm_status_label.config(text="Invalid time command!", fg="red")

# Check and trigger alarm
def check_alarm():
    global alarm_ringing
    if alarm_active and datetime.now().strftime("%H:%M") == alarm_time:
        winsound.Beep(1000, 1000)
        alarm_status_label.config(text="ALARM RINGING!", fg="red")
        alarm_ringing = True

def stop_alarm():
    global alarm_active, alarm_ringing
    alarm_active, alarm_ringing = False, False
    alarm_status_label.config(text="Alarm Stopped", fg="gray")

# Get world time
def get_world_time():
    selected_offset = world_timezones.get(world_time_var.get(), 0)
    world_time = datetime.utcnow() + timedelta(hours=selected_offset)
    world_time_label.config(text=world_time.strftime("%I:%M:%S %p"))

# Update digital clock
def update_digital_clock():
    digital_clock_label.config(text=datetime.now().strftime("%I:%M:%S %p"))
    date_label.config(text=datetime.now().strftime("%A, %B %d, %Y"))
    check_alarm()
    root.after(1000, update_digital_clock)

# Draw analog clock
def draw_clock_numbers():
    canvas.delete("numbers")
    clock_center, radius = 200, 140
    for i in range(1, 13):
        angle = pi / 2 - (2 * pi / 12) * i
        x, y = clock_center + radius * cos(angle), clock_center - radius * sin(angle)
        canvas.create_text(x, y, text=str(i), font=("Helvetica", 16, "bold"), fill="white", tags="numbers")

def update_analog_clock():
    canvas.delete("hands")
    now = datetime.now()
    sec, minute, hour = now.second, now.minute, now.hour % 12

    clock_center = 200
    sec_angle, min_angle = pi / 2 - (2 * pi / 60) * sec, pi / 2 - (2 * pi / 60) * minute
    hour_angle = pi / 2 - (2 * pi / 12) * hour - (2 * pi / 12 / 60) * minute

    canvas.create_line(clock_center, clock_center, clock_center + 120 * cos(sec_angle), clock_center - 120 * sin(sec_angle), fill="#e74c3c", width=2, tags="hands")
    canvas.create_line(clock_center, clock_center, clock_center + 90 * cos(min_angle), clock_center - 90 * sin(min_angle), fill="#3498db", width=3, tags="hands")
    canvas.create_line(clock_center, clock_center, clock_center + 60 * cos(hour_angle), clock_center - 60 * sin(hour_angle), fill="#2ecc71", width=4, tags="hands")

    draw_clock_numbers()
    root.after(1000, update_analog_clock)

# UI Elements
digital_clock_label = tk.Label(root, text="", font=("Helvetica", 50, "bold"), bg=colors["dark"]["canvas"], fg=colors["dark"]["fg"])
digital_clock_label.pack(pady=20)

date_label = tk.Label(root, text="", font=("Helvetica", 20), bg=colors["dark"]["canvas"], fg=colors["dark"]["fg"])
date_label.pack(pady=10)

canvas = tk.Canvas(root, width=400, height=500, bg=colors["dark"]["canvas"], highlightthickness=0)
canvas.pack(pady=20)
canvas.create_oval(50, 50, 350, 350, outline="#ecf0f1", width=6)

# Alarm UI
alarm_frame = tk.Frame(root, bg=colors["dark"]["bg"])
alarm_frame.place(x=50, y=300)

tk.Button(alarm_frame, text="Set Voice Alarm", command=recognize_speech, bg="orange", fg="white").pack(pady=5)
alarm_status_label = tk.Label(alarm_frame, text="", font=("Helvetica", 12), bg=colors["dark"]["bg"], fg="white")
alarm_status_label.pack()

# World Time UI
world_time_frame = tk.Frame(root, bg=colors["dark"]["bg"])
world_time_frame.place(x=500, y=600)

tk.Label(world_time_frame, text="World Time", font=("Helvetica", 16, "bold"), bg=colors["dark"]["bg"], fg="white").pack(pady=5)
world_time_var = tk.StringVar(value="India (IST)")
tk.OptionMenu(world_time_frame, world_time_var, *world_timezones.keys()).pack()
tk.Button(world_time_frame, text="Show Time", command=get_world_time, bg="#1abc9c", fg="white").pack(pady=5)
world_time_label = tk.Label(world_time_frame, text="", font=("Helvetica", 14), bg=colors["dark"]["bg"], fg="white")
world_time_label.pack()

# Start Clocks
update_digital_clock()
update_analog_clock()

# Run Tkinter Event Loop
root.mainloop()

