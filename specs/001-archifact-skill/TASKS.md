# Tareas: skill Archifact

**Entrada:** [`SPEC.md`](SPEC.md), [`PLAN.md`](PLAN.md), [`DATA-MODEL.md`](DATA-MODEL.md), [`contracts/`](contracts/), [`RESEARCH.md`](RESEARCH.md)

## Índice
- [Cómo leer este fichero](#cómo-leer-este-fichero)
- [Fase 1 · Preparación](#fase-1--preparación)
- [Fase 2 · Base](#fase-2--base-bloquea-todas-las-historias)
- [Fase 3 · Historia 1 (MVP)](#fase-3--historia-1-recomendación-adaptada-al-stack-p1--mvp)
- [Fase 4 · Historia 2](#fase-4--historia-2-respeto-de-las-restricciones-p2)
- [Fase 5 · Historia 3](#fase-5--historia-3-entrevista-cuando-faltan-datos-p2)
- [Fase 6 · Historia 4](#fase-6--historia-4-sugerencia-de-stack-y-tecnologías-p3)
- [Fase 7 · Historia 5](#fase-7--historia-5-mantenimiento-del-conocimiento-p3)
- [Fase 8 · Cierre y publicación](#fase-8--cierre-y-publicación)
- [Dependencias](#dependencias)

## Cómo leer este fichero

- **Formato:** `- [ ] T000 [P] [USn] Descripción con la ruta exacta`
  - `[P]`: se puede hacer a la vez que otras `[P]` de la misma fase, en ramas distintas. Un mismo agente hace una sola tarea a la vez.
  - `[USn]`: historia de usuario de `SPEC.md` a la que pertenece.
  - 🛑: checkpoint. La IA presenta el resultado en la PR y no sigue hasta que la persona lo apruebe.
  - **(persona):** la hace una persona, no la IA.
- **Cada tarea es un cambio:** una rama, una PR y un merge ([`CONTRIBUTING.md` §4](../../CONTRIBUTING.md#4-flujo-de-trabajo-por-ramas)).
- **Una tarea está hecha** cuando su PR está mergeada ([constitución §8.3](../../.specify/memory/CONSTITUTION.md#83-definición-de-hecho-todas-las-tareas)).
- **Si algo es ambiguo:** para y pregunta.
- **Rutas:** las que empiezan por `references/` cuelgan de `skills/archifact/`.

---

## Fase 1 · Preparación

- [X] T001 🛑 (persona) Configurar GitHub: opciones de merge y protección de `main` ([`CONTRIBUTING.md` §2](../../CONTRIBUTING.md#2-configuración-inicial-de-github-una-sola-vez)), salvo la regla de status checks
- [X] T002 [P] Crear `LICENSE` con el texto MIT, el año 2026 y el titular del repositorio
- [X] T003 [P] Crear `CHANGELOG.md` en formato Keep a Changelog, con la sección `[Unreleased]`
- [ ] T004 Traducir todo el repositorio al inglés ([`RESEARCH.md` R-10](RESEARCH.md#r-10--idioma)). Bloquea T005–T060: ninguna otra tarea empieza hasta su merge.
  1. Traduce el contenido de todos los ficheros del repositorio. No cambies los nombres de fichero ni los identificadores (`T0NN`, `FR-0NN`, `SC-0NN`, `V-NN`, `R-NN`, `D01`–`D14`, `US1`–`US5`).
  2. Cambia las reglas de idioma a inglés: constitución §5.2 y §6 (documentación, docstrings y comentarios), `CONTRIBUTING.md` §5 (descripción del commit), campo `name` de los contratos de fichas y tarea T005 (Contributor Covenant en inglés). La skill sigue respondiendo en el idioma del usuario (FR-019).
  3. Añade a la constitución §5.2 esta excepción: los datos de prueba que comprueban FR-019 pueden estar en otro idioma. Sube la constitución a la versión 1.3.0.
  4. Cambia las secciones del CHANGELOG a las de Keep a Changelog en inglés (`Added`, `Changed`, `Fixed`…) y su enlace a la versión en inglés.
  5. Actualiza los enlaces con ancla (`#…`) a los nuevos títulos.
  6. Comprueba que `grep -rnP "[áéíóúüñÁÉÍÓÚÜÑ¿¡]" --exclude-dir=.git .` no devuelve resultados y que no hay enlaces internos rotos. Pon el resultado de las 2 comprobaciones en la descripción de la PR.
- [ ] T005 [P] Crear `CODE_OF_CONDUCT.md` con Contributor Covenant 2.1 en español
- [ ] T006 [P] Crear `SECURITY.md`: cómo reportar un problema y en qué plazo se responde (7 días)
- [ ] T007 [P] Crear `pyproject.toml` con la configuración de [`PLAN.md` §5.2](PLAN.md#52-código-y-contenido-raíz-del-repositorio)
- [ ] T008 [P] Crear `tools/requirements.txt` con `PyYAML`, `pytest` y `ruff` en sus versiones estables actuales, fijadas con `==`

**Checkpoint:** `main` está protegida y tiene los ficheros estándar.

---

## Fase 2 · Base (bloquea todas las historias)

⚠️ Ninguna historia empieza hasta terminar esta fase.

**Plantillas**
- [ ] T009 [P] Crear `references/architectures/_TEMPLATE.md` según [`contracts/ARCHITECTURE-CARD.md`](contracts/ARCHITECTURE-CARD.md), con una línea por sección que explique qué va en ella
- [ ] T010 [P] Crear `references/stacks/_TEMPLATE.md` según [`contracts/STACK-CARD.md`](contracts/STACK-CARD.md)
- [ ] T011 [P] Crear `references/technologies/_TEMPLATE.md` según [`contracts/TECHNOLOGY-CARD.md`](contracts/TECHNOLOGY-CARD.md)

**Validador e integración continua (primero los tests)**
- [ ] T012 Crear `tools/tests/fixtures/` con 1 ficha válida y 1 inválida por tipo, 1 caso de prueba válido y 1 inválido, y 1 matriz válida y 1 inválida
- [ ] T013 Escribir `tools/tests/test_validate_references.py` con al menos 1 test por regla V-01 a V-11 ([`DATA-MODEL.md` §9](DATA-MODEL.md#9-reglas-de-validación)). Comprobar que todos fallan.
- [ ] T014 Implementar `tools/validate_references.py` hasta que pasen todos los tests de T013
- [ ] T015 Crear `.github/workflows/validate.yml`: un job llamado `validate` que en cada PR hacia `main` ejecuta el validador, `ruff check`, `ruff format --check` y `pytest`
- [ ] T016 🛑 (persona) Activar en el ruleset `protect-main` la regla "Require status checks to pass" con el check `validate` ([`CONTRIBUTING.md` §2.2](../../CONTRIBUTING.md#22-protección-de-main))

**Skill**
- [ ] T017 Crear `skills/archifact/SKILL.md` según [`contracts/SKILL-MD.md`](contracts/SKILL-MD.md)
- [ ] T018 Crear `references/workflow/1-INTERVIEW.md` con la tabla de drivers ([`DATA-MODEL.md` §1](DATA-MODEL.md#1-driver)), las restricciones (§2), la plantilla del perfil (§3) y 1 ejemplo de descripción con el perfil que resulta. Sin reglas de preguntas (llegan en T040).
- [ ] T019 Crear `references/workflow/2-DECISION.md` con los pasos 1 a 5 de [`PLAN.md` §4.2](PLAN.md#42-algoritmo-de-decisión) y la matriz vacía (celdas con `?`) según [`DATA-MODEL.md` §5](DATA-MODEL.md#5-matriz-de-decisión)
- [ ] T020 Crear `references/workflow/3-REPORT.md` según [`contracts/REPORT.md`](contracts/REPORT.md), con un informe de ejemplo corto
- [ ] T021 [P] Crear `skills/archifact/assets/ADR-TEMPLATE.md` con las secciones de MADR: Contexto, Decisión, Alternativas y Consecuencias
- [ ] T022 [P] Crear `skills/archifact/assets/C4-MERMAID-TEMPLATE.md` con un diagrama de contexto y uno de contenedores, con huecos `<...>`

**Contenido base**
- [ ] T023 🛑 Crear las fichas piloto `references/architectures/deployment/MODULAR-MONOLITH.md`, `references/stacks/FASTAPI.md` y `references/technologies/DATABASES.md`, más los 3 `_INDEX.md` (tabla: `id`, nombre, descripción de una línea y enlace). Aplicar las correcciones de la persona también a las plantillas.
- [ ] T024 [P] Crear las 6 fichas restantes de `references/architectures/deployment/` ([`DATA-MODEL.md` §4.1](DATA-MODEL.md#41-lista-exacta-de-fichas)) con el mismo formato que la piloto
- [ ] T025 [P] Crear las 8 fichas de `references/architectures/code/`
- [ ] T026 [P] Crear las 5 fichas de `references/architectures/frontend/`
- [ ] T027 Añadir las 20 fichas a `references/architectures/_INDEX.md`
- [ ] T028 Rellenar la matriz de `references/workflow/2-DECISION.md`. Calcular a mano `small-shop-django-react`, `b2b-saas-multitenant` y `large-org-many-teams`, poner los cálculos en la descripción de la PR y comprobar que gana la arquitectura que espera `SPEC.md`. Si la matriz no cabe en 200 líneas, moverla a `references/workflow/2B-DECISION-MATRIX.md` y enlazarla.

**Checkpoint:** la base está lista y la integración continua está en verde.

---

## Fase 3 · Historia 1: recomendación adaptada al stack (P1) 🎯 MVP

**Objetivo:** entregar un informe completo para una descripción con todos los datos.
**Prueba independiente:** los 11 casos de la historia 1 cumplen SC-001, SC-002 y SC-003.

**Casos de prueba (primero)**
- [ ] T029 [US1] 🛑 Crear los 11 casos de la historia 1 en `skills/archifact/evals/<id>/` según [`contracts/EVAL-CASE.md`](contracts/EVAL-CASE.md). En la PR, incluir una tabla de caso, prompt resumido y `expected_outcome` para que la persona la revise.

**Implementación**
- [ ] T030 [P] [US1] Crear las 7 fichas restantes de `references/stacks/` con el mismo formato que `FASTAPI.md`
- [ ] T031 [US1] Añadir las 8 fichas a `references/stacks/_INDEX.md`
- [ ] T032 [US1] Completar en `SKILL.md` los casos especiales "stack sin ficha" (FR-011) y "fuera de alcance"

**Evaluación**
- [ ] T033 [US1] Ejecutar con `skill-creator` los 11 casos con y sin la skill (1 ejecución por caso). Guardar en `skills/archifact-workspace/iteration-1/`, con `timing.json`. Esta tarea no cambia ficheros versionados: su PR solo marca la tarea y resume los resultados.
- [ ] T034 [US1] 🛑 Calificar, generar `benchmark.json` y el visor con `generate_review.py`, y entregárselo a la persona. Esperar su `feedback.json`.
- [ ] T035 [US1] Corregir e iterar (máximo 5 iteraciones, una rama para todas) hasta cumplir SC-001, SC-002 y SC-003. Si en la quinta no se cumplen, parar e informar.

**Checkpoint:** MVP funcional. CHANGELOG → `[0.1.0]`.

---

## Fase 4 · Historia 2: respeto de las restricciones (P2)

**Prueba independiente:** los 2 casos de la historia 2 cumplen SC-004.

- [ ] T036 [US2] 🛑 Crear los 2 casos de la historia 2 en `skills/archifact/evals/`, con la tabla de revisión en la PR
- [ ] T037 [US2] Añadir a `references/workflow/2-DECISION.md` el paso 6 de [`PLAN.md` §4.2](PLAN.md#42-algoritmo-de-decisión) y la regla de restricciones incompatibles (FR-005)
- [ ] T038 [US2] Ejecutar los casos de las historias 1 y 2. Iterar hasta cumplir SC-004 sin que bajen los resultados de la historia 1.

**Checkpoint:** las historias 1 y 2 funcionan.

---

## Fase 5 · Historia 3: entrevista cuando faltan datos (P2)

**Prueba independiente:** los 2 casos de la historia 3 cumplen SC-005.

- [ ] T039 [US3] 🛑 Crear los 2 casos de la historia 3. `vague-description-asks-questions` no lleva los graders comunes.
- [ ] T040 [US3] Añadir a `references/workflow/1-INTERVIEW.md` las reglas de la entrevista: preguntar los críticos, como máximo 5 preguntas por ronda y 2 rondas, y valores por defecto declarados (FR-003, FR-004)
- [ ] T041 [US3] Ejecutar los casos de las historias 1, 2 y 3. Iterar hasta cumplir SC-005 sin regresiones.

**Checkpoint:** las historias 1 a 3 funcionan.

---

## Fase 6 · Historia 4: sugerencia de stack y tecnologías (P3)

**Prueba independiente:** el caso de la historia 4 cumple sus graders.

- [ ] T042 [US4] 🛑 Crear el caso `no-stack-suggests-stack`
- [ ] T043 [P] [US4] Crear las 6 fichas restantes de `references/technologies/` con el mismo formato que `DATABASES.md`
- [ ] T044 [US4] Añadir las 7 fichas a `references/technologies/_INDEX.md`
- [ ] T045 [US4] Añadir a `SKILL.md` la regla para proponer un stack cuando no hay ninguno (FR-012)
- [ ] T046 [US4] Ejecutar todos los casos. Iterar hasta que el caso nuevo pase sin regresiones.

**Checkpoint:** las historias 1 a 4 funcionan. CHANGELOG → `[0.2.0]`.

---

## Fase 7 · Historia 5: mantenimiento del conocimiento (P3)

**Prueba independiente:** los 3 escenarios de la historia 5 pasan. Son tests de `pytest` y una prueba manual, no evals.

- [ ] T047 [US5] Escribir `tools/tests/test_check_freshness.py` (escenario `freshness-detects-old-card` y los 3 límites de antigüedad). Comprobar que fallan.
- [ ] T048 [US5] Implementar `tools/check_freshness.py` hasta que pasen los tests de T047. Código de salida `1` si hay fichas caducadas.
- [ ] T049 [P] [US5] Añadir a `tools/tests/test_validate_references.py` el escenario `validator-reports-missing-field`, si T013 no lo cubre ya
- [ ] T050 [P] [US5] Crear `.github/workflows/freshness.yml`: el día 1 de cada mes ejecuta `check_freshness.py` y, si falla, abre un issue con la lista
- [ ] T051 [P] [US5] Crear `.github/ISSUE_TEMPLATE/NEW-STACK.md`, `KNOWLEDGE-UPDATE.md` y `WRONG-RECOMMENDATION.md` (este último pide el prompt, la respuesta recibida y la esperada)
- [ ] T052 [US5] Probar el escenario `new-stack-without-skill-changes`: en una rama temporal, añadir un stack ficticio con [`CONTRIBUTING.md` §9.1](../../CONTRIBUTING.md#91-añadir-un-stack) y comprobar SC-008. Cerrar la PR de prueba sin merge y anotar el resultado en la PR de esta tarea.

**Checkpoint:** el mantenimiento está automatizado. CHANGELOG → `[0.3.0]`.

---

## Fase 8 · Cierre y publicación

- [ ] T053 🛑 Crear 9 casos más hasta llegar a 25 (SC-009): primero 1 por cada stack y por cada arquitectura de despliegue que aún no tengan caso. Añadir antes su escenario a `SPEC.md`.
- [ ] T054 🛑 Crear `tests/trigger-queries.json` con 20 consultas: 10 que deben activar la skill y 10 casos límite que no (ejemplo: "explícame qué es CQRS")
- [ ] T055 Optimizar la `description` de `SKILL.md` con el optimizador de `skill-creator` (5 iteraciones) hasta cumplir SC-006. Poner la versión anterior y la nueva en la PR.
- [ ] T056 Ejecución final: todos los casos, 3 ejecuciones cada uno. Verificar de SC-001 a SC-009 y poner la tabla de resultados en la PR.
- [ ] T057 [P] Crear `.claude-plugin/plugin.json` y `.claude-plugin/marketplace.json` siguiendo la documentación oficial de plugins de Claude Code. Probar la instalación.
- [ ] T058 Empaquetar el `.skill` con el script de `skill-creator`. Comprobar que no incluye `evals/` ni `archifact-workspace/`.
- [ ] T059 Completar `README.md`: instalación en Claude Code y claude.ai, y 1 ejemplo real de informe
- [ ] T060 🛑 Abrir la PR `chore/release-1.0.0` que pasa el CHANGELOG a `[1.0.0]`. Tras el merge, la persona crea la etiqueta `v1.0.0` y la release en GitHub con el `.skill` adjunto.

---

## Dependencias

| Fase | Depende de | Bloquea a |
|---|---|---|
| 1 · Preparación | — | 2 |
| 2 · Base | 1 | 3, 4, 5, 6, 7 |
| 3 · Historia 1 (MVP) | 2 | 4, 5, 6 (por la regresión) |
| 4 · Historia 2 | 3 | 8 |
| 5 · Historia 3 | 3 | 8 |
| 6 · Historia 4 | 3 | 8 |
| 7 · Historia 5 | 2 | 8 |
| 8 · Cierre | 4, 5, 6, 7 | — |

**En paralelo (varias personas o agentes):** cuando termine la fase 3, las fases 4, 5 y 6 pueden avanzar a la vez en ramas distintas. La fase 7 puede empezar cuando termine la fase 2.

## Estrategia

1. **MVP primero:** fases 1, 2 y 3. Validar con la persona en el checkpoint.
2. **Incremental:** una historia cada vez. Cada una se prueba sola y no rompe las anteriores.
3. **Una tarea, una rama, una PR:** el merge lo hace siempre una persona.
