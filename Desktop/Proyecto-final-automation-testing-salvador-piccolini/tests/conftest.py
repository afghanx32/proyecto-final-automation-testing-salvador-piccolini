from base64 import b64encode
from datetime import datetime
import os
from pathlib import Path
import re

import pytest
import pytest_html
from selenium import webdriver
from selenium.webdriver.chrome.options import Options

from utils.logger import get_logger

logger = get_logger("conftest")


@pytest.fixture
def driver():
    options = Options()
    options.browser_version = "158"

    prefs = {
        "credentials_enable_service": False,
        "profile.password_manager_enabled": False,
        "profile.password_manager_leak_detection": False,
        "safebrowsing.enabled": False,
    }
    options.add_experimental_option("prefs", prefs)
    options.add_argument("--disable-features=PasswordLeakDetection,SafetyCheck,PasswordManagerOnboarding")
    options.add_argument("--disable-blink-features=AutomationControlled")

    if os.getenv("CI") == "true":
        options.add_argument("--headless=new")
        options.add_argument("--no-sandbox")
        options.add_argument("--disable-dev-shm-usage")
        options.add_argument("--window-size=1920,1080")

    logger.info("Iniciando navegador Chrome")
    browser = webdriver.Chrome(options=options)

    if os.getenv("CI") != "true":
        browser.maximize_window()

    yield browser
    logger.info("Cerrando navegador Chrome")
    browser.quit()

@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()

    if report.when != "call" or not report.failed:
        return

    browser = getattr(item, "funcargs", {}).get("driver")
    if browser is None:
        return

    screens_dir = Path(__file__).resolve().parents[1] / "reports" / "screens"
    screens_dir.mkdir(parents=True, exist_ok=True)
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S_%f")
    safe_name = re.sub(r"[^A-Za-z0-9_.-]+", "_", item.name)
    screenshot_path = screens_dir / f"{timestamp}_{safe_name}.png"

    extras = getattr(report, "extras", [])
    try:
        png_bytes = browser.get_screenshot_as_png()
        screenshot_path.write_bytes(png_bytes)
        encoded = b64encode(png_bytes).decode("ascii")
        extras.append(pytest_html.extras.png(encoded, name=screenshot_path.name))
        logger.error("Fallo en %s -> captura guardada en %s", item.name, screenshot_path)
    except Exception as exc:
        extras.append(
            pytest_html.extras.text(f"Error al capturar pantalla: {exc}", name="Error")
        )
    report.extras = extras