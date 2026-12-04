"""Capa de DATOS: guarda y lee notas en SQLite.
Se usa ":memory:" en las pruebas, así son rápidas y no dejan basura."""
import sqlite3


class RepositorioNotas:
    def __init__(self, ruta=":memory:"):
        self.cn = sqlite3.connect(ruta, check_same_thread=False)
        self.cn.execute(
            "CREATE TABLE IF NOT EXISTS notas ("
            "codigo TEXT, evaluacion TEXT, nota REAL, peso REAL)"
        )

    def guardar(self, codigo, evaluacion, nota, peso):
        self.cn.execute("INSERT INTO notas VALUES (?,?,?,?)", (codigo, evaluacion, nota, peso))
        self.cn.commit()

    def notas_de(self, codigo):
        """Devuelve [(nota, peso), ...] del alumno."""
        filas = self.cn.execute("SELECT nota, peso FROM notas WHERE codigo=?", (codigo,))
        return [(n, p) for n, p in filas]
