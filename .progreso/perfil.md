# Perfil

- **Nivel actual:** 0 — Fundamentos
- **Problemas revisados:** 3 · **Aprobados:** 3 · **Aprobados al primer intento:** 3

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
- Espacios de más o sangría irregular (`=` alineados, doble espacio tras `and`, líneas en
  blanco con espacios, sangría de 12 en vez de 8). Solo estilo, no afecta la corrección.
  Evidencia: hora_de_salida_del_pan, boletas_de_la_rifa, precio_de_la_entrada.
- Repite un cálculo o una regla en lugar de reutilizar el resultado ya obtenido (un módulo
  calculado dos veces, la frontera de "gratis" escrita en dos condiciones). Evidencia: boletas_de_la_rifa,
  precio_de_la_entrada.

## Errores observados (últimos 10)
1. hora_de_salida_del_pan: código muerto (`raise NotImplementedError` después del `return`) y
   espacios sobrantes. Es legibilidad, no corrección.
2. boletas_de_la_rifa: nombre ambiguo (`posicion_numero` frente a `posicion`), un módulo
   repetido en vez de guardarlo en una variable, y `=` alineados con espacios extra. Es
   legibilidad, no corrección.
3. precio_de_la_entrada: el recargo pregunta `edad >= 4` en vez de `valor > 0`, así que la
   frontera de "gratis" queda escrita en dos condiciones. Además, condición redundante
   (`or edad >= 65`) y sangría irregular. Aprobado al primer intento.

## Recomendación actual
Sigue con 0.2 (condicionales y lógica booleana). Te falta 1 aprobado para dominarlo, y debe
ser Media o Difícil. Antes de escribir los `if`, ordena los tramos para que cada frontera
aparezca una sola vez. Resuelve primero el caso que anula todo lo demás. Si una regla
depende del resultado de otra, pregunta por ese resultado. Prueba a mano cada frontera
(justo antes, en ella y justo después).
