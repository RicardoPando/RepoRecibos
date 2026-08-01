import os

BASE_DIR = "/mnt/B01E9A2B1E99EB1C/MVCrecibos/RepoRecibos/AplicacionRecibos"
APP_BUILD_GRADLE = os.path.join(BASE_DIR, "app", "build.gradle.kts")

app_build_gradle_content = '''plugins {
    id("com.android.application")
    id("org.jetbrains.kotlin.android")
}

android {
    namespace = "com.example.aplicacionrecibos"
    compileSdk = 34

    defaultConfig {
        applicationId = "com.example.aplicacionrecibos"
        minSdk = 24
        targetSdk = 34
        versionCode = 1
        versionName = "1.0"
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
    implementation("androidx.core:core-ktx:1.12.0")
    implementation("androidx.appcompat:appcompat:1.6.1")
    implementation("com.google.android.material:material:1.10.0")
    
    // Room
    implementation("androidx.room:room-runtime:2.6.1")
    implementation("androidx.room:room-ktx:2.6.1")
    
    // Navigation Component (Solución al error AAPT)
    implementation("androidx.navigation:navigation-fragment-ktx:2.7.7")
    implementation("androidx.navigation:navigation-ui-ktx:2.7.7")
}
'''

def aplicar_dependencias_navegacion():
    print(f"Aplicando parche de dependencias de Navegación en: {APP_BUILD_GRADLE}\n")
    with open(APP_BUILD_GRADLE, "w", encoding="utf-8") as f:
        f.write(app_build_gradle_content)
    print("✅ Dependencias actualizadas en app/build.gradle.kts")

if __name__ == "__main__":
    aplicar_dependencias_navegacion()