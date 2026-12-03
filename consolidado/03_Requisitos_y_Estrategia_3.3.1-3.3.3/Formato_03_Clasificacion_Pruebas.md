# Formato 3. Matriz de clasificación y selección de pruebas

> **Actividad de la guía:** 3.3.2 Reconocer niveles, tipos y técnicas de prueba  
> **Técnicas obligatorias a distribuir:** Partición de equivalencia, Valores límite, Tablas de decisión y Transición de estados.

| Elemento | Nivel de prueba | Tipo de prueba | Técnica de diseño | Justificación por riesgo | Responsable |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Autenticación JWT y RBAC (`auth`, `usuarios`) | Integración / Sistema | Seguridad / Funcional | Tablas de decisión | | Santiago Avirama |
| Exportación Excel/PDF y SMTP (`reportes`) | Integración / Sistema | Seguridad / Funcional | Valores límite / Partición de equivalencia | | Santiago Avirama |
| Idempotencia BD (`pg_advisory_xact_lock`) | Integración | Confiabilidad / Regresión | Transición de estados | | Santiago Avirama |
| Inventario FEFO y bloqueos de vencimiento | Sistema | Funcional / Negocio | Valores límite / Partición de equivalencia | | Camilo Velasco |
| Planes de alimentación y cálculo FCR | Integración / Sistema | Funcional | Valores límite | | Camilo Velasco |
| Pasaporte sanitario público `/trace/[id]` | Sistema / Aceptación | Funcional / Compatibilidad | Partición de equivalencia | | Camilo Velasco |
| Cola Offline-First / Outbox (Flutter) | Integración / Sistema | Confiabilidad / Exploratoria | Transición de estados | | Mariana Guapacha |
| Escaneo QR, Sanidad y Partos (Móvil) | Sistema / Aceptación | Funcional / Usabilidad | Partición de equivalencia | | Mariana Guapacha |
| Segmentación YOLOv8 + Calibración ArUco | Unitaria / Integración | Funcional / Precisión | Partición de equivalencia / Valores límite | | Juan David Ocampo |
| Inferencia XGBoost + Fallback Huxley + RTSP | Integración / Sistema | Rendimiento / Funcional | Valores límite / Transición de estados | | Juan David Ocampo |
