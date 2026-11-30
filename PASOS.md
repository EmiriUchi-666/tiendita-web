# Caso práctico "Gestionamos un defecto" · paso a paso (45 min)

`main` ya contiene el sistema con el defecto TIENDA-48. La carpeta `pasos/` guarda lo que
agregas en cada paso; `aplicar_paso.py` lo copia al proyecto.

## Preparación (una sola vez)
```
python -m venv .venv
.venv\Scripts\activate            (Linux/Mac: source .venv/bin/activate)
pip install -r requirements.txt
pytest -v                         # 37 pruebas pasan: el defecto aún no está cubierto
git init
git config user.name "Tu Nombre"
git config user.email "tu@correo.com"
git add .
git commit -m "feat: sistema de tienda web (catalogo, carrito, cupones, checkout, API)"
git branch -M main
git remote add origin https://github.com/TU_USUARIO/tienda-web.git
git push -u origin main
```
Edita `sonar-project.properties` (projectKey y organization) antes del Paso 4.

## Paso 1 · Reporte de defecto (10 min)
1. Levanta la API: `python run.py`.
2. Reproduce el caso con PowerShell o curl (captura la respuesta con total 410.1840):
```
curl -X POST http://127.0.0.1:5000/carritos
curl -X POST http://127.0.0.1:5000/carritos/c1/items -H "Content-Type: application/json" -d "{\"sku\":\"TEC-01\",\"cantidad\":2}"
curl -X POST http://127.0.0.1:5000/carritos/c1/cupon -H "Content-Type: application/json" -d "{\"codigo\":\"DESC10\"}"
curl http://127.0.0.1:5000/carritos/c1
```
3. Crea el ticket en Jira o un Issue de GitHub con `docs/1_reporte_defecto_TIENDA-48.md`. Captura.

## Paso 2 · Prueba que falla (10 min)
```
git checkout -b fix/TIENDA-48
python aplicar_paso.py 2
pytest -v                         # 9 FAILED, 37 passed
```
Captura los 9 fallos (por ejemplo `assert 410.1840 == 403.35` y `-461.4118`).
```
git add tests/test_tienda48_precios.py
git commit -m "test: reproduce TIENDA-48 (total con cupones)"
git push -u origin fix/TIENDA-48  # el CI queda en rojo (captura)
```

## Paso 3 · Corrección y Pull Request (15 min)
```
python aplicar_paso.py 3
pytest -v --cov=app               # 52 passed, cobertura 100 %
git add app tests
git commit -m "fix: TIENDA-48 nuevo motor de precios (IGV, descuento, envio, redondeo)"
git push                          # el CI pasa a verde (captura)
```
Abre el Pull Request hacia `main` con `docs/3_descripcion_pull_request.md`.
Pide a un compañero que deje comentarios (ejemplos en el mismo archivo) y que apruebe. Captura. Merge.
Vuelve a ejecutar los 4 curl: ahora el total es **403.35**. Captura.

## Paso 4 · SonarQube (10 min)
```
pytest --cov=app --cov-report=xml
```
- **SonarCloud:** sonarcloud.io > Analyze new project > `tienda-web` (o descomenta el paso de Sonar en `ci.yml` y guarda `SONAR_TOKEN`).
- **SonarQube local:** `docker run -d --name sonarqube -p 9000:9000 sonarqube:community`,
  abre http://localhost:9000 (admin / admin), crea proyecto y token, y ejecuta
  `sonar-scanner -Dsonar.token=TU_TOKEN -Dsonar.host.url=http://localhost:9000`.

Explica **un** hallazgo con `docs/4_hallazgos_sonarqube.md`. Opcional, para mostrar el antes y el después:
```
git checkout -b refactor/sonar-hallazgos
python aplicar_paso.py 4
pytest -v                         # 54 passed
git add app run.py tests
git commit -m "refactor: elimina duplicacion y credencial hardcodeada (SonarQube)"
```

## Guion para exponer
1. El **ticket** explica el problema (TIENDA-48 con casos y causa raíz).
2. La **prueba** lo demuestra (9 fallos con valores concretos).
3. La **revisión** lo valida (PR con comentarios y aprobación).
4. El **panel** confirma que la calidad no empeoró (Quality Gate, cobertura, hallazgo explicado).
5. Cierre: ticket **CERRADO**. Cada herramienta aporta evidencia.

## Capturas para el entregable
Ticket · respuesta de la API con 410.1840 · pytest con 9 fallos · CI rojo · pytest con 52 en verde · CI verde · PR aprobado · API con 403.35 · panel de Sonar con el hallazgo.
