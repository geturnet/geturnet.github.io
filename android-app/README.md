# ISLAMIC - Android (WebView + AdMob + Firebase Analytics)

Paket: com.sd.freeapp. Dibuka dengan Android Studio (Hedgehog atau lebih baru).

## Langkah
1. Buka folder ini (android/) di Android Studio.
2. Tunggu Gradle sync selesai. Jika diminta, terima Gradle wrapper yang dibuat Android Studio.
3. Build > Build APK(s) untuk tes (debug).
4. Untuk rilis: Build > Generate Signed App Bundle / APK.

## Isi penting
- app/google-services.json : konfigurasi Firebase (jangan commit ke repo publik).
- MainActivity.kt          : WebView geturnet.github.io + banner AdMob.
- RewardAds.kt             : iklan reward (ID 8756899244).
- App.kt                   : inisialisasi AdMob.

## Sebelum rilis
- Pastikan ID iklan asli dipakai (bukan ID uji).
- Naikkan versionCode setiap upload baru ke Play Console.
- Versi library di build.gradle.kts dipilih stabil; boleh diperbarui ke versi terbaru dari dokumentasi resmi.
