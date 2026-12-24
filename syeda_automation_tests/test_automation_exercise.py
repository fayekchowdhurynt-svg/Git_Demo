import email

from playwright.sync_api import Page, expect


def test_login_page_opens(page: Page):
    #step1 goto homepage
    page.goto("https://automationexercise.com", wait_until = "domcontentloaded")
    
    #step2 click on signup/login link
    page.get_by_role("link", name="Signup / Login").click()
    
    #assertions if matches test passes oherwise fails
    expect(page.get_by_role("heading", name ="Login to your account")).to_be_visible()
    
def test_register_user(page:Page):
    #launch browser and go to the homepage
    page.goto("https://automationexercise.com", wait_until = "domcontentloaded")
    #assert title
    assert"Automation Exercise" in page.title()
    #click on signup/login
    #page.locator(".nav > li:nth-child(4) > a:nth-child(1)").click()
    page.locator('a[href="/login"]').click()
    expect(page.locator(".signup-form > h2:nth-child(1)")).to_be_visible()
    
    name = "Syeda Fabiya"
    email = "s21221@gmail.com"
    password = "123456"
    
    #fill name and email
    page .locator(".signup-form > form:nth-child(2) > input:nth-child(2)").fill(name)
    page .locator(".signup-form > form:nth-child(2) > input:nth-child(3)").fill(email)
    page.locator("button.btn:nth-child(5)").click()
    
    #assert
    expect(page.locator("h2.title:nth-child(1) > b:nth-child(1)")).to_be_visible()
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
    
    page.locator(".navbar-nav > li:nth-child(5) > a:nth-child(1)").click()
    expect(page.get_by_role("heading", name="ACCOUNT DELETED!")).to_be_visible()
    page.locator("a.btn").click()
    assert"Automation Exercise" in page.title()

def test_login_user_correctCredentials(page:Page):
    page.goto("https://automationexercise.com", wait_until = "domcontentloaded")
    assert"Automation Exercise" in page.title()
    page.locator('a[href="/login"]').click()
    expect(page.locator(".signup-form > h2:nth-child(1)")).to_be_visible()
    
    nameCorrect = "Syeda"
    correctEmail = "s3211@gmail.com"
    correctPassword = "123"
    
    page.locator(".login-form > form:nth-child(2) > input:nth-child(2)").fill(correctEmail)
    page.locator(".login-form > form:nth-child(2) > input:nth-child(3)").fill(correctPassword)
    page.locator("button.btn:nth-child(4)").click()
    expect(page.get_by_text(f"Logged in as {nameCorrect}")).to_be_visible()



def test_login_user_incorrectCredentials(page:Page):

    page.goto("https://automationexercise.com", wait_until = "domcontentloaded")
    assert"Automation Exercise" in page.title()
    page.locator('a[href="/login"]').click()
    expect(page.locator(".signup-form > h2:nth-child(1)")).to_be_visible()
    
    nameIncorrect = "Ritaaaaa"
    incorrectEmail = "ggt@gmail.com"
    incorrectPassword = "123dsewdnxejhcxn"
    
    page.locator(".login-form > form:nth-child(2) > input:nth-child(2)").fill(incorrectEmail)
    page.locator(".login-form > form:nth-child(2) > input:nth-child(3)").fill(incorrectPassword)
    page.locator("button.btn:nth-child(4)").click()
    expect(page.get_by_text("Your email or password is incorrect!")).to_be_visible()

    
def test_logout_user(page:Page):
    page.goto("https://automationexercise.com", wait_until = "domcontentloaded")
        
    assert"Automation Exercise" in page.title()
    page.locator('a[href="/login"]').click()
    expect(page.locator(".signup-form > h2:nth-child(1)")).to_be_visible()
    
    nameCorrect = "Syeda"
    correctEmail = "s3211@gmail.com"
    correctPassword = "123"
        
    page.locator(".login-form > form:nth-child(2) > input:nth-child(2)").fill(correctEmail)
    page.locator(".login-form > form:nth-child(2) > input:nth-child(3)").fill(correctPassword)
    page.locator("button.btn:nth-child(4)").click()
    expect(page.get_by_text(f"Logged in as {nameCorrect}")).to_be_visible()
    
    page.locator(".navbar-nav > li:nth-child(4) > a:nth-child(1)").click()
    expect(page.locator(".signup-form > h2:nth-child(1)")).to_be_visible()
    

