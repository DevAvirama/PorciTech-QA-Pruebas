# Formato 6. Diseño de datos de prueba

> **Actividad de la guía:** 3.3.4 Diseñar casos y datos de prueba  
> **Aprendiz:** Santiago Avirama  
> **Fecha:** 2026-12-03  
> **Política de privacidad:** Todos los registros definidos en esta tabla son **100% datos sintéticos de laboratorio**; no se utilizan cédulas, correos personales ni información real de usuarios o fincas privadas.

| ID dato | Campo / variable | Clase (válido, inválido, límite) | Valor sintético | Resultado esperado | Privacidad |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **DT-01** | `email` / `password` (Admin) | Válido | `admin@sigep.com` / `admin123` | HTTP `200 OK` + JWT válido rol `ADMINISTRADOR` | Sintético (cuenta demo) |
| **DT-02** | `email` / `password` | Inválido | `admin@sigep.com` / `ClaveIncorrecta999!` | HTTP `401 Unauthorized` | Sintético |
| **DT-03** | `email` / `password` (Operario) | Válido (rol restringido) | `operario@sigep.com` / `operario123` | Login `200 OK`, pero `403 Forbidden` en `/api/v1/usuarios` | Sintético (cuenta demo) |
| **DT-04** | `fecha_vencimiento` (Lote FEFO) | Inválido / Límite pasado | Lote vencido (ej. `2026-01-15`, anterior a hoy) | Bloqueo sanitario HTTP `400`/`422` | Sintético |
| **DT-05** | `fecha_vencimiento` (Alerta ICA) | Límite (`<= 30 días`) | Lote con vencimiento dentro de los próximos `15 días` | Visible en alerta preventiva de caducidad ICA | Sintético |
| **DT-06** | `peso_kg` (Pesaje manual) | Válido | `24.5` | HTTP `201 Created` y persistencia en TimescaleDB | Sintético |
| **DT-07** | `peso_kg` (Pesaje manual) | Inválido / Límite inferior | `-5.0` (y `0.0`) | HTTP `422 Unprocessable Entity` | Sintético |
| **DT-08** | `peso_kg` (Pesaje manual) | Límite superior / Atípico | `9500.0` (`> 450 kg` límite biológico) | Debe ser rechazado (`400`/`422`); si se guarda, reportar `BUG` | Sintético |
| **DT-09** | `codigo_qr` (`/trace/[id]`) | Válido | Código QR de ejemplar activo en BD semilla | HTTP `200 OK` sin sesión, ficha pública sanitizada | Sintético |
| **DT-10** | `codigo_qr` (`/trace/[id]`) | Inválido | `QR-INEXISTENTE-999999` | Respuesta controlada `404` / aviso de no encontrado | Sintético |
| **DT-11** | `codigo_arete` (Alta animal) | Válido + Duplicado | `PT-QA-999` (1ra vez nuevo; 2da vez repetido) | 1ra vez `201 Created`; 2da vez rechazo por unicidad | Sintético |
| **DT-12** | `id_local` (Sincronización Offline) | Excepcional (reenvío doble) | `qa-sync-uuid-20261203-001` enviado 2 veces | 1 único registro persistido (idempotencia garantizada) | Sintético |
| **DT-13** | `area_cm2` (Alometría Huxley) | Válido y Límite (`0`) | `3000.0 cm²` y `0.0 cm²` | `~111.5 kg` para `3000 cm²`; `0.0 kg` o rechazo para `0` | Sintético |
| **DT-14** | Archivo de imagen (Visión IA) | Excepcional / Corrupto | `b"NOT_A_VALID_JPEG_FILE_QA"` (`corrupto.jpg`) | Error controlado (`400`/`422`) sin caída del servicio | Sintético |
| **DT-15** | Celdas texto Excel (`reportes.py`) | Excepcional (Seguridad) | `=CMD|' /C calc'!A0`, `+2+2`, `-1+1`, `@SUM(A1)` | Prefijo `'` antepuesto a cada celda peligrosa | Sintético |
