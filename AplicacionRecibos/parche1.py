import os

# Ruta base del proyecto
BASE_DIR = "/mnt/B01E9A2B1E99EB1C/MVCrecibos/RepoRecibos/AplicacionRecibos"
ENTITY_DIR = os.path.join(BASE_DIR, "app/src/main/java/com/example/aplicacionrecibos/data/entity")

# Contenido de Persona.kt
persona_kt = '''package com.example.aplicacionrecibos.data.entity

import androidx.room.Entity
import androidx.room.PrimaryKey

@Entity(tableName = "Persona")
data class Persona(
    @PrimaryKey(autoGenerate = true) val personalD: Int = 0,
    val nombreCompleto: String,
    val telefono: String? = null,
    val email: String? = null,
    val numeroCuenta: String? = null
)
'''

# Contenido de Domicilio.kt
domicilio_kt = '''package com.example.aplicacionrecibos.data.entity

import androidx.room.Entity
import androidx.room.ForeignKey

@Entity(
    tableName = "Domicilio",
    primaryKeys = ["domiciliolD", "propietarioID", "arrendatarioID"],
    foreignKeys = [
        ForeignKey(
            entity = Persona::class,
            parentColumns = ["personalD"],
            childColumns = ["propietarioID"]
        ),
        ForeignKey(
            entity = Persona::class,
            parentColumns = ["personalD"],
            childColumns = ["arrendatarioID"]
        )
    ]
)
data class Domicilio(
    val domiciliolD: Int,
    val propietarioID: Int,
    val arrendatarioID: Int,
    val direccion: String
)
'''

# Contenido de Recibo.kt (incluye el Enum Moneda)
recibo_kt = '''package com.example.aplicacionrecibos.data.entity

import androidx.room.Entity
import androidx.room.ForeignKey
import androidx.room.PrimaryKey

enum class Moneda { PEN, USD }

@Entity(
    tableName = "Recibo",
    foreignKeys = [
        ForeignKey(
            entity = Persona::class,
            parentColumns = ["personalD"],
            childColumns = ["emisorID"]
        ),
        ForeignKey(
            entity = Persona::class,
            parentColumns = ["personalD"],
            childColumns = ["receptorID"]
        )
    ]
)
data class Recibo(
    @PrimaryKey(autoGenerate = true) val recibolD: Int = 0,
    val emisorID: Int,
    val receptorID: Int? = null,
    val fechaEmision: String? = null,
    val periodoConcepto: String? = null,
    val moneda: Moneda,
    val montoTotal: Double,
    var estado: String = "emitido"
)
'''

# Contenido de DetalleRecibo.kt
detalle_recibo_kt = '''package com.example.aplicacionrecibos.data.entity

import androidx.room.Entity
import androidx.room.ForeignKey
import androidx.room.PrimaryKey

@Entity(
    tableName = "DetalleRecibo",
    foreignKeys = [
        ForeignKey(
            entity = Recibo::class,
            parentColumns = ["recibolD"],
            childColumns = ["recibolD"]
        )
    ]
)
data class DetalleRecibo(
    @PrimaryKey(autoGenerate = true) val detalleID: Int = 0,
    val recibolD: Int,
    val descripcion: String,
    val cantidad: Double = 1.0,
    val precioUnitario: Double,
    val subtotal: Double
)
'''

# Contenido de TransaccionPago.kt
transaccion_pago_kt = '''package com.example.aplicacionrecibos.data.entity

import androidx.room.Entity
import androidx.room.ForeignKey
import androidx.room.Index
import androidx.room.PrimaryKey

@Entity(
    tableName = "TransaccionPago",
    foreignKeys = [
        ForeignKey(
            entity = Recibo::class,
            parentColumns = ["recibolD"],
            childColumns = ["recibolD"]
        ),
        ForeignKey(
            entity = Persona::class,
            parentColumns = ["personalD"],
            childColumns = ["pagadorID"]
        ),
        ForeignKey(
            entity = Persona::class,
            parentColumns = ["personalD"],
            childColumns = ["beneficiarioID"]
        )
    ],
    indices = [Index(value = ["numeroOperacion"], unique = true)]
)
data class TransaccionPago(
    @PrimaryKey(autoGenerate = true) val transaccionID: Int = 0,
    val recibolD: Int,
    val pagadorID: Int,
    val beneficiarioID: Int,
    val fechaHora: String? = null,
    val metodoPago: String? = null,
    val numeroOperacion: String,
    val moneda: Moneda,
    val montoPagado: Double,
    val mensajeAdjunto: String? = null
)
'''

# Diccionario de archivos a escribir
archivos = {
    "Persona.kt": persona_kt,
    "Domicilio.kt": domicilio_kt,
    "Recibo.kt": recibo_kt,
    "DetalleRecibo.kt": detalle_recibo_kt,
    "TransaccionPago.kt": transaccion_pago_kt
}

def aplicar_parche():
    if not os.path.exists(ENTITY_DIR):
        print(f"Error: El directorio destino no existe -> {ENTITY_DIR}")
        print("Asegurate de haber creado la estructura base primero.")
        return

    print(f"Aplicando parche en: {ENTITY_DIR}\n")
    for nombre_archivo, contenido in archivos.items():
        ruta_archivo = os.path.join(ENTITY_DIR, nombre_archivo)
        with open(ruta_archivo, "w", encoding="utf-8") as f:
            f.write(contenido)
        print(f"✅ {nombre_archivo} actualizado correctamente.")
    print("\n¡Fase 1 completada! Las entidades de Room han sido configuradas.")

if __name__ == "__main__":
    aplicar_parche()