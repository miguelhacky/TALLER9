# Taller 9: producto mínimo viable

Curso: Música: instrumentos. Mecánica: Memoria de parejas.

## Entrada del niño
**Objetivo:** construir la selección de clase, alias y avatar con una sesión firmada.
**Herramienta y modelo:** Copilot SDK en VS Code; el modelo no se expone en esta sesión.
**Prompt:**
```text
Implementa el ingreso de niños con código de clase, lista de alias, seis avatares y sesión firmada. Conserva las pruebas de aceptación del ZIP sin cambios y valida las rutas JSON y formularios requeridos.
```
**Resultado:** rutas, formularios y persistencia de avatar implementados; las pruebas de ingreso pasan.

## Pantalla de juego
**Objetivo:** implementar las páginas de juego y las API para preguntas, evaluación y registro de intentos.
**Herramienta y modelo:** Copilot SDK en VS Code; el modelo no se expone en esta sesión.
**Prompt:**
```text
Implementa la pantalla de actividades y el flujo de juego con validación en servidor. El endpoint de juego no debe revelar respuestas correctas antes de responder. Registra intentos y fecha local de Colombia.
```
**Resultado:** actividades, retroalimentación y registro de intentos implementados y cubiertos por pruebas.

## Regla de la mecánica
**Objetivo:** incorporar Memoria de parejas según el contrato y mostrar el tablero jugable.
**Herramienta y modelo:** Copilot SDK en VS Code; el modelo no se expone en esta sesión.
**Prompt:**
```text
Implementa specs/contrato-mecanica.md y la aclaración del cliente. Mantén la lógica de la regla aislada, persiste fallos por niño y pregunta, repite hasta tres parejas falladas y muestra el estado en la API y en el juego.
```
**Resultado:** tablero, contadores y repetición de parejas implementados; las pruebas de la mecánica pasan.

## Acceso del docente
**Objetivo:** crear ingreso docente y proteger la escritura de actividades.
**Herramienta y modelo:** Copilot SDK en VS Code; el modelo no se expone en esta sesión.
**Prompt:**
```text
Implementa autenticación docente con PBKDF2-SHA256, sal aleatoria y comparación segura; lee la contraseña inicial de DOCENTE_CONTRASENA y protege POST, PUT y DELETE de actividades.
```
**Resultado:** autenticación, hash y autorización implementados; ninguna contraseña real se guarda en el repositorio.

## Reporte de progreso
**Objetivo:** exponer y presentar métricas por estudiante con filtro por alias.
**Herramienta y modelo:** Copilot SDK en VS Code; el modelo no se expone en esta sesión.
**Prompt:**
```text
Implementa el reporte docente con una fila por niño, intentos, actividades distintas, duración total y filtro de alias sin distinguir mayúsculas. Presenta el tiempo en minutos con un decimal.
```
**Resultado:** API y tabla de reporte implementadas; las pruebas de reportes pasan.

## Versión 1.0
**Objetivo:** documentar el MVP, sus límites, configuración local y despliegue.
**Herramienta y modelo:** Copilot SDK en VS Code; el modelo no se expone en esta sesión.
**Prompt:**
```text
Documenta el MVP para Música e instrumentos con Memoria de parejas. Incluye instalación, variables de entorno, ejecución, pruebas, despliegue y limitaciones conocidas; no incluyas secretos ni afirmes un despliegue no verificado.
```
**Resultado:** README, estado del proyecto y configuración de despliegue preparados; Render queda pendiente de una URL y servicio accesibles.
