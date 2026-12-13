import json
from pathlib import Path

import pytest

from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage
from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage

DATA_PATH = Path(__file__).resolve().parents[2] / "data" / "ui_users.json"
with DATA_PATH.open(encoding="utf-8") as f:
    UI_DATA = json.load(f)


@pytest.mark.ui
def test_checkout_requires_first_name(driver) -> None:
    user = UI_DATA["valid_user"]
    info = UI_DATA["checkout_info"]

    LoginPage(driver).load().login(user["username"], user["password"])
    inventory_page = InventoryPage(driver)
    inventory_page.add_product(UI_DATA["product_name"])
    inventory_page.open_cart()

    CartPage(driver).go_to_checkout()
    checkout_page = CheckoutPage(driver)
    checkout_page.submit_info("", info["last_name"], info["postal_code"])

    assert "First Name is required" in checkout_page.get_error_message()