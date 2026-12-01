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

- Pruebas de aceptación: 61 pasaron en el entorno local.
- Despliegue Render, pruebas del recorrido en la URL pública y capturas verificables de Render quedan pendientes de asociar el servicio; no se proporcionó una URL pública ni configuración de servicio.
- El primer envío a GitHub requiere establecer la rama inicial, porque el repositorio remoto no tenía commits.

## Siguiente paso

Crear el servicio Web Service desde `render.yaml`, configurar la contraseña docente como secreto, verificar el recorrido publicado y actualizar el informe de entrega con las capturas públicas.
