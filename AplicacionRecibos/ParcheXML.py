import os
import glob

BASE_DIR = "/mnt/B01E9A2B1E99EB1C/MVCrecibos/RepoRecibos/AplicacionRecibos"
RES_DIR = os.path.join(BASE_DIR, "app/src/main/res")

strings_xml = '''<?xml version="1.0" encoding="utf-8"?>
<resources>
    <string name="app_name">AplicacionRecibos</string>
</resources>
'''

themes_xml = '''<?xml version="1.0" encoding="utf-8"?>
<resources>
    <style name="Theme.AplicacionRecibos" parent="Theme.AppCompat.Light.DarkActionBar">
        <item name="colorPrimary">#6200EE</item>
        <item name="colorPrimaryDark">#3700B3</item>
        <item name="colorAccent">#03DAC5</item>
    </style>
</resources>
'''

layout_xml = '''<?xml version="1.0" encoding="utf-8"?>
<FrameLayout xmlns:android="http://schemas.android.com/apk/res/android"
    android:layout_width="match_parent"
    android:layout_height="match_parent">
</FrameLayout>
'''

def reparar_xmls():
    print(f"Reparando archivos XML vacíos en: {RES_DIR}\n")
    
    # 1. Reparar strings.xml
    ruta_strings = os.path.join(RES_DIR, "values/strings.xml")
    if os.path.exists(ruta_strings) and os.path.getsize(ruta_strings) == 0:
        with open(ruta_strings, "w", encoding="utf-8") as f:
            f.write(strings_xml)
        print("✅ values/strings.xml reparado.")

    # 2. Reparar themes.xml
    ruta_themes = os.path.join(RES_DIR, "values/themes.xml")
    if os.path.exists(ruta_themes) and os.path.getsize(ruta_themes) == 0:
        with open(ruta_themes, "w", encoding="utf-8") as f:
            f.write(themes_xml)
        print("✅ values/themes.xml reparado.")

    # 3. Reparar todos los Layouts vacíos
    ruta_layouts = os.path.join(RES_DIR, "layout")
    if os.path.exists(ruta_layouts):
        for filepath in glob.glob(os.path.join(ruta_layouts, "*.xml")):
            if os.path.getsize(filepath) == 0:
                with open(filepath, "w", encoding="utf-8") as f:
                    f.write(layout_xml)
                nombre_archivo = os.path.basename(filepath)
                print(f"✅ layout/{nombre_archivo} reparado.")

    print("\n¡Reparación XML completada!")

if __name__ == "__main__":
    reparar_xmls()