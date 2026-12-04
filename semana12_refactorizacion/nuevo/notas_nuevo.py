"""CÓDIGO NUEVO (el "después"): mismas reglas que el legacy, pero con Extract Method.

Cada regla de negocio vive en una función pequeña con nombre propio.
Debe comportarse EXACTAMENTE igual que el legacy (lo demuestran los tests).
"""

# Constantes con nombre en vez de números mágicos (0.4, 0.3, 70, 10.5, 8, 4)
ASISTENCIA_MINIMA = 70
PESO_PC, PESO_EP, PESO_EF = 0.4, 0.3, 0.3
NOTA_APROBATORIA = 10.5
NOTA_SUSTITUTORIO = 8
PRACTICAS_PARA_ELIMINAR_MENOR = 4


def promedio_practicas(pc):
    """Extract Method: promedio de prácticas, eliminando la menor si hay 4 o más."""
    if len(pc) >= PRACTICAS_PARA_ELIMINAR_MENOR:
        return (sum(pc) - min(pc)) / (len(pc) - 1)
    return sum(pc) / len(pc)


def clasificar(nota):
    """Extract Method: convierte la nota en un estado."""
    if nota >= NOTA_APROBATORIA:
        return "aprobado"
    if nota >= NOTA_SUSTITUTORIO:
        return "sustitutorio"
    return "desaprobado"


def calcular_nota_final(pc, ep, ef, asistencia):
    # Guard clauses: casos de salida temprana, sin anidar ifs
    if asistencia < ASISTENCIA_MINIMA:
        return (0, "inhabilitado")
    if not pc:
        return (0, "sin datos")

    nota = promedio_practicas(pc) * PESO_PC + ep * PESO_EP + ef * PESO_EF
    nota = round(nota, 1)
    return (nota, clasificar(nota))


# Replace Conditional with lookup: el if/elif largo pasa a una tabla
_MENSAJES = {
    "aprobado": "Aprobaste con {nota}",
    "sustitutorio": "Puedes rendir el sustitutorio (nota {nota})",
    "desaprobado": "Desaprobado con {nota}",
    "inhabilitado": "Inhabilitado por inasistencias",
}


def texto_estado(nota, estado):
    return _MENSAJES.get(estado, "Sin datos").format(nota=nota)
