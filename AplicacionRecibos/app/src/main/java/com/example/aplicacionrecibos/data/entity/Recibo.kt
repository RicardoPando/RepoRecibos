package com.example.aplicacionrecibos.data.entity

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
