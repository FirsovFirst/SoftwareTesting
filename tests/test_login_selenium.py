import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


# Учебные учётные данные (должны совпадать с app.py)
VALID_USERNAME = "user"
VALID_PASSWORD = "password"


def test_open_login_page_and_close_browser(browser, base_url):
    """
    Задание 2: скрипт инициализирует браузер, открывает страницу логина и закрывает браузер.
    """
    browser.get(f"{base_url}/login")
    assert "Вход" in browser.title or "login" in browser.title.lower()
    # после выхода из теста фикстура browser закрывает браузер


def test_login_success_shows_logout(browser, base_url):
    """
    Задание 3: ввод валидных credentials и проверка успешного входа по элементу Logout.
    """
    browser.get(f"{base_url}/login")

    # Селекторы по id/name — стабильные для автотестов (см. отчёт по ручному тестированию)
    browser.find_element(By.ID, "username").send_keys(VALID_USERNAME)
    browser.find_element(By.ID, "password").send_keys(VALID_PASSWORD)
    browser.find_element(By.ID, "submit").click()

    # После отправки формы ждём появления элемента "Logout" (успешный вход)
    logout = WebDriverWait(browser, 5).until(
        EC.presence_of_element_located((By.ID, "logout"))
    )
    assert logout.is_displayed()
    assert "logout" in logout.text.lower() or "выйти" in logout.text.lower()


def test_login_invalid_credentials_shows_error(browser, base_url):
    """Негативный сценарий: неверный пароль — сообщение об ошибке."""
    browser.get(f"{base_url}/login")
    browser.find_element(By.ID, "username").send_keys(VALID_USERNAME)
    browser.find_element(By.ID, "password").send_keys("wrongpassword")
    browser.find_element(By.ID, "submit").click()

    error = WebDriverWait(browser, 5).until(
        EC.presence_of_element_located((By.ID, "error-message"))
    )
    assert error.is_displayed()
    assert "неверн" in error.text.lower() or "error" in error.text.lower()
