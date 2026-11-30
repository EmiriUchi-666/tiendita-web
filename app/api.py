import hmac

from flask import Flask, jsonify, request

from app.carrito import Carrito
from app.catalogo import catalogo_demo
from app.config import ADMIN_PASSWORD
from app.cupones import cupones_demo
from app.errors import (
    ProductoNoEncontradoError,
    StockInsuficienteError,
    TiendaError,
)
from app.pedidos import ServicioPedidos
from app.reportes import ventas_por_dia, ventas_por_mes


def _texto(valores):
    return {clave: str(valor) for clave, valor in valores.items()}


def create_app(config=None):
    config = config or {}
    app = Flask(__name__)
    app.config["ADMIN_PASSWORD"] = config.get("ADMIN_PASSWORD", ADMIN_PASSWORD)

    catalogo = config.get("catalogo") or catalogo_demo()
    cupones = cupones_demo()
    servicio = ServicioPedidos(catalogo)
    carritos = {}

    @app.errorhandler(TiendaError)
    def manejar_error(error):
        if isinstance(error, ProductoNoEncontradoError):
            estado = 404
        elif isinstance(error, StockInsuficienteError):
            estado = 409
        else:
            estado = 400
        return jsonify(error=str(error)), estado

    def _carrito(carrito_id):
        if carrito_id not in carritos:
            return None
        return carritos[carrito_id]

    @app.get("/productos")
    def productos():
        return jsonify(
            [
                {"sku": p.sku, "nombre": p.nombre, "precio": str(p.precio), "stock": p.stock}
                for p in catalogo.listar()
            ]
        )

    @app.post("/carritos")
    def crear_carrito():
        carrito_id = f"c{len(carritos) + 1}"
        carritos[carrito_id] = Carrito(catalogo)
        return jsonify(id=carrito_id), 201

    @app.post("/carritos/<carrito_id>/items")
    def agregar_item(carrito_id):
        carrito = _carrito(carrito_id)
        if carrito is None:
            return jsonify(error="Carrito no encontrado"), 404
        datos = request.get_json()
        carrito.agregar(datos["sku"], datos.get("cantidad", 1))
        return jsonify(_texto(carrito.resumen()))

    @app.delete("/carritos/<carrito_id>/items/<sku>")
    def quitar_item(carrito_id, sku):
        carrito = _carrito(carrito_id)
        if carrito is None:
            return jsonify(error="Carrito no encontrado"), 404
        carrito.quitar(sku)
        return jsonify(_texto(carrito.resumen()))

    @app.post("/carritos/<carrito_id>/cupon")
    def aplicar_cupon(carrito_id):
        carrito = _carrito(carrito_id)
        if carrito is None:
            return jsonify(error="Carrito no encontrado"), 404
        cupon = cupones.obtener(request.get_json()["codigo"])
        carrito.aplicar_cupon(cupon)
        return jsonify(_texto(carrito.resumen()))

    @app.get("/carritos/<carrito_id>")
    def ver_carrito(carrito_id):
        carrito = _carrito(carrito_id)
        if carrito is None:
            return jsonify(error="Carrito no encontrado"), 404
        return jsonify(_texto(carrito.resumen()))

    @app.post("/carritos/<carrito_id>/checkout")
    def checkout(carrito_id):
        carrito = _carrito(carrito_id)
        if carrito is None:
            return jsonify(error="Carrito no encontrado"), 404
        pedido = servicio.checkout(carrito)
        return jsonify(id=pedido.id, **_texto(pedido.resumen)), 201

    def _autorizado():
        enviada = request.headers.get("X-Admin-Password", "")
        return hmac.compare_digest(enviada, app.config["ADMIN_PASSWORD"])

    @app.get("/admin/reportes/ventas")
    def reporte_ventas():
        if not _autorizado():
            return jsonify(error="No autorizado"), 403
        agrupar = request.args.get("agrupar", "dia")
        pedidos = servicio.listar()
        datos = ventas_por_mes(pedidos) if agrupar == "mes" else ventas_por_dia(pedidos)
        return jsonify(
            {
                clave: {
                    "pedidos": v["pedidos"],
                    "unidades": v["unidades"],
                    "ingresos": str(v["ingresos"]),
                }
                for clave, v in datos.items()
            }
        )

    return app
