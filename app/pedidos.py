from datetime import date

from app.errors import CarritoVacioError, StockInsuficienteError
from app.models import Pedido


class ServicioPedidos:
    def __init__(self, catalogo):
        self._catalogo = catalogo
        self._pedidos = []
        self._siguiente_id = 1

    def checkout(self, carrito, hoy=None):
        if not carrito.items:
            raise CarritoVacioError("El carrito está vacío")
        for item in carrito.items:
            if item.cantidad > self._catalogo.obtener(item.producto.sku).stock:
                raise StockInsuficienteError(
                    f"Stock insuficiente de {item.producto.sku}"
                )
        resumen = carrito.resumen()
        detalle = []
        for item in carrito.items:
            self._catalogo.descontar_stock(item.producto.sku, item.cantidad)
            detalle.append(
                {
                    "sku": item.producto.sku,
                    "cantidad": item.cantidad,
                    "precio": item.producto.precio,
                }
            )
        pedido = Pedido(self._siguiente_id, detalle, resumen, hoy or date.today())
        self._siguiente_id += 1
        self._pedidos.append(pedido)
        return pedido

    def listar(self):
        return list(self._pedidos)
