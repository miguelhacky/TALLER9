from fastapi import HTTPException
from sqlmodel import Session, select

from app.modelos import Clase, Nino


def listar_ninos(sesion: Session, codigo: str) -> list[Nino]:
    clase = sesion.exec(select(Clase).where(Clase.codigo == codigo)).first()
    if clase is None:
        raise HTTPException(status_code=404, detail="Clase no encontrada")
    return list(
        sesion.exec(
            select(Nino).where(Nino.clase_id == clase.id).order_by(Nino.id)
        ).all()
    )


def ingresar_nino(sesion: Session, codigo: str, nino_id: int, avatar: str) -> Nino:
    clase = sesion.exec(select(Clase).where(Clase.codigo == codigo)).first()
    if clase is None:
        raise HTTPException(status_code=404, detail="Clase no encontrada")
    nino = sesion.get(Nino, nino_id)
    if nino is None or nino.clase_id != clase.id:
        raise HTTPException(status_code=404, detail="Niño no encontrado en la clase")
    nino.avatar = avatar
    sesion.add(nino)
    sesion.commit()
    sesion.refresh(nino)
    return nino


def obtener_nino(sesion: Session, nino_id: int) -> Nino | None:
    return sesion.get(Nino, nino_id)
