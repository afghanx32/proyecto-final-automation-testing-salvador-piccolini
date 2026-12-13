import json
from pathlib import Path

import pytest

from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage

DATA_PATH = Path(__file__).resolve().parents[2] / "data" / "ui_users.json"
with DATA_PATH.open(encoding="utf-8") as f:
    UI_DATA = json.load(f)


@pytest.mark.ui
@pytest.mark.smoke
def test_login_valid_user(driver) -> None:
    user = UI_DATA["valid_user"]
    login_page = LoginPage(driver).load()
    login_page.login(user["username"], user["password"])

    inventory_page = InventoryPage(driver)
    assert "/inventory.html" in inventory_page.current_url()
    assert inventory_page.get_title() == user["expected_title"]


@pytest.mark.ui
@pytest.mark.parametrize("bad_user", UI_DATA["invalid_users"])
def test_login_invalid_users(driver, bad_user: dict) -> None:
    login_page = LoginPage(driver).load()
    login_page.login(bad_user["username"], bad_user["password"])

    assert bad_user["expected_error"] in login_page.get_error_message()