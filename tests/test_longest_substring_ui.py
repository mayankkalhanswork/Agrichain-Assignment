import json
import re
from pathlib import Path

import pytest
from playwright.sync_api import expect

from pages.home_page import HomePage
from pages.result_page import ResultPage

DATA_FILE = Path(__file__).parent.parent / "test_data" / "substring_data.json"
DATA = json.loads(DATA_FILE.read_text(encoding="utf-8"))["A06_result_page_content"]


@pytest.mark.regression
def test_result_page_shows_correct_output(page):
    """A06: Submitting a string navigates to the result page and shows the correct output."""
    # Arrange: open the home page
    home = HomePage(page).open()

    # Act: enter the string and click Submit
    home.submit_string(DATA["input"])

    # Assert: navigated to the result page, label and value are shown
    result = ResultPage(page)
    expect(page).to_have_url(re.compile(r".*/qa/result"))
    expect(result.output_label).to_be_visible()
    expect(result.output_value).to_have_text(DATA["expected"])
