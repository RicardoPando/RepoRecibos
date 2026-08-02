package com.example.aplicacionrecibos

import android.os.Bundle
import androidx.appcompat.app.AppCompatActivity

class MainActivity : AppCompatActivity() {
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        setContentView(R.layout.activity_main)
        // El NavHostFragment definido en activity_main.xml se encarga de
        // mostrar el nav_graph (dashboardFragment como pantalla inicial).
    }
}
