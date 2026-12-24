# ============================== IMPORTS ==============================

import logging  # Imports logging so we can record test activity and errors.
import re  # Imports regular expressions for flexible text and title matching.
from datetime import datetime  # Imports datetime to generate unique test emails and filenames.
from pathlib import Path  # Imports Path to create folders and work with files.
import pytest  # Imports Pytest to execute the test cases.
from playwright.sync_api import Page, expect  # Imports Playwright page controls and assertion methods.


# ============================== CONFIGURATION ==============================

BASE_URL = "https://www.automationexercise.com"  # Defines the website URL used by all tests.
TIMEOUT = 15000  # Sets the default element timeout to 15 seconds.
PASSWORD = "TestPassword123!"  # Defines the password used for newly created test accounts.
Path("reports").mkdir(exist_ok=True)  # Creates the reports folder if it does not already exist.
Path("screenshots").mkdir(exist_ok=True)  # Creates the screenshots folder if it does not already exist.

logging.basicConfig(  # Configures logging for the entire test file.
    level=logging.INFO,  # Records informational messages and errors.
    format="%(asctime)s - %(levelname)s - %(message)s",  # Adds a timestamp and message type to each log.
    handlers=[logging.FileHandler("automation.log", mode="w"), logging.StreamHandler()],  # Writes logs to a file and displays them in the terminal.
    force=True  # Replaces any previous logging configuration.
)

logger = logging.getLogger(__name__)  # Creates the logger used by the test methods.


# ============================== SHARED HELPER METHODS ==============================

def open_home(page: Page):  # Opens the website homepage before a test begins.
    page.set_default_timeout(TIMEOUT)  # Sets the default timeout for Playwright actions.
    page.set_default_navigation_timeout(30000)  # Allows up to 30 seconds for page navigation.
    page.goto(BASE_URL, wait_until="domcontentloaded")  # Opens the homepage and waits for the DOM to load.
    expect(page).to_have_title(re.compile("Automation Exercise"))  # Confirms that the correct website loaded.
    logger.info("Homepage loaded successfully")  # Records that the homepage loaded.


def open_signup(page: Page):  # Navigates to the signup and login page.
    page.get_by_role("link", name="Signup / Login").click()  # Clicks the Signup / Login navigation link.
    expect(page.get_by_text("New User Signup!")).to_be_visible()  # Confirms the signup section is visible.


def complete_signup(page: Page):  # Completes registration when the signup page is already open.
    timestamp = datetime.now().strftime("%Y%m%d%H%M%S%f")  # Creates a unique timestamp for the email address.
    name = "Automation Tester"  # Defines the test account name.
    email = f"automation_{timestamp}@example.com"  # Creates a unique email address for this registration.

    page.locator('[data-qa="signup-name"]').fill(name)  # Enters the name in the signup form.
    page.locator('[data-qa="signup-email"]').fill(email)  # Enters the unique email address.
    page.locator('[data-qa="signup-button"]').click()  # Submits the initial signup form.
    expect(page.get_by_text("ENTER ACCOUNT INFORMATION")).to_be_visible()  # Confirms the account information form appears.

    page.locator("#id_gender1").check()  # Selects the Mr. title.
    page.locator("#password").fill(PASSWORD)  # Enters the account password.
    page.locator("#days").select_option("10")  # Selects the 10th day of the month.
    page.locator("#months").select_option("5")  # Selects May as the birth month.
    page.locator("#years").select_option("1995")  # Selects 1995 as the birth year.
    page.locator("#newsletter").check()  # Selects the newsletter subscription checkbox.
    page.locator("#optin").check()  # Selects the special-offers checkbox.

    for selector, value in {  # Loops through the remaining account information fields.
        "#first_name": "Automation",  # Defines the first name.
        "#last_name": "Tester",  # Defines the last name.
        "#company": "Test Company",  # Defines the company name.
        "#address1": "123 Test Street",  # Defines the street address.
        "#address2": "Apartment 1",  # Defines the second address line.
        "#state": "New York",  # Defines the state.
        "#city": "New York",  # Defines the city.
        "#zipcode": "10001",  # Defines the ZIP code.
        "#mobile_number": "1234567890"  # Defines the mobile number.
    }.items():  # Retrieves each selector and its associated value.
        page.locator(selector).fill(value)  # Enters the value into the corresponding field.

    page.locator("#country").select_option(label="United States")  # Selects the United States from the country dropdown.
    page.locator('[data-qa="create-account"]').click()  # Submits the completed registration form.
    expect(page.get_by_text("ACCOUNT CREATED!")).to_be_visible()  # Confirms the account was created successfully.
    page.get_by_role("link", name="Continue").click()  # Returns to the homepage after registration.
    expect(page.get_by_text(f"Logged in as {name}")).to_be_visible()  # Confirms the new account is logged in.

    logger.info(f"Created test account: {email}")  # Records the email address used for the test account.
    return name, email  # Returns the account name and email for other test steps.


def register_user(page: Page):  # Creates a new account starting from the homepage.
    open_home(page)  # Opens the website homepage.
    open_signup(page)  # Opens the signup and login page.
    return complete_signup(page)  # Completes registration and returns the account details.


