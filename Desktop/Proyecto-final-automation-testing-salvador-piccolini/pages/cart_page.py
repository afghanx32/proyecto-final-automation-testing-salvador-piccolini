from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

from pages.base_page import BasePage


class CartPage(BasePage):
    CART_ITEMS = (By.CSS_SELECTOR, ".cart_item")
    ITEM_NAMES = (By.CSS_SELECTOR, ".inventory_item_name")
    CHECKOUT_BUTTON = (By.ID, "checkout")

    def get_item_names(self) -> list[str]:
        self.wait.until(EC.url_contains("/cart.html"))
        self.wait_visible(self.CART_ITEMS)
        return [el.text.strip() for el in self.driver.find_elements(*self.ITEM_NAMES)]

    def go_to_checkout(self) -> None:
        self.click(self.CHECKOUT_BUTTON, "botón Checkout")