from pathlib import Path
from uuid import uuid4

from playwright.sync_api import Page, expect


# Test case 1: Register User
def test_tc01_register_user(page: Page):
    page.goto(
        "https://automationexercise.com",
        wait_until="domcontentloaded"
    )
    assert "Automation Exercise" in page.title()

    page.locator('a[href="/login"]').click()
    expect(page.locator(".signup-form > h2:nth-child(1)")).to_be_visible()

    name = "Syeda Fabiya"
    email = "s21221@gmail.com"
    password = "123456"

    page.locator(
        ".signup-form > form:nth-child(2) > input:nth-child(2)"
    ).fill(name)
    page.locator(
        ".signup-form > form:nth-child(2) > input:nth-child(3)"
    ).fill(email)
    page.locator("button.btn:nth-child(5)").click()

    expect(
        page.locator("h2.title:nth-child(1) > b:nth-child(1)")
    ).to_be_visible()

    page.locator("#id_gender2").check()
    expect(page.locator("#name")).to_have_value(name)
    expect(page.locator("#email")).to_have_value(email)

    page.locator("#password").fill(password)
    page.locator("#days").select_option("1")
    page.locator("#months").select_option("January")
    page.locator("#years").select_option("2000")
    page.locator("#newsletter").check()
    page.locator("#optin").check()

    firstName = "Syeda"
    lastname = "Fabiya"
    company = "ABC"
    address1 = "123 Street"
    address2 = "456 Avenue"
    country = "Canada"
    state = "Ontario"
    city = "Toronto"
    zipcode = "M1A 2B3"
    mobileNumber = "1234567890"

    page.locator("#first_name").fill(firstName)
    page.locator("#last_name").fill(lastname)
    page.locator("#company").fill(company)
    page.locator("#address1").fill(address1)
    page.locator("#address2").fill(address2)
    page.locator("#country").select_option(country)
    page.locator("#state").fill(state)
    page.locator("#city").fill(city)
    page.locator("#zipcode").fill(zipcode)
    page.locator("#mobile_number").fill(mobileNumber)
    page.locator("button.btn:nth-child(22)").click()

    expect(page.locator(".title > b:nth-child(1)")).to_be_visible()
    page.locator("a.btn").click()

    expect(page.get_by_text(f"Logged in as {name}")).to_be_visible()

    page.locator(
        ".navbar-nav > li:nth-child(5) > a:nth-child(1)"
    ).click()

    expect(
        page.get_by_role("heading", name="ACCOUNT DELETED!")
    ).to_be_visible()

    page.locator("a.btn").click()
    assert "Automation Exercise" in page.title()


# Test case 2: Login with correct credentials
def test_tc02_login_user_correctCredentials(page: Page):
    page.goto(
        "https://automationexercise.com",
        wait_until="domcontentloaded"
    )
    assert "Automation Exercise" in page.title()

    page.locator('a[href="/login"]').click()
    expect(page.locator(".signup-form > h2:nth-child(1)")).to_be_visible()

    nameCorrect = "Syeda"
    correctEmail = "s3211@gmail.com"
    correctPassword = "123"

    page.locator(
        ".login-form > form:nth-child(2) > input:nth-child(2)"
    ).fill(correctEmail)
    page.locator(
        ".login-form > form:nth-child(2) > input:nth-child(3)"
    ).fill(correctPassword)

    page.locator("button.btn:nth-child(4)").click()

    expect(
        page.get_by_text(f"Logged in as {nameCorrect}")
    ).to_be_visible()


# Test case 3: Login with incorrect credentials
def test_tc03_login_user_incorrectCredentials(page: Page):
    page.goto(
        "https://automationexercise.com",
        wait_until="domcontentloaded"
    )
    assert "Automation Exercise" in page.title()

    page.locator('a[href="/login"]').click()
    expect(page.locator(".signup-form > h2:nth-child(1)")).to_be_visible()

    incorrectEmail = "ggt@gmail.com"
    incorrectPassword = "123dsewdnxejhcxn"

    page.locator(
        ".login-form > form:nth-child(2) > input:nth-child(2)"
    ).fill(incorrectEmail)
    page.locator(
        ".login-form > form:nth-child(2) > input:nth-child(3)"
    ).fill(incorrectPassword)

    page.locator("button.btn:nth-child(4)").click()

    expect(
        page.get_by_text("Your email or password is incorrect!")
    ).to_be_visible()


