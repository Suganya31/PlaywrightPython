from __future__ import annotations

from playwright.sync_api import expect, Locator, Page


class AccountPage:
    def __init__(self, page: Page) -> None:
        self.page = page

        # Header / account info
        self.logout_button = page.get_by_role("button", name="Logout")
        self.welcome_text = page.locator("span.fontBig.ng-binding")
        self.balance_text = page.locator("div.center strong.ng-binding").nth(1)

        # Tabs
        self.transactions_tab = page.get_by_role("button", name="Transactions")
        self.deposit_tab = page.get_by_role("button", name="Deposit")
        self.withdrawal_tab = page.get_by_role("button", name="Withdrawl")  # site typo

        # Status message (same element used for success + error)
        self.status_message = page.locator("span.error.ng-binding")

    # ---------------- LOGIN ----------------

    def assert_logged_in(self) -> None:
        expect(self.logout_button).to_be_visible()
        expect(self.balance_text).to_be_visible()

    # ---------------- BALANCE ----------------

    def get_balance(self) -> int:
        return int(self.balance_text.inner_text().strip())

    # ---------------- DEPOSIT ----------------

    def _deposit_form(self) -> Locator:
        # unique anchor text exists only in deposit panel
        return self.page.locator("form").filter(has_text="Amount to be Deposited")

    def deposit(self, amount: int) -> None:
        self.deposit_tab.click()

        form = self._deposit_form()
        expect(form).to_be_visible()

        amount_input = form.locator("input")
        amount_input.click()
        amount_input.fill("")              
        amount_input.type(str(amount), delay=40)

        expect(amount_input).to_have_value(str(amount))

        form.get_by_role("button", name="Deposit").click()

    def assert_deposit_successful(self) -> None:
        expect(self.status_message).to_have_text("Deposit Successful")

    # ---------------- WITHDRAW ----------------

    def _withdraw_form(self) -> Locator:
        # unique anchor text exists only in withdraw panel
        return self.page.locator("form").filter(has_text="Amount to be Withdrawn")

    def withdraw(self, amount: int) -> None:
        self.withdrawal_tab.click()

        form = self._withdraw_form()
        expect(form).to_be_visible()

        amount_input = form.locator("input")

        # Angular number input requires real typing events
        amount_input.click()
        amount_input.press("Control+A")
        amount_input.press("Backspace")
        amount_input.type(str(amount), delay=40)

        # confirm value really entered
        expect(amount_input).to_have_value(str(amount))

        form.get_by_role("button", name="Withdraw").click()

    def assert_withdrawal_failed_insufficient_funds(self) -> None:
        expect(self.status_message).to_have_text(
            "Transaction Failed. You can not withdraw amount more than the balance."
        )