import random
# from random import random
from faker import Faker

from models.contact import Contact
from pages.add_contact_page import ContactPage

fake = Faker()
def test_add_contact_success_all_fields(authenticated_driver): # все поля
    contact_page = ContactPage(authenticated_driver)
    random_suffix = random.randint(1, 1000000)

    contact = Contact(
        name=fake.first_name(),
        last_name=fake.last_name(),
        # phone=f"05012{random_suffix}",
        phone=fake.phone_number(),
        # email:f"test_anna_{random_suffix}@gmail.com",
        email=fake.email(),
        address=fake.street_address(),
        description=fake.sentence(nb_words=5)
    )

    print(random_suffix)

    contact_page.open_contact_form()
    contact_page.fill_contact_form(contact)
    contact_page.submit_contact()

    assert contact_page.contact_card_visible(contact.phone)

def test_add_contact_success_req_fields(authenticated_driver): # на пустое поле
    contact_page = ContactPage(authenticated_driver)
    random_suffix = random.randint(1, 1000000)

    contact = Contact(
        # "Anna",
        "Ansolis",
        f"05012{random_suffix}",
        f"test_anna_{random_suffix}@gmail.com",
        "TelAviv",
        ""
    )

    print(random_suffix)

    contact_page.open_contact_form()
    contact_page.fill_contact_form(contact)
    contact_page.submit_contact()

    assert contact_page.contact_card_visible(contact.phone)


