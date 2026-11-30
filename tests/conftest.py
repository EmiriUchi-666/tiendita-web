import pytest

from app.api import create_app
from app.carrito import Carrito
from app.catalogo import catalogo_demo
from app.cupones import cupones_demo


@pytest.fixture
def catalogo():
    return catalogo_demo()


@pytest.fixture
def cupones():
    return cupones_demo()


@pytest.fixture
def carrito(catalogo):
    return Carrito(catalogo)


@pytest.fixture
def client():
    return create_app({"ADMIN_PASSWORD": "clave-de-prueba"}).test_client()
