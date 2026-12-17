from playwright.sync_api import Page, expect

def test_status_code_404(page: Page):
    page.goto("https://the-internet.herokuapp.com/status_codes")
    page.locator("a[href='status_codes/404']").click()
    expect(page).to_have_url("https://the-internet.herokuapp.com/status_codes/404")
    expect(page.locator("p")).to_contain_text("404 status code")
