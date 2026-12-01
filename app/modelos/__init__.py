from datetime import datetime

from sqlalchemy import JSON, Column, DateTime, UniqueConstraint
from sqlmodel import Field, SQLModel


class Clase(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    nombre: str
    codigo: str = Field(unique=True, index=True)


class Nino(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    alias: str
    avatar: str = "colibri"
    clase_id: int = Field(foreign_key="clase.id", index=True)


class Actividad(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    titulo: str
    descripcion: str = ""
    orden: int = Field(index=True)


class Pregunta(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    enunciado: str
    opciones: list[str] = Field(sa_column=Column(JSON, nullable=False))
    respuesta_correcta: str
    actividad_id: int = Field(foreign_key="actividad.id", index=True)


class Intento(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    nino_id: int = Field(foreign_key="nino.id", index=True)
    actividad_id: int = Field(foreign_key="actividad.id", index=True)
    aciertos: int
    total: int
    duracion_segundos: int
    fecha: datetime = Field(sa_column=Column(DateTime, nullable=False))


class Docente(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    usuario: str = Field(unique=True, index=True)
    hash_contrasena: str


class FalloPareja(SQLModel, table=True):
    __table_args__ = (
        UniqueConstraint("nino_id", "pregunta_id", name="uq_fallo_nino_pregunta"),
    )

    id: int | None = Field(default=None, primary_key=True)
    nino_id: int = Field(foreign_key="nino.id", index=True)
    pregunta_id: int = Field(foreign_key="pregunta.id", index=True)
    fallos: int = 0