# Test case 4: Logout User
def test_tc04_logout_user(page: Page):
    page.goto(
        "https://automationexercise.com",
        wait_until="domcontentloaded"
    )
    assert "Automation Exercise" in page.title()

    page.locator('a[href="/login"]').click()
    expect(page.locator(".signup-form > h2:nth-child(1)")).to_be_visible()

    nameCorrect = "Syeda"
    correctEmail = "s3211@gmail.com"
    correctPassword = "123"

    page.locator(
        ".login-form > form:nth-child(2) > input:nth-child(2)"
    ).fill(correctEmail)
    page.locator(
        ".login-form > form:nth-child(2) > input:nth-child(3)"
    ).fill(correctPassword)

    page.locator("button.btn:nth-child(4)").click()

    expect(
        page.get_by_text(f"Logged in as {nameCorrect}")
    ).to_be_visible()

    page.locator(
        ".navbar-nav > li:nth-child(4) > a:nth-child(1)"
    ).click()

    expect(page.locator(".signup-form > h2:nth-child(1)")).to_be_visible()


# Test case 5: Register with existing email
def test_tc05_registerUser_withExsistingEmail(page: Page):
    page.goto(
        "https://automationexercise.com",
        wait_until="domcontentloaded"
    )
    assert "Automation Exercise" in page.title()

    page.locator('a[href="/login"]').click()
    expect(page.locator(".signup-form > h2:nth-child(1)")).to_be_visible()

    nameCorrect = "Syeda"
    correctEmail = "s3211@gmail.com"

    page.locator(
        ".signup-form > form:nth-child(2) > input:nth-child(2)"
    ).fill(nameCorrect)
    page.locator(
        ".signup-form > form:nth-child(2) > input:nth-child(3)"
    ).fill(correctEmail)

    page.locator("button.btn:nth-child(5)").click()

    expect(
        page.get_by_text("Email Address already exist!")
    ).to_be_visible()


# Test case 6: Contact Us Form
def test_tc06_ContactUsForm(page: Page):
    page.goto(
        "https://automationexercise.com",
        wait_until="domcontentloaded"
    )
    assert "Automation Exercise" in page.title()

    page.locator(
        ".navbar-nav > li:nth-child(8) > a:nth-child(1)"
    ).click()

    expect(page.get_by_text("Get In Touch")).to_be_visible()

    myname = "Syeda"
    myemail = "ss@gmail.com"
    subject = "Test Subject"
    message = "This is a test message."

    page.locator(
        "div.form-group:nth-child(2) > input:nth-child(1)"
    ).fill(myname)
    page.locator(
        "div.form-group:nth-child(3) > input:nth-child(1)"
    ).fill(myemail)
    page.locator(
        "div.form-group:nth-child(4) > input:nth-child(1)"
    ).fill(subject)

    page.locator("#message").fill(message)

    page.locator(
        "div.form-group:nth-child(6) > input:nth-child(1)"
    ).set_input_files(r"C:\Projects\testfile.txt")

    # Register the dialog handler BEFORE clicking Submit.
    page.once("dialog", lambda dialog: dialog.accept())
    page.locator("input.btn").click()

    expect(page.locator(".status.alert-success")).to_be_visible()

    page.locator(
        ".nav > li:nth-child(1) > a:nth-child(1)"
    ).click()

    assert "Automation Exercise" in page.title()


# Test case 7: Verify Test Cases Page
def test_tc07_VerifyTestcasePage(page: Page):
    page.goto(
        "https://automationexercise.com",
        wait_until="domcontentloaded"
    )
    assert "Automation Exercise" in page.title()

    page.locator(
        ".navbar-nav > li:nth-child(5) > a:nth-child(1)"
    ).click()

    expect(page).to_have_url(
        "https://automationexercise.com/test_cases"
    )


