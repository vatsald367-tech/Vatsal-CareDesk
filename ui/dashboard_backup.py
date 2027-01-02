import tkinter as tk
from tkinter import ttk, messagebox
import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).resolve().parent.parent / "CareDesk.db"


def connect_db():
    return sqlite3.connect(DB_PATH)


def patient():
    win = tk.Toplevel()
    win.title("CareDesk - Patient Management")
    win.geometry("750x550")

    selected_id = None

    tk.Label(
        win, text="Patient Management",
        font=("Arial", 18, "bold")
    ).pack(pady=10)

    form = tk.Frame(win)
    form.pack(pady=10)

    tk.Label(form, text="Patient Name").grid(row=0, column=0, padx=5, pady=5)
    name_entry = tk.Entry(form, width=30)
    name_entry.grid(row=0, column=1, padx=5, pady=5)

    tk.Label(form, text="Age").grid(row=1, column=0, padx=5, pady=5)
    age_entry = tk.Entry(form, width=30)
    age_entry.grid(row=1, column=1, padx=5, pady=5)

    tk.Label(form, text="Phone").grid(row=2, column=0, padx=5, pady=5)
    phone_entry = tk.Entry(form, width=30)
    phone_entry.grid(row=2, column=1, padx=5, pady=5)

    table_frame = tk.Frame(win)
    table_frame.pack(fill="both", expand=True, padx=10, pady=10)

    columns = ("ID", "Name", "Age", "Phone")
    table = ttk.Treeview(
        table_frame, columns=columns, show="headings", height=10
    )

    for col in columns:
        table.heading(col, text=col)
        table.column(col, width=150)

    table.pack(fill="both", expand=True)

    def clear_form():
        nonlocal selected_id
        selected_id = None
        name_entry.delete(0, tk.END)
        age_entry.delete(0, tk.END)
        phone_entry.delete(0, tk.END)
        table.selection_remove(table.selection())

    def load_patients():
        for item in table.get_children():
            table.delete(item)

        try:
            con = connect_db()
            cur = con.cursor()
            cur.execute(
                "SELECT patient_id, name, age, phone FROM Patients"
            )
            for row in cur.fetchall():
                table.insert("", tk.END, values=row)
            con.close()
        except sqlite3.Error as e:
            messagebox.showerror("Database Error", str(e))

    def add_patient():
        name = name_entry.get().strip()
        age = age_entry.get().strip()
        phone = phone_entry.get().strip()

        if not name or not age or not phone:
            messagebox.showwarning("Warning", "Please fill all fields.")
            return

        if not age.isdigit() or not 1 <= int(age) <= 120:
            messagebox.showwarning("Warning", "Enter a valid age.")
            return

        try:
            con = connect_db()
            cur = con.cursor()
            cur.execute(
                "INSERT INTO Patients (name, age, phone) VALUES (?, ?, ?)",
                (name, int(age), phone)
            )
            con.commit()
            con.close()

            messagebox.showinfo("Success", "Patient added successfully!")
            clear_form()
            load_patients()

        except sqlite3.Error as e:
            messagebox.showerror("Database Error", str(e))

    def select_patient(event):
        nonlocal selected_id

        selected = table.selection()
        if not selected:
            return

        values = table.item(selected[0], "values")
        selected_id = values[0]

        name_entry.delete(0, tk.END)
        name_entry.insert(0, values[1])

        age_entry.delete(0, tk.END)
        age_entry.insert(0, values[2])

        phone_entry.delete(0, tk.END)
        phone_entry.insert(0, values[3])

    def update_patient():
        if selected_id is None:
            messagebox.showwarning(
                "Select Patient", "Please select a patient from the table first."
            )
            return

        name = name_entry.get().strip()
        age = age_entry.get().strip()
        phone = phone_entry.get().strip()

        if not name or not age or not phone:
            messagebox.showwarning("Warning", "Please fill all fields.")
            return

        if not age.isdigit() or not 1 <= int(age) <= 120:
            messagebox.showwarning("Warning", "Enter a valid age.")
            return

        try:
            con = connect_db()
            cur = con.cursor()
            cur.execute(
                "UPDATE Patients SET name=?, age=?, phone=? WHERE patient_id=?",
                (name, int(age), phone, selected_id)
            )
            con.commit()
            con.close()

            messagebox.showinfo("Success", "Patient updated successfully!")
            clear_form()
            load_patients()

        except sqlite3.Error as e:
            messagebox.showerror("Database Error", str(e))

    def delete_patient():
        if selected_id is None:
            messagebox.showwarning(
                "Select Patient", "Please select a patient from the table first."
            )
            return

        confirm = messagebox.askyesno(
            "Confirm Delete", "Are you sure you want to delete this patient?"
        )

        if not confirm:
            return

        try:
            con = connect_db()
            cur = con.cursor()
            cur.execute(
                "DELETE FROM Patients WHERE patient_id=?",
                (selected_id,)
            )
            con.commit()
            con.close()

            messagebox.showinfo("Success", "Patient deleted successfully!")
            clear_form()
            load_patients()

        except sqlite3.Error as e:
            messagebox.showerror("Database Error", str(e))

    # Action buttons
    buttons = tk.Frame(win)
    buttons.pack(pady=10)

    tk.Button(
        buttons, text="Add Patient", width=15,
        command=add_patient
    ).grid(row=0, column=0, padx=5)

    tk.Button(
        buttons, text="Update Patient", width=15,
        command=update_patient
    ).grid(row=0, column=1, padx=5)

    tk.Button(
        buttons, text="Delete Patient", width=15,
        command=delete_patient
    ).grid(row=0, column=2, padx=5)

    tk.Button(
        buttons, text="Clear Form", width=15,
        command=clear_form
    ).grid(row=0, column=3, padx=5)

    table.bind("<<TreeviewSelect>>", select_patient)

    load_patients()

