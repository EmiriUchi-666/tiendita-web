# tienda-web

Mini sistema de comercio electrónico (Python + Flask) para el caso práctico
"Gestionamos un defecto" de Calidad de Software (UTP, Semana 17).

Incluye catálogo, carrito, cupones, cálculo de IGV y envío, checkout con control
de stock, reportes de ventas y una API REST.

```
python -m venv .venv
.venv\Scripts\activate          # Linux/Mac: source .venv/bin/activate
pip install -r requirements.txt
pytest -v
python run.py                    # API en http://127.0.0.1:5000
```

Endpoints: `GET /productos`, `POST /carritos`, `POST /carritos/<id>/items`,
`DELETE /carritos/<id>/items/<sku>`, `POST /carritos/<id>/cupon`,
`GET /carritos/<id>`, `POST /carritos/<id>/checkout`,
`GET /admin/reportes/ventas?agrupar=dia|mes` (cabecera `X-Admin-Password`).

Esta rama `main` contiene el defecto **TIENDA-48**. Sigue `PASOS.md`.
