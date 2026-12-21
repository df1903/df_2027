# Precio de la entrada

> **Nivel:** 0 · **Dificultad:** Fácil · **Generado:** 2026-12-20

## Enunciado
Un museo calcula el precio de cada entrada según la edad del visitante, si es estudiante y el
día de la visita. Las reglas son:

- Los menores de 4 años entran gratis, siempre.
- De 4 a 12 años (inclusive) y de 65 años en adelante, la entrada cuesta 8.
- De 13 a 64 años, la entrada cuesta 15, o 10 si la persona es estudiante.
- Los sábados y domingos se suman 2 al precio, salvo que la entrada sea gratis.

Calcula el precio que paga un visitante.

## Entrada
- `edad`: entero, edad en años cumplidos.
- `es_estudiante`: booleano, `True` si presenta carné de estudiante.
- `dia`: cadena en minúsculas y sin tildes: `"lunes"`, `"martes"`, `"miercoles"`, `"jueves"`,
  `"viernes"`, `"sabado"` o `"domingo"`.

## Salida
Un entero con el precio final de la entrada.

## Restricciones
- 0 ≤ `edad` ≤ 120.
- `dia` es siempre uno de los siete valores indicados.

## Ejemplos
### Ejemplo 1
**Entrada:** `edad=30, es_estudiante=True, dia="lunes"`
**Salida:** `10`
**Explicación:** Tiene entre 13 y 64 años y es estudiante: 10. Es día entre semana, sin recargo.

### Ejemplo 2
**Entrada:** `edad=3, es_estudiante=False, dia="domingo"`
**Salida:** `0`
**Explicación:** Menor de 4 años: gratis, y el recargo de fin de semana no se aplica a entradas gratis.

### Ejemplo 3
**Entrada:** `edad=70, es_estudiante=True, dia="sabado"`
**Salida:** `10`
**Explicación:** A partir de 65 años cuesta 8 (ser estudiante no cambia nada) y el sábado suma 2.

### Ejemplo 4
**Entrada:** `edad=12, es_estudiante=False, dia="sabado"`
**Salida:** `10`
**Explicación:** 12 años aún está en el tramo de 8; con el recargo del sábado son 10.

## Firma
```python
def precio_entrada(edad: int, es_estudiante: bool, dia: str) -> int:
```

## Qué debes hacer
Implementa la solución en `precio_de_la_entrada.py` sin cambiar la firma. Ejecuta
`python precio_de_la_entrada.py` para probar los ejemplos. Cuando termines, pide:
**"revisa precio_de_la_entrada"**.

## Tu razonamiento (opcional)
<!-- Explica cómo pensaste el problema: qué observaste, qué descartaste y por qué.
     El revisor también evalúa esto. -->
