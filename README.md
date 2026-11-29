# RUET Medical Clinic Appointment System

A Python-based Clinic Appointment Management System built for **CSE 3206 (Software Engineering Sessional)** following the **Agile Scrum** process model.

## Functional Modules
1. **Doctor Management:** View and add doctors with departments and consultation fees.
2. **Patient Registration:** Register regular and RUET student patients.
3. **Appointment Booking & Cancellation:** Book and cancel appointments with persistent JSON storage (`clinic_data.json`).
4. **Billing & Fee Calculation:** Automatic fee calculation using Strategy Pattern (50% discount for students).
5. **Reporting:** View all booked and cancelled appointments.

## Design Patterns Used
- **Singleton (Creational):** `ClinicDatabase` ensures a single shared JSON storage instance.
- **Facade (Structural):** `ClinicFacade` provides a unified interface across all 5 modules.
- **Strategy (Behavioral):** `RegularFeeStrategy` and `StudentDiscountStrategy` handle dynamic billing rules.

## How to Run & Test
- **Run CLI Application:** `python clinic.py`
- **Run Unit Tests & Coverage:** `coverage run -m unittest test_clinic.py && coverage report -m`
- **Run Selenium UI Test:** `python test_selenium.py`