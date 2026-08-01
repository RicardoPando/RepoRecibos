package com.example.aplicacionrecibos.domain

import androidx.room.withTransaction
import com.example.aplicacionrecibos.data.AppDatabase
import com.example.aplicacionrecibos.data.entity.TransaccionPago

class RegisterPaymentUseCase(private val db: AppDatabase) {
    suspend operator fun invoke(transaccion: TransaccionPago) {
        // HU-05: Conciliación y mutación de estado mediante transacción atómica
        db.withTransaction {
            db.transaccionPagoDao().insert(transaccion)
            
            val totalPagado = db.transaccionPagoDao().getTotalPaidForRecibo(transaccion.recibolD) ?: 0.0
            val recibo = db.reciboDao().getReciboById(transaccion.recibolD)
            
            if (recibo != null && totalPagado >= recibo.montoTotal) {
                db.reciboDao().updateEstado(transaccion.recibolD, "pagado")
            }
        }
    }
}
