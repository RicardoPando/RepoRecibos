package com.example.aplicacionrecibos.domain

import androidx.room.withTransaction
import com.example.aplicacionrecibos.data.AppDatabase
import com.example.aplicacionrecibos.data.entity.DetalleRecibo

class AddDetalleReciboUseCase(private val db: AppDatabase) {
    suspend operator fun invoke(reciboId: Int, descripcion: String, cantidadIngresada: Double?, precioUnitario: Double) {
        // HU-04: Valor por defecto manejando nulabilidad
        val cantidadFinal = cantidadIngresada ?: 1.0
        
        // Motor matemático aisaldo en la capa de dominio
        val subtotal = cantidadFinal * precioUnitario

        val detalle = DetalleRecibo(
            recibolD = reciboId,
            descripcion = descripcion,
            cantidad = cantidadFinal,
            precioUnitario = precioUnitario,
            subtotal = subtotal
        )

        // Cuadratura Transaccional atómica
        db.withTransaction {
            db.detalleReciboDao().insert(detalle)
            val sumaTotal = db.detalleReciboDao().getSumaSubtotales(reciboId) ?: 0.0
            db.reciboDao().updateMontoTotal(reciboId, sumaTotal)
        }
    }
}
