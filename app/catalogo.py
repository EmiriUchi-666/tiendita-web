from decimal import Decimal

from app.errors import ProductoNoEncontradoError, StockInsuficienteError
from app.models import Producto


class Catalogo:
    def __init__(self, productos=None):
        self._productos = {p.sku: p for p in (productos or [])}

    def listar(self):
        return sorted(self._productos.values(), key=lambda p: p.sku)

    def obtener(self, sku):
        try:
            return self._productos[sku]
        except KeyError:
            raise ProductoNoEncontradoError(f"El producto {sku} no existe") from None

    def descontar_stock(self, sku, cantidad):
        producto = self.obtener(sku)
        if cantidad > producto.stock:
            raise StockInsuficienteError(
                f"Stock insuficiente de {sku}: quedan {producto.stock}"
            )
        producto.stock -= cantidad


def catalogo_demo():
    return Catalogo(
        [
            Producto("MOU-01", "Mouse inalámbrico", Decimal("45.90"), 50),
            Producto("TEC-01", "Teclado mecánico", Decimal("189.90"), 20),
            Producto("AUD-01", "Audífonos Bluetooth", Decimal("129.50"), 15),
            Producto("MON-01", "Monitor 24 pulgadas", Decimal("699.00"), 8),
            Producto("HDM-01", "Cable HDMI 2m", Decimal("19.99"), 100),
        ]
    )
