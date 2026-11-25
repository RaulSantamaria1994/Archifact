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

| Orden | Fichero | Qué contiene |
|---|---|---|
| 1 | [`AGENTS.md`](AGENTS.md) | Instrucciones para agentes de IA y mapa del repositorio |
| 2 | [`.specify/memory/constitution.md`](.specify/memory/constitution.md) | Reglas no negociables |
| 3 | [`spec.md`](specs/001-archifact-skill/spec.md) | Qué hace la skill y por qué |
| 4 | [`plan.md`](specs/001-archifact-skill/plan.md) | Cómo se construye |
| 5 | [`data-model.md`](specs/001-archifact-skill/data-model.md) | Entidades y reglas de validación |
| 6 | [`contracts/`](specs/001-archifact-skill/contracts/) | Formato exacto de cada tipo de fichero |
| 7 | [`research.md`](specs/001-archifact-skill/research.md) | Decisiones tomadas y su motivo |
| 8 | [`tasks.md`](specs/001-archifact-skill/tasks.md) | Tareas en orden |
| 9 | [`quickstart.md`](specs/001-archifact-skill/quickstart.md) | Cómo probarla |
| — | [`docs/glossary.md`](docs/glossary.md) | Definiciones de términos |

## Contribuir

1. Lee `AGENTS.md` y la constitución.
2. Elige la primera tarea sin marcar de `tasks.md`.
3. Sigue el protocolo de `AGENTS.md`.

## Licencia

MIT (el fichero `LICENSE` se crea en la tarea T001).
