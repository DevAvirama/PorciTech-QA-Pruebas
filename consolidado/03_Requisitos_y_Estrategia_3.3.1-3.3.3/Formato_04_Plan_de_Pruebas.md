# Formato 4. Plan de pruebas

> **Actividad de la guía:** 3.3.3 Planificar las pruebas  
> **Responsable de consolidación:** Santiago Avirama (con aportes de todo el equipo PorciTech)

| Campo | Definición del equipo |
| :--- | :--- |
| **Identificador / versión del plan** | `PLAN-QA-PORCITECH-v1.0` |
| **Objetivo y alcance** | *(Definir el objetivo general de verificación de PorciTech 4.0 y los 4 módulos cubiertos)* |
| **Elementos dentro y fuera del alcance** | **Dentro del alcance:** Backend FastAPI, Web Next.js, App Flutter, Visión Artificial.<br>**Fuera del alcance:** Hardware RFID/NFC, PLC de tolvas, plataforma externa SIGMA del ICA (ver `MANUAL_DISENO_TECNICO.md` §1.2). |
| **Estrategia y tipos de prueba** | *(Detallar pruebas manuales, exploratorias, de humo, regresión, seguridad, usabilidad, rendimiento y automatizadas)* |
| **Ambiente, herramientas y configuración** | Docker Compose (`docker-compose.yml`), PostgreSQL 16 + TimescaleDB (`init.sql` + `seed_demo.sql`), FastAPI/Swagger, Next.js, Flutter SDK/Emulador, Python/OpenCV, `pytest`, Playwright/Vitest, `flutter test`. |
| **Roles y responsabilidades** | - **Santiago Avirama:** Líder QA, API/Seguridad/BD (`CP-101..110`), par revisor de Camilo.<br>- **Camilo Velasco:** QA Web/FEFO/FCR (`CP-201..210`), matriz de trazabilidad, par revisor de Mariana.<br>- **Mariana Guapacha:** QA Móvil/Offline/UX (`CP-301..310`), par revisor de Juan David.<br>- **Juan David Ocampo:** QA IA/Visión/Rendimiento (`CP-401..410`), par revisor de Santiago. |
| **Riesgos y contingencias** | *(Listar al menos 4 riesgos técnicos/de cronograma y su plan de contingencia)* |
| **Criterios de entrada** | *(Ej. Entorno Docker arriba, `seed_demo.sql` cargado, Formato 7 diligenciado al 100%, casos revisados en Formato 12)* |
| **Criterios de suspensión / reanudación** | *(Ej. Caída de BD o API bloqueando >30% de casos; se reanuda tras corregir servicio y ejecutar prueba de humo)* |
| **Criterios de salida y aceptación** | *(Ej. 100% de casos críticos ejecutados, 0 defectos críticos abiertos, cobertura de requisitos >= 90%, informe Formato 11 firmado)* |
| **Cronograma y entregables** | Hito 1 (3.1–3.2), Hito 2 (F1–F4), Hito 3 (F5–F6 + F12 R1), Hito 4 (F7–F10), Hito 5 (F11–F12 + Sustentación 3.4). |
