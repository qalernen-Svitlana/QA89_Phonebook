# общая история под аннотацию фикстуры
import pytest
from selenium import webdriver
from pages.login_page import LoginPage
from tests.test_login import VALID_EMAIL, VALID_PASSWORD


@pytest.fixture
def driver():
    driver = webdriver.Chrome()
    driver.implicitly_wait(10) # неявное ожидание, для всей сессии.
    driver.maximize_window()
    driver.get("https://telranedu.pages.dev/home")
    yield driver

    driver.quit() # возвращается в фикстуру и закрывает браузер

@pytest.fixture
def authenticated_driver(driver): # фиксируем логин, который будем переиспользовать
    login_page = LoginPage(driver)
    login_page.open_login_form()
    login_page.fill_email(VALID_EMAIL)
    login_page.fill_password(VALID_PASSWORD)
    login_page.submit_login()

    return driver