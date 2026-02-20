from .base_page import BasePage


class SearchResultsPage(BasePage):
    TITLE = "h1.page-title span.base"
    RESULT_ITEMS = ".product-item"

    def get_title(self):
        self.wait_for_visible(self.TITLE)
        return self.page.locator(self.TITLE).inner_text().strip()

    def results_count(self):
        return self.page.locator(self.RESULT_ITEMS).count()
