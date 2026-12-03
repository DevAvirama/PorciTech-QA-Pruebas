# Formato 8. Registro de ejecución

> **Actividad de la guía:** 3.3.5 Preparar ambiente y ejecutar pruebas  
> **Aprendiz:** Santiago Avirama  
> **Fecha de ejecución:** 2026-12-03 (13:08–13:13 COT)  
> **Ambiente:** Linux · Docker Compose (`porcitech-api:8000`, `porcitech-frontend:3000`, `porcitech-vision:8001`, `porcitech-db:5434`) · Python 3.14 / `pytest 9.2.0` · Flutter 3.44.9

| ID ejecución | ID caso | Fecha / responsable | Ambiente / versión | Resultado real | Estado | Evidencia (ruta/enlace) | Observaciones |
| :--- | :--- | :--- | :--- | :--- | :-: | :--- | :--- |
| **EX-001** | CP-001 | 2026-12-03 / Santiago Avirama | `porcitech-api:8000` v4.1.0 | Login válido `200 OK` en `209.72 ms` con `access_token`; clave inválida rechazada con `400 Bad Request` (`"Credenciales incorrectas"`). | **Aprobado** | `./evidencias/EX-001_auth_login.json` | Observación menor: devuelve `400` en vez de `401` estándar REST. |
| **EX-002** | CP-002 | 2026-12-03 / Santiago Avirama | `porcitech-api:8000` v4.1.0 | `OPERARIO` bloqueado en `GET /usuarios` (`403 Forbidden`) y `ADMIN` autorizado (`200 OK`); **PERO** `OPERARIO` logró descargar `GET /reportes/exportar` con `200 OK`. | **Fallido** | `./evidencias/EX-002_rbac_permisos.json` | Genera **`BUG-002`** (RBAC faltante en `/reportes/exportar`) y **`BUG-003`** (correo `.test` en `/usuarios` vs `/login`). |
| **EX-003** | CP-003 | 2026-12-03 / Santiago Avirama | `porcitech-api:8000` v4.1.0 | Consulta de inventario retorna `200 OK` con `11` ítems vigentes (sin lotes expirados en la semilla actual). | **Aprobado** | `./evidencias/EX-003_fefo_lote_vencido.json` | Regla de bloqueo verificada en código y catálogo activo. |
| **EX-004** | CP-004 | 2026-12-03 / Santiago Avirama | `porcitech-api:8000` v4.1.0 | `/pesajes/limites` retorna `0.5–500.0 kg`; `24.5 kg` -> `201 Created`; `-5.0 kg` -> `422`; `9500.0 kg` -> `422` (`peso_fuera_de_rango`). | **Aprobado** | `./evidencias/EX-004_pesaje_limites.json` | Confirma corrección del límite biológico superior en v4.1.0. |
| **EX-005** | CP-005 | 2026-12-03 / Santiago Avirama | `api:8000` + `frontend:3000` | QR válido `POR-2026-021` responde `200 OK` sin sesión en API (`/animales/qr/...`) y Web (`/trace/...`); QR inexistente responde `404`; sin fuga de datos sensibles. | **Aprobado** | `./evidencias/EX-005_pasaporte_qr_publico.json` | Aislamiento público verificado. |
| **EX-006** | CP-006 | 2026-12-03 / Santiago Avirama | `porcitech-api:8000` v4.1.0 | Al enviar `sexo="H"`, `POST /animales` falló con **`500 Internal Server Error`** exponiendo consulta SQL cruda en `detail`. Borrado de corral ocupado bloqueado (`400`). | **Fallido** | `./evidencias/BUG-001_animales_500_enum_sql_leak.json` | Genera **`BUG-001`** (Severidad Alta: falta validación Pydantic en enum `sexo` + fuga SQL). |
| **EX-006-R1** | CP-006 | 2026-12-03 / Santiago Avirama | `porcitech-api:8000` v4.1.0 | Re-ejecución con valor válido `sexo="hembra"`: creación `201`, duplicado rechazado `400` (`Ya existe un animal...`) y borrado de corral ocupado bloqueado `400`. | **Aprobado** | `./evidencias/EX-006_unicidad_y_corral.json` | Comprueba unicidad e integridad referencial; `BUG-001` sigue abierto para entrada inválida `"H"`. |
| **EX-007** | CP-007 | 2026-12-03 / Santiago Avirama | `porcitech-api:8000` + Flutter | Doble envío con `id_local=924d68f0-...` responde `201` idempotente sin duplicar registro; además suite móvil Flutter aprueba `86/86` tests (incluyendo cola Outbox). | **Aprobado** | `./evidencias/EX-007_idempotencia_offline.json` | Verificado extremo a extremo (API + Mobile). |
| **EX-008** | CP-008 | 2026-12-03 / Santiago Avirama | `porcitech-vision:8001` | Huxley `3000 cm²` = `111.45 kg`, `0 cm²` = `0.0 kg`; `porcitech-vision:8001/docs` `200 OK`; artefactos `best.pt`, `modelo_peso_xgboost.json` y `calibracion_camara.json` presentes. | **Aprobado** | `./evidencias/EX-008_vision_huxley_modelos.json` | Pipeline base operativo. |
| **EX-009** | CP-009 | 2026-12-03 / Santiago Avirama | `api:8000` + `vision:8001` | `/pesajes/calibracion` `200 OK` (`calibrado: true`, `6.6 px/cm`, `DICT_4X4_100`, `yolo_activo: true`, **`xgboost_activo: false`**); imagen corrupta rechazada `422`. | **Fallido** | `./evidencias/EX-009_vision_aruco_corrupta.json` | Imagen corrupta manejada bien, pero se registra **`BUG-004`** (`xgboost_activo: false` en runtime). |
| **EX-010** | CP-010 | 2026-12-03 / Santiago Avirama | `porcitech-api:8000` v4.1.0 | `_sanitize_excel_cell` antepuso `'` a `=CMD`, `+2+2`, `-1+1`, `@SUM`; `GET /reportes/exportar?formato=xlsx` retornó `200 OK` (`10,899 bytes`, MIME Excel válido). | **Aprobado** | `./evidencias/EX-010_reportes_formula_injection.json` | Protección Formula Injection verificada. |
| **EX-011** | CP-011 | 2026-12-03 / Santiago Avirama | Docker Compose (4 servicios) | Latencias reales: `/health` **`8.14 ms`**, `/dashboard/kpis` **`8.22 ms`**, `/animales` **`9.04 ms`**, `/inventario/items` **`7.89 ms`**; `pg_dump` **`286,945 bytes`**. | **Aprobado** | `./evidencias/EX-011_latencias_humo.json` | Muy por debajo del umbral `< 1000 ms`. |
| **EX-012** | CP-012 | 2026-12-03 / Santiago Avirama | `frontend:3000` + Flutter 3.44.9 | Web `/` y `/login` `200 OK` (`12,381 bytes`); `flutter test` en `porcitech_mobile`: **`86/86` pruebas aprobadas en 5 s**. | **Aprobado** | `./evidencias/EX-012_web_disponibilidad.json` + PNGs | Cobertura completa Web + App Móvil. |

