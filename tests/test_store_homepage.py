from playwright.sync_api import sync_playwright


def test_store_homepage():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()

        page.goto("https://www.saucedemo.com/")

        assert page.title() == "Swag Labs"

        print("PASS: Store homepage loaded successfully")

        browser.close()