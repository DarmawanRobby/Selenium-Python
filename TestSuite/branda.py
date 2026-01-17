import sys, os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
import unittest
from lib.func import rd
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import HtmlTestRunner
import allure


class TestBranda(unittest.TestCase):
    @allure.title("Verifikasi input nama di halaman Branda")
    def test_TC002_AksesBranda(self):
        self.driver = rd.open_browser()
        print( self.driver.title)
        with allure.step("Open Menu Bantuan"):
            rd.click_dropdown_menu( self.driver, "Bantuan", "Kontak Kami")
        with allure.step("Input Form"):
            rd.input_text( self.driver, "//input[@placeholder='Nama kamu']","Robby Darmawan",   timeout=10, label="Nama")
            rd.input_text( self.driver, "//input[@placeholder='Email']","robbyd2410@gmail.com", timeout=10, label="Email")
            rd.input_text( self.driver, "//input[@placeholder='Nomor Telepon']","087803266599", timeout=10, label="Nomor Hp")
            rd.input_text( self.driver, "//input[@placeholder='Subjek']","tidak ada subject",   timeout=10, label="Subjek")
            rd.input_text( self.driver, "//textarea[@placeholder='Pesan Kamu']","test",         timeout=10, label="Pesan Kamu")
        print( self.driver.title)
        self.driver.quit()

if __name__ == "__main__":
    unittest.main(
        testRunner=HtmlTestRunner.HTMLTestRunner(output='report', report_name='hasil_test')
    )