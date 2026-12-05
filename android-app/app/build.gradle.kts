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

    // Setiap varian menghasilkan aplikasi terpisah. Source Kotlin bersama memakai namespace tetap.
    flavorDimensions += "brand"
    productFlavors {
        create("islamic") {
            dimension = "brand"
            applicationId = "com.sd.freeapp"
            resValue("string", "app_name", "ISLAMIC")
        }
        create("geturnet") {
            dimension = "brand"
            applicationId = "io.github.geturnet"
            resValue("string", "app_name", "Geturnet")
        }
        create("alhikmahId") {
            dimension = "brand"
            applicationId = "id.my.alhikmah"
            resValue("string", "app_name", "Alhikmah")
        }
        create("alhikmahEu") {
            dimension = "brand"
            applicationId = "org.eu.alhikmah"
            resValue("string", "app_name", "Alhikmah")
        }
    }

    signingConfigs {
        create("release") {
            val secretFile = rootProject.file("keystore.properties")
            val secret = java.util.Properties().apply {
                if (secretFile.exists()) secretFile.inputStream().use(::load)
            }
            fun secretValue(envName: String, propertyName: String): String? =
                System.getenv(envName) ?: secret.getProperty(propertyName)
            val keyStorePath = secretValue("KEYSTORE_FILE", "storeFile")
            val keyStorePasswordValue = secretValue("KEYSTORE_PASSWORD", "storePassword")
            val aliasValue = secretValue("KEY_ALIAS", "keyAlias")
            val keyPasswordValue = secretValue("KEY_PASSWORD", "keyPassword")
            if (keyStorePath != null) storeFile = rootProject.file(keyStorePath)
            if (keyStorePasswordValue != null) storePassword = keyStorePasswordValue
            if (aliasValue != null) keyAlias = aliasValue
            if (keyPasswordValue != null) keyPassword = keyPasswordValue
        }
    }

    buildTypes {
        release {
            isMinifyEnabled = false
            signingConfig = signingConfigs.getByName("release")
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
    kotlinOptions { jvmTarget = "17" }
}

dependencies {
    implementation("androidx.appcompat:appcompat:1.7.0")
    implementation("com.google.android.material:material:1.12.0")
    implementation("androidx.activity:activity-ktx:1.9.3")
    implementation("com.google.android.gms:play-services-ads:23.6.0")
    implementation("com.google.android.ump:user-messaging-platform:3.1.0")
    implementation(platform("com.google.firebase:firebase-bom:33.7.0"))
    implementation("com.google.firebase:firebase-analytics")
}
