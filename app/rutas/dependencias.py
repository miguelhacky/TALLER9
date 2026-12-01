from typing import Annotated

from fastapi import Depends, HTTPException, Request
from sqlmodel import Session

from app.db import obtener_sesion
from app.modelos import Docente, Nino
from app.servicios.docentes import obtener_docente
from app.servicios.ninos import obtener_nino

SesionDep = Annotated[Session, Depends(obtener_sesion)]


def nino_actual(request: Request, sesion: SesionDep) -> Nino:
    nino_id = request.session.get("nino_id")
    nino = obtener_nino(sesion, nino_id) if nino_id is not None else None
    if nino is None:
        raise HTTPException(status_code=401, detail="Se requiere el ingreso del niño")
    return nino


def docente_actual(request: Request, sesion: SesionDep) -> Docente:
    docente_id = request.session.get("docente_id")
    docente = obtener_docente(sesion, docente_id) if docente_id is not None else None
    if docente is None:
        raise HTTPException(
            status_code=401, detail="Se requiere el ingreso del docente"
        )
    return docente


NinoDep = Annotated[Nino, Depends(nino_actual)]
DocenteDep = Annotated[Docente, Depends(docente_actual)]
