from datetime import date
from decimal import Decimal

from app.models import Pedido
from app.reportes import producto_mas_vendido, ventas_por_dia, ventas_por_mes


def _pedido(id_, fecha, sku, cantidad, total):
    return Pedido(
        id_,
        [{"sku": sku, "cantidad": cantidad, "precio": Decimal("10")}],
        {"total": Decimal(total)},
        fecha,
    )


PEDIDOS = [
    _pedido(1, date(2026, 11, 1), "MOU-01", 2, "100.00"),
    _pedido(2, date(2026, 11, 1), "TEC-01", 1, "50.00"),
    _pedido(3, date(2026, 12, 5), "MOU-01", 4, "200.00"),
]


def test_ventas_por_dia():
    datos = ventas_por_dia(PEDIDOS)
    assert datos["2026-11-01"] == {"pedidos": 2, "unidades": 3, "ingresos": Decimal("150.00")}


def test_ventas_por_mes():
    datos = ventas_por_mes(PEDIDOS)
    assert datos["2026-12"]["ingresos"] == Decimal("200.00")
    assert datos["2026-11"]["pedidos"] == 2


def test_producto_mas_vendido():
    assert producto_mas_vendido(PEDIDOS) == "MOU-01"


def test_producto_mas_vendido_sin_pedidos():
    assert producto_mas_vendido([]) is None
