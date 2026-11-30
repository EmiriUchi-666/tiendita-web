from decimal import Decimal

from app.config import COSTO_ENVIO, ENVIO_GRATIS_DESDE, IGV_TASA
from app.errors import (
    CantidadInvalidaError,
    ProductoNoEncontradoError,
    StockInsuficienteError,
)
from app.models import ItemCarrito


class Carrito:
    def __init__(self, catalogo):
        self._catalogo = catalogo
        self._items = {}
        self.cupon = None

    @property
    def items(self):
        return list(self._items.values())

    @property
    def subtotal(self):
        return sum((i.subtotal for i in self.items), Decimal("0"))

    def agregar(self, sku, cantidad=1):
        if not isinstance(cantidad, int) or isinstance(cantidad, bool) or cantidad <= 0:
            raise CantidadInvalidaError("La cantidad debe ser un entero positivo")
        producto = self._catalogo.obtener(sku)
        actual = self._items[sku].cantidad if sku in self._items else 0
        if actual + cantidad > producto.stock:
            raise StockInsuficienteError(
                f"Stock insuficiente de {sku}: quedan {producto.stock}"
            )
        if sku in self._items:
            self._items[sku].cantidad += cantidad
        else:
            self._items[sku] = ItemCarrito(producto, cantidad)

    def quitar(self, sku):
        if sku not in self._items:
            raise ProductoNoEncontradoError(f"{sku} no está en el carrito")
        del self._items[sku]

    def aplicar_cupon(self, cupon):
        self.cupon = cupon

    def _descuento(self, subtotal):
        if self.cupon is None:
            return Decimal("0")
        if self.cupon.tipo == "porcentaje":
            return subtotal * self.cupon.valor / 100
        return self.cupon.valor

    def resumen(self):
        subtotal = self.subtotal
        descuento = self._descuento(subtotal)
        igv = subtotal * IGV_TASA
        if not self.items or subtotal >= ENVIO_GRATIS_DESDE:
            envio = Decimal("0")
        else:
            envio = COSTO_ENVIO
        total = subtotal + igv - descuento + envio
        return {
            "subtotal": subtotal,
            "descuento": descuento,
            "base_imponible": subtotal,
            "igv": igv,
            "envio": envio,
            "total": total,
        }

    def total(self):
        return self.resumen()["total"]
