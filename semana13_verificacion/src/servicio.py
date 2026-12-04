"""Capa de SERVICIO: une el dominio con el repositorio (se prueba en integración)."""
from semana13_verificacion.src.dominio import promedio_ponderado


class ServicioNotas:
    def __init__(self, repo):
        self.repo = repo   # se recibe de afuera: así en tests se puede usar uno en memoria

    def registrar(self, codigo, evaluacion, nota, peso):
        self.repo.guardar(codigo, evaluacion, nota, peso)

    def promedio_de(self, codigo):
        return promedio_ponderado(self.repo.notas_de(codigo))
