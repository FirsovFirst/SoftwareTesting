import pytest
from selenium.webdriver.common.by import By

from tests.pages.contact_page import ContactPage


@pytest.fixture
def contact_page(browser, base_url):
    return ContactPage(browser, base_url)


def test_contact_form_positive_success_message(contact_page):
    """
    Позитивный сценарий: все поля заполнены валидными данными, отправка формы,
    проверка успешного сообщения (страница /contact/success и текст «успешно»).
    """
    contact_page.open()
    contact_page.fill_form(
        name="Иван Тестов",
        email="ivan@example.com",
        message="Здравствуйте, это тестовое сообщение."
    ).submit()

    assert contact_page.is_success_page(), "Ожидался переход на страницу успеха"
    success_el = contact_page.driver.find_element(By.ID, "success-message")
    assert success_el.is_displayed()
    assert "успешно" in success_el.text.lower() or "отправлено" in success_el.text.lower()


def test_contact_form_negative_empty_required_field_shows_error(contact_page):
    """
    Негативный сценарий: отправка формы с пустым обязательным полем (имя),
    проверка отображения текста ошибки.
    """
    contact_page.open()
    # Заполняем только email и сообщение, имя оставляем пустым
    contact_page.fill_name("")
    contact_page.fill_email("user@test.ru")
    contact_page.fill_message("Текст сообщения.")
    contact_page.submit(skip_html5_validation=True)  # обходим required в браузере, проверяем серверную валидацию

    errors = contact_page.get_error_messages()
    assert len(errors) > 0, "Ожидалось сообщение об ошибке"
    error_text = " ".join(errors).lower()
    assert "имя" in error_text or "обязательн" in error_text or "укажите" in error_text
