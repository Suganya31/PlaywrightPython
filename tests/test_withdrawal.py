from playwright.sync_api import Page

from pages.account_page import AccountPage
from pages.customer_login_page import CustomerLoginPage
from pages.home_page import HomePage

#checking the unsuccessful withdrawal flow when trying to withdraw more than available balance and accessibility scan
def test_customer_cannot_withdraw_more_than_balance(page: Page, a11y) -> None:
    customer_name = "Harry Potter"
    deposit_amount = 5000

    # Home
    home_page = HomePage(page)
    home_page.open()
    home_page.go_to_customer_login()

    # Login
    customer_login_page = CustomerLoginPage(page)
    customer_login_page.login_as(customer_name)

    # Account
    account_page = AccountPage(page)
    account_page.assert_logged_in()

    # deposit money first
    account_page.deposit(deposit_amount)
    account_page.assert_deposit_successful()

    balance_after_deposit = account_page.get_balance()

    # withdraw more than available balance
    withdraw_amount = balance_after_deposit + 1000
    account_page.withdraw(withdraw_amount)

    account_page.assert_withdrawal_failed_insufficient_funds()

    # balance must not change
    assert account_page.get_balance() == balance_after_deposit

    # accessibility check
    a11y(page)