def login_user(page: Page, email: str):  # Logs in using the supplied email address.
    open_home(page)  # Opens the website homepage.
    open_signup(page)  # Opens the signup and login page.
    expect(page.get_by_text("Login to your account")).to_be_visible()  # Confirms the login section is visible.
    page.locator('[data-qa="login-email"]').fill(email)  # Enters the account email address.
    page.locator('[data-qa="login-password"]').fill(PASSWORD)  # Enters the account password.
    page.locator('[data-qa="login-button"]').click()  # Submits the login form.
    expect(page.get_by_text("Logged in as Automation Tester")).to_be_visible()  # Confirms the user logged in successfully.
    logger.info(f"Logged in with account: {email}")  # Records the successful login.


def delete_account(page: Page):  # Deletes the currently logged-in account.
    page.get_by_role("link", name="Delete Account").click()  # Clicks the Delete Account navigation link.
    expect(page.get_by_text("ACCOUNT DELETED!")).to_be_visible()  # Confirms the account was deleted.
    logger.info("Test account deleted successfully")  # Records successful account deletion.
    page.get_by_role("link", name="Continue").click()  # Returns to the homepage.


def add_two_products(page: Page):  # Adds the first two products to the shopping cart.
    page.get_by_role("link", name="Products").click()  # Opens the products page.
    expect(page.get_by_text("ALL PRODUCTS")).to_be_visible()  # Confirms the products page loaded.

    page.locator(".productinfo").nth(0).locator("a.add-to-cart").click()  # Adds the first product to the cart.
    page.get_by_role("button", name="Continue Shopping").click()  # Closes the confirmation modal and continues shopping.
    page.locator(".productinfo").nth(1).locator("a.add-to-cart").click()  # Adds the second product to the cart.
    page.get_by_role("link", name="View Cart").click()  # Opens the shopping cart.
    expect(page.locator("#cart_info")).to_be_visible()  # Confirms the cart contents are displayed.


def add_one_product(page: Page):  # Adds the first available product to the cart.
    page.get_by_role("link", name="Products").click()  # Opens the products page.
    expect(page.get_by_text("ALL PRODUCTS")).to_be_visible()  # Confirms the products page loaded.
    page.locator(".productinfo").nth(0).locator("a.add-to-cart").click()  # Adds the first product to the cart.
    page.get_by_role("link", name="View Cart").click()  # Opens the shopping cart from the confirmation modal.
    expect(page.locator("#cart_info")).to_be_visible()  # Confirms the cart contents are displayed.


def proceed_to_checkout(page: Page):  # Opens checkout and verifies the checkout information.
    page.get_by_role("link", name="Proceed To Checkout").click()  # Starts the checkout process.
    expect(page.get_by_text("Address Details")).to_be_visible()  # Confirms the address details section is visible.
    expect(page.get_by_text("Review Your Order")).to_be_visible()  # Confirms the order review section is visible.


def complete_payment(page: Page):  # Completes the payment form and confirms the order.
    page.locator("textarea[name='message']").fill("Please process this automated test order.")  # Enters an order comment.
    page.get_by_role("link", name="Place Order").click()  # Opens the payment page.
    page.locator('[data-qa="name-on-card"]').fill("Automation Tester")  # Enters the cardholder name.
    page.locator('[data-qa="card-number"]').fill("4111111111111111")  # Enters a test card number.
    page.locator('[data-qa="cvc"]').fill("123")  # Enters the card security code.
    page.locator('[data-qa="expiry-month"]').fill("12")  # Enters the card expiration month.
    page.locator('[data-qa="expiry-year"]').fill("2030")  # Enters the card expiration year.
    page.locator('[data-qa="pay-button"]').click()  # Submits the payment form.
    expect(page.get_by_text("Your order has been placed successfully!")).to_be_visible()  # Confirms the order was placed.
    logger.info("Order payment completed successfully")  # Records successful order placement.


def subscribe(page: Page):  # Subscribes an email address to the website newsletter.
    email = f"subscription_{datetime.now().strftime('%Y%m%d%H%M%S%f')}@example.com"  # Creates a unique subscription email.
    page.locator("#susbscribe_email").fill(email)  # Enters the email into the subscription field.
    page.locator("#subscribe").click()  # Submits the subscription form.
    expect(page.get_by_text("You have been successfully subscribed!")).to_be_visible()  # Confirms the subscription succeeded.


# ============================== TEST CASE 01 ==============================

def test_case_01_register_user(page: Page):  # TC01 verifies that a new user can register and delete their account.
    logger.info("TC01 - Register User")  # Logs the test case name.
    try:  # Starts error handling for the test.
        register_user(page)  # Registers a new user and verifies the account is logged in.
        delete_account(page)  # Deletes the newly created account.
        logger.info("TC01 PASSED")  # Logs the successful test result.
    except Exception:  # Handles any unexpected failure.
        logger.exception("TC01 FAILED")  # Logs the error and traceback.
        page.screenshot(path="screenshots/TC01_failure.png", full_page=True)  # Captures a screenshot of the failure.
        raise  # Marks the test as failed.


# ============================== TEST CASE 02 ==============================

