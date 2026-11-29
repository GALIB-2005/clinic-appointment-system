import os
import time
import unittest
from selenium import webdriver
from selenium.webdriver.common.by import By


class TestClinicSelenium(unittest.TestCase):

    def setUp(self):
        self.driver = webdriver.Chrome()
        file_path = "file://" + os.path.abspath("portal.html")
        self.driver.get(file_path)

    def test_booking_workflow_in_browser(self):
        driver = self.driver
        self.assertIn("RUET Medical Clinic", driver.title)

        driver.find_element(By.ID, "patient-name").send_keys("Galib")
        driver.find_element(By.ID, "is-student").click()
        driver.find_element(By.ID, "book-btn").click()

        time.sleep(2)  # Pause briefly so you can see the result in browser
        msg = driver.find_element(By.ID, "confirmation-msg").text
        self.assertIn("Confirmed: Galib booked with Dr. M. Hasan (Professor) | Fee: 325 BDT", msg)

    def tearDown(self):
        self.driver.quit()


if __name__ == "__main__":
    unittest.main()