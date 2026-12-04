"""FIRST + AAA (Semana 13, tema 2) aplicados a pruebas unitarias del dominio.

FIRST  (cómo debe ser una buena prueba):
  F-ast          -> sin BD, sin red: corre en microsegundos
  I-ndependent   -> ningún test depende de otro (cada uno arma sus propios datos)
  R-epeatable    -> mismo resultado siempre, en cualquier PC (sin fecha/azar)
  S-elf-validating -> terminan en assert (verde/rojo), nadie lee un print
  T-imely        -> se escriben junto con el código de producción

AAA (cómo se escribe cada prueba): Arrange (preparar) -> Act (actuar) -> Assert (verificar)
"""
import pytest

from semana13_verificacion.src.dominio import promedio_ponderado

pytestmark = pytest.mark.unit   # todos los tests de este archivo son unitarios


def test_promedio_ponderado_caso_normal():
    # Arrange
    notas = [(14, 0.4), (10, 0.6)]
    # Act
    resultado = promedio_ponderado(notas)
    # Assert (aserción de ESTADO: miramos el valor devuelto)
    assert resultado == 11.6


def test_un_solo_examen_con_peso_completo():
    notas = [(17, 1.0)]                      # Arrange
    resultado = promedio_ponderado(notas)    # Act
    assert resultado == 17                   # Assert


# Casos límite (edge cases): una buena suite no prueba solo el "camino feliz"
@pytest.mark.parametrize("notas, mensaje", [
    ([], "no hay notas"),
    ([(10, 0.5)], "los pesos deben sumar 1"),
    ([(25, 1.0)], "entre 0 y 20"),
    ([(-1, 1.0)], "entre 0 y 20"),
])
def test_entradas_invalidas_lanzan_error(notas, mensaje):
    # Act + Assert juntos: se espera la excepción con el mensaje correcto
    with pytest.raises(ValueError, match=mensaje):
        promedio_ponderado(notas)


def test_los_limites_0_y_20_son_validos():
    assert promedio_ponderado([(0, 1.0)]) == 0
    assert promedio_ponderado([(20, 1.0)]) == 20
