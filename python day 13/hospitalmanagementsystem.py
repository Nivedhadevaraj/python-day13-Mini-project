# class Doctor:
#     def __init__(self,name,specilisation,timing):
#         self.name=name
#         self.speialisation=specialisation
#         self.timing=timing
#     def available(self):
#         print(f"{self.name} is available on {self.timing}")
# doctor1=doctor        
# class Patient:
#     def __init__(self,patname,age,diseaseprescribed)  :
#         self.patname=patname
#         self.age=age 
#         self.diseaseprescribed=diseaseprescribed  
# class Hospital:
#     def __init__(self,doctor,patient,appointment):
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

class Doctor(Person):
    def __init__(self, name, age, specialization, timings):
        super().__init__(name, age)
        self.specialization = specialization
        self.timings = timings

class Patient(Person):
    def __init__(self, name, age, disease):
        super().__init__(name, age)
        self.disease = disease

class Hospital:
    def __init__(self):
        self.doctors = []
        self.patients = []
        self.appointments = []

    def add_doctor(self, name, age, specialization, timings):
        d = Doctor(name, age, specialization, timings)
        self.doctors.append(d)
        print("Doctor added successfully!")

    def add_patient(self, name, age, disease):
        p = Patient(name, age, disease)
        self.patients.append(p)
        print("Patient registered successfully!")

    def book_appointment(self, patient_name, doctor_name):
        doctor = None
        patient = None

        for d in self.doctors:
           if d.name == doctor_name:
              doctor = d
              break

        for p in self.patients:
           if p.name == patient_name:
              patient = p
              break

        if doctor and patient:
            self.appointments.append((doctor, patient))
            print("Appointment booked successfully!")
        else:
            print("Doctor or Patient not found.")


    def show_doctors(self):
        print("\n--- Doctors List ---")
        for d in self.doctors:
            print(f"Dr.{d.name} ({d.specialization}) - {d.timings}")

    def show_appointments(self):
        print("\n--- Appointments ---")
        for d, p in self.appointments:
            print(f"{p.name} (Disease: {p.disease}) → Dr.{d.name} ({d.specialization})")
h = Hospital()

while True:
    print("\n1. Add Doctor")
    print("2. Register Patient")
    print("3. Book Appointment")
    print("4. Show Doctors")
    print("5. Show Appointments")
    print("6. Exit")
    ch = input("Enter choice: ")

    if ch == "1":
        n = input("Doctor Name: ")
        a = int(input("Age: "))
        s = input("Specialization: ")
        t = input("Available Timings: ")
        h.add_doctor(n, a, s, t)
    elif ch == "2":
        n = input("Patient Name: ")
        a = int(input("Age: "))
        d = input("Disease: ")
        h.add_patient(n, a, d)
    elif ch == "3":
        p = input("Patient Name: ")
        d = input("Doctor Name: ")
        h.book_appointment(p, d)
    elif ch == "4":
        h.show_doctors()
    elif ch == "5":
        h.show_appointments()
    elif ch == "6":
        print("Exiting... Stay Healthy!")
        break
    else:
        print("Invalid choice!")

