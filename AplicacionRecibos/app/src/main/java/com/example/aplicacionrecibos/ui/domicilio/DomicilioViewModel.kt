package com.example.aplicacionrecibos.ui.domicilio

import androidx.lifecycle.ViewModel
import androidx.lifecycle.viewModelScope
import com.example.aplicacionrecibos.data.entity.Persona
import com.example.aplicacionrecibos.domain.CreateDomicilioUseCase
import com.example.aplicacionrecibos.repository.PersonaRepository
import com.example.aplicacionrecibos.util.Result
import kotlinx.coroutines.flow.*
import kotlinx.coroutines.launch

class DomicilioViewModel(
    private val personaRepository: PersonaRepository,
    private val createDomicilioUseCase: CreateDomicilioUseCase
) : ViewModel() {

    // Workflow B: StateFlow para selectores
    val personasDisponibles: StateFlow<List<Persona>> = personaRepository.getPersonas()
        .stateIn(viewModelScope, SharingStarted.Lazily, emptyList())

    private val _uiEvent = MutableSharedFlow<String>()
    val uiEvent = _uiEvent.asSharedFlow()
    
    private val _navEvent = MutableSharedFlow<Unit>()
    val navEvent = _navEvent.asSharedFlow()

    fun guardarContrato(domicilio: com.example.aplicacionrecibos.data.entity.Domicilio) {
        viewModelScope.launch {
            when (val result = createDomicilioUseCase(domicilio)) {
                // Éxito: Retorno a lista
                is Result.Success -> _navEvent.emit(Unit)
                // Conflicto: Mostrar error sin popBackStack
                is Result.Error -> _uiEvent.emit(result.exception.message ?: "Error al guardar el contrato")
            }
        }
    }
}
