package com.example.aplicacionrecibos.data.entity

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
