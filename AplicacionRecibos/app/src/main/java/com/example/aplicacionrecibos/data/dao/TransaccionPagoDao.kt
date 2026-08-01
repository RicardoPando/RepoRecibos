package com.example.aplicacionrecibos.data.dao

import androidx.room.Dao
import androidx.room.Insert
import androidx.room.Query
import com.example.aplicacionrecibos.data.entity.TransaccionPago

@Dao
interface TransaccionPagoDao {

    @Insert
    suspend fun insert(transaccion: TransaccionPago): Long

    @Query("SELECT SUM(montoPagado) FROM TransaccionPago WHERE recibolD = :reciboId")
    suspend fun getTotalPaidForRecibo(reciboId: Int): Double?
}
