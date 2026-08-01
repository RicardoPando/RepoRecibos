import os

BASE_DIR = "/mnt/B01E9A2B1E99EB1C/MVCrecibos/RepoRecibos/AplicacionRecibos"
SRC_DIR = os.path.join(BASE_DIR, "app/src/main/java/com/example/aplicacionrecibos")

# Contenido de DashboardViewModel.kt
dashboard_vm_kt = '''package com.example.aplicacionrecibos.ui.dashboard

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
'''

# Contenido de DomicilioViewModel.kt
domicilio_vm_kt = '''package com.example.aplicacionrecibos.ui.domicilio

import androidx.lifecycle.ViewModel
import com.example.aplicacionrecibos.data.entity.Persona
import com.example.aplicacionrecibos.repository.PersonaRepository
import kotlinx.coroutines.flow.Flow

class DomicilioViewModel(private val personaRepository: PersonaRepository) : ViewModel() {
    // Flow reactivo para poblar los selectores (Spinners/Dropdowns) de Propietario y Arrendatario
    val personasDisponibles: Flow<List<Persona>> = personaRepository.getPersonas()
}
'''

# Contenido de ReciboDetalleViewModel.kt
recibo_detalle_vm_kt = '''package com.example.aplicacionrecibos.ui.recibo

import androidx.lifecycle.ViewModel
import androidx.lifecycle.viewModelScope
import com.example.aplicacionrecibos.domain.AddDetalleReciboUseCase
import kotlinx.coroutines.launch

class ReciboDetalleViewModel(
    private val addDetalleReciboUseCase: AddDetalleReciboUseCase
) : ViewModel() {

    // Función llamada desde el Modal (BottomSheet)
    fun agregarConcepto(reciboId: Int, descripcion: String, cantidad: Double?, precio: Double) {
        viewModelScope.launch {
            // Delega la matemática y la transacción al caso de uso
            addDetalleReciboUseCase(reciboId, descripcion, cantidad, precio)
        }
    }
}
'''

# Contenido de TransaccionViewModel.kt
transaccion_vm_kt = '''package com.example.aplicacionrecibos.ui.transaccion

import androidx.lifecycle.ViewModel
import androidx.lifecycle.viewModelScope
import kotlinx.coroutines.flow.*
import kotlinx.coroutines.launch

class TransaccionViewModel : ViewModel() {

    // Variables de estado atadas a la UI (Two-Way Data Binding o State Hoisting)
    val numeroOperacion = MutableStateFlow("")
    val monto = MutableStateFlow(0.0)
    val reciboIdSeleccionado = MutableStateFlow<Int?>(null)

    // Validación reactiva en tiempo real para habilitar el botón "Guardar Pago"
    val isSaveEnabled: StateFlow<Boolean> = combine(numeroOperacion, monto, reciboIdSeleccionado) { num, m, recibo ->
        num.isNotBlank() && m > 0.0 && recibo != null
    }.stateIn(
        scope = viewModelScope,
        started = SharingStarted.WhileSubscribed(5000),
        initialValue = false
    )

    // Evento único para mostrar Snackbar y cerrar formulario (Channel o SharedFlow)
    private val _uiEvent = MutableSharedFlow<String>()
    val uiEvent = _uiEvent.asSharedFlow()

    fun guardarPago() {
        viewModelScope.launch {
            // Aquí se llamaría a RegisterPaymentUseCase
            _uiEvent.emit("Pago registrado exitosamente")
        }
    }
}
'''

# Contenido de DetalleReciboFormFragment.kt (BottomSheet)
detalle_recibo_fragment_kt = '''package com.example.aplicacionrecibos.ui.recibo

import android.os.Bundle
import android.view.LayoutInflater
import android.view.View
import android.view.ViewGroup
import com.google.android.material.bottomsheet.BottomSheetDialogFragment
import com.example.aplicacionrecibos.R

// Componente no bloqueante para agregar conceptos
class DetalleReciboFormFragment : BottomSheetDialogFragment() {
    
    override fun onCreateView(
        inflater: LayoutInflater, container: ViewGroup?,
        savedInstanceState: Bundle?
    ): View? {
        // Inflar el layout correspondiente
        return inflater.inflate(R.layout.fragment_detalle_recibo_form, container, false)
    }
    
    override fun onViewCreated(view: View, savedInstanceState: Bundle?) {
        super.onViewCreated(view, savedInstanceState)
        // Aquí se enlazarían los inputs y se llamaría a ReciboDetalleViewModel.agregarConcepto()
    }
}
'''

archivos = {
    "ui/dashboard/DashboardViewModel.kt": dashboard_vm_kt,
    "ui/domicilio/DomicilioViewModel.kt": domicilio_vm_kt,
    "ui/recibo/ReciboDetalleViewModel.kt": recibo_detalle_vm_kt,
    "ui/recibo/DetalleReciboFormFragment.kt": detalle_recibo_fragment_kt,
    "ui/transaccion/TransaccionViewModel.kt": transaccion_vm_kt
}

def aplicar_parche():
    print(f"Aplicando parche de Fase 3 en: {SRC_DIR}\n")
    for ruta_relativa, contenido in archivos.items():
        ruta_completa = os.path.join(SRC_DIR, ruta_relativa)
        directorio = os.path.dirname(ruta_completa)
        
        if not os.path.exists(directorio):
            os.makedirs(directorio, exist_ok=True)
            
        with open(ruta_completa, "w", encoding="utf-8") as f:
            f.write(contenido)
        print(f"✅ Creado/Actualizado: {ruta_relativa}")
    print("\n¡Fase 3 completada! Capa de Presentación configurada con UDF.")

if __name__ == "__main__":
    aplicar_parche()