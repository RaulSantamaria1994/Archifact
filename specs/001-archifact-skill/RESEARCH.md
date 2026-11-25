# Investigación: skill Archifact

Decisiones tomadas durante la planificación y material de partida para las fichas.
Cada decisión sigue el formato: **Decisión**, **Motivo** y **Alternativas descartadas**.

## Índice
1. [Decisiones](#1-decisiones)
2. [Catálogo de arquitecturas](#2-catálogo-de-arquitecturas)
3. [Catálogo de stacks](#3-catálogo-de-stacks)
4. [Estándares usados](#4-estándares-usados)

---

## 1. Decisiones

### R-01 · Estructura de la documentación
- **Decisión:** Spec-Driven Development con la estructura de GitHub Spec Kit (`.specify/memory/CONSTITUTION.md` y `specs/<NNN>-<nombre>/`), más `AGENTS.md` en la raíz.
- **Motivo:** son los estándares abiertos más usados para proyectos desarrollados con agentes de IA. Cualquier persona o agente que los conozca sabe dónde está cada cosa.
- **Alternativas descartadas:** documentos con una estructura propia, que nadie conoce de antemano; Kiro specs (`requirements.md`, `design.md`, `tasks.md`), ligado a una herramienta concreta.

### R-02 · Instrucciones para agentes
- **Decisión:** `AGENTS.md` es la fuente única. `CLAUDE.md` solo contiene `@AGENTS.md` y notas específicas de Claude Code.
- **Motivo:** `AGENTS.md` es el estándar entre agentes (Codex, Cursor, Gemini CLI, entre otros). La importación con `@` garantiza que Claude Code lo lea en cualquier versión.
- **Alternativas descartadas:** solo `CLAUDE.md`, que deja fuera a otros agentes; duplicar el contenido en ambos ficheros, que rompe el principio XII.

### R-03 · Primero la skill, después el MCP
- **Decisión:** la especificación 001 es la skill. El MCP será la especificación 002.
- **Motivo:** la skill se construye y se valida antes. El MCP reutilizará las fichas y la matriz.
- **Alternativas descartadas:** empezar por el MCP, que exige código y mantenimiento desde el primer día.

### R-04 · Formato del conocimiento
- **Decisión:** Markdown con frontmatter YAML.
- **Motivo:** se lee y se edita a mano con facilidad, y el frontmatter se puede leer desde código.
- **Alternativas descartadas:** YAML puro, difícil de leer en textos largos; JSON, sin comentarios y poco legible.

### R-05 · Estructura de la skill
- **Decisión:** estándar abierto [Agent Skills](https://agentskills.io): `SKILL.md` más `references/`, `assets/` y `scripts/`.
- **Motivo:** la skill funciona en cualquier cliente compatible y se carga bajo demanda.
- **Alternativas descartadas:** un único `SKILL.md` grande, que gasta contexto en cada ejecución.

### R-06 · Método de decisión
- **Decisión:** puntuación ponderada con una matriz explícita (ver [`PLAN.md` §4.2](PLAN.md#42-algoritmo-de-decisión)).
- **Motivo:** el resultado se puede comprobar a mano y, en la especificación 002, convertir en código.
- **Alternativas descartadas:** dejar la decisión al criterio libre del modelo, que no es reproducible; un árbol de decisión, que no maneja bien los trade-offs.

### R-07 · Herramientas de pruebas
- **Decisión:** evals en carpetas con el formato de `claude plugin eval`, ejecutados con la skill `skill-creator`; `pytest` para las herramientas Python.
- **Motivo:** es el formato oficial para skills y permite comparar con y sin la skill.
- **Alternativas descartadas:** el formato antiguo `evals/evals.json`, que ya no se usa para casos nuevos.

### R-08 · Herramientas Python
- **Decisión:** Python 3.12, `PyYAML`, `pytest` y `ruff`.
- **Motivo:** son estándar, tienen pocas dependencias y `ruff` cubre lint y formato en una sola herramienta.
- **Alternativas descartadas:** Node.js, que añade un segundo ecosistema; `flake8` + `black` + `isort`, que son 3 herramientas en lugar de 1.

### R-09 · Licencia
- **Decisión:** MIT.
- **Motivo:** la más simple y permisiva.
- **Alternativas descartadas:** Apache-2.0, más larga y sin ventaja para este proyecto.

### R-10 · Idioma
- **Decisión:** todo el repositorio en inglés: documentación, fichas, código, comentarios y mensajes de commit. Se aplica en la tarea T004. La skill sigue respondiendo en el idioma del usuario (FR-019).
- **Motivo:** decisión del propietario del proyecto. El inglés es el idioma estándar del código abierto y de las herramientas de IA, y así cualquier desarrollador puede contribuir.
- **Alternativas descartadas:** contenido en español con código en inglés (decisión anterior, sustituida el 2026-11-25).

### R-11 · Flujo de trabajo con Git
- **Decisión:** GitHub Flow: una rama por cambio desde `main`, pull request, integración continua, revisión humana y "Squash and merge". Mensajes con Conventional Commits.
- **Motivo:** es el flujo más simple y conocido. Cada tarea queda como un solo commit revisado en `main`, y el historial se puede leer como una lista de tareas.
- **Alternativas descartadas:** Git Flow (ramas `develop` y `release`), demasiado complejo para un solo producto; trabajar en `main` directamente, que no permite revisar antes de integrar.

### R-12 · Nombres de ficheros Markdown en mayúsculas
- **Decisión:** todos los ficheros `.md` llevan el nombre en mayúsculas (`SPEC.md`, `PLAN.md`, `FASTAPI.md`). Las carpetas y los ficheros que no son Markdown siguen en minúsculas.
- **Motivo:** decisión del propietario del proyecto. Distingue a simple vista la documentación del resto de ficheros.
- **Consecuencias:**
  - Los comandos automáticos de Spec Kit (`/speckit.*`) buscan `spec.md`, `plan.md` y `tasks.md` en minúsculas. No se usan: la estructura de Spec Kit se sigue a mano.
  - Los ficheros de los casos de prueba (`prompt.md` y graders) mantienen su nombre en minúsculas porque lo exige `claude plugin eval`.
  - En macOS y Windows, que no distinguen mayúsculas de minúsculas en los nombres, un cambio solo de mayúsculas se hace con `git mv`.
- **Alternativas descartadas:** minúsculas, como en Spec Kit; mayúsculas también en los casos de prueba, que rompería la herramienta de evals.

### R-13 · Sin `.gitignore` en el repositorio
- **Decisión:** el repositorio no incluye `.gitignore`. Cada copia local excluye los ficheros generados en `.git/info/exclude` ([`QUICKSTART.md` §2](QUICKSTART.md#2-preparar-el-entorno-tras-t008)).
- **Motivo:** decisión del propietario del proyecto.
- **Consecuencias:**
  - `git add .` y `git add -A` están prohibidos: cada commit añade solo los ficheros de su tarea.
  - Si alguien sube un fichero generado (`skills/archifact-workspace/`, `__pycache__/`), la revisión de la PR lo detecta y se quita en la misma rama.
- **Alternativas descartadas:** un `.gitignore` versionado, que es la práctica habitual.

---

## 2. Catálogo de arquitecturas

Material de partida para las 20 fichas. La complejidad va de 1 (muy baja) a 5 (muy alta).

| `id` | Capa | Qué es | Complejidad |
|---|---|---|---|
| `layered-monolith` | despliegue | Una sola aplicación dividida en capas técnicas | 1 |
| `modular-monolith` | despliegue | Una sola aplicación dividida en módulos de negocio aislados | 2 |
| `microservices` | despliegue | Servicios pequeños que se despliegan por separado | 5 |
| `serverless` | despliegue | Funciones que ejecuta el proveedor de nube bajo demanda | 3 |
| `event-driven` | despliegue | Componentes que se comunican publicando eventos | 4 |
| `microkernel` | despliegue | Un núcleo mínimo que se amplía con plugins | 3 |
| `pipes-and-filters` | despliegue | Una cadena de pasos que transforman datos | 2 |
| `layered` | código | Presentación, negocio y datos en capas separadas | 1 |
| `hexagonal` | código | El negocio en el centro; la infraestructura conecta mediante puertos y adaptadores | 3 |
| `clean-onion` | código | Capas concéntricas con dependencias hacia el centro | 3 |
| `ddd` | código | Modelo del negocio dividido en contextos con su propio lenguaje | 4 |
| `vertical-slice` | código | Código agrupado por funcionalidad, no por capa técnica | 2 |
| `cqrs` | código | Modelos separados para leer y para escribir | 4 |
| `event-sourcing` | código | El estado se guarda como una lista de eventos | 5 |
| `mvc-mvvm-family` | código | Separación entre la interfaz y su lógica (MVC, MVP, MVVM) | 1 |
| `rendering-strategies` | frontend | Dónde y cuándo se genera el HTML: SPA, SSR, SSG, ISR, RSC, islands | 2 |
| `feature-sliced-design` | frontend | Código del frontend organizado por capas y funcionalidades | 2 |
| `state-management` | frontend | Separación entre el estado del servidor y el del cliente | 2 |
| `micro-frontends` | frontend | Frontend dividido en partes que despliegan equipos distintos | 5 |
| `bff` | frontend | Un backend dedicado a cada tipo de cliente | 3 |

---

## 3. Catálogo de stacks

| `id` | Arquitectura idiomática por defecto | Herramienta para hacer cumplir los límites |
|---|---|---|
| `react` | `feature-sliced-design` | eslint-plugin-boundaries, dependency-cruiser |
| `nextjs` | `rendering-strategies` + `bff` | dependency-cruiser |
| `angular` | componentes standalone por funcionalidad | Nx module boundaries |
| `vue-nuxt` | `feature-sliced-design` con Pinia | eslint-plugin-boundaries |
| `django` | `layered` con apps como módulos | import-linter |
| `fastapi` | `hexagonal` | import-linter |
| `spring-boot` | `hexagonal` o `modular-monolith` (Spring Modulith) | ArchUnit |
| `nestjs` | módulos con `ddd` | dependency-cruiser |

---

## 4. Estándares usados

| Estándar | Para qué | Referencia |
|---|---|---|
| Spec Kit (Spec-Driven Development) | Estructura de especificación, plan y tareas | https://github.com/github/spec-kit |
| AGENTS.md | Instrucciones para agentes de IA | https://agents.md |
| Agent Skills | Estructura de la skill | https://agentskills.io |
| Keep a Changelog | Formato del CHANGELOG | https://keepachangelog.com |
| Semantic Versioning | Números de versión | https://semver.org |
| Contributor Covenant | Código de conducta | https://www.contributor-covenant.org |
| C4 model | Diagramas de arquitectura del informe | https://c4model.com |
| MADR | Plantilla de ADR del informe | https://adr.github.io/madr |
