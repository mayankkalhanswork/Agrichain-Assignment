import os

BASE_URL = os.getenv("BASE_URL", "https://agrichain.com")
BROWSER = os.getenv("BROWSER", "chromium")      # chromium | firefox | webkit
HEADLESS = os.getenv("HEADLESS", "true").lower() == "true"
SLOW_MO = int(os.getenv("SLOW_MO", "0"))        # ms delay per action, useful for debugging
TIMEOUT_MS = 10_000                             # default wait for every action and assertion
