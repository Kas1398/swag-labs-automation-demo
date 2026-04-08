from playwright.sync_api import Page

class LoginPage:
    def __init__(self, page: Page):           # Constructor — runs when we create object
        self.page = page                      # Save the browser page
        # All locators (find elements) stored here
        self.username_input = page.locator("#user-name")
        self.password_input = page.locator("#password")
        self.login_button    = page.locator("#login-button")

    def navigate(self):
        self.page.goto("https://www.saucedemo.com/")

    def login(self, username: str, password: str):
        self.username_input.fill(username)
        self.password_input.fill(password)
        self.login_button.click()