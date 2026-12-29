import sqlite3

# Database connection
def connect_db():
    return sqlite3.connect("CareDesk.db")


# CREATE - Add new patient
def add_patient(name, age, phone):
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO Patients (name, age, phone) VALUES (?, ?, ?)",
        (name, age, phone)
    )

    conn.commit()
    conn.close()

    print("Patient added successfully!")


# READ - Display all patients
def view_patients():
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM Patients")
    records = cursor.fetchall()

    print("\n--- PATIENT RECORDS ---")

    if records:
        for patient in records:
            print(patient)
    else:
        print("No patient records found.")

    conn.close()


# UPDATE - Update patient phone number
def update_patient(patient_id, new_phone):
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute(
        "UPDATE Patients SET phone = ? WHERE patient_id = ?",
        (new_phone, patient_id)
    )

    conn.commit()

    if cursor.rowcount > 0:
        print("Patient updated successfully!")
    else:
        print("Patient ID not found.")

    conn.close()


# DELETE - Delete patient
def delete_patient(patient_id):
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM Patients WHERE patient_id = ?",
        (patient_id,)
    )

    conn.commit()

    if cursor.rowcount > 0:
        print("Patient deleted successfully!")
    else:
        print("Patient ID not found.")

    conn.close()


# MAIN PROGRAM
if __name__ == "__main__":

    print("CAREDESK PATIENT MANAGEMENT")

    print("\n1. Display Patients")
    view_patients()

    print("\n2. Update Patient ID 1")
    update_patient(1, "9999999999")

    print("\n3. Display Updated Records")
    view_patients()

    print("\n4. Delete Patient ID 1")
    delete_patient(1)

    print("\n5. Final Patient Records")
    view_patients()

    print("\nCRUD Operations Ready!")

import sqlite3

conn = sqlite3.connect("CareDesk.db")
cursor = conn.cursor()

name = input("Enter Patient Name: ")
age = int(input("Enter Patient Age: "))
phone = input("Enter Patient Phone: ")

cursor.execute(
    "INSERT INTO Patients (name, age, phone) VALUES (?, ?, ?)",
    (name, age, phone)
)

conn.commit()

print("Patient added successfully!")

cursor.execute("SELECT * FROM Patients")
for patient in cursor.fetchall():
    print(patient)

conn.close()
