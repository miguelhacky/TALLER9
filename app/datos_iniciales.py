import os

from sqlmodel import Session, select

from app.db import engine
from app.modelos import Actividad, Clase, Docente, Nino, Pregunta, SQLModel
from app.servicios.docentes import crear_docente

ACTIVIDADES_INICIALES = [
    {
        "titulo": "Familias de instrumentos",
        "descripcion": "Reconoce instrumentos de cuerda, viento y percusión.",
        "preguntas": [
            (
                "¿Qué instrumento pertenece a la familia de cuerda?",
                "Violín",
                ["Violín", "Flauta", "Tambor"],
            ),
            (
                "¿Cuál instrumento se toca soplando?",
                "Flauta",
                ["Flauta", "Guitarra", "Maracas"],
            ),
            (
                "¿Qué instrumento de percusión se golpea con baquetas?",
                "Tambor",
                ["Tambor", "Arpa", "Clarinete"],
            ),
            (
                "¿Qué instrumento tiene teclas y cuerdas?",
                "Piano",
                ["Piano", "Trompeta", "Triángulo"],
            ),
            (
                "¿Cuál instrumento suele tener seis cuerdas?",
                "Guitarra",
                ["Guitarra", "Oboe", "Bombo"],
            ),
        ],
    },
    {
        "titulo": "Sonidos y formas de tocar",
        "descripcion": "Relaciona instrumentos con la manera de producir su sonido.",
        "preguntas": [
            (
                "¿Qué instrumento se sacude para producir sonido?",
                "Maracas",
                ["Maracas", "Violín", "Flauta"],
            ),
            (
                "¿Qué instrumento se toca con un arco?",
                "Violín",
                ["Violín", "Tambor", "Piano"],
            ),
            (
                "¿Qué instrumento de viento usa una boquilla metálica?",
                "Trompeta",
                ["Trompeta", "Arpa", "Marimba"],
            ),
            (
                "¿Qué instrumento se percute con las manos?",
                "Bongó",
                ["Bongó", "Clarinete", "Guitarra"],
            ),
            (
                "¿Qué instrumento tiene tubos y se toca con aire?",
                "Órgano",
                ["Órgano", "Platillos", "Violonchelo"],
            ),
        ],
    },
    {
        "titulo": "Música de nuestra región",
        "descripcion": "Explora instrumentos presentes en distintos ritmos musicales.",
        "preguntas": [
            (
                "¿Qué instrumento de percusión tiene láminas afinadas?",
                "Marimba",
                ["Marimba", "Flauta", "Arpa"],
            ),
            (
                "¿Qué instrumento pequeño de cuerda se pulsa?",
                "Cuatro",
                ["Cuatro", "Bombo", "Trombón"],
            ),
            (
                "¿Qué instrumento acompaña ritmos con un sonido grave?",
                "Bombo",
                ["Bombo", "Ocarina", "Violín"],
            ),
            (
                "¿Qué instrumento de viento puede ser de madera?",
                "Flauta",
                ["Flauta", "Platillos", "Guitarra"],
            ),
            (
                "¿Cuál instrumento combina diferentes tambores?",
                "Batería",
                ["Batería", "Arpa", "Oboe"],
            ),
        ],
    },
]


def crear_tablas() -> None:
    SQLModel.metadata.create_all(engine)


def cargar_datos_iniciales() -> None:
    with Session(engine) as sesion:
        if sesion.exec(select(Clase)).first() is None:
            clase = Clase(nombre="Música", codigo="MUS123")
            sesion.add(clase)
            sesion.flush()
            for alias, avatar in [
                ("Colibrí", "colibri"),
                ("Tortuga", "tortuga"),
                ("Jaguar", "jaguar"),
            ]:
                sesion.add(Nino(alias=alias, avatar=avatar, clase_id=clase.id))
            for orden, datos in enumerate(ACTIVIDADES_INICIALES, start=1):
                actividad = Actividad(
                    titulo=datos["titulo"],
                    descripcion=datos["descripcion"],
                    orden=orden,
                )
                sesion.add(actividad)
                sesion.flush()
                for enunciado, respuesta, opciones in datos["preguntas"]:
                    sesion.add(
                        Pregunta(
                            enunciado=enunciado,
                            opciones=opciones,
                            respuesta_correcta=respuesta,
                            actividad_id=actividad.id,
                        )
                    )
            sesion.commit()
        contrasena = os.getenv("DOCENTE_CONTRASENA")
        if contrasena and sesion.exec(select(Docente)).first() is None:
            crear_docente(sesion, "docente", contrasena)
