# tests/test_crypto_viewmodel.py
import pytest
from src.model.crypto_model import CryptoCurrency
from src.viewmodel.crypto_viewmodel import CryptoViewModel

def test_viewmodel_reacts_to_data_fetch() -> None:
    """Verifica que el ViewModel emite de forma correcta los datos formateados."""
    # Arrange: Preparar modelo y VM aislados
    model = CryptoCurrency(ticker="ETH", name="Ethereum", price_usd=3000.0, change_24h=0.0)
    view_model = CryptoViewModel(model=model)

    # Variables contenedoras para capturar las señales emitidas
    captured_prices = []
    captured_loading_states = []

    # Act: Nos suscribimos a las señales del ViewModel simulando lo que haría la UI
    view_model.price_changed.connect(captured_prices.append)
    view_model.is_loading.connect(captured_loading_states.append)

    # Ejecutamos el comando
    view_model.fetch_latest_data()

    # Assert: Comprobamos el comportamiento y el formateo dinámico
    assert len(captured_prices) == 1
    assert "USD" in captured_prices[0]
    assert "$" in captured_prices[0]

    # Comprobar el flujo de estados de carga (True al iniciar, False al terminar)
    assert captured_loading_states == [True, False]