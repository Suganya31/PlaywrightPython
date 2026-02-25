from playwright.sync_api import Page, expect


class CustomerLoginPage:
    def __init__(self, page: Page) -> None:
        self.page = page

        self.user_select = self.page.locator("#userSelect")
        self.login_button = self.page.get_by_role("button", name="Login")

    def assert_visible(self) -> None:
        expect(self.user_select).to_be_visible(timeout=15_000)

    def login_as(self, customer_name: str) -> None:
        self.assert_visible()
        self.user_select.select_option(label=customer_name)
        self.login_button.click()