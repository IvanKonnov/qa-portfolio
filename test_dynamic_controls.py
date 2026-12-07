from playwright.sync_api import Page, expect

def test_enable_input_and_type(page: Page):
    page.goto("https://the-internet.herokuapp.com/dynamic_controls")
    page.locator("button:has-text('Enable')").click()
    expect(page.locator("input[type='text']")).to_be_enabled()
    page.locator("input[type='text']").fill("Playwright")
    expect(page.locator("input[type='text']")).to_have_value("Playwright")