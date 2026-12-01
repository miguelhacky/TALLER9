from fastapi import APIRouter, HTTPException, Request, Response

from app.esquemas import IngresoDocente
from app.rutas.dependencias import DocenteDep, SesionDep
from app.servicios import docentes, reporte

router = APIRouter(tags=["Docente"])


@router.post("/api/docente/ingreso")
def ingresar(datos: IngresoDocente, request: Request, sesion: SesionDep):
    docente = docentes.autenticar(sesion, datos.usuario, datos.contrasena)
    if docente is None:
        raise HTTPException(status_code=401, detail="Usuario o contraseña incorrectos")
    request.session["docente_id"] = docente.id
    request.session.pop("nino_id", None)
    return {"usuario": docente.usuario}


@router.post("/api/docente/salida", status_code=204)
def salir(request: Request, docente: DocenteDep):
    request.session.pop("docente_id", None)
    return Response(status_code=204)


@router.get("/api/reporte", tags=["Reporte"])
def obtener_reporte(sesion: SesionDep, docente: DocenteDep, alias: str | None = None):
    return reporte.generar_reporte(sesion, alias)
