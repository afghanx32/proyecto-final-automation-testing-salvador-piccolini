# Proyecto Final de Automatización QA

Proyecto de automatización de pruebas con Python, `pytest`, Selenium WebDriver y `Requests`. Incluye pruebas de interfaz web (UI) y de API REST, generación de reporte HTML, registro de logs e integración continua con GitHub Actions.

## Servicios bajo prueba
- **SauceDemo** (`https://www.saucedemo.com/`): pruebas funcionales y de flujo completo (E2E) sobre la interfaz web.
- **JSONPlaceholder** (`https://jsonplaceholder.typicode.com/`): pruebas sobre endpoints REST (`GET`, `POST`, `DELETE` y rutas inexistentes).

## Tecnologías utilizadas
- **Python**
- **pytest**
- **Selenium WebDriver** (patrón Page Object Model)
- **Requests**
- **pytest-html**
- **GitHub Actions**

## Estructura del proyecto
- `pages/`: clases bajo el patrón Page Object Model (`BasePage`, `LoginPage`, `InventoryPage`, `CartPage`, `CheckoutPage`, `CheckoutOverviewPage`, `CheckoutCompletePage`).
- `tests/ui/`: pruebas de interfaz web sobre SauceDemo.
- `tests/api/`: pruebas de API REST sobre JSONPlaceholder.
- `tests/conftest.py` y `conftest.py`: fixtures compartidas, configuración de Chrome y captura de pantalla ante fallos.
- `data/`: datos externos en `ui_users.json` y `api_payloads.json`.
- `utils/logger.py`: registro de eventos con rotación automática en `logs/automation.log`.
- `reports/`: reporte HTML en `reports/reporte.html` y capturas de pantalla en `reports/screens/`.
- `.github/workflows/`: flujo de integración continua en GitHub Actions.

## Instalación

1. Clonar el repositorio:
   ```bash
   git clone [https://github.com/afghanx32/proyecto-final-automation-testing-salvador-piccolini.git](https://github.com/afghanx32/proyecto-final-automation-testing-salvador-piccolini.git)
   cd proyecto-final-automation-testing-salvador-piccolini
