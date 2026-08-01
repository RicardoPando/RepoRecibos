package com.example.aplicacionrecibos.data.entity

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
