import pytest
import allure
from playwright.sync_api import sync_playwright
from page_object.pages.login_page import LoginPage
from page_object.pages.home_page import HomePage
from settings import get_settings


# All test case using independed broswer context to ensure test isolation and reliability


@pytest.fixture(scope="function")
def browser_context():
    with sync_playwright() as p:
        browser = p.chromium.launch(
            headless=get_settings().HEADLESS,
            slow_mo=get_settings().SLOWMO
        )
        context = browser.new_context(
            base_url=get_settings().BASE_URL,
            viewport={
                "width": get_settings().VIEWPORT_WIDTH,
                "height": get_settings().VIEWPORT_HEIGHT
            }
        )
        yield context
        context.close()
        browser.close()




# page fixture to navigate to page using setting url and set default timeout for all page interactions
# ------------------------------------------------
@pytest.fixture(scope="function")
def page(browser_context):
    page = browser_context.new_page()
    page.set_default_timeout(get_settings().TIMEOUT)
    yield page
    page.close()




# Page Object Fixtures
# --------------------------------------------------

@pytest.fixture(scope="function")
def login_page(page) -> LoginPage:
    with allure.step("Login page setup"):
        return LoginPage(page)

@pytest.fixture(scope="function")
def home_page(page) -> HomePage:
    with allure.step("Home page setup"):
        return HomePage(page)


# traccing fiture for failure only 
# ---------------------------------------------------------
@pytest.fixture(autouse=True)
def trace_on_failure(request, browser_context):
    browser_context.tracing.start(
        screenshots=True,
        snapshots=True,
        sources=True
    )

    yield

    if request.node.rep_call.failed:
        trace_path = f"traces/{request.node.name}.zip"
        browser_context.tracing.stop(path=trace_path)
    else:
        browser_context.tracing.stop()



# allure reporting fixture to capture screenshot on failure
# ---------------------------------------------------------
@pytest.fixture(autouse=True)
def allure_on_failure(request, page):
    yield

    if request.node.rep_call.failed:
        allure.attach(
            page.screenshot(),
            name="Failure Screenshot",
            attachment_type=allure.attachment_type.PNG
        )

