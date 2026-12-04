"""TESTS DE CARACTERIZACIÓN (Semana 12, tema 1).

Idea: antes de tocar código legacy NO escribimos "lo que debería hacer",
sino que CONGELAMOS lo que hace hoy (incluidos sus raros), corriéndolo y
copiando la salida. Es el "test harness" que permite refactorizar sin miedo.

Cada fila: (entrada) -> salida que el legacy devuelve HOY.
Los mismos casos se le exigen después al código nuevo.
"""
import pytest

from semana12_refactorizacion.legacy import notas_legacy
from semana12_refactorizacion.nuevo import notas_nuevo

# (pc, ep, ef, asistencia) -> (nota, estado)   <- valores obtenidos al ejecutar el legacy
CASOS_NOTA = [
    # caso normal: promedio PC = 12 -> 4.8 + 3.3 + 3.9
    (([12, 14, 10], 11, 13, 80), (12.0, "aprobado")),
    # 4 prácticas: se elimina la menor (8) -> (10+20+14)/3
    (([10, 20, 14, 8], 10, 10, 90), (11.9, "aprobado")),
    # justo en el límite de asistencia (70) SÍ habilita
    (([20, 20, 20], 20, 20, 70), (20.0, "aprobado")),
    # 69% de asistencia: inhabilitado aunque tenga todo 20
    (([20, 20, 20], 20, 20, 69), (0, "inhabilitado")),
    # RARO (documentado, no corregido): la asistencia se evalúa ANTES que "sin datos"
    (([], 15, 15, 50), (0, "inhabilitado")),
    (([], 15, 15, 90), (0, "sin datos")),
    # zona de sustitutorio: 8.0 <= nota < 10.5
    (([9, 9, 9], 9, 9, 80), (9.0, "sustitutorio")),
    (([8, 8, 8], 8, 8, 80), (8.0, "sustitutorio")),
    # desaprobado
    (([5, 6], 4, 3, 100), (4.3, "desaprobado")),
    # exactamente 10.5 aprueba
    (([10.5, 10.5, 10.5], 10.5, 10.5, 80), (10.5, "aprobado")),
]


@pytest.mark.parametrize("entrada,esperado", CASOS_NOTA)
def test_legacy_nota_final_congelada(entrada, esperado):
    # El legacy es la "fuente de la verdad" hasta terminar la migración
    assert notas_legacy.calcular_nota_final(*entrada) == esperado


@pytest.mark.parametrize("entrada,esperado", CASOS_NOTA)
def test_nuevo_respeta_la_caracterizacion(entrada, esperado):
    # El refactor es válido SOLO si pasa los mismos casos congelados
    assert notas_nuevo.calcular_nota_final(*entrada) == esperado


CASOS_TEXTO = [
    ((12.0, "aprobado"), "Aprobaste con 12.0"),
    ((9.0, "sustitutorio"), "Puedes rendir el sustitutorio (nota 9.0)"),
    ((4.3, "desaprobado"), "Desaprobado con 4.3"),
    ((0, "inhabilitado"), "Inhabilitado por inasistencias"),
    ((0, "sin datos"), "Sin datos"),
]


@pytest.mark.parametrize("entrada,esperado", CASOS_TEXTO)
def test_texto_estado_legacy_y_nuevo_coinciden(entrada, esperado):
    assert notas_legacy.texto_estado(*entrada) == esperado
    assert notas_nuevo.texto_estado(*entrada) == esperado
