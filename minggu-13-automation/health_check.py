import os
import sys
import time
import requests
from dotenv import load_dotenv

load_dotenv()

BASE_URL = (os.getenv("BASE_URL") or "https://the-internet.herokuapp.com").strip().rstrip("/")
TARGET_URL = f"{BASE_URL}/login"
MAX_RETRIES = 3
RETRY_DELAY = 5
TIMEOUT = 15

HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/124.0.0.0 Safari/537.36"
    )
}


def check_staging_health() -> bool:
    print(f"[HEALTH CHECK] Memeriksa kesiapan server staging: {TARGET_URL}")

    for attempt in range(1, MAX_RETRIES + 1):
        try:
            response = requests.get(TARGET_URL, headers=HEADERS, timeout=TIMEOUT)
            if response.status_code == 200:
                print(f"[OK] Server staging siap diuji (HTTP {response.status_code}) pada percobaan ke-{attempt}.")
                return True
            else:
                print(f"[PERINGATAN] Percobaan {attempt}/{MAX_RETRIES}: Status HTTP {response.status_code}")
        except requests.exceptions.RequestException as err:
            print(f"[ERROR] Percobaan {attempt}/{MAX_RETRIES} gagal terhubung: {err}")

        if attempt < MAX_RETRIES:
            print(f"[INFO] Menunggu {RETRY_DELAY} detik sebelum mencoba ulang...")
            time.sleep(RETRY_DELAY)

    return False


if __name__ == "__main__":
    if not check_staging_health():
        print("[ABORT] Pengujian dibatalkan karena server staging tidak merespons dengan baik.")
        sys.exit(1)