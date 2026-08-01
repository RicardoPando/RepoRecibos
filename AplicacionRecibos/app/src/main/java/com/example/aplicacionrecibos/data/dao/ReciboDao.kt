package com.example.aplicacionrecibos.data.dao

import androidx.room.Dao
import androidx.room.Insert
import androidx.room.Query
import com.example.aplicacionrecibos.data.entity.Recibo
import kotlinx.coroutines.flow.Flow

@Dao
interface ReciboDao {

    @Insert
    suspend fun insert(recibo: Recibo): Long

    @Query("SELECT * FROM Recibo WHERE recibolD = :reciboId")
    suspend fun getReciboById(reciboId: Int): Recibo?

    @Query("SELECT * FROM Recibo ORDER BY recibolD DESC")
    fun getAllRecibos(): Flow<List<Recibo>>

    @Query("UPDATE Recibo SET montoTotal = :monto WHERE recibolD = :reciboId")
    suspend fun updateMontoTotal(reciboId: Int, monto: Double)

    @Query("UPDATE Recibo SET estado = :estado WHERE recibolD = :reciboId")
    suspend fun updateEstado(reciboId: Int, estado: String)
}
