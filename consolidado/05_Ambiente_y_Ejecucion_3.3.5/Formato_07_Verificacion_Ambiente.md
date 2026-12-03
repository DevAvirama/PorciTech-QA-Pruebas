# Formato 7. Lista de verificación del ambiente

> **Actividad de la guía:** 3.3.5 Preparar ambiente y ejecutar pruebas  
> **Instrucción:** Diligenciar antes de iniciar la ejecución de casos. Cada integrante registra o valida su ambiente local antes de probar.

| Ítem | Configuración esperada | Resultado observado | Cumple (Sí/No/NA) | Evidencia / observación |
| :--- | :--- | :--- | :-: | :--- |
| Versión de aplicación | PorciTech 4.1.0 (commit Git unificado del equipo) | | | |
| Navegador / dispositivo | Chrome/Firefox actualizados · Emulador o Android 8+ (Flutter) | | | |
| Conectividad / servicios | `docker-compose.yml` arriba: API (`:8000`), Web (`:3000`), TimescaleDB (`:5432`) | | | |
| Base de datos / datos sintéticos | `ScriptsSQL/init.sql` + `ScriptsSQL/seed_demo.sql` cargados sin errores | | | |
| Roles y permisos | Cuentas activas: `admin@sigep.com`, `vet@sigep.com`, `operario@sigep.com` | | | |
| Variables / configuración | Archivos `.env` / `.env.local` configurados sin credenciales productivas reales | | | |
| Logs disponibles | Acceso a `docker compose logs` y consola de navegador / Flutter / Python | | | |
| Respaldo / restauración (si aplica) | Script SQL de reinicio limpio probado para repetir ejecuciones | | | |
