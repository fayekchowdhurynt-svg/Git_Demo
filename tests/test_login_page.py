import logging
import time
from playwright.sync_api import Page, expect

logger = logging.getLogger(__name__)


def test_login_page_opens(page: Page):
    # Step 1: go to the home page
    logger.info("Opening the home page")
    page.goto("https://www.automationexercise.com/", wait_until="domcontentloaded")

    # Step 2: click on the Signup / Login link
    logger.info("Clicking Signup / Login")
    page.get_by_role("link", name="Signup / Login").click()

    # Assertion: did the actual result match the expected result?
    # If it matches, the test passes. If not, the test fails.
    logger.info("Checking the login heading is visible")
    expect(page.get_by_role("heading", name="Login to your account")).to_be_visible()


def test_register_user(page: Page):
    # Test data
    name = "Test Student"
    email_address = f"student{int(time.time())}@example.com"
    password = "password1234"

    # 1-2. Launch the browser and go to the site
    logger.info("Opening the home page")
    page.goto("https://www.automationexercise.com", wait_until="domcontentloaded")

    # 3. Check the page title
    title = page.title()
    logger.info("Page title is: %s", title)
    assert "Automation Exercise" in title

    # 4. Click Signup / Login and check the signup form
    logger.info("Clicking Signup / Login")
    page.get_by_role("link", name="Signup / Login").click()
    expect(page.get_by_role("heading", name="New User Signup!")).to_be_visible()

    # 5. Enter the name and email, then click Signup
    logger.info("Signing up with email: %s", email_address)
    page.locator('[data-qa="signup-name"]').fill(name)
    page.locator('[data-qa="signup-email"]').fill(email_address)
    page.locator('[data-qa="signup-button"]').click()
    expect(page.get_by_role("heading", name="Enter Account Information")).to_be_visible()

    # 6. Fill in the account information
    logger.info("Filling in the account information")
    page.locator("#id_gender1").check()
    page.locator("#password").fill(password)
    page.locator("#days").select_option("10")
    page.locator("#months").select_option("May")
    page.locator("#years").select_option("1995")
    page.locator("#newsletter").check()
    page.locator("#optin").check()

    # 7. Fill in the address and create the account
    logger.info("Filling in the address and creating the account")
    page.locator("#first_name").fill("Test")
    page.locator("#last_name").fill("Student")
    page.locator("#company").fill("QA Quest")
    page.locator("#address1").fill("123 Main Street")
    page.locator("#address2").fill("Apt 4")
    page.locator("#country").select_option("India")
    page.locator("#state").fill("New York")
    page.locator("#city").fill("New York")
    page.locator("#zipcode").fill("10001")
    page.locator("#mobile_number").fill("5551234567")
    page.locator('[data-qa="create-account"]').click()
    expect(page.get_by_role("heading", name="Account Created!")).to_be_visible()

    # 8. Continue and check we are logged in
    logger.info("Continuing and checking we are logged in")
    page.locator('[data-qa="continue-button"]').click()
    expect(page.get_by_text(f"Logged in as {name}")).to_be_visible()

    # 9. Delete the account and check it is deleted
    logger.info("Deleting the account")
    page.get_by_role("link", name="Delete Account").click()
    expect(page.get_by_role("heading", name="Account Deleted!")).to_be_visible()
    page.locator('[data-qa="continue-button"]').click()
    logger.info("Test finished")