# Test case 8: All Products and product details
def test_tc08_verifyAllproductsPage(page: Page):
    page.goto(
        "https://automationexercise.com",
        wait_until="domcontentloaded"
    )
    assert "Automation Exercise" in page.title()

    page.locator(
        ".navbar-nav > li:nth-child(2) > a:nth-child(1)"
    ).click()

    expect(
        page.get_by_role("heading", name="All Products")
    ).to_be_visible()
    expect(
        page.get_by_role("heading", name="Category")
    ).to_be_visible()
    expect(
        page.get_by_role("heading", name="Brands")
    ).to_be_visible()

    page.get_by_role("link", name="View Product").first.click()

    expect(page).to_have_url(
        "https://automationexercise.com/product_details/1"
    )

    expect(page.locator(".product-information h2")).to_be_visible()
    expect(page.get_by_text("Category:")).to_be_visible()
    expect(
        page.locator(".product-information span span")
    ).to_be_visible()
    expect(page.get_by_text("Availability:")).to_be_visible()
    expect(page.get_by_text("Condition:")).to_be_visible()
    expect(page.get_by_text("Brand:")).to_be_visible()


# Test case 9: Search Product
def test_tc09_SearchProduct(page: Page):
    page.goto(
        "https://automationexercise.com",
        wait_until="domcontentloaded"
    )
    assert "Automation Exercise" in page.title()

    page.locator(
        ".navbar-nav > li:nth-child(2) > a:nth-child(1)"
    ).click()

    expect(
        page.get_by_role("heading", name="All Products")
    ).to_be_visible()

    page.locator('//*[@id="search_product"]').fill("Top")
    page.locator('//*[@id="submit_search"]').click()

    expect(
        page.get_by_role("heading", name="Searched Products")
    ).to_be_visible()

    products = page.locator(".productinfo p")
    expect(products.first).to_be_visible()
    assert products.count() > 0


# Test case 10: Subscription on home page
def test_tc10_verifySubscription(page: Page):
    page.goto(
        "https://automationexercise.com",
        wait_until="domcontentloaded"
    )
    assert "Automation Exercise" in page.title()

    page.locator("#footer").scroll_into_view_if_needed()

    expect(
        page.get_by_role("heading", name="Subscription")
    ).to_be_visible()

    page.locator("#susbscribe_email").fill("s@gmail.com")
    page.locator("#subscribe").click()

    expect(page.locator("#success-subscribe")).to_be_visible()
    expect(page.locator("#success-subscribe")).to_contain_text(
        "You have been successfully subscribed!"
    )


# Test case 11: Subscription on Cart page
def test_tc11_subscription_cart(page: Page):
    page.goto(
        "https://automationexercise.com",
        wait_until="domcontentloaded"
    )
    assert "Automation Exercise" in page.title()

    page.locator('.navbar-nav a[href="/view_cart"]').click()

    expect(page).to_have_url(
        "https://automationexercise.com/view_cart"
    )

    page.locator("#footer").scroll_into_view_if_needed()

    expect(page.locator(".single-widget h2")).to_have_text(
        "Subscription"
    )
    expect(page.locator(".single-widget h2")).to_be_in_viewport()

    page.locator("#susbscribe_email").fill("syeda@example.com")
    page.locator("#subscribe").click()

    expect(page.locator("#success-subscribe")).to_be_visible()
    expect(page.locator("#success-subscribe")).to_contain_text(
        "You have been successfully subscribed!"
    )


