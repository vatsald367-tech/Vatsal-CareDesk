import sqlite3


# DATABASE CONNECTION
def connect_db():
    conn = sqlite3.connect("CareDesk.db")
    conn.execute("PRAGMA foreign_keys = ON")
    return conn


# SHOW PATIENTS
def show_patients():
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("SELECT patient_id, name FROM Patients")
    records = cursor.fetchall()

    print("\n--- AVAILABLE PATIENTS ---")
    for patient in records:
        print(patient)

    if not records:
        print("No patients found.")

    conn.close()


# SHOW DOCTORS
def show_doctors():
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("SELECT doctor_id, name FROM Doctors")
    records = cursor.fetchall()

    print("\n--- AVAILABLE DOCTORS ---")
    for doctor in records:
        print(doctor)

    if not records:
        print("No doctors found.")

    conn.close()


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
    print("Appointment added successfully!")


# READ APPOINTMENTS
def view_appointments():
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM Appointments")
    records = cursor.fetchall()

    print("\n--- APPOINTMENT RECORDS ---")

    if records:
        for appointment in records:
            print(appointment)
    else:
        print("No appointments found.")

    conn.close()


# UPDATE APPOINTMENT STATUS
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
        print("Appointment updated successfully!")
    else:
        print("Appointment ID not found.")

    conn.close()


# DELETE APPOINTMENT
def delete_appointment(appointment_id):
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM Appointments WHERE appointment_id = ?",
        (appointment_id,)
    )

    conn.commit()

    if cursor.rowcount > 0:
        print("Appointment deleted successfully!")
    else:
        print("Appointment ID not found.")

    conn.close()


# MAIN MENU
if __name__ == "__main__":

    while True:
        print("\n===== CAREDESK APPOINTMENT MANAGEMENT =====")
        print("1. Add Appointment")
        print("2. View Appointments")
        print("3. Update Appointment")
        print("4. Delete Appointment")
        print("5. Exit")

        choice = input("Enter your choice: ")

        try:
            if choice == "1":
                show_patients()
                patient_id = int(input("\nEnter Patient ID: "))

                show_doctors()
                doctor_id = int(input("Enter Doctor ID: "))

                appointment_date = input(
                    "Enter Appointment Date (YYYY-MM-DD): "
                )
                status = input("Enter Status: ")

                add_appointment(
                    patient_id,
                    doctor_id,
                    appointment_date,
                    status
                )

            elif choice == "2":
                view_appointments()

            elif choice == "3":
                appointment_id = int(
                    input("Enter Appointment ID: ")
                )
                new_status = input("Enter New Status: ")

                update_appointment(appointment_id, new_status)

            elif choice == "4":
                appointment_id = int(
                    input("Enter Appointment ID: ")
                )

                delete_appointment(appointment_id)

            elif choice == "5":
                print("Thank you for using CareDesk!")
                break

            else:
                print("Invalid choice!")

        except ValueError:
            print("Please enter a valid numeric ID.")

        except sqlite3.IntegrityError:
            print("Invalid Patient ID or Doctor ID.")

        except sqlite3.Error as e:
            print("Database error:", e)
            