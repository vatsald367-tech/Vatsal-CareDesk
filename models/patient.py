class Patient:

    def __init__(self, patient_id, name, age, phone):
        self.patient_id = patient_id
        self.name = name
        self.age = age
        self.phone = phone

    def display_details(self):
        print("Patient ID:", self.patient_id)
        print("Name:", self.name)
        print("Age:", self.age)
        print("Phone:", self.phone)
        print("--------------------")


# Creating three objects

patient1 = Patient(101, "Rahul", 25, "9876543210")
patient2 = Patient(102, "Amit", 30, "9876543211")
patient3 = Patient(103, "Priya", 22, "9876543212")

# Displaying details

patient1.display_details()
patient2.display_details()
patient3.display_details()

