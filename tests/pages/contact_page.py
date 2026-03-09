from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from .base_page import BasePage


class ContactPage(BasePage):
    # Селекторы полей и кнопки (id/name — стабильные)
    NAME_INPUT = (By.ID, "name")
    EMAIL_INPUT = (By.ID, "email")
    MESSAGE_INPUT = (By.ID, "message")
    SUBMIT_BUTTON = (By.ID, "submit")
    FORM_ERRORS = (By.ID, "form-errors")
    PAGE_TITLE = (By.ID, "page-title")

    def __init__(self, driver, base_url: str):
        super().__init__(driver, base_url, "contact")

    def fill_name(self, value: str) -> "ContactPage":
        self.find(*self.NAME_INPUT).clear()
        self.find(*self.NAME_INPUT).send_keys(value)
        return self

    def fill_email(self, value: str) -> "ContactPage":
        self.find(*self.EMAIL_INPUT).clear()
        self.find(*self.EMAIL_INPUT).send_keys(value)
        return self

    def fill_message(self, value: str) -> "ContactPage":
        self.find(*self.MESSAGE_INPUT).clear()
        self.find(*self.MESSAGE_INPUT).send_keys(value)
        return self

    def fill_form(self, name: str, email: str, message: str) -> "ContactPage":
        self.fill_name(name).fill_email(email).fill_message(message)
        return self

    def submit(self, skip_html5_validation: bool = False) -> "ContactPage":
        if skip_html5_validation:
            self.driver.execute_script(
                "document.getElementById('contact-form').noValidate = true;"
            )
        self.find(*self.SUBMIT_BUTTON).click()
        return self

    def get_error_messages(self) -> list[str]:
        try:
            el = WebDriverWait(self.driver, 5).until(
                EC.presence_of_element_located(self.FORM_ERRORS)
            )
            items = el.find_elements(By.TAG_NAME, "li")
            return [item.text for item in items]
        except Exception:
            return []

    def is_success_page(self) -> bool:
        """Проверка перехода на страницу успеха (URL содержит success или есть элемент success-message)."""
        try:
            WebDriverWait(self.driver, 10).until(
                lambda d: "success" in d.current_url
                or len(d.find_elements(By.ID, "success-message")) > 0
            )
        except Exception:
            return False
        return "success" in self.driver.current_url or len(
            self.driver.find_elements(By.ID, "success-message")
        ) > 0