def test_registerUser_withExsistingEmail(page:Page):
    page.goto("https://automationexercise.com", wait_until = "domcontentloaded")
            
    assert"Automation Exercise" in page.title()
    page.locator('a[href="/login"]').click()
    expect(page.locator(".signup-form > h2:nth-child(1)")).to_be_visible()
        
    nameCorrect = "Syeda"
    correctEmail = "s3211@gmail.com"
    correctPassword = "123"
            
    nameCorrect = "Syeda"
    page .locator(".signup-form > form:nth-child(2) > input:nth-child(2)").fill(nameCorrect)
    page .locator(".signup-form > form:nth-child(2) > input:nth-child(3)").fill(correctEmail)
    page.locator("button.btn:nth-child(5)").click()
        
    
    expect(page.get_by_text("Email Address already exist!")).to_be_visible()
    
def test_ContactUsForm(page:Page):
    page.goto("https://automationexercise.com", wait_until = "domcontentloaded")           
    assert"Automation Exercise" in page.title()
    page.locator(".navbar-nav > li:nth-child(8) > a:nth-child(1)").click()
    expect(page.get_by_text("Get In Touch")).to_be_visible()
    
    myname = "Syeda"
    myemail = "ss@gmail.com"
    subject = "Test Subject"
    message = "This is a test message."
    
    page.locator("div.form-group:nth-child(2) > input:nth-child(1)").fill(myname)
    page.locator("div.form-group:nth-child(3) > input:nth-child(1)").fill(myemail)
    page.locator("div.form-group:nth-child(4) > input:nth-child(1)").fill(subject)
    page.locator("#message").fill(message)
    page.locator("div.form-group:nth-child(6) > input:nth-child(1)").set_input_files(r"C:\Projects\testfile.txt")
    
# Register popup handler before Submit because clicking Submit opens a popup.
# Playwright may wait for the popup to close before moving to the next line.
# This handles OK automatically when the popup appears.(chatgpt)
    page.once("dialog", lambda dialog: dialog.accept())
    page.locator("input.btn").click()
    
    expect(page.locator(".status.alert-success")).to_be_visible()
    page.locator(".nav > li:nth-child(1) > a:nth-child(1)").click()
    assert"Automation Exercise" in page.title()
    
def test_VerifyTestcasePage(page: Page):
    page.goto("https://automationexercise.com", wait_until="domcontentloaded")

    assert "Automation Exercise" in page.title()

    page.locator(".navbar-nav > li:nth-child(5) > a:nth-child(1)").click()

    expect(page).to_have_url("https://automationexercise.com/test_cases")

def test_verifyAllproductsPage(page:Page):
    page.goto("https://automationexercise.com", wait_until="domcontentloaded")
    assert "Automation Exercise" in page.title()
    
    page.locator(".navbar-nav > li:nth-child(2) > a:nth-child(1)").click()
    expect(page.get_by_role("heading", name="All Products")).to_be_visible()
    expect(page.get_by_role("heading", name="Category")).to_be_visible()
    expect(page.get_by_role("heading", name="Brands")).to_be_visible()
    
    page.get_by_role("link", name="View Product").first.click()
    expect(page).to_have_url("https://automationexercise.com/product_details/1")
    
    expect(page.locator(".product-information h2")).to_be_visible()  # Name
    expect(page.get_by_text("Category:")).to_be_visible()
    expect(page.locator(".product-information span span")).to_be_visible()  # Price
    expect(page.get_by_text("Availability:")).to_be_visible()
    expect(page.get_by_text("Condition:")).to_be_visible()
    expect(page.get_by_text("Brand:")).to_be_visible()
    
def test_SearchProduct (page:Page):
    page.goto("https://automationexercise.com", wait_until="domcontentloaded")
    assert "Automation Exercise" in page.title()
    
    page.locator(".navbar-nav > li:nth-child(2) > a:nth-child(1)").click()
    expect(page.get_by_role("heading", name="All Products")).to_be_visible()
    
    page.locator('//*[@id="search_product"]').fill("Top")
    page.locator('//*[@id="submit_search"]').click()
    
    #verify that the search results contain the product "Blue Top"
    #expect(page.locator(".features_items")).to_contain_text("Blue Top")
    # Step 8: Verify all searched products match the search keyword
    #chatgpt
   # Step 7: Verify SEARCHED PRODUCTS is visible
    expect(page.get_by_role("heading", name="Searched Products")).to_be_visible()

# Step 8: Verify search results are displayed (chatgpt)
    products = page.locator(".productinfo p")
    expect(products.first).to_be_visible()
    assert products.count() > 0
    

