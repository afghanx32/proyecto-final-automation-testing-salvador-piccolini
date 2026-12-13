from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class InventoryPage(BasePage):
    TITLE = (By.CSS_SELECTOR, "[data-test='title']")
    CART_LINK = (By.CSS_SELECTOR, "[data-test='shopping-cart-link']")
    CART_BADGE = (By.CSS_SELECTOR, "[data-test='shopping-cart-badge']")

    def get_title(self) -> str:
        return self.get_text(self.TITLE)

    def add_product(self, product_name: str) -> None:
        slug = product_name.strip().lower().replace(" ", "-")
        locator = (By.CSS_SELECTOR, f"[data-test='add-to-cart-{slug}']")
        self.click(locator, f"agregar {product_name}")

    def get_cart_badge_count(self) -> int:
        badges = self.driver.find_elements(*self.CART_BADGE)
        return int(badges[0].text.strip()) if badges else 0

    def open_cart(self) -> None:
        self.click(self.CART_LINK, "carrito")