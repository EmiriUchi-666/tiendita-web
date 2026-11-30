# Título del PR
Corrige cálculo del total con cupones: nuevo motor de precios (TIENDA-48)

## Qué cambia
- Nuevo módulo `app/precios.py`: calcula el desglose en el orden correcto
  (subtotal → descuento → base imponible → IGV → envío → total) con `Decimal`
  y redondeo a 2 decimales (mitad hacia arriba).
- `Carrito.resumen()` delega en el motor de precios (se elimina la lógica duplicada).
- El descuento se limita al subtotal: el total nunca es negativo.
- El envío gratis se evalúa sobre la base imponible ya descontada.
- `aplicar_cupon` valida la compra mínima; `quitar` elimina el cupón si deja de cumplirla.

## Por qué
Ticket TIENDA-48: clientes cobrados de más (hasta S/ 6.83 por pedido), totales
negativos con cupones de monto y envío gratis indebido.

## Pruebas
- 9 pruebas nuevas en `tests/test_tienda48_precios.py` (antes fallaban, ahora pasan).
- 6 pruebas unitarias nuevas del motor en `tests/test_precios.py`.
- Total: 52 pruebas en verde, cobertura 100 %.

## Cómo probar manualmente
`POST /carritos` → 2×TEC-01 → cupón DESC10 → `GET /carritos/c1` debe devolver total `403.35`.

## Riesgos
Cambia la forma de redondear: los totales ahora tienen siempre 2 decimales.

## Lista del revisor
- [ ] Correctitud: cumple la regla de negocio y cubre casos límite (descuento > subtotal, mínimo, límite de S/ 200)
- [ ] Legibilidad: `precios.py` documenta el orden de cálculo
- [ ] Pruebas: hay pruebas nuevas para cada regla
- [ ] Seguridad: no se aceptan montos negativos ni cupones de tipo desconocido

## Comentarios de ejemplo del revisor
1. "¿Qué pasa si el descuento supera el subtotal?" → cubierto por `test_cupon_de_monto_no_deja_total_negativo`.
2. "¿El envío gratis usa el monto antes o después del descuento?" → después; ver `test_envio_gratis_se_evalua_despues_del_descuento`.
