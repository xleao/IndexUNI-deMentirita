"""Capa de API: app WSGI mínima (solo librería estándar).
    POST /notas                      {"codigo","evaluacion","nota","peso"}
    GET  /alumnos/<codigo>/promedio  -> {"promedio": 11.6}
Es la cima de la pirámide: se prueba de punta a punta (E2E)."""
import json

from semana13_verificacion.src.servicio import ServicioNotas


def crear_app(servicio: ServicioNotas):
    def app(environ, start_response):
        metodo, ruta = environ["REQUEST_METHOD"], environ["PATH_INFO"]
        try:
            if metodo == "POST" and ruta == "/notas":
                largo = int(environ.get("CONTENT_LENGTH") or 0)
                d = json.loads(environ["wsgi.input"].read(largo))
                servicio.registrar(d["codigo"], d["evaluacion"], d["nota"], d["peso"])
                return _resp(start_response, "201 Created", {"ok": True})
            partes = ruta.strip("/").split("/")
            if metodo == "GET" and len(partes) == 3 and partes[0] == "alumnos" and partes[2] == "promedio":
                return _resp(start_response, "200 OK", {"promedio": servicio.promedio_de(partes[1])})
            return _resp(start_response, "404 Not Found", {"error": "no existe"})
        except ValueError as e:        # reglas del dominio -> error del cliente
            return _resp(start_response, "400 Bad Request", {"error": str(e)})

    return app


def _resp(start_response, estado, cuerpo):
    datos = json.dumps(cuerpo).encode()
    start_response(estado, [("Content-Type", "application/json"), ("Content-Length", str(len(datos)))])
    return [datos]
