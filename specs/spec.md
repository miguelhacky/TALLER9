# Especificación del MVP

## H1. Gestión de actividades

El docente crea, consulta, actualiza y elimina actividades de música. Cada actividad contiene al menos cinco preguntas, tres o cuatro opciones por pregunta y una sola respuesta correcta. Las operaciones de escritura requieren sesión docente.

## H2. Entrada y juego del niño

El niño ingresa el código de su clase, selecciona su alias y uno de seis avatares. La aplicación conserva una sesión firmada. El niño puede ver las actividades, jugar y consultar retroalimentación tras responder.

## H3. Mecánica Memoria de parejas

Cada actividad se convierte en un tablero con dos cartas por pregunta: enunciado y respuesta correcta. Una pareja no coincidente suma un fallo para cada pregunta involucrada; las parejas con fallos se repiten hasta tres en el siguiente tablero. Una pareja encontrada sin fallos previos cuenta como acierto al primer intento.

## H4. Acceso del docente

El docente inicia sesión con usuario y contraseña. La contraseña se guarda únicamente como PBKDF2-SHA256 con sal aleatoria. Sin sesión docente, las operaciones de escritura de actividades responden 401.

## H5. Reporte de progreso

El docente consulta por estudiante el total de intentos, el número de actividades distintas completadas y la duración acumulada. Puede filtrar el reporte por alias sin distinguir mayúsculas y minúsculas.

## H6. Versión entregable

La aplicación incluye documentación de instalación, configuración, pruebas y despliegue, además de la versión 1.0.0 en su interfaz.
