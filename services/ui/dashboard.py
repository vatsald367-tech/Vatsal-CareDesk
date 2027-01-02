import tkinter as tk
from tkinter import messagebox

# Main Window
root = tk.Tk()
root.title("CareDesk - Clinic Management System")
root.geometry("900x600")
root.configure(bg="#f2f5f9")
root.resizable(False, False)

# Header
header = tk.Frame(root, bg="#17365D", height=90)
header.pack(fill="x")

title = tk.Label(
    header,
    text="CareDesk",
    font=("Arial", 26, "bold"),
    fg="white",
    bg="#17365D"
)
title.pack(pady=(15, 0))

subtitle = tk.Label(
    header,
    text="Clinic Management System",
    font=("Arial", 11),
    fg="white",
    bg="#17365D"
)
subtitle.pack()

# Welcome Section
welcome = tk.Label(
    root,
    text="Welcome to CareDesk Dashboard",
    font=("Arial", 20, "bold"),
    bg="#f2f5f9",
    fg="#17365D"
)
welcome.pack(pady=35)

# Button Functions
def patient():
    messagebox.showinfo("Patients", "Patient Management Selected")

def doctor():
    messagebox.showinfo("Doctors", "Doctor Management Selected")

def appointment():
    messagebox.showinfo("Appointments", "Appointment Management Selected")

def billing():
    messagebox.showinfo("Billing", "Billing Section Selected")

# Buttons Area
button_frame = tk.Frame(root, bg="#f2f5f9")
button_frame.pack(pady=10)

def create_button(text, command, row, column):
    btn = tk.Button(
        button_frame,
        text=text,
        command=command,
        font=("Arial", 14, "bold"),
        bg="#2874A6",
        fg="white",
        width=22,
        height=3,
        cursor="hand2"
    )
    btn.grid(row=row, column=column, padx=20, pady=20)

create_button("Patient Management", patient, 0, 0)
create_button("Doctor Management", doctor, 0, 1)
create_button("Appointments", appointment, 1, 0)
create_button("Billing / Receipt", billing, 1, 1)

# Footer
footer = tk.Label(
    root,
    text="CareDesk | Developed by Vatsal R. Doshi",
    font=("Arial", 10),
    bg="#f2f5f9",
    fg="gray"
)
footer.pack(side="bottom", pady=15)

root.mainloop()
