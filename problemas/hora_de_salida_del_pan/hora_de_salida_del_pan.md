# La hora de salida del pan

> **Nivel:** 0 · **Dificultad:** Fácil · **Generado:** 2026-12-19

## Enunciado
En una panadería, algunas masas pasan horas o incluso días fermentando antes de estar listas. El panadero anota a qué hora deja la masa y cuántos minutos debe reposar, y quiere saber cuándo tiene que volver por ella.

Dada la hora de inicio (en formato de 24 horas) y la duración del reposo en minutos, calcula cuántos días han pasado y qué hora marcará el reloj cuando termine.

## Entrada
- `hora` (`int`): hora de inicio.
- `minuto` (`int`): minuto de inicio.
- `duracion` (`int`): minutos que debe reposar la masa.

## Salida
Una tupla de tres enteros `(dias, hora_final, minuto_final)`:
- `dias`: cuántas veces pasa el reloj por la medianoche (00:00) después del inicio y hasta el momento final, incluido. Terminar exactamente a las 00:00 cuenta como un día nuevo; empezar a las 00:00 no cuenta.
- `hora_final`: entre 0 y 23.
- `minuto_final`: entre 0 y 59.

## Restricciones
- `0 <= hora <= 23`
- `0 <= minuto <= 59`
- `0 <= duracion <= 10000`

## Ejemplos
### Ejemplo 1
**Entrada:** `hora = 8, minuto = 15, duracion = 50`
**Salida:** `(0, 9, 5)`
**Explicación:** 50 minutos después de las 08:15 son las 09:05 del mismo día.

### Ejemplo 2
**Entrada:** `hora = 23, minuto = 30, duracion = 45`
**Salida:** `(1, 0, 15)`
**Explicación:** pasan 30 minutos hasta la medianoche y 15 más: son las 00:15 del día siguiente.

### Ejemplo 3 (caso borde)
**Entrada:** `hora = 0, minuto = 0, duracion = 0`
**Salida:** `(0, 0, 0)`
**Explicación:** no hay reposo, así que no cambia la hora ni pasa ningún día.

### Ejemplo 4
**Entrada:** `hora = 12, minuto = 0, duracion = 3600`
**Salida:** `(3, 0, 0)`
**Explicación:** 3600 minutos son 60 horas: 12 para llegar a la primera medianoche y otras 48 (dos días completos). Termina justo a las 00:00 del tercer día.

## Firma
```python
def hora_de_salida(hora: int, minuto: int, duracion: int) -> tuple[int, int, int]:
```

## Qué debes hacer
Implementa la solución en `hora_de_salida_del_pan.py` sin cambiar la firma. Ejecuta `python hora_de_salida_del_pan.py`
para probar los ejemplos. Cuando termines, pide: **"revisa hora_de_salida_del_pan"**.

## Tu razonamiento (opcional)
<!-- Explica cómo pensaste el problema: qué observaste, qué descartaste y por qué.
     El revisor también evalúa esto. -->