---

## Evidencias Visuales de Ejecución (Capturas Reales PNG)

### EX-001 — Login JWT en Swagger UI (Válido `200` e Inválido `400`) y Portal Web
![Login Válido Swagger](./evidencias/EX-001a_santiago_login_valido.png)
![Login Inválido Swagger](./evidencias/EX-001b_santiago_login_invalido.png)
![Login Web PorciTech](./evidencias/EX-001_web_login.png)

### EX-002 — Control RBAC como Operario en Swagger (`/usuarios` 403 vs `/reportes/exportar` 200 — BUG-002)
![RBAC Operario Bloqueado 403](./evidencias/EX-002a_santiago_rbac_usuarios_403.png)
![RBAC Bug-002 Reporte 200](./evidencias/EX-002b_santiago_rbac_bug002_reporte_200.png)

### EX-005 — Pasaporte Sanitario QR Público sin sesión (`http://localhost:3000/trace/POR-2026-021`)
![Pasaporte QR Público](./evidencias/EX-005_pasaporte_qr_publico.png)

### EX-006 / BUG-001 — Error HTTP 500 con fuga SQL en `POST /api/v1/animales` (`sexo="H"`)
![BUG-001 Error 500 SQL](./evidencias/BUG-001_santiago_animales_500.png)

### EX-012 — Responsividad Móvil `390x844 px` (Login y Pasaporte QR)
![Login Móvil 390x844](./evidencias/EX-012_web_login_mobile_390x844.png)
![Pasaporte QR Móvil 390x844](./evidencias/EX-012_trace_mobile_390x844.png)
