from playwright.sync_api import Page, expect

def test_select_option(page: Page):
    page.goto("https://the-internet.herokuapp.com/dropdown")
    page.locator("select#dropdown").select_option("2")
    expect(page.locator("select#dropdown")).to_have_value("2")
