from playwright.sync_api import Page

from pages.base_page import BasePage


class ResultPage(BasePage):
    PATH = "/qa/result"

    def __init__(self, page: Page):
        super().__init__(page)
        # Assumed locators
        self.output_label = page.get_by_text("Output is:")
        self.output_value = page.locator("#output-value")
        self.back_button = page.get_by_role("button", name="Back to Home")

    def click_back_to_home(self):
        self.back_button.click()
