import os
import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.firefox.service import Service as FirefoxService
from selenium.common.exceptions import WebDriverException
from webdriver_manager.chrome import ChromeDriverManager
from webdriver_manager.firefox import GeckoDriverManager


def _get_base_url():
    return os.environ.get("LOGIN_APP_URL", "http://127.0.0.1:5000")


@pytest.fixture(scope="function")
def base_url():
    return _get_base_url()


def _chrome_driver():
    options = webdriver.ChromeOptions()
    if os.environ.get("HEADLESS", "1") == "1":
        options.add_argument("--headless=new")
    service = ChromeService(ChromeDriverManager().install())
    return webdriver.Chrome(service=service, options=options)


def _firefox_driver():
    options = webdriver.FirefoxOptions()
    if os.environ.get("HEADLESS", "1") == "1":
        options.add_argument("--headless")
    service = FirefoxService(GeckoDriverManager().install())
    return webdriver.Firefox(service=service, options=options)


@pytest.fixture(scope="function")
def browser():
    """
    Браузер: Chrome или Firefox. Драйвер подставляется через webdriver-manager.
    Сначала пробуем Chrome; если не установлен (cannot find Chrome binary) — Firefox.
    Так тесты можно запускать на любом ПК с установленным Chrome или Firefox.
    """
    driver = None
    try:
        driver = _chrome_driver()
    except WebDriverException as e:
        if "Chrome binary" in str(e) or "chrome" in str(e).lower():
            try:
                driver = _firefox_driver()
            except Exception:
                raise pytest.skip("Нет Chrome и Firefox (или драйвер не запустился). Установите Chrome или Firefox.") from e
        else:
            raise
    if driver is None:
        raise pytest.skip("Браузер не инициализирован")
    yield driver
    driver.quit()


@pytest.fixture(scope="function")
def browser_firefox():
    """Явно использовать Firefox. Использовать: def test_...(browser_firefox, base_url)."""
    driver = _firefox_driver()
    yield driver
    driver.quit()
