# E-Commerce Test Automation Suite

A Python-based automation testing framework that validates key user flows of an
e-commerce application using **UI automation (Selenium)** and **API testing (Requests)**.

Built as a portfolio project to demonstrate practical QA automation skills:
Page Object Model design, data-driven testing, HTML reporting, logging,
screenshot-on-failure, and CI/CD integration via GitHub Actions.

No API keys, no database, and no paid services are required — everything
runs locally against free public demo targets.

---

## 1. Project Overview

| | |
|---|---|
| **UI target** | [SauceDemo](https://www.saucedemo.com/) — a public demo e-commerce site built for practicing automation |
| **API target** | [DummyJSON](https://dummyjson.com/) — a free public REST API |
| **Goal** | Automate regression-style checks for login, cart, and checkout flows, and validate backend API responses independently of the UI |

---

## 2. Features

**UI Automation**
- Login tests — valid credentials, invalid credentials, locked-out user, empty fields (data-driven from `data/login_data.json`)
- Product tests — add to cart, remove from cart, verify cart quantity badge (data-driven from `data/product_data.csv`)
- End-to-end checkout flow — Login → Select Product → Add to Cart → Checkout → Order Confirmation
- Page Object Model — one class per page, no raw Selenium calls inside test files

**API Testing**
- GET request + status code + JSON schema validation
- GET single resource + field-level assertions
- GET non-existent resource → 404 validation
- POST request + status code + response body validation

**Framework Features**
- PyTest fixtures for browser setup/teardown (`tests/conftest.py`)
- Parametrized, data-driven tests (JSON and CSV sources)
- Automatic screenshot capture on test failure
- Centralized logging to both console and `/logs`
- Self-contained HTML report after every run

**CI/CD**
- GitHub Actions workflow runs the full suite on every push/PR to `main`
- Test report and failure screenshots are uploaded as workflow artifacts

---

## 3. Tech Stack

| Layer | Tool |
|---|---|
| Language | Python 3.10+ |
| UI Automation | Selenium WebDriver |
| Test Framework | PyTest |
| API Testing | `requests` |
| Reporting | pytest-html |
| Driver Management | Selenium Manager (built into Selenium 4.6+, auto-resolves the correct driver) |
| CI/CD | GitHub Actions |
| Logging | Python `logging` module |

---

## 4. Project Architecture

The project follows the **Page Object Model (POM)**: every web page is represented
as a Python class holding its locators and actions. Test files never touch
Selenium directly — they call page methods, which keeps tests readable and
means a UI change only requires updating one page class, not every test.

```
ecommerce-test-automation-suite/
├── config/
│   └── config.py              # URLs, credentials for the demo site, browser settings
├── pages/                     # Page Object Model classes
│   ├── base_page.py           # Shared Selenium wait/click/type helpers
│   ├── login_page.py
│   ├── product_page.py
│   ├── cart_page.py
│   └── checkout_page.py
├── tests/
│   ├── conftest.py            # driver fixture + auto screenshot-on-failure hook
│   ├── ui/
│   │   ├── test_login.py
│   │   ├── test_cart.py
│   │   └── test_checkout.py
│   └── api/
│       └── test_api.py
├── utils/
│   ├── driver_factory.py      # Builds the Selenium WebDriver (Chrome/Firefox)
│   ├── logger.py              # Centralized logger (console + file)
│   └── screenshot_helper.py   # Saves screenshots on failure
├── data/
│   ├── login_data.json        # Data-driven login test cases
│   └── product_data.csv       # Data-driven product test cases
├── reports/                   # Generated HTML reports (gitignored, folder tracked)
├── screenshots/                # Failure screenshots (gitignored, folder tracked)
├── logs/                      # Daily log files (gitignored, folder tracked)
├── .github/workflows/tests.yml
├── pytest.ini
├── requirements.txt
└── README.md
```

**Data flow for a typical UI test:**
`conftest.py` fixture creates a browser → test calls `LoginPage.load()` and
`.login()` → assertions check the resulting `ProductPage` state → fixture
quits the browser → if the test failed, a screenshot is saved automatically.

---

## 5. Installation

**Prerequisites:** Python 3.10+, Google Chrome installed.

```bash
# 1. Clone the repository
git clone https://github.com/<your-username>/ecommerce-test-automation-suite.git
cd ecommerce-test-automation-suite

# 2. Create and activate a virtual environment
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate

# 3. Install dependencies
pip install -r requirements.txt
```

No `.env` file, API key, or database setup is needed. Selenium's built-in
**Selenium Manager** resolves and downloads the correct browser driver
automatically on first run — on Windows, macOS, and Linux alike — so there's
nothing to install or add to your PATH manually.

---

## 6. How to Run Tests

```bash
# Run the full suite (UI + API)
pytest

# Run only UI tests
pytest tests/ui

# Run only API tests
pytest tests/api

# Run a single file
pytest tests/ui/test_login.py

# Run a single test by name
pytest tests/ui/test_checkout.py::test_end_to_end_checkout_flow

# Run with visible browser instead of headless
# (edit HEADLESS = False in config/config.py, then run normally)
pytest -v
```

After any run, open the generated report:

```
reports/report.html
```

Logs for the day are written to:

```
logs/test_run_<date>.log
```

Failure screenshots (if any) are saved to:

```
screenshots/
```

---

## 7. Sample Report

The HTML report (`reports/report.html`) includes:
- Total passed / failed / skipped counts
- Execution time per test and total run duration
- Full error trace for any failing assertion
- Environment info (Python version, platform)

*(Add a screenshot of your local `reports/report.html` here once you've run the suite — this is one of the highest-impact things reviewers look at on GitHub.)*

---

## 8. CI/CD Pipeline

`.github/workflows/tests.yml` runs automatically on every push or pull
request to `main`:
1. Checks out the repo and sets up Python 3.11
2. Installs dependencies from `requirements.txt`
3. Installs headless Chrome
4. Runs `pytest` (UI tests run headless — no display needed)
5. Uploads `reports/report.html` and any failure screenshots as workflow artifacts

You can see run history under the **Actions** tab of the GitHub repo, and a
status badge can be added to the top of this README once the first run
completes:

```markdown
![Tests](https://github.com/<your-username>/ecommerce-test-automation-suite/actions/workflows/tests.yml/badge.svg)
```

---

## 9. Design Decisions (for interview discussion)

- **Page Object Model** — separates *what a page can do* from *what a test verifies*, so UI changes require editing one page class, not every test that touches that page.
- **Data-driven tests** — login and product test data live in JSON/CSV files, not hardcoded in test functions, so new test cases can be added without touching code.
- **Fixtures over manual setup** — `conftest.py`'s `driver` fixture guarantees every test gets a clean browser session and that the browser is always closed, even on failure.
- **Screenshot-on-failure hook** — implemented once, centrally, via a PyTest hook (`pytest_runtest_makereport`) rather than repeating try/except in every test.
- **Public demo targets, no secrets** — SauceDemo and DummyJSON are stable, well-known targets built for practicing automation, so the project needs zero configuration to run and nothing sensitive is ever committed.
- **Selenium Manager over third-party driver managers** — the project uses Selenium's own built-in driver resolution (`webdriver.Chrome(options=options)`) rather than a package like `webdriver-manager`. Third-party managers occasionally resolve the wrong asset from a browser's release archive (e.g. a `THIRD_PARTY_NOTICES` file instead of the actual `chromedriver.exe`), which breaks silently on Windows with `OSError: [WinError 193] %1 is not a valid Win32 application`. Selenium Manager avoids that failure mode and works identically across Windows, macOS, and Linux with one fewer dependency to maintain.

---

## 10. Notes / Known Limitations

- Tests run headless by default in CI; set `HEADLESS = False` in `config/config.py` to watch them run locally.
- SauceDemo and DummyJSON are third-party public services — if either is temporarily down, the corresponding tests will fail for reasons outside the framework's control.
- This suite intentionally covers core flows (login, cart, checkout, basic CRUD API calls) rather than exhaustive edge-case coverage, to stay maintainable as a portfolio-scale project.


---

## Advanced Features & CLI Usage

- **Cross-Browser CLI (`--browser`, `--headless`)**:
  ```bash
  pytest --browser=chrome --headless=true
  pytest --browser=firefox --headless=false
  pytest --browser=edge --headless=true
  ```
- **Parallel Execution (`pytest-xdist`)**:
  ```bash
  pytest -n auto --browser=chrome --headless=true
  ```
- **Inline Failure Screenshots**: Failure screenshots are automatically attached inside `reports/report.html`.
- **Excel (`.xlsx`) Data-Driven Testing**: `utils/data_reader.py` loads test data from `data/checkout_data.xlsx` for checkout tests.
- **Page Load Performance Measurement**: `tests/ui/test_performance.py` uses the browser Navigation Timing API (`utils/performance_helper.py`) to assert page load times stay under 5000 ms.
- **E-Commerce Sorting & Price/Tax Validation**: Verifies product sorting (`lohi`, `za`) and checkout subtotal, 8% tax, and grand total calculations.
- **Security & Session Validation**: `tests/ui/test_security.py` verifies unauthenticated route protection (`/inventory.html`, `/cart.html`) and XSS payload rejection.
- **Browser Console Error Listener**: Automatically logs any `SEVERE` JavaScript console errors during UI test teardown.
