"""Pruebas del revisor para precio_de_la_entrada."""
import importlib.util
import os
import random
import time

RAIZ = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
RUTA = os.path.join(RAIZ, "problemas", "precio_de_la_entrada", "precio_de_la_entrada.py")
spec = importlib.util.spec_from_file_location("sol_usuario", RUTA)
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)
usuario = mod.precio_entrada

DIAS = ["lunes", "martes", "miercoles", "jueves", "viernes", "sabado", "domingo"]


def fuerza_bruta(edad, es_estudiante, dia):
    """Traduccion literal de cada regla del enunciado, una por una."""
    if edad < 4:
        return 0
    if 4 <= edad <= 12:
        base = 8
    elif edad >= 65:
        base = 8
    elif es_estudiante:
        base = 10
    else:
        base = 15
    if dia == "sabado" or dia == "domingo":
        base += 2
    return base


def optima(edad, es_estudiante, dia):
    if edad < 4:
        return 0
    if edad <= 12 or edad >= 65:
        precio = 8
    else:
        precio = 10 if es_estudiante else 15
    if dia in ("sabado", "domingo"):
        precio += 2
    return precio


def correr(nombre, casos, ref):
    pasaron, fallo = 0, None
    for args in casos:
        esperado = ref(*args)
        try:
            obtenido = usuario(*args)
        except Exception as e:  # noqa: BLE001
            obtenido = f"EXCEPCION {type(e).__name__}: {e}"
        if obtenido == esperado:
            pasaron += 1
        elif fallo is None:
            fallo = (args, esperado, obtenido)
    print(f"{nombre}: {pasaron}/{len(casos)}")
    if fallo:
        print(f"  primer fallo: entrada={fallo[0]} esperado={fallo[1]} obtenido={fallo[2]}")
    return pasaron, len(casos)


total_p = total_t = 0

# Ejemplos del enunciado
ejemplos = [((30, True, "lunes"), 10), ((3, False, "domingo"), 0),
            ((70, True, "sabado"), 10), ((12, False, "sabado"), 10)]
for args, esp in ejemplos:
    assert fuerza_bruta(*args) == esp and optima(*args) == esp
p, t = correr("Ejemplos", [a for a, _ in ejemplos], optima)
total_p += p; total_t += t

# Casos borde: todas las fronteras de edad x estudiante x entre semana / fin de semana
edades_frontera = [0, 3, 4, 5, 12, 13, 64, 65, 66, 120]
borde = [(e, est, d) for e in edades_frontera for est in (False, True)
         for d in ("lunes", "viernes", "sabado", "domingo")]
p, t = correr("Casos borde", borde, optima)
total_p += p; total_t += t

# Aleatorias con semilla fija vs. fuerza bruta
rng = random.Random(20261220)
aleatorios = [(rng.randint(0, 120), rng.choice([False, True]), rng.choice(DIAS)) for _ in range(300)]
p, t = correr("Aleatorias vs. fuerza bruta", aleatorios, fuerza_bruta)
total_p += p; total_t += t

# Exhaustivo: el espacio de entradas es pequeno (121 x 2 x 7 = 1694)
exhaustivo = [(e, est, d) for e in range(121) for est in (False, True) for d in DIAS]
p, t = correr("Exhaustivo vs. fuerza bruta (informativo)", exhaustivo, fuerza_bruta)
fallos = [c for c in exhaustivo if usuario(*c) != fuerza_bruta(*c)]
print(f"  entradas distintas que fallan: {len(fallos)} -> {fallos[:8]}")
assert all(optima(*c) == fuerza_bruta(*c) for c in exhaustivo)

# Rendimiento: n llamadas (cada llamada es O(1); se mide que el total crezca lineal)
print("Rendimiento (llamadas):")
tiempos = []
for n in (50_000, 100_000, 200_000):
    casos = [(rng.randint(0, 120), rng.choice([False, True]), rng.choice(DIAS)) for _ in range(n)]
    t0 = time.perf_counter()
    for c in casos:
        usuario(*c)
    tiempos.append(time.perf_counter() - t0)
    print(f"  {n} llamadas -> {tiempos[-1]:.4f} s")
print(f"  razon 2n/n={tiempos[1]/tiempos[0]:.2f} 4n/2n={tiempos[2]/tiempos[1]:.2f}")

print(f"TOTAL: {total_p}/{total_t}")