# Test case 12: Add Products in Cart
def test_tc12_add_product_to_cart(page: Page):
    page.goto(
        "https://automationexercise.com",
        wait_until="domcontentloaded"
    )
    assert "Automation Exercise" in page.title()

    page.locator(
        ".navbar-nav > li:nth-child(2) > a:nth-child(1)"
    ).click()

    # First product
    firstproduct = page.locator(
        "div.col-sm-4:nth-child(3) > div:nth-child(1)"
    ).first
    firstproduct.hover()

    page.locator(
        "div.col-sm-4:nth-child(3) > div:nth-child(1) > "
        "div:nth-child(1) > div:nth-child(2) > "
        "div:nth-child(1) > a:nth-child(3)"
    ).click()

    page.locator("button.btn:nth-child(1)").click()

    # Second product
    secondProduct = page.locator(".product-image-wrapper").nth(1)
    secondProduct.hover()

    page.locator(
        "div.col-sm-4:nth-child(4) > div:nth-child(1) > "
        "div:nth-child(1) > div:nth-child(1) > a:nth-child(4)"
    ).click()

    page.locator(
        "p.text-center:nth-child(2) > a:nth-child(1) > u:nth-child(1)"
    ).click()

    # Verify both products
    blue_top = page.locator("#product-1")
    men_tshirt = page.locator("#product-2")

    expect(blue_top).to_be_visible()
    expect(men_tshirt).to_be_visible()

    # Blue Top: price, quantity, total
    expect(blue_top.locator(".cart_price")).to_have_text("Rs. 500")
    expect(
        blue_top.locator(".cart_quantity button")
    ).to_have_text("1")
    expect(
        blue_top.locator(".cart_total_price")
    ).to_have_text("Rs. 500")

    # Men Tshirt: price, quantity, total
    expect(men_tshirt.locator(".cart_price")).to_have_text("Rs. 400")
    expect(
        men_tshirt.locator(".cart_quantity button")
    ).to_have_text("1")
    expect(
        men_tshirt.locator(".cart_total_price")
    ).to_have_text("Rs. 400")


# Test case 13: Verify product quantity
def test_tc13_verifyProductquantityInCart(page: Page):
    page.goto(
        "https://automationexercise.com",
        wait_until="domcontentloaded"
    )
    assert "Automation Exercise" in page.title()

    quantity = "4"

    page.locator(
        ".features_items > div:nth-child(3) > div:nth-child(1) > "
        "div:nth-child(2) > ul:nth-child(1) > "
        "li:nth-child(1) > a:nth-child(1)"
    ).click()

    page.locator("#quantity").fill(quantity)
    page.locator("button.btn:nth-child(5)").click()

    page.locator(
        "p.text-center:nth-child(2) > a:nth-child(1) > u:nth-child(1)"
    ).click()

    expect(page.locator(".disabled")).to_have_text(quantity)


# ------------------------------------------------------------
# Helpers used by tests 14–26
# Helpers do repeated steps. They are not separate test cases.
# ------------------------------------------------------------

BASE_URL = "https://automationexercise.com"


def _home(page):
    page.goto(BASE_URL, wait_until="domcontentloaded")

    expect(page.locator("#slider .item.active h2")).to_have_text(
        "Full-Fledged practice website for Automation Engineers"
    )


def _new_user():
    # Generate a unique email for each new practice account.
    return {
        "name": "Syeda Test",
        "email": f"syeda_{uuid4().hex}@example.com",
        "password": "Practice123!",
        "first_name": "Syeda",
        "last_name": "Test",
        "company": "Practice Company",
        "address1": "123 Test Street",
        "address2": "Apartment 4",
        "country": "United States",
        "state": "Alabama",
        "city": "Montgomery",
        "zipcode": "36101",
        "mobile_number": "2025550147",
    }


