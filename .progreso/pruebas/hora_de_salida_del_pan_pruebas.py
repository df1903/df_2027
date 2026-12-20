"""Pruebas del revisor para hora_de_salida_del_pan."""
import importlib.util
import random
import time
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
RUTA = RAIZ / "problemas" / "hora_de_salida_del_pan" / "hora_de_salida_del_pan.py"
spec = importlib.util.spec_from_file_location("solucion_usuario", RUTA)
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)
usuario = mod.hora_de_salida


def fuerza_bruta(hora, minuto, duracion):
    """Avanza el reloj minuto a minuto y cuenta las medianoches."""
    dias = 0
    for _ in range(duracion):
        minuto += 1
        if minuto == 60:
            minuto = 0
            hora += 1
            if hora == 24:
                hora = 0
                dias += 1
    return (dias, hora, minuto)


def optima(hora, minuto, duracion):
    total = hora * 60 + minuto + duracion
    dias, resto = divmod(total, 24 * 60)
    return (dias, *divmod(resto, 60))


def correr_grupo(nombre, casos):
    pasaron = 0
    primer_fallo = None
    for args in casos:
        esperado = fuerza_bruta(*args)
        assert optima(*args) == esperado
        try:
            obtenido = usuario(*args)
        except Exception as e:  # noqa: BLE001
            obtenido = f"EXCEPCION: {e!r}"
        if obtenido == esperado and type(obtenido) is tuple:
            pasaron += 1
        elif primer_fallo is None:
            primer_fallo = (args, esperado, obtenido)
    print(f"{nombre}: {pasaron}/{len(casos)}")
    if primer_fallo:
        print(f"  primer fallo: entrada={primer_fallo[0]} esperado={primer_fallo[1]} obtenido={primer_fallo[2]}")
    return pasaron, len(casos)


ejemplos = [(8, 15, 50), (23, 30, 45), (0, 0, 0), (12, 0, 3600)]
esperados_enunciado = [(0, 9, 5), (1, 0, 15), (0, 0, 0), (3, 0, 0)]
assert [fuerza_bruta(*a) for a in ejemplos] == esperados_enunciado

bordes = [
    (0, 0, 1),        # mínimo avance
    (23, 59, 0),      # sin reposo justo antes de medianoche
    (23, 59, 1),      # termina exactamente en 00:00
    (0, 0, 1440),     # un día exacto desde medianoche
    (0, 0, 1439),     # un minuto antes de completar el día
    (23, 59, 10000),  # máximo absoluto
    (0, 0, 10000),
    (12, 30, 60),     # hora exacta
    (10, 0, 59),      # no cruza la hora
    (10, 1, 59),      # cruza la hora justo
    (0, 59, 1),
    (22, 0, 120),     # termina en 00:00
    (0, 0, 2880),     # dos días exactos
]

random.seed(12345)
aleatorios = [(random.randint(0, 23), random.randint(0, 59), random.randint(0, 3000)) for _ in range(300)]

total_p = total_t = 0
for nombre, casos in [("Ejemplos", ejemplos), ("Casos borde", bordes), ("Aleatorias vs. fuerza bruta", aleatorios)]:
    p, t = correr_grupo(nombre, casos)
    total_p += p
    total_t += t

# Rendimiento: duracion n, 2n, 4n con n=2500 (máximo 10000); se repite para medir algo
tiempos = []
for d in (2500, 5000, 10000):
    inicio = time.perf_counter()
    for _ in range(100000):
        usuario(17, 43, d)
    tiempos.append(time.perf_counter() - inicio)
print("Rendimiento (100000 llamadas cada uno): " + " · ".join(
    f"d={d} -> {t:.4f} s" for d, t in zip((2500, 5000, 10000), tiempos)))
print(f"Razón 4n/n: {tiempos[2] / tiempos[0]:.2f}")
print(f"TOTAL: {total_p}/{total_t}")
