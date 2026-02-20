from .base_page import BasePage
from .search_results_page import SearchResultsPage


class HomePage(BasePage):
    SEARCH_INPUT = "#search"
    SEARCH_BUTTON = "button.action.search"

    def open_home(self):
        self.open("/")

    def search(self, query):
        self.page.fill(self.SEARCH_INPUT, query)
        self.page.click(self.SEARCH_BUTTON)
        return SearchResultsPage(self.page, self.base_url)