def _register(page, user):
    # Start with Signup / Login page already open.
    page.locator('[data-qa="signup-name"]').fill(user["name"])
    page.locator('[data-qa="signup-email"]').fill(user["email"])
    page.locator('[data-qa="signup-button"]').click()

    expect(page.locator('[data-qa="password"]')).to_be_visible()

    page.locator("#id_gender2").check()
    page.locator("#password").fill(user["password"])
    page.locator("#days").select_option("1")
    page.locator("#months").select_option("1")
    page.locator("#years").select_option("2000")
    page.locator("#newsletter").check()
    page.locator("#optin").check()

    for field in (
        "first_name",
        "last_name",
        "company",
        "address1",
        "address2",
        "state",
        "city",
        "zipcode",
        "mobile_number",
    ):
        page.locator(f"#{field}").fill(user[field])

    page.locator("#country").select_option(label=user["country"])
    page.locator('[data-qa="create-account"]').click()

    expect(
        page.locator('[data-qa="account-created"]')
    ).to_have_text("Account Created!")

    page.locator('[data-qa="continue-button"]').click()
    _logged_in(page, user)


def _logged_in(page, user):
    expect(page.locator(".navbar-nav")).to_contain_text(
        f'Logged in as {user["name"]}'
    )


def _login(page, user):
    page.locator('[data-qa="login-email"]').fill(user["email"])
    page.locator('[data-qa="login-password"]').fill(user["password"])
    page.locator('[data-qa="login-button"]').click()
    _logged_in(page, user)


def _delete_account(page):
    # Delete the disposable account created by this test.
    page.locator('a[href="/delete_account"]').click()

    expect(
        page.locator('[data-qa="account-deleted"]')
    ).to_have_text("Account Deleted!")

    page.locator('[data-qa="continue-button"]').click()


def _add_blue_top(page):
    product = page.locator(
        ".features_items .product-image-wrapper"
    ).first

    product.hover()
    product.locator(".product-overlay .add-to-cart").click()

    expect(page.locator("#cartModal")).to_be_visible()
    page.locator("#cartModal .close-modal").click()
    expect(page.locator("#cartModal")).to_be_hidden()


def _cart(page):
    page.locator('.navbar-nav a[href="/view_cart"]').click()

    expect(page).to_have_url(f"{BASE_URL}/view_cart")
    expect(page.locator("#cart_info_table")).to_be_visible()


def _addresses(page, user):
    # Compare delivery and billing addresses with signup details.
    expected_lines = [
        "Your delivery address",
        f'Mrs. {user["first_name"]} {user["last_name"]}',
        user["company"],
        user["address1"],
        user["address2"],
        f'{user["city"]} {user["state"]} {user["zipcode"]}',
        user["country"],
        user["mobile_number"],
    ]

    expect(page.locator("#address_delivery li")).to_have_text(
        expected_lines
    )

    expected_lines[0] = "Your billing address"

    expect(page.locator("#address_invoice li")).to_have_text(
        expected_lines
    )


def _checkout(page, user):
    page.locator(".check_out").click()

    expect(page).to_have_url(f"{BASE_URL}/checkout")

    expect(page.locator("#cart_items")).to_contain_text(
        "Address Details"
    )
    expect(page.locator("#cart_items")).to_contain_text(
        "Review Your Order"
    )

    _addresses(page, user)

    expect(
        page.locator("#product-1 .cart_description")
    ).to_contain_text("Blue Top")

    expect(
        page.locator("#product-1 .cart_quantity button")
    ).to_have_text("1")

    expect(
        page.locator("#product-1 .cart_total_price")
    ).to_have_text("Rs. 500")


def _pay(page, user):
    page.locator('textarea[name="message"]').fill(
        "Practice order. Please handle carefully."
    )
    page.locator('a[href="/payment"]').click()

    # Dummy payment details for the practice website only.
    page.locator('input[name="name_on_card"]').fill(user["name"])
    page.locator('input[name="card_number"]').fill(
        "4111111111111111"
    )
    page.locator('input[name="cvc"]').fill("123")
    page.locator('input[name="expiry_month"]').fill("12")
    page.locator('input[name="expiry_year"]').fill("2030")

    # Record the brief success message before navigation.
    page.evaluate(
        """() => {
            sessionStorage.removeItem('practice_payment_success');

            document.addEventListener('submit', event => {
                if (event.target.id === 'payment-form') {
                    const message =
                        document.querySelector('#success_message');

                    if (message && message.getClientRects().length > 0) {
                        sessionStorage.setItem(
                            'practice_payment_success',
                            message.innerText.trim()
                        );
                    }
                }
            });
        }"""
    )

    page.locator("#submit").click()

    expect(
        page.locator('[data-qa="order-placed"]')
    ).to_have_text("Order Placed!")

    assert page.evaluate(
        "sessionStorage.getItem('practice_payment_success')"
    ) == "Your order has been placed successfully!"

    expect(page.locator("#form")).to_contain_text(
        "Congratulations! Your order has been confirmed!"
    )


