package com.example.aplicacionrecibos.ui.recibo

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