def test_case_02_login_correct_credentials(page: Page):  # TC02 verifies login using correct credentials.
    logger.info("TC02 - Login with Correct Credentials")  # Logs the test case name.
    try:  # Starts error handling for the test.
        name, email = register_user(page)  # Creates an account to use for the login test.
        page.get_by_role("link", name="Logout").click()  # Logs out of the newly created account.
        login_user(page, email)  # Logs in using the correct email and password.
        delete_account(page)  # Deletes the test account after the login test.
        logger.info("TC02 PASSED")  # Logs the successful test result.
    except Exception:  # Handles any unexpected failure.
        logger.exception("TC02 FAILED")  # Logs the error and traceback.
        page.screenshot(path="screenshots/TC02_failure.png", full_page=True)  # Captures a screenshot of the failure.
        raise  # Marks the test as failed.


# ============================== TEST CASE 03 ==============================

def test_case_03_login_incorrect_credentials(page: Page):  # TC03 verifies that incorrect credentials are rejected.
    logger.info("TC03 - Login with Incorrect Credentials")  # Logs the test case name.
    try:  # Starts error handling for the test.
        open_home(page)  # Opens the website homepage.
        open_signup(page)  # Opens the signup and login page.
        expect(page.get_by_text("Login to your account")).to_be_visible()  # Confirms the login section is visible.
        page.locator('[data-qa="login-email"]').fill("invalid_user@example.com")  # Enters an invalid email address.
        page.locator('[data-qa="login-password"]').fill("WrongPassword123")  # Enters an incorrect password.
        page.locator('[data-qa="login-button"]').click()  # Submits the login form.
        expect(page.get_by_text("Your email or password is incorrect!")).to_be_visible()  # Confirms the error message appears.
        logger.info("TC03 PASSED")  # Logs the successful test result.
    except Exception:  # Handles any unexpected failure.
        logger.exception("TC03 FAILED")  # Logs the error and traceback.
        page.screenshot(path="screenshots/TC03_failure.png", full_page=True)  # Captures a screenshot of the failure.
        raise  # Marks the test as failed.


# ============================== TEST CASE 04 ==============================

def test_case_04_logout_user(page: Page):  # TC04 verifies that a logged-in user can log out.
    logger.info("TC04 - Logout User")  # Logs the test case name.
    try:  # Starts error handling for the test.
        name, email = register_user(page)  # Creates a test account and logs in.
        page.get_by_role("link", name="Logout").click()  # Logs out of the account.
        expect(page.get_by_text("Login to your account")).to_be_visible()  # Confirms the login page is displayed.
        logger.info("TC04 PASSED")  # Logs the successful test result.
    except Exception:  # Handles any unexpected failure.
        logger.exception("TC04 FAILED")  # Logs the error and traceback.
        page.screenshot(path="screenshots/TC04_failure.png", full_page=True)  # Captures a screenshot of the failure.
        raise  # Marks the test as failed.


# ============================== TEST CASE 05 ==============================

def test_case_05_register_existing_email(page: Page):  # TC05 verifies that an existing email cannot register again.
    logger.info("TC05 - Register with Existing Email")  # Logs the test case name.
    try:  # Starts error handling for the test.
        name, email = register_user(page)  # Creates an account so its email can be reused.
        page.get_by_role("link", name="Logout").click()  # Logs out of the existing account.
        open_signup(page)  # Opens the signup page again.
        page.locator('[data-qa="signup-name"]').fill(name)  # Enters the existing account name.
        page.locator('[data-qa="signup-email"]').fill(email)  # Enters the already registered email.
        page.locator('[data-qa="signup-button"]').click()  # Attempts to register with the existing email.
        expect(page.get_by_text("Email Address already exist!")).to_be_visible()  # Confirms the duplicate email error appears.
        login_user(page, email)  # Logs in to clean up the test account.
        delete_account(page)  # Deletes the test account.
        logger.info("TC05 PASSED")  # Logs the successful test result.
    except Exception:  # Handles any unexpected failure.
        logger.exception("TC05 FAILED")  # Logs the error and traceback.
        page.screenshot(path="screenshots/TC05_failure.png", full_page=True)  # Captures a screenshot of the failure.
        raise  # Marks the test as failed.


# ============================== TEST CASE 06 ==============================

def test_case_06_contact_us_form(page: Page):  # TC06 verifies that the Contact Us form can be submitted.
    logger.info("TC06 - Contact Us Form")  # Logs the test case name.
    try:  # Starts error handling for the test.
        open_home(page)  # Opens the website homepage.
        page.get_by_role("link", name="Contact us").click()  # Opens the Contact Us page.
        expect(page.get_by_text("GET IN TOUCH")).to_be_visible()  # Confirms the contact form is displayed.
        page.locator('[data-qa="name"]').fill("Automation Tester")  # Enters the contact name.
        page.locator('[data-qa="email"]').fill("automation@example.com")  # Enters the contact email.
        page.locator('[data-qa="subject"]').fill("Automation Test")  # Enters the contact subject.
        page.locator('[data-qa="message"]').fill("This is an automated contact form test.")  # Enters the contact message.
        Path("contact_upload.txt").write_text("Automation Exercise upload test")  # Creates a small file for the upload test.
        page.locator('input[name="upload_file"]').set_input_files("contact_upload.txt")  # Uploads the test file.
        page.once("dialog", lambda dialog: dialog.accept())  # Automatically accepts the browser confirmation dialog.
        page.locator('[data-qa="submit-button"]').click()  # Submits the contact form.
        expect(page.get_by_text("Success! Your details have been submitted successfully.")).to_be_visible()  # Confirms successful submission.
        page.get_by_role("link", name="Home").click()  # Returns to the homepage.
        expect(page).to_have_title(re.compile("Automation Exercise"))  # Confirms the homepage is displayed.
        logger.info("TC06 PASSED")  # Logs the successful test result.
    except Exception:  # Handles any unexpected failure.
        logger.exception("TC06 FAILED")  # Logs the error and traceback.
        page.screenshot(path="screenshots/TC06_failure.png", full_page=True)  # Captures a screenshot of the failure.
        raise  # Marks the test as failed.


