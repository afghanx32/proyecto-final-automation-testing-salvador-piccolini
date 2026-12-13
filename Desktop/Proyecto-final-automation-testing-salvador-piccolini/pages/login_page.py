from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class LoginPage(BasePage):
    URL = "https://www.saucedemo.com/"

    USERNAME_INPUT = (By.ID, "user-name")
    PASSWORD_INPUT = (By.ID, "password")
    LOGIN_BUTTON = (By.ID, "login-button")
    ERROR_BANNER = (By.CSS_SELECTOR, "[data-test='error']")

    def load(self) -> "LoginPage":
        self.open(self.URL)
        return self

    def login(self, username: str, password: str) -> None:
        self.type_text(self.USERNAME_INPUT, username, "usuario")
        self.type_text(self.PASSWORD_INPUT, password, "contraseña")
        self.click(self.LOGIN_BUTTON, "botón Login")

    def get_error_message(self) -> str:
        return self.get_text(self.ERROR_BANNER)