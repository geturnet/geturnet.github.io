plugins {
    id("com.android.application")
    id("org.jetbrains.kotlin.android")
    id("com.google.gms.google-services")
}

android {
    namespace = "com.sd.freeapp"
    compileSdk = 35

    defaultConfig {
        applicationId = "com.sd.freeapp"
        minSdk = 24
        targetSdk = 35
        versionCode = 1
        versionName = "1.0"
    }

    buildTypes {
        release {
            isMinifyEnabled = true
            proguardFiles(
                getDefaultProguardFile("proguard-android-optimize.txt"),
                "proguard-rules.pro"
            )
        }
    }

    compileOptions {
        sourceCompatibility = JavaVersion.VERSION_17
        targetCompatibility = JavaVersion.VERSION_17
    }
    kotlinOptions {
        jvmTarget = "17"
    }
}

dependencies {
    implementation("androidx.appcompat:appcompat:<VERSI_TERBARU>")
    implementation("androidx.activity:activity-ktx:<VERSI_TERBARU>")
    implementation("com.google.android.gms:play-services-ads:<VERSI_TERBARU>")
    implementation(platform("com.google.firebase:firebase-bom:<VERSI_TERBARU>"))
    implementation("com.google.firebase:firebase-analytics")
}
