from sqlmodel import Session, select

from app.modelos import Intento, Nino


def generar_reporte(sesion: Session, alias: str | None = None) -> list[dict]:
    ninos = sesion.exec(select(Nino).order_by(Nino.alias, Nino.id)).all()
    filtro = (alias or "").casefold()
    filas = []
    for nino in ninos:
        if filtro and filtro not in nino.alias.casefold():
            continue
        intentos = sesion.exec(select(Intento).where(Intento.nino_id == nino.id)).all()
        actividades = {intento.actividad_id for intento in intentos}
        filas.append(
            {
                "nino_id": nino.id,
                "alias": nino.alias,
                "avatar": nino.avatar,
                "intentos": len(intentos),
                "actividades_completadas": len(actividades),
                "tiempo_juego_segundos": sum(
                    intento.duracion_segundos for intento in intentos
                ),
            }
        )
    return filas
