import uuid

from config import BASE_URL
from src.pages.register_page import RegisterPage


def test_user_registration(page):
    register_page = RegisterPage(page, BASE_URL)
    register_page.open_register()

    email = f"user_{uuid.uuid4().hex}@example.com"
    register_page.register(
        first_name="Test",
        last_name="User",
        email=email,
        password="Test@1234",
    )

    message = register_page.get_success_message()
    assert "Thank you for registering" in message
