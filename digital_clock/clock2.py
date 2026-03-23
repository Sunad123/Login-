import tkinter as tk
import time
import winsound  # For beep sound (Windows only)
import speech_recognition as sr
import re   #(regex regular special expresion for pattern matching and text proceesing)
from datetime import datetime, timedelta
from math import pi, cos, sin

# Create main window  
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
    "ocean": {"bg": "#003366", "fg": "#66ccff", "canvas": "#005580", "ticks": "#cceeff"},
    "autumn": {"bg": "#5a3e1b", "fg": "#ffb347", "canvas": "#a65d2f", "ticks": "#ffcc99"},
    "neon": {"bg": "#1a1a2e", "fg": "#e94560", "canvas": "#16213e", "ticks": "#0f3460"},
    "pastel": {"bg": "#ffe6f2", "fg": "#ff66b2", "canvas": "#ffccff", "ticks": "#cc99ff"},
     "retro": {"bg": "#ffcc00", "fg": "#660000", "canvas": "#ff9966", "ticks": "#000000"},
    "dark": {"bg": "#2c3e50", "fg": "#f1c40f", "canvas": "#34495e", "ticks": "#ecf0f1"},
    "light": {"bg": "#ecf0f1", "fg": "#2c3e50", "canvas": "#bdc3c7", "ticks": "#2c3e50"},
    "solarized": {  
        "bg": "#002b36",  # Dark cyan background  
        "fg": "#b58900",  # Yellowish foreground  
        "canvas": "#073642",  # Lighter cyan canvas  
        "ticks": "#839496"  # Soft blue-gray tick marks  
    }
}
    
# Process Voice Command
def extract_time(command_list):
    print(f" Raw Input: {command_list}")  # Debugging

    command = " ".join(command_list).lower().strip()
    command = command.replace(".", "")  # Remove dots from "a.m." and "p.m."
    print(f" Processed Command: {command}")

    # Corrected regex: Handles formats like "10:30 AM", "5:15 p.m.", "02:00"
    time_match = re.search(r'(\d{1,2}):(\d{2})\s*(am|pm)?', command)

    if time_match:
        hour, minute, am_pm = time_match.groups()
        
        hour = int(hour) if hour else None
        minute = int(minute) if minute else 0
        am_pm = am_pm.upper() if am_pm else "AM"  # Default to AM if missing

        print(f" Extracted: Hour={hour}, Minute={minute}, AM/PM={am_pm}")
        return hour, minute, am_pm

    else:
        print(" Error: Time not found in command.")
        return None, None, None

# --- Alarm Feature ---
def check_alarm():
    global alarm_ringing
    if alarm_active and datetime.now().strftime("%H:%M") == alarm_time:
        winsound.Beep(1000, 1000)  # Windows beep sound
        alarm_status_label.config(text="ALARM RINGING!", fg="red")
        alarm_ringing = True

def recognize_speech():
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        alarm_status_label.config(text="Listening for alarm time...", fg="yellow")
        try:
            audio = recognizer.listen(source, timeout=5)
            command = recognizer.recognize_google(audio)
            print(f"Recognized Speech: {command}")  # Debugging
            process_voice_command(command)
        except sr.UnknownValueError:
            alarm_status_label.config(text="Could not understand. Try again!", fg="red")
        except sr.RequestError:
            alarm_status_label.config(text="Speech Recognition service is down", fg="red")
        except sr.WaitTimeoutError:
            alarm_status_label.config(text="No input detected!", fg="red")
            root.update()


# --- UI Elements ---
alarm_frame = tk.Frame(root, bg=colors["dark"]["bg"])
alarm_frame.place(x=50, y=300)

tk.Button(alarm_frame, text="Set Alarm by Voice", command=recognize_speech, bg="#e67e22", fg="white").pack(pady=5)
alarm_status_label = tk.Label(alarm_frame, text="", font=("Helvetica", 12), bg=colors["dark"]["bg"], fg="white")
alarm_status_label.pack()

def process_voice_command(command):
    global alarm_time, alarm_active

    if isinstance(command, list):
        command_text = " ".join(command).lower()
    else:
        command_text = command.lower()

    print(f" Raw Input: {command}")  
    print(f" Processed Command: {command_text}")  

    hour, minute, am_pm = extract_time(command_text)  

    if hour is not None:
        # Convert to 24-hour format for internal processing
        if am_pm == "pm" and hour != 12:
            hour += 12
        elif am_pm == "am" and hour == 12:
            hour = 0

        # Store alarm time in HH:MM format
        alarm_time = f"{hour:02}:{minute:02}"
        alarm_active = True

        #  Update UI to display the alarm set by voice
        alarm_status_label.config(text=f"Alarm set for {hour%12}:{minute:02} {am_pm.upper()}", fg="yellow")

        print(f"Alarm Set for {alarm_time}")
    else:
        print(" Could not extract time.")
        alarm_status_label.config(text="Invalid time command!", fg="red")

