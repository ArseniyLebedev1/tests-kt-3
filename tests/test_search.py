from config import BASE_URL
from src.pages.home_page import HomePage


def test_search_products(page):
    home_page = HomePage(page, BASE_URL)
    home_page.open_home()

    results_page = home_page.search("bag")

    title = results_page.get_title().lower()
    assert "bag" in title
    assert results_page.results_count() > 0
