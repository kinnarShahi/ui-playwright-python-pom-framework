from playwright.sync_api import Page
from common_utils.page_factory.button import Button
from common_utils.page_factory.title import Title


# This class defines the selectors for the login page,
#  using the BaseElement class to create instances of Button
#  and Title for each web element.
web_elements = {
    "username_input": {
        "locate_by": "by element",
        "element": "//input[@id='username']",
        "name": "Username Input"
    },
    "password_input": {
        "locate_by": "by element",
        "element": "//input[@id='password']",
        "name": "Password Input"
    },
    "login_button": {
        "locate_by": "by text",
        "locator_text": "Login",
        "name": "Login Button"
    },
    "welcome_title": {
        "locate_by": "by text",
        "locator_text": "Welcome",
        "name": "Welcome Title"
    }
}

# The LoginSelectors class initializes the web elements defined in the web_elements dictionary,
#  creating instances of Button and Title for each element, which can be used in the test
class LoginSelectors:
    def __init__(self, page: Page) -> None:
        self.username_input = Button(page, **web_elements["username_input"])
        self.password_input = Button(page, **web_elements["password_input"])
        self.login_button = Button(page, **web_elements["login_button"])
        self.welcome_title = Title(page, **web_elements["welcome_title"])
