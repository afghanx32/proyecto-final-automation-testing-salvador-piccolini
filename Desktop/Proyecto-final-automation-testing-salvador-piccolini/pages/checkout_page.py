from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class CheckoutPage(BasePage):
    FIRST_NAME = (By.ID, "first-name")
    LAST_NAME = (By.ID, "last-name")
    POSTAL_CODE = (By.ID, "postal-code")
    CONTINUE_BUTTON = (By.ID, "continue")
    ERROR_BANNER = (By.CSS_SELECTOR, "[data-test='error']")

    def submit_info(self, first_name: str, last_name: str, postal_code: str) -> None:
        self.type_text(self.FIRST_NAME, first_name, "nombre")
        self.type_text(self.LAST_NAME, last_name, "apellido")
        self.type_text(self.POSTAL_CODE, postal_code, "código postal")
        self.click(self.CONTINUE_BUTTON, "botón Continue")

    def get_error_message(self) -> str:
        return self.get_text(self.ERROR_BANNER)