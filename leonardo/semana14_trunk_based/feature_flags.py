"""TRUNK-BASED DEVELOPMENT (Semana 14, tema 1): feature flags.

En Trunk-Based todos integran a `main` varias veces al día con commits pequeños.
¿Y el código a medias? Entra a main APAGADO detrás de un flag: está en producción
pero nadie lo ejecuta hasta que se prenda. Así no hace falta una rama larga
(GitFlow) y se evita el "merge hell".

Prender un flag no requiere desplegar: es una variable de entorno.
    FLAG_RANKING_V2=1 python ...
"""
import os


def esta_activa(nombre):
    """True si existe la variable de entorno FLAG_<NOMBRE> con valor 1/true/on."""
    return os.environ.get("FLAG_" + nombre.upper(), "").lower() in ("1", "true", "on")


# --- Ejemplo: ranking de alumnos por promedio ---------------------------------

def _ranking_v1(alumnos):
    """Versión estable en producción: orden solo por promedio."""
    return sorted(alumnos, key=lambda a: -a["promedio"])


def _ranking_v2(alumnos):
    """Versión nueva (en construcción): desempata por menos faltas.
    Ya está en main desde el primer commit, pero apagada."""
    return sorted(alumnos, key=lambda a: (-a["promedio"], a["faltas"]))


def ranking(alumnos):
    # Un solo punto de decisión: fácil de explicar y de borrar cuando v2 se consolide
    if esta_activa("ranking_v2"):
        return _ranking_v2(alumnos)
    return _ranking_v1(alumnos)
