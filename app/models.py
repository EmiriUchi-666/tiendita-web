from dataclasses import dataclass
from datetime import date
from decimal import Decimal
from typing import Optional


@dataclass
class Producto:
    sku: str
    nombre: str
    precio: Decimal
    stock: int


@dataclass
class ItemCarrito:
    producto: Producto
    cantidad: int

    @property
    def subtotal(self) -> Decimal:
        return self.producto.precio * self.cantidad


@dataclass(frozen=True)
class Cupon:
    codigo: str
    tipo: str  # "porcentaje" o "monto"
    valor: Decimal
    compra_minima: Decimal = Decimal("0")
    vence: Optional[date] = None


@dataclass
class Pedido:
    id: int
    items: list
    resumen: dict
    fecha: date
