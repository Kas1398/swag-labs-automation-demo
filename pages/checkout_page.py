from playwright.sync_api import Page, expect

class CheckoutPage:
    def __init__(self, page: Page):
        self.page = page
        self.first_name = page.locator("#first-name")
        self.last_name = page.locator("#last-name")
        self.zip_code = page.locator("#postal-code")
        self.continue_button = page.locator("#continue")
        self.finish_button = page.locator("#finish")
        self.success_message = page.locator(".complete-header")

    def fill_shipping_info(self):
        self.first_name.fill("Chris")
        self.last_name.fill("Test")
        self.zip_code.fill("12345")
        self.continue_button.click()
        print("✅ Shipping info filled")

    def complete_purchase(self):
        self.finish_button.click()
        print("✅ Purchase completed")

    def should_show_success(self):
        expect(self.success_message).to_have_text("Thank you for your order!")
        print("🎉 Order placed successfully!")