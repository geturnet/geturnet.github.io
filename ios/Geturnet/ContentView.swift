import SwiftUI

struct ContentView: View {
    @State private var isLoading = false

    private let siteURL = URL(string: "https://geturnet.github.io/")!

    // Saat pengembangan pakai ID uji iOS ini. Ganti dengan ID banner iOS asli sebelum rilis.
    private let bannerAdUnitID = "ca-app-pub-3940256099942544/2934735716"

    var body: some View {
        VStack(spacing: 0) {
            ZStack {
                WebView(url: siteURL, isLoading: $isLoading)
                if isLoading {
                    ProgressView()
                }
            }
            BannerAdView(adUnitID: bannerAdUnitID)
                .frame(height: 50)
        }
    }
}

#Preview {
    ContentView()
}
