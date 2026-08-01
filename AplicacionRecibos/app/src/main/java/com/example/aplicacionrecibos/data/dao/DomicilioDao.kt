package com.example.aplicacionrecibos.data.dao

import androidx.room.Dao
import androidx.room.Insert
import androidx.room.Query
import com.example.aplicacionrecibos.data.entity.Domicilio
import kotlinx.coroutines.flow.Flow

@Dao
interface DomicilioDao {

    // Sin onConflict explícito: ante una PK compuesta duplicada, Room
    // lanza SQLiteConstraintException (comportamiento esperado por
    // CreateDomicilioUseCase para detectar contratos duplicados).
    @Insert
    suspend fun insert(domicilio: Domicilio)

    @Query("SELECT * FROM Domicilio")
    fun getAllDomicilios(): Flow<List<Domicilio>>
}
