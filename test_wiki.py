import re
from playwright.sync_api import Page, expect

from playwright.sync_api import Page, expect

def test_wikipedia(page: Page):
    # Шаг 1: открываем страницу и проверяем текст (вхождение в заголовок)
    page.goto("https://ru.wikipedia.org/")
    expect(page).to_have_title(re.compile("Википедия"))

    # Шаг 2: работа с формой поиска
    search_box = page.get_by_role("searchbox")
    search_box.fill("Пушкин")
    search_box.press("Enter")
    page.wait_for_load_state("networkidle")

    # Шаг 3: проверяем переход на другую страницу
    expect(page).not_to_have_title("Википедия")
    expect(page.locator("h1#firstHeading")).to_contain_text("Пушкин")