BASE_URL = "https://www.saucedemo.com/"

USERNAME = "standard_user"
PASSWORD = "secret_sauce"


def test_valid_login(page):
    page.goto(BASE_URL)

    page.locator("#user-name").fill(USERNAME)
    page.locator("#password").fill(PASSWORD)
    page.locator("#login-button").click()

    assert "inventory.html" in page.url
    page.wait_for_load_state("domcontentloaded")
    page.wait_for_timeout(3000)

    print("PAGE TITLE:", page.title())
    print("CURRENT URL:", page.url)
    print("INVENTORY LIST COUNT:", page.locator(".inventory_list").count())
    print("PAGE CONTENT:")
    print(page.locator("body").inner_text())


def test_invalid_login(page):
    page.goto(BASE_URL)

    page.locator("#user-name").fill(USERNAME)
    page.locator("#password").fill("wrong_password")
    page.locator("#login-button").click()

    error = page.locator("[data-test='error']")
    assert "Username and password do not match" in error.inner_text()


def test_add_product_to_cart(page):
    page.goto(BASE_URL)

    page.locator("#user-name").fill(USERNAME)
    page.locator("#password").fill(PASSWORD)
    page.locator("#login-button").click()

    page.locator(
        "[data-test='add-to-cart-sauce-labs-backpack']"
    ).click()

    cart_badge = page.locator(".shopping_cart_badge")
    assert cart_badge.inner_text() == "1"