# ============================== TEST CASE 07 ==============================

def test_case_07_verify_test_cases_page(page: Page):  # TC07 verifies that the Test Cases page opens.
    logger.info("TC07 - Verify Test Cases Page")  # Logs the test case name.
    try:  # Starts error handling for the test.
        open_home(page)  # Opens the website homepage.
        page.get_by_role("link", name="Test Cases").click()  # Opens the Test Cases page.
        expect(page.get_by_text("Test Cases", exact=True)).to_be_visible()  # Confirms the Test Cases heading is visible.
        expect(page).to_have_url(re.compile(r".*/test_cases"))  # Confirms the browser navigated to the test cases URL.
        logger.info("TC07 PASSED")  # Logs the successful test result.
    except Exception:  # Handles any unexpected failure.
        logger.exception("TC07 FAILED")  # Logs the error and traceback.
        page.screenshot(path="screenshots/TC07_failure.png", full_page=True)  # Captures a screenshot of the failure.
        raise  # Marks the test as failed.


# ============================== TEST CASE 08 ==============================

def test_case_08_products_and_product_details(page: Page):  # TC08 verifies the product list and product detail page.
    logger.info("TC08 - Verify Products and Product Details")  # Logs the test case name.
    try:  # Starts error handling for the test.
        open_home(page)  # Opens the website homepage.
        page.get_by_role("link", name="Products").click()  # Opens the products page.
        expect(page.get_by_text("ALL PRODUCTS")).to_be_visible()  # Confirms the products heading is visible.
        expect(page.locator(".features_items .product-image-wrapper").first).to_be_visible()  # Confirms products are displayed.
        page.locator('a[href="/product_details/1"]').click()  # Opens the first product detail page.
        expect(page.locator(".product-information")).to_be_visible()  # Confirms the product information section is visible.
        for detail in ["Category:", "Rs.", "Availability:", "Condition:", "Brand:"]:  # Defines the product details to verify.
            expect(page.locator(".product-information")).to_contain_text(detail)  # Confirms each product detail label is present.
        logger.info("TC08 PASSED")  # Logs the successful test result.
    except Exception:  # Handles any unexpected failure.
        logger.exception("TC08 FAILED")  # Logs the error and traceback.
        page.screenshot(path="screenshots/TC08_failure.png", full_page=True)  # Captures a screenshot of the failure.
        raise  # Marks the test as failed.


# ============================== TEST CASE 09 ==============================

def test_case_09_search_product(page: Page):  # TC09 verifies that products can be searched.
    logger.info("TC09 - Search Product")  # Logs the test case name.
    try:  # Starts error handling for the test.
        open_home(page)  # Opens the website homepage.
        page.get_by_role("link", name="Products").click()  # Opens the products page.
        expect(page.get_by_text("ALL PRODUCTS")).to_be_visible()  # Confirms the products page loaded.
        page.locator("#search_product").fill("Top")  # Enters a product search term.
        page.locator("#submit_search").click()  # Submits the product search.
        expect(page.get_by_text("SEARCHED PRODUCTS")).to_be_visible()  # Confirms the searched products heading appears.
        expect(page.locator(".features_items .product-image-wrapper").first).to_be_visible()  # Confirms matching products are displayed.
        logger.info("TC09 PASSED")  # Logs the successful test result.
    except Exception:  # Handles any unexpected failure.
        logger.exception("TC09 FAILED")  # Logs the error and traceback.
        page.screenshot(path="screenshots/TC09_failure.png", full_page=True)  # Captures a screenshot of the failure.
        raise  # Marks the test as failed.


# ============================== TEST CASE 10 ==============================

def test_case_10_home_subscription(page: Page):  # TC10 verifies newsletter subscription from the homepage.
    logger.info("TC10 - Home Page Subscription")  # Logs the test case name.
    try:  # Starts error handling for the test.
        open_home(page)  # Opens the website homepage.
        page.locator("#footer").scroll_into_view_if_needed()  # Scrolls down to the footer.
        expect(page.get_by_text("SUBSCRIPTION")).to_be_visible()  # Confirms the subscription section is visible.
        subscribe(page)  # Enters an email and submits the subscription form.
        logger.info("TC10 PASSED")  # Logs the successful test result.
    except Exception:  # Handles any unexpected failure.
        logger.exception("TC10 FAILED")  # Logs the error and traceback.
        page.screenshot(path="screenshots/TC10_failure.png", full_page=True)  # Captures a screenshot of the failure.
        raise  # Marks the test as failed.


# ============================== TEST CASE 11 ==============================

