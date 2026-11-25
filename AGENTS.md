# AGENTS.md

Instrucciones para agentes de IA que trabajen en este repositorio (estándar [agents.md](https://agents.md)).

## Proyecto
Archifact es una skill de Claude que recomienda la arquitectura de software de un proyecto y la adapta a su stack.
El repositorio sigue **Spec-Driven Development** con la estructura de [GitHub Spec Kit](https://github.com/github/spec-kit).

## Dónde está cada cosa

| Necesitas | Lee |
|---|---|
| Las reglas obligatorias | `.specify/memory/constitution.md` |
| Qué se construye y por qué | `specs/001-archifact-skill/spec.md` |
| Cómo se construye | `specs/001-archifact-skill/plan.md` |
| Entidades y reglas de validación | `specs/001-archifact-skill/data-model.md` |
| El formato exacto de un fichero | `specs/001-archifact-skill/contracts/` |
| Decisiones y su motivo | `specs/001-archifact-skill/research.md` |
| Qué tarea toca | `specs/001-archifact-skill/tasks.md` |
| Cómo probar | `specs/001-archifact-skill/quickstart.md` |
| Qué significa un término | `docs/glossary.md` |

## Protocolo por tarea
1. Lee la constitución y la tarea en `tasks.md`.
2. Comprueba que las tareas anteriores están marcadas `[X]`.
3. Lee el contrato o la sección que cita la tarea.
4. Modifica **solo** los ficheros que nombra la tarea.
5. Si algo es ambiguo o falta información, **para y pregunta**. No supongas.
6. Cumple la definición de hecho (constitución §8.3).
7. En una tarea con 🛑, para hasta que una persona escriba "aprobado".

## Comandos

```bash
pip install -r tools/requirements.txt
```

```bash
python tools/validate_references.py
```

```bash
ruff check . && ruff format --check .
```

```bash
pytest
```

```bash
python tools/check_freshness.py
```

## Reglas clave (resumen; manda la constitución)
- Frases de 25 palabras como máximo, en imperativo y con números concretos.
- Prohibido: "quizás", "podría", "etc.", "algunos", "normalmente".
- Contenido en español; código y nombres de ficheros en inglés kebab-case.
- Cada dato en un único fichero; los demás enlazan.
- Python 3.12: funciones de 30 líneas como máximo, con type hints y docstring en español.
- Respeta los límites de líneas de la constitución §7.
- No escribas versiones ni librerías de memoria: consulta la documentación oficial.

## Commits y pull requests
- Un commit por tarea: `T0NN: <descripción en imperativo>`.
- Una pull request por cada checkpoint de fase.
- Cada tarea añade su línea en `CHANGELOG.md`, sección `[Unreleased]`.
