# Archifact

A Claude skill that recommends the **software architecture** for a project and adapts it to its **stack** (React, Next.js, Angular, Vue, Django, FastAPI, Spring Boot, NestJS).
You describe your project and get the architecture for each layer, the folder structure, the suggested technologies and when to evolve. The technologies you impose are always respected.

## Status

🟡 **In specification.** There is no code yet. The tasks are in [`TASKS.md`](specs/001-archifact-skill/TASKS.md).

## Documentation

The project follows open standards for AI-assisted development:
- [Spec-Driven Development](https://github.com/github/spec-kit) for the specification, the plan and the tasks.
- [AGENTS.md](https://agents.md) for the instructions to AI agents.
- [Agent Skills](https://agentskills.io) for the structure of the skill.

| File | Contents |
|---|---|
| [`AGENTS.md`](AGENTS.md) | Instructions for AI agents: reading order and protocol |
| [`CONTRIBUTING.md`](CONTRIBUTING.md) | Branch workflow, pull requests and maintenance recipes |
| [`.specify/memory/CONSTITUTION.md`](.specify/memory/CONSTITUTION.md) | Non-negotiable rules |
| [`SPEC.md`](specs/001-archifact-skill/SPEC.md) | What the skill does and why |
| [`PLAN.md`](specs/001-archifact-skill/PLAN.md) | How it is built |
| [`DATA-MODEL.md`](specs/001-archifact-skill/DATA-MODEL.md) | Entities and validation rules |
| [`contracts/`](specs/001-archifact-skill/contracts/) | Exact format of each file type |
| [`RESEARCH.md`](specs/001-archifact-skill/RESEARCH.md) | Decisions taken and their reasons |
| [`TASKS.md`](specs/001-archifact-skill/TASKS.md) | Tasks in order |
| [`QUICKSTART.md`](specs/001-archifact-skill/QUICKSTART.md) | How to test it |
| [`docs/GLOSSARY.md`](docs/GLOSSARY.md) | Definitions of terms |

## Workflow

Every change goes in **a new branch**, enters `main` through a **pull request** and is merged by **a person** after checking it.
The full procedure is in [`CONTRIBUTING.md`](CONTRIBUTING.md).

## Contributing

| If you are… | Start with |
|---|---|
| An AI agent | [`AGENTS.md`](AGENTS.md) §1: mandatory reading order |
| A person | This README → [constitution](.specify/memory/CONSTITUTION.md) → [`SPEC.md`](specs/001-archifact-skill/SPEC.md) → [`CONTRIBUTING.md`](CONTRIBUTING.md) |

## License

MIT. See [`LICENSE`](LICENSE).
