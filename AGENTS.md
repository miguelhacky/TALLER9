# Guía de trabajo del proyecto

## Reglas del repositorio

- Mantener las pruebas de aceptación del taller sin modificaciones.
- Ejecutar `python -m pytest -v` y `ruff check .` antes de integrar cambios.
- Mantener las reglas de la mecánica en `app/servicios/mecanica.py`.
- No guardar contraseñas ni claves en el código, pruebas, logs o capturas.
- La revisión de respuestas y la autorización docente se realizan en el servidor.

## Lecciones aprendidas

- Los formularios de FastAPI se tipan con `Annotated[..., Form()]` para evitar errores de lint de valores por defecto.
- Las columnas de fecha sin zona horaria se declaran con `sa_column=Column(DateTime)`; las fechas de intentos se guardan en hora de Colombia.
- Las respuestas correctas no se envían al navegador hasta que el niño haya respondido.
- Los modelos de progreso de mecánica deben limpiarse al reemplazar o borrar preguntas, para no dejar referencias huérfanas.
- La carga inicial debe ser idempotente y ejecutarse solo cuando no exista la clase inicial.
