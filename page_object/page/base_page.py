from playwright.sync_api import Page
# BasePage is a base class for all page objects in the framework, providing common functionality such as waiting for page load.
class BasePage:
    def __init__(self, page: Page):
        self.page = page

    def wait_for_page_load(self):
        self.page.wait_for_load_state("networkidle")
        
 