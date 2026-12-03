# Formato 3. Matriz de clasificación y selección de pruebas

> **Actividad de la guía:** 3.3.2 Reconocer niveles, tipos y técnicas de prueba  
> **Aprendiz:** Santiago Avirama  
> **Cobertura metodológica:** Incluye los 4 niveles (Unitaria, Integración, Sistema, Aceptación), tipos funcionales/no funcionales y las **4 técnicas de diseño exigidas** (Partición de equivalencia, Valores límite, Tablas de decisión y Transición de estados).

| Elemento | Nivel de prueba | Tipo de prueba | Técnica de diseño | Justificación por riesgo | Responsable |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Autenticación JWT y autorización RBAC (`auth.py`, `usuarios.py`) | Integración / Sistema | Seguridad y Funcional | **Tablas de decisión** (combinaciones Rol × Acción × Token) | Evita escalamiento de privilegios (`OPERARIO` ejecutando acciones de `ADMINISTRADOR`). | Santiago Avirama |
| Inventario FEFO y bloqueo de lotes vencidos (`sanidad.py`, `inventario.py`) | Integración / Sistema | Funcional (Regla ICA) | **Valores límite** (fecha ayer / hoy / +15d / +31d) | Riesgo sanitario crítico y posibles sanciones en auditorías ICA/BPP. | Santiago Avirama |
| Registro de pesaje manual (`pesajes.py`) | Integración / Sistema | Funcional e Integridad | **Valores límite** (`-1`, `0`, `0.5`, `450`, `9500 kg`) | Un peso atípico corrompe el promedio del hato, curvas GMD y cálculo FCR. | Santiago Avirama |
| Pasaporte Sanitario QR público (`/trace/[id]`) | Sistema / Aceptación | Funcional y Seguridad | **Partición de equivalencia** (QR válido / QR inexistente / sin sesión) | Es la cara pública del sistema ante compradores y auditores; no debe filtrar datos privados. | Santiago Avirama |
| Gestión de animales y corrales (`animales.py`, `corrales.py`) | Integración | Funcional y Regresión | **Partición de equivalencia** (arete único vs. duplicado; corral vacío vs. ocupado) | Protege la integridad referencial en PostgreSQL y evita pérdida de historial animal. | Santiago Avirama |
| Cola Offline-First / Outbox (`porcitech_mobile` + `id_local`) | Unitaria / Integración | Confiabilidad y Funcional | **Transición de estados** (`Online -> Offline -> Encolado -> Sincronizado -> Duplicado ignorado`) | En galpones rurales sin Wi-Fi, los reintentos de red son frecuentes y pueden duplicar registros. | Santiago Avirama |
| Motor biométrico de Visión Artificial (`vision-artificial`) | Unitaria / Integración | Funcional y Precisión | **Partición de equivalencia** y **Valores límite** (área válida / cero / imagen corrupta / sin ArUco) | El pesaje sin contacto sustenta decisiones comerciales y de alimentación (75% del costo). | Santiago Avirama |
| Exportación de reportes Excel (`reportes.py`) | Unitaria / Integración | Seguridad (Formula Injection) | **Partición de equivalencia** (texto normal vs. prefijos `=`, `+`, `-`, `@`) | Protege los equipos administrativos contra ejecución de fórmulas maliciosas en Excel. | Santiago Avirama |
| Infraestructura Docker, Latencia API, Responsividad Web y App Flutter | Sistema | No Funcional (Humo, Rendimiento, Usabilidad, Compatibilidad, Confiabilidad) | **Pruebas de humo y exploratorias** + medición de umbrales (`< 1000 ms`, `< 600 px`) | Garantiza disponibilidad del ecosistema completo antes y durante la operación real en granja. | Santiago Avirama |
