class ClinicManager:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance.doctors = [
                "Dr. Hasan (Medicine)",
                "Dr. Nadia (Cardiology)",
                "Dr. Karim (Orthopedics)"
            ]
            cls._instance.appointments = []
        return cls._instance

    def show_doctors(self):
        print("\n--- Available Doctors ---")
        for i, doc in enumerate(self.doctors, 1):
            print(f"{i}. {doc}")

    def book_appointment(self, patient_name, doc_index, date):
        if 1 <= doc_index <= len(self.doctors):
            doctor = self.doctors[doc_index - 1]
            appointment = {
                "id": len(self.appointments) + 1,
                "patient": patient_name,
                "doctor": doctor,
                "date": date
            }
            self.appointments.append(appointment)
            print(f"\nSuccess! Appointment booked for {patient_name} with {doctor} on {date}.")
            return True
        else:
            print("\nInvalid doctor selection!")
            return False

    def view_appointments(self):
        print("\n--- Booked Appointments ---")
        if not self.appointments:
            print("No appointments booked yet.")
            return
        for app in self.appointments:
            print(f"ID: {app['id']} | Patient: {app['patient']} | Doctor: {app['doctor']} | Date: {app['date']}")

    def cancel_appointment(self, app_id):
        for app in self.appointments:
            if app["id"] == app_id:
                self.appointments.remove(app)
                print(f"\nAppointment ID {app_id} cancelled successfully.")
                return True
        print(f"\nAppointment ID {app_id} not found.")
        return False


def main():
    clinic = ClinicManager()
    while True:
        print("\n=== Clinic Appointment System ===")
        print("1. View Available Doctors")
        print("2. Book Appointment")
        print("3. View Booked Appointments")
        print("4. Cancel Appointment")
        print("5. Exit")

        choice = input("Enter choice (1-5): ")

        if choice == "1":
            clinic.show_doctors()
        elif choice == "2":
            clinic.show_doctors()
            name = input("Enter Patient Name: ")
            doc_num = int(input("Select Doctor Number: "))
            date = input("Enter Date (DD-MM-YYYY): ")
            clinic.book_appointment(name, doc_num, date)
        elif choice == "3":
            clinic.view_appointments()
        elif choice == "4":
            clinic.view_appointments()
            app_id = int(input("Enter Appointment ID to cancel: "))
            clinic.cancel_appointment(app_id)
        elif choice == "5":
            print("Exiting system. Goodbye!")
            break
        else:
            print("Invalid option. Try again.")


if __name__ == "__main__":
    main()