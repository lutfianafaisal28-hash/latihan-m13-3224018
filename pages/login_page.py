"""Page Object Model (POM) untuk halaman login — sesuai materi M11."""

from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


class LoginPage:
    """Menyembunyikan detail selektor di satu tempat agar script mudah dirawat."""

    URL_PATH = "/login"

    FIELD_USERNAME = (By.ID, "username")
    FIELD_PASSWORD = (By.ID, "password")
    BUTTON_SUBMIT = (By.CSS_SELECTOR, "button[type='submit']")
    LABEL_MESSAGE = (By.ID, "flash")
    LINK_LOGOUT = (By.LINK_TEXT, "Logout")

    def __init__(self, driver, base_url: str):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)
        self.base_url = base_url.rstrip("/")

    def open(self):
        self.driver.get(f"{self.base_url}{self.URL_PATH}")
        return self

    def fill_credentials(self, username: str, password: str):
        self.wait.until(EC.visibility_of_element_located(self.FIELD_USERNAME)).send_keys(
            username
        )
        self.driver.find_element(*self.FIELD_PASSWORD).send_keys(password)
        return self

    def submit(self):
        self.driver.find_element(*self.BUTTON_SUBMIT).click()
        return self

    def message(self) -> str:
        return self.wait.until(EC.visibility_of_element_located(self.LABEL_MESSAGE)).text

    def is_login_successful(self) -> bool:
        return len(self.driver.find_elements(*self.LINK_LOGOUT)) > 0
