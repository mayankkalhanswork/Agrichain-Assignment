from playwright.sync_api import Page

from pages.base_page import BasePage


class HomePage(BasePage):
    PATH = "/qa/input"

    def __init__(self, page: Page):
        super().__init__(page)
        # Assumed locators (based on the design in the screenshot)
        self.input_box = page.get_by_placeholder("Enter String Input...")
        self.submit_button = page.get_by_role("button", name="Submit")
        self.login_link = page.get_by_role("link", name="Login")
        self.register_link = page.get_by_role("link", name="Register")

    def enter_string(self, text: str):
        self.input_box.fill(text)

    def click_submit(self):
        self.submit_button.click()

    def submit_string(self, text: str):
        self.enter_string(text)
        self.click_submit()
