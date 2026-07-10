# src/viewmodel/crypto_viewmodel.py
from PySide6.QtCore import QObject, Signal, Slot
from src.model.crypto_model import CryptoCurrency
import random


class CryptoViewModel(QObject):
    """
    Mediador entre la Vista y el Modelo.
    Expone señales (Signals) a las que la vista se conectará de forma reactiva.
    """
    # Contratos/Señales para la Vista
    price_changed = Signal(str)  # Envía el precio formateado (ej: "$65,230.50 USD")
    change_changed = Signal(str, bool)  # Envía el porcentaje formateado y si es positivo o no
    status_changed = Signal(str)  # Envía estados de carga o errores
    is_loading = Signal(bool)  # Controla si los botones/spinners deben activarse

    def __init__(self, model: CryptoCurrency) -> None:
        super().__init__()
        # Inyección de dependencias (Recibe el modelo externo)
        self._model: CryptoCurrency = model

    @Slot()
    def fetch_latest_data(self) -> None:
        """Comando invocado por la Vista para simular una petición/actualización."""
        self.is_loading.emit(True)
        self.status_changed.emit("Actualizando cotización...")

        try:
            # Simulación de fluctuación del mercado (Lógica de presentación)
            factor = random.uniform(0.95, 1.05)
            nuevo_precio = self._model.price_usd * factor
            nuevo_porcentaje = (factor - 1) * 100

            # Actualiza el modelo
            self._model.update_price(nuevo_precio, nuevo_porcentaje)

            # Notifica a la Vista transformando los datos crudos a datos legibles
            self.price_changed.emit(f"${self._model.price_usd:,.2f} USD")

            signo = "+" if self._model.change_24h >= 0 else ""
            self.change_changed.emit(f"{signo}{self._model.change_24h:.2f}%", self._model.change_24h >= 0)
            self.status_changed.emit("Datos actualizados con éxito.")

        except Exception as e:
            self.status_changed.emit(f"Error al procesar datos: {str(e)}")
        finally:
            self.is_loading.emit(False)