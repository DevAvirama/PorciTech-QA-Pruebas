# Formato 11. Consolidado de métricas e informe de cierre

> **Actividad de la guía:** 3.3.8 Analizar resultados y comunicar calidad  
> **Aprendiz:** Santiago Avirama  
> **Proyecto Formativo:** PorciTech 4.0 Integral  
> **Fecha de cierre:** 2026-12-03

---

## 1. Consolidado de Métricas de Calidad

| Indicador | Fórmula / criterio | Resultado | Interpretación / decisión |
| :--- | :--- | :-: | :--- |
| **Casos ejecutados** | Total ejecutados (sobre 12 planificados) | **12 / 12** *(+1 re-prueba `EX-006-R1`)* | Ejecución completa del 100% del alcance planificado en los 4 módulos de PorciTech 4.0. |
| **Tasa de aprobación** | Aprobados / ejecutados × 100 (`9 / 12 × 100`) | **75.00%** | 9 casos cumplieron todos los criterios sin incidentes (`CP-001`, `CP-003`, `CP-004`, `CP-005`, `CP-007`, `CP-008`, `CP-010`, `CP-011`, `CP-012`). |
| **Tasa de fallos** | Fallidos / ejecutados × 100 (`3 / 12 × 100`) | **25.00%** | 3 casos revelaron defectos reales de alto valor técnico (`CP-002` -> `BUG-002/003`, `CP-006` -> `BUG-001`, `CP-009` -> `BUG-004`). |
| **Casos bloqueados** | Conteo de bloqueados | **0 (0.00%)** | Infraestructura Docker estable y ambiente 100% operativo durante todo el ciclo. |
| **Cobertura de requisitos** | Requisitos con prueba / requisitos verificables × 100 (`12 / 12 × 100`) | **100.00%** | Todos los requisitos del Formato 1 (`RF-01..08` y `RNF-01..04`) tienen casos, ejecución y evidencia trazable. |
| **Pruebas automatizadas** | Suites ejecutadas (`pytest` + `flutter test`) | **98 / 98 (100%)** | `12/12` en `pytest` (`2.00 s`) + `86/86` en `flutter test` (`5 s`). |
| **Defectos abiertos por severidad** | Conteo por nivel | **Crítica: 0 · Alta: 2 · Media: 2 · Baja: 0** | `BUG-001` (Alta: 500 + fuga SQL), `BUG-002` (Alta: RBAC reportes), `BUG-003` (Media: correo `.test`), `BUG-004` (Media: XGBoost inactivo). |
| **Riesgos residuales** | Descripción y nivel | **Alto (2 abiertos) / Medio (2 abiertos)** | Riesgo de fuga SQL (`BUG-001`) y descarga no autorizada de reportes por operario (`BUG-002`) mientras no se apliquen los parches recomendados. |

---

## 2. Desglose por Componente de PorciTech 4.0

| Componente | Casos Evaluados | Estado Funcional / No Funcional | Hallazgos Clave |
| :--- | :--- | :--- | :--- |
| **Backend API & Seguridad** | `CP-001`, `CP-002`, `CP-003`, `CP-004`, `CP-006`, `CP-010`, `CP-011` | Sólido en latencia (`7.89–9.04 ms`), límites de peso (`0.5–500 kg`), idempotencia y sanitización Excel. | `BUG-001` (enum `sexo` -> 500 + SQL leak), `BUG-002` (RBAC `/reportes/exportar`), `BUG-003` (email `.test`). |
| **Portal Web Next.js** | `CP-005`, `CP-012` | 100% operativo (`/`, `/login` y `/trace/POR-2026-021` respondiendo `200 OK` sin exposición de datos privados). | Sin defectos abiertos. |
| **App Móvil Flutter** | `CP-007`, `CP-012` | Idempotencia `id_local` verificada en API y **86/86 pruebas nativas `flutter test` aprobadas**. | Sin defectos abiertos. |
| **Visión Artificial** | `CP-008`, `CP-009` | Servicio activo (`:8001`), calibración ArUco cargada (`6.6 px/cm`), Huxley exacto (`111.45 kg`) y rechazo limpio `422` ante imagen corrupta. | `BUG-004` (`xgboost_activo: false`, operando solo en fallback Huxley). |

---

## 3. Conclusión Sustentada y Recomendación de Liberación

* **Recomendación de liberación:** **`[X] Apto con observaciones (condicionado al cierre de BUG-001 y BUG-002)`**
* **Sustentación técnica:**  
  PorciTech 4.0 demuestra excelente desempeño (`< 10 ms` en endpoints internos), arquitectura Docker saludable, respaldo PostgreSQL íntegro (`286,945 bytes`), 100% de aprobación en sus suites automatizadas (`12/12 pytest` y `86/86 flutter test`) y protecciones críticas activas (tope biológico de pesaje, sanitización contra *Formula Injection*, idempotencia offline e integridad referencial de corrales).  
  Sin embargo, **no se recomienda liberar a producción sin cerrar previamente los 2 defectos de severidad Alta**:
  1. **`BUG-001`:** Tipar el campo `sexo` con `Literal["hembra", "macho"]` en Pydantic y ocultar trazas SQL en respuestas HTTP 500.
  2. **`BUG-002`:** Agregar `require_roles(["administrador", "veterinario"])` en `GET /api/v1/reportes/exportar`.
  Una vez aplicados ambos ajustes y ejecutada la prueba de regresión con `test_porcitech_qa_suite.py`, el sistema quedará apto para liberación productiva en la Granja La Rejoya.
