# Perfil

- **Nivel actual:** 0 — Fundamentos
- **Problemas revisados:** 2 · **Aprobados:** 2 · **Aprobados al primer intento:** 2

## Temas dominados
- 0.1 Variables, tipos y operadores (hora_de_salida_del_pan, boletas_de_la_rifa).

## A reforzar
(ninguno)

## Fortalezas
- 0.1 Variables, tipos y operadores: usa `//` y `%` para convertir unidades y ubicar elementos
  en grupos anidados sin condicionales. Resuelve bien las fronteras (medianoche, última boleta
  de una caja) pasando a índice desde 0 antes de dividir (hora_de_salida_del_pan y
  boletas_de_la_rifa, ambos aprobados al primer intento).

## Errores recurrentes
- Espaciado alrededor de `=` (doble espacio o alineación con espacios extra). Solo estilo, no
  afecta la corrección. Evidencia: hora_de_salida_del_pan, boletas_de_la_rifa.

## Errores observados (últimos 10)
1. hora_de_salida_del_pan: código muerto (`raise NotImplementedError` después del `return`) y
   espacios sobrantes. Es legibilidad, no corrección.
2. boletas_de_la_rifa: nombre ambiguo (`posicion_numero` frente a `posicion`), un módulo
   repetido en vez de guardarlo en una variable, y `=` alineados con espacios extra. Es
   legibilidad, no corrección.

## Recomendación actual
El tema 0.1 está dominado. Sigue con 0.2 (condicionales y lógica booleana). Al escribir, cuida
que cada nombre diga qué guarda, sobre todo cuando conviven valores que cuentan desde 0 y desde 1.