# --- Process Voice Command ---
def extract_time(text):
    pattern = r'(\d{1,2}):(\d{2})\s*(a\.m\.|p\.m\.|am|pm)?'
    match = re.search(pattern, text, re.IGNORECASE)

    if match:
        hour = int(match.group(1))
        minute = int(match.group(2))
        am_pm = match.group(3)

        if am_pm:
            am_pm = am_pm.lower().replace(".", "")  # Normalize AM/PM

        return hour, minute, am_pm
    else:
        return None, None, None

# --- Alarm Feature ---
def check_alarm():
    global alarm_ringing
    if alarm_active and datetime.now().strftime("%H:%M") == alarm_time:
        winsound.Beep(1000, 1000)  # Windows beep sound
        alarm_status_label.config(text="ALARM RINGING!", fg="red")
        alarm_ringing = True

def stop_alarm():
    global alarm_active, alarm_ringing
    alarm_active = False
    alarm_ringing = False
    alarm_status_label.config(text="Alarm Stopped", fg="red")

# --- UI Elements ---
alarm_frame = tk.Frame(root, bg=colors["dark"]["bg"])
alarm_frame.place(x=50, y=300)

tk.Button(alarm_frame, text="Set Alarm by Voice", command=recognize_speech, bg="#e67e22", fg="white").pack(pady=5)
alarm_status_label = tk.Label(
    alarm_frame, text="", font=("Poppins", 16, "bold"), bg=colors["dark"]["bg"], fg="red"
)
alarm_status_label.pack()

def switch_theme():
    global current_theme
    themes = list(colors.keys())
    current_index = themes.index(current_theme)
    new_index = (current_index + 1) % len(themes)
    current_theme = themes[new_index]

    root.configure(bg=colors[current_theme]["bg"])
    digital_clock_label.config(bg=colors[current_theme]["canvas"], fg=colors[current_theme]["fg"])
    date_label.config(bg=colors[current_theme]["canvas"], fg=colors[current_theme]["fg"])
    greeting_label.config(bg=colors[current_theme]["bg"], fg=colors[current_theme]["fg"])
    canvas.config(bg=colors[current_theme]["canvas"])
    theme_button.config(bg=colors[current_theme]["fg"], fg=colors[current_theme]["bg"])
    draw_clock_numbers()

    #dictionary
world_timezones= {
    "India (IST)": 5.5,  # India is 5 hours and 30 minutes ahead of UTC
    "Japan (JST)": 9,
    "Australia (AEST)": 10,
    "USA (New York, EST)": -5,
    "UK (GMT)": 0,
    "UAE (GST)": 4
}
# --- Functions ---
def get_local_time():
    return datetime.now().strftime("%I:%M:%S %p")

def get_world_time():
    selected_offset = world_timezones.get(world_time_var.get(), 0)
    world_time = datetime.utcnow() + timedelta(hours=selected_offset)  # Use UTC time as base
    world_time_label.config(text=world_time.strftime("%I:%M:%S %p UTC"))

def update_digital_clock():
    digital_clock_label.config(text=get_local_time())
    date_label.config(text=datetime.now().strftime("%A, %B %d, %Y"))
    update_greeting()
    check_alarm()
    root.after(1000, update_digital_clock)

def update_greeting():
    hour = datetime.now().hour
    greeting = "Good Morning!" if hour < 12 else "Good Afternoon!" if 12 <= hour < 18 else "Good Evening!"
    greeting_label.config(text=greeting)

def draw_clock_numbers():
    """Draws numbers (1 to 12) inside the analog clock."""
    canvas.delete("numbers")  # Remove previous numbers
    clock_center = 200
    radius = 140  # Positioning numbers inside the clock face

    for i in range(1, 13):
        angle = pi / 2 - (2 * pi / 12) * i  # Convert hour to angle
        x = clock_center + radius * cos(angle)
        y = clock_center - radius * sin(angle)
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

    draw_clock_numbers()  # Redraw numbers
    root.after(1000, update_analog_clock)

