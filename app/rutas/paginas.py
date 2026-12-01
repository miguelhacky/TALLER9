from typing import Annotated

from fastapi import APIRouter, Form, HTTPException, Request
from fastapi.responses import RedirectResponse
from fastapi.templating import Jinja2Templates
from sqlmodel import select

from app.modelos import Actividad, Clase
from app.proyecto import CURSO, MECANICA, URL_PUBLICA, VERSION
from app.rutas.dependencias import SesionDep
from app.servicios import docentes, ninos, reporte

router = APIRouter()
templates = Jinja2Templates(directory="app/templates")
templates.env.globals.update(
    version=VERSION,
    curso=CURSO,
    mecanica=MECANICA,
    url_publica=URL_PUBLICA,
)
AVATARES = ["colibri", "tortuga", "delfin", "jaguar", "buho", "rana"]


@router.get("/")
def inicio():
    return RedirectResponse("/entrar", status_code=303)


@router.get("/entrar")
def pagina_entrada(request: Request, aviso: str | None = None):
    codigo = request.query_params.get("codigo", "").strip().upper()
    if codigo:
        return RedirectResponse(f"/entrar/{codigo}", status_code=303)
    return templates.TemplateResponse(
        request,
        "entrar.html",
        {"aviso": aviso, "codigo": ""},
    )


@router.get("/entrar/{codigo}")
def elegir_nino(codigo: str, request: Request, sesion: SesionDep):
    clase = sesion.exec(select(Clase).where(Clase.codigo == codigo.upper())).first()
    if clase is None:
        return templates.TemplateResponse(
            request,
            "entrar.html",
            {"aviso": "No encontramos esa clase. Verifica el código.", "codigo": ""},
        )
    lista = ninos.listar_ninos(sesion, clase.codigo)
    return templates.TemplateResponse(
        request,
        "elegir.html",
        {
            "codigo": clase.codigo,
            "ninos": lista,
            "avatares": AVATARES,
            "aviso": None,
        },
    )


@router.post("/entrar/{codigo}")
def enviar_entrada(
    codigo: str,
    request: Request,
    sesion: SesionDep,
    nino_id: Annotated[int, Form()],
    avatar: Annotated[str, Form()],
):
    if avatar not in AVATARES:
        return RedirectResponse("/entrar", status_code=303)
    try:
        nino = ninos.ingresar_nino(sesion, codigo.upper(), nino_id, avatar)
    except HTTPException as error:
        if error.status_code != 404:
            raise
        return templates.TemplateResponse(
            request,
            "entrar.html",
            {"aviso": "No encontramos esa clase o alias.", "codigo": ""},
        )
    request.session["nino_id"] = nino.id
    request.session.pop("docente_id", None)
    return RedirectResponse("/juego", status_code=303)


@router.get("/juego")
def pagina_juego(request: Request, sesion: SesionDep):
    nino_id = request.session.get("nino_id")
    nino = ninos.obtener_nino(sesion, nino_id) if nino_id is not None else None
    if nino is None:
        return RedirectResponse("/entrar", status_code=303)
    actividades = sesion.exec(
        select(Actividad).order_by(Actividad.orden, Actividad.id)
    ).all()
    from app.servicios.mecanica import progreso

    return templates.TemplateResponse(
        request,
        "juego.html",
        {
            "nino": nino,
            "actividades": actividades,
            "progreso": progreso(sesion, nino.id),
        },
    )


@router.get("/juego/{actividad_id}")
def jugar_actividad(actividad_id: int, request: Request, sesion: SesionDep):
    nino_id = request.session.get("nino_id")
    nino = ninos.obtener_nino(sesion, nino_id) if nino_id is not None else None
    if nino is None:
        return RedirectResponse("/entrar", status_code=303)
    actividad = sesion.get(Actividad, actividad_id)
    if actividad is None:
        raise HTTPException(status_code=404, detail="Actividad no encontrada")
    return templates.TemplateResponse(
        request,
        "jugar.html",
        {"nino": nino, "actividad": actividad},
    )


@router.post("/salir")
def salir_nino(request: Request):
    request.session.pop("nino_id", None)
    return RedirectResponse("/entrar", status_code=303)


@router.get("/docente/ingreso")
def pagina_ingreso_docente(request: Request, aviso: str | None = None):
    return templates.TemplateResponse(request, "docente_ingreso.html", {"aviso": aviso})


@router.post("/docente/ingreso")
def ingresar_docente(
    request: Request,
    sesion: SesionDep,
    usuario: Annotated[str, Form()],
    contrasena: Annotated[str, Form()],
):
    docente = docentes.autenticar(sesion, usuario, contrasena)
    if docente is None:
        return templates.TemplateResponse(
            request,
            "docente_ingreso.html",
            {"aviso": "Usuario o contraseña incorrectos."},
        )
    request.session["docente_id"] = docente.id
    request.session.pop("nino_id", None)
    return RedirectResponse("/docente/reporte", status_code=303)


@router.get("/docente/reporte")
def pagina_reporte(request: Request, sesion: SesionDep, alias: str | None = None):
    docente_id = request.session.get("docente_id")
    if docente_id is None or docentes.obtener_docente(sesion, docente_id) is None:
        return RedirectResponse("/docente/ingreso", status_code=303)
    filas = reporte.generar_reporte(sesion, alias)
    return templates.TemplateResponse(
        request,
        "reporte.html",
        {"filas": filas, "alias": alias or ""},
    )


@router.post("/docente/salir")
def salir_docente(request: Request):
    request.session.pop("docente_id", None)
    return RedirectResponse("/docente/ingreso", status_code=303)
