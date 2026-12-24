from playwright.sync_api import Page, expect

def test_test_cases_page(page: Page):
    
    #1Go to the home page.
    page.goto("https://automationexercise.com", wait_until="domcontentloaded")
    #2. Click the Test Cases button.
    page.get_by_role("link", name="Test Cases").first.click()
    #3. Check that the address contains test_cases.
    expect(page).to_have_url("https://automationexercise.com/test_cases")