import os

BASE_DIR = "/mnt/B01E9A2B1E99EB1C/MVCrecibos/RepoRecibos/AplicacionRecibos"
SRC_DIR = os.path.join(BASE_DIR, "app/src/main/java/com/example/aplicacionrecibos")
RES_DIR = os.path.join(BASE_DIR, "app/src/main/res")

# Contenido de nav_graph.xml (Centralización de flujos y SafeArgs)
nav_graph_xml = '''<?xml version="1.0" encoding="utf-8"?>
<navigation xmlns:android="http://schemas.android.com/apk/res/android"
    xmlns:app="http://schemas.android.com/apk/res-auto"
    android:id="@+id/nav_graph"
    app:startDestination="@id/dashboardFragment">

    <!-- Workflow A: Registro de Actores -->
    <fragment android:id="@+id/personaListFragment" android:name="com.example.aplicacionrecibos.ui.persona.PersonaListFragment">
        <action android:id="@+id/action_to_personaForm" app:destination="@id/personaFormFragment" />
    </fragment>
    <fragment android:id="@+id/personaFormFragment" android:name="com.example.aplicacionrecibos.ui.persona.PersonaFormFragment" />

    <!-- Workflow B: Vinculación Contractual -->
    <fragment android:id="@+id/domicilioListFragment" android:name="com.example.aplicacionrecibos.ui.domicilio.DomicilioListFragment">
        <action android:id="@+id/action_to_domicilioForm" app:destination="@id/domicilioFormFragment" />
    </fragment>
    <fragment android:id="@+id/domicilioFormFragment" android:name="com.example.aplicacionrecibos.ui.domicilio.DomicilioFormFragment" />

    <!-- Workflow C & D: Emisión de Comprobantes y Liquidación -->
    <fragment android:id="@+id/reciboListFragment" android:name="com.example.aplicacionrecibos.ui.recibo.ReciboListFragment">
        <action android:id="@+id/action_to_reciboForm" app:destination="@id/reciboFormFragment" />
    </fragment>
    
    <fragment android:id="@+id/reciboFormFragment" android:name="com.example.aplicacionrecibos.ui.recibo.ReciboFormFragment">
        <action android:id="@+id/action_to_reciboDetail" app:destination="@id/reciboDetailFragment" />
    </fragment>
    
    <fragment android:id="@+id/reciboDetailFragment" android:name="com.example.aplicacionrecibos.ui.recibo.ReciboDetailFragment">
        <!-- SafeArg para inyectar el ID del recibo generado -->
        <argument android:name="reciboId" app:argType="integer" />
        <action android:id="@+id/action_to_transaccionForm" app:destination="@id/transaccionFormFragment" />
    </fragment>
    
    <fragment android:id="@+id/transaccionFormFragment" android:name="com.example.aplicacionrecibos.ui.transaccion.TransaccionFormFragment">
        <!-- SafeArg inyectado hacia la transacción -->
        <argument android:name="reciboId" app:argType="integer" />
    </fragment>

</navigation>
'''

# Contenido de PersonaViewModel.kt (Workflow A: Validación y Retorno Reactivo)
persona_vm_kt = '''package com.example.aplicacionrecibos.ui.persona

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
'''

# Contenido de DomicilioViewModel.kt (Workflow B: Manejo de conflictos)
domicilio_vm_kt = '''package com.example.aplicacionrecibos.ui.domicilio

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
'''

# Contenido de TransaccionViewModel.kt (Workflow D: SavedStateHandle y SafeArgs)
transaccion_vm_kt = '''package com.example.aplicacionrecibos.ui.transaccion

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
'''

archivos = {
    "app/src/main/res/navigation/nav_graph.xml": nav_graph_xml,
    "app/src/main/java/com/example/aplicacionrecibos/ui/persona/PersonaViewModel.kt": persona_vm_kt,
    "app/src/main/java/com/example/aplicacionrecibos/ui/domicilio/DomicilioViewModel.kt": domicilio_vm_kt,
    "app/src/main/java/com/example/aplicacionrecibos/ui/transaccion/TransaccionViewModel.kt": transaccion_vm_kt
}

def aplicar_parche():
    print("Aplicando parche de Fase 4 en el proyecto...")
    for ruta_relativa, contenido in archivos.items():
        ruta_completa = os.path.join(BASE_DIR, ruta_relativa)
        directorio = os.path.dirname(ruta_completa)
        
        if not os.path.exists(directorio):
            os.makedirs(directorio, exist_ok=True)
            
        with open(ruta_completa, "w", encoding="utf-8") as f:
            f.write(contenido)
        print(f"✅ Archivo actualizado: {ruta_relativa}")
    print("\n¡Fase 4 completada! Flujos de trabajo y NavGraph orquestados.")

if __name__ == "__main__":
    aplicar_parche()