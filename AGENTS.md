# AGENTS.md

Instrucciones para agentes de IA (estándar [agents.md](https://agents.md)). Sigue este fichero **siempre igual**, tengas el contexto que tengas.
Proyecto: Archifact, una skill que recomienda arquitecturas de software. Se desarrolla con Spec-Driven Development ([Spec Kit](https://github.com/github/spec-kit)).

## 1. Orden de lectura al empezar cada sesión

Lee estos ficheros **en este orden**, completos, al inicio de cada sesión. También si la conversación se ha resumido o si crees recordarlos.

| # | Fichero | Para qué |
|---|---|---|
| 1 | `AGENTS.md` | Este protocolo |
| 2 | `.specify/memory/CONSTITUTION.md` | Reglas no negociables |
| 3 | `CONTRIBUTING.md` | Flujo de ramas, commits y pull requests |
| 4 | `specs/001-archifact-skill/TASKS.md` | Estado del trabajo y siguiente tarea |

**Fuente de verdad del estado:** la rama `main` de GitHub y las pull requests abiertas. **NO DEBES** fiarte de la memoria de la conversación ni de un resumen.

## 2. Qué hacer ahora (sigue el primer caso que se cumpla)

1. **Hay ambigüedad, contradicción o falta información** → para y pregunta a la persona.
2. **Hay una PR tuya abierta** → lee sus comentarios, aplica los cambios en esa misma rama y espera el merge. No empieces otra tarea.
3. **La persona pide algo que no está en `TASKS.md`** → clasifícalo con `CONTRIBUTING.md` §7 y sigue ese camino.
4. **En cualquier otro caso** → actualiza `main` y toma la primera tarea `[ ]` de `TASKS.md`, de arriba abajo, cuyas fases previas estén completas.

## 3. Qué leer para cada tarea

Después del paso 1, lee **solo** lo que necesite la tarea:

| La tarea… | Lee además |
|---|---|
| Cita un contrato (`contracts/…`) | Ese contrato |
| Cita una sección (`PLAN.md §4.2`, `DATA-MODEL.md §1`…) | Esa sección |
| Crea o cambia una ficha | Su contrato, su plantilla `_TEMPLATE.md` y la ficha piloto del mismo tipo |
| Crea casos de prueba | `contracts/EVAL-CASE.md` y los escenarios de `SPEC.md` |
| Cambia código Python | La constitución §6 y los tests existentes |
| Cambia la especificación | `SPEC.md`, `PLAN.md` y `checklists/REQUIREMENTS.md` |
| Usa un término que no conoces | `docs/GLOSSARY.md` |

`RESEARCH.md` solo se lee si la tarea pregunta por el motivo de una decisión.

## 4. Flujo de cada tarea

El detalle, con comandos, está en `CONTRIBUTING.md` §4.

1. Actualiza `main` y crea la rama `<tipo>/<id>-<descripcion>`.
2. Modifica **solo** los ficheros que nombra la tarea.
3. Marca la tarea `[X]` en `TASKS.md` y añade su línea al `CHANGELOG.md`.
4. Ejecuta las comprobaciones locales (§5).
5. Haz el commit `<tipo>(<id>): <descripción>` y sube la rama.
6. Abre la PR hacia `main` con la plantilla. En tareas 🛑, explica qué debe aprobar la persona.
7. Para. Espera la revisión y el merge de la persona.

## 5. Comandos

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

Ejecuta solo los que ya existan.

## 6. Prohibido

- Hacer commits o push directamente en `main`.
- Hacer merge o aprobar una pull request.
- Trabajar en más de una tarea a la vez.
- Modificar ficheros que la tarea no nombra.
- Usar `git add .` o `git add -A`, o añadir un `.gitignore`. Haz `git add` solo de los ficheros de la tarea.
- Escribir versiones o librerías de memoria: consulta la documentación oficial.
- Saltarte un checkpoint 🛑.
- Crear un fichero `.md` con el nombre en minúsculas, salvo las excepciones de la constitución §5.1.
