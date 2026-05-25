import pytest
import allure
from playwright.sync_api import sync_playwright
from page_object.pages.login_page import LoginPage


@pytest.fixture(scope="function")
def browser_context():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)

        context = browser.new_context(
            base_url="https://example.com",
            viewport={"width": 1920, "height": 1080}
        )

        yield context

        context.close()
        browser.close()



# page fixture to navigate to login page before each test
# ---------------------------------------------------------
@pytest.fixture(scope="function")
def page(browser_context):
    page = browser_context.new_page()
    page.goto("/login")
    return page



# Page Object Fixtures 
# ---------------------------------------------------------
@pytest.fixture(scope="function")
def login_page(page) -> LoginPage:
    with allure.step("Initialize Login Page Object"):
        return LoginPage(page)



