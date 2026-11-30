from playwright.sync_api import Page, expect

def test_checkboxes(page: Page):
    page.goto("https://the-internet.herokuapp.com/checkboxes")
    page.locator("input[type='checkbox']").first.check()
    expect(page.locator("input[type='checkbox']").first).to_be_checked()
    page.locator("input[type='checkbox']").nth(1).uncheck()
    expect(page.locator("input[type='checkbox']").nth(1)).not_to_be_checked()