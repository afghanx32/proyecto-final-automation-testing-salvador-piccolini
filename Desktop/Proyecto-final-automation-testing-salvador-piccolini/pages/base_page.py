from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.remote.webelement import WebElement
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from utils.logger import get_logger


class BasePage:
    """Clase base con esperas explícitas y acciones comunes de Selenium."""

    def __init__(self, driver: WebDriver, timeout: int = 10) -> None:
        self.driver = driver
        self.wait = WebDriverWait(driver, timeout)
        self.logger = get_logger(self.__class__.__name__)

    def open(self, url: str) -> None:
        self.logger.info("Abriendo URL: %s", url)
        self.driver.get(url)

    def wait_visible(self, locator: tuple[str, str]) -> WebElement:
        return self.wait.until(EC.visibility_of_element_located(locator))

    def wait_clickable(self, locator: tuple[str, str]) -> WebElement:
        return self.wait.until(EC.element_to_be_clickable(locator))

    def click(self, locator: tuple[str, str], label: str = "") -> None:
        element = self.wait_clickable(locator)
        self.logger.info("Clic en: %s", label or locator)
        element.click()

    def type_text(self, locator: tuple[str, str], text: str, label: str = "") -> None:
        element = self.wait_visible(locator)
        element.clear()
        self.logger.info("Escribiendo en %s: '%s'", label or locator, text)
        element.send_keys(text)

    def get_text(self, locator: tuple[str, str]) -> str:
        return self.wait_visible(locator).text.strip()

    def current_url(self) -> str:
        return self.driver.current_url