# --- Alarm Feature ---
def set_alarm():
    global alarm_time, alarm_active
    hour, minute, am_pm = alarm_hour_var.get(), alarm_minute_var.get(), alarm_am_pm_var.get()

    if am_pm == "PM" and hour != "12":
        hour = str(int(hour) + 12)
    elif am_pm == "AM" and hour == "12":
        hour = "00"

    alarm_time = f"{hour}:{minute}"
    alarm_active = True
    alarm_status_label.config(text=f"Alarm set for {alarm_hour_var.get()}:{minute} {am_pm}", fg="yellow", font=("Arial", 13, "bold"))

def check_alarm():
    global alarm_ringing
    if alarm_active and datetime.now().strftime("%H:%M") == alarm_time:
        winsound.Beep(1000, 1000)  # Windows beep sound
        alarm_status_label.config(text="ALARM RINGING!", fg="red")
        alarm_ringing = True

def stop_alarm():
    global alarm_active, alarm_ringing
    alarm_active = False
    alarm_ringing = False
    alarm_status_label.config(text="Alarm Stopped", fg="red")

# --- UI Elements ---
digital_clock_label = tk.Label(root, text="", font=("Helvetica", 50, "bold"), bg=colors["dark"]["canvas"], fg=colors["dark"]["fg"], relief="raised", bd=10, padx=20, pady=10)
digital_clock_label.pack(pady=20)

date_label = tk.Label(root, text="", font=("Helvetica", 20), bg=colors["dark"]["canvas"], fg=colors["dark"]["fg"], relief="sunken", bd=5)
date_label.pack(pady=10)

greeting_label = tk.Label(root, text="", font=("Helvetica", 25, "italic"), bg=colors["dark"]["bg"], fg=colors["dark"]["fg"])
greeting_label.pack(pady=10)

canvas = tk.Canvas(root, width=400, height=500, bg=colors["dark"]["canvas"], highlightthickness=0)
canvas.pack(pady=20)
canvas.create_oval(50, 50, 350, 350, outline="#ecf0f1", width=6)

# --- Alarm UI 
alarm_frame = tk.Frame(root, bg=colors["dark"]["bg"])
alarm_frame.place(x=50, y=300)

alarm_label = tk.Label(alarm_frame, text="Set Alarm", font=("Helvetica", 16, "bold"), bg=colors["dark"]["bg"], fg=colors["dark"]["fg"])
alarm_label.pack()

alarm_hour_var, alarm_minute_var, alarm_am_pm_var = tk.StringVar(value="12"), tk.StringVar(value="00"), tk.StringVar(value="AM")
tk.OptionMenu(alarm_frame, alarm_hour_var, *[f"{i:02}" for i in range(1, 13)]).pack(side="left")
tk.OptionMenu(alarm_frame, alarm_minute_var, *[f"{i:02}" for i in range(0, 60)]).pack(side="left")
tk.OptionMenu(alarm_frame, alarm_am_pm_var, "AM", "PM").pack(side="left")

tk.Button(alarm_frame, text="Set Alarm", command=set_alarm, bg="#e74c3c", fg="white").pack(pady=5)
tk.Button(alarm_frame, text="Stop Alarm", command=stop_alarm, bg="#e74c3c", fg="white").pack(pady=5)

alarm_status_label = tk.Label(alarm_frame, text="", font=("Helvetica", 12), bg=colors["dark"]["bg"], fg="white")
alarm_status_label.pack()

# --- World Time UI 
world_time_frame = tk.Frame(root, bg=colors["dark"]["bg"])
world_time_frame.place(x=1100, y=600, anchor="sw")

world_time_label_title = tk.Label(world_time_frame, text="World Time{UTC}", font=("Helvetica", 16, "bold"), bg=colors["dark"]["bg"], fg=colors["dark"]["fg"])
world_time_label_title.pack(pady=5)

world_time_var = tk.StringVar(value="India (IST)")
world_time_dropdown = tk.OptionMenu(world_time_frame, world_time_var, *world_timezones.keys())
world_time_dropdown.pack()

tk.Button(world_time_frame, text="Show Time", command=get_world_time, bg="#1abc9c", fg="white").pack(pady=5)
world_time_label = tk.Label(world_time_frame, text="", font=("Helvetica", 14), bg=colors["dark"]["bg"], fg="white")
world_time_label.pack()

theme_button = tk.Button(root, text="Change Theme", command=switch_theme, bg=colors["dark"]["fg"], fg=colors["dark"]["bg"], font=("Helvetica", 14, "bold"), padx=10, pady=5)
theme_button.place(x=10, y=20)

tk.Button(alarm_frame, text="set voice alarm", command=recognize_speech, bg="red", fg="white").pack(pady=9)

# --- Start Clocks ---
update_digital_clock()
update_analog_clock()

# Run Tkinter Event Loop
root.mainloop()
