# Cómo contribuir

Este fichero explica **cómo se hace cualquier cambio** en el repositorio. Aplica igual a personas y a agentes de IA.
Las reglas no negociables están en la [constitución](.specify/memory/CONSTITUTION.md); aquí está el procedimiento paso a paso.

## Índice
1. [Antes de empezar](#1-antes-de-empezar)
2. [Configuración inicial de GitHub (una sola vez)](#2-configuración-inicial-de-github-una-sola-vez)
3. [Tipos de cambio](#3-tipos-de-cambio)
4. [Flujo de trabajo por ramas](#4-flujo-de-trabajo-por-ramas)
5. [Nombres de ramas, commits y pull requests](#5-nombres-de-ramas-commits-y-pull-requests)
6. [Revisión y merge](#6-revisión-y-merge)
7. [Cambios que no están en `TASKS.md`](#7-cambios-que-no-están-en-tasksmd)
8. [Versionado y CHANGELOG](#8-versionado-y-changelog)
9. [Recetas de mantenimiento](#9-recetas-de-mantenimiento)

---

## 1. Antes de empezar

| Si eres… | Lee primero |
|---|---|
| Un agente de IA | [`AGENTS.md`](AGENTS.md). Define el orden de lectura obligatorio. |
| Una persona | [`README.md`](README.md) → [constitución](.specify/memory/CONSTITUTION.md) → [`SPEC.md`](specs/001-archifact-skill/SPEC.md) → este fichero |

**Regla de oro:** nadie trabaja directamente en `main`. Todo cambio, por pequeño que sea, va en una rama nueva y entra en `main` mediante una pull request (PR) revisada.

---

## 2. Configuración inicial de GitHub (una sola vez)

La hace la persona propietaria del repositorio, con permisos de administración. Es la tarea T001 de [`TASKS.md`](specs/001-archifact-skill/TASKS.md).

### 2.1 Opciones de merge
En **Settings → General → Pull Requests**:
1. Deja marcada solo **Allow squash merging**. Desmarca "Allow merge commits" y "Allow rebase merging".
2. Marca **Automatically delete head branches**.

### 2.2 Protección de `main`
En **Settings → Rules → Rulesets → New branch ruleset**:
1. **Name:** `protect-main`. **Enforcement status:** `Active`.
2. **Target branches:** añade `Include default branch`.
3. Activa estas reglas:
   - **Restrict deletions**
   - **Block force pushes**
   - **Require a pull request before merging**, con "Required approvals" a `0` si hay una sola persona en el equipo, o a `1` si hay más.
   - **Require status checks to pass**, con el check `validate`. Esta regla se activa en la tarea T016, cuando ya existe la integración continua.
4. Pulsa **Create**.

> Con una sola persona, GitHub no permite aprobar tus propias PR. Por eso la revisión consiste en leer los cambios y hacer tú el merge (ver [§6](#6-revisión-y-merge)).

---

## 3. Tipos de cambio

| Tipo | Cuándo | Ejemplo de rama |
|---|---|---|
| `feat` | Añade comportamiento o contenido a la skill (fichas, flujo) | `feat/T024-deployment-cards` |
| `fix` | Corrige un error | `fix/issue-12-wrong-django-folders` |
| `docs` | Solo cambia documentación (`specs/`, `docs/`, ficheros raíz) | `docs/T002-license` |
| `test` | Añade o cambia casos de prueba o tests | `test/T029-us1-eval-cases` |
| `ci` | Cambia la integración continua (`.github/workflows/`) | `ci/T015-validate-workflow` |
| `chore` | Configuración y mantenimiento sin cambio funcional | `chore/T007-pyproject` |

---

## 4. Flujo de trabajo por ramas

Una rama por cambio. Una tarea de `TASKS.md` es un cambio.

```mermaid
gitGraph
    commit id: "main actualizado"
    branch docs/T002-license
    checkout docs/T002-license
    commit id: "docs(T002): crear LICENSE"
    checkout main
    merge docs/T002-license id: "squash merge PR #3"
    branch docs/T003-changelog
    checkout docs/T003-changelog
    commit id: "docs(T003): crear CHANGELOG"
    checkout main
    merge docs/T003-changelog id: "squash merge PR #4"
```

### Paso 1 · Actualiza `main`

```bash
git checkout main
```

```bash
git pull origin main
```

### Paso 2 · Crea la rama

```bash
git checkout -b <tipo>/<id>-<descripcion>
```

Ejemplo: `git checkout -b docs/T002-license`. El formato está en [§5](#5-nombres-de-ramas-commits-y-pull-requests).

### Paso 3 · Haz el cambio
- Modifica **solo** los ficheros que pide la tarea.
- Marca la tarea como `[X]` en `TASKS.md`.
- Añade una línea en `CHANGELOG.md`, sección `[Unreleased]` (desde que existe, tarea T003).

### Paso 4 · Comprueba en local
Ejecuta las comprobaciones que ya existan (ver [`QUICKSTART.md` §3](specs/001-archifact-skill/QUICKSTART.md#3-validar-el-repositorio-tras-t014)). Todas deben terminar sin errores.

### Paso 5 · Haz el commit y súbelo

Añade solo los ficheros de la tarea, uno a uno. **NO DEBES** usar `git add .` ni `git add -A`: el repositorio no tiene `.gitignore` y subirías ficheros generados.

```bash
git add <ficheros>
```

```bash
git commit -m "<tipo>(<id>): <descripción en imperativo>"
```

```bash
git push -u origin <tipo>/<id>-<descripcion>
```

### Paso 6 · Abre la pull request
1. Base: `main`. Comparar: tu rama.
2. Título: igual que el mensaje del commit. Ejemplo: `docs(T002): crear LICENSE`.
3. Descripción: rellena la plantilla [`.github/PULL_REQUEST_TEMPLATE.md`](.github/PULL_REQUEST_TEMPLATE.md).

### Paso 7 · Espera la revisión
- Si la persona pide cambios, haz commits nuevos **en la misma rama** y súbelos con `git push`.
- No empieces otra tarea mientras esta PR esté abierta.

### Paso 8 · Merge (lo hace una persona)
La persona pulsa **Squash and merge**. GitHub borra la rama automáticamente.
Vuelve al paso 1 para el siguiente cambio.

---

## 5. Nombres de ramas, commits y pull requests

Se usa el estándar [Conventional Commits](https://www.conventionalcommits.org).

| Elemento | Formato | Ejemplo |
|---|---|---|
| Rama | `<tipo>/<id>-<descripcion-en-ingles>` | `feat/T023-pilot-cards` |
| Commit | `<tipo>(<id>): <descripción en español, en imperativo>` | `feat(T023): crear las fichas piloto` |
| Título de la PR | Igual que el commit principal | `feat(T023): crear las fichas piloto` |

| Campo | Valores |
|---|---|
| `<tipo>` | `feat`, `fix`, `docs`, `test`, `ci`, `chore` ([§3](#3-tipos-de-cambio)) |
| `<id>` | Tarea (`T023`), issue (`issue-12`) o cambio de especificación (`spec`) |
| `<descripcion-en-ingles>` | Minúsculas y guiones, 5 palabras como máximo |

---

## 6. Revisión y merge

### 6.1 Qué se comprueba en cada PR

| Comprobación | Quién | Desde |
|---|---|---|
| Integración continua (`validate`): validador, `ruff` y `pytest` | GitHub, automático | T015 |
| La PR solo toca los ficheros de la tarea | Persona | Siempre |
| Se cumple el contrato citado en la tarea | Persona | Siempre |
| La definición de hecho está completa (casillas de la plantilla) | Persona | Siempre |
| En tareas 🛑: el contenido es correcto | Persona | Siempre |

### 6.2 Reglas
1. **Solo una persona hace el merge.** Un agente de IA **NO DEBE** hacer merge ni aprobar PR.
2. Una PR con la integración continua en rojo **NO DEBE** mergearse.
3. El merge siempre es **Squash and merge**: cada PR queda como un solo commit en `main`.
4. Una tarea está **hecha** cuando su PR está mergeada, no antes.

---

## 7. Cambios que no están en `TASKS.md`

Siguen el mismo flujo de ramas. Antes, clasifícalos:

| Situación | Qué hacer primero | Tipo de rama |
|---|---|---|
| Cambia lo que hace la skill | Actualiza `SPEC.md`, `PLAN.md` y `TASKS.md` en una PR propia (principio VIII) | `docs/spec-<descripcion>` |
| Corrige un error | Abre un issue y crea un caso de prueba que lo reproduzca ([§9.3](#93-corregir-una-recomendación-errónea)) | `fix/issue-<n>-<descripcion>` |
| Solo mejora la documentación | Nada | `docs/<descripcion>` |
| Funcionalidad nueva grande (MCP, móvil…) | Crea `specs/<NNN>-<nombre>/` con su propia especificación | `docs/spec-<NNN>-<nombre>` |

---

## 8. Versionado y CHANGELOG

- **Formato del CHANGELOG:** [Keep a Changelog](https://keepachangelog.com). Cada PR añade su línea en `[Unreleased]`.
- **Versiones:** [SemVer](https://semver.org).

| Sube | Cuándo | Ejemplo |
|---|---|---|
| MAYOR | Cambia el flujo de la skill o el formato del informe | Una sección nueva en el informe |
| MENOR | Se añade una ficha | Ficha `dotnet` |
| PARCHE | Se corrige o actualiza una ficha existente | Nueva versión de Django en `DJANGO.md` |

Para publicar una versión: una PR `chore/release-<versión>` que mueve `[Unreleased]` a `[<versión>]`. Después del merge, la persona crea la etiqueta `v<versión>` y la release en GitHub.

---

## 9. Recetas de mantenimiento

Cada receta se hace en su propia rama, siguiendo [§4](#4-flujo-de-trabajo-por-ramas).
Los límites de antigüedad de cada tipo de ficha están en [`DATA-MODEL.md` §4](specs/001-archifact-skill/DATA-MODEL.md#4-fichas).

### 9.1 Añadir un stack
1. Crea la rama `feat/add-stack-<id>`.
2. Copia `skills/archifact/references/stacks/_TEMPLATE.md` a `stacks/<ID>.md`.
3. Rellénalo consultando la documentación oficial y cítala en `sources`.
4. Añade su línea en `stacks/_INDEX.md`.
5. Crea 1 caso de prueba que lo use (formato en [`contracts/EVAL-CASE.md`](specs/001-archifact-skill/contracts/EVAL-CASE.md)).
6. Ejecuta los evals y comprueba que el acierto no baja.
7. Añade la línea al CHANGELOG y abre la PR.

### 9.2 Añadir una arquitectura
1. Crea la rama `feat/add-architecture-<id>`.
2. Copia `architectures/_TEMPLATE.md` a `architectures/<capa>/<ID>.md` y rellénalo.
3. Añádela a `architectures/_INDEX.md`.
4. Añade su columna en la matriz de `references/workflow/2-DECISION.md`.
5. Crea 1 caso de prueba en el que deba ganar.
6. Ejecuta todos los evals y comprueba que no hay regresiones.
7. Añade la línea al CHANGELOG y abre la PR.

### 9.3 Corregir una recomendación errónea
1. Abre un issue con la plantilla `wrong-recommendation`.
2. Crea la rama `fix/issue-<n>-<descripcion>`.
3. Crea un caso de prueba que reproduzca el error y comprueba que falla.
4. Corrige la ficha o la matriz.
5. Ejecuta los evals hasta que el caso pase sin romper otros.
6. Añade la línea al CHANGELOG y abre la PR. Enlaza el issue en la descripción.

### 9.4 Actualizar fichas caducadas
1. Ejecuta `python tools/check_freshness.py`, o abre el issue mensual que crea GitHub.
2. Crea la rama `fix/refresh-<id>` (una por ficha, o una por tipo de ficha).
3. Revisa la ficha con la documentación oficial y actualiza `last_reviewed`.
4. Añade la línea al CHANGELOG y abre la PR.

### 9.5 Ejecutar los evals
Ver [`QUICKSTART.md` §5](specs/001-archifact-skill/QUICKSTART.md#5-ejecutar-los-evals-tras-t029).
