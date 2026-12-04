"""PIRÁMIDE DE PRUEBAS (Semana 13, tema 1).

        /  E2E  \\        pocas, lentas, caras     -> toda la API por HTTP real
       / Integr. \\       algunas, medias          -> servicio + SQLite real
      /  Unitarias \\     muchas, rápidas, baratas -> dominio puro (ver test_first_aaa.py)

Se ejecutan por capas:  pytest -m unit   |   pytest -m integration   |   pytest -m e2e
"""
import json
import threading
import urllib.error
import urllib.request
from wsgiref.simple_server import WSGIRequestHandler, make_server

import pytest

from semana13_verificacion.src.api import crear_app
from semana13_verificacion.src.repositorio import RepositorioNotas
from semana13_verificacion.src.servicio import ServicioNotas


# ---------- NIVEL 2: INTEGRACIÓN (servicio + base de datos real en memoria) ----------
@pytest.mark.integration
def test_servicio_guarda_en_la_base_y_calcula_el_promedio():
    # Arrange: SQLite real (en memoria), no un doble
    servicio = ServicioNotas(RepositorioNotas(":memory:"))
    servicio.registrar("20231145I", "PC1", 14, 0.4)
    servicio.registrar("20231145I", "EF", 10, 0.6)
    # Act
    promedio = servicio.promedio_de("20231145I")
    # Assert: la capa de datos y el dominio colaboran bien
    assert promedio == 11.6


@pytest.mark.integration
def test_las_notas_de_un_alumno_no_se_mezclan_con_las_de_otro():
    servicio = ServicioNotas(RepositorioNotas(":memory:"))
    servicio.registrar("A", "PC1", 20, 1.0)
    servicio.registrar("B", "PC1", 0, 1.0)
    assert servicio.promedio_de("A") == 20


# ---------- NIVEL 3: E2E (servidor HTTP real, cliente HTTP real) ----------
class _SinLog(WSGIRequestHandler):
    def log_message(self, *args):   # silencia el log para no ensuciar la salida
        pass


@pytest.fixture
def url_api():
    """Levanta la API en un puerto libre (0 = el SO elige) y la apaga al terminar."""
    app = crear_app(ServicioNotas(RepositorioNotas(":memory:")))
    servidor = make_server("127.0.0.1", 0, app, handler_class=_SinLog)
    hilo = threading.Thread(target=servidor.serve_forever, daemon=True)
    hilo.start()
    yield "http://127.0.0.1:%d" % servidor.server_port
    servidor.shutdown()


def _post(url, cuerpo):
    req = urllib.request.Request(url, data=json.dumps(cuerpo).encode(), method="POST")
    return urllib.request.urlopen(req)


@pytest.mark.e2e
def test_flujo_completo_registrar_notas_y_consultar_promedio(url_api):
    for evaluacion, nota, peso in [("PC1", 14, 0.4), ("EF", 10, 0.6)]:
        r = _post(url_api + "/notas", {"codigo": "X1", "evaluacion": evaluacion, "nota": nota, "peso": peso})
        assert r.status == 201
    r = urllib.request.urlopen(url_api + "/alumnos/X1/promedio")
    assert json.loads(r.read()) == {"promedio": 11.6}


@pytest.mark.e2e
def test_la_api_responde_400_si_los_pesos_no_suman_uno(url_api):
    _post(url_api + "/notas", {"codigo": "X2", "evaluacion": "PC1", "nota": 15, "peso": 0.5})
    with pytest.raises(urllib.error.HTTPError) as e:
        urllib.request.urlopen(url_api + "/alumnos/X2/promedio")
    assert e.value.code == 400
