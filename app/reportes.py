from decimal import Decimal


def ventas_por_dia(pedidos):
    resultado = {}
    for pedido in pedidos:
        clave = pedido.fecha.isoformat()
        if clave not in resultado:
            resultado[clave] = {"pedidos": 0, "unidades": 0, "ingresos": Decimal("0")}
        resultado[clave]["pedidos"] += 1
        for item in pedido.items:
            resultado[clave]["unidades"] += item["cantidad"]
        resultado[clave]["ingresos"] += pedido.resumen["total"]
    return resultado


def ventas_por_mes(pedidos):
    resultado = {}
    for pedido in pedidos:
        clave = pedido.fecha.strftime("%Y-%m")
        if clave not in resultado:
            resultado[clave] = {"pedidos": 0, "unidades": 0, "ingresos": Decimal("0")}
        resultado[clave]["pedidos"] += 1
        for item in pedido.items:
            resultado[clave]["unidades"] += item["cantidad"]
        resultado[clave]["ingresos"] += pedido.resumen["total"]
    return resultado


def producto_mas_vendido(pedidos):
    conteo = {}
    for pedido in pedidos:
        for item in pedido.items:
            conteo[item["sku"]] = conteo.get(item["sku"], 0) + item["cantidad"]
    promedio = sum(conteo.values()) / len(conteo) if conteo else 0
    if not conteo:
        return None
    return max(conteo, key=conteo.get)
