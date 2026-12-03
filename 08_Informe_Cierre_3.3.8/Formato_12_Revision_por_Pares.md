# Formato 12. Bitácora de revisión por pares / revisión técnica

> **Actividad de la guía:** 3.3.4 – 3.3.8 y 3.4  
> **Aprendiz:** Santiago Avirama  
> **Modalidad:** Revisión técnica asistida (Instructor QA / Autoevaluación con lista de chequeo de trazabilidad)

| Artefacto | Revisor | Criterio | Hallazgo / recomendación | Ajuste realizado | Fecha |
| :--- | :--- | :--- | :--- | :--- | :-: |
| **Plan de pruebas (F4) e Inventario (F1)** | Revisión técnica QA (Instructor) | Requisitos verificables, sin ambigüedades y cobertura de los 4 módulos de PorciTech | Inicialmente el alcance contemplaba solo Backend; se recomendó cubrir los 4 componentes (Backend, Web, Móvil, IA) y cuantificar umbrales ambiguos (`RF-03`, `RF-06`, `RNF-02`). | Se amplió el Formato 1 a 12 requisitos integrales (`8 RF + 4 RNF`) con umbrales medibles (`0.5–450/500 kg`, `< 1000 ms`). | 2026-12-03 |
| **Casos y datos de prueba (F5–F6)** | Revisión técnica QA (Instructor) | Reproducibilidad, coincidencia con rutas reales de la API y protección de privacidad | Se ajustaron las rutas reales detectadas en `api.py` (`/pesajes/manual`, `/pesajes/calibracion`, `/animales/qr/{codigo}`) y se garantizó uso exclusivo de datos sintéticos. | Se actualizaron los casos, datos (`DT-01..DT-15`) y el script `test_porcitech_qa_suite.py`. | 2026-12-03 |
| **Defectos registrados (F9)** | Revisión técnica QA (Instructor) | Evidencia preservada, pasos reproducibles y diferenciación severidad vs. prioridad | Se verificó que antes de la re-prueba `EX-006-R1` quedara preservada la evidencia JSON original del error `500` con fuga SQL (`BUG-001`). | Se archivó `BUG-001_animales_500_enum_sql_leak.json` y se documentaron los 4 bugs reales con acciones de corrección concretas. | 2026-12-03 |
| **Informe final (F11) y Trazabilidad (F2)** | Revisión técnica QA (Instructor) | Coherencia matemática de fórmulas y trazabilidad 100% cerrada | Se validó consistencia entre casos aprobados/fallidos (`9/12` y `3/12`), defectos abiertos (`2 Altos`, `2 Medios`) y dictamen (*Apto con observaciones*). | Matriz Formato 2 cerrada al 100% y métricas verificadas en Formato 11. | 2026-12-03 |
