# src/view/main_view.py
from PySide6.QtWidgets import QMainWindow, QWidget, QVBoxLayout, QLabel, QPushButton, QApplication
from PySide6.QtCore import Qt
from src.viewmodel.crypto_viewmodel import CryptoViewModel


class CryptoMainView(QMainWindow):
    """Capa visual (View). Totalmente desacoplada del Modelo."""

    def __init__(self, view_model: CryptoViewModel) -> None:
        super().__init__()
        self.vm: CryptoViewModel = view_model
        self.init_ui()
        self.setup_bindings()

        # Carga inicial de datos
        self.vm.fetch_latest_data()

    def init_ui(self) -> None:
        """Inicializa los widgets de la interfaz."""
        self.setWindowTitle("The Architect's Trial: Crypto Dashboard")
        self.setFixedSize(400, 250)

        # Layout principal
        central_widget = QWidget(self)
        self.setCentralWidget(central_widget)
        layout = QVBoxLayout(central_widget)
        layout.setAlignment(Qt.AlignmentFlag.AlignCenter)

        # Widgets
        self.lbl_title = QLabel("Monitoreo de Bitcoin (BTC)", self)
        self.lbl_title.setStyleSheet("font-size: 16px; font-weight: bold;")

        self.lbl_price = QLabel("$0.00 USD", self)
        self.lbl_price.setStyleSheet("font-size: 24px; color: #2c3e50;")

        self.lbl_change = QLabel("0.00%", self)
        self.lbl_change.setStyleSheet("font-size: 14px; font-weight: bold;")

        self.lbl_status = QLabel("Esperando inicialización...", self)
        self.lbl_status.setStyleSheet("color: gray; font-style: italic;")

        self.btn_refresh = QPushButton("Actualizar Mercado", self)

        # Agregamos los widgets al layout
        layout.addWidget(self.lbl_title, alignment=Qt.AlignmentFlag.AlignCenter)
        layout.addWidget(self.lbl_price, alignment=Qt.AlignmentFlag.AlignCenter)
        layout.addWidget(self.lbl_change, alignment=Qt.AlignmentFlag.AlignCenter)
        layout.addWidget(self.lbl_status, alignment=Qt.AlignmentFlag.AlignCenter)
        layout.addSpacing(15)
        layout.addWidget(self.btn_refresh)

    def setup_bindings(self) -> None:
        """Establece las conexiones de Data Binding reactivo (Observer)."""
        # Eventos del usuario hacia el ViewModel (Inputs / Commands)
        self.btn_refresh.clicked.connect(self.vm.fetch_latest_data)

        # Respuestas del ViewModel hacia la Vista (Outputs / Reactividad)
        self.vm.price_changed.connect(self.lbl_price.setText)
        self.vm.status_changed.connect(self.lbl_status.setText)
        self.vm.is_loading.connect(lambda loading: self.btn_refresh.setEnabled(not loading))

        # Binding personalizado con lógica visual condicional (Estilos)
        self.vm.change_changed.connect(self.update_change_style)

    def update_change_style(self, text: str, is_positive: bool) -> None:
        """Actualiza el texto y color del porcentaje según su estado."""
        self.lbl_change.setText(text)
        color = "#27ae60" if is_positive else "#c0392b"
        self.lbl_change.setStyleSheet(f"font-size: 14px; font-weight: bold; color: {color};")