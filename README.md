# Plataforma lúdica: Música e instrumentos

## Informe de entrega

El informe en PDF con el resumen de implementación y las capturas está en [TALLER9_MVP.pdf](TALLER9_MVP.pdf). Las imágenes originales están en `evidencias/capturas/`.

## Descripción

Aplicación educativa para que niños de una clase practiquen contenidos de música con actividades de memoria de parejas. El docente administra el contenido y consulta el progreso de cada estudiante.

## Funcionalidades

- **H1 — Actividades:** el docente gestiona actividades musicales de cinco preguntas o más, cada una con tres o cuatro opciones y una respuesta correcta.
- **H2 — Entrada y juego:** el niño entra con el código de su clase, selecciona alias y avatar, juega y registra sus intentos.
- **H3 — Memoria de parejas:** cada actividad presenta las preguntas como parejas de cartas; las parejas con fallos se repiten en partidas posteriores.
- **H4 — Acceso docente:** el docente inicia sesión y solo una sesión autenticada puede crear, actualizar o eliminar actividades.
- **H5 — Reporte:** el docente consulta los intentos, las actividades completadas y el tiempo de juego por niño, con búsqueda por alias.
- **H6 — Versión 1.0:** el MVP se documenta, verifica mediante pruebas automatizadas y prepara para desplegar.

## Requisitos

- Python 3.11 o posterior.
- Git.
- Una contraseña local de desarrollo para el docente.

## Ejecución local

Desde PowerShell, en la carpeta del proyecto:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
$env:SECRET_KEY = "[clave aleatoria local]"
$env:DOCENTE_CONTRASENA = "[contraseña local del docente]"
uvicorn app.main:app --reload
```

La aplicación queda disponible en `http://127.0.0.1:8000`. La clase inicial usa el código `MUS123`; las cuentas de demostración para niños son Colibrí, Tortuga y Jaguar. El usuario docente inicial es `docente`. Las variables de entorno se definen en la misma terminal que inicia el servidor.

## Pruebas

```powershell
python -m pytest -v
ruff check .
```

Las pruebas de aceptación del taller verifican las rutas, los permisos, el registro de intentos, la mecánica y el reporte.

## Despliegue

El servicio se puede crear desde `render.yaml` como Web Service de Render. Configure `DOCENTE_CONTRASENA` como variable secreta en el servicio antes de habilitar el acceso docente. `SECRET_KEY` se genera desde la configuración de Render. El workflow de GitHub Actions ejecuta las pruebas y Ruff en cada push y pull request.

## Dirección pública

La dirección se obtiene de `URL_PUBLICA` o de la variable `RENDER_EXTERNAL_URL`. Cuando no hay servicio desplegado, la aplicación puede probarse localmente en `http://127.0.0.1:8000`.

## Limitaciones conocidas

- La base de datos configurada por defecto es SQLite en un archivo local. En el plan gratuito de Render, el sistema de archivos efímero puede borrarse al desplegar o al reactivar el servicio tras una suspensión; en ese caso se pierden intentos. El contenido inicial y el docente se crean de nuevo al iniciar (el docente requiere `DOCENTE_CONTRASENA`).
- `GET /api/actividades` es público y, por el contrato de gestión del contenido, entrega las respuestas correctas. El endpoint específico de juego no las incluye antes de que el niño conteste.
- El navegador envía la cantidad de aciertos al registrar un intento. El servidor valida que los datos sean posibles, pero un producto de producción debería derivar los resultados completamente en el servidor.
