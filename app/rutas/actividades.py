from fastapi import APIRouter, Response

from app.esquemas import ActividadEntrada
from app.rutas.dependencias import DocenteDep, SesionDep
from app.servicios import actividades

router = APIRouter(prefix="/api/actividades", tags=["Actividades"])


@router.get("")
def listar(sesion: SesionDep):
    return actividades.listar_actividades(sesion)


@router.post("", status_code=201)
def crear(datos: ActividadEntrada, sesion: SesionDep, docente: DocenteDep):
    return actividades.crear_actividad(sesion, datos)


@router.get("/{actividad_id}")
def obtener(actividad_id: int, sesion: SesionDep):
    return actividades.obtener_actividad(sesion, actividad_id)


@router.put("/{actividad_id}")
def actualizar(
    actividad_id: int,
    datos: ActividadEntrada,
    sesion: SesionDep,
    docente: DocenteDep,
):
    return actividades.actualizar_actividad(sesion, actividad_id, datos)


@router.delete("/{actividad_id}", status_code=204)
def eliminar(actividad_id: int, sesion: SesionDep, docente: DocenteDep):
    actividades.eliminar_actividad(sesion, actividad_id)
    return Response(status_code=204)
