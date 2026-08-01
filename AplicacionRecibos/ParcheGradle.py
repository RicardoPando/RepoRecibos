import os

BASE_DIR = "/mnt/B01E9A2B1E99EB1C/MVCrecibos/RepoRecibos/AplicacionRecibos"

settings_gradle = '''pluginManagement {
    repositories {
        google()
        mavenCentral()
        gradlePluginPortal()
    }
}
dependencyResolutionManagement {
    repositoriesMode.set(RepositoriesMode.FAIL_ON_PROJECT_REPOS)
    repositories {
        google()
        mavenCentral()
    }
}
rootProject.name = "AplicacionRecibos"
include(":app")
'''

root_build_gradle = '''plugins {
    id("com.android.application") version "8.1.1" apply false
    id("org.jetbrains.kotlin.android") version "1.9.0" apply false
}
'''

app_build_gradle = '''plugins {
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
}
'''

manifest_xml = '''<?xml version="1.0" encoding="utf-8"?>
<manifest xmlns:android="http://schemas.android.com/apk/res/android">
    <application
        android:allowBackup="true"
        android:supportsRtl="true">
        <activity
            android:name=".MainActivity"
            android:exported="true">
            <intent-filter>
                <action android:name="android.intent.action.MAIN" />
                <category android:name="android.intent.category.LAUNCHER" />
            </intent-filter>
        </activity>
    </application>
</manifest>
'''

archivos = {
    "settings.gradle.kts": settings_gradle,
    "build.gradle.kts": root_build_gradle,
    "app/build.gradle.kts": app_build_gradle,
    "app/src/main/AndroidManifest.xml": manifest_xml
}

def aplicar_configuracion():
    print(f"Aplicando configuración de Gradle en: {BASE_DIR}\n")
    for ruta_relativa, contenido in archivos.items():
        ruta_completa = os.path.join(BASE_DIR, ruta_relativa)
        directorio = os.path.dirname(ruta_completa)
        
        if directorio and not os.path.exists(directorio):
            os.makedirs(directorio, exist_ok=True)
            
        with open(ruta_completa, "w", encoding="utf-8") as f:
            f.write(contenido)
        print(f"✅ Archivo configurado: {ruta_relativa}")
    print("\n¡Configuración inyectada! Ahora Gradle reconocerá el módulo :app.")

if __name__ == "__main__":
    aplicar_configuracion()