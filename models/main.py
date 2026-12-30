from models.patient import Patient
from models.doctor import Doctor
from models.appointment import Appointment

# Creating Patient
patient1 = Patient(101, "Rahul", 25, "9876543210")

# Creating Doctor
doctor1 = Doctor(201, "Dr. Amit", "General Physician")

# Creating Appointments
appointment1 = Appointment(301, 101, 201, "20-12-2026", "Scheduled")

appointment2 = Appointment(302, 101, 201, "21-12-2026", "Confirmed")

appointment3 = Appointment(303, 101, 201, "22-12-2026", "Pending")

# Display Patient Details
print("\n--- PATIENT DETAILS ---")
patient1.display_details()

# Display Doctor Details
print("\n--- DOCTOR DETAILS ---")
doctor1.display_details()

# Display Appointment Details
print("\n--- APPOINTMENT DETAILS ---")
appointment1.display_details()
appointment2.display_details()
appointment3.display_details(