# Test case 14: Register while Checkout
def test_tc14_register_while_checkout(page: Page):
    user = _new_user()
    _home(page)
    _add_blue_top(page)
    _cart(page)

    page.locator(".check_out").click()
    expect(page.locator("#checkoutModal")).to_be_visible()
    page.locator('#checkoutModal a[href="/login"]').click()

    _register(page, user)

    try:
        _cart(page)
        _checkout(page, user)
        _pay(page, user)
    finally:
        _delete_account(page)


# Test case 15: Register before Checkout
def test_tc15_register_before_checkout(page: Page):
    user = _new_user()
    _home(page)

    page.locator('.navbar-nav a[href="/login"]').click()
    _register(page, user)

    try:
        _add_blue_top(page)
        _cart(page)
        _checkout(page, user)
        _pay(page, user)
    finally:
        _delete_account(page)


# Test case 16: Login before Checkout
def test_tc16_login_before_checkout(page: Page):
    user = _new_user()
    _home(page)

    # Setup: create an account and log out before testing login.
    page.locator('.navbar-nav a[href="/login"]').click()
    _register(page, user)

    try:
        page.locator('a[href="/logout"]').click()

        _home(page)
        page.locator('.navbar-nav a[href="/login"]').click()
        _login(page, user)

        _add_blue_top(page)
        _cart(page)
        _checkout(page, user)
        _pay(page, user)
    finally:
        _delete_account(page)


# Test case 17: Remove Products From Cart
def test_tc17_remove_product_from_cart(page: Page):
    _home(page)
    _add_blue_top(page)
    _cart(page)

    expect(page.locator("#product-1")).to_be_visible()

    page.locator(
        "#product-1 .cart_quantity_delete"
    ).click()

    expect(page.locator("#product-1")).to_have_count(0)
    expect(page.locator("#empty_cart")).to_contain_text(
        "Cart is empty!"
    )


# Test case 18: View Category Products
def test_tc18_view_category_products(page: Page):
    _home(page)

    expect(page.locator("#accordian")).to_be_visible()

    # Choose Tops to match the expected Women - Tops heading.
    page.locator('a[href="#Women"]').click()
    page.locator(
        '#Women a[href="/category_products/2"]'
    ).click()

    expect(page).to_have_url(
        f"{BASE_URL}/category_products/2"
    )

    expect(
        page.locator(".features_items h2.title")
    ).to_have_text("Women - Tops Products")

    expect(
        page.locator(
            ".features_items .product-image-wrapper"
        ).first
    ).to_be_visible()

    page.locator('a[href="#Men"]').click()
    page.locator(
        '#Men a[href="/category_products/3"]'
    ).click()

    expect(page).to_have_url(
        f"{BASE_URL}/category_products/3"
    )

    expect(
        page.locator(".features_items h2.title")
    ).to_have_text("Men - Tshirts Products")

    expect(
        page.locator(
            ".features_items .product-image-wrapper"
        ).first
    ).to_be_visible()


# Test case 19: View Brand Products
def test_tc19_view_brand_products(page: Page):
    _home(page)

    page.locator('.navbar-nav a[href="/products"]').click()
    expect(page.locator(".brands_products")).to_be_visible()

    for brand in ("Polo", "Madame"):
        page.locator(
            f'.brands_products a[href="/brand_products/{brand}"]'
        ).click()

        expect(page).to_have_url(
            f"{BASE_URL}/brand_products/{brand}"
        )

        expect(
            page.locator(".features_items h2.title")
        ).to_have_text(f"Brand - {brand} Products")

        expect(
            page.locator(
                ".features_items .product-image-wrapper"
            ).first
        ).to_be_visible()



