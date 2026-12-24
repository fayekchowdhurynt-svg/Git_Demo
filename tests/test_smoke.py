from playwright.sync_api import Page


def test_homepage_loads(page: Page):
    page.goto("https://automationexercise.com", wait_until="domcontentloaded")
    assert "Automation Exercise" in page.title()