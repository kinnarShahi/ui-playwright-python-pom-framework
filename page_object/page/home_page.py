from page_object.pages.base_page import BasePage
from page_object.element_selector.home_selectors import HomeSelectors

class HomePage(BasePage):
    def __init__(self, page):
        super().__init__(page)
        self.selector = HomeSelectors(page)
        self.login_selector = LoginSelectors(page)


    def verify_header_title(self):
        self.page.wait_for_load_state("networkidle")
        title = self.selector.header_title.get_text()
        assert title == "Company name", f"Expected Company name, got {title}"

    def verify_logout(self):
        self.selector.logout_button.click()
        assert self.login_selector.login_button.locator.is_visible(), "Login button should be visible after logout"
