from playwright.sync_api import Page, expect

def test_successful_login(page: Page):
    page.goto('https://the-internet.herokuapp.com/login')
    page.fill('input[name="username"]', 'tomsmith')
    page.fill('input[name="password"]', 'SuperSecretPassword!')
    page.locator('button[type="submit"]').click()
    expect(page.locator('#flash')).to_contain_text('You logged into a secure area!')


def test_failed_login(page: Page):
    page.goto("https://the-internet.herokuapp.com/login")
    page.locator("input[name='username']").fill("tosmith")
    page.locator("input[name='password']").fill("SecretPassword!")
    page.locator("button[type='submit']").click()
    expect(page.locator("#flash")).to_contain_text("Your username is invalid!")