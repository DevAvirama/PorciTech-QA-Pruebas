# Formato 10. Evidencia de prueba automatizada (si aplica)

> **Actividad de la guía:** 3.3.7 Aplicar pruebas automatizadas cuando corresponda  
> **Aprendiz:** Santiago Avirama  
> **Fecha:** 2026-12-03

---

## 1. Suite Automatizada Principal — API, Web, Seguridad y Visión Artificial (`pytest`)

| Elemento | Registro del aprendiz |
| :--- | :--- |
| **Herramienta / versión** | `pytest 9.2.0` · `Python 3.14.10` · `httpx` (`porcitech-backend/.venv`) |
| **Caso automatizado y requisito asociado** | `CP-001` a `CP-012` cubriendo `RF-01..RF-08` y `RNF-01..RNF-04` (12 pruebas repetibles). |
| **Precondiciones y datos** | Contenedores Docker activos (`porcitech-api:8000`, `porcitech-frontend:3000`, `porcitech-vision:8001`, `porcitech-db:5434`); datos sintéticos `DT-01..DT-15` (sin PII). |
| **Código / ubicación del script** | `./scripts/test_porcitech_qa_suite.py` |
| **Comando / procedimiento de ejecución** | `porcitech-backend/.venv/bin/pytest -v PruebasCalidadSoftware/PorciTech-QA-Pruebas/07_Automatizacion_3.3.7/scripts/test_porcitech_qa_suite.py` |
| **Resultado de ejecución** | **12 passed in 2.00s** (100% de la suite automatizada de regresión ejecutada exitosamente y generando automáticamente los archivos JSON de evidencia `EX-001..EX-012`). |
| **Captura / reporte / log** | `./scripts/pytest_y_flutter_report.txt` y carpeta `../05_Ambiente_y_Ejecucion_3.3.5/evidencias/EX-*.json` |
| **Limitaciones y mantenimiento requerido** | 1) Depende de que los contenedores Docker estén arriba y del límite de peticiones por minuto (`RATE_LIMIT_LOGIN` = `429` si se ejecuta repetidamente en menos de 60 s).<br>2) No reemplaza pruebas visuales/exploratorias de UX en navegador real ni pruebas con cámara RTSP física.<br>3) Requiere actualizar endpoints o esquemas si la API cambia de versión (`/api/v2/`). |

---

## 2. Suite Automatizada Complementaria — App Móvil Offline-First (`flutter test`)

| Elemento | Registro del aprendiz |
| :--- | :--- |
| **Herramienta / versión** | `Flutter 3.44.9` (channel stable) · `Dart 3.12.2` |
| **Caso automatizado y requisito asociado** | `CP-007` (`RF-06`: cola Offline Outbox y sincronización UUID) y `CP-012` (`RNF-03`: widgets y modelos móviles). |
| **Precondiciones y datos** | Flutter SDK instalado y dependencias resueltas (`flutter pub get`) en `porcitech_mobile/`. |
| **Código / ubicación del script** | `porcitech_mobile/test/` (`api_base_url_test.dart`, `dashboard_summary_model_test.dart`, `modo_recoleccion_test.dart`, `widget_test.dart`, etc.). |
| **Comando / procedimiento de ejecución** | `cd porcitech_mobile && flutter test` |
| **Resultado de ejecución** | **`00:05 +86: All tests passed!`** (86 de 86 pruebas unitarias y de widgets aprobadas en 5 segundos). |
| **Captura / reporte / log** | `./scripts/pytest_y_flutter_report.txt` |
| **Limitaciones y mantenimiento requerido** | Las pruebas corren con mocks/entorno de widgets sin emulador físico de cámara trasera ni sensor de red real; complementan las pruebas manuales en dispositivo Android en galpón. |