def doctor():
    import sqlite3
    from tkinter import Toplevel, Label, Entry, Button, Frame
    from tkinter import ttk, messagebox
    from pathlib import Path

    DB_PATH = Path(__file__).resolve().parent.parent / "CareDesk.db"

    win = Toplevel()
    win.title("CareDesk - Doctor Management")
    win.geometry("750x550")

    selected_id = None

    Label(
        win,
        text="Doctor Management",
        font=("Arial", 18, "bold")
    ).pack(pady=15)

    form = Frame(win)
    form.pack(pady=10)

    Label(form, text="Doctor Name").grid(row=0, column=0, padx=10, pady=8)
    name_entry = Entry(form, width=30)
    name_entry.grid(row=0, column=1, padx=10, pady=8)

    Label(form, text="Specialization").grid(row=1, column=0, padx=10, pady=8)
    specialization_entry = Entry(form, width=30)
    specialization_entry.grid(row=1, column=1, padx=10, pady=8)

    columns = ("ID", "Name", "Specialization")

    table = ttk.Treeview(
        win,
        columns=columns,
        show="headings",
        height=10
    )

    for col in columns:
        table.heading(col, text=col)
        table.column(col, width=200)

    table.pack(fill="both", expand=True, padx=15, pady=10)

    def load_doctors():
        for item in table.get_children():
            table.delete(item)

        try:
            con = sqlite3.connect(DB_PATH)
            cur = con.cursor()
            cur.execute(
                "SELECT doctor_id, name, specialization FROM Doctors"
            )
            for row in cur.fetchall():
                table.insert("", "end", values=row)
            con.close()
        except sqlite3.Error as e:
            messagebox.showerror("Database Error", str(e))

    def clear_form():
        nonlocal selected_id
        selected_id = None
        name_entry.delete(0, "end")
        specialization_entry.delete(0, "end")
        table.selection_remove(table.selection())

    def add_doctor():
        name = name_entry.get().strip()
        specialization = specialization_entry.get().strip()

        if not name or not specialization:
            messagebox.showwarning("Warning", "Please fill all fields.")
            return

        try:
            con = sqlite3.connect(DB_PATH)
            cur = con.cursor()
            cur.execute(
                "INSERT INTO Doctors (name, specialization) VALUES (?, ?)",
                (name, specialization)
            )
            con.commit()
            con.close()

            messagebox.showinfo("Success", "Doctor added successfully!")
            clear_form()
            load_doctors()

        except sqlite3.Error as e:
            messagebox.showerror("Database Error", str(e))

    def select_doctor(event):
        nonlocal selected_id

        selected = table.selection()
        if not selected:
            return

        values = table.item(selected[0], "values")
        selected_id = values[0]

        name_entry.delete(0, "end")
        name_entry.insert(0, values[1])

        specialization_entry.delete(0, "end")
        specialization_entry.insert(0, values[2])

    def update_doctor():
        if selected_id is None:
            messagebox.showwarning("Warning", "Please select a doctor first.")
            return

        name = name_entry.get().strip()
        specialization = specialization_entry.get().strip()

        if not name or not specialization:
            messagebox.showwarning("Warning", "Please fill all fields.")
            return

        try:
            con = sqlite3.connect(DB_PATH)
            cur = con.cursor()
            cur.execute(
                """UPDATE Doctors
                   SET name=?, specialization=?
                   WHERE doctor_id=?""",
                (name, specialization, selected_id)
            )
            con.commit()
            con.close()

            messagebox.showinfo("Success", "Doctor updated successfully!")
            clear_form()
            load_doctors()

        except sqlite3.Error as e:
            messagebox.showerror("Database Error", str(e))

    def delete_doctor():
        if selected_id is None:
            messagebox.showwarning("Warning", "Please select a doctor first.")
            return

        confirm = messagebox.askyesno(
            "Confirm Delete",
            "Are you sure you want to delete this doctor?"
        )

        if not confirm:
            return

        try:
            con = sqlite3.connect(DB_PATH)
            cur = con.cursor()
            cur.execute(
                "DELETE FROM Doctors WHERE doctor_id=?",
                (selected_id,)
            )
            con.commit()
            con.close()

            messagebox.showinfo("Success", "Doctor deleted successfully!")
            clear_form()
            load_doctors()

        except sqlite3.Error as e:
            messagebox.showerror(
                "Database Error",
                "Doctor could not be deleted. They may have linked appointments.\n" + str(e)
            )

    buttons = Frame(win)
    buttons.pack(pady=10)

    Button(
        buttons, text="Add Doctor", width=15,
        command=add_doctor
    ).grid(row=0, column=0, padx=5)

    Button(
        buttons, text="Update Doctor", width=15,
        command=update_doctor
    ).grid(row=0, column=1, padx=5)

    Button(
        buttons, text="Delete Doctor", width=15,
        command=delete_doctor
    ).grid(row=0, column=2, padx=5)

    Button(
        buttons, text="Clear Form", width=15,
        command=clear_form
    ).grid(row=0, column=3, padx=5)

    table.bind("<<TreeviewSelect>>", select_doctor)

    load_doctors()

