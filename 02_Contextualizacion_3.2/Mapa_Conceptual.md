# Actividad 3.2 — Mapa Conceptual de Pruebas de Software

> **Aprendiz:** Santiago Avirama  
> **Proyecto:** PorciTech 4.0

```mermaid
flowchart TD
    ROOT["Pruebas y Calidad de Software (PorciTech 4.0)"]
    ROOT --> F["Fundamentos"]
    F --> F1["Error -> Defecto -> Fallo"]
    F --> F2["Verificación vs. Validación"]
    F --> F3["Estáticas vs. Dinámicas"]

    ROOT --> N["Niveles de Prueba"]
    N --> N1["Unitaria"]
    N --> N2["Integración"]
    N --> N3["Sistema"]
    N --> N4["Aceptación"]

    ROOT --> T["Tipos de Prueba"]
    T --> T1["Funcionales: Humo, Regresión, Exploratorias"]
    T --> T2["No Funcionales: Seguridad, Rendimiento, Usabilidad, Compatibilidad"]

    ROOT --> D["Técnicas de Diseño"]
    D --> D1["Caja Negra: Partición, Valores Límite, Tablas de Decisión, Transición de Estados"]
    D --> D2["Caja Blanca: Cobertura de código y ramas"]
```
