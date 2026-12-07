import uuid

from pages.registration_page import RegistrationPage

# создаем пользователя с рандомным емейлом
def test_registration_success(driver):
    registration_page = RegistrationPage(driver)
    random_suffix = uuid.uuid4().hex[:8]

    from models.user import User
    user = User(
        username = f"maria_test_{random_suffix}@gmail.com",
        password = "Password1234$"
    )
    registration_page.open_registration_form()
    registration_page.fill_email(user.username)
    registration_page.fill_password(user.password)
    registration_page.submit_registration()
    assert registration_page.is_register() is True

def test_registration_with_invalid_email(driver):
    registration_page = RegistrationPage(driver)

    from models.user import User
    user = User(
        "maria_testgm.com",
        "Password1234$"
    )
    registration_page.open_registration_form()
    registration_page.fill_email(user.username)
    registration_page.fill_password(user.password)
    registration_page.submit_registration()
    assert "Wrong email or password format" in registration_page.get_alert_text()
    registration_page.accept_alert()

def test_registration_with_invalid_password(driver):
    registration_page = RegistrationPage(driver)

    from models.user import User
    user = User(
        "maria_test@gm.com",
        "1" # упадет, если пароль будет верный
    )
    registration_page.open_registration_form()
    registration_page.fill_email(user.username)
    registration_page.fill_password(user.password)
    registration_page.submit_registration()
    assert "Wrong email or password format" in registration_page.get_alert_text()
    registration_page.accept_alert()

def test_registration_with_already_existed_user(driver):
    registration_page = RegistrationPage(driver)

    from models.user import User
    user = User(
        "manuel65@gmail.com",
        "Manuel12345$"
    )
    registration_page.open_registration_form()
    registration_page.fill_email(user.username)
    registration_page.fill_password(user.password)
    registration_page.submit_registration()
    assert registration_page.get_alert_text() == "User already exist"
    registration_page.accept_alert()