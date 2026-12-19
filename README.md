# Entrenamiento de lógica de programación

Proyecto para aprender haciendo: problemas estilo LeetCode/HackerRank en Python, desde
fundamentos hasta diseño de software. Tú piensas y resuelves; dos agentes de Claude Code
generan los problemas, revisan las soluciones y llevan el progreso.

## Temas

| Nivel | Contenido |
|---|---|
| 0. Fundamentos | Variables y operadores, condicionales, bucles, funciones, strings, listas, tuplas, diccionarios y sets |
| 1. Arreglos, strings y hashing | Recorridos y acumuladores, hash maps y sets, dos punteros, ventana deslizante, sumas de prefijos, manipulación de strings, matrices 2D |
| 2. Complejidad, recursión, ordenamiento y búsqueda | Big-O, recursión, algoritmos de ordenamiento, búsqueda binaria, ordenamiento como herramienta |
| 3. Estructuras lineales | Pilas, colas y deques, listas enlazadas, heaps, diseño de estructuras |
| 4. Árboles | Árboles binarios, BST, árboles balanceados, tries, Fenwick y Segment Tree, LCA y diámetro |
| 5. Grafos | BFS y DFS, componentes y ciclos, orden topológico, Union-Find, caminos mínimos, árbol de expansión mínima |
| 6. Paradigmas | Backtracking, greedy, divide y vencerás, programación dinámica |
| 7. Técnicas avanzadas | Manipulación de bits, teoría de números, algoritmos de strings, barrido y geometría |
| 8. Diseño de software | POO, SOLID, patrones de diseño, refactorización, diseño orientado a objetos |

## Agentes y cómo usarlos

Abre Claude Code en la carpeta del proyecto y pide las cosas en lenguaje natural. Las
soluciones se ejecutan con Python 3.

### `generador-problemas`

Crea un problema nuevo ajustado a tu nivel, tus temas pendientes y tus errores recurrentes.

- `genera un problema`
- `genera un problema de dos punteros`
- `dame un ejercicio de nivel 2, dificultad media`

Cada problema queda en `problemas/<nombre>/`: lee el enunciado en `<nombre>.md`, escribe tu
solución en `<nombre>.py` y pruébala con `python <nombre>.py`.

### `revisor-soluciones`

Prueba tu solución con casos borde, pruebas aleatorias y de rendimiento, y deja la
retroalimentación en `revision.md`. No modifica tu código.

- `revisa <nombre>`
- `ya terminé`
- `revela la solución`

Si el primer intento falla, recibes una pista. Si falla el segundo, o pides que la revele,
recibes la solución completa explicada.

### Consultar el progreso

- `¿cómo voy?` muestra nivel actual, temas dominados, temas a reforzar y siguiente tema.
