BASE_URL = "https://www.saucedemo.com/"

USERNAME = "standard_user"
PASSWORD = "secret_sauce"


def test_successful_checkout(page):
    # Login
    page.goto(BASE_URL)
    page.locator("#user-name").fill(USERNAME)
    page.locator("#password").fill(PASSWORD)
    page.locator("#login-button").click()

    # Add product
    page.locator(
        "[data-test='add-to-cart-sauce-labs-backpack']"
    ).click()

    # Open cart
    page.locator(".shopping_cart_link").click()
    assert page.locator(".cart_item").count() == 1

    # Begin checkout
    page.locator("#checkout").click()

    # Enter customer details
    page.locator("#first-name").fill("Test")
    page.locator("#last-name").fill("User")
    page.locator("#postal-code").fill("560001")
    page.locator("#continue").click()

    # Verify order summary
    assert page.locator(".cart_item").count() == 1
    assert page.locator(".summary_subtotal_label").is_visible()

    # Complete checkout
    page.locator("#finish").click()

    assert page.locator(".complete-header").inner_text() == "Thank you for your order!"