# общая история под аннотацию фикстуры
import pytest
from selenium import webdriver

@pytest.fixture
def driver():
    driver = webdriver.Chrome()
    driver.implicitly_wait(10) # неявное ожидание, для всей сессии.
    driver.maximize_window()
    driver.get("https://telranedu.pages.dev/home")
    yield driver

    driver.quit()