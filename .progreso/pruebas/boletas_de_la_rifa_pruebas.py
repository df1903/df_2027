"""Pruebas del revisor para boletas_de_la_rifa."""
import importlib.util
import os
import random
import time

RAIZ = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
RUTA = os.path.join(RAIZ, "problemas", "boletas_de_la_rifa", "boletas_de_la_rifa.py")
spec = importlib.util.spec_from_file_location("sol_usuario", RUTA)
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)
usuario = mod.ubicar_boleta


def fuerza_bruta(numero, primera, bpt, tpc):
    """Simula la impresion boleta a boleta."""
    caja, talonario, posicion = 1, 1, 1
    actual = primera
    while actual < numero:
        actual += 1
        posicion += 1
        if posicion > bpt:
            posicion = 1
            talonario += 1
            if talonario > tpc:
                talonario = 1
                caja += 1
    restantes = (tpc - talonario) * bpt + (bpt - posicion)
    return (caja, talonario, posicion, restantes)


def optima(numero, primera, bpt, tpc):
    indice = numero - primera
    por_caja = bpt * tpc
    dentro_caja = indice % por_caja
    return (indice // por_caja + 1, dentro_caja // bpt + 1, dentro_caja % bpt + 1,
            por_caja - 1 - dentro_caja)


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
ejemplos = [((73, 1, 10, 5), (2, 3, 3, 27)), ((1000, 1000, 25, 4), (1, 1, 1, 99)),
            ((740, 501, 20, 6), (2, 6, 20, 0)), ((12, 5, 1, 3), (3, 2, 1, 1))]
p = 0
for args, esp in ejemplos:
    assert fuerza_bruta(*args) == esp and optima(*args) == esp
    p += usuario(*args) == esp
print(f"Ejemplos: {p}/{len(ejemplos)}")
total_p += p; total_t += len(ejemplos)

# Casos borde
borde = [
    (1, 1, 1, 1),                 # todo 1
    (1_000_000, 1, 1, 1),          # cada boleta es su propia caja
    (1_000_000, 1_000_000, 100, 100),  # numero == primera, maximos
    (1_000_000, 1, 100, 100),      # ultima de la caja 100
    (10_000, 1, 100, 100),         # ultima de la caja 1
    (10_001, 1, 100, 100),         # primera de la caja 2
    (100, 1, 100, 100),            # ultima del talonario 1
    (101, 1, 100, 100),            # primera del talonario 2
    (5, 1, 1, 100),                # talonarios de 1 boleta
    (5, 1, 100, 1),                # cajas de 1 talonario
    (3, 1, 2, 1),                  # cambio de caja con cajas de 1 talonario
    (999_999, 2, 7, 13),           # tamanos que no dividen
]
p, t = correr("Casos borde", borde, optima)
total_p += p; total_t += t

# Aleatorias pequenas vs fuerza bruta
rng = random.Random(20261220)
aleatorios = []
for _ in range(500):
    primera = rng.randint(1, 300)
    numero = rng.randint(primera, primera + 400)
    aleatorios.append((numero, primera, rng.randint(1, 12), rng.randint(1, 12)))
p, t = correr("Aleatorias vs. fuerza bruta", aleatorios, fuerza_bruta)
total_p += p; total_t += t

# Rendimiento: n llamadas con entradas maximas
print("Rendimiento (llamadas con valores cerca del maximo):")
tiempos = []
for n in (50_000, 100_000, 200_000):
    casos = [(rng.randint(1, 1_000_000), 1, rng.randint(1, 100), rng.randint(1, 100)) for _ in range(n)]
    t0 = time.perf_counter()
    for c in casos:
        usuario(*c)
    tiempos.append(time.perf_counter() - t0)
    print(f"  {n} llamadas -> {tiempos[-1]:.4f} s")
print(f"  razon 2n/n={tiempos[1]/tiempos[0]:.2f} 4n/2n={tiempos[2]/tiempos[1]:.2f}")
# tiempo por llamada independiente de 'numero'
t0 = time.perf_counter(); [usuario(1, 1, 1, 1) for _ in range(50_000)]; ta = time.perf_counter() - t0
t0 = time.perf_counter(); [usuario(1_000_000, 1, 1, 1) for _ in range(50_000)]; tb = time.perf_counter() - t0
print(f"  numero=1 vs numero=1e6 (50k llamadas): {ta:.4f} s vs {tb:.4f} s")

print(f"TOTAL: {total_p}/{total_t}")
