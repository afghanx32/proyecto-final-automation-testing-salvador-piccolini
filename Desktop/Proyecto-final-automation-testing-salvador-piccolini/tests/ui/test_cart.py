import json
from pathlib import Path

import pytest

from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage

DATA_PATH = Path(__file__).resolve().parents[2] / "data" / "ui_users.json"
with DATA_PATH.open(encoding="utf-8") as f:
    UI_DATA = json.load(f)


@pytest.mark.ui
def test_add_backpack_to_cart(driver) -> None:
    user = UI_DATA["valid_user"]
    LoginPage(driver).load().login(user["username"], user["password"])

    inventory_page = InventoryPage(driver)
    inventory_page.add_product(UI_DATA["product_name"])

    assert inventory_page.get_cart_badge_count() == 1