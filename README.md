# Archifact

Skill de Claude que recomienda la **arquitectura de software** de un proyecto y la adapta a su **stack** (React, Next.js, Angular, Vue, Django, FastAPI, Spring Boot, NestJS).
Describes tu proyecto y recibes la arquitectura de cada capa, la estructura de carpetas, las tecnologías sugeridas y cuándo evolucionar. Las tecnologías que tú impongas se respetan siempre.

## Estado

🟡 **En especificación.** Todavía no hay código. Las tareas están en [`tasks.md`](specs/001-archifact-skill/tasks.md).

## Documentación

El proyecto sigue estándares abiertos de desarrollo con IA:
- [Spec-Driven Development](https://github.com/github/spec-kit) para la especificación, el plan y las tareas.
- [AGENTS.md](https://agents.md) para las instrucciones a agentes de IA.
- [Agent Skills](https://agentskills.io) para la estructura de la skill.

| Fichero | Qué contiene |
|---|---|
| [`AGENTS.md`](AGENTS.md) | Instrucciones para agentes de IA: orden de lectura y protocolo |
| [`CONTRIBUTING.md`](CONTRIBUTING.md) | Flujo de ramas, pull requests y recetas de mantenimiento |
| [`.specify/memory/constitution.md`](.specify/memory/constitution.md) | Reglas no negociables |
| [`spec.md`](specs/001-archifact-skill/spec.md) | Qué hace la skill y por qué |
| [`plan.md`](specs/001-archifact-skill/plan.md) | Cómo se construye |
| [`data-model.md`](specs/001-archifact-skill/data-model.md) | Entidades y reglas de validación |
| [`contracts/`](specs/001-archifact-skill/contracts/) | Formato exacto de cada tipo de fichero |
| [`research.md`](specs/001-archifact-skill/research.md) | Decisiones tomadas y su motivo |
| [`tasks.md`](specs/001-archifact-skill/tasks.md) | Tareas en orden |
| [`quickstart.md`](specs/001-archifact-skill/quickstart.md) | Cómo probarla |
| [`docs/glossary.md`](docs/glossary.md) | Definiciones de términos |

## Flujo de trabajo

Todo cambio va en **una rama nueva**, entra en `main` mediante una **pull request** y la mergea **una persona** tras comprobarla.
El procedimiento completo está en [`CONTRIBUTING.md`](CONTRIBUTING.md).

## Contribuir

| Si eres… | Empieza por |
|---|---|
| Un agente de IA | [`AGENTS.md`](AGENTS.md) §1: orden de lectura obligatorio |
| Una persona | Este README → [constitución](.specify/memory/constitution.md) → [`spec.md`](specs/001-archifact-skill/spec.md) → [`CONTRIBUTING.md`](CONTRIBUTING.md) |

## Licencia

MIT (el fichero `LICENSE` se crea en la tarea T002).
