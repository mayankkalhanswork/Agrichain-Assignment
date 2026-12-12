from playwright.sync_api import Page

from config import settings


class BasePage:
    PATH = ""   # each page sets its own path

    def __init__(self, page: Page):
        self.page = page

    def open(self):
        self.page.goto(f"{settings.BASE_URL}{self.PATH}")
        return self
