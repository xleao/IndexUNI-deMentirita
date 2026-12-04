"""CÓDIGO LEGACY (el "antes"). No se toca: es el edificio viejo del Strangler Fig.

Calcula la nota final de un curso y el mensaje de estado.
Tiene olores a propósito (Bloater: lógica larga y anidada; números mágicos).
"""


def calcular_nota_final(pc, ep, ef, asistencia):
    """pc = lista de prácticas, ep = examen parcial, ef = examen final.
    Devuelve (nota, estado)."""
    if asistencia < 70:
        return (0, "inhabilitado")
    if len(pc) == 0:
        return (0, "sin datos")
    if len(pc) >= 4:
        # con 4 o más prácticas se elimina la más baja
        m = min(pc)
        s = 0
        for x in pc:
            s = s + x
        s = s - m
        p = s / (len(pc) - 1)
    else:
        s = 0
        for x in pc:
            s = s + x
        p = s / len(pc)
    n = p * 0.4 + ep * 0.3 + ef * 0.3
    n = round(n, 1)
    if n >= 10.5:
        return (n, "aprobado")
    else:
        if n >= 8:
            return (n, "sustitutorio")
        else:
            return (n, "desaprobado")


def texto_estado(nota, estado):
    """Mensaje que ve el alumno en pantalla."""
    if estado == "aprobado":
        return "Aprobaste con " + str(nota)
    elif estado == "sustitutorio":
        return "Puedes rendir el sustitutorio (nota " + str(nota) + ")"
    elif estado == "desaprobado":
        return "Desaprobado con " + str(nota)
    elif estado == "inhabilitado":
        return "Inhabilitado por inasistencias"
    else:
        return "Sin datos"
