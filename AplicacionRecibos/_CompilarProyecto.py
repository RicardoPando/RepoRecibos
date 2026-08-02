import os

BASE_DIR = "/mnt/B01E9A2B1E99EB1C/MVCrecibos/RepoRecibos/AplicacionRecibos"
JAVA_DIR = os.path.join(BASE_DIR, "app", "src", "main", "java", "com", "example", "aplicacionrecibos")
RES_DIR = os.path.join(BASE_DIR, "app", "src", "main", "res")
MANIFEST_DIR = os.path.join(BASE_DIR, "app", "src", "main")

MAIN_ACTIVITY = os.path.join(JAVA_DIR, "MainActivity.kt")
ACTIVITY_MAIN_XML = os.path.join(RES_DIR, "layout", "activity_main.xml")
MANIFEST = os.path.join(MANIFEST_DIR, "AndroidManifest.xml")


# -------------------------------------------------------------------------
# 1) MainActivity.kt (estaba vacío -> ClassNotFoundException al abrir la app)
# -------------------------------------------------------------------------
main_activity_kt = '''package com.example.aplicacionrecibos

import android.os.Bundle
import androidx.appcompat.app.AppCompatActivity

class MainActivity : AppCompatActivity() {
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        setContentView(R.layout.activity_main)
        // El NavHostFragment definido en activity_main.xml se encarga de
        // mostrar el nav_graph (dashboardFragment como pantalla inicial).
    }
}
'''

# -------------------------------------------------------------------------
# 2) activity_main.xml (estaba vacío -> no había dónde alojar el nav_graph)
# -------------------------------------------------------------------------
activity_main_xml = '''<?xml version="1.0" encoding="utf-8"?>
<androidx.fragment.app.FragmentContainerView xmlns:android="http://schemas.android.com/apk/res/android"
    xmlns:app="http://schemas.android.com/apk/res-auto"
    android:id="@+id/nav_host_fragment"
    android:name="androidx.navigation.fragment.NavHostFragment"
    android:layout_width="match_parent"
    android:layout_height="match_parent"
    app:defaultNavHost="true"
    app:navGraph="@navigation/nav_graph" />
'''

# -------------------------------------------------------------------------
# 3) AndroidManifest.xml: faltaba android:theme -> AppCompatActivity
#    crashea con "You need to use a Theme.AppCompat theme" si no está.
# -------------------------------------------------------------------------
android_manifest_xml = '''<?xml version="1.0" encoding="utf-8"?>
<manifest xmlns:android="http://schemas.android.com/apk/res/android">
    <application
        android:allowBackup="true"
        android:supportsRtl="true"
        android:theme="@style/Theme.AplicacionRecibos">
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

ARCHIVOS = {
    MAIN_ACTIVITY: main_activity_kt,
    ACTIVITY_MAIN_XML: activity_main_xml,
    MANIFEST: android_manifest_xml,
}


def aplicar_parche_main_activity():
    print(f"Aplicando parche de arranque (MainActivity) en: {BASE_DIR}\n")

    for ruta, contenido in ARCHIVOS.items():
        os.makedirs(os.path.dirname(ruta), exist_ok=True)
        nuevo = not os.path.exists(ruta)
        with open(ruta, "w", encoding="utf-8") as f:
            f.write(contenido)
        etiqueta = "creado" if nuevo else "reparado"
        print(f"✅ {os.path.relpath(ruta, BASE_DIR)} ({etiqueta})")

    print("\n¡Parche aplicado! La app ya debería abrir y mostrar el Dashboard.")
    print("⚠️  Nota: DashboardFragment.kt (y el resto de Fragments) siguen")
    print("   vacíos, así que vas a ver una pantalla en blanco. Avisame")
    print("   cuando quieras que implemente esa capa de UI.")


if __name__ == "__main__":
    aplicar_parche_main_activity()