from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By


class BasePage:
    def __init__(self, driver: WebDriver, base_url: str, path: str = ""):
        self.driver = driver
        self.base_url = base_url.rstrip("/")
        self.path = path.lstrip("/")
        self.url = f"{self.base_url}/{self.path}" if self.path else self.base_url

    def open(self) -> "BasePage":
        self.driver.get(self.url)
        return self

    def find(self, by: By, value: str):
        return self.driver.find_element(by, value)

    def wait_visible(self, by: By, value: str, timeout: int = 10):
        return WebDriverWait(self.driver, timeout).until(
            EC.visibility_of_element_located((by, value))
        )

    def get_title(self) -> str:
        return self.driver.title
