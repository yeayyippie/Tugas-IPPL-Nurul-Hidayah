import os
from dotenv import load_dotenv
from pages.login_page import LoginPage

load_dotenv()

BASE_URL = (os.getenv("BASE_URL") or "https://the-internet.herokuapp.com").strip()
VALID_USER = (os.getenv("TEST_USER") or "tomsmith").strip()
VALID_PASS = (os.getenv("TEST_PASS") or "SuperSecretPassword!").strip()


def test_login_berhasil(driver):
    """Skenario 1: Verifikasi login berhasil dengan kredensial valid."""
    login_page = LoginPage(driver, BASE_URL)
    login_page.open()
    login_page.login(VALID_USER, VALID_PASS)

    flash_text = login_page.get_flash_message()
    assert "You logged into a secure area!" in flash_text
    assert "/secure" in driver.current_url


def test_login_gagal_password_salah(driver):
    """Skenario 2: Verifikasi login gagal saat menggunakan password yang salah."""
    login_page = LoginPage(driver, BASE_URL)
    login_page.open()
    login_page.login(VALID_USER, "PasswordSalah123!")

    flash_text = login_page.get_flash_message()
    assert "Your password is invalid!" in flash_text