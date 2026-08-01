package com.example.aplicacionrecibos.data.dao

import androidx.room.Dao
import androidx.room.Insert
import androidx.room.Query
import com.example.aplicacionrecibos.data.entity.Persona
import kotlinx.coroutines.flow.Flow

@Dao
interface PersonaDao {

    @Query("SELECT * FROM Persona ORDER BY nombreCompleto ASC")
    fun getAllPersonas(): Flow<List<Persona>>

    @Insert
    suspend fun insert(persona: Persona): Long

    @Query("SELECT * FROM Persona WHERE personalD = :id")
    suspend fun getPersonaById(id: Int): Persona?
}
