"""STRANGLER FIG: la fachada de enrutamiento (T2: transición).

Todo el sistema llama a ESTE módulo, nunca al legacy ni al nuevo directamente.
Cada función se migra de a una: se agrega su nombre a MIGRADAS y listo.
Si algo sale mal, se quita de MIGRADAS y se vuelve al legacy al instante (rollback).

   T1: MIGRADAS = {}                          -> todo va al legacy
   T2: MIGRADAS = {"calcular_nota_final"}     -> una parte ya es nueva
   T3: MIGRADAS = todas                       -> se borra legacy/ (la higuera ganó)
"""
from semana12_refactorizacion.legacy import notas_legacy
from semana12_refactorizacion.nuevo import notas_nuevo

# Funciones ya "estranguladas" (migradas al código nuevo)
MIGRADAS = {"calcular_nota_final"}   # texto_estado sigue en legacy por ahora


def _destino(nombre):
    """Decide si la llamada va al módulo nuevo o al legacy."""
    modulo = notas_nuevo if nombre in MIGRADAS else notas_legacy
    return getattr(modulo, nombre)


def calcular_nota_final(pc, ep, ef, asistencia):
    return _destino("calcular_nota_final")(pc, ep, ef, asistencia)


def texto_estado(nota, estado):
    return _destino("texto_estado")(nota, estado)
