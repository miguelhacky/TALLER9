from sqlmodel import Session, select

from app.modelos import Actividad, FalloPareja, Pregunta


def fallos_de(sesion: Session, nino_id: int, pregunta_id: int) -> int:
    registro = sesion.exec(
        select(FalloPareja).where(
            FalloPareja.nino_id == nino_id,
            FalloPareja.pregunta_id == pregunta_id,
        )
    ).first()
    return registro.fallos if registro is not None else 0


def registrar_fallo(sesion: Session, nino_id: int, pregunta_id: int) -> int:
    registro = sesion.exec(
        select(FalloPareja).where(
            FalloPareja.nino_id == nino_id,
            FalloPareja.pregunta_id == pregunta_id,
        )
    ).first()
    if registro is None:
        registro = FalloPareja(nino_id=nino_id, pregunta_id=pregunta_id, fallos=1)
    else:
        registro.fallos += 1
    sesion.add(registro)
    sesion.commit()
    return registro.fallos


def registrar_acierto_primer_intento(
    sesion: Session, nino_id: int, pregunta_id: int
) -> int:
    registro = sesion.exec(
        select(FalloPareja).where(
            FalloPareja.nino_id == nino_id,
            FalloPareja.pregunta_id == pregunta_id,
        )
    ).first()
    if registro is None:
        return 0
    registro.fallos = max(0, registro.fallos - 1)
    sesion.add(registro)
    sesion.commit()
    return registro.fallos


def seleccionar_parejas(sesion: Session, nino_id: int, actividad_id: int) -> list[int]:
    preguntas = sesion.exec(
        select(Pregunta.id)
        .where(Pregunta.actividad_id == actividad_id)
        .order_by(Pregunta.id)
    ).all()
    ids = list(preguntas)
    if not ids:
        return []
    fallidas = sesion.exec(
        select(FalloPareja)
        .where(
            FalloPareja.nino_id == nino_id,
            FalloPareja.pregunta_id.in_(ids),
            FalloPareja.fallos > 0,
        )
        .order_by(FalloPareja.fallos.desc(), FalloPareja.pregunta_id)
        .limit(3)
    ).all()
    return ids + [registro.pregunta_id for registro in fallidas]


def al_registrar_intento(sesion: Session, nino_id: int) -> None:
    return None


def progreso(sesion: Session, nino_id: int) -> dict:
    fallos = sesion.exec(
        select(FalloPareja)
        .where(FalloPareja.nino_id == nino_id, FalloPareja.fallos > 0)
        .order_by(FalloPareja.pregunta_id)
    ).all()
    return {
        "fallos": {str(registro.pregunta_id): registro.fallos for registro in fallos}
    }


def tablero(sesion: Session, nino_id: int, actividad_id: int) -> list[dict]:
    actividad = sesion.get(Actividad, actividad_id)
    if actividad is None:
        from fastapi import HTTPException

        raise HTTPException(status_code=404, detail="Actividad no encontrada")
    ids = seleccionar_parejas(sesion, nino_id, actividad_id)
    if not ids:
        return []
    preguntas = sesion.exec(select(Pregunta).where(Pregunta.id.in_(ids))).all()
    por_id = {pregunta.id: pregunta for pregunta in preguntas}
    return [
        {
            "pregunta_id": pregunta_id,
            "enunciado": por_id[pregunta_id].enunciado,
            "respuesta": por_id[pregunta_id].respuesta_correcta,
        }
        for pregunta_id in ids
    ]
