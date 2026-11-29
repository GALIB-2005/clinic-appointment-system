import json
import os


# 1. BEHAVIORAL PATTERN: Strategy Pattern (Fee Calculation)
class FeeStrategy:
    def calculate_fee(self, base_fee):
        return base_fee


class RegularFeeStrategy(FeeStrategy):
    def calculate_fee(self, base_fee):
        return base_fee


class StudentDiscountStrategy(FeeStrategy):
    def calculate_fee(self, base_fee):
        return base_fee * 0.5  # 50% discount for students


# 2. CREATIONAL PATTERN: Singleton Pattern (Central Database/State Manager)
class ClinicDatabase:
    _instance = None

    def __new__(cls, filename="clinic_data.json"):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance.filename = filename
            cls._instance.data = cls._instance._load_data()
        return cls._instance

    def _load_data(self):
        if os.path.exists(self.filename):
            with open(self.filename, "r") as f:
                return json.load(f)
        return {
            "doctors": [
                {"id": 1, "name": "Dr. M. Hasan (Professor)", "dept": "Medicine", "fee": 650},
                {"id": 2, "name": "Dr. Nadia", "dept": "Cardiology", "fee": 800},
                {"id": 3, "name": "Dr. Karim", "dept": "Orthopedics", "fee": 600}
            ],
            "patients": [],
            "appointments": []
        }

    def save_data(self):
        with open(self.filename, "w") as f:
            json.dump(self.data, f, indent=4)


# 3. STRUCTURAL PATTERN: Facade Pattern (Unified Interface for 5 Modules)
class ClinicFacade:
    def __init__(self, db=None):
        self.db = db if db else ClinicDatabase()

    # Module 1: Doctor Management
    def list_doctors(self):
        return self.db.data["doctors"]

    def add_doctor(self, name, dept, fee):
        doc_id = len(self.db.data["doctors"]) + 1
        doctor = {"id": doc_id, "name": name, "dept": dept, "fee": fee}
        self.db.data["doctors"].append(doctor)
        self.db.save_data()
        return doctor

    # Module 2: Patient Registration
    def register_patient(self, name, age, is_student=False):
        pat_id = len(self.db.data["patients"]) + 1
        patient = {"id": pat_id, "name": name, "age": age, "is_student": is_student}
        self.db.data["patients"].append(patient)
        self.db.save_data()
        return patient

    # Module 4: Billing Module (uses Strategy Pattern)
    def compute_bill(self, base_fee, is_student):
        strategy = StudentDiscountStrategy() if is_student else RegularFeeStrategy()
        return strategy.calculate_fee(base_fee)

    # Module 3: Appointment Booking & Cancellation
    def book_appointment(self, patient_id, doctor_id, date):
        patient = next((p for p in self.db.data["patients"] if p["id"] == patient_id), None)
        doctor = next((d for d in self.db.data["doctors"] if d["id"] == doctor_id), None)

        if not patient or not doctor:
            return None

        final_fee = self.compute_bill(doctor["fee"], patient["is_student"])
        app_id = len(self.db.data["appointments"]) + 1
        appointment = {
            "id": app_id,
            "patient_name": patient["name"],
            "doctor_name": doctor["name"],
            "date": date,
            "fee_paid": final_fee,
            "status": "Booked"
        }
        self.db.data["appointments"].append(appointment)
        self.db.save_data()
        return appointment

    def cancel_appointment(self, app_id):
        for app in self.db.data["appointments"]:
            if app["id"] == app_id and app["status"] == "Booked":
                app["status"] = "Cancelled"
                self.db.save_data()
                return True
        return False

    # Module 5: Reporting & Search
    def get_all_appointments(self):
        return self.db.data["appointments"]


def main():
    clinic = ClinicFacade()
    while True:
        print("\n=== RUET Medical Clinic System ===")
        print("1. View Doctors")
        print("2. Add New Doctor")
        print("3. Register Patient")
        print("4. Book Appointment")
        print("5. View All Appointments")
        print("6. Cancel Appointment")
        print("7. Exit")

        choice = input("Enter choice (1-7): ")

        if choice == "1":
            for d in clinic.list_doctors():
                print(f"ID: {d['id']} | {d['name']} ({d['dept']}) - Fee: {d['fee']} BDT")
        elif choice == "2":
            name = input("Doctor Name: ")
            dept = input("Department: ")
            fee = float(input("Consultation Fee: "))
            clinic.add_doctor(name, dept, fee)
            print("Doctor added!")
        elif choice == "3":
            name = input("Patient Name: ")
            age = int(input("Age: "))
            st = input("Is Student? (y/n): ").lower() == "y"
            p = clinic.register_patient(name, age, st)
            print(f"Patient registered with ID: {p['id']}")
        elif choice == "4":
            pid = int(input("Patient ID: "))
            did = int(input("Doctor ID: "))
            date = input("Date (DD-MM-YYYY): ")
            app = clinic.book_appointment(pid, did, date)
            if app:
                print(f"Booked! Appointment ID: {app['id']} | Fee: {app['fee_paid']} BDT")
            else:
                print("Invalid Patient ID or Doctor ID!")
        elif choice == "5":
            for a in clinic.get_all_appointments():
                print(f"ID: {a['id']} | {a['patient_name']} -> {a['doctor_name']} | {a['date']} | {a['fee_paid']} BDT [{a['status']}]")
        elif choice == "6":
            aid = int(input("Appointment ID to cancel: "))
            if clinic.cancel_appointment(aid):
                print("Appointment cancelled!")
            else:
                print("Appointment not found!")
        elif choice == "7":
            break
        else:
            print("Invalid choice!")


if __name__ == "__main__":
    main()