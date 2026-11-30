# Hallazgos de SonarQube / SonarCloud

Analiza `main` (o la rama del PR) y elige **un** hallazgo para explicar. Los tres de abajo están sembrados en el código.

## 1. Código duplicado (Maintainability)
- **Dónde:** `app/reportes.py`, `ventas_por_dia` y `ventas_por_mes` repiten el mismo bloque de 11 líneas.
- **Riesgo:** al cambiar una regla del reporte hay que editar dos sitios y es fácil olvidar uno (deuda técnica).
- **Corrección:** función `_agrupar(pedidos, clave_de)` reutilizada por ambas.

## 2. Credencial en el código (Security)
- **Dónde:** `app/config.py`, `ADMIN_PASSWORD = "admin123"`.
- **Riesgo:** cualquiera con acceso al repositorio conoce la clave de administración.
- **Corrección:** leerla de la variable de entorno `ADMIN_PASSWORD` y rechazar el acceso si no está definida.

## 3. Modo debug activo (Security Hotspot)
- **Dónde:** `run.py`, `app.run(debug=True)`.
- **Riesgo:** el depurador de Flask permite ejecutar código si se expone en producción.
- **Corrección:** activarlo solo con `FLASK_DEBUG=1`.

(Además aparece una variable sin usar, `promedio`, en `producto_mas_vendido`.)

## Qué mostrar en el panel
Quality Gate, cobertura (≈ 98 % en `main`), malas prácticas, vulnerabilidades y duplicación.
Después de aplicar el paso 4, vuelve a analizar y compara antes y después.
