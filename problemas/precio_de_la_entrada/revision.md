# Revisión — Precio de la entrada

## Intento 1 · 2026-12-20 · APROBADO

### Pruebas
| Grupo | Resultado |
|---|---|
| Ejemplos | 4/4 |
| Casos borde | 80/80 |
| Aleatorias vs. fuerza bruta | 300/300 |
| Exhaustivo (las 1694 entradas posibles, informativo) | 1694/1694 |
| Rendimiento | 50 000 llamadas → 0.0069 s · 100 000 → 0.0138 s · 200 000 → 0.0278 s (crecimiento ≈ lineal en el número de llamadas, O(1) cada una) |

Los casos borde cruzan las edades 0, 3, 4, 5, 12, 13, 64, 65, 66 y 120 con estudiante sí/no y
con lunes, viernes, sábado y domingo. Como solo hay 121 × 2 × 7 entradas posibles, también se
probaron todas: ninguna falla.

### Tu enfoque
Partes de `valor = 0` (gratis). Con un `if/elif` asignas el precio base: 15 o 10 en el tramo
de 13 a 64, y 8 en el resto si la edad es al menos 4. Después sumas 2 en fin de semana, solo
si la edad es al menos 4.

### Complejidad
- Tiempo: O(1). Son unas pocas comparaciones fijas, y `dia in ("sabado", "domingo")` busca en
  una tupla de 2 elementos, que no crece.
- Espacio: O(1). Una sola variable.

### Lo que hiciste bien
- Resolviste todos los casos: 1694/1694 en la prueba exhaustiva.
- Empezar en `valor = 0` hace que "gratis" sea lo que queda si no entra en ningún tramo.
- `dia in ("sabado", "domingo")` se lee mejor que dos comparaciones unidas con `or`.
- Mantuviste los ejemplos del `__main__` para probar solo.

### Qué mejorar
1. `precio_de_la_entrada.py:14`: la frontera de "gratis" sigue escrita dos veces (la `elif`
   de la línea 11 y `edad >= 4` aquí). Es el punto frágil: si una de las dos cambia y la otra no, falla. El
   enunciado dice "salvo que la entrada sea gratis", así que pregunta eso:
   `if dia in ("sabado", "domingo") and valor > 0:`. Así, si la regla de los menores cambia
   (por ejemplo a menores de 5), solo la tocas en un sitio.
2. `precio_de_la_entrada.py:11`: en `edad >= 4 or edad >= 65`, la parte `or edad >= 65` sobra,
   porque toda edad de 65 o más ya es `>= 4`. Confunde, porque parece que agrega un caso.
   Déjala como `elif edad >= 4:`.
3. `precio_de_la_entrada.py:7`: Python permite encadenar comparaciones. `12 < edad < 65` dice
   lo mismo que `edad > 12 and edad < 65` y se lee como el enunciado ("de 13 a 64").
4. `precio_de_la_entrada.py:8-10`: asignas 15 y luego lo sobrescribes con 10. Es opcional,
   pero `valor = 10 if es_estudiante else 15` lo dice en una línea sin pasar por un valor
   que luego se descarta.
5. `precio_de_la_entrada.py:6` y `:12`: la línea 6 solo tiene espacios, y la línea 12 tiene
   12 espacios de sangría en lugar de 8. Usa 4 espacios por nivel y deja las líneas en blanco
   vacías del todo.

### Solución de referencia
```python
def precio_entrada(edad: int, es_estudiante: bool, dia: str) -> int:
    if edad < 4:
        return 0                      # gratis: se resuelve primero y nada más lo toca

    if edad <= 12 or edad >= 65:      # niños de 4 a 12 y mayores
        precio = 8
    else:                             # de 13 a 64
        precio = 10 if es_estudiante else 15

    if dia in ("sabado", "domingo"):  # aquí ya sabemos que no es gratis
        precio += 2
    return precio
```
Esta versión saca primero el caso que cancela todo lo demás ("gratis, siempre") con un
`return` temprano. Así la frontera de 4 años aparece una sola vez, y el recargo de fin de
semana ya no tiene que preguntar si la entrada es gratis. La tuya hace lo mismo con una
variable que arranca en 0. Es igual de correcta, pero necesita volver a preguntar por el
gratis al final, y ahí es donde suele colarse el error.

Alternativas:
- **Tu estructura con `valor > 0` en el recargo.** Mantiene una sola salida (`return`) y
  pregunta por el resultado, no por la edad. Es la corrección mínima a tu código.
- **Tabla de tramos** (lista de `(edad_maxima, precio)` recorrida con un bucle). Se vuelve
  útil si los tramos fueran muchos o vinieran de un archivo de configuración. Con 3 tramos
  fijos es sobreingeniería: más difícil de leer que los `if`.

### Patrón para llevarte
- **Técnica:** 0.2 Condicionales y lógica booleana: tramos con `if/elif/else` y reglas que
  dependen de otras.
- **Cómo reconocerlo:** rangos numéricos ("de 4 a 12 inclusive"), una regla que lo anula todo
  ("siempre") y una que depende del resultado de otra ("salvo que sea gratis").
- **Dónde reaparece:** tarifas, descuentos e impuestos por tramos, calificaciones por notas,
  validaciones de formularios y clasificación de triángulos o fechas. Sirve lo mismo: resuelve
  primero el caso que anula el resto, ordena los tramos para que cada frontera aparezca una
  vez y prueba justo antes, en y justo después de cada frontera.
