from page_object.pages.base_page import BasePage
from page_object.element_selector.login_selectors import LoginSelectors

# The LoginPage class represents the login page of the application, providing methods to interact with the page elements and perform actions such as logging in and verifying successful login. It uses the LoginSelectors class to access the web elements defined for the login page.
class LoginPage(BasePage):
    def __init__(self, page):
        super().__init__(page)
        self.select = LoginSelectors(page)

# The verify_login_page_elements method waits for the username input, 
# password input, and login button to be visible on the page, ensuring that the 
# page has loaded correctly before performing any actions.
    def verify_login_page_elements(self):
        self.select.username_input.locator.wait_for()
        self.select.password_input.locator.wait_for()
        self.select.login_button.locator.wait_for()

    def enter_username(self, username):
        self.select.username_input.fill(username)

    def enter_password(self, password):
        self.select.password_input.fill(password)

    def click_login(self):
        self.select.login_button.click()
        self.wait_for_page_load("networkidle")

    def login(self, username, password):
        self.enter_username(username)
        self.enter_password(password)
        self.click_login()

    def verify_successful_login(self):
        text = self.select.welcome_title.get_text()
        assert "Welcome" in text, f"Expected 'Welcome' in text, got: {text}"
