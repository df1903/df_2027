# Las boletas de la rifa

> **Nivel:** 0 · **Dificultad:** Media · **Generado:** 2026-12-20

## Enunciado
Un colegio imprimió boletas numeradas de forma consecutiva para una rifa. Las boletas se agrupan
en orden en talonarios (todos con la misma cantidad de boletas) y los talonarios se guardan en
orden en cajas (todas con la misma cantidad de talonarios). La boleta con el número `primera` es
la primera boleta del primer talonario de la primera caja.

Dado el número de una boleta, indica en qué caja está, en qué talonario dentro de esa caja, en
qué posición dentro de ese talonario, y cuántas boletas de **la misma caja** tienen un número
mayor que el suyo.

## Entrada
- `numero` (`int`): número de la boleta que se busca.
- `primera` (`int`): número de la primera boleta impresa.
- `boletas_por_talonario` (`int`): cantidad de boletas que tiene cada talonario.
- `talonarios_por_caja` (`int`): cantidad de talonarios que tiene cada caja.

## Salida
Una tupla de cuatro enteros `(caja, talonario, posicion, restantes)`:

- `caja`: número de la caja, contando desde 1.
- `talonario`: número del talonario **dentro de su caja**, contando desde 1 (vuelve a 1 en cada
  caja nueva).
- `posicion`: posición de la boleta **dentro de su talonario**, contando desde 1.
- `restantes`: cuántas boletas de esa caja vienen después de la buscada. Si es la última de la
  caja, es 0.

Todas las cajas se consideran llenas.

## Restricciones
- `1 <= primera <= numero <= 1 000 000`
- `1 <= boletas_por_talonario <= 100`
- `1 <= talonarios_por_caja <= 100`

## Ejemplos
### Ejemplo 1
**Entrada:** `numero = 73, primera = 1, boletas_por_talonario = 10, talonarios_por_caja = 5`
**Salida:** `(2, 3, 3, 27)`
**Explicación:** Cada caja tiene 50 boletas, así que la caja 1 va de la 1 a la 50 y la caja 2 de
la 51 a la 100. En la caja 2, el talonario 3 va de la 71 a la 80, y la 73 es su tercera boleta.
Después de ella quedan en la caja las boletas 74 a 100, que son 27.

### Ejemplo 2
**Entrada:** `numero = 1000, primera = 1000, boletas_por_talonario = 25, talonarios_por_caja = 4`
**Salida:** `(1, 1, 1, 99)`
**Explicación:** Es la primera boleta impresa. En su caja de 100 boletas quedan otras 99 después.

### Ejemplo 3 (caso borde)
**Entrada:** `numero = 740, primera = 501, boletas_por_talonario = 20, talonarios_por_caja = 6`
**Salida:** `(2, 6, 20, 0)`
**Explicación:** Cada caja tiene 120 boletas: la caja 1 va de la 501 a la 620 y la caja 2 de la
621 a la 740. La 740 es la última boleta del último talonario de la caja 2.

### Ejemplo 4
**Entrada:** `numero = 12, primera = 5, boletas_por_talonario = 1, talonarios_por_caja = 3`
**Salida:** `(3, 2, 1, 1)`
**Explicación:** Cada talonario tiene una sola boleta. Las cajas contienen las boletas 5–7, 8–10
y 11–13. La 12 está en el segundo talonario de la caja 3 y después de ella solo queda la 13.

## Firma
```python
def ubicar_boleta(numero: int, primera: int, boletas_por_talonario: int, talonarios_por_caja: int) -> tuple[int, int, int, int]:
```

## Qué debes hacer
Implementa la solución en `boletas_de_la_rifa.py` sin cambiar la firma. Ejecuta
`python boletas_de_la_rifa.py` para probar los ejemplos. Cuando termines, pide:
**"revisa boletas_de_la_rifa"**.

## Tu razonamiento (opcional)
<!-- Explica cómo pensaste el problema: qué observaste, qué descartaste y por qué.
     El revisor también evalúa esto. -->
