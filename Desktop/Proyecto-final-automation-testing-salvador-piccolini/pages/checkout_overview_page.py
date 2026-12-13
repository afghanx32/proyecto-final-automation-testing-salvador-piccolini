from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class CheckoutOverviewPage(BasePage):
    FINISH_BUTTON = (By.ID, "finish")

    def finish_order(self) -> None:
        self.click(self.FINISH_BUTTON, "botón Finish")