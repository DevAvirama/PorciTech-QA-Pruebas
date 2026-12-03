# Actividad 3.4 — Proyecto Integrador: "Validación de una solución de software"

> **Aprendiz:** Santiago Avirama  
> **Programa:** Tecnólogo en Análisis y Desarrollo de Software (ADSO) — Ficha 3176243  
> **Proyecto Formativo:** PorciTech 4.0 Integral  
> **Repositorio versionado reproducible:** https://github.com/DevAvirama/PorciTech-QA-Pruebas  
> **Fecha de entrega:** 2026-12-03

---

## 1. Lista de Chequeo del Paquete Versionado (100% Completo)

- [x] `01_Reflexion_Inicial_3.1/Analisis_Escenario_Mapa_Riesgos.md` (5 escenarios de falla aparente + mapa de riesgos + conclusión)
- [x] `02_Contextualizacion_3.2/Diagnostico_Individual.md` y `Mapa_Conceptual.md` (conceptos + diagrama Mermaid)
- [x] `03_Requisitos_y_Estrategia_3.3.1-3.3.3/Formato_01_Inventario_Requisitos.md` (8 RF + 4 RNF + requisitos ambiguos clarificados)
- [x] `03_Requisitos_y_Estrategia_3.3.1-3.3.3/Formato_02_Matriz_Trazabilidad.md` (100% trazada de requisito a evidencia y bug)
- [x] `03_Requisitos_y_Estrategia_3.3.1-3.3.3/Formato_03_Clasificacion_Pruebas.md` (niveles, tipos y 4 técnicas obligatorias)
- [x] `03_Requisitos_y_Estrategia_3.3.1-3.3.3/Formato_04_Plan_de_Pruebas.md` (`PLAN-QA-PORCITECH-v1.0`)
- [x] `04_Diseno_Casos_y_Datos_3.3.4/Formato_05_Casos_de_Prueba.md` (`CP-001..CP-012`)
- [x] `04_Diseno_Casos_y_Datos_3.3.4/Formato_06_Datos_de_Prueba.md` (`DT-01..DT-15` sintéticos)
- [x] `05_Ambiente_y_Ejecucion_3.3.5/Formato_07_Verificacion_Ambiente.md` + `evidencias/ENV_docker_y_pgdump.txt`
- [x] `05_Ambiente_y_Ejecucion_3.3.5/Formato_08_Registro_Ejecucion.md` + `evidencias/EX-001..EX-012` + `BUG-001_*.json`
- [x] `06_Gestion_Defectos_3.3.6/Formato_09_Reporte_Defectos.md` (`BUG-001..BUG-004` reales)
- [x] `07_Automatizacion_3.3.7/Formato_10_Pruebas_Automatizadas.md` + `scripts/test_porcitech_qa_suite.py` + `scripts/pytest_y_flutter_report.txt`
- [x] `08_Informe_Cierre_3.3.8/Formato_11_Metricas_Informe_Cierre.md` (métricas reales y dictamen)
- [x] `08_Informe_Cierre_3.3.8/Formato_12_Revision_por_Pares.md` (bitácora de revisión y ajustes)

---

## 2. Guion de Sustentación Técnica (6 minutos)

1. **Apertura y Reflexión (1 min):** Explicar por qué en PorciTech 4.0 *"funcionar no significa estar bien"* (ej. pesaje IA sin ArUco, lote vencido FEFO o fuga de permisos RBAC) y presentar el alcance integral sobre los 4 componentes (Backend, Web, Móvil e IA).
2. **Planeación y Diseño (1.5 min):** Mostrar cómo se pasó de 12 requisitos verificables (`Formato 1`) a la Matriz de Trazabilidad (`Formato 2`), aplicando las 4 técnicas de diseño (`Formato 3`: tablas de decisión, valores límite, partición de equivalencia y transición de estados) y datos sintéticos sin PII (`Formato 6`).
3. **Ejecución Real y Hallazgos de Defectos (2 min):** Presentar el ambiente Docker + respaldo `pg_dump` (`286,945 bytes`), las latencias `< 10 ms` y los **4 defectos reales descubiertos (`Formato 9`)**, destacando **`BUG-001`** (HTTP `500` + fuga SQL en `POST /animales` con `sexo="H"`) y **`BUG-002`** (rol `OPERARIO` logrando descargar reportes Excel oficiales).
4. **Automatización, Métricas y Cierre (1.5 min):** Mostrar la ejecución reproducible de `pytest` (`12/12 passed` en `2.00 s`) y `flutter test` (`86/86 passed` en `5 s`), cerrar con las métricas del `Formato 11` (`100%` cobertura, `75%` aprobación estricta / `25%` con hallazgos) y sustentar el dictamen **Apto con observaciones** condicionado al cierre de `BUG-001` y `BUG-002`.

---

## 3. Lecciones Aprendidas

1. **Las pruebas de caja negra directas sobre la API descubren brechas invisibles en la interfaz:** ocultar botones en Next.js no protege el endpoint si falta `require_roles` en FastAPI (`BUG-002`).
2. **Validar datos frontera y enumeraciones en Pydantic protege la seguridad:** una sola validación faltante en `sexo` provocó un error `500` que filtró la sentencia SQL de PostgreSQL (`BUG-001`).
3. **Automatizar pruebas repetibles ahorra tiempo y asegura regresión:** con `pytest` y `flutter test` se pueden re-verificar 98 comprobaciones en menos de 7 segundos tras aplicar cada corrección.
