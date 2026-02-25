# Banking App Test Automation

Automated UI tests for the [XYZ Bank](https://www.globalsqa.com/angularJs-protractor/BankingProject/#/login) demo application, built with **Playwright**, **pytest**, and **axe** accessibility scanning.

---

## Project Structure

```
├── pages/
│   ├── home_page.py
│   ├── customer_login_page.py
│   └── account_page.py
├── tests/
│   ├── test_homepage.py
│   ├── test_deposit.py
│   └── test_withdrawal.py
├── utils/
│   └── accessibility_scanner.py
├── reports/
│   ├── report.html
│   └── axe_reports/
├── conftest.py
├── pytest.ini
└── requirements.txt
```

---

## Prerequisites

- Python 3.9+
- pip

---

## Setup

**1. Clone the repository**

```bash
git clone <repo-url>
cd <repo-folder>
```

**2. Create and activate a virtual environment**

```bash
python -m venv venv

# macOS / Linux
source venv/bin/activate

# Windows
venv\Scripts\activate
```

**3. Install dependencies**

```bash
pip install -r requirements.txt
```

**4. Install Playwright browsers**

```bash
playwright install chromium
```

---

## Running the Tests

Run all tests from the **project root**:

```bash
pytest
```

Run a specific test file:

```bash
pytest tests/test_homepage.py
pytest tests/test_deposit.py
pytest tests/test_withdrawal.py
```

Run in headless mode (no browser window):

```bash
pytest --headed=false
```

---

## Reports

After a test run, reports are saved to the `reports/` folder:

| Report | Location | Description |
|--------|----------|-------------|
| HTML report | `reports/report.html` | Full pytest run summary with screenshots |
| Accessibility reports | `reports/axe_reports/<test_name>.json` | Per-test axe accessibility scan results |

Open the HTML report in your browser:

```bash
open reports/report.html        # macOS
start reports/report.html       # Windows
xdg-open reports/report.html    # Linux
```

---

## What's Being Tested

| Test | Description |
|------|-------------|
| `test_home_page_has_expected_elements` | Verifies the home page loads with the expected UI elements |
| `test_customer_can_deposit_successfully` | Logs in as Harry Potter and deposits £5,000, asserting balance updates correctly |
| `test_customer_cannot_withdraw_more_than_balance` | Verifies withdrawal fails gracefully when amount exceeds available balance |

Each test also runs an **axe accessibility scan** on the page at the end of the test and saves a JSON report.

---

## Configuration

Test settings are managed in `pytest.ini`:

```ini
[pytest]
testpaths = tests
addopts = --headed --browser chromium --screenshot=on --html=reports/report.html --self-contained-html
```

To run headless by default, change `--headed` to `--headed=false` in `pytest.ini`.
