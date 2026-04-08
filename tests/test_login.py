from pages.login_page import LoginPage
from pages.products_page import ProductsPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage

def test_complete_purchase_flow(page):
    """End-to-End test: Login → Add to Cart → Checkout → Order Confirmation"""
    
    login_page = LoginPage(page)
    products_page = ProductsPage(page)
    cart_page = CartPage(page)
    checkout_page = CheckoutPage(page)

    # 1. Login
    login_page.navigate()
    login_page.login("standard_user", "secret_sauce")

    # 2. Add item to cart
    products_page.should_be_loaded()
    products_page.add_item_to_cart()

    # 3. Go to cart
    cart_page.navigate_to_cart()
    cart_page.should_be_loaded()

    # 4. Checkout
    cart_page.proceed_to_checkout()
    checkout_page.fill_shipping_info()
    checkout_page.complete_purchase()
    checkout_page.should_show_success()

    print("🎉 FULL END-TO-END PURCHASE FLOW PASSED!")