from playwright.sync_api import Page, expect

class CartPage:
    def __init__(self, page: Page):
        self.page = page
        self.cart_title = page.locator(".title")
        self.checkout_button = page.locator("#checkout")
        self.cart_items = page.locator(".cart_item")

    def navigate_to_cart(self):
        self.page.locator(".shopping_cart_link").click()

    def should_be_loaded(self):
        expect(self.cart_title).to_have_text("Your Cart")
        expect(self.cart_items).to_have_count(1)   # we added 1 item earlier
        print("✅ Cart page loaded with 1 item")

    def proceed_to_checkout(self):
        self.checkout_button.click()
        print("✅ Proceeded to checkout")