def appointment():
    import sqlite3
    from pathlib import Path
    from tkinter import Toplevel, Label, Entry, Button, Frame
    from tkinter import ttk, messagebox

    DB_PATH = Path(__file__).resolve().parent.parent / "CareDesk.db"

    win = Toplevel()
    win.title("CareDesk - Appointment Management")
    win.geometry("850x600")

    selected_id = None

    Label(
        win,
        text="Appointment Management",
        font=("Arial", 18, "bold")
    ).pack(pady=12)

    form = Frame(win)
    form.pack(pady=10)

    Label(form, text="Patient ID").grid(row=0, column=0, padx=10, pady=8)
    patient_entry = Entry(form, width=30)
    patient_entry.grid(row=0, column=1, padx=10, pady=8)

    Label(form, text="Doctor ID").grid(row=1, column=0, padx=10, pady=8)
    doctor_entry = Entry(form, width=30)
    doctor_entry.grid(row=1, column=1, padx=10, pady=8)

    Label(form, text="Appointment Date").grid(row=2, column=0, padx=10, pady=8)
    date_entry = Entry(form, width=30)
    date_entry.grid(row=2, column=1, padx=10, pady=8)
    date_entry.insert(0, "YYYY-MM-DD")

    Label(form, text="Status").grid(row=3, column=0, padx=10, pady=8)
    status_box = ttk.Combobox(
        form,
        values=("Scheduled", "Completed", "Cancelled"),
        state="readonly",
        width=27
    )
    status_box.grid(row=3, column=1, padx=10, pady=8)
    status_box.set("Scheduled")

    columns = (
        "ID", "Patient ID", "Doctor ID", "Appointment Date", "Status"
    )

    table = ttk.Treeview(
        win, columns=columns, show="headings", height=10
    )

    for col in columns:
        table.heading(col, text=col)
        table.column(col, width=150)

    table.pack(fill="both", expand=True, padx=10, pady=10)

    def load_appointments():
        for item in table.get_children():
            table.delete(item)

        try:
            con = sqlite3.connect(DB_PATH)
            cur = con.cursor()
            cur.execute("""
                SELECT appointment_id, patient_id, doctor_id,
                       appointment_date, status
                FROM Appointments
            """)
            for row in cur.fetchall():
                table.insert("", "end", values=row)
            con.close()

        except sqlite3.Error as e:
            messagebox.showerror("Database Error", str(e))

    def clear_form():
        nonlocal selected_id
        selected_id = None

        patient_entry.delete(0, "end")
        doctor_entry.delete(0, "end")
        date_entry.delete(0, "end")
        status_box.set("Scheduled")
        table.selection_remove(table.selection())

    def get_form_data():
        patient_id = patient_entry.get().strip()
        doctor_id = doctor_entry.get().strip()
        appointment_date = date_entry.get().strip()
        status = status_box.get()

        if not patient_id or not doctor_id or not appointment_date:
            messagebox.showwarning("Warning", "Please fill all fields.")
            return None

        if not patient_id.isdigit() or not doctor_id.isdigit():
            messagebox.showwarning(
                "Warning", "Patient ID and Doctor ID must be numbers."
            )
            return None

        if len(appointment_date) != 10:
            messagebox.showwarning(
                "Warning", "Enter date in YYYY-MM-DD format."
            )
            return None

        from datetime import datetime
        try:
            datetime.strptime(appointment_date, "%Y-%m-%d")
        except ValueError:
            messagebox.showwarning(
                "Warning", "Enter a valid date in YYYY-MM-DD format."
            )
            return None

        return int(patient_id), int(doctor_id), appointment_date, status

    def add_appointment():
        data = get_form_data()
        if data is None:
            return

        try:
            con = sqlite3.connect(DB_PATH)
            cur = con.cursor()

            cur.execute(
                "INSERT INTO Appointments "
                "(patient_id, doctor_id, appointment_date, status) "
                "VALUES (?, ?, ?, ?)",
                data
            )

            con.commit()
            con.close()

            messagebox.showinfo(
                "Success", "Appointment added successfully!"
            )
            clear_form()
            load_appointments()

        except sqlite3.Error as e:
            messagebox.showerror("Database Error", str(e))

    def select_appointment(event):
        nonlocal selected_id

        selected = table.selection()
        if not selected:
            return

        values = table.item(selected[0], "values")
        selected_id = values[0]

        patient_entry.delete(0, "end")
        patient_entry.insert(0, values[1])

        doctor_entry.delete(0, "end")
        doctor_entry.insert(0, values[2])

        date_entry.delete(0, "end")
        date_entry.insert(0, values[3])

        status_box.set(values[4])

    def update_appointment():
        if selected_id is None:
            messagebox.showwarning(
                "Warning", "Please select an appointment first."
            )
            return

        data = get_form_data()
        if data is None:
            return

        try:
            con = sqlite3.connect(DB_PATH)
            cur = con.cursor()

            cur.execute("""
                UPDATE Appointments
                SET patient_id=?, doctor_id=?,
                    appointment_date=?, status=?
                WHERE appointment_id=?
            """, (*data, selected_id))

            con.commit()
            con.close()

            messagebox.showinfo(
                "Success", "Appointment updated successfully!"
            )
            clear_form()
            load_appointments()

        except sqlite3.Error as e:
            messagebox.showerror("Database Error", str(e))

    def delete_appointment():
        if selected_id is None:
            messagebox.showwarning(
                "Warning", "Please select an appointment first."
            )
            return

        confirm = messagebox.askyesno(
            "Confirm Delete",
            "Are you sure you want to delete this appointment?"
        )

        if not confirm:
            return

        try:
            con = sqlite3.connect(DB_PATH)
            cur = con.cursor()

            cur.execute(
                "DELETE FROM Appointments WHERE appointment_id=?",
                (selected_id,)
            )

            con.commit()
            con.close()

            messagebox.showinfo(
                "Success", "Appointment deleted successfully!"
            )
            clear_form()
            load_appointments()

        except sqlite3.Error as e:
            messagebox.showerror("Database Error", str(e))

    buttons = Frame(win)
    buttons.pack(pady=10)

    Button(
        buttons, text="Add Appointment", width=17,
        command=add_appointment
    ).grid(row=0, column=0, padx=4)

    Button(
        buttons, text="Update Appointment", width=17,
        command=update_appointment
    ).grid(row=0, column=1, padx=4)

    Button(
        buttons, text="Delete Appointment", width=17,
        command=delete_appointment
    ).grid(row=0, column=2, padx=4)

    Button(
        buttons, text="Clear Form", width=15,
        command=clear_form
    ).grid(row=0, column=3, padx=4)

    table.bind("<<TreeviewSelect>>", select_appointment)

    load_appointments()

