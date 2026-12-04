package com.sd.freeapp

import android.content.Intent
import android.graphics.Bitmap
import android.os.Bundle
import android.view.View
import android.webkit.WebChromeClient
import android.webkit.WebResourceError
import android.webkit.WebResourceRequest
import android.webkit.WebSettings
import android.webkit.WebView
import android.webkit.WebViewClient
import android.widget.FrameLayout
import android.widget.ProgressBar
import androidx.activity.OnBackPressedCallback
import androidx.appcompat.app.AppCompatActivity
import com.google.android.gms.ads.AdRequest
import com.google.android.gms.ads.AdSize
import com.google.android.gms.ads.AdView

class MainActivity : AppCompatActivity() {

    private val siteUrl = "https://geturnet.github.io/"
    private val siteHost = "geturnet.github.io"

    // ID unit iklan asli dari dasbor AdMob
    private val bannerUnitId = "ca-app-pub-4549220738609468/8330224343"
    // Saat pengembangan, pakai ID uji ini agar tidak melanggar kebijakan AdMob:
    // private val bannerUnitId = "ca-app-pub-3940256099942544/6300978111"

    private lateinit var webView: WebView
    private lateinit var progress: ProgressBar
    private var adView: AdView? = null

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        setContentView(R.layout.activity_main)

        progress = findViewById(R.id.progress)
        webView = findViewById(R.id.webview)

        webView.settings.apply {
            javaScriptEnabled = true
            domStorageEnabled = true // dibutuhkan localStorage (tema gelap)
            cacheMode = WebSettings.LOAD_DEFAULT
            // Penanda agar halaman web tahu ini berjalan di aplikasi
            userAgentString = "$userAgentString GeturnetApp/1.0"
        }

        webView.webViewClient = object : WebViewClient() {
            override fun shouldOverrideUrlLoading(view: WebView, request: WebResourceRequest): Boolean {
                val uri = request.url
                // Tetap di dalam situs; tautan luar dibuka di browser
                if (uri.host == siteHost || uri.scheme == "about") return false
                startActivity(Intent(Intent.ACTION_VIEW, uri))
                return true
            }

            override fun onPageStarted(view: WebView, url: String?, favicon: Bitmap?) {
                progress.visibility = View.VISIBLE
            }

            override fun onPageFinished(view: WebView, url: String?) {
                progress.visibility = View.GONE
            }

            override fun onReceivedError(
                view: WebView, request: WebResourceRequest, error: WebResourceError
            ) {
                if (request.isForMainFrame) {
                    view.loadData(
                        "<html><body style='font-family:sans-serif;text-align:center;padding:40px'>" +
                            "<h3>Tidak dapat memuat halaman</h3><p>Periksa koneksi internet Anda.</p>" +
                            "</body></html>",
                        "text/html", "utf-8"
                    )
                }
            }
        }

        webView.webChromeClient = object : WebChromeClient() {
            override fun onProgressChanged(view: WebView, newProgress: Int) {
                progress.progress = newProgress
            }
        }

        onBackPressedDispatcher.addCallback(this, object : OnBackPressedCallback(true) {
            override fun handleOnBackPressed() {
                if (webView.canGoBack()) webView.goBack() else finish()
            }
        })

        loadBanner()

        if (savedInstanceState == null) webView.loadUrl(siteUrl)
        else webView.restoreState(savedInstanceState)
    }

    private fun loadBanner() {
        val container = findViewById<FrameLayout>(R.id.bannerContainer)
        val view = AdView(this).apply {
            setAdSize(AdSize.BANNER)
            adUnitId = bannerUnitId
        }
        container.addView(view)
        view.loadAd(AdRequest.Builder().build())
        adView = view
    }

    override fun onSaveInstanceState(outState: Bundle) {
        super.onSaveInstanceState(outState)
        webView.saveState(outState)
    }

    override fun onPause() {
        adView?.pause()
        super.onPause()
    }

    override fun onResume() {
        super.onResume()
        adView?.resume()
    }

    override fun onDestroy() {
        adView?.destroy()
        webView.destroy()
        super.onDestroy()
    }
}
