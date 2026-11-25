# Plan de implementación: skill Archifact

**Rama:** `001-archifact-skill` · **Fecha:** 2026-11-25 · **Especificación:** [`SPEC.md`](SPEC.md)

Este documento dice **cómo** se construye lo que pide [`SPEC.md`](SPEC.md).

## Índice
1. [Resumen](#1-resumen)
2. [Contexto técnico](#2-contexto-técnico)
3. [Comprobación de la constitución](#3-comprobación-de-la-constitución)
4. [Diseño de la skill](#4-diseño-de-la-skill)
5. [Estructura del proyecto](#5-estructura-del-proyecto)
6. [Seguimiento de la complejidad](#6-seguimiento-de-la-complejidad)
7. [Mantenimiento y flujo de trabajo](#7-mantenimiento-y-flujo-de-trabajo)

---

## 1. Resumen

Archifact es una skill que sigue el estándar abierto [Agent Skills](https://agentskills.io): un fichero `SKILL.md` y ficheros de apoyo en `references/` y `assets/`.
`SKILL.md` contiene el flujo de trabajo. El conocimiento está en fichas Markdown que la skill lee solo cuando las necesita.
Dos herramientas en Python validan las fichas y detectan las caducadas. La calidad se mide con casos de prueba (evals).

---

## 2. Contexto técnico

| Campo | Valor |
|---|---|
| **Tipo de proyecto** | Skill de Claude (estándar Agent Skills) con herramientas de mantenimiento |
| **Lenguaje de la skill** | Markdown con frontmatter YAML |
| **Lenguaje de las herramientas** | Python 3.12 |
| **Dependencias** | `PyYAML` (ejecución); `pytest` y `ruff` (desarrollo) |
| **Almacenamiento** | Ficheros en el repositorio; sin base de datos |
| **Pruebas** | Evals en el formato de `claude plugin eval`, ejecutados con la skill `skill-creator`; `pytest` para las herramientas |
| **Plataforma** | Claude Code y claude.ai |
| **Rendimiento** | ≤ 10 ficheros de `references/` por ejecución; tokens ≤ +15 % entre versiones |
| **Restricciones** | Límites de líneas de la [constitución §7](../../.specify/memory/CONSTITUTION.md#7-límites-medibles) |
| **Alcance** | 20 fichas de arquitectura, 8 de stack, 7 de tecnología y ≥ 25 casos de prueba |

---

## 3. Comprobación de la constitución

| Principio | Cómo lo cumple este plan | Estado |
|---|---|---|
| I. Restricciones mandan | Filtro duro y regla de arquitectura impuesta (§4.2, pasos 1 y 6) | ✅ |
| II. Lo más simple | Desempate por complejidad (§4.2, paso 5) | ✅ |
| III. Sin suposiciones ocultas | Sección "Supuestos" en el informe ([contrato](contracts/REPORT.md)) | ✅ |
| IV. Trade-offs | Secciones "Puntuaciones" y "Alternativas" en el informe | ✅ |
| V. Junior | Sección "Términos usados" en el informe; grader común | ✅ |
| VI. Conocimiento fechado | `last_reviewed` y `sources` obligatorios; `check_freshness.py` | ✅ |
| VII. Evolución | Sección "Evolución" en el informe; campo `evolves_to` | ✅ |
| VIII. Primero la especificación | Este plan sale de `SPEC.md` | ✅ |
| IX. Primero los evals | En `TASKS.md`, los casos de cada historia van antes que su implementación | ✅ |
| X. Lenguaje explícito | Reglas de redacción y graders sin palabras vagas | ✅ |
| XI. Optimización medible | Lectura bajo demanda (§4.1) y límites de líneas | ✅ |
| XII. Una sola fuente | Formatos en `contracts/`, entidades en `DATA-MODEL.md` | ✅ |
| XIII. IA con control humano | Checkpoints 🛑 en `TASKS.md` y orden de lectura fijo en `AGENTS.md` | ✅ |
| XIV. Todo cambio por PR | Una rama y una PR por tarea; integración continua desde T015 | ✅ |

---

## 4. Diseño de la skill

### 4.1 Flujo

| Paso | Acción | Fichero que lee | Resultado |
|---|---|---|---|
| 1 | Entrevistar | `references/workflow/1-INTERVIEW.md` | Respuestas o supuestos |
| 2 | Crear el perfil | (el mismo) | [Perfil del proyecto](DATA-MODEL.md#3-perfil-del-proyecto) |
| 3 | Aplicar filtros y puntuar | `references/workflow/2-DECISION.md` | Ranking por capa |
| 4 | Leer las fichas ganadoras | `references/architectures/<capa>/<ID>.md` (1–3 fichas) | Detalle de la arquitectura |
| 5 | Adaptar al stack | `references/stacks/<ID>.md` (1) y `references/technologies/<ID>.md` (0–2) | Carpetas, librerías y herramientas |
| 6 | Escribir el informe | `references/workflow/3-REPORT.md` | [Informe](contracts/REPORT.md) |

**Total máximo de ficheros leídos:** 3 + 3 + 1 + 2 + 1 (`_INDEX.md` de stacks) = **10**.

### 4.2 Algoritmo de decisión

Se aplica a cada capa: despliegue, código y frontend (esta última solo si D01 incluye web).

1. **Filtro duro.** Descarta toda arquitectura que incumpla una restricción.
2. **Encaje.** Para cada driver, lee en la matriz el encaje (0–3) de la arquitectura con el valor del driver.
3. **Peso.** Cada driver pesa 1. Los críticos pesan 2. Los que el usuario marque como prioritarios pesan 3.
4. **Puntuación.** `puntuación = Σ (peso × encaje)` sobre los 14 drivers.
5. **Desempate.** Si la diferencia entre las dos primeras es ≤ 10 % de la mayor, gana la de menor complejidad.
6. **Arquitectura impuesta.** Si el usuario impone una, se usa. La ganadora por puntuación va a "Alternativas" y el coste de la impuesta va a "Riesgos y avisos".

**Ejemplo (capa de despliegue, 3 drivers para abreviar)**

| Driver (valor) | Peso | Monolito modular | Microservicios |
|---|---|---|---|
| D03 equipo (1–3) | 2 | 3 → 6 | 0 → 0 |
| D05 escala (< 100) | 2 | 3 → 6 | 1 → 2 |
| D06 plazo (< 3 meses) | 2 | 3 → 6 | 0 → 0 |
| **Total** | | **18** | **2** |

Gana el monolito modular.

### 4.3 Componentes

| Componente | Responsabilidad | Formato |
|---|---|---|
| `SKILL.md` | Flujo y mapa de referencias | [contrato](contracts/SKILL-MD.md) |
| `references/workflow/` | Entrevista, decisión e informe | [data-model](DATA-MODEL.md) y [contrato del informe](contracts/REPORT.md) |
| `references/architectures/` | 20 fichas | [contrato](contracts/ARCHITECTURE-CARD.md) |
| `references/stacks/` | 8 fichas | [contrato](contracts/STACK-CARD.md) |
| `references/technologies/` | 7 fichas | [contrato](contracts/TECHNOLOGY-CARD.md) |
| `assets/` | Plantillas de ADR y C4 | Markdown |
| `evals/` | Casos de prueba | [contrato](contracts/EVAL-CASE.md) |
| `tools/validate_references.py` | Aplica las reglas de validación V-01 a V-11 | Python |
| `tools/check_freshness.py` | Lista las fichas caducadas | Python |

---

## 5. Estructura del proyecto

### 5.1 Documentación (estándar Spec Kit)

```text
.specify/memory/CONSTITUTION.md      Reglas no negociables
specs/001-archifact-skill/
├── SPEC.md                          Qué y por qué
├── PLAN.md                          Cómo (este fichero)
├── RESEARCH.md                      Decisiones e investigación
├── DATA-MODEL.md                    Entidades y reglas de validación
├── contracts/                       Formatos exactos de cada fichero
│   ├── SKILL-MD.md
│   ├── REPORT.md
│   ├── ARCHITECTURE-CARD.md
│   ├── STACK-CARD.md
│   ├── TECHNOLOGY-CARD.md
│   └── EVAL-CASE.md
├── QUICKSTART.md                    Cómo probar la funcionalidad
├── TASKS.md                         Tareas en orden
└── checklists/REQUIREMENTS.md       Calidad de la especificación
```

### 5.2 Código y contenido (raíz del repositorio)

```text
Archifact/
├── README.md                    Entrada para personas
├── AGENTS.md                    Entrada para agentes de IA (estándar agents.md)
├── CLAUDE.md                    Importa AGENTS.md
├── CONTRIBUTING.md              Recetas de mantenimiento
├── CHANGELOG.md                 Keep a Changelog
├── CODE_OF_CONDUCT.md           Contributor Covenant
├── SECURITY.md                  Cómo reportar problemas
├── LICENSE                      MIT
├── pyproject.toml               Configuración de ruff y pytest
├── docs/GLOSSARY.md
├── skills/
│   ├── archifact/
│   │   ├── SKILL.md
│   │   ├── references/
│   │   │   ├── workflow/        1-INTERVIEW.md, 2-DECISION.md, 3-REPORT.md
│   │   │   ├── architectures/   _INDEX.md, _TEMPLATE.md, deployment/, code/, frontend/
│   │   │   ├── stacks/          _INDEX.md, _TEMPLATE.md, <ID>.md
│   │   │   └── technologies/    _INDEX.md, _TEMPLATE.md, <ID>.md
│   │   ├── assets/              ADR-TEMPLATE.md, C4-MERMAID-TEMPLATE.md
│   │   └── evals/<caso>/        prompt.md, case.yaml, graders/
│   └── archifact-workspace/     Resultados de los evals (fuera de git)
├── tests/trigger-queries.json   Consultas de activación
├── tools/
│   ├── requirements.txt
│   ├── validate_references.py
│   ├── check_freshness.py
│   └── tests/                   fixtures/, test_*.py
├── .github/
│   ├── workflows/               validate.yml, freshness.yml
│   ├── ISSUE_TEMPLATE/          NEW-STACK.md, KNOWLEDGE-UPDATE.md, WRONG-RECOMMENDATION.md
│   └── PULL_REQUEST_TEMPLATE.md
└── .claude-plugin/              plugin.json, marketplace.json
```

**Sin `.gitignore`:** el repositorio no incluye `.gitignore` ([`RESEARCH.md` R-13](RESEARCH.md#r-13--sin-gitignore-en-el-repositorio)). Cada copia local excluye los ficheros generados en `.git/info/exclude` ([`QUICKSTART.md` §2](QUICKSTART.md#2-preparar-el-entorno-tras-t008)).

**Configuración de `pyproject.toml`:** `requires-python = ">=3.12"`; ruff con longitud de línea 100, reglas `E`, `F`, `I`, `B`, `UP` y `C90`, y complejidad máxima 8; pytest con `testpaths = ["tools/tests"]`.

---

## 6. Seguimiento de la complejidad

No hay excepciones a la constitución.

| Excepción | Por qué hace falta | Alternativa más simple descartada |
|---|---|---|
| — | — | — |

---

## 7. Mantenimiento y flujo de trabajo

| Tema | Dónde está |
|---|---|
| Flujo por ramas, pull requests y merge | [`CONTRIBUTING.md` §4–§6](../../CONTRIBUTING.md#4-flujo-de-trabajo-por-ramas) |
| Recetas: añadir un stack o una arquitectura, corregir una recomendación, actualizar fichas | [`CONTRIBUTING.md` §9](../../CONTRIBUTING.md#9-recetas-de-mantenimiento) |
| Límites de antigüedad de las fichas | [`DATA-MODEL.md` §4](DATA-MODEL.md#4-fichas) |
| Versionado | [`CONTRIBUTING.md` §8](../../CONTRIBUTING.md#8-versionado-y-changelog) |

Todos los evals se ejecutan en cada versión MENOR o MAYOR.

### 7.1 Especificaciones futuras
| Especificación | Contenido |
|---|---|
| `002-archifact-mcp` | Servidor MCP con un motor de decisión determinista |
| `003-mobile` | Fichas de móvil |
| `004-data-ai` | Fichas de datos e IA |
| `005-more-stacks` | .NET, Go, Rails, Laravel, Express y Flask |
| `006-repo-analysis` | Detección del stack en repositorios existentes |
