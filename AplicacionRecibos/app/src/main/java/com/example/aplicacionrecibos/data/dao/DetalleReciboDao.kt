package com.example.aplicacionrecibos.data.dao

import androidx.room.Dao
import androidx.room.Insert
import androidx.room.Query
import com.example.aplicacionrecibos.data.entity.DetalleRecibo

@Dao
interface DetalleReciboDao {

    @Insert
    suspend fun insert(detalle: DetalleRecibo): Long

    @Query("SELECT * FROM DetalleRecibo WHERE recibolD = :reciboId")
    suspend fun getDetallesByRecibo(reciboId: Int): List<DetalleRecibo>

    @Query("SELECT SUM(subtotal) FROM DetalleRecibo WHERE recibolD = :reciboId")
    suspend fun getSumaSubtotales(reciboId: Int): Double?
}
