package com.example.aplicacionrecibos.util

sealed class Result<out T> {
    data class Success<out T>(val data: T) : Result<T>()
    data class Error(val exception: Exception) : Result<Nothing>()
}

class DuplicateContractException(message: String = "El contrato ya existe") : Exception(message)
