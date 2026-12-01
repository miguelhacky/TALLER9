from fastapi import HTTPException
from sqlmodel import Session, select

from app.modelos import Actividad, Intento, Pregunta
from app.servicios.fechas import ahora_colombia


def actividad_para_jugar(sesion: Session, actividad_id: int) -> dict:
    actividad = sesion.get(Actividad, actividad_id)
    if actividad is None:
        raise HTTPException(status_code=404, detail="Actividad no encontrada")
    preguntas = sesion.exec(
        select(Pregunta)
        .where(Pregunta.actividad_id == actividad_id)
        .order_by(Pregunta.id)
    ).all()
    return {
        "id": actividad.id,
        "titulo": actividad.titulo,
        "descripcion": actividad.descripcion,
        "preguntas": [
            {
                "id": pregunta.id,
                "enunciado": pregunta.enunciado,
                "opciones": pregunta.opciones,
            }
            for pregunta in preguntas
        ],
    }


def calificar_respuesta(
    sesion: Session, actividad_id: int, pregunta_id: int, respuesta: str
) -> dict:
    pregunta = sesion.exec(
        select(Pregunta).where(
            Pregunta.id == pregunta_id, Pregunta.actividad_id == actividad_id
        )
    ).first()
    if pregunta is None:
        raise HTTPException(status_code=404, detail="Pregunta no encontrada")
    return {
        "correcta": respuesta == pregunta.respuesta_correcta,
        "respuesta_correcta": pregunta.respuesta_correcta,
    }


def registrar_intento(
    sesion: Session,
    nino_id: int,
    actividad_id: int,
    aciertos: int,
    total: int,
    duracion_segundos: int,
) -> dict:
    if sesion.get(Actividad, actividad_id) is None:
        raise HTTPException(status_code=404, detail="Actividad no encontrada")
    intento = Intento(
        nino_id=nino_id,
        actividad_id=actividad_id,
        aciertos=aciertos,
        total=total,
        duracion_segundos=duracion_segundos,
        fecha=ahora_colombia(),
    )
    sesion.add(intento)
    sesion.commit()
    sesion.refresh(intento)
    from app.servicios.mecanica import al_registrar_intento

    al_registrar_intento(sesion, nino_id)
    return {
        "id": intento.id,
        "actividad_id": intento.actividad_id,
        "aciertos": intento.aciertos,
        "total": intento.total,
        "porcentaje": round(aciertos * 100 / total, 1),
        "fecha": intento.fecha.isoformat(),
    }
