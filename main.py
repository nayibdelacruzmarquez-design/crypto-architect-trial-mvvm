# main.py
import sys
from PySide6.QtWidgets import QApplication
from src.model.crypto_model import CryptoCurrency
from src.viewmodel.crypto_viewmodel import CryptoViewModel
from src.view.main_view import CryptoMainView

def main() -> None:
    # 1. Crear la instancia de la aplicación Qt
    app = QApplication(sys.argv)

    # 2. Inyección de dependencias: Inicializar el Core (Modelo Puro)
    # Suponiendo un precio inicial de Bitcoin de $62,000 con cambio de 0.0%
    btc_model = CryptoCurrency(ticker="BTC", name="Bitcoin", price_usd=62000.0, change_24h=0.0)

    # 3. Inyectar el modelo en el ViewModel (El Cerebro)
    crypto_vm = CryptoViewModel(model=btc_model)

    # 4. Pasar el ViewModel a la Vista
    view = CryptoMainView(view_model=crypto_vm)
    view.show()

    # Exec de la app
    sys.exit(app.exec())

if __name__ == "__main__":
    main()