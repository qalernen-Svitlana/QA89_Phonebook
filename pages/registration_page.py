from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
# from selenium.webdriver.support import expected_conditions as EC


class RegistrationPage:

    REGISTRATION_NAV_LINK = (By.CSS_SELECTOR,"[href='/login']")
    EMAIL_INPUT = (By.CSS_SELECTOR,"input[name='email']")
    PASSWORD_INPUT = (By.CSS_SELECTOR,"input[name='password']")
    REGISTRATION_BTN = (By.XPATH,"//button[text()='Registration']")
    SIGN_OUT_BTN = (By.XPATH,"//button[text()='Sign Out']")

    def __init__(self, driver): # необходимый драйвер
        self.driver = driver

    def open_registration_form(self): # метод открытия формы
        self.driver.find_element(*self.REGISTRATION_NAV_LINK).click()  # звездочка распаковывает кортеж из двух элементов

    def fill_email(self, email): # заполнение формы
        self.driver.find_element(*self.EMAIL_INPUT).clear() # очищаем
        # self.driver.find_element(*self.EMAIL_INPUT).send_keys("manuel@gmail.com")
        self.driver.find_element(*self.EMAIL_INPUT).send_keys(email) # вводим

    def fill_password(self, password):
        self.driver.find_element(*self.PASSWORD_INPUT).clear() # очищаем
        # self.driver.find_element(*self.PASSWORD_INPUT).send_keys("Manuel12345$")
        self.driver.find_element(*self.PASSWORD_INPUT).send_keys(password) # вводим

    def submit_registration(self): # подтверждение входа
        self.driver.find_element(*self.REGISTRATION_BTN).click()

    def is_register(self): # сравниваем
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
