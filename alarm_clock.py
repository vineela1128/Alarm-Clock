from tkinter import *
from datetime import datetime
import winsound

root = Tk()
root.title("⏰ Alarm Clock")
root.geometry("450x350")
root.configure(bg="lightblue")
root.resizable(False, False)

alarm_rang = False

title = Label(
    root,
    text="⏰ ALARM CLOCK",
    font=("Arial", 20, "bold"),
    bg="lightblue"
)
title.pack(pady=10)

date_label = Label(
    root,
    text="",
    font=("Arial", 12),
    bg="lightblue"
)
date_label.pack()

clock_label = Label(
    root,
    text="",
    font=("Arial", 30, "bold"),
    bg="lightblue"
)
clock_label.pack(pady=10)

Label(
    root,
    text="Enter Alarm Time (HH:MM)",
    font=("Arial", 12),
    bg="lightblue"
).pack()

alarm_entry = Entry(
    root,
    font=("Arial", 16),
    justify="center"
)
alarm_entry.pack(pady=10)

status_label = Label(
    root,
    text="Alarm Not Set",
    font=("Arial", 12),
    bg="lightblue"
)
status_label.pack(pady=10)

def stop_alarm():
    winsound.PlaySound(None, winsound.SND_PURGE)
    status_label.config(text="Alarm Stopped")

stop_btn = Button(
    root,
    text="🔕 Stop Alarm",
    font=("Arial", 12),
    command=stop_alarm
)
stop_btn.pack(pady=10)

def check_time():
    global alarm_rang

    current_time = datetime.now().strftime("%H:%M:%S")
    current_date = datetime.now().strftime("%d-%m-%Y")

    clock_label.config(text=current_time)
    date_label.config(text=current_date)

    if current_time[:5] == alarm_entry.get() and not alarm_rang:
        alarm_rang = True
        status_label.config(text="🔔 WAKE UP! 🔔")

        winsound.PlaySound(
            "C:\\Windows\\Media\\Alarm01.wav",
            winsound.SND_FILENAME | winsound.SND_ASYNC
        )

    root.after(1000, check_time)

check_time()

root.mainloop()