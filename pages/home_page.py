from playwright.sync_api import Page, expect


class HomePage:
    URL = "https://www.globalsqa.com/angularJs-protractor/BankingProject/#/login"

    def __init__(self, page: Page) -> None:
        self.page = page

        # Locators
        self.xyz_bank_text = self.page.get_by_text("XYZ Bank", exact=True)
        self.customer_login_button = self.page.get_by_role("button", name="Customer Login")
        self.bank_manager_login_button = self.page.get_by_role("button", name="Bank Manager Login")

    def open(self) -> None:
        self.page.goto(self.URL, wait_until="domcontentloaded")

    def assert_loaded(self) -> None:
        expect(self.xyz_bank_text).to_be_visible(timeout=15_000)
        expect(self.customer_login_button).to_be_visible(timeout=15_000)
        expect(self.bank_manager_login_button).to_be_visible(timeout=15_000)

    def go_to_customer_login(self) -> None:
        self.customer_login_button.click()
