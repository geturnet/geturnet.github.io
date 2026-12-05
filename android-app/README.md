# ISLAMIC / Geturnet / Alhikmah — Android

Aplikasi Android WebView bersama dengan empat varian paket:

| Flavor Gradle | Nama aplikasi | Application ID |
| --- | --- | --- |
| `islamic` | ISLAMIC | `com.sd.freeapp` |
| `geturnet` | Geturnet | `io.github.geturnet` |
| `alhikmahId` | Alhikmah | `id.my.alhikmah` |
| `alhikmahEu` | Alhikmah | `org.eu.alhikmah` |

Kode Kotlin bersama berada pada namespace `com.sd.freeapp`; application ID flavor menentukan identitas instalasi/Play Console. Setiap ID harus didaftarkan sebagai aplikasi Android tersendiri di Firebase dan AdMob bila layanan tersebut digunakan.

## Konfigurasi Firebase tiap varian

`app/google-services.json` yang ada harus cocok dengan `com.sd.freeapp`. Untuk varian baru, unduh file Firebase masing-masing dan simpan secara lokal sebagai:

- `app/src/geturnet/google-services.json` — package `io.github.geturnet`
- `app/src/alhikmahId/google-services.json` — package `id.my.alhikmah`
- `app/src/alhikmahEu/google-services.json` — package `org.eu.alhikmah`

Jangan memakai file konfigurasi dari package lain. File varian diabaikan Git; jangan commit API key, kredensial, atau berkas signing ke repo publik. Jika Analytics/Firebase tidak digunakan pada suatu varian, konfigurasi dan plugin Firebase harus disesuaikan sebelum build.

## Build dan uji

Dari `android-app/`:

```sh
./build-apk.sh islamic
./build-apk.sh geturnet
./build-apk.sh alhikmahId
./build-apk.sh alhikmahEu
```

Skrip APK menghasilkan build debug untuk uji perangkat. Alternatif: buka folder `android-app/` di Android Studio, sinkronkan Gradle, lalu pilih `app > Tasks > build > assemble<Flavor>Debug`. Jalankan aplikasi di emulator/perangkat, uji navigasi WebView, tautan luar, kembali, kondisi jaringan, banner dan persetujuan UMP. ID iklan produksi jangan diklik sendiri; pakai unit ID uji untuk uji manual.

## Signing dan AAB

Sediakan file lokal `keystore.properties` (tidak masuk Git):

```properties
storeFile=/path/aman/release.jks
storePassword=ISI_LOKAL
keyAlias=ISI_LOKAL
keyPassword=ISI_LOKAL
```

Atau ekspor `KEYSTORE_FILE`, `KEYSTORE_PASSWORD`, `KEY_ALIAS`, `KEY_PASSWORD`. Simpan signing key dan rahasia di password manager/secret CI, bukan di repository. Bangun AAB:

```sh
./build-aab.sh islamic
./build-aab.sh geturnet
./build-aab.sh alhikmahId
./build-aab.sh alhikmahEu
```

AAB berada di `app/build/outputs/bundle/<flavor>Release/`. Unggah ke Internal testing Play Console terlebih dahulu; setiap application ID perlu listing dan konfigurasi store sendiri. APK debug tersedia pada `app/build/outputs/apk/<flavor>/debug/`.

## Catatan rilis

- Perbarui `versionCode` untuk setiap upload.
- Daftarkan keempat application ID pada Firebase/AdMob dan unduh konfigurasi yang sesuai.
- Pastikan `AndroidManifest.xml` menggunakan App ID AdMob yang sesuai dengan akun/varian dan gunakan ID uji pada pengembangan.
- Verifikasi konsen UMP, Data safety, kebijakan privasi, tautan eksternal, dan frekuensi iklan sebelum rilis.
