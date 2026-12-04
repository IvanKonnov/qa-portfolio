from playwright.sync_api import Page, expect

def test_add_and_remove_element(page: Page):
    page.goto("https://the-internet.herokuapp.com/add_remove_elements/")
    page.locator("button:has-text('Add Element')").click()
    page.locator("button:has-text('Add Element')").click()
    expect(page.locator("button:has-text('Delete')")).to_have_count(2)
    page.locator("button:has-text('Delete')").first.click()
    expect(page.locator("button:has-text('Delete')")).to_have_count(1)
