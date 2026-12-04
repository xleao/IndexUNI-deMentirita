"""Pruebas del flag: el código nuevo convive en main sin afectar a nadie."""
from leonardo.semana14_trunk_based.feature_flags import esta_activa, ranking

ALUMNOS = [
    {"nombre": "Ana", "promedio": 15, "faltas": 4},
    {"nombre": "Luis", "promedio": 15, "faltas": 1},   # empata con Ana
    {"nombre": "Eva", "promedio": 18, "faltas": 0},
]


def nombres(lista):
    return [a["nombre"] for a in lista]


def test_flag_apagado_por_defecto(monkeypatch):
    monkeypatch.delenv("FLAG_RANKING_V2", raising=False)
    assert esta_activa("ranking_v2") is False


def test_con_flag_apagado_se_usa_la_version_estable(monkeypatch):
    monkeypatch.delenv("FLAG_RANKING_V2", raising=False)
    # v1 no desempata: sorted es estable, Ana (que estaba antes) queda antes que Luis
    assert nombres(ranking(ALUMNOS)) == ["Eva", "Ana", "Luis"]


def test_con_flag_prendido_se_usa_la_version_nueva(monkeypatch):
    monkeypatch.setenv("FLAG_RANKING_V2", "1")
    # v2 desempata por menos faltas: Luis (1) pasa a Ana (4)
    assert nombres(ranking(ALUMNOS)) == ["Eva", "Luis", "Ana"]
