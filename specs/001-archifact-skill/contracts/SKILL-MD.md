# Contrato: `SKILL.md`

**Ruta:** `skills/archifact/SKILL.md` · **Máximo:** 250 líneas · **Estándar:** [Agent Skills](https://agentskills.io)

## Frontmatter

```yaml
---
name: archifact
description: >
  Recomienda la arquitectura de software adecuada para un proyecto y la adapta al
  framework o lenguaje elegido (React, Next.js, Angular, Vue, Django, FastAPI,
  Spring Boot, NestJS). Devuelve la estructura de carpetas, las tecnologías
  sugeridas, los trade-offs y cuándo evolucionar, respetando las tecnologías que
  imponga el usuario. Úsala siempre que alguien describa un proyecto o app que va a
  construir y pregunte cómo estructurarlo, qué arquitectura o patrón usar
  (monolito, microservicios, hexagonal, clean, DDD, CQRS, MVVM, feature-sliced),
  qué stack elegir o cómo organizar las carpetas, aunque no diga "arquitectura".
---
```

| Campo | Obligatorio | Regla |
|---|---|---|
| `name` | Sí | Exactamente `archifact` |
| `description` | Sí | Dice qué hace y cuándo usarla. Se optimiza en la tarea T055. |

## Cuerpo

Las secciones van en este orden y con estos títulos exactos:

| # | Título | Contenido |
|---|---|---|
| 1 | `## Propósito` | 3 frases como máximo |
| 2 | `## Principios` | Los principios I–VII de la constitución, con una frase de motivo cada uno |
| 3 | `## Flujo` | Los 6 pasos de [`PLAN.md` §4.1](../PLAN.md#41-flujo), cada uno con la ruta exacta del fichero que hay que leer |
| 4 | `## Casos especiales` | Stack sin ficha, fuera de alcance, restricciones incompatibles y fichas caducadas |
| 5 | `## Mapa de referencias` | Tabla: carpeta de `references/` y cuándo se lee |

## Reglas
1. `SKILL.md` no contiene conocimiento de arquitecturas ni de stacks; solo enruta.
2. Cada ruta que menciona existe en el repositorio.
3. La skill nunca lee más de 10 ficheros de `references/` en una ejecución.
