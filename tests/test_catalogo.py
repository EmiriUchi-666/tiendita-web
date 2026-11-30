import pytest

from app.errors import ProductoNoEncontradoError, StockInsuficienteError


def test_listar_ordenado_por_sku(catalogo):
    skus = [p.sku for p in catalogo.listar()]
    assert skus == sorted(skus)


def test_obtener_producto_inexistente(catalogo):
    with pytest.raises(ProductoNoEncontradoError):
        catalogo.obtener("XXX-99")


def test_descontar_stock(catalogo):
    catalogo.descontar_stock("MON-01", 3)
    assert catalogo.obtener("MON-01").stock == 5


def test_descontar_stock_insuficiente(catalogo):
    with pytest.raises(StockInsuficienteError):
        catalogo.descontar_stock("MON-01", 99)
