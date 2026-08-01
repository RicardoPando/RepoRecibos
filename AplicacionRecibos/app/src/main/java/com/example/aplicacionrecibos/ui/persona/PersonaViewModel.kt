package com.example.aplicacionrecibos.ui.persona

import androidx.lifecycle.ViewModel
import androidx.lifecycle.viewModelScope
import com.example.aplicacionrecibos.repository.PersonaRepository
import kotlinx.coroutines.flow.MutableSharedFlow
import kotlinx.coroutines.flow.MutableStateFlow
import kotlinx.coroutines.flow.asSharedFlow
import kotlinx.coroutines.launch

class PersonaViewModel(private val repository: PersonaRepository) : ViewModel() {
    val nombreCompleto = MutableStateFlow("")
    
    // Evento para instruir al NavController a ejecutar popBackStack()
    private val _navigationEvent = MutableSharedFlow<Unit>()
    val navigationEvent = _navigationEvent.asSharedFlow()

    fun guardarPersona() {
        val nombre = nombreCompleto.value
        if (nombre.isNotBlank()) {
            viewModelScope.launch {
                // Lógica de persistencia en repositorio aquí
                _navigationEvent.emit(Unit)
            }
        }
    }
}
