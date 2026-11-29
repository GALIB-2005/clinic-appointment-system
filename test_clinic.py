import unittest
from unittest.mock import MagicMock
from clinic import (
    ClinicDatabase,
    ClinicFacade,
    RegularFeeStrategy,
    StudentDiscountStrategy
)


class TestClinicSystem(unittest.TestCase):

    def setUp(self):
        self.mock_db = MagicMock()
        self.mock_db.data = {
            "doctors": [
                {"id": 1, "name": "Dr. Hasan", "dept": "Medicine", "fee": 500}
            ],
            "patients": [],
            "appointments": []
        }
        self.clinic = ClinicFacade(db=self.mock_db)

    def test_singleton_database(self):
        db1 = ClinicDatabase("test_temp.json")
        db2 = ClinicDatabase("test_temp.json")
        self.assertIs(db1, db2)

    def test_fee_strategies(self):
        regular = RegularFeeStrategy()
        student = StudentDiscountStrategy()
        self.assertEqual(regular.calculate_fee(600), 600)
        self.assertEqual(student.calculate_fee(600), 300)

    def test_add_and_list_doctors(self):
        doc = self.clinic.add_doctor("Dr. Sara", "ENT", 400)
        self.assertEqual(doc["name"], "Dr. Sara")
        self.assertEqual(len(self.clinic.list_doctors()), 2)
        self.mock_db.save_data.assert_called_once()

    def test_register_patient(self):
        patient = self.clinic.register_patient("Galib", 22, is_student=True)
        self.assertEqual(patient["id"], 1)
        self.assertTrue(patient["is_student"])
        self.mock_db.save_data.assert_called_once()

    def test_book_and_cancel_appointment_with_mock(self):
        self.clinic.register_patient("Galib", 22, is_student=True)
        app = self.clinic.book_appointment(patient_id=1, doctor_id=1, date="01-12-2026")
        self.assertIsNotNone(app)
        self.assertEqual(app["fee_paid"], 250)
        self.assertEqual(app["status"], "Booked")

        cancelled = self.clinic.cancel_appointment(app["id"])
        self.assertTrue(cancelled)
        self.assertEqual(self.clinic.get_all_appointments()[0]["status"], "Cancelled")

    def test_invalid_appointment_and_cancel(self):
        self.assertIsNone(self.clinic.book_appointment(99, 1, "01-12-2026"))
        self.assertFalse(self.clinic.cancel_appointment(99))


if __name__ == "__main__":
    unittest.main()