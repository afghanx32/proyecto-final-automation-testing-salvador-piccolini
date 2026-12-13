# Proyecto Final de Automatización QA

Proyecto de automatización de pruebas con Python, pytest, Selenium WebDriver y Requests. Incluye pruebas de interfaz web y de API, reporte HTML, registro de logs e integración continua con GitHub Actions.

Se prueban estos servicios:
- SauceDemo, para las pruebas de interfaz.
- JSONPlaceholder, para las pruebas de API.

## Tecnologías utilizadas
- Python
- pytest
- Selenium WebDriver
- Requests
- pytest-html
- GitHub Actions

## Estructura del proyecto
- `pages/`: clases Page Object Model (`BasePage`, `LoginPage`, `InventoryPage`, `CartPage`, `CheckoutPage`, `CheckoutOverviewPage`, `CheckoutCompletePage`).
- `tests/ui/`: pruebas de interfaz web sobre SauceDemo.
- `tests/api/`: pruebas de API REST sobre JSONPlaceholder.
- `data/`: datos externos en `ui_users.json` y `api_payloads.json`.
- `utils/logger.py`: logger con rotación automática en `logs/automation.log`.
- `reports/`: reporte HTML en `reports/reporte.html` y capturas en `reports/screens/`.

## Instalación