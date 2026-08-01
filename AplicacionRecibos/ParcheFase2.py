import os

BASE_DIR = "/mnt/B01E9A2B1E99EB1C/MVCrecibos/RepoRecibos/AplicacionRecibos"
SRC_DIR = os.path.join(BASE_DIR, "app/src/main/java/com/example/aplicacionrecibos")

# Contenido de Result.kt (Sealed class para manejo de errores)
result_kt = '''package com.example.aplicacionrecibos.util

sealed class Result<out T> {
    data class Success<out T>(val data: T) : Result<T>()
    data class Error(val exception: Exception) : Result<Nothing>()
}

class DuplicateContractException(message: String = "El contrato ya existe") : Exception(message)
'''

# Contenido de PersonaRepository.kt
persona_repo_kt = '''package com.example.aplicacionrecibos.repository

import com.example.aplicacionrecibos.data.dao.PersonaDao
import com.example.aplicacionrecibos.data.entity.Persona
import kotlinx.coroutines.flow.Flow

class PersonaRepository(private val personaDao: PersonaDao) {
    // HU-01: Método genérico sin restricción de roles
    fun getPersonas(): Flow<List<Persona>> = personaDao.getAllPersonas()
}
'''

# Contenido de CreateDomicilioUseCase.kt
create_domicilio_uc_kt = '''package com.example.aplicacionrecibos.domain

import android.database.sqlite.SQLiteConstraintException
import com.example.aplicacionrecibos.data.dao.DomicilioDao
import com.example.aplicacionrecibos.data.entity.Domicilio
import com.example.aplicacionrecibos.util.DuplicateContractException
import com.example.aplicacionrecibos.util.Result

class CreateDomicilioUseCase(private val domicilioDao: DomicilioDao) {
    suspend operator fun invoke(domicilio: Domicilio): Result<Unit> {
        return try {
            domicilioDao.insert(domicilio)
            Result.Success(Unit)
        } catch (e: SQLiteConstraintException) {
            // HU-02: Previene el crash y emite un estado de error manejable
            Result.Error(DuplicateContractException())
        } catch (e: Exception) {
            Result.Error(e)
        }
    }
}
'''

# Contenido de AddDetalleReciboUseCase.kt
add_detalle_uc_kt = '''package com.example.aplicacionrecibos.domain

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
'''

# Contenido de RegisterPaymentUseCase.kt
register_payment_uc_kt = '''package com.example.aplicacionrecibos.domain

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
'''

archivos = {
    "util/Result.kt": result_kt,
    "repository/PersonaRepository.kt": persona_repo_kt,
    "domain/CreateDomicilioUseCase.kt": create_domicilio_uc_kt,
    "domain/AddDetalleReciboUseCase.kt": add_detalle_uc_kt,
    "domain/RegisterPaymentUseCase.kt": register_payment_uc_kt
}

def aplicar_parche():
    print(f"Aplicando parche de Fase 2 en: {SRC_DIR}\n")
    for ruta_relativa, contenido in archivos.items():
        ruta_completa = os.path.join(SRC_DIR, ruta_relativa)
        directorio = os.path.dirname(ruta_completa)
        
        # Crea la carpeta domain y util si no existen
        if not os.path.exists(directorio):
            os.makedirs(directorio, exist_ok=True)
            
        with open(ruta_completa, "w", encoding="utf-8") as f:
            f.write(contenido)
        print(f"✅ Creado/Actualizado: {ruta_relativa}")
    print("\n¡Fase 2 completada! Repositorios y Casos de Uso configurados.")

if __name__ == "__main__":
    aplicar_parche()