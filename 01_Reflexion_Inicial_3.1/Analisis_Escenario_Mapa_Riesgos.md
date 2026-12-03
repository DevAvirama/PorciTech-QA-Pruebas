# Actividad 3.1 — Reflexión Inicial: "¿Funciona significa que está bien?"

> **Aprendiz:** Santiago Avirama  
> **Programa:** Tecnólogo en Análisis y Desarrollo de Software (ADSO) — Ficha 3176243  
> **Proyecto Formativo:** PorciTech 4.0 (Backend FastAPI, Portal Web Next.js, App Móvil Flutter y Visión Artificial)  
> **Evidencia de aprendizaje:** Análisis de escenario y mapa de riesgos  
> **Criterio de evaluación:** Reconoce la necesidad de verificar y argumenta consecuencias de fallos.  
> **Fecha:** 2026-12-03

---

## 1. Cinco situaciones donde PorciTech 4.0 podría fallar aunque aparentemente funcione

| # | Módulo de PorciTech | Situación (¿Qué ocurre?) | ¿Por qué aparenta funcionar? | Consecuencia para el Usuario | Consecuencia para el Negocio | Consecuencia para la Seguridad / Integridad | Nivel de Riesgo |
| :-: | :--- | :--- | :--- | :--- | :--- | :--- | :-: |
| **1** | **Backend API (`auth` / `usuarios` — RBAC)** | En el portal web el menú oculta botones administrativos al rol `OPERARIO`, pero el endpoint del backend no valida el rol y responde `200 OK` si el operario envía la petición directamente con su token JWT. | Al probar solo navegando por la interfaz web, los botones no aparecen y no ocurre ningún error visible. | Un operario o tercero con credenciales básicas puede ejecutar acciones no autorizadas y alterar datos de otros usuarios. | Pérdida de control administrativo, borrado accidental o malintencionado de registros productivos y desconfianza en el sistema. | **Vulnerabilidad crítica de escalamiento de privilegios (Broken Access Control)** que compromete la confidencialidad e integridad de toda la base de datos. | **Alto** |
| **2** | **Web + BD (`sanidad` / `inventario` — FEFO)** | Un veterinario registra la aplicación de una vacuna o un despacho de alimento seleccionando un lote cuya fecha de vencimiento ya expiró, y el sistema guarda el registro mostrando *"Operación exitosa"*. | El formulario envía los datos, responde sin errores HTTP y el movimiento queda visible en pantalla. | El veterinario y el operario confían en que el animal quedó inmunizado y el inventario está sano cuando en realidad se usó un insumo caducado. | Riesgo sanitario grave en el hato porcino, pérdida de animales, incumplimiento de Buenas Prácticas Porcícolas (BPP) y posibles sanciones en auditorías del **ICA**. | Se rompe la integridad de la trazabilidad del **Pasaporte QR** y la cadena de inocuidad alimentaria. | **Alto** |
| **3** | **Backend + Web (`reportes` — Excel `.xlsx`)** | Al exportar un reporte productivo a Excel, el archivo `.xlsx` descarga correctamente y abre sin errores, pero contiene un campo de texto ingresado previamente que inicia con `=CMD|...` o `=HYPERLINK(...)` sin sanitizar. | La descarga finaliza con HTTP `200 OK` y el archivo abre normalmente en Microsoft Excel o LibreOffice Calc. | El administrador abre el reporte confiando en que es seguro y puede ejecutar comandos no deseados o abrir enlaces maliciosos. | Riesgo operativo y reputacional si los reportes oficiales compartidos con directivos o entes externos contienen fórmulas maliciosas o corrompen cálculos. | **Vulnerabilidad de Inyección de Fórmulas (Formula / CSV Injection)** en el equipo del usuario que abre el archivo exportado. | **Alto** |
| **4** | **App Móvil Flutter + BD (Cola Offline / Outbox)** | Un operario registra un pesaje o una ración sin conexión a internet en el galpón; al volver el Wi-Fi, por latencia de red la app reenvía dos veces el mismo `id_local` y el servidor responde `201 Created` en ambos intentos. | En el celular aparece *"Sincronización completada"* sin ningún mensaje de error ni bloqueo. | El operario no percibe el duplicado y asume que el historial del cerdo y el consumo del corral son exactos. | Se distorsionan los indicadores productivos clave (**GMD** en TimescaleDB y **FCR**, que representa ~75% del costo de producción) y se descuadra el Kárdex de bodega. | Pérdida de integridad y consistencia transaccional por fallo en la idempotencia (`pg_advisory_xact_lock` / índices únicos). | **Alto** |
| **5** | **Visión Artificial (`vision-artificial` — Pesaje IA)** | El módulo de visión artificial procesa una imagen o fotograma RTSP y devuelve un peso estimado (ej. `85.0 kg`) sin error visible, pero sin marcador **ArUco** calibrado correctamente o con oclusión parcial entre dos cerdos. | El endpoint retorna un número coherente a simple vista y se guarda en la serie temporal sin lanzar excepciones. | El operario toma decisiones de clasificación, dosificación o despacho basándose en un peso biométrico falso. | **Alto impacto económico y productivo:** alimentaciones mal dosificadas, curvas de crecimiento (GMD) y conversión alimenticia (FCR) erróneas, y pérdidas directas al vender animales fuera del peso real de mercado. | Contaminación silenciosa de los datos históricos en TimescaleDB, degradando la confiabilidad del sistema de IA y de los reportes gerenciales. | **Crítico / Alto** |

