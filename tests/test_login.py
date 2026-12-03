import time

from pages.login_page import LoginPage

VALID_EMAIL = "manuel@gmail.com" # тестовый емейл
VALID_PASSWORD = "Manuel12345$" # тестовый пароль
INVALID_EMAIL = "manuelgmail.com"
INVALID_PASSWORD = "Ma12345"

def test_login_success(driver): # создаем позитивный тест
    login_page = LoginPage(driver) # создаем объект страницы

    login_page.open_login_form() # открываем форму login
    login_page.fill_email(VALID_EMAIL) # заполняем форму email
    login_page.fill_password(VALID_PASSWORD) # заполняем форму pass
    login_page.submit_login() # подтверждаем форму -нажимаем login
    time.sleep(5)
    assert login_page.is_logged_in() is True # сравниваем - проверяем успешность входа

def test_login_with_wrong_email(driver): # создаем негативный тест
    login_page = LoginPage(driver)

    login_page.open_login_form()
    login_page.fill_email(INVALID_EMAIL)
    login_page.fill_password(VALID_PASSWORD)
    login_page.submit_login()

    assert login_page.get_alert_text() == "Wrong email or password"
    login_page.accept_alert()

def test_login_with_wrong_password(driver):
    login_page = LoginPage(driver)

    login_page.open_login_form()
    login_page.fill_email(VALID_EMAIL)
    login_page.fill_password(INVALID_PASSWORD)
    login_page.submit_login()

    assert login_page.get_alert_text() == "Wrong email or password"
    login_page.accept_alert()

def test_login_with_unregistered_user(driver):
    login_page = LoginPage(driver)

    login_page.open_login_form()
    login_page.fill_email("kristitomash_000@gmail.com")
    login_page.fill_password(VALID_PASSWORD)
    login_page.submit_login()

    assert login_page.get_alert_text() == "Wrong email or password"
    login_page.accept_alert()