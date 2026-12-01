from typing import Literal

from pydantic import BaseModel, Field, model_validator

Avatar = Literal["colibri", "tortuga", "delfin", "jaguar", "buho", "rana"]


class IngresoNino(BaseModel):
    codigo: str
    nino_id: int
    avatar: Avatar


class PreguntaEntrada(BaseModel):
    enunciado: str = Field(min_length=1)
    opciones: list[str] = Field(min_length=3, max_length=4)
    respuesta_correcta: str = Field(min_length=1)

    @model_validator(mode="after")
    def validar_respuesta(self):
        if self.respuesta_correcta not in self.opciones:
            raise ValueError("La respuesta correcta debe estar entre las opciones")
        return self


class ActividadEntrada(BaseModel):
    titulo: str = Field(min_length=1)
    descripcion: str = ""
    orden: int
    preguntas: list[PreguntaEntrada] = Field(min_length=5)


class RespuestaEntrada(BaseModel):
    pregunta_id: int
    respuesta: str


class IntentoEntrada(BaseModel):
    actividad_id: int
    aciertos: int = Field(ge=0)
    total: int = Field(ge=1)
    duracion_segundos: int = Field(ge=0)

    @model_validator(mode="after")
    def validar_aciertos(self):
        if self.aciertos > self.total:
            raise ValueError("Los aciertos no pueden superar el total")
        return self


class IngresoDocente(BaseModel):
    usuario: str
    contrasena: str


class ResultadoMemoria(BaseModel):
    pregunta_id: int
    primer_intento: bool
