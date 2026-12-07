import time
from pages.registration_page import RegistrationPage

VALID_EMAIL = "manuel_1974@gmail.com" # тестовый емейл
VALID_PASSWORD = "Manuel12345$" # тестовый пароль
INVALID_EMAIL = "manuegmail.com"
INVALID_PASSWORD = "Ma12345"

def test_registration_success(driver): # создаем позитивный тест
    registration_page = RegistrationPage(driver) # создаем объект страницы

    registration_page.open_registration_form() # открываем форму login
    registration_page.fill_email(VALID_EMAIL) # заполняем форму email
    registration_page.fill_password(VALID_PASSWORD) # заполняем форму pass
    registration_page.submit_registration() # подтверждаем форму -нажимаем login
    time.sleep(5)
    assert registration_page.is_register() is True # сравниваем - проверяем успешность входа

def test_registration_with_wrong_email(driver): # создаем негативный тест
    registration_page = RegistrationPage(driver)

    registration_page.open_registration_form()
    registration_page.fill_email(INVALID_EMAIL)
    registration_page.fill_password(VALID_PASSWORD)
    registration_page.submit_registration()
    assert "Wrong email or password format" in registration_page.get_alert_text()
    registration_page.accept_alert()

def test_registration_with_wrong_password(driver): # создаем негативный тест
    registration_page = RegistrationPage(driver)

    registration_page.open_registration_form()
    registration_page.fill_email(VALID_EMAIL)
    registration_page.fill_password(INVALID_PASSWORD)
    registration_page.submit_registration()
    assert "Wrong email or password format" in registration_page.get_alert_text()
    registration_page.accept_alert()

def test_registration_with_already_exist_user(driver): # создаем негативный тест
    registration_page = RegistrationPage(driver)

    registration_page.open_registration_form()
    registration_page.fill_email(VALID_EMAIL)
    registration_page.fill_password(VALID_PASSWORD)
    registration_page.submit_registration()
    assert registration_page.get_alert_text() == "User already exist"
    registration_page.accept_alert()