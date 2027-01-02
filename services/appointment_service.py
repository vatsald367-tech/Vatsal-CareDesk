import sqlite3


# DATABASE CONNECTION
def connect_db():
    conn = sqlite3.connect("CareDesk.db")
    conn.execute("PRAGMA foreign_keys = ON")

    cursor = conn.cursor()

    # CREATE APPOINTMENTS TABLE IF NOT EXISTS
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS Appointments (
            appointment_id INTEGER PRIMARY KEY AUTOINCREMENT,
            patient_id INTEGER,
            doctor_id INTEGER,
            appointment_date TEXT,
            status TEXT,
            FOREIGN KEY (patient_id) REFERENCES Patients(patient_id),
            FOREIGN KEY (doctor_id) REFERENCES Doctors(doctor_id)
        )
    """)

    conn.commit()
    return conn


# DISPLAY PATIENTS
def show_patients():
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("SELECT patient_id, name FROM Patients")
    records = cursor.fetchall()

    print("\n--- AVAILABLE PATIENTS ---")

    for patient in records:
        print(patient)

    conn.close()
    return len(records)


# DISPLAY DOCTORS
def show_doctors():
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("SELECT doctor_id, name FROM Doctors")
    records = cursor.fetchall()

    print("\n--- AVAILABLE DOCTORS ---")

    for doctor in records:
        print(doctor)

    conn.close()
    return len(records)


# CREATE APPOINTMENT
def add_appointment(patient_id, doctor_id, appointment_date, status):
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO Appointments
        (patient_id, doctor_id, appointment_date, status)
        VALUES (?, ?, ?, ?)
    """, (patient_id, doctor_id, appointment_date, status))

    conn.commit()
    conn.close()

    print("\nAppointment added successfully!")


# READ APPOINTMENTS
def view_appointments():
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT
            a.appointment_id,
            p.name,
            d.name,
            a.appointment_date,
            a.status
        FROM Appointments a
        LEFT JOIN Patients p
            ON a.patient_id = p.patient_id
        LEFT JOIN Doctors d
            ON a.doctor_id = d.doctor_id
    """)

    records = cursor.fetchall()

    print("\n========== APPOINTMENT RECORDS ==========")

    if records:
        for appointment in records:
            print("\nAppointment ID:", appointment[0])
            print("Patient Name:", appointment[1])
            print("Doctor Name:", appointment[2])
            print("Date:", appointment[3])
            print("Status:", appointment[4])
    else:
        print("No appointments found.")

    conn.close()


# UPDATE APPOINTMENT
def update_appointment(appointment_id, new_status):
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        UPDATE Appointments
        SET status = ?
        WHERE appointment_id = ?
    """, (new_status, appointment_id))

    conn.commit()

    if cursor.rowcount > 0:
        print("\nAppointment updated successfully!")
    else:
        print("\nAppointment ID not found.")

    conn.close()


# DELETE APPOINTMENT
def delete_appointment(appointment_id):
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        DELETE FROM Appointments
        WHERE appointment_id = ?
    """, (appointment_id,))

    conn.commit()

    if cursor.rowcount > 0:
        print("\nAppointment deleted successfully!")
    else:
        print("\nAppointment ID not found.")

    conn.close()


# MAIN PROGRAM
if __name__ == "__main__":

    while True:

        print("\n================================")
        print("   CAREDESK APPOINTMENT MANAGEMENT")
        print("================================")
        print("1. Add Appointment")
        print("2. View Appointments")
        print("3. Update Appointment")
        print("4. Delete Appointment")
        print("5. Exit")

        choice = input("\nEnter your choice: ")

        try:

            if choice == "1":

                patient_count = show_patients()

                if patient_count == 0:
                    print("Please add a patient first.")
                    continue

                patient_id = int(input("\nEnter Patient ID: "))

                doctor_count = show_doctors()

                if doctor_count == 0:
                    print("Please add a doctor first.")
                    continue

                doctor_id = int(input("\nEnter Doctor ID: "))

                appointment_date = input(
                    "Enter Appointment Date (YYYY-MM-DD): "
                )

                status = input("Enter Appointment Status: ")

                if not appointment_date.strip() or not status.strip():
                    print("Date and status cannot be empty.")
                    continue

                add_appointment(
                    patient_id,
                    doctor_id,
                    appointment_date,
                    status
                )

            elif choice == "2":

                view_appointments()

            elif choice == "3":

                view_appointments()

                appointment_id = int(
                    input("\nEnter Appointment ID to update: ")
                )

                new_status = input("Enter New Status: ")

                update_appointment(
                    appointment_id,
                    new_status
                )

            elif choice == "4":

                view_appointments()

                appointment_id = int(
                    input("\nEnter Appointment ID to delete: ")
                )

                delete_appointment(appointment_id)

            elif choice == "5":

                print("\nThank you for using CareDesk!")
                break

            else:

                print("Invalid choice. Please try again.")

        except ValueError:

            print("\nPlease enter a valid numeric ID.")

        except sqlite3.IntegrityError:

            print("\nInvalid Patient ID or Doctor ID.")

        except sqlite3.Error as e:

            print("\nDatabase Error:", e)