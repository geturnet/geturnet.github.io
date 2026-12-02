# Geturnet

Repositori statis dan skrip otomasi untuk portal berita, konten rubrik, serta utilitas web **Geturnet** (`geturnet`), lengkap dengan alur *build*, otomatisasi publikasi, dan aset lintas perangkat.

---

## Ringkasan Proyek

**Geturnet** menggabungkan situs web statis berbasis HTML (`index.html`, `404.html`, halaman rubrik, serta halaman informasi/legal) dengan skrip Python (`build.py`, `generator.py`, `generate_blog.py`, `articles2.py`, `auto_poster.py`, `wp_auto_poster.py`), skrip *deployment* (`run_deploy.sh`, `run_deploy.bat`), serta workflow otomatis di `.github/workflows`. Repositori ini juga menyimpan artefak migrasi/template XML (`blog-07-17-2023.xml`, `template-geturnet.xml`), tema WordPress (`wp-content/themes/geturnet`), dan konfigurasi monetisasi/indeksasi (`ads.txt`, `app-ads.txt`, `robots.txt`, `sitemap.xml`, `manifest.json`, `browserconfig.xml`).

---

## Struktur Direktori & File Utama

### 1. Rubrik & Fitur Utama
* `bisnis/` — Konten kategori Bisnis
* `bola/` — Konten kategori Bola / Olahraga
* `green/` — Konten kategori Green / Lingkungan
* `health/` — Konten kategori Kesehatan
* `lifestyle/` — Konten kategori Gaya Hidup
* `opini/` — Konten kategori Opini
* `otomotif/` — Konten kategori Otomotif
* `regional/` — Konten kategori Regional
* `tech/` & `tekno/` — Konten kategori Teknologi
* `terkini/` & `terpopuler/` — Berita terkini dan terpopuler
* `tools/` & `tools.html` — Direktori dan halaman alat/utilitas
* `assets/` — Aset pendukung situs (CSS, JS, gambar, atau media statis)

### 2. Halaman Statis & Informasi Media
* `index.html` — Halaman utama portal
* `404.html` — Halaman kesalahan saat rute/berkas tidak ditemukan
* `cari.html` — Halaman pencarian
* `geo.html` — Halaman informasi geografis/lokasi
* `media-monitoring.html` & `riset-ai.html` — Halaman pemantauan media dan riset AI
* `tentang-kami.html`, `redaksi.html`, `karir.html`, `kontak.html`, `saran-kritik.html` — Profil, susunan redaksi, karier, dan kontak
* `pedoman-media-siber.html`, `kebijakan-privasi.html`, `syarat-ketentuan.html`, `disclaimer.html` — Kebijakan editorial dan legal
* `site-map.html` — Peta situs HTML

### 3. Otomatisasi, Build & Deployment
* `.github/workflows/` — Konfigurasi CI/CD dan tugas terjadwal/otomatis di GitHub Actions
* `build.py` — Skrip utama untuk membangun/memperbarui halaman dan aset situs
* `generator.py` & `generate_blog.py` — Skrip pembangkit konten/artikel/halaman blog
* `articles2.py` — Skrip pemrosesan/pengelolaan artikel
* `auto_poster.py` & `wp_auto_poster.py` — Skrip otomasi publikasi konten (termasuk integrasi/aliran WordPress)
* `run_deploy.sh` & `run_deploy.bat` — Skrip *deployment* untuk lingkungan Linux/macOS dan Windows

### 4. Konfigurasi SEO, Monetisasi, Tema & Ikon
* `sitemap.xml` & `robots.txt` — Pengaturan *crawling* dan peta situs mesin pencari
* `ads.txt` & `app-ads.txt` — Otorisasi penjual iklan web dan aplikasi
* `google6818a78466a33f44.html` — Verifikasi kepemilikan properti pencarian
* `manifest.json` & `browserconfig.xml` — Konfigurasi *web app manifest* dan *tile* browser
* `blog-07-17-2023.xml` & `template-geturnet.xml` — Berkas ekspor/template XML
* `wp-content/themes/geturnet/` — Tema WordPress Geturnet
* `favicon.ico`, `favicon-*.png`, `apple-icon*.png`, `android-icon-*.png`, `ms-icon-*.png` — Ikon lintas perangkat dan *favicon*

---

## Cara Menjalankan & Mengembangkan

### Prasyarat
* **Python 3.x** (untuk menjalankan skrip `build.py`, `generator.py`, `generate_blog.py`, `articles2.py`, `auto_poster.py`, dan `wp_auto_poster.py`)
* **Git** (untuk sinkronisasi repositori dan memicu *workflow* GitHub Actions)

### Menjalankan Build & Skrip Secara Lokal
1. *Clone* repositori ke komputer lokal:
   ```bash
   git clone <URL_REPOSITORI_GETURNET>
   cd geturnet
