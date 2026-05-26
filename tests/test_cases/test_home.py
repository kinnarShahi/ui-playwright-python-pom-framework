import pytest
import allure 
from page_object.pages.login_page import LoginPage
from page_object.pages.home_page import HomePage    

@pytest.mark.smoke
@pytest.mark.order(3)
@allure.severity(allure.severity_level.MINOR)
def test_verify_(login_page: LoginPage, home_page: HomePage):

    login_page.login("demo", "demo123")
    login_page.verify_successful_login()
    home_page.verify_header_title("Company name")
    home_page.verify_logout()
