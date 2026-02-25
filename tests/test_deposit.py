from playwright.sync_api import Page

from pages.account_page import AccountPage
from pages.customer_login_page import CustomerLoginPage
from pages.home_page import HomePage

#checking the successful deposit flow and accessibility scan
def test_customer_can_deposit_successfully(page: Page, a11y) -> None:
    customer_name = "Harry Potter"
    deposit_amount = 5000

    home_page = HomePage(page)
    home_page.open()
    home_page.go_to_customer_login()

    customer_login_page = CustomerLoginPage(page)
    customer_login_page.assert_visible()
    customer_login_page.login_as(customer_name)

    account_page = AccountPage(page)
    account_page.assert_logged_in()

    old_balance = account_page.get_balance()
    account_page.deposit(deposit_amount)

    account_page.assert_deposit_successful()
    assert account_page.get_balance() == old_balance + deposit_amount
    a11y(page)