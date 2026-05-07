from playwright.sync_api import Page, expect

def test_login_standard_user(page: Page) -> None:
    page.goto("https://www.saucedemo.com/")
    page.locator("#user-name").fill("standard_user")
    page.locator("#password").fill("secret_sauce")
    page.locator("#login-button").click()

    page.wait_for_url("**/inventory.html")
    expect(page.locator(".inventory_list")).to_be_visible()
