import pytest
from playwright.sync_api import sync_playwright

@pytest.fixture
def page():

    with sync_playwright() as p:

        iphone = p.devices["iPhone 13"]

        browser = p.chromium.launch(
            headless=False,
            slow_mo=200
        )

        context = browser.new_context(
            **iphone,
            storage_state="state.json"
        )

        page = context.new_page()

        yield page

        browser.close()