from playwright.sync_api import Page, expect

class ProductsPage:
    def __init__(self, page: Page):
        self.page = page
        self.title = page.locator(".title")
        self.add_to_cart_buttons = page.locator("button[data-test^='add-to-cart']")
        self.cart_badge = page.locator(".shopping_cart_badge")

    def should_be_loaded(self):
        expect(self.title).to_have_text("Products")

    def add_item_to_cart(self, item_name: str = None):
        if item_name:
            self.page.locator(f"text={item_name}").locator("..").locator("button").click()
        else:
            self.add_to_cart_buttons.first.click()
        print(f"✅ Item added to cart")

    def get_cart_count(self):
        return self.cart_badge.inner_text() if self.cart_badge.is_visible() else "0"