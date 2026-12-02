import time

from pages.login_page import LoginPage

VALID_EMAIL = "manuel@gmail.com" # тестовый емейл
VALID_PASSWORD = "Manuel12345$" # тестовый пароль

def test_login_success(driver): # создаем тест
    login_page = LoginPage(driver) # создаем объект страницы

    login_page.open_login_form() # открываем форму login
    login_page.fill_email(VALID_EMAIL) # заполняем форму email
    login_page.fill_password(VALID_PASSWORD) # заполняем форму pass
    login_page.submit_login() # подтверждаем форму -нажимаем login

    time.sleep(5)
    assert login_page.is_logged_in() is True # сравниваем - проверяем успешность входа