def billing():
    import sqlite3
    from pathlib import Path
    from tkinter import Toplevel, Label, Entry, Button, Frame
    from tkinter import ttk, messagebox

    DB_PATH = Path(__file__).resolve().parent.parent / "CareDesk.db"

    con = sqlite3.connect(DB_PATH)
    cur = con.cursor()

    cur.execute("""
        CREATE TABLE IF NOT EXISTS Bills (
            bill_id INTEGER PRIMARY KEY AUTOINCREMENT,
            patient_id INTEGER NOT NULL,
            appointment_id INTEGER NOT NULL,
            amount REAL NOT NULL,
            payment_status TEXT NOT NULL
        )
    """)

    con.commit()
    con.close()

    win = Toplevel()
    win.title("CareDesk - Billing Management")
    win.geometry("850x600")

    selected_id = None

    Label(
        win, text="Billing Management",
        font=("Arial", 18, "bold")
    ).pack(pady=12)

    form = Frame(win)
    form.pack(pady=10)

    Label(form, text="Patient ID").grid(row=0, column=0, padx=10, pady=8)
    patient_entry = Entry(form, width=30)
    patient_entry.grid(row=0, column=1, padx=10, pady=8)

    Label(form, text="Appointment ID").grid(row=1, column=0, padx=10, pady=8)
    appointment_entry = Entry(form, width=30)
    appointment_entry.grid(row=1, column=1, padx=10, pady=8)

    Label(form, text="Amount (₹)").grid(row=2, column=0, padx=10, pady=8)
    amount_entry = Entry(form, width=30)
    amount_entry.grid(row=2, column=1, padx=10, pady=8)

    Label(form, text="Payment Status").grid(row=3, column=0, padx=10, pady=8)
    status_box = ttk.Combobox(
        form,
        values=("Paid", "Pending", "Cancelled"),
        state="readonly",
        width=27
    )
    status_box.grid(row=3, column=1, padx=10, pady=8)
    status_box.set("Pending")

    columns = ("Bill ID", "Patient ID", "Appointment ID", "Amount", "Status")

    table = ttk.Treeview(
        win, columns=columns, show="headings", height=10
    )

    for col in columns:
        table.heading(col, text=col)
        table.column(col, width=150)

    table.pack(fill="both", expand=True, padx=10, pady=10)

    def load_bills():
        for item in table.get_children():
            table.delete(item)

        try:
            con = sqlite3.connect(DB_PATH)
            cur = con.cursor()
            cur.execute("""
                SELECT bill_id, patient_id, appointment_id,
                       amount, payment_status
                FROM Bills
            """)

            for row in cur.fetchall():
                table.insert("", "end", values=row)

            con.close()

        except sqlite3.Error as e:
            messagebox.showerror("Database Error", str(e))

    def clear_form():
        nonlocal selected_id
        selected_id = None
        patient_entry.delete(0, "end")
        appointment_entry.delete(0, "end")
        amount_entry.delete(0, "end")
        status_box.set("Pending")
        table.selection_remove(table.selection())

    def get_data():
        patient_id = patient_entry.get().strip()
        appointment_id = appointment_entry.get().strip()
        amount = amount_entry.get().strip()
        status = status_box.get()

        if not patient_id or not appointment_id or not amount:
            messagebox.showwarning("Warning", "Please fill all fields.")
            return None

        if not patient_id.isdigit() or not appointment_id.isdigit():
            messagebox.showwarning(
                "Warning", "Patient ID and Appointment ID must be numbers."
            )
            return None

        try:
            amount = float(amount)
            if amount <= 0:
                raise ValueError
        except ValueError:
            messagebox.showwarning(
                "Warning", "Enter a valid amount greater than zero."
            )
            return None

        return int(patient_id), int(appointment_id), amount, status

    def add_bill():
        data = get_data()
        if data is None:
            return

        try:
            con = sqlite3.connect(DB_PATH)
            cur = con.cursor()
            cur.execute("""
                INSERT INTO Bills
                (patient_id, appointment_id, amount, payment_status)
                VALUES (?, ?, ?, ?)
            """, data)
            con.commit()
            con.close()

            messagebox.showinfo("Success", "Bill added successfully!")
            clear_form()
            load_bills()

        except sqlite3.Error as e:
            messagebox.showerror("Database Error", str(e))

    def select_bill(event):
        nonlocal selected_id

        selected = table.selection()
        if not selected:
            return

        values = table.item(selected[0], "values")
        selected_id = values[0]

        patient_entry.delete(0, "end")
        patient_entry.insert(0, values[1])

        appointment_entry.delete(0, "end")
        appointment_entry.insert(0, values[2])

        amount_entry.delete(0, "end")
        amount_entry.insert(0, values[3])

        status_box.set(values[4])

    def update_bill():
        if selected_id is None:
            messagebox.showwarning("Warning", "Please select a bill first.")
            return

        data = get_data()
        if data is None:
            return

        try:
            con = sqlite3.connect(DB_PATH)
            cur = con.cursor()
            cur.execute("""
                UPDATE Bills
                SET patient_id=?, appointment_id=?,
                    amount=?, payment_status=?
                WHERE bill_id=?
            """, (*data, selected_id))
            con.commit()
            con.close()

            messagebox.showinfo("Success", "Bill updated successfully!")
            clear_form()
            load_bills()

        except sqlite3.Error as e:
            messagebox.showerror("Database Error", str(e))

    def delete_bill():
        if selected_id is None:
            messagebox.showwarning("Warning", "Please select a bill first.")
            return

        confirm = messagebox.askyesno(
            "Confirm Delete", "Are you sure you want to delete this bill?"
        )
        if not confirm:
            return

        try:
            con = sqlite3.connect(DB_PATH)
            cur = con.cursor()
            cur.execute(
                "DELETE FROM Bills WHERE bill_id=?",
                (selected_id,)
            )
            con.commit()
            con.close()

            messagebox.showinfo("Success", "Bill deleted successfully!")
            clear_form()
            load_bills()

        except sqlite3.Error as e:
            messagebox.showerror("Database Error", str(e))

    def generate_receipt():
        selected = table.selection()

        if not selected:
            messagebox.showwarning(
                "Warning", "Please select a bill to generate receipt."
            )
            return

        values = table.item(selected[0], "values")

        receipt = (
            "          CAREDESK CLINIC\n"
            "           PAYMENT RECEIPT\n"
            "--------------------------------\n"
            f"Bill ID: {values[0]}\n"
            f"Patient ID: {values[1]}\n"
            f"Appointment ID: {values[2]}\n"
            f"Amount: Rs. {values[3]}\n"
            f"Payment Status: {values[4]}\n"
            "--------------------------------\n"
            "       Thank you for visiting!"
        )

        receipt_window = Toplevel(win)
        receipt_window.title("Payment Receipt")
        receipt_window.geometry("400x350")

        Label(
            receipt_window,
            text=receipt,
            font=("Courier New", 11),
            justify="left"
        ).pack(padx=20, pady=20)

        def save_receipt():
            file_path = Path(__file__).resolve().parent.parent / (
                f"Receipt_{values[0]}.txt"
            )
            file_path.write_text(receipt, encoding="utf-8")
            messagebox.showinfo(
                "Saved", f"Receipt saved as {file_path.name}"
            )

        Button(
            receipt_window,
            text="Save Receipt",
            command=save_receipt,
            width=20
        ).pack(pady=10)

    buttons = Frame(win)
    buttons.pack(pady=10)

    Button(
        buttons, text="Add Bill", width=14,
        command=add_bill
    ).grid(row=0, column=0, padx=4)

    Button(
        buttons, text="Update Bill", width=14,
        command=update_bill
    ).grid(row=0, column=1, padx=4)

    Button(
        buttons, text="Delete Bill", width=14,
        command=delete_bill
    ).grid(row=0, column=2, padx=4)

    Button(
        buttons, text="Generate Receipt", width=17,
        command=generate_receipt
    ).grid(row=0, column=3, padx=4)

    Button(
        buttons, text="Clear Form", width=14,
        command=clear_form
    ).grid(row=0, column=4, padx=4)

    table.bind("<<TreeviewSelect>>", select_bill)

    load_bills()

def show_message(section):
    messagebox.showinfo(section, section + " module is coming soon!")


root = tk.Tk()
root.title("CareDesk - Clinic Management System")
root.geometry("500x400")

tk.Label(
    root, text="CareDesk",
    font=("Arial", 24, "bold")
).pack(pady=20)

tk.Button(
    root, text="Patient Management", width=25,
    command=patient
).pack(pady=8)

tk.Button(
    root, text="Doctor Management", width=25,
    command=doctor
).pack(pady=8)

tk.Button(
    root, text="Appointments", width=25,
    command=appointment
).pack(pady=8)

tk.Button(
    root, text="Billing / Receipt", width=25,
    command=billing
).pack(pady=8)

root.mainloop()