def test_verifySubscription(page: Page):
    page.goto("https://automationexercise.com", wait_until="domcontentloaded")
    assert "Automation Exercise" in page.title()

    # Scroll to the footer (#chatgpt)
    page.locator("#footer").scroll_into_view_if_needed()

    # Verify Subscription heading
    expect(page.get_by_role("heading", name="Subscription")).to_be_visible()

    email = "s@gmail.com"

    # Enter email and click Subscribe
    page.locator("#susbscribe_email").fill(email)
    page.locator("#subscribe").click()

    # Verify success message (#chatgpt)
    expect(page.locator("#success-subscribe")).to_be_visible()
    expect(page.locator("#success-subscribe")).to_contain_text(
        "You have been successfully subscribed!"
    )
    
def test_add_product_to_cart(page: Page):
    page.goto("https://automationexercise.com", wait_until="domcontentloaded")
    assert "Automation Exercise" in page.title()
    
    page.locator(".navbar-nav > li:nth-child(2) > a:nth-child(1)").click()
    
    
# CSS locators: use # for an ID and . for a class.
# Example: page.locator("#subscribe_email") or page.locator(".add-to-cart").
# Find IDs and classes by right-clicking an element → Inspect.
# An ID should be unique; a class can match many elements.
# .first or .nth(0) selects the first match; .nth(1) selects the second.
# page.locator() searches the whole page; product.locator() searches inside product.
# A space means "inside": ".product-overlay .add-to-cart".
# Creating a locator does not perform an action—add .click(), .fill(), or .hover().
    
    #select the first product 
    firstproduct = page.locator("div.col-sm-4:nth-child(3) > div:nth-child(1)").first
    firstproduct.hover()
    page.locator("div.col-sm-4:nth-child(3) > div:nth-child(1) > div:nth-child(1) > div:nth-child(2) > div:nth-child(1) > a:nth-child(3)").click()
    page.locator("button.btn:nth-child(1)").click()
    
    #2nd product
    secondProduct = page.locator(".product-image-wrapper").nth(1)
    # (dont work) secondProduct = page.locator("div.col-sm-4:nth-child(4) > div:nth-child(1) > div:nth-child(1) > div:nth-child(2)").nth(1)
    secondProduct.hover()
    page.locator("div.col-sm-4:nth-child(4) > div:nth-child(1) > div:nth-child(1) > div:nth-child(1) > a:nth-child(4)").click()
    page.locator("p.text-center:nth-child(2) > a:nth-child(1) > u:nth-child(1)").click()
    
    #verify that both products are added to the cart
    #Chatgpt
    # Step 9: Verify both products are in the cart
    #blue_top = page.get_by_role("row").filter(has_text="Blue Top")
    #men_tshirt = page.get_by_role("row").filter(has_text="Men Tshirt")
    
    blue_top = page.locator("#product-1")
    men_tshirt = page.locator("#product-2")

    expect(blue_top).to_be_visible()
    expect(men_tshirt).to_be_visible()

    # Step 10: Verify Blue Top's price, quantity, and total
    expect(blue_top.locator(".cart_price")).to_have_text("Rs. 500")
    expect(blue_top.locator(".cart_quantity button")).to_have_text("1")
    expect(blue_top.locator(".cart_total_price")).to_have_text("Rs. 500")

    # Verify Men Tshirt's price, quantity, and total
    expect(men_tshirt.locator(".cart_price")).to_have_text("Rs. 400")
    expect(men_tshirt.locator(".cart_quantity button")).to_have_text("1")
    expect(men_tshirt.locator(".cart_total_price")).to_have_text("Rs. 400")

def test_verifyProductquantityInCart(page:Page):
    page.goto("https://automationexercise.com", wait_until="domcontentloaded")
    assert "Automation Exercise" in page.title()
    
    quantity = "4"
    
    page.locator(".features_items > div:nth-child(3) > div:nth-child(1) > div:nth-child(2) > ul:nth-child(1) > li:nth-child(1) > a:nth-child(1)").click()
    page.locator("#quantity").fill(quantity)
    page.locator("button.btn:nth-child(5)").click()
    page.locator("p.text-center:nth-child(2) > a:nth-child(1) > u:nth-child(1)").click()
    expect(page.locator(".disabled")).to_have_text(quantity)
    
def test_placeOrder_registerBeforeCheckout(page:Page):
    page.goto("https://automationexercise.com", wait_until="domcontentloaded")
    assert "Automation Exercise" in page.title()
    
    
