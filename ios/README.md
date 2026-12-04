# ISLAMIC - iOS (WKWebView + AdMob + Firebase Analytics)

Bundle ID: com.sd.freeapp. Project dibuat dengan XcodeGen.

## Langkah (di Mac dengan Xcode)
1. Install XcodeGen: `brew install xcodegen`
2. Dari folder ini jalankan: `xcodegen generate`
3. Buka `Geturnet.xcodeproj`. Xcode akan mengunduh paket SPM (ini butuh beberapa menit).
4. Di Signing & Capabilities, pilih Team Apple Developer kamu.
5. Ganti `GADApplicationIdentifier` di Info.plist dengan App ID iOS dari AdMob.
6. Ganti `bannerAdUnitID` di ContentView.swift dengan ID banner iOS asli.
7. Tambahkan ikon 1024x1024 ke Assets.xcassets/AppIcon.appiconset.
8. Untuk tes: pilih simulator atau iPhone lalu tekan Run.
9. Untuk rilis: Product > Archive, lalu Distribute App > App Store Connect.

## Catatan
- GoogleService-Info.plist sudah disalin dari file yang kamu kirim.
- Tambahkan SKAdNetworkItems di Info.plist sesuai daftar resmi AdMob sebelum rilis.
- Jika `xcodegen generate` gagal, cek versi paket di project.yml.