def test_case_11_cart_subscription(page: Page):  # TC11 verifies newsletter subscription from the cart page.
    logger.info("TC11 - Cart Page Subscription")  # Logs the test case name.
    try:  # Starts error handling for the test.
        open_home(page)  # Opens the website homepage.
        page.get_by_role("link", name="Cart").click()  # Opens the shopping cart.
        page.locator("#footer").scroll_into_view_if_needed()  # Scrolls down to the footer.
        expect(page.get_by_text("SUBSCRIPTION")).to_be_visible()  # Confirms the subscription section is visible.
        subscribe(page)  # Enters an email and submits the subscription form.
        logger.info("TC11 PASSED")  # Logs the successful test result.
    except Exception:  # Handles any unexpected failure.
        logger.exception("TC11 FAILED")  # Logs the error and traceback.
        page.screenshot(path="screenshots/TC11_failure.png", full_page=True)  # Captures a screenshot of the failure.
        raise  # Marks the test as failed.


# ============================== TEST CASE 12 ==============================

def test_case_12_add_products_to_cart(page: Page):  # TC12 verifies that two products can be added to the cart.
    logger.info("TC12 - Add Products to Cart")  # Logs the test case name.
    try:  # Starts error handling for the test.
        open_home(page)  # Opens the website homepage.
        add_two_products(page)  # Adds the first two products and opens the cart.
        expect(page.locator("#cart_info tbody tr")).to_have_count(2)  # Confirms that two products are in the cart.
        for row in page.locator("#cart_info tbody tr").all():  # Loops through each product row in the cart.
            expect(row.locator(".cart_price")).to_be_visible()  # Confirms the product price is displayed.
            expect(row.locator(".cart_quantity")).to_be_visible()  # Confirms the product quantity is displayed.
            expect(row.locator(".cart_total")).to_be_visible()  # Confirms the product total is displayed.
        logger.info("TC12 PASSED")  # Logs the successful test result.
    except Exception:  # Handles any unexpected failure.
        logger.exception("TC12 FAILED")  # Logs the error and traceback.
        page.screenshot(path="screenshots/TC12_failure.png", full_page=True)  # Captures a screenshot of the failure.
        raise  # Marks the test as failed.


# ============================== TEST CASE 13 ==============================

def test_case_13_product_quantity_in_cart(page: Page):  # TC13 verifies that a selected quantity is retained in the cart.
    logger.info("TC13 - Product Quantity in Cart")  # Logs the test case name.
    try:  # Starts error handling for the test.
        open_home(page)  # Opens the website homepage.
        page.locator('a[href="/product_details/1"]').click()  # Opens the first product detail page.
        expect(page.locator(".product-information")).to_be_visible()  # Confirms product details are displayed.
        page.locator("#quantity").fill("4")  # Changes the product quantity to four.
        page.get_by_role("button", name="Add to cart").click()  # Adds four units of the product to the cart.
        page.get_by_role("link", name="View Cart").click()  # Opens the cart.
        expect(page.locator(".cart_quantity button")).to_have_text("4")  # Confirms the cart quantity is four.
        logger.info("TC13 PASSED")  # Logs the successful test result.
    except Exception:  # Handles any unexpected failure.
        logger.exception("TC13 FAILED")  # Logs the error and traceback.
        page.screenshot(path="screenshots/TC13_failure.png", full_page=True)  # Captures a screenshot of the failure.
        raise  # Marks the test as failed.


# ============================== TEST CASE 14 ==============================

def test_case_14_register_during_checkout(page: Page):  # TC14 verifies registration during the checkout process.
    logger.info("TC14 - Register While Checkout")  # Logs the test case name.
    try:  # Starts error handling for the test.
        open_home(page)  # Opens the website homepage.
        add_one_product(page)  # Adds one product to the cart.
        page.get_by_role("link", name="Proceed To Checkout").click()  # Starts checkout.
        page.get_by_role("link", name=re.compile("Register / Login")).click()  # Opens signup and login from checkout.
        name, email = complete_signup(page)  # Creates a new account and returns to the homepage.
        page.get_by_role("link", name="Cart").click()  # Opens the cart again.
        proceed_to_checkout(page)  # Verifies the checkout address and order review.
        complete_payment(page)  # Enters payment details and places the order.
        delete_account(page)  # Deletes the test account after the order.
        logger.info("TC14 PASSED")  # Logs the successful test result.
    except Exception:  # Handles any unexpected failure.
        logger.exception("TC14 FAILED")  # Logs the error and traceback.
        page.screenshot(path="screenshots/TC14_failure.png", full_page=True)  # Captures a screenshot of the failure.
        raise  # Marks the test as failed.


# ============================== TEST CASE 15 ==============================

def test_case_15_register_before_checkout(page: Page):  # TC15 verifies registration before adding products and checking out.
    logger.info("TC15 - Register Before Checkout")  # Logs the test case name.
    try:  # Starts error handling for the test.
        register_user(page)  # Registers a new account and logs in.
        add_one_product(page)  # Adds a product to the cart.
        proceed_to_checkout(page)  # Verifies the checkout address and order review.
        complete_payment(page)  # Enters payment details and places the order.
        delete_account(page)  # Deletes the test account after the order.
        logger.info("TC15 PASSED")  # Logs the successful test result.
    except Exception:  # Handles any unexpected failure.
        logger.exception("TC15 FAILED")  # Logs the error and traceback.
        page.screenshot(path="screenshots/TC15_failure.png", full_page=True)  # Captures a screenshot of the failure.
        raise  # Marks the test as failed.


