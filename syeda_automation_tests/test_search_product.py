from playwright.sync_api import Page, expect

def test_search_product(page: Page):
    page.goto("https://automationexercise.com", wait_until="domcontentloaded")
    assert "Automation Exercise" in page.title() 
    #Click the Products link
    page.get_by_role("link", name="Products").click() 
    #Step 3: Check the "All Products" heading
    expect(page.get_by_role("heading", name="All Products")).to_be_visible()
    #Step 4: Type in the search box
    page.get_by_placeholder("Search Product").fill("Blue Top")
     # Step 5: Click the search button
    page.locator("#submit_search").click()
    #Step 6: Check the "Searched Products" heading
    expect(page.get_by_role("heading", name="Searched Products")).to_be_visible()
    #Step 7: Check that Blue Top is in the results
    expect(page.locator(".features_items")).to_contain_text("Blue Top")
    
    
    
    
      
    
