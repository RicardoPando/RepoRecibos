import os

# Ruta destino solicitada
BASE_DIR = "/home/rpando/Escritorio/MVCrecibos/RepoRecibos/AplicacionRecibos"

# Estructura de archivos inspirada en BalanZ (MVVM, Room) adaptada a los requerimientos del PDF
estructura = [
    # Entidades de Dominio
    "app/src/main/java/com/example/aplicacionrecibos/data/entity/Persona.kt",
    "app/src/main/java/com/example/aplicacionrecibos/data/entity/Domicilio.kt",
    "app/src/main/java/com/example/aplicacionrecibos/data/entity/Recibo.kt",
    "app/src/main/java/com/example/aplicacionrecibos/data/entity/DetalleRecibo.kt",
    "app/src/main/java/com/example/aplicacionrecibos/data/entity/TransaccionPago.kt",
    
    # Capa de Acceso a Datos (DAOs) y Database
    "app/src/main/java/com/example/aplicacionrecibos/data/AppDatabase.kt",
    "app/src/main/java/com/example/aplicacionrecibos/data/dao/PersonaDao.kt",
    "app/src/main/java/com/example/aplicacionrecibos/data/dao/DomicilioDao.kt",
    "app/src/main/java/com/example/aplicacionrecibos/data/dao/ReciboDao.kt",
    "app/src/main/java/com/example/aplicacionrecibos/data/dao/TransaccionPagoDao.kt",
    
    # Repositorios
    "app/src/main/java/com/example/aplicacionrecibos/repository/PersonaRepository.kt",
    "app/src/main/java/com/example/aplicacionrecibos/repository/DomicilioRepository.kt",
    "app/src/main/java/com/example/aplicacionrecibos/repository/ReciboRepository.kt",
    "app/src/main/java/com/example/aplicacionrecibos/repository/TransaccionRepository.kt",
    
    # UI - Módulo 1: Dashboard
    "app/src/main/java/com/example/aplicacionrecibos/ui/dashboard/DashboardFragment.kt",
    "app/src/main/java/com/example/aplicacionrecibos/ui/dashboard/DashboardViewModel.kt",
    
    # UI - Módulo 2: Directorio (Personas)
    "app/src/main/java/com/example/aplicacionrecibos/ui/persona/PersonaListFragment.kt",
    "app/src/main/java/com/example/aplicacionrecibos/ui/persona/PersonaFormFragment.kt",
    "app/src/main/java/com/example/aplicacionrecibos/ui/persona/PersonaDetailFragment.kt",
    "app/src/main/java/com/example/aplicacionrecibos/ui/persona/PersonaViewModel.kt",
    
    # UI - Módulo 3: Arrendamientos (Domicilios)
    "app/src/main/java/com/example/aplicacionrecibos/ui/domicilio/DomicilioListFragment.kt",
    "app/src/main/java/com/example/aplicacionrecibos/ui/domicilio/DomicilioFormFragment.kt",
    "app/src/main/java/com/example/aplicacionrecibos/ui/domicilio/DomicilioDetailFragment.kt",
    "app/src/main/java/com/example/aplicacionrecibos/ui/domicilio/DomicilioViewModel.kt",
    
    # UI - Módulo 4: Facturación (Recibos y Detalles)
    "app/src/main/java/com/example/aplicacionrecibos/ui/recibo/ReciboListFragment.kt",
    "app/src/main/java/com/example/aplicacionrecibos/ui/recibo/ReciboFormFragment.kt",
    "app/src/main/java/com/example/aplicacionrecibos/ui/recibo/ReciboDetailFragment.kt",
    "app/src/main/java/com/example/aplicacionrecibos/ui/recibo/DetalleReciboFormFragment.kt",
    "app/src/main/java/com/example/aplicacionrecibos/ui/recibo/ReciboViewModel.kt",
    
    # UI - Módulo 5: Caja (Transacciones)
    "app/src/main/java/com/example/aplicacionrecibos/ui/transaccion/TransaccionListFragment.kt",
    "app/src/main/java/com/example/aplicacionrecibos/ui/transaccion/TransaccionFormFragment.kt",
    "app/src/main/java/com/example/aplicacionrecibos/ui/transaccion/TransaccionViewModel.kt",
    
    # Main Activity & Utils
    "app/src/main/java/com/example/aplicacionrecibos/MainActivity.kt",
    "app/src/main/java/com/example/aplicacionrecibos/util/CurrencyUtils.kt",
    
    # Layouts XML para todas las vistas detalladas en el documento
    "app/src/main/res/layout/activity_main.xml",
    "app/src/main/res/layout/fragment_dashboard.xml",
    "app/src/main/res/layout/fragment_persona_list.xml",
    "app/src/main/res/layout/fragment_persona_form.xml",
    "app/src/main/res/layout/fragment_persona_detail.xml",
    "app/src/main/res/layout/fragment_domicilio_list.xml",
    "app/src/main/res/layout/fragment_domicilio_form.xml",
    "app/src/main/res/layout/fragment_domicilio_detail.xml",
    "app/src/main/res/layout/fragment_recibo_list.xml",
    "app/src/main/res/layout/fragment_recibo_form.xml",
    "app/src/main/res/layout/fragment_recibo_detail.xml",
    "app/src/main/res/layout/fragment_detalle_recibo_form.xml",
    "app/src/main/res/layout/fragment_transaccion_list.xml",
    "app/src/main/res/layout/fragment_transaccion_form.xml",
    
    # Navigation Graph & Recursos Base
    "app/src/main/res/navigation/nav_graph.xml",
    "app/src/main/res/values/strings.xml",
    "app/src/main/res/values/themes.xml",
    
    # Archivos de Construcción y Configuración (Gradle)
    "app/build.gradle.kts",
    "build.gradle.kts",
    "settings.gradle.kts",
    ".gitignore"
]

def crear_estructura(base_path, archivos):
    print(f"Iniciando la creacion del proyecto en:\n{base_path}\n")
    creados = 0
    for archivo in archivos:
        ruta_completa = os.path.join(base_path, archivo)
        directorio = os.path.dirname(ruta_completa)
        
        # Crear directorios si no existen
        if not os.path.exists(directorio):
            os.makedirs(directorio, exist_ok=True)
        
        # Crear archivo vacío
        if not os.path.exists(ruta_completa):
            with open(ruta_completa, "w", encoding="utf-8") as f:
                pass
            creados += 1
            print(f"[CREADO] {archivo}")
        else:
            print(f"[OMITIDO] {archivo} (ya existe)")
            
    print(f"\nProceso completado. Se generaron {creados} archivos con sus respectivas rutas.")

if __name__ == "__main__":
    crear_estructura(BASE_DIR, estructura)
