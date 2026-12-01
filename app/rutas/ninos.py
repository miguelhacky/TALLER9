
from fastapi import APIRouter, Request, Response

from app.esquemas import IngresoNino
from app.rutas.dependencias import NinoDep, SesionDep
from app.servicios import ninos

router = APIRouter(prefix="/api", tags=["Niños"])


@router.get("/clases/{codigo}/ninos")
def listar_ninos(codigo: str, sesion: SesionDep):
    return [
        {"id": nino.id, "alias": nino.alias, "avatar": nino.avatar}
        for nino in ninos.listar_ninos(sesion, codigo)
    ]


@router.post("/ingreso")
def ingresar(datos: IngresoNino, request: Request, sesion: SesionDep):
    nino = ninos.ingresar_nino(sesion, datos.codigo, datos.nino_id, datos.avatar)
    request.session["nino_id"] = nino.id
    request.session.pop("docente_id", None)
    return {"id": nino.id, "alias": nino.alias, "avatar": nino.avatar}


@router.get("/yo")
def yo(nino: NinoDep):
    return {"id": nino.id, "alias": nino.alias, "avatar": nino.avatar}


@router.post("/salida", status_code=204)
def salida(request: Request, nino: NinoDep):
    request.session.pop("nino_id", None)
    return Response(status_code=204)
