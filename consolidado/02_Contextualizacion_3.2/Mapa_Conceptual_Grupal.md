# Actividad 3.2 — Mapa Conceptual Grupal de Pruebas de Software

> **Equipo:** Santiago Avirama, Camilo Velasco, Mariana Guapacha, Juan David Ocampo  
> **Instrucción:** Cada integrante completa su rama asignada en el diagrama Mermaid (o adjunta la imagen exportada desde Miro/Lucidchart/Excalidraw en esta misma carpeta).

---

## Reparto de Ramas
* **Rama 1 (Santiago):** Fundamentos (Error/Defecto/Fallo, Verificación/Validación, Estáticas/Dinámicas)
* **Rama 2 (Camilo):** Niveles de prueba (Unitaria, Integración, Sistema, Aceptación)
* **Rama 3 (Mariana):** Tipos de prueba (Funcionales, No funcionales, Humo, Regresión, Exploratorias, Usabilidad)
* **Rama 4 (Juan David):** Técnicas de diseño (Caja negra/blanca, Partición de equivalencia, Valores límite, Tablas de decisión, Transición de estados) + Ciclo de vida

---

## Diagrama Base (Mermaid editable)

```mermaid
flowchart TD
    ROOT["Pruebas y Calidad de Software (PorciTech 4.0)"]

    ROOT --> R1["1. Fundamentos (Santiago)"]
    R1 --> R1A["Error -> Defecto -> Fallo"]
    R1 --> R1B["Verificación vs. Validación"]
    R1 --> R1C["Estáticas vs. Dinámicas"]

    ROOT --> R2["2. Niveles de Prueba (Camilo)"]
    R2 --> R2A["Unitaria"]
    R2 --> R2B["Integración"]
    R2 --> R2C["Sistema"]
    R2 --> R2D["Aceptación"]

    ROOT --> R3["3. Tipos de Prueba (Mariana)"]
    R3 --> R3A["Funcionales (Humo, Regresión, Exploratorias)"]
    R3 --> R3B["No Funcionales (Seguridad, Usabilidad, Rendimiento, Compatibilidad)"]

    ROOT --> R4["4. Técnicas de Diseño (Juan David)"]
    R4 --> R4A["Caja Negra (Partición, Límites, Tablas Decisión, Estados)"]
    R4 --> R4B["Caja Blanca (Cobertura de código/ramas)"]
```

*(Si exportan un diagrama externo en PNG/PDF, guárdenlo aquí como `Mapa_Conceptual_Grupal.png` y enlácenlo debajo).*
