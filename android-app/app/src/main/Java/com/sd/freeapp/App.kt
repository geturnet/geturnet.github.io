package com.sd.freeapp

import android.app.Application
import com.google.android.gms.ads.MobileAds

class App : Application() {
    override fun onCreate() {
        super.onCreate()
        // Inisialisasi AdMob sekali saat aplikasi dibuka
        MobileAds.initialize(this) {}
    }
}