# ============================== TEST CASE 16 ==============================

def test_case_16_login_before_checkout(page: Page):  # TC16 verifies checkout when the user logs in before shopping.
    logger.info("TC16 - Login Before Checkout")  # Logs the test case name.
    try:  # Starts error handling for the test.
        name, email = register_user(page)  # Creates an account and logs in.
        page.get_by_role("link", name="Logout").click()  # Logs out so the test can verify the login flow.
        login_user(page, email)  # Logs in using the newly created account.
        add_one_product(page)  # Adds a product to the cart.
        proceed_to_checkout(page)  # Verifies the checkout address and order review.
        complete_payment(page)  # Enters payment details and places the order.
        delete_account(page)  # Deletes the test account after the order.
        logger.info("TC16 PASSED")  # Logs the successful test result.
    except Exception:  # Handles any unexpected failure.
        logger.exception("TC16 FAILED")  # Logs the error and traceback.
        page.screenshot(path="screenshots/TC16_failure.png", full_page=True)  # Captures a screenshot of the failure.
        raise  # Marks the test as failed.


# ============================== TEST CASE 17 ==============================

def test_case_17_remove_product_from_cart(page: Page):  # TC17 verifies that a product can be removed from the cart.
    logger.info("TC17 - Remove Product from Cart")  # Logs the test case name.
    try:  # Starts error handling for the test.
        open_home(page)  # Opens the website homepage.
        add_one_product(page)  # Adds one product and opens the cart.
        expect(page.locator("#cart_info tbody tr")).to_have_count(1)  # Confirms one product is in the cart.
        page.locator(".cart_quantity_delete").first.click()  # Clicks the remove button for the product.
        expect(page.locator("#cart_info tbody tr")).to_have_count(0)  # Confirms the product has been removed.
        expect(page.get_by_text("Cart is empty!")).to_be_visible()  # Confirms the cart displays its empty state.
        logger.info("TC17 PASSED")  # Logs the successful test result.
    except Exception:  # Handles any unexpected failure.
        logger.exception("TC17 FAILED")  # Logs the error and traceback.
        page.screenshot(path="screenshots/TC17_failure.png", full_page=True)  # Captures a screenshot of the failure.
        raise  # Marks the test as failed.


# ============================== TEST CASE 18 ==============================

def test_case_18_view_category_products(page: Page):  # TC18 verifies category navigation.
    logger.info("TC18 - View Category Products")  # Logs the test case name.
    try:  # Starts error handling for the test.
        open_home(page)  # Opens the website homepage.
        expect(page.locator(".left-sidebar")).to_be_visible()  # Confirms the category sidebar is displayed.
        page.get_by_role("link", name="Women").click()  # Expands the Women category.
        page.get_by_role("link", name="Tops").click()  # Opens the Tops category under Women.
        expect(page.get_by_text("WOMEN - TOPS PRODUCTS")).to_be_visible()  # Confirms the Women Tops category page.
        page.get_by_role("link", name="Men").click()  # Expands the Men category.
        page.get_by_role("link", name="Jeans").click()  # Opens the Jeans category under Men.
        expect(page.get_by_text("MEN - JEANS PRODUCTS")).to_be_visible()  # Confirms the Men Jeans category page.
        logger.info("TC18 PASSED")  # Logs the successful test result.
    except Exception:  # Handles any unexpected failure.
        logger.exception("TC18 FAILED")  # Logs the error and traceback.
        page.screenshot(path="screenshots/TC18_failure.png", full_page=True)  # Captures a screenshot of the failure.
        raise  # Marks the test as failed.


# ============================== TEST CASE 19 ==============================

def test_case_19_view_and_cart_brand_products(page: Page):  # TC19 verifies navigation between product brands.
    logger.info("TC19 - View and Cart Brand Products")  # Logs the test case name.
    try:  # Starts error handling for the test.
        open_home(page)  # Opens the website homepage.
        page.get_by_role("link", name="Products").click()  # Opens the products page.
        expect(page.locator(".brands_products")).to_be_visible()  # Confirms the brands sidebar is displayed.
        brand_links = page.locator(".brands_products a")  # Finds all brand links in the sidebar.
        expect(brand_links.first).to_be_visible()  # Confirms at least one brand link is visible.
        first_brand = brand_links.nth(0).inner_text()  # Saves the first brand name.
        brand_links.nth(0).click()  # Opens the first brand page.
        expect(page.get_by_text(re.compile(first_brand, re.I)).first).to_be_visible()  # Confirms the first brand is displayed.
        second_brand = page.locator(".brands_products a").nth(1).inner_text()  # Saves the second brand name.
        page.locator(".brands_products a").nth(1).click()  # Opens the second brand page.
        expect(page.get_by_text(re.compile(second_brand, re.I)).first).to_be_visible()  # Confirms the second brand is displayed.
        logger.info("TC19 PASSED")  # Logs the successful test result.
    except Exception:  # Handles any unexpected failure.
        logger.exception("TC19 FAILED")  # Logs the error and traceback.
        page.screenshot(path="screenshots/TC19_failure.png", full_page=True)  # Captures a screenshot of the failure.
        raise  # Marks the test as failed.


