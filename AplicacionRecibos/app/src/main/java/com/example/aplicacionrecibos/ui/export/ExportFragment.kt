package com.example.aplicacionrecibos.ui.export

import android.os.Bundle
import android.view.View
import android.widget.Toast
import androidx.activity.result.contract.ActivityResultContracts
import androidx.fragment.app.Fragment
import androidx.lifecycle.lifecycleScope
import kotlinx.coroutines.launch
import com.example.aplicacionrecibos.R

class ExportFragment : Fragment() {
    
    // Suponiendo inyección del ViewModel mediante Koin, Dagger/Hilt o Factory
    private lateinit var viewModel: ExportViewModel

    // Implementación del Activity Result API para evitar solicitar permisos de almacenamiento global
    private val createDocumentLauncher = registerForActivityResult(
        ActivityResultContracts.CreateDocument("text/csv")
    ) { uri ->
        uri?.let {
            viewModel.exportToCsv(requireContext(), it)
        }
    }

    override fun onViewCreated(view: View, savedInstanceState: Bundle?) {
        super.onViewCreated(view, savedInstanceState)

        // Botón simulado para gatillar la apertura del explorador nativo
        // view.findViewById<Button>(R.id.btn_exportar).setOnClickListener {
        //    createDocumentLauncher.launch("auditoria_conciliacion.csv")
        // }

        // Suscripción al flujo unidireccional (UDF)
        viewLifecycleOwner.lifecycleScope.launch {
            viewModel.exportState.collect { state ->
                when (state) {
                    is ExportState.Loading -> { 
                        // Mostrar barra de progreso
                    }
                    is ExportState.Success -> {
                        Toast.makeText(context, "Archivo guardado exitosamente", Toast.LENGTH_LONG).show()
                    }
                    is ExportState.Error -> {
                        Toast.makeText(context, "Fallo al exportar: ${state.exception.message}", Toast.LENGTH_LONG).show()
                    }
                    else -> {}
                }
            }
        }
    }
}
