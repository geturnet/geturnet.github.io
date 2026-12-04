import SwiftUI
import FirebaseCore
import GoogleMobileAds
import AppTrackingTransparency

@main
struct GeturnetApp: App {
    init() {
        FirebaseApp.configure()
    }

    var body: some Scene {
        WindowGroup {
            ContentView()
                .task {
                    // Minta izin ATT (iOS 14.5+) sebelum memuat iklan
                    if #available(iOS 14, *) {
                        _ = await ATTrackingManager.requestTrackingAuthorization()
                    }
                    MobileAds.shared.start(completionHandler: nil)
                }
        }
    }
}
