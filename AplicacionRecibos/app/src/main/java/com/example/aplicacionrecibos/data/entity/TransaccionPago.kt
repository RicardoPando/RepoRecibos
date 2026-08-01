package com.example.aplicacionrecibos.data.entity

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
