package com.example.aplicacionrecibos.repository

import com.example.aplicacionrecibos.data.dao.PersonaDao
import com.example.aplicacionrecibos.data.entity.Persona
import kotlinx.coroutines.flow.Flow

class PersonaRepository(private val personaDao: PersonaDao) {
    // HU-01: Método genérico sin restricción de roles
    fun getPersonas(): Flow<List<Persona>> = personaDao.getAllPersonas()
}