---

## 2. Mapa de Riesgos Consolidado

| # | Escenario | Probabilidad | Impacto | Nivel de Riesgo | Dimensión Más Crítica | Medida de Verificación Propuesta |
| :-: | :--- | :-: | :-: | :-: | :--- | :--- |
| **1** | Escalamiento de privilegios RBAC en API | Media | Crítico | **Alto** | Seguridad | Probar endpoints protegidos directamente vía API/Swagger y `pytest` usando token de `OPERARIO` y verificar respuesta `403 Forbidden`. |
| **2** | Registro de lote vencido (FEFO / ICA) | Media | Crítico | **Alto** | Negocio / Sanidad | Diseñar casos con valores límite de fecha (vencido ayer, vence hoy, vence en 15 días) y verificar bloqueo automático. |
| **3** | Formula Injection en exportación Excel | Baja | Alto | **Alto** | Seguridad | Inyectar datos sintéticos con prefijos `=`, `+`, `-`, `@` y verificar sanitización (`'`) en el `.xlsx` generado. |
| **4** | Duplicación de registros en sincronización Offline | Alta | Alto | **Alto** | Integridad / Negocio | Probar reenvío concurrente del mismo `id_local` y validar transición de estados de la cola Outbox e idempotencia en BD. |
| **5** | Estimación de peso IA sin calibración ArUco / con oclusión | Alta | Crítico | **Crítico / Alto** | Negocio / Usuario | Probar inferencia con y sin marcador ArUco, imágenes inválidas y umbrales de confianza YOLOv8, validando activación de fallback o rechazo controlado. |

---

## 3. Conclusión Reflexiva: Calidad, Pruebas y Priorización de Riesgo

* **¿Qué es calidad de software?**  
  Es el grado en que el software se comporta de manera consistente, segura y confiable cumpliendo criterios verificables para el propósito real para el que fue creado, satisfaciendo las necesidades del usuario y las reglas del negocio (no solo "que abra o compile").
* **¿Qué es prueba de software?**  
  Es el conjunto de actividades planificadas (manuales y automatizadas) que permiten verificar con evidencia objetiva si el software cumple los requisitos esperados, descubrir defectos antes de liberar y reducir riesgos para tomar decisiones informadas. *(En QA, las pruebas demuestran la presencia de defectos y ayudan a elevar la confianza del producto, más que garantizar una perfección absoluta del 100%).*
* **Escenario más peligroso para la granja:**  
  La **estimación de peso por Visión Artificial sin calibración ArUco válida (Escenario #5)** representa uno de los riesgos más críticos para la operación diaria de PorciTech 4.0, ya que el pesaje sin contacto es el núcleo diferenciador del sistema y alimenta directamente los cálculos de GMD, FCR (75% del costo de producción) y decisiones comerciales; un dato erróneo silencioso afecta simultáneamente al usuario, la rentabilidad del negocio y la integridad histórica de los datos.
