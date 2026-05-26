from playwright.sync_api import Page
from common_utils.page_factory.button import Button
from common_utils.page_factory.title import Title

web_elements = {
    "header_title": {
        "locate_by": "by element",
        "element": "//h1[@class='page-title']",
        "name": "Home Page Header Title"
    },
    "logout_button": {
        "locate_by": "by element",
        "element": "//button[@id='logout']",
        "name": "Logout Button"
    }
}

class HomeSelectors:
    def __init__(self, page: Page) -> None:
        self.header_title = Title(page, **web_elements["header_title"])
        self.logout_button = Button(page, **web_elements["logout_button"])
 