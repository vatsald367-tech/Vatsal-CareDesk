import tkinter as tk
from tkinter import messagebox, ttk
import sqlite3
from pathlib import Path

# Database path
DB_PATH = Path(__file__).resolve().parent.parent / "CareDesk.db"


# Database connection
def connect_db():
    return sqlite3.connect(DB_PATH)


# Main Window
root = tk.Tk()
root.title("CareDesk - Clinic Management System")
root.geometry("900x600")
root.configure(bg="#f2f5f9")
root.resizable(False, False)


# Patient Management
def patient():

    patient_window = tk.Toplevel(root)
    patient_window.title("Patient Management")
    patient_window.geometry("600x550")
    patient_window.configure(bg="#f2f5f9")

    heading = tk.Label(
        patient_window,
        text="Patient Management",
        font=("Arial", 22, "bold"),
        bg="#f2f5f9",
        fg="#17365D"
    )
    heading.pack(pady=20)

    # Registration Form
    form = tk.Frame(patient_window, bg="#f2f5f9")
    form.pack(pady=10)

    tk.Label(
        form, text="Patient Name",
        font=("Arial", 12), bg="#f2f5f9"
    ).grid(row=0, column=0, padx=10, pady=12)

    name_entry = tk.Entry(form, font=("Arial", 12), width=25)
    name_entry.grid(row=0, column=1, padx=10, pady=12)

    tk.Label(
        form, text="Age",
        font=("Arial", 12), bg="#f2f5f9"
    ).grid(row=1, column=0, padx=10, pady=12)

    age_entry = tk.Entry(form, font=("Arial", 12), width=25)
    age_entry.grid(row=1, column=1, padx=10, pady=12)

    tk.Label(
        form, text="Phone Number",
        font=("Arial", 12), bg="#f2f5f9"
    ).grid(row=2, column=0, padx=10, pady=12)

    phone_entry = tk.Entry(form, font=("Arial", 12), width=25)
    phone_entry.grid(row=2, column=1, padx=10, pady=12)

    # Save Patient Function
    def save_patient():

        name = name_entry.get().strip()
        age = age_entry.get().strip()
        phone = phone_entry.get().strip()

        if not name or not age or not phone:
            messagebox.showwarning(
                "Warning",
                "Please fill all fields.",
                parent=patient_window
            )
            return

        try:
            age_value = int(age)

            if age_value <= 0 or age_value > 120:
                messagebox.showwarning(
                    "Invalid Age",
                    "Please enter a valid age.",
                    parent=patient_window
                )
                return

        except ValueError:
            messagebox.showwarning(
                "Invalid Age",
                "Age must be a number.",
                parent=patient_window
            )
            return

        try:
            conn = connect_db()
            cursor = conn.cursor()

            cursor.execute(
                """
                INSERT INTO Patients (name, age, phone)
                VALUES (?, ?, ?)
                """,
                (name, age_value, phone)
            )

            conn.commit()
            conn.close()

            messagebox.showinfo(
                "Success",
                "Patient added successfully!",
                parent=patient_window
            )

            name_entry.delete(0, tk.END)
            age_entry.delete(0, tk.END)
            phone_entry.delete(0, tk.END)

        except sqlite3.Error as error:
            messagebox.showerror(
                "Database Error",
                str(error),
                parent=patient_window
            )

    # Save Button
    save_button = tk.Button(
        patient_window,
        text="Save Patient",
        command=save_patient,
        font=("Arial", 13, "bold"),
        bg="#2874A6",
        fg="white",
        width=20,
        height=2
    )
    save_button.pack(pady=12)

    # View Patients Function
    def view_patients():

        view_window = tk.Toplevel(patient_window)
        view_window.title("Patient Records")
        view_window.geometry("700x400")
        view_window.configure(bg="#f2f5f9")

        tk.Label(
            view_window,
            text="Patient Records",
            font=("Arial", 20, "bold"),
            bg="#f2f5f9",
            fg="#17365D"
        ).pack(pady=15)

        columns = ("ID", "Name", "Age", "Phone")

        table = ttk.Treeview(
            view_window,
            columns=columns,
            show="headings"
        )

        table.heading("ID", text="Patient ID")
        table.heading("Name", text="Patient Name")
        table.heading("Age", text="Age")
        table.heading("Phone", text="Phone Number")

        table.column("ID", width=90, anchor="center")
        table.column("Name", width=200, anchor="center")
        table.column("Age", width=100, anchor="center")
        table.column("Phone", width=180, anchor="center")

        table.pack(
            fill="both",
            expand=True,
            padx=20,
            pady=15
        )

        try:
            conn = connect_db()
            cursor = conn.cursor()

            cursor.execute(
                """
                SELECT patient_id, name, age, phone
                FROM Patients
                """
            )

            records = cursor.fetchall()
            conn.close()

            for record in records:
                table.insert("", tk.END, values=record)

            if not records:
                messagebox.showinfo(
                    "Information",
                    "No patient records found.",
                    parent=view_window
                )

        except sqlite3.Error as error:
            messagebox.showerror(
                "Database Error",
                str(error),
                parent=view_window
            )

    # View Patients Button
    view_button = tk.Button(
        patient_window,
        text="View Patients",
        command=view_patients,
        font=("Arial", 13, "bold"),
        bg="#17365D",
        fg="white",
        width=20,
        height=2
    )
    view_button.pack(pady=10)


# Other Dashboard Buttons
def doctor():
    messagebox.showinfo(
        "Doctors",
        "Doctor Management will be developed next."
    )


def appointment():
    messagebox.showinfo(
        "Appointments",
        "Appointment Management will be developed next."
    )


def billing():
    messagebox.showinfo(
        "Billing",
        "Billing and Receipt section will be developed next."
    )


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


# Dashboard Buttons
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

    btn.grid(
        row=row,
        column=column,
        padx=20,
        pady=20
    )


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


# Run Application
root.mainloop()
