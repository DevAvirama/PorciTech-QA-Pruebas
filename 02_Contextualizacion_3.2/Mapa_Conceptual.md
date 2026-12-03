# Actividad 3.2 — Mapa Conceptual de Pruebas de Software

> **Aprendiz:** Santiago Avirama  
> **Proyecto Formativo:** PorciTech 4.0  
> **Fecha:** 2026-12-03

---

## Mapa Conceptual Integrado al Ciclo de Vida de PorciTech 4.0

```mermaid
flowchart TD
    ROOT["Pruebas y Calidad de Software (PorciTech 4.0)"]

    ROOT --> F["1. Fundamentos"]
    F --> F1["Cadena: Error (humano) -> Defecto (código) -> Fallo (ejecución)"]
    F --> F2["Verificación (cumple especificación) vs. Validación (cumple necesidad real)"]
    F --> F3["Estáticas (sin ejecutar: linters, revisión) vs. Dinámicas (ejecutando SUT)"]

    ROOT --> N["2. Niveles de Prueba"]
    N --> N1["Unitaria (Huxley, sanitización, Outbox)"]
    N --> N2["Integración (FastAPI + TimescaleDB, IA -> API)"]
    N --> N3["Sistema (Flujos E2E Web, API, Móvil, IA)"]
    N --> N4["Aceptación (Reglas ICA, BPP, Granja La Rejoya)"]

    ROOT --> T["3. Tipos de Prueba"]
    T --> T1["Funcionales (Reglas de negocio: FEFO, QR, +114d, FCR)"]
    T --> T2["No Funcionales (Seguridad RBAC, Rendimiento ms, Usabilidad, Compatibilidad)"]
    T --> T3["Operativas (Humo, Regresión, Exploratorias)"]

    ROOT --> D["4. Técnicas de Diseño"]
    D --> D1["Caja Negra (Partición de Equivalencia, Valores Límite, Tablas de Decisión, Transición de Estados)"]
    D --> D2["Caja Blanca (Ramas if/else, Cobertura de código)"]

    ROOT --> C["5. Ciclo de Vida (Trazabilidad)"]
    C --> C1["Requisito (F1) -> Plan (F4) -> Casos/Datos (F5-F6) -> Ejecución (F8) -> Defectos (F9) -> Automatización (F10) -> Informe (F11)"]
```
