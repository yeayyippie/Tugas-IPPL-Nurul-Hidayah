import os
import pytest
from dotenv import load_dotenv
from selenium import webdriver
from selenium.webdriver.chrome.options import Options

load_dotenv()


def pytest_addoption(parser):
    parser.addoption(
        "--headless",
        action="store_true",
        default=False,
        help="Menjalankan browser dalam mode headless (tanpa tampilan GUI)",
    )


@pytest.fixture(scope="function")
def driver(request):
    is_headless = (
        request.config.getoption("--headless")
        or os.getenv("HEADLESS", "false").lower() == "true"
    )

    chrome_options = Options()
    if is_headless:
        chrome_options.add_argument("--headless=new")

    # Flag wajib untuk stabilitas di lingkungan Linux CI/CD (GitHub Actions)
    chrome_options.add_argument("--no-sandbox")
    chrome_options.add_argument("--disable-dev-shm-usage")
    chrome_options.add_argument("--disable-gpu")
    chrome_options.add_argument("--window-size=1920,1080")

    # Selenium 4 otomatis mengelola ChromeDriver melalui Selenium Manager
    browser = webdriver.Chrome(options=chrome_options)
    browser.implicitly_wait(5)

    yield browser

    browser.quit()