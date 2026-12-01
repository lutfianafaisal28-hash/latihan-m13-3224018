# Automation Testing — Skenario Login ke Environment Staging

Proyek automation testing untuk mata kuliah **Implementasi dan Pengujian Perangkat Lunak (25KD1502)** — Latihan Terstruktur Minggu 13: *Implementasi Automation Testing + Environment Staging*.

Proyek ini menjalankan test otomasi skenario **login** terhadap environment **staging** melalui **GitHub Actions**, dengan manajemen variabel environment berbasis file `.env` (lokal) dan **GitHub Secrets** (CI).

---

## 1. Deskripsi

- Test UI menggunakan **Selenium + PyTest** dengan pola **Page Object Model (POM)**.
- Konfigurasi (URL, kredensial, browser, headless) dibaca dari **variabel environment** — tidak ada hardcode.
- **Health check** dijalankan sebelum test agar pipeline gagal cepat jika aplikasi staging down.
- Pipeline CI/CD berjalan otomatis pada setiap `push` dan `pull_request`.

## 2. Prasyarat

| Kebutuhan | Versi minimal | Keterangan |
|---|---|---|
| Python | 3.11 | Cek: `python --version` |
| Google Chrome | terbaru | Driver dikelola otomatis oleh Selenium Manager |
| Git | terbaru | Untuk clone/push repo |
| Akun GitHub | — | Untuk GitHub Actions & Secrets |

## 3. Struktur Repo

```
latihan-m13-3224018/
├── .github/workflows/test.yml   # Pipeline CI (pytest di staging)
├── data/test_data.json          # Test data
├── pages/login_page.py          # Page Object Model (M11)
├── tests/test_login.py          # Skenario test login
├── reports/                     # Output report test (artifact CI)
├── conftest.py                  # Fixture pytest + baca env vars
├── health_check.py              # Verifikasi aplikasi staging hidup
├── pytest.ini                   # Konfigurasi pytest
├── .env.example                 # Template variabel environment
├── .gitignore                   # Mencegah .env ter-commit
├── requirements.txt             # Dependensi terdokumentasi
└── README.md                    # Dokumen ini
```

## 4. Variabel Environment

Salin `.env.example` menjadi `.env` lalu isi sesuai environment:

| Variabel | Fungsi | Nilai contoh (sudah terisi di `.env.example`) |
|---|---|---|
| `BASE_URL` | URL aplikasi uji | `https://the-internet.herokuapp.com` |
| `TEST_USER` | Username uji | `tomsmith` |
| `TEST_PASS` | Password uji | `SuperSecretPassword!` |
| `BROWSER` | Browser test | `chrome` / `firefox` |
| `HEADLESS` | Mode headless | `true` / `false` |
| `HEALTH_PATH` | Endpoint health check | `/` (harus merespons 200) |

> Contoh di atas memakai aplikasi demo publik [the-internet](https://the-internet.herokuapp.com) milik Sauce Labs agar pipeline bisa langsung hijau. Untuk proyek nyata, ganti dengan URL staging milik tim Anda.

> ⚠️ File `.env` **tidak boleh di-commit** (sudah masuk `.gitignore`). Di CI, nilai yang sama diisi lewat **GitHub Secrets** → *Settings → Secrets and variables → Actions*.

## 5. Langkah Instalasi

1. **Prasyarat** — pastikan Python 3.11 dan Chrome terpasang:

   ```bash
   python --version
   google-chrome --version   # Windows: chrome://settings/help
   ```

2. **Setup virtual environment** (isolasi dependensi per proyek):

   ```bash
   python -m venv venv
   # Windows
   venv\Scripts\activate
   # macOS / Linux
   source venv/bin/activate
   ```

3. **Instalasi dependensi**:

   ```bash
   cp .env.example .env       # Windows (PowerShell): Copy-Item .env.example .env
   pip install -r requirements.txt
   pytest --version
   ```

4. **Cara menjalankan test**:

   ```bash
   # Lokal — mode headless
   pytest -v --headless

   # Lokal — ingin melihat browser berjalan
   pytest -v

   # Health check saja, sebelum test
   python health_check.py
   ```

   Di **CI**: buka tab *Actions* di GitHub, workflow `Automation Test — Staging` berjalan otomatis setiap `push`/`pull_request`.

## 6. Cara Menjalankan Test di CI (Pipeline)

1. Push repo ke GitHub.
2. Tambahkan **Secrets**: `STAGING_URL`, `TEST_USER`, `TEST_PASS`.
3. Buka tab **Actions** → workflow **Automation Test — Staging** berjalan otomatis.
4. Pastikan langkah *health check* dan *pytest* hijau, lalu unduh artifact `pytest-report`.
5. Screenshot pipeline hijau → lampirkan pada dokumen latihan.

## 7. Troubleshooting Umum

| Masalah | Penyebab | Solusi |
|---|---|---|
| `ModuleNotFoundError: No module named 'selenium'` | Virtual environment belum aktif / dependensi belum diinstal | `source venv/bin/activate` (atau `venv\Scripts\activate`) lalu `pip install -r requirements.txt` |
| `SessionNotCreatedException: This version of ChromeDriver only supports Chrome version XX` | ChromeDriver tidak selaras dengan versi Chrome | Perbarui Chrome, atau gunakan **Selenium Manager** bawaan Selenium 4 (`webdriver.Chrome(options=options)`) sehingga driver otomatis cocok |
| Test lulus lokal, gagal di CI | Variabel env belum ada di runner / lupa mode headless | Tambahkan GitHub Secrets & selalu pakai `--headless` di pipeline |
| `.env` tidak terbaca | `load_dotenv()` tidak dipanggil / file salah lokasi | Pastikan `load_dotenv()` di `conftest.py` terpanggil dan file `.env` berada di root repo |

## 8. Referensi

1. Selenium Documentation — https://www.selenium.dev/documentation/
2. PyTest Documentation — https://docs.pytest.org/
3. GitHub Actions Secrets — https://docs.github.com/actions/security-guides
4. python-dotenv — https://pypi.org/project/python-dotenv/
5. The Twelve-Factor App (Config) — https://12factor.net/config
6. Materi Minggu 11 (Automation), Minggu 12 (CI/CD), Minggu 13 (Implementasi) — STMIK Bandung
