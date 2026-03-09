import os
import sys
from pathlib import Path

_root = Path(__file__).resolve().parent.parent
if str(_root) not in sys.path:
    sys.path.insert(0, str(_root))

import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.firefox.service import Service as FirefoxService
from selenium.common.exceptions import WebDriverException
from webdriver_manager.chrome import ChromeDriverManager
from webdriver_manager.firefox import GeckoDriverManager


@pytest.fixture(scope="function")
def base_url():
    return os.environ.get("LOGIN_APP_URL", "http://127.0.0.1:5000")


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
    try:
        driver = _chrome_driver()
    except WebDriverException as e:
        if "Chrome binary" in str(e) or "chrome" in str(e).lower():
            try:
                driver = _firefox_driver()
            except Exception:
                raise pytest.skip("Установите Chrome или Firefox.") from e
        else:
            raise
    if driver is None:
        raise pytest.skip("Браузер не инициализирован")
    yield driver
    driver.quit()
