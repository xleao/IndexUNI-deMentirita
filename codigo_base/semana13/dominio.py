"""Capa de DOMINIO: lógica pura, sin base de datos ni red.
Es lo más fácil de probar (base de la pirámide: pruebas unitarias)."""


def promedio_ponderado(notas):
    """notas = lista de (nota, peso). Los pesos deben sumar 1.0.
    Ejemplo: [(14, 0.4), (10, 0.6)] -> 11.6"""
    if not notas:
        raise ValueError("no hay notas")
    if abs(sum(peso for _, peso in notas) - 1.0) > 1e-9:
        raise ValueError("los pesos deben sumar 1")
    for nota, _ in notas:
        if not 0 <= nota <= 20:
            raise ValueError("la nota debe estar entre 0 y 20")
    return round(sum(nota * peso for nota, peso in notas), 2)
