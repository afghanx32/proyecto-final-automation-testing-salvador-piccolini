import json
from pathlib import Path

import pytest

from pages.cart_page import CartPage
from pages.checkout_complete_page import CheckoutCompletePage
from pages.checkout_overview_page import CheckoutOverviewPage
from pages.checkout_page import CheckoutPage
from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage

DATA_PATH = Path(__file__).resolve().parents[2] / "data" / "ui_users.json"
with DATA_PATH.open(encoding="utf-8") as f:
    UI_DATA = json.load(f)


@pytest.mark.ui
@pytest.mark.e2e
def test_complete_checkout_flow(driver) -> None:
    user = UI_DATA["valid_user"]
    info = UI_DATA["checkout_info"]

    LoginPage(driver).load().login(user["username"], user["password"])
    inventory_page = InventoryPage(driver)
    inventory_page.add_product(UI_DATA["product_name"])
    inventory_page.open_cart()

    CartPage(driver).go_to_checkout()
    CheckoutPage(driver).submit_info(
        info["first_name"], info["last_name"], info["postal_code"]
    )
    CheckoutOverviewPage(driver).finish_order()

    complete_page = CheckoutCompletePage(driver)
    assert complete_page.get_confirmation_message() == UI_DATA["expected_confirmation"]