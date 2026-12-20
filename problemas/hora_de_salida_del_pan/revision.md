# Revisión — La hora de salida del pan

## Intento 1 · 2026-12-20 · APROBADO

### Pruebas
| Grupo | Resultado |
|---|---|
| Ejemplos | 4/4 |
| Casos borde | 13/13 |
| Aleatorias vs. fuerza bruta | 300/300 |
| Rendimiento | d=2500 → 0.0157 s · d=5000 → 0.0159 s · d=10000 → 0.0161 s (100 000 llamadas cada uno; crecimiento ≈ constante, razón 4n/n = 1.02) |

Casos borde probados: terminar exactamente a las 00:00 (`23:59 + 1`, `22:00 + 120`), días exactos
desde medianoche (`1440`, `2880`), un minuto antes de completar el día (`1439`), duración 0 justo
antes de medianoche, máximo `duracion = 10000`, y cruces de hora exactos (`10:01 + 59`).

### Tu enfoque
Haces una propagación en cascada, como cuando se suma a mano con "lo que se lleva": sumas los
minutos de inicio y la duración; lo que sobra de 60 se lleva a las horas (`total_minutos // 60`);
y lo que sobra de 24 horas se lleva a los días (`total_horas // 24`). Al final te quedas con los
restos (`% 60` y `% 24`) para la hora del reloj.

Lo bueno es que la regla de "terminar a las 00:00 cuenta como día nuevo; empezar a las 00:00 no
cuenta" sale sola de la división entera, sin ningún `if`. Como `hora < 24` al empezar, la
división `total_horas // 24` cuenta exactamente las medianoches que se cruzan.

### Complejidad
- Tiempo: O(1). Son unas pocas operaciones aritméticas sin importar el valor de `duracion`; las
  mediciones lo confirman (el tiempo no cambia al cuadruplicar la duración).
- Espacio: O(1). Solo usas cinco variables enteras.

### Lo que hiciste bien
- Correcto en todos los casos, incluidos los bordes de medianoche que el enunciado define con cuidado.
- Los nombres (`total_minutos`, `total_horas`, `hora_final`) dicen exactamente qué guarda cada variable.
- No hay bucles ni condicionales innecesarios: dejaste que `//` y `%` hicieran el trabajo.
- Separaste visualmente el cálculo y el resultado con comentarios breves.

### Qué mejorar
- `hora_de_salida_del_pan.py:16`: el `raise NotImplementedError` quedó después del `return`, así
  que nunca se ejecuta y es código muerto. Bórralo cuando termines la implementación.
- `hora_de_salida_del_pan.py:5` y `:9`: son líneas en blanco con espacios al final. Déjalas vacías
  del todo; muchos editores lo hacen solos si activas "trim trailing whitespace".
- `hora_de_salida_del_pan.py:11`: hay un doble espacio en `dias =  total_horas // 24`. Es solo
  estilo, pero conviene dejar un espacio a cada lado del `=`.
- Opcional, si te parece más claro: `divmod(a, b)` te da `(a // b, a % b)` en una sola llamada,
  por ejemplo `horas_extra, minuto_final = divmod(minuto + duracion, 60)`. Te ahorra calcular el
  mismo cociente y el mismo resto por separado.

### Solución de referencia
```python
MINUTOS_POR_DIA = 24 * 60


def hora_de_salida(hora: int, minuto: int, duracion: int) -> tuple[int, int, int]:
    # Pasar todo a una sola unidad: minutos desde la medianoche del día de inicio.
    total = hora * 60 + minuto + duracion
    # Cada bloque completo de 1440 minutos es una medianoche cruzada.
    dias, minutos_del_dia = divmod(total, MINUTOS_POR_DIA)
    # El resto se reparte en horas y minutos del reloj.
    hora_final, minuto_final = divmod(minutos_del_dia, 60)
    return (dias, hora_final, minuto_final)
```
**Comparación con la tuya:** las dos son O(1) y equivalentes. La tuya va de la unidad pequeña a
la grande (minutos → horas → días, "llevando" el excedente). La de referencia hace lo contrario:
convierte todo a la unidad más pequeña (minutos absolutos) y después descompone de mayor a menor.
Esta segunda forma escala mejor si se agregan unidades (segundos, semanas), porque siempre es
"convertir a una unidad base y descomponer con `divmod`".

**Alternativas y su trade-off:**
- Simular minuto a minuto con un bucle: es obviamente correcto, pero O(duracion). Sirve como
  fuerza bruta para comprobar, no como solución.
- Usar `datetime` + `timedelta` de la biblioteca estándar: es robusto y legible en código real,
  pero oculta justo la aritmética que este tema quiere que practiques, y contar los días exige
  restar fechas.

### Patrón para llevarte
- **Técnica:** 0.1 Variables, tipos y operadores. Concretamente, división entera y módulo para
  convertir unidades (aritmética de reloj).
- **Cómo reconocerlo:** cantidades que "dan la vuelta" (horas en 24, minutos en 60, días de la
  semana en 7, posiciones en un arreglo circular) o conversiones entre unidades mixtas (segundos
  a h:m:s, centavos a billetes y monedas).
- **Dónde reaparece:** índices circulares (`(i + k) % n`) en rotación de arreglos y buffers
  circulares, conversión de bases numéricas, coordenadas de una matriz a partir de un índice
  plano (`fila, col = divmod(i, ancho)`) y aritmética modular en el nivel 7.
