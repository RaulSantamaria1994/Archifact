# Contrato: caso de prueba (eval)

**Ruta:** `skills/archifact/evals/<id>/` · **Formato:** el que leen `claude plugin eval` y `skill-creator`.
El `<id>` es el del escenario de aceptación de [`SPEC.md`](../SPEC.md).

## Estructura

```text
evals/<id>/
├── prompt.md        Configuración y prompt del usuario
├── case.yaml        Nombre y resultado esperado
└── graders/         Una afirmación comprobable por fichero
    ├── 01-<descripcion>.md     Específicos del caso: 01–89
    └── 90-<descripcion>.md     Comunes: 90–93
```

> **Excepción de nombres:** estos ficheros van en minúsculas, aunque sean `.md`. Su nombre lo fija `claude plugin eval` ([constitución §5.1](../../../.specify/memory/CONSTITUTION.md#51-nombres)).

## `prompt.md`

El bloque de configuración se copia tal cual. Después va el prompt, escrito como lo escribiría un usuario real: entre 2 y 6 frases con datos concretos.

```markdown
---
tags: [archifact]
max_turns: 20
timeout_seconds: 600
allowed_tools: [Read, Glob, Grep, Skill, Write]
---

Voy a montar una tienda online para la ferretería de mi familia. Somos dos
programadores, sabemos Django y algo de React. Unos 300 productos, pocas
visitas al principio. Queremos lanzar en 3 meses. ¿Cómo lo estructuro?
```

**Regla:** no escribas texto libre dentro del bloque de configuración.

## `case.yaml`

```yaml
schema_version: "1.1"
name: small-shop-django-react
expected_outcome: |
  Recomienda un monolito (por capas o modular) con Django y React. No recomienda
  microservicios, CQRS ni event sourcing. Incluye la estructura de carpetas con
  apps de Django y la de React. Indica al menos una señal medible para evolucionar.
```

| Campo | Regla |
|---|---|
| `schema_version` | Exactamente `"1.1"`, con comillas |
| `name` | Igual al nombre de la carpeta (V-09) |
| `expected_outcome` | Amplía la columna "Entonces" del escenario de `SPEC.md` |

## Graders

Cada fichero contiene una sola afirmación comprobable:

```markdown
---
type: llm
focus: trace
weight: 1
---

Recomienda un monolito (por capas o modular) como arquitectura de despliegue.
```

**Graders específicos (01–89):** de 2 a 6 por caso. Salen de la columna "Entonces" del escenario.

**Graders comunes (90–93):** van en todos los casos que entregan informe, es decir, en todos menos `vague-description-asks-questions`.

| Fichero | Afirmación |
|---|---|
| `90-report-sections.md` | El informe contiene las secciones 1 a 14 del contrato del informe, en orden. |
| `91-terms-defined.md` | Cada término técnico del informe aparece definido en "Términos usados". |
| `92-report-length.md` | El informe tiene 300 líneas o menos. |
| `93-max-ten-references.md` | La ejecución lee como máximo 10 ficheros de `references/`. |

**Regla:** ningún grader usa palabras vagas ([constitución §4](../../../.specify/memory/CONSTITUTION.md#4-reglas-de-redacción)).
