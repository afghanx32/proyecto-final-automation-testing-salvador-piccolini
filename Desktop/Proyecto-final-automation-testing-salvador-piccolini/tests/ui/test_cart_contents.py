import json
from pathlib import Path

import pytest

from pages.cart_page import CartPage
from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage

DATA_PATH = Path(__file__).resolve().parents[2] / "data" / "ui_users.json"
with DATA_PATH.open(encoding="utf-8") as f:
    UI_DATA = json.load(f)


@pytest.mark.ui
def test_cart_displays_added_product(driver) -> None:
    user = UI_DATA["valid_user"]
    LoginPage(driver).load().login(user["username"], user["password"])

    inventory_page = InventoryPage(driver)
    inventory_page.add_product(UI_DATA["product_name"])
    inventory_page.open_cart()

    cart_page = CartPage(driver)
    assert UI_DATA["product_name"] in cart_page.get_item_names()