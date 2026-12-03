# Formato 2. Matriz de trazabilidad requisito–prueba

> **Actividad de la guía:** 3.3.1 – 3.3.8 (Versión final cerrada tras ejecución y reporte de defectos)  
> **Aprendiz:** Santiago Avirama  
> **Fecha de actualización:** 2026-12-03

| ID requisito | Criterio de aceptación | ID caso(s) prueba | Tipo / nivel | Ejecución / evidencia | Cobertura | Brecha |
| :--- | :--- | :--- | :--- | :--- | :-: | :--- |
| **RF-01** | Login JWT válido (`200`), inválido rechazado y bloqueo RBAC `OPERARIO` (`403`) | `CP-001`, `CP-002` | Seguridad / Funcional · Integración | `EX-001` (`EX-001_auth_login.json`), `EX-002` (`EX-002_rbac_permisos.json`) | **100% (Ejecutado)** | Abiertos `BUG-002` (RBAC en `/reportes/exportar`) y `BUG-003` (validación correo `.test`). |
| **RF-02** | Bloqueo de lote vencido FEFO y alerta preventiva 30 días ICA | `CP-003` | Funcional / Negocio · Integración | `EX-003` (`EX-003_fefo_lote_vencido.json`) | **100% (Ejecutado)** | Ninguna (11 ítems vigentes verificados). |
| **RF-03** | Rango biológico en pesaje manual (`0.5..500 kg`) | `CP-004` | Funcional / Integridad · Integración | `EX-004` (`EX-004_pesaje_limites.json`) | **100% (Ejecutado)** | Ninguna (`-5` y `9500 kg` rechazados con `422`). |
| **RF-04** | Pasaporte QR público `/trace/[id]` sin sesión y QR inexistente controlado | `CP-005` | Funcional / Seguridad · Sistema | `EX-005` (`EX-005_pasaporte_qr_publico.json`) | **100% (Ejecutado)** | Ninguna (`200 OK` sin sesión; `404` controlado). |
| **RF-05** | Unicidad de arete/QR y bloqueo de borrado de corral ocupado | `CP-006` | Funcional / Integridad · Integración | `EX-006` (`BUG-001_animales_500_enum_sql_leak.json`), `EX-006-R1` (`EX-006_unicidad_y_corral.json`) | **100% (Ejecutado)** | Abierto `BUG-001` (HTTP `500` + fuga SQL cuando `sexo="H"`). |
| **RF-06** | Cola Offline `Outbox` móvil e idempotencia (`id_local`) ante reenvío duplicado | `CP-007` | Confiabilidad / Funcional · Integración/Unitaria | `EX-007` (`EX-007_idempotencia_offline.json`) + `flutter test` (86/86) | **100% (Ejecutado)** | Ninguna. |
| **RF-07** | Estimación de peso biométrico (YOLOv8/XGBoost/fallback Huxley) | `CP-008` | Funcional / Precisión · Unitaria/Integración | `EX-008` (`EX-008_vision_huxley_modelos.json`) | **100% (Ejecutado)** | Ninguna (`111.45 kg` para `3000 cm²`; modelos presentes). |
| **RF-08** | Calibración ArUco y manejo controlado de imagen corrupta/inválida | `CP-009` | Funcional / Robustez · Integración | `EX-009` (`EX-009_vision_aruco_corrupta.json`) | **100% (Ejecutado)** | Abierto `BUG-004` (`xgboost_activo: false` en runtime). |
| **RNF-01** | Sanitización contra Formula Injection (`=`, `+`, `-`, `@`) en Excel | `CP-010` | Seguridad · Unitaria/Integración | `EX-010` (`EX-010_reportes_formula_injection.json`) | **100% (Ejecutado)** | Ninguna (4 payloads neutralizados + `.xlsx` `10,899 B`). |
| **RNF-02** | Latencia `< 1000 ms` en endpoints críticos y `/health` `< 500 ms` | `CP-011` | Rendimiento / Humo · Sistema | `EX-011` (`EX-011_latencias_humo.json`) | **100% (Ejecutado)** | Ninguna (latencias entre `7.89 ms` y `9.04 ms`). |
| **RNF-03** | Disponibilidad Web y pruebas unitarias/widgets en App Móvil Flutter | `CP-012` | Usabilidad / Compatibilidad · Sistema/Unitaria | `EX-012` (`EX-012_web_disponibilidad.json`) + `pytest_y_flutter_report.txt` | **100% (Ejecutado)** | Ninguna (Web `200 OK` + Flutter `86/86 passed`). |
| **RNF-04** | Servicios Docker `Up/Healthy` y respaldo `pg_dump` íntegro | `CP-011`, `Formato 7` | Confiabilidad / Humo · Sistema | `ENV_docker_y_pgdump.txt` | **100% (Ejecutado)** | Ninguna (4 contenedores activos + backup `286,945 B`). |
