class BasePage:
    def __init__(self, page, base_url):
        self.page = page
        self.base_url = base_url.rstrip("/")

    def open(self, path=""):
        if path:
            url = f"{self.base_url}{path}"
        else:
            url = self.base_url
        self.page.goto(url, wait_until="domcontentloaded")

    def wait_for_visible(self, selector, timeout=10000):
        self.page.wait_for_selector(selector, state="visible", timeout=timeout)
