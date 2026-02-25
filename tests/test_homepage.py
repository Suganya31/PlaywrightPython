from playwright.sync_api import Page

from pages.home_page import HomePage

#checking the UI elementes on hjome page and accessibility scan
def test_home_page_has_expected_elements(page: Page, a11y) -> None:
    home_page = HomePage(page)

    home_page.open()
    home_page.assert_loaded()
    a11y(page)