# Test case 20: Search Products and Verify Cart After Login
def test_tc20_search_and_cart_after_login(page: Page):
    user = _new_user()
    _home(page)

    # Create a separate practice account.
    page.locator('.navbar-nav a[href="/login"]').click()
    _register(page, user)

    # Log out before searching.
    page.locator('a[href="/logout"]').click()

    _home(page)
    page.locator('.navbar-nav a[href="/products"]').click()

    expect(
        page.locator(".features_items h2.title")
    ).to_have_text("All Products")

    # Search for products.
    page.locator("#search_product").fill("Top")
    page.locator("#submit_search").click()

    expect(
        page.locator(".features_items h2.title")
    ).to_have_text("Searched Products")

    cards = page.locator(
        ".features_items .product-image-wrapper"
    )
    expect(cards.first).to_be_visible()

    products = []

    # Verify and add every returned product.
    for index in range(cards.count()):
        card = cards.nth(index)

        # Read only the product name, excluding injected ad links.
        name = card.locator(".productinfo p").evaluate(
            """element => Array.from(element.childNodes)
                .filter(node => node.nodeType === Node.TEXT_NODE)
                .map(node => node.textContent)
                .join('')
                .trim()"""
        )

        assert name, "Product name is empty"

        expect(
            card.locator(".productinfo p")
        ).to_be_visible()

        button = card.locator(".productinfo .add-to-cart")
        product_id = button.get_attribute("data-product-id")

        assert product_id is not None
        products.append((product_id, name))

        # Use the regular button without hovering.
        # Center it to help avoid the bottom advertisement.
        button.evaluate(
            "(element) => element.scrollIntoView({block: 'center'})"
        )
        button.click()

        expect(page.locator("#cartModal")).to_be_visible()
        page.locator("#cartModal .close-modal").click()
        expect(page.locator("#cartModal")).to_be_hidden()

    assert products, "Search returned no products"

    # Verify every product is in the cart before login.
    _cart(page)

    expect(
        page.locator("#cart_info_table tbody tr")
    ).to_have_count(len(products))

    for product_id, name in products:
        expect(
            page.locator(
                f"#product-{product_id} .cart_description h4 a"
            )
        ).to_have_text(name)

        expect(
            page.locator(
                f"#product-{product_id} .cart_quantity button"
            )
        ).to_have_text("1")

    # Login and return to Cart.
    page.locator('.navbar-nav a[href="/login"]').click()
    _login(page, user)
    _cart(page)

    # Verify every product remains after login.
    expect(
        page.locator("#cart_info_table tbody tr")
    ).to_have_count(len(products))

    for product_id, name in products:
        expect(
            page.locator(
                f"#product-{product_id} .cart_description h4 a"
            )
        ).to_have_text(name)

        expect(
            page.locator(
                f"#product-{product_id} .cart_quantity button"
            )
        ).to_have_text("1")

    # Delete the practice account after successful checks.
    _delete_account(page)
# Test case 21: Add Review on Product
def test_tc21_add_product_review(page: Page):
    _home(page)

    page.locator('.navbar-nav a[href="/products"]').click()

    expect(
        page.locator(".features_items h2.title")
    ).to_have_text("All Products")

    page.locator(
        '.features_items a[href="/product_details/1"]'
    ).click()

    expect(
        page.locator('a[href="#reviews"]')
    ).to_have_text("Write Your Review")

    expect(
        page.locator('a[href="#reviews"]')
    ).to_be_visible()

    page.locator("#name").fill("Syeda Test")
    page.locator("#email").fill("syeda@example.com")
    page.locator("#review").fill(
        "Practice review: the product looks comfortable and stylish."
    )
    page.locator("#button-review").click()

    expect(
        page.locator("#review-section .alert-success")
    ).to_be_visible()

    expect(
        page.locator("#review-section .alert-success")
    ).to_contain_text("Thank you for your review.")


