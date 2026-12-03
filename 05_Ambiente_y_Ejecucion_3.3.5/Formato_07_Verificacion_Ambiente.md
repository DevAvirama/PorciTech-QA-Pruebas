# Formato 7. Lista de verificación del ambiente

> **Actividad de la guía:** 3.3.5 Preparar ambiente y ejecutar pruebas  
> **Aprendiz:** Santiago Avirama  
> **Fecha y hora de verificación:** 2026-12-03 · 13:05–13:13 COT  
> **Evidencia consolidada:** [`./evidencias/ENV_docker_y_pgdump.txt`](./evidencias/ENV_docker_y_pgdump.txt)

| Ítem | Configuración esperada | Resultado observado | Cumple (Sí/No/NA) | Evidencia / observación |
| :--- | :--- | :--- | :-: | :--- |
| **Versión de aplicación** | PorciTech 4.1.0 (Backend FastAPI, Web Next.js, App Flutter, Visión Artificial) | Código fuente local sincronizado y contenedores activos en versión vigente. | **Sí** | `MANUAL_DISENO_TECNICO.md` v4.1.0 |
| **Navegador / dispositivo** | Entorno Linux con cliente HTTP (`httpx`), `pytest 9.2.0`, Flutter `3.44.9` / Dart `3.12.2` | Herramientas verificadas y operativas. | **Sí** | `pytest_y_flutter_report.txt` |
| **Conectividad / servicios** | 4 contenedores Docker de PorciTech activos (`api:8000`, `frontend:3000`, `vision:8001`, `db:5434->5432`) | `porcitech-api (healthy)`, `porcitech-db (healthy)`, `porcitech-frontend (healthy)`, `porcitech-vision (Up)`. | **Sí** | `./evidencias/ENV_docker_y_pgdump.txt` |
| **Base de datos / datos sintéticos** | Esquema PostgreSQL 16 + TimescaleDB poblado con datos demostrativos | 11 ítems de inventario, animales (`POR-2026-021`, etc.), corrales y 7 usuarios en BD. | **Sí** | `./evidencias/EX-002_rbac_permisos.json`, `EX-003_fefo_lote_vencido.json` |
| **Roles y permisos** | Roles `administrador`, `veterinario`, `operario` disponibles para pruebas RBAC | `admin@sigep.com` activo (`200 OK`); se creó operario sintético QA para pruebas RBAC sin alterar cuentas demo. | **Sí** | `./evidencias/EX-002_rbac_permisos.json` |
| **Variables / configuración** | Variables `.env`, zona horaria `America/Bogota`, límites `0.5–500 kg` y calibración ArUco | Verificado vía `GET /api/v1/pesajes/limites` y `GET /api/v1/pesajes/calibracion`. | **Sí** | `./evidencias/EX-004_pesaje_limites.json`, `EX-009_vision_aruco_corrupta.json` |
| **Logs disponibles** | Acceso a `docker logs porcitech-api` para diagnóstico de errores | Logs HTTP y trazas SQLAlchemy accesibles en tiempo real (permitió diagnosticar `BUG-001`). | **Sí** | `docker logs --tail 25 porcitech-api` |
| **Respaldo / restauración (si aplica)** | Exportación lógica íntegra con `pg_dump` (`> 0 bytes`) | Respaldo `pg_dump` ejecutado con código de salida `0` y tamaño **286,945 bytes (~280.2 KB)**. | **Sí** | `./evidencias/ENV_docker_y_pgdump.txt` |

---

## Evidencias Visuales del Ambiente (Capturas Reales)

### Contenedores Docker Activos (`docker compose ps`)
![Contenedores Docker PorciTech](./evidencias/ENV_00_docker_ps.png)

### Prueba de Humo `/health` y Logs de `porcitech-api`
![Health y Logs API](./evidencias/ENV_03_api_health_y_logs.png)

### Respaldo Preventivo PostgreSQL (`pg_dump`)
![Respaldo pg_dump](./evidencias/ENV_04_pg_dump.png)

### Swagger UI — Backend API (`http://localhost:8000/api/v1/docs`)
![Swagger API PorciTech](./evidencias/ENV_01_swagger_api.png)

### Swagger UI — Visión Artificial (`http://127.0.0.1:8001/docs`)
![Swagger Visión Artificial](./evidencias/ENV_02_swagger_vision.png)
