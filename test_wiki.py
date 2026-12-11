import re
from playwright.sync_api import Page, expect

def test_wikipedia(page: Page):
    
    page.goto("https://ru.wikipedia.org/")
    expect(page).to_have_title(re.compile("Википедия"))

    
    search_box = page.get_by_role("searchbox")
    search_box.fill("Пушкин")
    search_box.press("Enter")
    page.wait_for_load_state("networkidle")

    
    expect(page).not_to_have_title("Википедия")
    expect(page.locator("h1#firstHeading")).to_contain_text("Пушкин")