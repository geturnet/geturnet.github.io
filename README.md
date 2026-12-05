# Geturnet — web dan aplikasi ISLAMIC

Repositori situs statis Geturnet serta aplikasi Android/iOS berbasis WebView.

## Akses cepat

- [Buka situs yang sudah diterbitkan](https://geturnet.github.io/)
- [Halaman tombol akses proyek](https://geturnet.github.io/deploy.html) — buka situs/repo, salin perintah clone, atau unduh ZIP. Tombol tersebut bukan pemicu deployment.
- Clone: `git clone https://github.com/geturnet/geturnet.github.io.git`
- [Buka kode sumber di GitHub](https://github.com/geturnet/geturnet.github.io)
- [Unduh ZIP branch utama](https://github.com/geturnet/geturnet.github.io/archive/refs/heads/main.zip)

## Web

Generator Python `build.py` membaca konten dari `articles2.py` dan `articles3.py`, lalu membuat halaman statis. Jalankan `python3 build.py`, lalu uji dengan `python3 -m http.server 8000`. Untuk Firebase Hosting, login Firebase CLI dan jalankan `firebase deploy --only hosting` setelah memastikan proyek/site tujuan.

## Android

Proyek berada di `android-app/`. Varian paket: `com.sd.freeapp` (islamic), `io.github.geturnet` (geturnet), `id.my.alhikmah` (alhikmahId), dan `org.eu.alhikmah` (alhikmahEu). Instruksi konfigurasi Firebase per application ID, build APK/AAB, dan signing ada di `android-app/README.md`. Build tester melalui `android-app/build-apk.sh <flavor>`; AAB release melalui `android-app/build-aab.sh <flavor>`.

## iOS

Proyek XcodeGen ada di `ios/`. Pada macOS, pasang XcodeGen, jalankan `xcodegen generate` dari folder tersebut, buka project di Xcode, atur signing, lalu uji melalui simulator/perangkat. Archive dan distribusikan ke App Store Connect/TestFlight setelah ID iklan, ikon, dan konfigurasi Firebase diverifikasi.

## Keamanan dan privasi

Jangan commit keystore, kata sandi, token CI, atau kredensial deploy. Batasi Firebase API key lewat Google Cloud Console. Lengkapi Data safety Play Console dan App Privacy App Store Connect sesuai SDK yang benar-benar dipakai. Jangan pernah mengklik iklan produksi sendiri.
