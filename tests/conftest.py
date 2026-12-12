import os

import pytest
from playwright.sync_api import sync_playwright

from config import settings


@pytest.fixture(scope="session")
def browser():
    """Browser initialisation: one browser launched for the whole run."""
    with sync_playwright() as p:
        browser_type = getattr(p, settings.BROWSER)     # chromium / firefox / webkit
        browser = browser_type.launch(
            headless=settings.HEADLESS,
            slow_mo=settings.SLOW_MO,
        )
        yield browser
        browser.close()


@pytest.fixture
def page(browser, request):
    """A fresh, isolated browser context and page for every test."""
    context = browser.new_context(viewport={"width": 1366, "height": 768})
    context.set_default_timeout(settings.TIMEOUT_MS)
    page = context.new_page()

    yield page

    # Teardown: take a screenshot if the test failed
    rep = getattr(request.node, "rep_call", None)
    if rep and rep.failed:
        os.makedirs("reports/screenshots", exist_ok=True)
        page.screenshot(
            path=f"reports/screenshots/{request.node.name}.png", full_page=True
        )
    context.close()


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """Make each phase's result available to the fixtures above."""
    outcome = yield
    setattr(item, f"rep_{call.when}", outcome.get_result())
