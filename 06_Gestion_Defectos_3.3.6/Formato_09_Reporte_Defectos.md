# Formato 9. Reporte y seguimiento de defectos

> **Actividad de la guía:** 3.3.6 Registrar, clasificar y hacer seguimiento a defectos  
> **Aprendiz:** Santiago Avirama  
> **Fecha:** 2026-12-03  
> **Criterio aplicado:** Diferenciación estricta entre **Severidad** (impacto técnico/funcional) y **Prioridad** (urgencia de atención para el negocio).

| ID defecto | Caso asociado | Título / descripción | Pasos reproducibles | Esperado vs. obtenido | Severidad | Prioridad | Estado / responsable |
| :--- | :--- | :--- | :--- | :--- | :-: | :-: | :--- |
| **BUG-001** | CP-006 (`EX-006`) | Error HTTP `500` y fuga de consulta SQL cruda al enviar `sexo` fuera del enum en `POST /api/v1/animales` | 1. Autenticarse como `admin@sigep.com`.<br>2. Enviar `POST /api/v1/animales` con `"sexo": "H"` y campos obligatorios válidos.<br>3. Observar respuesta HTTP y logs de `porcitech-api`. | **Esperado:** HTTP `422 Unprocessable Entity` indicando valores permitidos (`hembra` / `macho`) sin detalles internos.<br>**Obtenido:** HTTP `500 Internal Server Error` exponiendo `sqlalchemy.exc.DBAPIError` y el `INSERT INTO animales...` completo en `detail`.<br>**Evidencia:** `05_.../evidencias/BUG-001_animales_500_enum_sql_leak.json` | **Alta** | **Alta** | Abierto / Santiago Avirama |
| **BUG-002** | CP-002 (`EX-002`) | Falta restricción RBAC en `GET /api/v1/reportes/exportar`: rol `OPERARIO` puede descargar reportes oficiales Excel/PDF | 1. Iniciar sesión con cuenta de rol `OPERARIO`.<br>2. Enviar `GET /api/v1/reportes/exportar?formato=xlsx&tipo=consolidado` con el token Bearer del operario.<br>3. Verificar código HTTP. | **Esperado:** HTTP `403 Forbidden`, ya que según `MANUAL_DE_USUARIO.md` §1.3 la exportación oficial corresponde a `ADMINISTRADOR` / `VETERINARIO`.<br>**Obtenido:** HTTP `200 OK` descargando el reporte consolidado completo.<br>**Evidencia:** `05_.../evidencias/EX-002_rbac_permisos.json` | **Alta** | **Alta** | Abierto / Santiago Avirama |
| **BUG-003** | CP-002 (`EX-002`) | Inconsistencia de validación de correo entre `POST /api/v1/usuarios` y `POST /api/v1/auth/login` | 1. Como `ADMINISTRADOR`, crear usuario con correo terminado en `.test` (ej. `qa_operario@porcitech.test`) vía `POST /api/v1/usuarios`.<br>2. Intentar iniciar sesión con ese usuario en `POST /api/v1/auth/login`. | **Esperado:** Validación consistente en ambos endpoints (o ambos rechazan `.test` con `422`, o ambos lo permiten).<br>**Obtenido:** `POST /usuarios` retorna `201 Created`, pero `POST /auth/login` rechaza el mismo correo con `422` (*special-use or reserved name*), dejando cuentas inutilizables. | **Media** | **Media** | Abierto / Santiago Avirama |
| **BUG-004** | CP-009 (`EX-009`) | Modelo regresor `XGBoost` inactivo en el servicio de Visión Artificial (`xgboost_activo: false`) | 1. Autenticarse como `admin@sigep.com`.<br>2. Consultar `GET /api/v1/pesajes/calibracion`.<br>3. Revisar el campo `xgboost_activo` en la respuesta JSON. | **Esperado:** `yolo_activo: true` y `xgboost_activo: true` operando el motor híbrido completo.<br>**Obtenido:** `yolo_activo: true` pero `xgboost_activo: false`, forzando fallback únicamente a la ecuación alométrica de Huxley.<br>**Evidencia:** `05_.../evidencias/EX-009_vision_aruco_corrupta.json` | **Media** | **Baja** | Abierto / Santiago Avirama |

---

### Acciones de Corrección Recomendadas
1. **BUG-001:** Tipar `sexo: Literal["hembra", "macho"]` en `AnimalBase` (`app/schemas/animal.py`) y configurar manejador global de excepciones para nunca exponer trazas SQL en producción.
2. **BUG-002:** Reemplazar `Depends(get_current_user)` por `Depends(require_roles(["administrador", "veterinario"]))` en `reportes.py` línea 429.
3. **BUG-003:** Usar el mismo validador `EmailStr` en `UserCreate` (`app/schemas/user.py`) que en `LoginRequest`.
4. **BUG-004:** Verificar ruta/carga de `modelo_peso_xgboost.json` dentro del contenedor `porcitech-api` / `porcitech-vision`.
