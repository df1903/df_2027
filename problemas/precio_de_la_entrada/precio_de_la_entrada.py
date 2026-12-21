"""Precio de la entrada — enunciado completo en precio_de_la_entrada.md"""


def precio_entrada(edad: int, es_estudiante: bool, dia: str) -> int:
    valor = 0
    if edad > 12 and edad < 65:
        valor = 15
        if es_estudiante:
            valor = 10
    elif edad >= 4 or edad >= 65:
            valor = 8

    if dia in ("sabado", "domingo") and edad >= 4:
        valor += 2

    return valor


if __name__ == "__main__":
    ejemplos = [
        ((30, True, "lunes"), 10),
        ((3, False, "domingo"), 0),
        ((70, True, "sabado"), 10),
        ((12, False, "sabado"), 10),
    ]
    for args, esperado in ejemplos:
        obtenido = precio_entrada(*args)
        print("OK   " if obtenido == esperado else "FALLA", args, "->", obtenido, "| esperado:", esperado)
