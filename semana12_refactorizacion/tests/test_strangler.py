"""TESTS DEL STRANGLER FIG (Semana 12, tema 2).

Se prueba la fachada en las 3 fases: T1 (todo legacy), T2 (mixto), T3 (todo nuevo).
En las tres, el resultado visible tiene que ser idéntico.
"""
import pytest

from semana12_refactorizacion import fachada
from semana12_refactorizacion.legacy import notas_legacy
from semana12_refactorizacion.nuevo import notas_nuevo

ENTRADA = ([10, 20, 14, 8], 10, 10, 90)


@pytest.mark.parametrize("migradas", [
    set(),                                         # T1: nada migrado
    {"calcular_nota_final"},                       # T2: transición
    {"calcular_nota_final", "texto_estado"},       # T3: todo migrado
])
def test_resultado_identico_en_todas_las_fases(monkeypatch, migradas):
    monkeypatch.setattr(fachada, "MIGRADAS", migradas)
    nota, estado = fachada.calcular_nota_final(*ENTRADA)
    assert (nota, estado) == (11.9, "aprobado")
    assert fachada.texto_estado(nota, estado) == "Aprobaste con 11.9"


def test_la_fachada_enruta_a_legacy_o_nuevo(monkeypatch):
    monkeypatch.setattr(fachada, "MIGRADAS", {"calcular_nota_final"})
    # migrada -> módulo nuevo; no migrada -> legacy
    assert fachada._destino("calcular_nota_final") is notas_nuevo.calcular_nota_final
    assert fachada._destino("texto_estado") is notas_legacy.texto_estado


def test_rollback_instantaneo(monkeypatch):
    """Si el nuevo falla en producción, vaciar MIGRADAS devuelve el legacy."""
    monkeypatch.setattr(fachada, "MIGRADAS", {"calcular_nota_final"})
    assert fachada._destino("calcular_nota_final") is notas_nuevo.calcular_nota_final
    monkeypatch.setattr(fachada, "MIGRADAS", set())   # rollback
    assert fachada._destino("calcular_nota_final") is notas_legacy.calcular_nota_final
