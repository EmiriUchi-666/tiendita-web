from decimal import Decimal


def _nuevo_carrito(client):
    return client.post("/carritos").get_json()["id"]


def test_listar_productos(client):
    datos = client.get("/productos").get_json()
    assert len(datos) == 5 and datos[0]["sku"] == "AUD-01"


def test_flujo_basico_sin_cupon(client):
    cid = _nuevo_carrito(client)
    client.post(f"/carritos/{cid}/items", json={"sku": "MON-01"})
    datos = client.get(f"/carritos/{cid}").get_json()
    assert Decimal(datos["total"]) == Decimal("824.82")


def test_producto_inexistente_404(client):
    cid = _nuevo_carrito(client)
    r = client.post(f"/carritos/{cid}/items", json={"sku": "XXX-99"})
    assert r.status_code == 404


def test_stock_insuficiente_409(client):
    cid = _nuevo_carrito(client)
    r = client.post(f"/carritos/{cid}/items", json={"sku": "MON-01", "cantidad": 99})
    assert r.status_code == 409


def test_cupon_inexistente_400(client):
    cid = _nuevo_carrito(client)
    r = client.post(f"/carritos/{cid}/cupon", json={"codigo": "NOEXISTE"})
    assert r.status_code == 400


def test_carrito_inexistente_404(client):
    assert client.get("/carritos/c99").status_code == 404
    assert client.post("/carritos/c99/items", json={"sku": "MOU-01"}).status_code == 404
    assert client.delete("/carritos/c99/items/MOU-01").status_code == 404
    assert client.post("/carritos/c99/cupon", json={"codigo": "DESC10"}).status_code == 404
    assert client.post("/carritos/c99/checkout").status_code == 404


def test_quitar_item_por_api(client):
    cid = _nuevo_carrito(client)
    client.post(f"/carritos/{cid}/items", json={"sku": "MON-01"})
    r = client.delete(f"/carritos/{cid}/items/MON-01")
    assert Decimal(r.get_json()["total"]) == 0


def test_checkout_vacio_400(client):
    cid = _nuevo_carrito(client)
    assert client.post(f"/carritos/{cid}/checkout").status_code == 400


def test_checkout_y_reporte_admin(client):
    cid = _nuevo_carrito(client)
    client.post(f"/carritos/{cid}/items", json={"sku": "MON-01"})
    pedido = client.post(f"/carritos/{cid}/checkout").get_json()
    assert pedido["id"] == 1
    cabecera = {"X-Admin-Password": "clave-de-prueba"}
    dia = client.get("/admin/reportes/ventas", headers=cabecera).get_json()
    mes = client.get("/admin/reportes/ventas?agrupar=mes", headers=cabecera).get_json()
    assert Decimal(list(dia.values())[0]["ingresos"]) == Decimal("824.82")
    assert len(list(mes.keys())[0]) == 7


def test_reporte_admin_sin_clave_403(client):
    assert client.get("/admin/reportes/ventas").status_code == 403
