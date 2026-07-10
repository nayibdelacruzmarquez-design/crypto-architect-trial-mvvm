# src/model/crypto_model.py
from typing import Dict, Any


class CryptoCurrency:
    """Representa los datos puros de una criptomoneda (POPO)."""

    def __init__(self, ticker: str, name: str, price_usd: float, change_24h: float) -> None:
        self.ticker: str = ticker
        self.name: str = name
        self.price_usd: float = price_usd
        self.change_24h: float = change_24h

    def update_price(self, new_price: float, new_change: float) -> None:
        """Lógica de negocio: Actualiza los valores internos."""
        if new_price < 0:
            raise ValueError("El precio no puede ser negativo.")
        self.price_usd = new_price
        self.change_24h = new_change

    def to_dict(self) -> Dict[str, Any]:
        """Serialización básica si se requiere en el futuro."""
        return {
            "ticker": self.ticker,
            "name": self.name,
            "price_usd": self.price_usd,
            "change_24h": self.change_24h
        }