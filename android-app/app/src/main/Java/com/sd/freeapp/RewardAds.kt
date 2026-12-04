package com.sd.freeapp

import android.app.Activity
import com.google.android.gms.ads.AdRequest
import com.google.android.gms.ads.LoadAdError
import com.google.android.gms.ads.rewarded.RewardedAd
import com.google.android.gms.ads.rewarded.RewardedAdLoadCallback

/** Iklan reward "Islamic reward" (3 reward). */
object RewardAds {
    private const val REWARD_UNIT_ID = "ca-app-pub-4549220738609468/8756899244"
    // Uji: "ca-app-pub-3940256099942544/5224354917"

    private var ad: RewardedAd? = null

    fun load(activity: Activity) {
        RewardedAd.load(activity, REWARD_UNIT_ID, AdRequest.Builder().build(),
            object : RewardedAdLoadCallback() {
                override fun onAdLoaded(loaded: RewardedAd) { ad = loaded }
                override fun onAdFailedToLoad(error: LoadAdError) { ad = null }
            })
    }

    /** Tampilkan iklan; onReward dipanggil saat pengguna menyelesaikan iklan. */
    fun show(activity: Activity, onReward: () -> Unit) {
        val current = ad
        if (current == null) { load(activity); return }
        current.show(activity) { onReward() }
        ad = null
        load(activity)
    }
}
