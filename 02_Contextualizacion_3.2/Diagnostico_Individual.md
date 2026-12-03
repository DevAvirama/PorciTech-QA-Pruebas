# Actividad 3.2 — Diagnóstico Individual de Pruebas de Software

> **Aprendiz:** Santiago Avirama  
> **Programa:** Tecnólogo en Análisis y Desarrollo de Software (ADSO) — Ficha 3176243  
> **Proyecto:** PorciTech 4.0 (Backend FastAPI, Web Next.js, App Móvil Flutter y Visión Artificial)  
> **Fecha:** 2026-12-03

---

## 1. Diferencias Conceptuales Aplicadas a PorciTech 4.0

| Conceptos | Definición con mis palabras | Ejemplo concreto en PorciTech 4.0 |
| :--- | :--- | :--- |
| **Error vs. Defecto vs. Fallo** | **Error** es la equivocación humana al diseñar o programar; **Defecto (bug)** es la falla que queda escrita en el código o requisito; **Fallo** es el comportamiento incorrecto visible al ejecutar el software. | *Error:* el desarrollador olvida poner un tope máximo de peso. *Defecto:* falta validación `<= 450 kg` en `pesajes.py` y el formulario. *Fallo:* el usuario guarda `9500 kg` y daña las métricas GMD del Dashboard. |
| **Verificación vs. Validación** | **Verificación** comprueba si construimos el producto correctamente frente a las especificaciones técnicas; **Validación** confirma si construimos el producto correcto para la necesidad real del usuario final. | *Verificación:* comprobar que `POST /api/v1/auth/login` devuelve JWT `HS256` y HTTP `200`. *Validación:* confirmar con el operario en la Granja La Rejoya que puede escanear un QR y pesar sin internet usando guantes. |
| **Pruebas Estáticas vs. Dinámicas** | **Estáticas** evalúan código, documentación o requisitos **sin ejecutar** el programa; **Dinámicas** requieren **ejecutar** el software con datos de entrada y observar sus salidas. | *Estáticas:* correr `eslint` en `porcitech-nextjs`, `flutter analyze` en `porcitech_mobile` o revisar el `MANUAL_DISENO_TECNICO.md`. *Dinámicas:* ejecutar peticiones en Swagger, navegador o `pytest`. |
| **Caja Negra vs. Caja Blanca** | **Caja Negra** prueba entradas y salidas sin mirar el código interno; **Caja Blanca** inspecciona la estructura interna del código (ramas `if/else`, funciones, queries SQL y cobertura). | *Caja Negra:* enviar `9500 kg` a `POST /api/v1/pesajes` desde Swagger y evaluar la respuesta HTTP. *Caja Blanca:* probar unitariamente la función de fallback de Huxley en `vision-artificial` verificando la rama cuando no hay marcador ArUco. |
| **Pruebas Funcionales vs. No Funcionales** | **Funcionales** verifican **qué** hace el sistema (reglas de negocio); **No Funcionales** verifican **qué tan bien** lo hace (rendimiento, seguridad, usabilidad, compatibilidad y confiabilidad). | *Funcionales:* bloquear vacunas de lotes vencidos (FEFO) o calcular parto a +114 días. *No Funcionales:* responder en `< 500 ms` (rendimiento), diseño responsivo móvil (usabilidad/compatibilidad) y bloqueo RBAC `403` (seguridad). |

---

## 2. Niveles y Tipos de Prueba en PorciTech 4.0

* **Prueba Unitaria:** Validar funciones aisladas sin dependencias externas, como la ecuación alométrica de Huxley en `vision-artificial`, la sanitización de fórmulas Excel en `reportes.py` o la lógica de la cola `Outbox` en Flutter.
* **Prueba de Integración:** Comprobar la interacción entre FastAPI y PostgreSQL/TimescaleDB (ej. descuento FEFO en Kárdex, candado `pg_advisory_xact_lock` para idempotencia, y comunicación worker de visión → API).
* **Prueba de Sistema:** Probar flujos completos de extremo a extremo sobre el sistema desplegado en Docker (ej. login web → alta de cerdo → consulta pública `/trace/[id]`).
* **Prueba de Aceptación:** Validar con criterios del negocio porcícola (ICA / Porkcolombia / Product Owner Ing. Pablo Antonio Ortiz) que los reportes, pasaporte QR y operación offline cumplen las necesidades reales de la granja.
* **Tipos clave aplicados a PorciTech 4.0:**
  * *Humo (Smoke):* verificar que los contenedores Docker (`api`, `web`, `vision`, `db`) y `/health` respondan antes de probar.
  * *Regresión:* re-ejecutar pruebas críticas tras corregir un defecto (ej. tras limitar el peso máximo).
  * *Exploratorias:* navegar libremente módulos de campo (móvil/web) buscando comportamientos inesperados.
  * *Seguridad, Rendimiento, Usabilidad y Compatibilidad:* RBAC/JWT, latencia API/inferencia IA, interfaz móvil y soporte de navegadores.

---

## 3. Relación con el Ciclo de Vida del Software

En **PorciTech 4.0**, las pruebas no son una etapa aislada al final del desarrollo, sino una actividad transversal del ciclo de vida (enfoque *Shift-Left Testing*): comienzan desde el análisis de requisitos (pruebas estáticas para detectar ambigüedades antes de programar), continúan en construcción con pruebas unitarias e integración continua, y culminan en despliegue con pruebas de sistema, regresión y aceptación. Detectar un defecto en requisitos o desarrollo cuesta una fracción del impacto que tendría descubrirlo en producción en la granja (como un dato sanitario erróneo ante el ICA).
