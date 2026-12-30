class Doctor:

    def __init__(self, doctor_id, name, specialty):
        self.doctor_id = doctor_id
        self.name = name
        self.specialty = specialty

    def display_details(self):
        print("Doctor ID:", self.doctor_id)
        print("Name:", self.name)
        print("Specialty:", self.specialty)

Doctor1 = Doctor(1001, "parmar", "MBBS")

Doctor1.display_details()