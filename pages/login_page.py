from selenium.common import NoSuchElementException
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
# from selenium.webdriver.support import expected_conditions as EC


class LoginPage:

    LOGIN_NAV_LINK = (By.CSS_SELECTOR,"[href='/login']")
    EMAIL_INPUT = (By.CSS_SELECTOR,"input[name='email']")
    PASSWORD_INPUT = (By.CSS_SELECTOR,"input[name='password']")
    LOGIN_BTN = (By.XPATH, "//button[text()='Login']")
    SIGN_OUT_BTN = (By.XPATH,"//button[text()='Sign Out']")

    def __init__(self, driver): # необходимый драйвер
        self.driver = driver

    def open_login_form(self): # метод открытия формы
        self.driver.find_element(*self.LOGIN_NAV_LINK).click()  # звездочка распаковывает кортеж из двух элементов

    def fill_email(self, email): # заполнение формы
        self.driver.find_element(*self.EMAIL_INPUT).clear() # очищаем
        # self.driver.find_element(*self.EMAIL_INPUT).send_keys("manuel@gmail.com")
        self.driver.find_element(*self.EMAIL_INPUT).send_keys(email) # вводим

    def fill_password(self, password):
        self.driver.find_element(*self.PASSWORD_INPUT).clear() # очищаем
        # self.driver.find_element(*self.PASSWORD_INPUT).send_keys("Manuel12345$")
        self.driver.find_element(*self.PASSWORD_INPUT).send_keys(password) # вводим

    def submit_login(self): # подтверждение входа
        self.driver.find_element(*self.LOGIN_BTN).click()

    # def is_logged(self): # проверяем авторизацию убеждаемся, что есть
    #     try: # пробуем найти кнопку SIGN OUT
    #         self.driver.find_element(*self.SIGN_OUT_BTN)
    #         return True
    #
    #     except NoSuchElementException:
    #         return False

    def is_logged_in(self): # сравниваем
        try:
            WebDriverWait(self.driver, 5).until(
                expected_conditions.visibility_of_element_located(self.SIGN_OUT_BTN) # условие - должен быть видимым и не перекрытым!
            )
            return True
        except TimeoutError:
            return False

    # метод для работы с алертами
    def get_alert_text(self): # дожидаемся как объект и забираем текст
        alert = WebDriverWait(self.driver, 5).until(
            expected_conditions.alert_is_present()
        )

        return alert.text

    def accept_alert(self):
        self.driver.switch_to.alert.accept()
