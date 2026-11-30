from datetime import date
from decimal import Decimal

from app.errors import CuponInvalidoError
from app.models import Cupon


class RepositorioCupones:
    def __init__(self, cupones=None):
        self._cupones = {c.codigo: c for c in (cupones or [])}

    def obtener(self, codigo, hoy=None):
        cupon = self._cupones.get(codigo.strip().upper())
        if cupon is None:
            raise CuponInvalidoError(f"El cupón {codigo} no existe")
        hoy = hoy or date.today()
        if cupon.vence is not None and hoy > cupon.vence:
            raise CuponInvalidoError(f"El cupón {cupon.codigo} está vencido")
        return cupon


def cupones_demo():
    return RepositorioCupones(
        [
            Cupon("DESC10", "porcentaje", Decimal("10")),
            Cupon("BIENVENIDA50", "monto", Decimal("50"), Decimal("100")),
            Cupon("VERANO20", "porcentaje", Decimal("20"), Decimal("150")),
            Cupon("MEGA500", "monto", Decimal("500")),
            Cupon("NAVIDAD2020", "porcentaje", Decimal("15"), vence=date(2020, 12, 31)),
        ]
    )
