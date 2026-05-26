import pytest
import allure

from page_object.pages.login_page import LoginPage
from page_object.pages.home_page import HomePage


@pytest.mark.smoke
@pytest.mark.order(1)
@allure.severity(allure.severity_level.CRITICAL)
def test_verify_login_page_elements(login_page: LoginPage):
    login_page.verify_login_page_elements()


@pytest.mark.regression
@pytest.mark.order(2)
@allure.severity(allure.severity_level.NORMAL)
def test_verify_successful_login(login_page: LoginPage):
    login_page.login("demo", "demo123")
    login_page.verify_successful_login()


@pytest.mark.regression
@pytest.mark.order(3)
@allure.severity(allure.severity_level.NORMAL)
def test_verify_end_to_end_workflow_login_logout(login_page: LoginPage, home_page: HomePage):
    login_page.login("demo", "demo123")
    login_page.verify_successful_login()
    home_page.verify_header_title("Company name")
    home_page.verify_logout()