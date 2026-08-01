import os

BASE_DIR = "/mnt/B01E9A2B1E99EB1C/MVCrecibos/RepoRecibos/AplicacionRecibos"
NAV_GRAPH = os.path.join(BASE_DIR, "app", "src", "main", "res", "navigation", "nav_graph.xml")

nav_graph_content = '''<?xml version="1.0" encoding="utf-8"?>
<navigation xmlns:android="http://schemas.android.com/apk/res/android"
    xmlns:app="http://schemas.android.com/apk/res-auto"
    xmlns:tools="http://schemas.android.com/tools"
    android:id="@+id/nav_graph"
    app:startDestination="@id/dashboardFragment">

    <!-- Pantalla inicial (Solución al error AAPT: resource id/dashboardFragment not found) -->
    <fragment
        android:id="@+id/dashboardFragment"
        android:name="com.example.aplicacionrecibos.ui.dashboard.DashboardFragment"
        android:label="Dashboard"
        tools:layout="@layout/fragment_dashboard" />

    <!-- Workflow A: Registro de Actores -->
    <fragment android:id="@+id/personaListFragment" android:name="com.example.aplicacionrecibos.ui.persona.PersonaListFragment">
        <action android:id="@+id/action_to_personaForm" app:destination="@id/personaFormFragment" />
    </fragment>
    <fragment android:id="@+id/personaFormFragment" android:name="com.example.aplicacionrecibos.ui.persona.PersonaFormFragment" />

    <!-- Workflow B: Vinculación Contractual -->
    <fragment android:id="@+id/domicilioListFragment" android:name="com.example.aplicacionrecibos.ui.domicilio.DomicilioListFragment">
        <action android:id="@+id/action_to_domicilioForm" app:destination="@id/domicilioFormFragment" />
    </fragment>
    <fragment android:id="@+id/domicilioFormFragment" android:name="com.example.aplicacionrecibos.ui.domicilio.DomicilioFormFragment" />

    <!-- Workflow C & D: Emisión de Comprobantes y Liquidación -->
    <fragment android:id="@+id/reciboListFragment" android:name="com.example.aplicacionrecibos.ui.recibo.ReciboListFragment">
        <action android:id="@+id/action_to_reciboForm" app:destination="@id/reciboFormFragment" />
    </fragment>

    <fragment android:id="@+id/reciboFormFragment" android:name="com.example.aplicacionrecibos.ui.recibo.ReciboFormFragment">
        <action android:id="@+id/action_to_reciboDetail" app:destination="@id/reciboDetailFragment" />
    </fragment>

    <fragment android:id="@+id/reciboDetailFragment" android:name="com.example.aplicacionrecibos.ui.recibo.ReciboDetailFragment">
        <!-- SafeArg para inyectar el ID del recibo generado -->
        <argument android:name="reciboId" app:argType="integer" />
        <action android:id="@+id/action_to_transaccionForm" app:destination="@id/transaccionFormFragment" />
    </fragment>

    <fragment android:id="@+id/transaccionFormFragment" android:name="com.example.aplicacionrecibos.ui.transaccion.TransaccionFormFragment">
        <!-- SafeArg inyectado hacia la transacción -->
        <argument android:name="reciboId" app:argType="integer" />
    </fragment>

</navigation>
'''

def aplicar_parche_dashboard():
    print(f"Aplicando parche de nav_graph.xml (dashboardFragment) en: {NAV_GRAPH}\n")

    if not os.path.exists(NAV_GRAPH):
        print(f"❌ No se encontró el archivo: {NAV_GRAPH}")
        return

    with open(NAV_GRAPH, "w", encoding="utf-8") as f:
        f.write(nav_graph_content)

    print("✅ nav_graph.xml actualizado: se agregó el nodo <fragment> faltante para @id/dashboardFragment")
    print("\n⚠️  Nota: DashboardFragment.kt está vacío en el proyecto actual.")
    print("   Una vez resuelto este error de recursos, la compilación probablemente")
    print("   falle a nivel Kotlin (clase DashboardFragment sin definir).")
    print("   Avisame si querés que también genere el contenido de esa clase.")

if __name__ == "__main__":
    aplicar_parche_dashboard()
