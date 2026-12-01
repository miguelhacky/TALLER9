import os
import secrets
from contextlib import asynccontextmanager
from pathlib import Path

from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from starlette.middleware.sessions import SessionMiddleware

from app.datos_iniciales import cargar_datos_iniciales, crear_tablas
from app.proyecto import VERSION
from app.rutas import actividades, docente, juego, memoria, ninos, paginas


@asynccontextmanager
async def lifespan(app: FastAPI):
    crear_tablas()
    cargar_datos_iniciales()
    yield


app = FastAPI(
    title="Plataforma lúdica",
    description="Actividades musicales para aprender jugando.",
    version=VERSION,
    lifespan=lifespan,
)
app.add_middleware(
    SessionMiddleware,
    secret_key=os.getenv("SECRET_KEY") or secrets.token_urlsafe(32),
    same_site="lax",
    https_only=bool(os.getenv("RENDER_EXTERNAL_URL")),
)
app.mount(
    "/static",
    StaticFiles(directory=str(Path(__file__).parent / "static")),
    name="static",
)
app.include_router(ninos.router)
app.include_router(actividades.router)
app.include_router(juego.router)
app.include_router(memoria.router)
app.include_router(docente.router)
app.include_router(paginas.router)


@app.get("/health", include_in_schema=False)
def health():
    return {"status": "ok"}
