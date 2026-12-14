"""
Central configuration for the automation suite.
No secrets, no API keys, no database — everything runs locally
against public demo endpoints.
"""

# ---------- UI Testing (SauceDemo) ----------
UI_BASE_URL = "https://www.saucedemo.com/"

VALID_USERNAME = "standard_user"
VALID_PASSWORD = "secret_sauce"

LOCKED_OUT_USERNAME = "locked_out_user"
INVALID_USERNAME = "invalid_user"
INVALID_PASSWORD = "invalid_password"

# ---------- API Testing (DummyJSON) ----------
API_BASE_URL = "https://dummyjson.com"

# ---------- Browser Settings ----------
BROWSER = "chrome"          # chrome | firefox
HEADLESS = True             # set False locally if you want to watch the browser
IMPLICIT_WAIT = 5           # seconds
EXPLICIT_WAIT_TIMEOUT = 10  # seconds
SLOW_MO = 0.0               # seconds to pause between UI actions (for demos)

# ---------- Paths ----------
SCREENSHOT_DIR = "screenshots"
REPORT_DIR = "reports"
LOG_DIR = "logs"
DATA_DIR = "data"
