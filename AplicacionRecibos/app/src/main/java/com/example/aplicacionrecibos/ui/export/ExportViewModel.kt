package com.example.aplicacionrecibos.ui.export

import android.content.Context
import android.net.Uri
import androidx.lifecycle.ViewModel
import androidx.lifecycle.viewModelScope
import com.example.aplicacionrecibos.data.dao.ReciboDao
import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.flow.MutableStateFlow
import kotlinx.coroutines.flow.StateFlow
import kotlinx.coroutines.flow.asStateFlow
import kotlinx.coroutines.launch
import kotlinx.coroutines.withContext

sealed class ExportState {
    object Idle : ExportState()
    object Loading : ExportState()
    data class Success(val uri: Uri) : ExportState()
    data class Error(val exception: Throwable) : ExportState()
}

class ExportViewModel(private val reciboDao: ReciboDao) : ViewModel() {

    private val _exportState = MutableStateFlow<ExportState>(ExportState.Idle)
    val exportState: StateFlow<ExportState> = _exportState.asStateFlow()

    // SAF y Corrutinas: Generación CSV asíncrona y segura para memoria
    fun exportToCsv(context: Context, uri: Uri) {
        _exportState.value = ExportState.Loading
        viewModelScope.launch {
            try {
                // Delegamos la operación pesada al hilo I/O para evitar ANRs
                withContext(Dispatchers.IO) {
                    
                    // Aquí se usaría el método real con @Relation: 
                    // val datos = reciboDao.getRecibosConTransacciones()
                    
                    val csvBuilder = java.lang.StringBuilder()
                    csvBuilder.append("ReciboID,EmisorID,MontoTotal,Estado,NumeroOperacion
")
                    
                    // Simulación del mapeo iterativo de objetos Kotlin a filas CSV
                    // datos.forEach { item ->
                    //    csvBuilder.append("${item.recibo.recibolD},${item.recibo.emisorID},${item.recibo.montoTotal},${item.recibo.estado},${item.transaccion?.numeroOperacion ?: "N/A"}
")
                    // }
                    csvBuilder.append("1,1,1500.00,pagado,OP-998877
") 
                    
                    // Escritura por flujos usando ContentResolver (SAF)
                    context.contentResolver.openOutputStream(uri)?.use { outputStream ->
                        outputStream.write(csvBuilder.toString().toByteArray(Charsets.UTF_8))
                    }
                }
                _exportState.value = ExportState.Success(uri)
            } catch (e: Exception) {
                _exportState.value = ExportState.Error(e)
            }
        }
    }
}
