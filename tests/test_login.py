"""
Automation test — skenario login di environment staging.

Semua nilai (URL, kredensial, browser, headless) dibaca dari variabel environment,
TIDAK ada yang di-hardcode. Lihat conftest.py dan .env.example.
"""

import pytest

from pages.login_page import LoginPage


def test_login_berhasil(browser, base_url, admin):
    """Skenario positif: kredensial benar -> masuk ke halaman utama."""
    username, password = admin
    page = LoginPage(browser, base_url).open().fill_credentials(username, password)
    page.submit()

    assert page.is_login_successful(), "Login gagal: tombol Log out tidak muncul"


def test_login_password_salah(browser, base_url, admin):
    """Skenario negatif: password salah -> muncul pesan error, TETAP di halaman login."""
    username, _ = admin
    page = LoginPage(browser, base_url).open().fill_credentials(username, "password-salah")
    page.submit()

    assert "invalid" in page.message().lower(), "Pesan error login tidak muncul"
    assert not page.is_login_successful(), "Login seharusnya GAGAL dengan password salah"


def test_login_field_wajib_terisi(browser, base_url):
    """Skenario validasi: form kosong tidak boleh lolos."""
    page = LoginPage(browser, base_url).open()
    page.submit()

    assert page.is_login_successful() is False, "Form kosong tidak boleh berhasil login"
