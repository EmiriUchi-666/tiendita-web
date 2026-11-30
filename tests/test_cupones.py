from datetime import date

import pytest

from app.errors import CuponInvalidoError


def test_codigo_se_normaliza(cupones):
    assert cupones.obtener("  desc10 ").codigo == "DESC10"


def test_cupon_inexistente(cupones):
    with pytest.raises(CuponInvalidoError):
        cupones.obtener("NOEXISTE")


def test_cupon_vencido(cupones):
    with pytest.raises(CuponInvalidoError):
        cupones.obtener("NAVIDAD2020", hoy=date(2026, 1, 1))


def test_cupon_vigente_en_su_fecha(cupones):
    assert cupones.obtener("NAVIDAD2020", hoy=date(2020, 12, 31)).valor == 15
