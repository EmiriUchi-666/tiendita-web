from datetime import date
from decimal import Decimal

import pytest

from app.carrito import Carrito
from app.errors import CarritoVacioError, StockInsuficienteError
from app.pedidos import ServicioPedidos


def test_checkout_descuenta_stock(catalogo, carrito):
    carrito.agregar("MON-01", 2)
    pedido = ServicioPedidos(catalogo).checkout(carrito, hoy=date(2026, 11, 30))
    assert catalogo.obtener("MON-01").stock == 6
    assert pedido.resumen["total"] == Decimal("1649.64")


def test_checkout_carrito_vacio(catalogo, carrito):
    with pytest.raises(CarritoVacioError):
        ServicioPedidos(catalogo).checkout(carrito)


def test_checkout_detecta_stock_agotado_por_otro_cliente(catalogo, carrito):
    carrito.agregar("MON-01", 8)
    catalogo.descontar_stock("MON-01", 5)
    with pytest.raises(StockInsuficienteError):
        ServicioPedidos(catalogo).checkout(carrito)


def test_ids_incrementales(catalogo):
    servicio = ServicioPedidos(catalogo)
    for _ in range(2):
        c = Carrito(catalogo)
        c.agregar("MOU-01")
        servicio.checkout(c)
    assert [p.id for p in servicio.listar()] == [1, 2]
