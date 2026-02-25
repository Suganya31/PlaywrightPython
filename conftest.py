import pytest
from playwright.sync_api import sync_playwright
from utils.accessibility_scanner import AccessibilityScanner


@pytest.fixture
def a11y(request):
    scanner = AccessibilityScanner()

    def run(page):
        test_name = request.node.name
        return scanner.run_scan(page, test_name)

    return run