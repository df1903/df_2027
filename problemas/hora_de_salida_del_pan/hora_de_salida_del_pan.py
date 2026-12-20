"""La hora de salida del pan — enunciado completo en hora_de_salida_del_pan.md"""


def hora_de_salida(hora: int, minuto: int, duracion: int) -> tuple[int, int, int]:    
    # calculo de tiempos
    total_minutos = minuto + duracion
    total_horas = hora + (total_minutos // 60)
    # resultados
    dias =  total_horas // 24
    hora_final = total_horas % 24
    minuto_final = total_minutos % 60
    return (dias, hora_final, minuto_final)


if __name__ == "__main__":
    ejemplos = [
        ((8, 15, 50), (0, 9, 5)),
        ((23, 30, 45), (1, 0, 15)),
        ((0, 0, 0), (0, 0, 0)),
        ((12, 0, 3600), (3, 0, 0)),
    ]
    for args, esperado in ejemplos:
        obtenido = hora_de_salida(*args)
        print("OK   " if obtenido == esperado else "FALLA", args, "->", obtenido, "| esperado:", esperado)



