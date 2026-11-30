# TIENDA-48 · Bug · El total del carrito es incorrecto al aplicar un cupón

| Campo | Valor |
|---|---|
| Prioridad | Inmediata (afecta ingresos de una campaña activa) |
| Severidad | Crítica (cobros incorrectos y totales negativos) |
| Estado | En revisión |
| Asignado a | Ana |
| Componente | Carrito / motor de precios (`app/carrito.py`) |
| Entorno | tienda-web, rama `main`, Python 3.12, Flask |
| Reportado por | QA |

## Descripción
Al aplicar un cupón, el total del carrito se calcula mal. Se detectaron **cinco fallos** con la misma causa raíz: el cálculo de precios no sigue el orden subtotal → descuento → base imponible → IGV → envío → total, y no usa redondeo monetario.

## Pasos para reproducir (caso principal)
1. `POST /carritos` y agregar 2 unidades de `TEC-01` (Teclado mecánico, S/ 189.90 c/u).
2. `POST /carritos/c1/cupon` con `{"codigo": "DESC10"}`.
3. `GET /carritos/c1`.

## Resultado esperado
Subtotal 379.80 − descuento 37.98 = base 341.82; IGV 18 % = 61.53; envío gratis (base ≥ 200). **Total: S/ 403.35**.

## Resultado obtenido
IGV 68.3640 (calculado sobre el monto sin descuento) y **total 410.1840**: el cliente paga S/ 6.83 de más, con 4 decimales.

## Otros casos que fallan

| # | Escenario | Esperado | Obtenido |
|---|---|---|---|
| 1 | 2×TEC-01 + DESC10 | 403.35 | 410.1840 |
| 2 | 1×HDM-01 (19.99) + MEGA500 (S/ 500 de descuento) | 15.00 (solo envío) | **-461.4118** |
| 3 | TEC-01 + MOU-01 (235.80) + VERANO20 | 237.60 (envío 15.00) | 231.0840 (envío gratis indebido) |
| 4 | 1×HDM-01 + BIENVENIDA50 (mínimo S/ 100) | Error: compra mínima | Aceptado, total -11.4118 |
| 5 | 3×HDM-01 + DESC10 | 78.68 | 79.7676 |
| 6 | TEC-01 + MOU-01 + VERANO20, luego quitar TEC-01 | Cupón se elimina, total 69.16 | Cupón sigue aplicado bajo su mínimo |

## Causa raíz
1. El IGV se calcula sobre el subtotal **antes** del descuento.
2. El descuento no está limitado al subtotal (totales negativos).
3. El envío gratis se decide con el subtotal previo al descuento.
4. No se valida la compra mínima del cupón (ni al quitar productos).
5. No hay redondeo a 2 decimales.

## Impacto
Cobros incorrectos a clientes, pérdidas por totales negativos y posibles problemas tributarios (IGV mal declarado).

## Evidencia
- Captura de `pytest -v` con 9 pruebas fallando (`tests/test_tienda48_precios.py`).
- Captura de la respuesta de la API con total 410.1840.
