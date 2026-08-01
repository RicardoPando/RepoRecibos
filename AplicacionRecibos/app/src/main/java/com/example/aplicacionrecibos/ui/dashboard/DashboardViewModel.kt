package com.example.aplicacionrecibos.ui.dashboard

import androidx.lifecycle.ViewModel
import kotlinx.coroutines.flow.MutableStateFlow
import kotlinx.coroutines.flow.StateFlow
import kotlinx.coroutines.flow.asStateFlow

// UDF: Estado inmutable de la UI
data class DashboardUiState(
    val montoPendienteTotal: Double = 0.0,
    val isLoading: Boolean = true,
    val error: String? = null
)

class DashboardViewModel : ViewModel() {
    private val _uiState = MutableStateFlow(DashboardUiState())
    val uiState: StateFlow<DashboardUiState> = _uiState.asStateFlow()

    // Aquí iría la recolección de Flows desde los repositorios (ej. sumar deudas)
    // init { fetchDashboardData() }
}
