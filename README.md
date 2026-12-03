# PorciTech 4.0 — Portafolio de Pruebas y Calidad de Software (QA)

> **Programa:** Tecnólogo en Análisis y Desarrollo de Software (ADSO) — Ficha 3176243  
> **Guía oficial:** `Guia_ADSO_Rider.pdf` (GFPI-F-135 V04 — Pruebas de software)  
> **Competencia:** Construcción del software · **RAP:** Realizar pruebas al software para verificar su funcionalidad  
> **Estructura Anti-Conflictos:** Cada integrante trabaja **ÚNICAMENTE** dentro de su propia carpeta en `integrantes/<nombre>/` y en su rama `qa/<nombre>`.

---

## 1. Reparto de Roles, Carpetas Exclusivas y Rangos de IDs

| Integrante | Carpeta Exclusiva | Rama Git | Dominio PorciTech | IDs Exclusivos | Par Revisor (F12) |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Santiago Avirama** | `integrantes/santiago/` (+ `consolidado/` al final) | `qa/santiago` | Backend API (`auth`, `usuarios`, `reportes`, `dashboard`), JWT/RBAC, SMTP, Excel/PDF, BD | `RF-01..05` · `RNF-01..02`<br>`CP-101..108` · `DT-101..`<br>`EX-101..` · `BUG-101..` | Revisa a **Camilo** |
| **Camilo Velasco** | `integrantes/camilo/` | `qa/camilo` | Web Next.js (`login`, `dashboard`, `/trace/[id]`), `animales`, `corrales`, `inventario` (FEFO), `alimentacion` (FCR) | `RF-06..10` · `RNF-03..04`<br>`CP-201..208` · `DT-201..`<br>`EX-201..` · `BUG-201..` | Revisa a **Mariana** |
| **Mariana Guapacha** | `integrantes/mariana/` | `qa/mariana` | App Móvil Flutter, Offline-First / Outbox, QR, `sanidad`, `reproduccion`, UX | `RF-11..15` · `RNF-05..06`<br>`CP-301..308` · `DT-301..`<br>`EX-301..` · `BUG-301..` | Revisa a **Juan David** |
| **Juan David Ocampo** | `integrantes/juandavid/` | `qa/juandavid` | Visión Artificial (YOLOv8, XGBoost, ArUco, Huxley, RTSP), `pesajes` | `RF-16..20` · `RNF-07..08`<br>`CP-401..408` · `DT-401..`<br>`EX-401..` · `BUG-401..` | Revisa a **Santiago** |

---

## 2. Regla de Oro para CERO Conflictos en GitHub

1. **NUNCA edites archivos fuera de tu carpeta `integrantes/<tu_nombre>/`.**
2. **NUNCA subas directo a `main`** (usa tu rama `qa/<tu_nombre>` y abre Pull Request).
3. **Solo Santiago** consolida al final las entregas en `consolidado/` después de hacer merge de los 4 Pull Requests.

### Comandos exactos para cada integrante

```bash
# 1. Clonar el repositorio (solo la primera vez)
git clone https://github.com/DevAvirama/PorciTech-QA-Pruebas.git
cd PorciTech-QA-Pruebas

# 2. Crear tu rama personal (cambia <nombre> por: santiago, camilo, mariana o juandavid)
git checkout -b qa/<nombre>

# 3. Editar SOLO los 8 archivos dentro de integrantes/<nombre>/ y guardar capturas en evidencias/

# 4. Guardar y subir tus avances sin conflictos
git add integrantes/<nombre>/
git commit -m "docs(<nombre>): avance evidencias QA PorciTech"
git push -u origin qa/<nombre>
```

Al terminar, abre un **Pull Request** en GitHub desde `qa/<nombre>` hacia `main`.

---

## 3. Orden de Trabajo Diario (8 Archivos por Integrante)

Cada carpeta `integrantes/<nombre>/` ya tiene los 8 archivos preconfigurados con tus IDs y tablas exactas de la guía:

1. `01_reflexion_3.1.md` — 2 escenarios de falla aparente (usuario, negocio, seguridad).
2. `02_diagnostico_mapa_3.2.md` — Diagnóstico conceptual individual + tu rama del mapa conceptual.
3. `03_requisitos_F1_F3.md` — Formato 1 (5 RF + 2 RNF) + Formato 3 (Clasificación y técnicas) + riesgos para Formato 4.
4. `04_casos_datos_F5_F6.md` — Formato 5 (8 casos `CP-xxx`) + Formato 6 (Datos sintéticos `DT-xxx`).
5. `05_ambiente_ejecucion_F7_F8.md` — Formato 7 (Checklist ambiente) + Formato 8 (Ejecución `EX-xxx` + capturas en `evidencias/`).
6. `06_defectos_F9.md` — Formato 9 (Reportes `BUG-xxx`, severidad vs. prioridad y re-pruebas).
7. `07_automatizacion_F10.md` — Formato 10 (1 prueba automatizada real + script/log en `scripts/`).
8. `08_revision_par_F12.md` — Formato 12 (Revisión cruzada al compañero asignado).

---

## 4. Entorno de Pruebas Estándar (PorciTech 4.0)

Antes de ejecutar `05_ambiente_ejecucion_F7_F8.md`, todos deben levantar la misma versión del proyecto con `docker-compose.yml` y la BD cargada con `ScriptsSQL/init.sql` y `ScriptsSQL/seed_demo.sql`:

* **Administrador:** `admin@sigep.com` / `admin123`
* **Veterinario:** `vet@sigep.com` / `vet123`
* **Operario:** `operario@sigep.com` / `operario123`
