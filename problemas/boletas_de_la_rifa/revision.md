# Revisión — Las boletas de la rifa

## Intento 1 · 2026-12-20 · APROBADO

### Pruebas
| Grupo | Resultado |
|---|---|
| Ejemplos | 4/4 |
| Casos borde | 12/12 |
| Aleatorias vs. fuerza bruta | 500/500 |
| Rendimiento | 50 000 llamadas → 0.0109 s · 100 000 → 0.0211 s · 200 000 → 0.0423 s (crecimiento ≈ lineal en el número de llamadas, es decir, O(1) por llamada; `numero = 1` y `numero = 1 000 000` tardan lo mismo: 0.0094 s vs. 0.0103 s) |

Casos borde probados: todo en 1; talonarios de 1 boleta y cajas de 1 talonario (cada boleta es su
propia caja); `numero == primera` con los máximos; última boleta de la caja 1 y de la caja 100;
primera boleta de la caja 2; frontera entre el talonario 1 y el 2; tamaños que no dividen al
rango (`7` y `13`). La fuerza bruta simula la impresión boleta a boleta.

### Tu enfoque
Primero pasas el número de la boleta a un índice que empieza en 0 (`numero - primera`). Con eso
todo el problema se vuelve "contar bloques completos y ver qué sobra":
- `caja`: cuántas cajas completas caben antes de la boleta, más 1.
- `talonario`: cuántos talonarios completos hay antes (contados desde el principio de todo) y,
  con `% talonarios_por_caja`, lo vuelves a llevar a 1 en cada caja nueva.
- `posicion`: lo que sobra al dividir por el tamaño del talonario, más 1.
- `restantes`: el tamaño de la caja menos el lugar que ocupa la boleta dentro de su caja, menos 1
  (la propia boleta).

El paso clave, restar `primera` antes de dividir, es justo lo que hace que las fronteras salgan
bien sin ningún `if`.

### Complejidad
- Tiempo: O(1). Son seis operaciones aritméticas sin importar lo grande que sea `numero`; las
  mediciones lo confirman (el tiempo por llamada no cambia entre `numero = 1` y `numero = 10^6`).
- Espacio: O(1). Solo guardas seis enteros.

### Lo que hiciste bien
- Correcto en todos los casos, incluidas las fronteras de caja y talonario, que es donde suelen
  aparecer los errores de "uno de más o uno de menos".
- Calculaste `boletas_por_caja` una sola vez y le pusiste un nombre que dice qué guarda.
- El cálculo de `talonario` (línea 8) es una idea limpia: el índice global de talonario módulo
  los talonarios por caja da directamente el talonario dentro de la caja.
- Esta vez no quedó código muerto ni espacios al final de las líneas: corregiste lo del problema
  anterior.

### Qué mejorar
- `boletas_de_la_rifa.py:5`: el nombre `posicion_numero` se confunde con `posicion` (línea 9),
  que es otra cosa (la posición dentro del talonario, contando desde 1). Guarda un desplazamiento
  desde la primera boleta, contando desde 0; un nombre como `indice` o `desplazamiento` lo deja
  claro y evita mezclarlos.
- `boletas_de_la_rifa.py:10`: calculas `posicion_numero % boletas_por_caja` dentro de la
  expresión de `restantes`, y es el dato que más se reutiliza ("lugar de la boleta dentro de su
  caja"). Guardarlo en una variable (por ejemplo `indice_en_caja`) hace que `restantes` se lea
  como `boletas_por_caja - indice_en_caja - 1`, y también permite sacar el talonario de ahí:
  `indice_en_caja // boletas_por_talonario + 1`. No cambia la complejidad, solo la lectura.
- `boletas_de_la_rifa.py:7-9`: alineaste los `=` con espacios extra (`caja      =`). Se ve
  ordenado, pero la guía de estilo de Python (PEP 8) recomienda un solo espacio a cada lado,
  porque al renombrar una variable hay que realinear todas las líneas. Es solo estilo. En el
  problema anterior también hubo espacios de más junto al `=`.
- `boletas_de_la_rifa.py:12`: los paréntesis de `return (caja, ...)` son opcionales; `return
  caja, talonario, posicion, restantes` también devuelve una tupla. Las dos formas son válidas;
  deja la que te parezca más clara.

### Solución de referencia
```python
def ubicar_boleta(numero: int, primera: int, boletas_por_talonario: int, talonarios_por_caja: int) -> tuple[int, int, int, int]:
    boletas_por_caja = boletas_por_talonario * talonarios_por_caja
    # Índice desde 0: la primera boleta impresa es la 0.
    indice = numero - primera
    # Cajas completas antes de la boleta, y lugar de la boleta dentro de su caja.
    cajas_antes, indice_en_caja = divmod(indice, boletas_por_caja)
    # Dentro de la caja: talonarios completos antes, y lugar dentro del talonario.
    talonarios_antes, indice_en_talonario = divmod(indice_en_caja, boletas_por_talonario)
    restantes = boletas_por_caja - 1 - indice_en_caja
    return cajas_antes + 1, talonarios_antes + 1, indice_en_talonario + 1, restantes
```
**Comparación con la tuya:** las dos son O(1) y equivalentes. La diferencia es el orden en que
se descompone el índice. La de referencia baja por niveles (todo → caja → talonario → boleta),
así cada `divmod` trabaja sobre el resto del nivel anterior y el valor `indice_en_caja` se calcula
una sola vez y se usa dos veces. La tuya calcula cada resultado por separado a partir del índice
global, lo que también es correcto, pero repite el mismo módulo en dos lugares. Con más niveles
(por ejemplo, cajas dentro de estantes) la descomposición en cascada sigue siendo igual de
simple; la tuya pediría un módulo más complicado en cada línea.

**Alternativas y su trade-off:**
- Simular la impresión boleta a boleta con un bucle (la fuerza bruta de las pruebas): es
  obviamente correcta pero O(numero - primera), hasta 10^6 pasos por llamada.
- Trabajar con números de 1 en adelante, sin pasar a índice 0: se puede, pero obliga a corregir
  con `- 1` y `+ 1` en cada división y es justo donde aparecen los errores en las fronteras. Pasar
  a índice 0 al principio y volver a 1 solo al final es la forma más segura.

### Patrón para llevarte
- **Técnica:** 0.1 Variables, tipos y operadores. Concretamente, descomponer un índice en
  unidades anidadas con división entera y módulo (`divmod` en cascada), después de pasarlo a
  índice desde 0.
- **Cómo reconocerlo:** elementos numerados en orden que se agrupan en bloques de tamaño fijo, y
  esos bloques en bloques mayores (páginas y renglones, filas y asientos, pisos y apartamentos);
  preguntas como "¿en qué grupo cae?" o "¿cuántos quedan en su grupo?".
- **Dónde reaparece:** convertir un índice plano en fila y columna de una matriz
  (`fila, col = divmod(i, ancho)`, tema 1.7), paginación (`pagina = i // tamaño`), conversión de
  segundos a días, horas y minutos, cambio de base numérica y bloques en estructuras como
  Fenwick y Segment Tree (nivel 4).
