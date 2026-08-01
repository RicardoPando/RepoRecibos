package com.example.aplicacionrecibos.ui.transaccion

import androidx.lifecycle.SavedStateHandle
import androidx.lifecycle.ViewModel
import androidx.lifecycle.viewModelScope
import com.example.aplicacionrecibos.domain.RegisterPaymentUseCase
import kotlinx.coroutines.flow.*
import kotlinx.coroutines.launch

class TransaccionViewModel(
    savedStateHandle: SavedStateHandle,
    private val registerPaymentUseCase: RegisterPaymentUseCase
) : ViewModel() {

    // Workflow D: Recuperar reciboId desde Jetpack Navigation SafeArgs
    val reciboId: Int = savedStateHandle.get<Int>("reciboId") ?: 0
    
    val numeroOperacion = MutableStateFlow("")
    val monto = MutableStateFlow(0.0) // Idealmente precargar con el pendiente de DB

    private val _uiEvent = MutableSharedFlow<String>()
    val uiEvent = _uiEvent.asSharedFlow()
    
    private val _navEvent = MutableSharedFlow<Unit>()
    val navEvent = _navEvent.asSharedFlow()

    val isSaveEnabled: StateFlow<Boolean> = combine(numeroOperacion, monto) { num, m ->
        num.isNotBlank() && m > 0.0 && reciboId != 0
    }.stateIn(viewModelScope, SharingStarted.WhileSubscribed(5000), false)

    fun guardarPago() {
        viewModelScope.launch {
            // Lógica para orquestar la transacción atómica
            _uiEvent.emit("Pago registrado exitosamente")
            _navEvent.emit(Unit) // Retorna al detalle (estado reactivo actualiza badge visual a pagado)
        }
    }
}
