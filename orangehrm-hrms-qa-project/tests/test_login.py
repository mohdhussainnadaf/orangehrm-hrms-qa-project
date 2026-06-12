import os
from dotenv import load_dotenv
from pages.login_page import LoginPage


load_dotenv()

BASE_URL = os.getenv("BASE_URL")
USERNAME = os.getenv("HRM_USERNAME")
PASSWORD = os.getenv("HRM_PASSWORD")


def test_login_with_valid_credentials(page):
    login_page = LoginPage(page)
    login_page.open(BASE_URL)
    login_page.login(USERNAME, PASSWORD)
    login_page.verify_dashboard_visible()


def test_login_with_invalid_password(page):
    login_page = LoginPage(page)
    login_page.open(BASE_URL)
    login_page.login(USERNAME, "wrong123")
    login_page.verify_invalid_login_message()
