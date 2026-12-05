# Geturnet — web dan aplikasi ISLAMIC

Repositori situs statis Geturnet serta aplikasi Android/iOS berbasis WebView.

## Akses cepat

- [Buka situs / Deploy](https://geturnet.github.io/) — membuka versi situs yang sudah diterbitkan; tombol ini tidak memicu deployment baru.
- [Clone repositori](https://github.com/geturnet/geturnet.github.io.git): `git clone https://github.com/geturnet/geturnet.github.io.git`
- [Buka kode sumber di GitHub](https://github.com/geturnet/geturnet.github.io)
- [Unduh ZIP repositori](https://github.com/geturnet/geturnet.github.io/archive/refs/heads/main.zip)
- [Halaman tombol akses proyek](https://geturnet.github.io/deploy.html)

## Web

Generator Python `build.py` membaca konten dari `articles2.py` dan `articles3.py`, lalu membuat halaman statis. Jalankan:

```sh
python3 build.py
python3 -m http.server 8000
```

Buka `http://localhost:8000` untuk uji lokal. Sebelum deploy, pastikan konfigurasi iklan, kebijakan privasi, tautan, dan detail redaksi sudah benar.

## Android

Proyek Android berada di `android-app/`. Buka folder itu menggunakan Android Studio, sinkronkan Gradle, lalu jalankan build debug. Skrip `build-apk.sh` dan `build-aab.sh` tersedia di folder tersebut. Gunakan ID iklan uji selama pengembangan; konfigurasi signing release harus diberikan lewat `keystore.properties` lokal atau variabel lingkungan.

## iOS

Proyek XcodeGen berada di `ios/`. Pada macOS dengan Xcode, jalankan `brew install xcodegen`, kemudian dari folder `ios/` jalankan `xcodegen generate` dan buka `Geturnet.xcodeproj`. Signing, identitas AdMob iOS, serta ikon aplikasi harus dikonfigurasi sebelum rilis.

## Firebase Hosting

Jalankan `python3 build.py`, kemudian `firebase deploy --only hosting` setelah login Firebase CLI dan verifikasi site/project yang dituju. Jangan menaruh token deploy atau kata sandi signing dalam repository.

## Keamanan dan privasi

Jangan commit keystore, kata sandi, token CI, atau kredensial deploy. Batasi Firebase API key lewat Google Cloud Console. Lengkapi Data safety Play Console dan App Privacy App Store Connect sesuai SDK yang benar-benar dipakai. Jangan pernah mengklik iklan produksi sendiri.
