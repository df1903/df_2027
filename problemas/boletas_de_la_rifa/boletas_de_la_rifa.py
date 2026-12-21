"""Las boletas de la rifa — enunciado completo en boletas_de_la_rifa.md"""


def ubicar_boleta(numero: int, primera: int, boletas_por_talonario: int, talonarios_por_caja: int) -> tuple[int, int, int, int]:
    posicion_numero = numero - primera
    boletas_por_caja = talonarios_por_caja * boletas_por_talonario
    caja      = posicion_numero // boletas_por_caja + 1
    talonario = (posicion_numero // boletas_por_talonario) % talonarios_por_caja + 1
    posicion  = posicion_numero % boletas_por_talonario + 1
    restantes = boletas_por_caja - (posicion_numero % boletas_por_caja) - 1

    return (caja, talonario, posicion, restantes)


if __name__ == "__main__":
    ejemplos = [
        ((73, 1, 10, 5), (2, 3, 3, 27)),
        ((1000, 1000, 25, 4), (1, 1, 1, 99)),
        ((740, 501, 20, 6), (2, 6, 20, 0)),
        ((12, 5, 1, 3), (3, 2, 1, 1)),
    ]
    for args, esperado in ejemplos:
        obtenido = ubicar_boleta(*args)
        print("OK   " if obtenido == esperado else "FALLA", args, "->", obtenido, "| esperado:", esperado)
