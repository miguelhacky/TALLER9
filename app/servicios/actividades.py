from fastapi import HTTPException
from sqlmodel import Session, select

from app.modelos import Actividad, FalloPareja, Intento, Pregunta


def _datos(actividad: Actividad, preguntas: list[Pregunta]) -> dict:
    return {
        "id": actividad.id,
        "titulo": actividad.titulo,
        "descripcion": actividad.descripcion,
        "orden": actividad.orden,
        "preguntas": [
            {
                "id": pregunta.id,
                "enunciado": pregunta.enunciado,
                "opciones": pregunta.opciones,
                "respuesta_correcta": pregunta.respuesta_correcta,
            }
            for pregunta in preguntas
        ],
    }


def listar_actividades(sesion: Session) -> list[dict]:
    actividades = sesion.exec(
        select(Actividad).order_by(Actividad.orden, Actividad.id)
    ).all()
    return [obtener_actividad(sesion, actividad.id) for actividad in actividades]


def obtener_actividad(sesion: Session, actividad_id: int) -> dict:
    actividad = sesion.get(Actividad, actividad_id)
    if actividad is None:
        raise HTTPException(status_code=404, detail="Actividad no encontrada")
    preguntas = sesion.exec(
        select(Pregunta)
        .where(Pregunta.actividad_id == actividad_id)
        .order_by(Pregunta.id)
    ).all()
    return _datos(actividad, list(preguntas))


def crear_actividad(sesion: Session, datos) -> dict:
    actividad = Actividad(
        titulo=datos.titulo,
        descripcion=datos.descripcion,
        orden=datos.orden,
    )
    sesion.add(actividad)
    sesion.flush()
    for entrada in datos.preguntas:
        sesion.add(
            Pregunta(
                enunciado=entrada.enunciado,
                opciones=entrada.opciones,
                respuesta_correcta=entrada.respuesta_correcta,
                actividad_id=actividad.id,
            )
        )
    sesion.commit()
    sesion.refresh(actividad)
    return obtener_actividad(sesion, actividad.id)


def actualizar_actividad(sesion: Session, actividad_id: int, datos) -> dict:
    actividad = sesion.get(Actividad, actividad_id)
    if actividad is None:
        raise HTTPException(status_code=404, detail="Actividad no encontrada")
    preguntas = sesion.exec(
        select(Pregunta).where(Pregunta.actividad_id == actividad_id)
    ).all()
    for pregunta in preguntas:
        fallos = sesion.exec(
            select(FalloPareja).where(FalloPareja.pregunta_id == pregunta.id)
        ).all()
        for fallo in fallos:
            sesion.delete(fallo)
        sesion.delete(pregunta)
    actividad.titulo = datos.titulo
    actividad.descripcion = datos.descripcion
    actividad.orden = datos.orden
    sesion.add(actividad)
    sesion.flush()
    for entrada in datos.preguntas:
        sesion.add(
            Pregunta(
                enunciado=entrada.enunciado,
                opciones=entrada.opciones,
                respuesta_correcta=entrada.respuesta_correcta,
                actividad_id=actividad_id,
            )
        )
    sesion.commit()
    return obtener_actividad(sesion, actividad_id)


def eliminar_actividad(sesion: Session, actividad_id: int) -> None:
    actividad = sesion.get(Actividad, actividad_id)
    if actividad is None:
        raise HTTPException(status_code=404, detail="Actividad no encontrada")
    preguntas = sesion.exec(
        select(Pregunta).where(Pregunta.actividad_id == actividad_id)
    ).all()
    for pregunta in preguntas:
        fallos = sesion.exec(
            select(FalloPareja).where(FalloPareja.pregunta_id == pregunta.id)
        ).all()
        for fallo in fallos:
            sesion.delete(fallo)
        sesion.delete(pregunta)
    intentos = sesion.exec(
        select(Intento).where(Intento.actividad_id == actividad_id)
    ).all()
    for intento in intentos:
        sesion.delete(intento)
    sesion.delete(actividad)
    sesion.commit()
