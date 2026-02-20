# Отчет по автоматизации тестирования (PageObject)

## 1. Выбранное веб-приложение
**Luma (Magento Demo Store)** — публичный интернет‑магазин: `https://magento.softwaretestingboard.com/`.

## 2. Тестируемые функциональные возможности
1. Регистрация нового пользователя.
2. Поиск товаров по строке запроса.

## 3. Тестовые сценарии
1. **Регистрация пользователя**
   - Открыть страницу регистрации.
   - Заполнить имя, фамилию, e‑mail, пароль.
   - Отправить форму.
   - Проверить сообщение об успешной регистрации.
2. **Поиск товара**
   - Открыть главную страницу.
   - Выполнить поиск по запросу `bag`.
   - Проверить, что заголовок результатов содержит запрос.
   - Проверить, что найден хотя бы один товар.

## 4. PageObject классы
Использованы отдельные классы PageObject для:
- **HomePage** — главная страница и поиск.
- **RegisterPage** — регистрация пользователя.
- **SearchResultsPage** — результаты поиска.
- **BasePage** — общий функционал (открытие страниц, ожидания).

## 5. Исходный код PageObject и тестов

### `/Users/arseniylebedev/tests-kt-3/src/pages/base_page.py`
```python
class BasePage:
    def __init__(self, page, base_url):
        self.page = page
        self.base_url = base_url.rstrip("/")

    def open(self, path=""):
        if path:
            url = f"{self.base_url}{path}"
        else:
            url = self.base_url
        self.page.goto(url, wait_until="domcontentloaded")

    def wait_for_visible(self, selector, timeout=10000):
        self.page.wait_for_selector(selector, state="visible", timeout=timeout)
```

### `/Users/arseniylebedev/tests-kt-3/src/pages/home_page.py`
```python
from .base_page import BasePage
from .search_results_page import SearchResultsPage


class HomePage(BasePage):
    SEARCH_INPUT = "#search"
    SEARCH_BUTTON = "button.action.search"

    def open_home(self):
        self.open("/")

    def search(self, query):
        self.page.fill(self.SEARCH_INPUT, query)
        self.page.click(self.SEARCH_BUTTON)
        return SearchResultsPage(self.page, self.base_url)
```

### `/Users/arseniylebedev/tests-kt-3/src/pages/register_page.py`
```python
from .base_page import BasePage


class RegisterPage(BasePage):
    PATH = "/customer/account/create/"

    FIRST_NAME = "#firstname"
    LAST_NAME = "#lastname"
    EMAIL = "#email_address"
    PASSWORD = "#password"
    CONFIRM = "#password-confirmation"
    SUBMIT = "button[title='Create an Account']"
    SUCCESS_MESSAGE = "div.message-success"

    def open_register(self):
        self.open(self.PATH)

    def register(self, first_name, last_name, email, password):
        self.page.fill(self.FIRST_NAME, first_name)
        self.page.fill(self.LAST_NAME, last_name)
        self.page.fill(self.EMAIL, email)
        self.page.fill(self.PASSWORD, password)
        self.page.fill(self.CONFIRM, password)
        self.page.click(self.SUBMIT)

    def get_success_message(self):
        self.wait_for_visible(self.SUCCESS_MESSAGE)
        return self.page.locator(self.SUCCESS_MESSAGE).inner_text().strip()
```

### `/Users/arseniylebedev/tests-kt-3/src/pages/search_results_page.py`
```python
from .base_page import BasePage


class SearchResultsPage(BasePage):
    TITLE = "h1.page-title span.base"
    RESULT_ITEMS = ".product-item"

    def get_title(self):
        self.wait_for_visible(self.TITLE)
        return self.page.locator(self.TITLE).inner_text().strip()

    def results_count(self):
        return self.page.locator(self.RESULT_ITEMS).count()
```

### `/Users/arseniylebedev/tests-kt-3/tests/test_registration.py`
```python
import uuid

from config import BASE_URL
from src.pages.register_page import RegisterPage


def test_user_registration(page):
    register_page = RegisterPage(page, BASE_URL)
    register_page.open_register()

    email = f"user_{uuid.uuid4().hex}@example.com"
    register_page.register(
        first_name="Test",
        last_name="User",
        email=email,
        password="Test@1234",
    )

    message = register_page.get_success_message()
    assert "Thank you for registering" in message
```

### `/Users/arseniylebedev/tests-kt-3/tests/test_search.py`
```python
from config import BASE_URL
from src.pages.home_page import HomePage


def test_search_products(page):
    home_page = HomePage(page, BASE_URL)
    home_page.open_home()

    results_page = home_page.search("bag")

    title = results_page.get_title().lower()
    assert "bag" in title
    assert results_page.results_count() > 0
```

## 6. Результаты выполнения тестов и анализ
**Попытка запуска тестов:** 20 февраля 2026.

Команда:
```bash
python -m pytest -q
```

Результат:
- В текущей среде отсутствует `python`, поэтому тесты не были выполнены.

**Анализ:**
- Для корректного запуска требуется установленный Python 3.10+ и зависимости из `requirements.txt`.
- Также требуется установка браузеров Playwright командой `python -m playwright install`.

## 7. Выводы о PageObject
Использование паттерна PageObject:
- Изолирует локаторы и методы взаимодействия с UI в отдельных классах, что упрощает поддержку.
- Делает тесты более читабельными и сфокусированными на бизнес‑сценариях.
- Снижает дублирование кода и упрощает обновление при изменении интерфейса.

## 8. Как запустить на локальной машине
```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python -m playwright install
pytest -q
```
