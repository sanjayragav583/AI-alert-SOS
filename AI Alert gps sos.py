import tkinter as tk
from tkinter import Listbox
from datetime import datetime
import threading

history = []

def send_alert():
    status_label.config(text="Sending Alert...", fg="yellow")

    def work():
        latitude = 13.0827
        longitude = 80.2707

        time_now = datetime.now().strftime("%H:%M:%S")

        message = (
            f"[{time_now}] HELP! "
            f"Location: https://maps.google.com/?q={latitude},{longitude}"
        )

        print(message)

        history.append(message)

        listbox.insert(tk.END, message)

        root.after(
            0,
            lambda: status_label.config(
                text="Alert Sent!",
                fg="green"
            )
        )

    threading.Thread(target=work).start()

root = tk.Tk()
root.title("AI Guardian")
root.geometry("600x500")
root.configure(bg="black")

title = tk.Label(
    root,
    text="AI Guardian",
    font=("Arial black ", 24, "bold"),
    bg="black",
    fg="white"
)
title.pack(pady=10)

sos_button = tk.Button(
    root,
    text="HELP",
    font=("Arial black ", 58, "bold"),
    bg="red",
    fg="white",
    command=send_alert
)
sos_button.pack(pady=10)

status_label = tk.Label(
    root,
    text="System Ready",
    font=("Arial black", 14),
    bg="black",
    fg="white"
)
status_label.pack(pady=5)

history_label = tk.Label(
    root,
    text="Alert History",
    font=("Arial", 16),
    bg="black",
    fg="white"
)
history_label.pack()

listbox = Listbox(
    root,
    width=80,
    height=15
)
listbox.pack(pady=10)

root.mainloop()
