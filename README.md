# Archifact

Skill de Claude que recomienda la **arquitectura de software** de un proyecto y la adapta a su **stack** (React, Next.js, Angular, Vue, Django, FastAPI, Spring Boot, NestJS).
Describes tu proyecto y recibes la arquitectura de cada capa, la estructura de carpetas, las tecnologías sugeridas y cuándo evolucionar. Las tecnologías que tú impongas se respetan siempre.

## Estado

🟡 **En especificación.** Todavía no hay código. Las tareas están en [`TASKS.md`](specs/001-archifact-skill/TASKS.md).

## Documentación

El proyecto sigue estándares abiertos de desarrollo con IA:
- [Spec-Driven Development](https://github.com/github/spec-kit) para la especificación, el plan y las tareas.
- [AGENTS.md](https://agents.md) para las instrucciones a agentes de IA.
- [Agent Skills](https://agentskills.io) para la estructura de la skill.

| Fichero | Qué contiene |
|---|---|
| [`AGENTS.md`](AGENTS.md) | Instrucciones para agentes de IA: orden de lectura y protocolo |
| [`CONTRIBUTING.md`](CONTRIBUTING.md) | Flujo de ramas, pull requests y recetas de mantenimiento |
| [`.specify/memory/CONSTITUTION.md`](.specify/memory/CONSTITUTION.md) | Reglas no negociables |
| [`SPEC.md`](specs/001-archifact-skill/SPEC.md) | Qué hace la skill y por qué |
| [`PLAN.md`](specs/001-archifact-skill/PLAN.md) | Cómo se construye |
| [`DATA-MODEL.md`](specs/001-archifact-skill/DATA-MODEL.md) | Entidades y reglas de validación |
| [`contracts/`](specs/001-archifact-skill/contracts/) | Formato exacto de cada tipo de fichero |
| [`RESEARCH.md`](specs/001-archifact-skill/RESEARCH.md) | Decisiones tomadas y su motivo |
| [`TASKS.md`](specs/001-archifact-skill/TASKS.md) | Tareas en orden |
| [`QUICKSTART.md`](specs/001-archifact-skill/QUICKSTART.md) | Cómo probarla |
| [`docs/GLOSSARY.md`](docs/GLOSSARY.md) | Definiciones de términos |

## Flujo de trabajo

Todo cambio va en **una rama nueva**, entra en `main` mediante una **pull request** y la mergea **una persona** tras comprobarla.
El procedimiento completo está en [`CONTRIBUTING.md`](CONTRIBUTING.md).

## Contribuir

| Si eres… | Empieza por |
|---|---|
| Un agente de IA | [`AGENTS.md`](AGENTS.md) §1: orden de lectura obligatorio |
| Una persona | Este README → [constitución](.specify/memory/CONSTITUTION.md) → [`SPEC.md`](specs/001-archifact-skill/SPEC.md) → [`CONTRIBUTING.md`](CONTRIBUTING.md) |

## Licencia

MIT (el fichero `LICENSE` se crea en la tarea T002).
