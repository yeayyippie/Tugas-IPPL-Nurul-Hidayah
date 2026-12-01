from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class LoginPage:
    # Locators halaman /login pada the-internet.herokuapp.com
    USERNAME_INPUT = (By.ID, "username")
    PASSWORD_INPUT = (By.ID, "password")
    LOGIN_BUTTON = (By.CSS_SELECTOR, "button[type='submit']")
    FLASH_MESSAGE = (By.ID, "flash")

    def __init__(self, driver, base_url: str):
        self.driver = driver
        self.base_url = base_url.rstrip("/")
        self.wait = WebDriverWait(driver, 15)

    def open(self):
        self.driver.get(f"{self.base_url}/login")
        self.wait.until(EC.visibility_of_element_located(self.USERNAME_INPUT))

    def login(self, username: str, password: str):
        user_field = self.wait.until(EC.visibility_of_element_located(self.USERNAME_INPUT))
        user_field.clear()
        user_field.send_keys(username)

        pass_field = self.wait.until(EC.visibility_of_element_located(self.PASSWORD_INPUT))
        pass_field.clear()
        pass_field.send_keys(password)

        login_btn = self.wait.until(EC.element_to_be_clickable(self.LOGIN_BUTTON))
        login_btn.click()

    def get_flash_message(self) -> str:
        flash_el = self.wait.until(EC.visibility_of_element_located(self.FLASH_MESSAGE))
        return flash_el.text.strip()