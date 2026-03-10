import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import pytest
from appium import webdriver
from appium.options.android import UiAutomator2Options


# Параметры по умолчанию: локальный Appium, эмулятор
APPIUM_SERVER = "http://127.0.0.1:4723"
# Приложение «Часы» (Google, в т.ч. Pixel 9): один и тот же пакет на образах с GMS
CLOCK_APP_PACKAGE = "com.google.android.deskclock"
CLOCK_APP_ACTIVITY = "com.android.deskclock.DeskClock"


@pytest.fixture(scope="module")
def driver():
    options = UiAutomator2Options()
    options.platform_name = "Android"
    options.automation_name = "UiAutomator2"
    options.app_package = CLOCK_APP_PACKAGE
    options.app_activity = CLOCK_APP_ACTIVITY
    # Pixel 9 / типичное имя AVD: можно задать, если эмуляторов несколько
    options.device_name = "Pixel 9"
    # udid подставится автоматически, если устройство одно; иначе: adb devices → options.udid = "emulator-5554"

    dr = webdriver.Remote(APPIUM_SERVER, options=options)
    yield dr
    dr.quit()


def test_open_clock_and_tap_alarm_tab(driver):
    """
    Запуск приложения «Часы» и одно простое действие: тап по вкладке «Будильник» (Alarm).
    """
    # Ждём загрузки; ищем вкладку по тексту или resource-id (зависит от версии Android)
    # Вариант 1: по тексту "Alarm" / "Будильник"
    from appium.webdriver.common.appiumby import AppiumBy
    from selenium.webdriver.support.ui import WebDriverWait
    from selenium.webdriver.support import expected_conditions as EC

    wait = WebDriverWait(driver, 20)
    # Pixel 9 / новые образы: вкладка «Будильник» — text "Alarm", "Будильник" или content-desc
    alarm_xpath = (
        "//*[@text='Alarm' or @text='Будильник' or "
        "contains(@content-desc, 'Alarm') or contains(@content-desc, 'Будильник')]"
    )
    alarm_tab = wait.until(EC.presence_of_element_located((AppiumBy.XPATH, alarm_xpath)))
    alarm_tab.click()
    # После тапа остаёмся на экране будильника
    wait.until(EC.presence_of_element_located((AppiumBy.XPATH, alarm_xpath)))
