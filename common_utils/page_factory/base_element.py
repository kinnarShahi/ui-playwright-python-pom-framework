from playwright.sync_api import Page

class BaseElement:
    def __init__(self, page: Page, locate_by=None, locator_text=None, element=None, name=None):
        self.page = page
        self.locate_by = locate_by
        self.locator_text = locator_text
        self.element = element
        self.name = name

    @property
    def locator(self):
        if self.locate_by == "by text":
            return self.page.get_by_text(self.locator_text)
        if self.locate_by == "by element":
            return self.page.locator(self.element)
        raise ValueError(f"Invalid locator type for {self.name}")

    def click(self):
        self.locator.click()

    def fill(self, value):
        self.locator.fill(value)

    def get_text(self):
        return self.locator.inner_text()
