import pytest
from playwright.sync_api import Page
from pages.page_login import LoginPage

@pytest.fixture
def login_page(page: Page) -> LoginPage:
    return LoginPage(page)