# ============================== TEST CASE 20 ==============================

def test_case_20_search_products_cart_after_login(page: Page):  # TC20 verifies that searched products remain in the cart after login.
    logger.info("TC20 - Search Products and Verify Cart After Login")  # Logs the test case name.
    try:  # Starts error handling for the test.
        name, email = register_user(page)  # Creates an account to use later in the test.
        page.get_by_role("link", name="Logout").click()  # Logs out before searching for products.
        page.get_by_role("link", name="Products").click()  # Opens the products page.
        page.locator("#search_product").fill("Top")  # Enters a product search term.
        page.locator("#submit_search").click()  # Submits the product search.
        expect(page.get_by_text("SEARCHED PRODUCTS")).to_be_visible()  # Confirms search results are displayed.
        products = page.locator(".features_items .product-image-wrapper")  # Finds the displayed search result products.
        expect(products.first).to_be_visible()  # Confirms at least one matching product exists.
        products.first.locator("a.add-to-cart").click()  # Adds the first matching product to the cart.
        page.get_by_role("link", name="View Cart").click()  # Opens the cart.
        expect(page.locator("#cart_info tbody tr")).to_have_count(1)  # Confirms the product is in the cart.
        page.get_by_role("link", name="Signup / Login").click()  # Opens the login page.
        page.locator('[data-qa="login-email"]').fill(email)  # Enters the existing account email.
        page.locator('[data-qa="login-password"]').fill(PASSWORD)  # Enters the account password.
        page.locator('[data-qa="login-button"]').click()  # Logs in to the account.
        expect(page.get_by_text("Logged in as Automation Tester")).to_be_visible()  # Confirms login succeeded.
        page.get_by_role("link", name="Cart").click()  # Returns to the shopping cart.
        expect(page.locator("#cart_info tbody tr")).to_have_count(1)  # Confirms the product remains in the cart after login.
        delete_account(page)  # Deletes the test account.
        logger.info("TC20 PASSED")  # Logs the successful test result.
    except Exception:  # Handles any unexpected failure.
        logger.exception("TC20 FAILED")  # Logs the error and traceback.
        page.screenshot(path="screenshots/TC20_failure.png", full_page=True)  # Captures a screenshot of the failure.
        raise  # Marks the test as failed.


# ============================== TEST CASE 21 ==============================

def test_case_21_add_product_review(page: Page):  # TC21 verifies that a user can submit a product review.
    logger.info("TC21 - Add Product Review")  # Logs the test case name.
    try:  # Starts error handling for the test.
        open_home(page)  # Opens the website homepage.
        page.get_by_role("link", name="Products").click()  # Opens the products page.
        page.locator('a[href="/product_details/1"]').click()  # Opens the first product detail page.
        expect(page.get_by_text("Write Your Review")).to_be_visible()  # Confirms the review section is visible.
        page.locator("#name").fill("Automation Tester")  # Enters the reviewer's name.
        page.locator("#email").fill("reviewer@example.com")  # Enters the reviewer's email.
        page.locator("#review").fill("This is an automated product review test.")  # Enters the product review.
        page.locator("#button-review").click()  # Submits the product review.
        expect(page.get_by_text("Thank you for your review.")).to_be_visible()  # Confirms the review was submitted.
        logger.info("TC21 PASSED")  # Logs the successful test result.
    except Exception:  # Handles any unexpected failure.
        logger.exception("TC21 FAILED")  # Logs the error and traceback.
        page.screenshot(path="screenshots/TC21_failure.png", full_page=True)  # Captures a screenshot of the failure.
        raise  # Marks the test as failed.


# ============================== TEST CASE 22 ==============================

def test_case_22_add_recommended_item_to_cart(page: Page):  # TC22 verifies that a recommended item can be added to the cart.
    logger.info("TC22 - Add Recommended Item to Cart")  # Logs the test case name.
    try:  # Starts error handling for the test.
        open_home(page)  # Opens the website homepage.
        recommended = page.locator("#recommended-item-carousel")  # Locates the recommended items section.
        recommended.scroll_into_view_if_needed()  # Scrolls down to the recommended items section.
        expect(recommended).to_be_visible()  # Confirms the recommended items section is visible.
        recommended.locator("a.add-to-cart").first.click()  # Adds the first recommended item to the cart.
        page.get_by_role("link", name="View Cart").click()  # Opens the shopping cart.
        expect(page.locator("#cart_info tbody tr")).to_have_count(1)  # Confirms the recommended item is in the cart.
        logger.info("TC22 PASSED")  # Logs the successful test result.
    except Exception:  # Handles any unexpected failure.
        logger.exception("TC22 FAILED")  # Logs the error and traceback.
        page.screenshot(path="screenshots/TC22_failure.png", full_page=True)  # Captures a screenshot of the failure.
        raise  # Marks the test as failed.


# ============================== TEST CASE 23 ==============================

