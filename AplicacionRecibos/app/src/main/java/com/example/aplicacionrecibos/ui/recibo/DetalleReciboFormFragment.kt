package com.example.aplicacionrecibos.ui.recibo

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
