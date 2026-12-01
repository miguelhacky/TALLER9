from fastapi import APIRouter, HTTPException

from app.esquemas import ResultadoMemoria
from app.modelos import Pregunta
from app.rutas.dependencias import NinoDep, SesionDep
from app.servicios import mecanica

router = APIRouter(prefix="/api", tags=["Memoria de parejas"])


@router.post("/memoria/resultado")
def registrar_resultado(datos: ResultadoMemoria, sesion: SesionDep, nino: NinoDep):
    pregunta = sesion.get(Pregunta, datos.pregunta_id)
    if pregunta is None:
        raise HTTPException(status_code=404, detail="Pregunta no encontrada")
    if datos.primer_intento:
        fallos = mecanica.registrar_acierto_primer_intento(
            sesion, nino.id, datos.pregunta_id
        )
    else:
        fallos = mecanica.registrar_fallo(sesion, nino.id, datos.pregunta_id)
    return {"pregunta_id": datos.pregunta_id, "fallos": fallos}


@router.get("/actividades/{actividad_id}/tablero")
def obtener_tablero(actividad_id: int, sesion: SesionDep, nino: NinoDep):
    return {"parejas": mecanica.tablero(sesion, nino.id, actividad_id)}
