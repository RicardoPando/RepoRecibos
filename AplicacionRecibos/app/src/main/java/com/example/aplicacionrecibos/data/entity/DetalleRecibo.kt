package com.example.aplicacionrecibos.data.entity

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
