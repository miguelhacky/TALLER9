from fastapi import APIRouter

from app.esquemas import IntentoEntrada, RespuestaEntrada
from app.rutas.dependencias import NinoDep, SesionDep
from app.servicios import juego, mecanica

router = APIRouter(prefix="/api", tags=["Juego"])


@router.get("/actividades/{actividad_id}/jugar")
def actividad_para_jugar(actividad_id: int, sesion: SesionDep, nino: NinoDep):
    return juego.actividad_para_jugar(sesion, actividad_id)


@router.post("/actividades/{actividad_id}/respuestas")
def responder(
    actividad_id: int,
    datos: RespuestaEntrada,
    sesion: SesionDep,
    nino: NinoDep,
):
    return juego.calificar_respuesta(
        sesion, actividad_id, datos.pregunta_id, datos.respuesta
    )


@router.post("/intentos", status_code=201)
def crear_intento(datos: IntentoEntrada, sesion: SesionDep, nino: NinoDep):
    return juego.registrar_intento(
        sesion,
        nino.id,
        datos.actividad_id,
        datos.aciertos,
        datos.total,
        datos.duracion_segundos,
    )


@router.get("/progreso")
def obtener_progreso(sesion: SesionDep, nino: NinoDep):
    return mecanica.progreso(sesion, nino.id)
