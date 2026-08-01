package com.example.aplicacionrecibos.data

import androidx.room.Database
import androidx.room.RoomDatabase
import com.example.aplicacionrecibos.data.dao.DetalleReciboDao
import com.example.aplicacionrecibos.data.dao.DomicilioDao
import com.example.aplicacionrecibos.data.dao.PersonaDao
import com.example.aplicacionrecibos.data.dao.ReciboDao
import com.example.aplicacionrecibos.data.dao.TransaccionPagoDao
import com.example.aplicacionrecibos.data.entity.DetalleRecibo
import com.example.aplicacionrecibos.data.entity.Domicilio
import com.example.aplicacionrecibos.data.entity.Persona
import com.example.aplicacionrecibos.data.entity.Recibo
import com.example.aplicacionrecibos.data.entity.TransaccionPago

@Database(
    entities = [
        Persona::class,
        Domicilio::class,
        Recibo::class,
        DetalleRecibo::class,
        TransaccionPago::class
    ],
    version = 1,
    exportSchema = false
)
abstract class AppDatabase : RoomDatabase() {
    abstract fun personaDao(): PersonaDao
    abstract fun domicilioDao(): DomicilioDao
    abstract fun reciboDao(): ReciboDao
    abstract fun detalleReciboDao(): DetalleReciboDao
    abstract fun transaccionPagoDao(): TransaccionPagoDao
}
