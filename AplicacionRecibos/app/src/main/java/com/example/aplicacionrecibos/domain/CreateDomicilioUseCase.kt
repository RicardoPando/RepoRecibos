package com.example.aplicacionrecibos.domain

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
