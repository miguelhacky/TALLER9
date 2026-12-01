# Estado del proyecto

## Estado actual

MVP de la plataforma lúdica implementado para Música: instrumentos, mecánica Memoria de parejas, acceso docente y reporte. Versión objetivo: 1.0.0.

## Decisiones del taller

- Se usó Memoria de parejas porque el paquete aporta su contrato y la aclaración actualizada del cliente.
- Las respuestas de juego se verifican en el servidor; el endpoint de juego entrega solo enunciados y opciones.
- Las sesiones se firman con `SECRET_KEY`; el docente inicial se crea desde `DOCENTE_CONTRASENA` y almacena un hash PBKDF2-SHA256.
- El tiempo de los intentos se registra en hora de Colombia y el reporte suma duraciones y actividades distintas.
- Se creó una base de aplicación nueva porque el repositorio GitHub estaba vacío y el ZIP no contenía código del taller 8.

## Verificación y pendientes

- Pruebas de aceptación: 61 pasaron en el entorno local; Ruff pasó.
- El PR agregador [#1](https://github.com/miguelhacky/TALLER9/pull/1) se fusionó a `main`; su comprobación de CI terminó correctamente. Se publicó la etiqueta `v1.0`.
- El repositorio remoto estaba vacío al iniciar. Se integró el MVP en un solo PR, no en los seis PR incrementales descritos en la guía.
- No se capturaron durante el trabajo las salidas iniciales en rojo ni los planes previos a la implementación; no se recrean como evidencia retrospectiva.
- El servicio Render aún no está creado: el panel requiere iniciar sesión y no se proporcionó una URL pública. El recorrido público y las capturas de Render quedan pendientes.

## Siguiente paso

Crear el servicio Web Service desde `render.yaml`, configurar la contraseña docente como secreto y verificar el recorrido publicado. El informe de entrega y las capturas locales y públicas disponibles se guardan en la raíz y en `evidencias/capturas/`.
