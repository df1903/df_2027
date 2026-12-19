# Entrenamiento de lógica de programación

Proyecto para aprender haciendo: problemas estilo LeetCode/HackerRank en Python, desde
fundamentos (nivel 0) hasta diseño de software (nivel 8). El usuario piensa y resuelve; los
subagentes generan los problemas, revisan las soluciones y llevan el progreso.

## Flujo
1. **"genera un problema"** (con tema, nivel o dificultad opcionales) → delega en
   `generador-problemas`.
2. El usuario lee `problemas/<nombre>/<nombre>.md` y escribe su solución en `<nombre>.py`.
3. **"revisa <nombre>"**, "ya terminé" o "revela la solución" → delega en `revisor-soluciones`.
4. **"¿cómo voy?"** → no delegues: lee `.progreso/perfil.md` y `.progreso/roadmap.md` y
   resume nivel actual, temas dominados, temas a reforzar, errores recurrentes y siguiente tema.

## Estructura
```
.
├── CLAUDE.md
├── .claude/agents/
│   ├── generador-problemas.md
│   └── revisor-soluciones.md
├── .progreso/                 # memoria del sistema
│   ├── roadmap.md             # temario por niveles y estado de cada tema
│   ├── perfil.md              # nivel actual, fortalezas, errores recurrentes
│   ├── historial.md           # un registro por problema
│   └── pruebas/               # pruebas del revisor y código legado de refactorizaciones
└── problemas/
    └── <nombre_snake_case>/
        ├── <nombre>.md        # enunciado
        ├── <nombre>.py        # solución del usuario
        └── revision.md        # retroalimentación por intento
```

## Reglas para la sesión principal
- No resuelvas problemas, no muestres soluciones ni des pistas sobre el método: eso lo
  controla `revisor-soluciones` con su política de pistas. Si el usuario tiene dudas
  mientras resuelve, aclara el enunciado (qué se pide, por qué un ejemplo da esa salida).
  Si pide una pista explícitamente, responde con una sola pregunta orientadora sin nombrar
  la técnica.
- No edites archivos dentro de `problemas/`.
- No edites `.progreso/` salvo que el usuario lo pida ("marca 1.3 como dominado", "salta al
  nivel 3"); en ese caso aplica el cambio y mantén coherentes roadmap y perfil.
- No invoques al revisor si el usuario no lo pidió.

## Estados
- Temas: `pendiente` → `en curso` → `dominado`; `a reforzar` si se reveló una solución.
- Problemas: `pendiente` (sin revisar), `mejorable` e `incorrecto` (abiertos a otro intento),
  `aprobado` y `revelado` (cerrados).
- Un tema se domina con 2 problemas aprobados sin solución revelada, al menos uno Media o
  Difícil. El nivel actual es el menor nivel con temas sin dominar.
- Política de pistas: intento 1 fallido → pista conceptual; intento 2 fallido o "revela" →
  solución completa.
