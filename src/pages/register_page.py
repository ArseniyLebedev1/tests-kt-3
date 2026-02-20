from .base_page import BasePage


class RegisterPage(BasePage):
    PATH = "/customer/account/create/"

    FIRST_NAME = "#firstname"
    LAST_NAME = "#lastname"
    EMAIL = "#email_address"
    PASSWORD = "#password"
    CONFIRM = "#password-confirmation"
    SUBMIT = "button[title='Create an Account']"
    SUCCESS_MESSAGE = "div.message-success"

    def open_register(self):
        self.open(self.PATH)

    def register(self, first_name, last_name, email, password):
        self.page.fill(self.FIRST_NAME, first_name)
        self.page.fill(self.LAST_NAME, last_name)
        self.page.fill(self.EMAIL, email)
        self.page.fill(self.PASSWORD, password)
        self.page.fill(self.CONFIRM, password)
        self.page.click(self.SUBMIT)

    def get_success_message(self):
        self.wait_for_visible(self.SUCCESS_MESSAGE)
        return self.page.locator(self.SUCCESS_MESSAGE).inner_text().strip()
