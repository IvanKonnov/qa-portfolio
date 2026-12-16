from playwright.sync_api import Page, expect

def test_number_input(page: Page):
    page.goto("https://the-internet.herokuapp.com/inputs")
    input_field = page.locator("input[type='number']")
    input_field.fill("42")
    expect(input_field).to_have_value("42")