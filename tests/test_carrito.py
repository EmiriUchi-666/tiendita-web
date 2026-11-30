from decimal import Decimal

import pytest

from app.errors import (
    CantidadInvalidaError,
    ProductoNoEncontradoError,
    StockInsuficienteError,
)


def test_agregar_suma_cantidades(carrito):
    carrito.agregar("MOU-01", 2)
    carrito.agregar("MOU-01", 3)
    assert carrito.items[0].cantidad == 5


@pytest.mark.parametrize("cantidad", [0, -1, "2", True])
def test_cantidad_invalida(carrito, cantidad):
    with pytest.raises(CantidadInvalidaError):
        carrito.agregar("MOU-01", cantidad)


def test_agregar_producto_inexistente(carrito):
    with pytest.raises(ProductoNoEncontradoError):
        carrito.agregar("XXX-99", 1)


def test_stock_insuficiente_al_sumar(carrito):
    carrito.agregar("MON-01", 6)
    with pytest.raises(StockInsuficienteError):
        carrito.agregar("MON-01", 3)


def test_quitar_item(carrito):
    carrito.agregar("MOU-01")
    carrito.quitar("MOU-01")
    assert carrito.items == []


def test_quitar_item_inexistente(carrito):
    with pytest.raises(ProductoNoEncontradoError):
        carrito.quitar("MOU-01")


def test_carrito_vacio_total_cero(carrito):
    assert carrito.total() == 0


def test_total_sin_cupon(carrito):
    carrito.agregar("MON-01")
    assert carrito.total() == Decimal("824.82")
