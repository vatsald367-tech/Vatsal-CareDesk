import sqlite3

def connect_db():
    return sqlite3.connect("CareDesk.db")


# CREATE - Add Doctor
def add_doctor(name, specialization):
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO Doctors (name, specialization) VALUES (?, ?)",
        (name, specialization)
    )

    conn.commit()
    conn.close()
    print("Doctor added successfully!")


# READ - View Doctors
def view_doctors():
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM Doctors")
    records = cursor.fetchall()

    print("\n--- DOCTOR RECORDS ---")

    if records:
        for doctor in records:
            print(doctor)
    else:
        print("No doctor records found.")

    conn.close()


# UPDATE - Update Specialization
def update_doctor(doctor_id, new_specialization):
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute(
        "UPDATE Doctors SET specialization = ? WHERE doctor_id = ?",
        (new_specialization, doctor_id)
    )

    conn.commit()

    if cursor.rowcount > 0:
        print("Doctor updated successfully!")
    else:
        print("Doctor ID not found.")

    conn.close()


# DELETE - Delete Doctor
def delete_doctor(doctor_id):
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM Doctors WHERE doctor_id = ?",
        (doctor_id,)
    )

    conn.commit()

    if cursor.rowcount > 0:
        print("Doctor deleted successfully!")
    else:
        print("Doctor ID not found.")

    conn.close()


# MAIN PROGRAM
if __name__ == "__main__":

    while True:
        print("\n===== CAREDESK DOCTOR MANAGEMENT =====")
        print("1. Add Doctor")
        print("2. View Doctors")
        print("3. Update Doctor")
        print("4. Delete Doctor")
        print("5. Exit")

        choice = input("Enter your choice: ")

        try:
            if choice == "1":
                name = input("Enter doctor name: ")
                specialization = input("Enter specialization: ")
                add_doctor(name, specialization)

            elif choice == "2":
                view_doctors()

            elif choice == "3":
                doctor_id = int(input("Enter doctor ID: "))
                specialization = input("Enter new specialization: ")
                update_doctor(doctor_id, specialization)

            elif choice == "4":
                doctor_id = int(input("Enter doctor ID: "))
                delete_doctor(doctor_id)

            elif choice == "5":
                print("Thank you for using CareDesk!")
                break

            else:
                print("Invalid choice!")

        except ValueError:
            print("Please enter a valid numeric ID.")

        except sqlite3.Error as e:
            print("Database error:", e)

import sqlite3

conn = sqlite3.connect("CareDesk.db")
cursor = conn.cursor()

name = input("Enter Doctor Name: ")
specialization = input("Enter Specialization: ")

cursor.execute(
    "INSERT INTO Doctors (name, specialization) VALUES (?, ?)",
    (name, specialization)
)

conn.commit()

print("Doctor added successfully!")

cursor.execute("SELECT * FROM Doctors")
for doctor in cursor.fetchall():
    print(doctor)

conn.close()