def test_case_23_verify_checkout_address_details(page: Page):  # TC23 verifies delivery and billing addresses during checkout.
    logger.info("TC23 - Verify Checkout Address Details")  # Logs the test case name.
    try:  # Starts error handling for the test.
        name, email = register_user(page)  # Creates a new account with known address details.
        add_one_product(page)  # Adds a product to the cart.
        proceed_to_checkout(page)  # Opens checkout and verifies its main sections.
        delivery = page.locator("#address_delivery")  # Locates the delivery address section.
        billing = page.locator("#address_invoice")  # Locates the billing address section.
        expect(delivery).to_contain_text("Automation")  # Confirms the delivery address contains the registered first name.
        expect(delivery).to_contain_text("Tester")  # Confirms the delivery address contains the registered last name.
        expect(delivery).to_contain_text("123 Test Street")  # Confirms the delivery address contains the registered street.
        expect(billing).to_contain_text("Automation")  # Confirms the billing address contains the registered first name.
        expect(billing).to_contain_text("Tester")  # Confirms the billing address contains the registered last name.
        expect(billing).to_contain_text("123 Test Street")  # Confirms the billing address contains the registered street.
        delete_account(page)  # Deletes the test account.
        logger.info("TC23 PASSED")  # Logs the successful test result.
    except Exception:  # Handles any unexpected failure.
        logger.exception("TC23 FAILED")  # Logs the error and traceback.
        page.screenshot(path="screenshots/TC23_failure.png", full_page=True)  # Captures a screenshot of the failure.
        raise  # Marks the test as failed.


# ============================== TEST CASE 24 ==============================

def test_case_24_download_invoice_after_order(page: Page):  # TC24 verifies that an invoice can be downloaded after an order.
    logger.info("TC24 - Download Invoice After Order")  # Logs the test case name.
    try:  # Starts error handling for the test.
        open_home(page)  # Opens the website homepage.
        add_one_product(page)  # Adds a product to the cart.
        page.get_by_role("link", name="Proceed To Checkout").click()  # Starts checkout.
        page.get_by_role("link", name=re.compile("Register / Login")).click()  # Opens signup and login from checkout.
        name, email = complete_signup(page)  # Creates a new account and returns to the homepage.
        page.get_by_role("link", name="Cart").click()  # Opens the cart again.
        proceed_to_checkout(page)  # Verifies checkout details.
        complete_payment(page)  # Completes payment and places the order.
        with page.expect_download() as download_info:  # Waits for the invoice download to begin.
            page.get_by_role("link", name="Download Invoice").click()  # Clicks the Download Invoice link.
        download = download_info.value  # Retrieves the completed download information.
        expect(page.get_by_role("link", name="Continue")).to_be_visible()  # Confirms the Continue link is displayed.
        assert download.suggested_filename.lower().endswith(".txt")  # Confirms the downloaded invoice is a text file.
        page.get_by_role("link", name="Continue").click()  # Returns to the homepage.
        delete_account(page)  # Deletes the test account.
        logger.info("TC24 PASSED")  # Logs the successful test result.
    except Exception:  # Handles any unexpected failure.
        logger.exception("TC24 FAILED")  # Logs the error and traceback.
        page.screenshot(path="screenshots/TC24_failure.png", full_page=True)  # Captures a screenshot of the failure.
        raise  # Marks the test as failed.


# ============================== TEST CASE 25 ==============================

def test_case_25_scroll_up_with_arrow(page: Page):  # TC25 verifies scrolling up using the arrow button.
    logger.info("TC25 - Scroll Up Using Arrow")  # Logs the test case name.
    try:  # Starts error handling for the test.
        open_home(page)  # Opens the website homepage.
        page.locator("#footer").scroll_into_view_if_needed()  # Scrolls to the bottom of the homepage.
        expect(page.get_by_text("SUBSCRIPTION")).to_be_visible()  # Confirms the subscription section is visible.
        page.locator("#scrollUp").click()  # Clicks the scroll-to-top arrow.
        expect(page.get_by_text("Full-Fledged practice website for Automation Engineers")).to_be_visible()  # Confirms the homepage heading is visible.
        logger.info("TC25 PASSED")  # Logs the successful test result.
    except Exception:  # Handles any unexpected failure.
        logger.exception("TC25 FAILED")  # Logs the error and traceback.
        page.screenshot(path="screenshots/TC25_failure.png", full_page=True)  # Captures a screenshot of the failure.
        raise  # Marks the test as failed.


# ============================== TEST CASE 26 ==============================

def test_case_26_scroll_up_without_arrow(page: Page):  # TC26 verifies scrolling up without using the arrow button.
    logger.info("TC26 - Scroll Up Without Arrow")  # Logs the test case name.
    try:  # Starts error handling for the test.
        open_home(page)  # Opens the website homepage.
        page.locator("#footer").scroll_into_view_if_needed()  # Scrolls to the bottom of the homepage.
        expect(page.get_by_text("SUBSCRIPTION")).to_be_visible()  # Confirms the subscription section is visible.
        page.evaluate("window.scrollTo(0, 0)")  # Uses JavaScript to scroll directly to the top of the page.
        expect(page.get_by_text("Full-Fledged practice website for Automation Engineers")).to_be_visible()  # Confirms the homepage heading is visible.
        logger.info("TC26 PASSED")  # Logs the successful test result.
    except Exception:  # Handles any unexpected failure.
        logger.exception("TC26 FAILED")  # Logs the error and traceback.
        page.screenshot(path="screenshots/TC26_failure.png", full_page=True)  # Captures a screenshot of the failure.
        raise  # Marks the test as failed.