# Test case 22: Add to Cart from Recommended Items
def test_tc22_add_recommended_product(page: Page):
    _home(page)

    page.locator(
        ".recommended_items"
    ).scroll_into_view_if_needed()

    expect(
        page.locator(".recommended_items h2.title")
    ).to_have_text("recommended items")

    expect(
        page.locator(".recommended_items h2.title")
    ).to_be_in_viewport()

    # Pause the carousel so it does not switch during the click.
    page.evaluate(
        "$('#recommended-item-carousel').carousel('pause')"
    )

    card = page.locator(
        "#recommended-item-carousel .item.active "
        ".product-image-wrapper"
    ).first

    button = card.locator(".add-to-cart")

    product_id = button.get_attribute("data-product-id")
    name = card.locator(".productinfo p").inner_text().strip()

    button.click()
    page.locator('#cartModal a[href="/view_cart"]').click()

    expect(
        page.locator(f"#product-{product_id}")
    ).to_be_visible()

    expect(
        page.locator(
            f"#product-{product_id} .cart_description"
        )
    ).to_contain_text(name)


# Test case 23: Verify Address Details in Checkout
def test_tc23_verify_checkout_addresses(page: Page):
    user = _new_user()
    _home(page)

    page.locator('.navbar-nav a[href="/login"]').click()
    _register(page, user)

    try:
        _add_blue_top(page)
        _cart(page)

        # Also compares both full addresses with signup details.
        _checkout(page, user)
    finally:
        _delete_account(page)


# Test case 24: Download Invoice after Purchase
def test_tc24_download_invoice(page: Page, tmp_path):
    user = _new_user()
    _home(page)

    _add_blue_top(page)
    _cart(page)

    page.locator(".check_out").click()
    page.locator('#checkoutModal a[href="/login"]').click()

    _register(page, user)

    try:
        _cart(page)
        _checkout(page, user)
        _pay(page, user)

        with page.expect_download() as download_info:
            page.locator(
                'a[href^="/download_invoice/"]'
            ).click()

        download = download_info.value

        assert download.failure() is None

        # tmp_path is a temporary folder supplied by pytest.
        invoice = (
            tmp_path / Path(download.suggested_filename).name
        )
        download.save_as(invoice)

        assert invoice.is_file()
        assert invoice.stat().st_size > 0, (
            "Downloaded invoice is empty"
        )

        page.locator('[data-qa="continue-button"]').click()
    finally:
        _delete_account(page)


# Test case 25: Scroll Up using Arrow
def test_tc25_scroll_up_with_arrow(page: Page):
    _home(page)

    page.evaluate(
        "window.scrollTo(0, document.body.scrollHeight)"
    )

    expect(
        page.locator(".single-widget h2")
    ).to_have_text("Subscription")

    expect(
        page.locator(".single-widget h2")
    ).to_be_in_viewport()

    page.locator("#scrollUp").click()

    expect(
        page.locator("#slider .item.active h2")
    ).to_have_text(
        "Full-Fledged practice website for Automation Engineers"
    )

    expect(
        page.locator("#slider .item.active h2")
    ).to_be_in_viewport()

    page.wait_for_function("window.scrollY === 0")
    assert page.evaluate("window.scrollY") == 0


# Test case 26: Scroll Up without Arrow
def test_tc26_scroll_up_without_arrow(page: Page):
    _home(page)

    page.evaluate(
        "window.scrollTo(0, document.body.scrollHeight)"
    )

    expect(
        page.locator(".single-widget h2")
    ).to_have_text("Subscription")

    expect(
        page.locator(".single-widget h2")
    ).to_be_in_viewport()

    page.evaluate("window.scrollTo(0, 0)")

    expect(
        page.locator("#slider .item.active h2")
    ).to_have_text(
        "Full-Fledged practice website for Automation Engineers"
    )

    expect(
        page.locator("#slider .item.active h2")
    ).to_be_in_viewport()

    assert page.evaluate("window.scrollY") == 0