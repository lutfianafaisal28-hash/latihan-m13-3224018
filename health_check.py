"""Health check sederhana — verifikasi aplikasi uji hidup sebelum test dijalankan.

Dijalankan sebagai langkah pertama di pipeline (lihat .github/workflows/test.yml).
Jika aplikasi staging tidak merespons 200, pipeline langsung GAGAL (fail fast)
sebelum membuang waktu menjalankan ratusan test yang pasti error.

Pemakaian:
    python health_check.py
"""

import os
import sys
import time

import requests
from dotenv import load_dotenv

load_dotenv()

BASE_URL = os.getenv("BASE_URL", "http://localhost:8080").rstrip("/")
HEALTH_PATH = os.getenv("HEALTH_PATH", "/")
TIMEOUT = int(os.getenv("HEALTH_TIMEOUT", "10"))
MAX_RETRY = int(os.getenv("HEALTH_RETRY", "5"))  # staging baru saja deploy = butuh waktu


def is_alive() -> bool:
    """True jika endpoint health merespons dengan status 200."""
    try:
        response = requests.get(f"{BASE_URL}{HEALTH_PATH}", timeout=TIMEOUT)
        return response.status_code == 200
    except requests.RequestException as exc:
        print(f"  -> gagal terhubung: {exc}")
        return False


def main() -> int:
    print(f"Health check: {BASE_URL}{HEALTH_PATH}")

    for attempt in range(1, MAX_RETRY + 1):
        if is_alive():
            print(f"OK (attempt {attempt}/{MAX_RETRY}) — aplikasi uji siap diuji.")
            return 0
        print(f"Belum siap (attempt {attempt}/{MAX_RETRY}), coba lagi dalam 5 detik...")
        time.sleep(5)

    print("Aplikasi tidak siap! Test DIHENTIKAN agar laporan tidak penuh false failure.")
    return 1


if __name__ == "__main__":
    sys.exit(main())
