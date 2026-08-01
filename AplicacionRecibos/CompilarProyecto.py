import os
import subprocess
import shutil
from pathlib import Path

# Rutas del proyecto
ruta_base = Path('/mnt/B01E9A2B1E99EB1C/MVCrecibos/RepoRecibos/AplicacionRecibos')
ruta_apk_generado = ruta_base / 'app/build/outputs/apk/debug/app-debug.apk'
ruta_apk_final = ruta_base / 'AplicacionRecibos.apk'

def detectar_sdk_android():
    # Buscar el SDK en las rutas habituales de Linux
    candidatos = [
        Path.home() / "Android/Sdk",
        Path("/opt/android-sdk"),
        Path("/usr/lib/android-sdk")
    ]
    for candidato in candidatos:
        if candidato.exists() and (candidato / "platform-tools").exists():
            return str(candidato)
    return None

def asegurar_local_properties():
    ruta_local_properties = ruta_base / "local.properties"
    if not ruta_local_properties.exists():
        sdk_dir = detectar_sdk_android()
        if sdk_dir:
            linea = f"sdk.dir={sdk_dir}\n"
            ruta_local_properties.write_text(linea, encoding="utf-8")
            print(f"✅ Archivo local.properties creado con el SDK: {sdk_dir}")
        else:
            print("⚠️ No se pudo autodetectar el Android SDK. La compilación podría fallar.")

def asegurar_gradle_properties():
    ruta_properties = ruta_base / "gradle.properties"
    lineas_requeridas = {
        "android.useAndroidX": "true",
        "android.enableJetifier": "true",
    }
    
    contenido_actual = ""
    if ruta_properties.exists():
        contenido_actual = ruta_properties.read_text(encoding="utf-8")

    faltantes = [f"{k}={v}" for k, v in lineas_requeridas.items() if k not in contenido_actual]
    
    if faltantes:
        bloque_nuevo = "\n" + "\n".join(faltantes) + "\n"
        with open(ruta_properties, "a", encoding="utf-8") as f:
            f.write(bloque_nuevo)
        print(f"✅ Propiedades agregadas a gradle.properties: {', '.join(faltantes)}")

def compilar_apk():
    print(f"Iniciando configuración y compilación en:\n{ruta_base}\n")
    
    if not ruta_base.exists():
        print(f"❌ Error: La ruta {ruta_base} no existe.")
        return

    # Preparar el entorno
    asegurar_local_properties()
    asegurar_gradle_properties()

    os.chdir(ruta_base)
    gradlew_path = ruta_base / "gradlew"

    # Verificar o generar el wrapper
    if not gradlew_path.exists():
        print("⚠️ No se encontró 'gradlew'. Intentando generarlo con el 'gradle' del sistema...")
        try:
            # Forzamos la generación del wrapper usando gradle
            subprocess.run(["gradle", "wrapper", "--gradle-version", "8.9"], check=True)
            print("✅ Wrapper de Gradle generado correctamente.")
        except FileNotFoundError:
            print("\n❌ ERROR CRÍTICO: No tienes 'gradlew' en el proyecto ni 'gradle' instalado en tu Pop!_OS.")
            print("Solución recomendada:")
            print("1. Instala gradle ejecutando en tu terminal: sudo apt install gradle")
            print("2. Vuelve a ejecutar este script de Python.")
            return
        except subprocess.CalledProcessError:
            print("\n❌ Falló la generación del wrapper. Revisa tu instalación de Java/Gradle.")
            return

    # Asegurar permisos y compilar
    os.chmod("gradlew", 0o755)
    print("\n▶ Ejecutando: ./gradlew assembleDebug")
    try:
        subprocess.run(["./gradlew", "assembleDebug"], check=True)
        
        # Extraer APK
        if ruta_apk_generado.exists():
            shutil.copy2(ruta_apk_generado, ruta_apk_final)
            print("\n✅ ¡Compilación exitosa! 🚀")
            print(f"El instalador APK está disponible en:\n{ruta_apk_final}")
        else:
            print("\n❌ La compilación terminó, pero no se encontró el archivo APK.")
            
    except subprocess.CalledProcessError as e:
        print(f"\n❌ Error crítico durante la compilación. Código de salida: {e.returncode}")

if __name__ == '__main__':
    compilar_apk()
