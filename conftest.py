"""Konfigurasi pytest: fixture browser, baca variabel environment, opsi CLI."""

import os

import pytest
from dotenv import load_dotenv
from selenium import webdriver
from selenium.webdriver.chrome.options import Options

# Muat file .env sekali di awal (tidak ada nilai rahasia yang di-hardcode)
load_dotenv()


def pytest_addoption(parser):
    """Menambahkan flag CLI: pytest --headless --browser=firefox (sesuai materi M13)."""
    parser.addoption(
        "--headless",
        action="store_true",
        default=None,
        help="Paksa browser berjalan headless (menimpa variabel HEADLESS)",
    )
    parser.addoption(
        "--browser",
        action="store",
        default=None,
        help="Browser yang dipakai: chrome | firefox (menimpa variabel BROWSER)",
    )


def _env(name: str, default: str = "") -> str:
    return os.getenv(name, default)


@pytest.fixture(scope="session")
def settings(request):
    """Kumpulan konfigurasi test dari variabel environment + flag CLI."""
    headless_opt = request.config.getoption("--headless")
    browser_opt = request.config.getoption("--browser")
    return {
        "base_url": _env("BASE_URL", "http://localhost:8080"),
        "user": _env("TEST_USER"),
        "password": _env("TEST_PASS"),
        "browser": (browser_opt or _env("BROWSER", "chrome")).lower(),
        "headless": (_env("HEADLESS", "true").lower() == "true")
        if headless_opt is None
        else headless_opt,
    }


@pytest.fixture
def browser(request, settings):
    """Driver Selenium yang selalu ditutup, walau test gagal."""
    if settings["browser"] != "chrome":
        pytest.skip(f"Browser '{settings['browser']}' belum dikonfigurasi di lab ini")

    options = Options()
    if settings["headless"]:
        options.add_argument("--headless=new")  # wajib untuk CI / runner tanpa display
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-gpu")
    options.add_argument("--window-size=1440,900")
    options.add_argument("--disable-dev-shm-usage")

    driver = webdriver.Chrome(options=options)
    driver.implicitly_wait(5)
    yield driver
    driver.quit()


@pytest.fixture
def base_url(settings):
    return settings["base_url"]


@pytest.fixture
def admin(settings):
    """Kredensial dari environment — gagal cepat bila belum di-set."""
    assert settings["user"] and settings["password"], (
        "TEST_USER / TEST_PASS belum di-set. Salin .env.example menjadi .env "
        "atau tambahkan GitHub Secrets bila berjalan di CI."
    )
    return settings["user"], settings["password"]
