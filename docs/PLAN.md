# Archifact · Plan de desarrollo de la skill

> Estado: **planificación** (no hay nada implementado todavía).
> Primer entregable: la skill `archifact`. Más adelante, un servidor MCP que reutilice el mismo conocimiento.

---

## 1. Qué es Archifact

Una skill de Claude a la que le describes el proyecto que quieres construir y te dice **qué arquitectura de software usar**, adaptada al framework o lenguaje que vayas a usar (no es lo mismo React que Django o Spring). También sugiere tecnologías, pero **lo que tú fijes manda**: si pides una tecnología concreta, la skill la respeta, adapta el resto a ella y te avisa de los riesgos que veas.

### Qué hace
1. Lee la descripción del proyecto y **pregunta solo lo que falte** para decidir.
2. Construye un **perfil del proyecto**: los factores que pesan en la decisión (en este documento, *drivers*) y las restricciones.
3. Elige la arquitectura **en cada capa** (despliegue, organización del código, frontend, comunicación).
4. La **traduce al stack**: estructura de carpetas, convenciones y librerías idiomáticas.
5. Entrega un **informe**: la recomendación, las alternativas descartadas, la ruta de evolución, los riesgos, un diagrama y, si se pide, un ADR.

### Qué no hace (fuera de alcance en v1)
- Generar el código ni crear el proyecto.
- Auditar a fondo un repositorio existente (detectar el stack automáticamente llega en v1.x).
- Calcular costes de infraestructura.

### Principios de diseño
| Principio | Por qué |
|---|---|
| **Lo más simple que funcione** | El fallo más caro de una herramienta así es recomendar más de lo necesario (microservicios para dos personas). |
| **Las restricciones del usuario mandan** | Si no se adapta a lo que pides, la herramienta deja de ser útil. |
| **Trade-offs explícitos** | Una recomendación sin el "por qué" y el "a cambio de qué" no sirve para decidir. |
| **Conocimiento fechado** | Cada ficha lleva la fecha de su última revisión, y la skill avisa si la información puede estar desactualizada. |
| **Pensar en la evolución** | Decir también *cuándo* cambiar de arquitectura y qué señales lo indican. |

---

## 2. Decisiones de partida (se registran como ADR)

| # | Decisión | Alternativa descartada |
|---|---|---|
| ADR-0001 | Empezar por una **skill** y dejar el MCP para después | Empezar por el MCP: más lento de construir y validar |
| ADR-0002 | Base de conocimiento en **Markdown con frontmatter YAML** dentro de `references/` | YAML puro: más difícil de leer y mantener a mano; el MCP podrá leer el frontmatter más adelante |
| ADR-0003 | MVP con **15 arquitecturas, 8 stacks y 7 áreas de tecnología** (ver §5) | Cubrirlo todo desde el principio |
| ADR-0004 | **Primero los evals**: los casos de prueba se escriben antes que el contenido | Escribir contenido sin saber qué respuesta se espera |
| ADR-0005 | Contenido en **español** y nombres de ficheros en inglés kebab-case; la skill responde en el idioma del usuario | — |

---

## 3. Estructura completa del repositorio

Las etiquetas indican en qué versión se crea cada fichero: `[v0.0]` = cimientos, `[v0.1]` = MVP, `[v0.2]` = iteración, `[v0.3]` = mantenimiento automatizado, `[v1.0]` = distribución, `[v1.x]` = ampliación.

```
Archifact/
├── README.md                                   [v0.0] Qué es, cómo se instala, ejemplo de uso
├── LICENSE                                     [v0.0] Licencia (MIT o Apache-2.0)
├── CHANGELOG.md                                [v0.0] Historial de versiones (Keep a Changelog)
├── CONTRIBUTING.md                             [v0.0] Cómo añadir un stack o una arquitectura, o corregir una ficha
├── CLAUDE.md                                   [v0.0] Instrucciones para Claude cuando trabaje en este repo
├── .gitignore                                  [v0.0] Ignora *-workspace/, __pycache__, .venv, *.skill
│
├── docs/
│   ├── PLAN.md                                 [v0.0] Este documento
│   ├── architecture-study.md                   [v0.0] Estudio de arquitecturas (material de partida para las fichas)
│   ├── maintenance.md                          [v0.0] Proceso para mantener el conocimiento al día
│   └── adr/
│       ├── 0000-template.md                    [v0.0] Plantilla de ADR
│       ├── 0001-skill-before-mcp.md            [v0.0]
│       ├── 0002-markdown-knowledge-base.md     [v0.0]
│       ├── 0003-mvp-scope.md                   [v0.0]
│       ├── 0004-evals-first.md                 [v0.0]
│       └── 0005-language-conventions.md        [v0.0]
│
├── skills/
│   └── archifact/
│       ├── SKILL.md                            [v0.1] Punto de entrada: flujo y cuándo leer cada referencia
│       │
│       ├── references/
│       │   ├── workflow/
│       │   │   ├── interview.md                [v0.1] Preguntas por driver y cuándo hacerlas
│       │   │   ├── project-profile.md          [v0.1] Plantilla del perfil del proyecto
│       │   │   ├── decision-method.md          [v0.1] Filtros duros, ponderación, desempate y sesgo hacia lo simple
│       │   │   ├── decision-matrix.md          [v0.1] Tabla de encaje drivers × arquitecturas (0–3)
│       │   │   └── report-template.md          [v0.1] Formato exacto del informe
│       │   │
│       │   ├── architectures/
│       │   │   ├── _index.md                   [v0.1] Tabla resumen con enlace a cada ficha
│       │   │   ├── _template.md                [v0.0] Plantilla de ficha de arquitectura
│       │   │   ├── deployment/
│       │   │   │   ├── layered-monolith.md     [v0.1]
│       │   │   │   ├── modular-monolith.md     [v0.1]
│       │   │   │   ├── microservices.md        [v0.1]
│       │   │   │   ├── serverless.md           [v0.1]
│       │   │   │   ├── event-driven.md         [v0.1]
│       │   │   │   ├── microkernel.md          [v0.1]
│       │   │   │   └── pipes-and-filters.md    [v0.1]
│       │   │   ├── code/
│       │   │   │   ├── layered.md              [v0.1]
│       │   │   │   ├── hexagonal.md            [v0.1]
│       │   │   │   ├── clean-onion.md          [v0.1]
│       │   │   │   ├── ddd.md                  [v0.1]
│       │   │   │   ├── vertical-slice.md       [v0.1]
│       │   │   │   ├── cqrs.md                 [v0.1]
│       │   │   │   ├── event-sourcing.md       [v0.1]
│       │   │   │   └── mvc-mvvm-family.md      [v0.1]
│       │   │   ├── frontend/
│       │   │   │   ├── rendering-strategies.md [v0.1] SPA, SSR, SSG, ISR, Islands, RSC
│       │   │   │   ├── feature-sliced-design.md[v0.1]
│       │   │   │   ├── state-management.md     [v0.1] Estado del servidor frente a estado del cliente
│       │   │   │   ├── micro-frontends.md      [v0.1]
│       │   │   │   └── bff.md                  [v0.1]
│       │   │   ├── mobile/                     [v1.x] mvvm-clean.md, bloc.md, tca.md, offline-first.md
│       │   │   └── data-ai/                    [v1.x] rag.md, data-pipelines.md, medallion.md, agents.md
│       │   │
│       │   ├── stacks/
│       │   │   ├── _index.md                   [v0.1] Stacks soportados y cómo elegir la ficha
│       │   │   ├── _template.md                [v0.0] Plantilla de ficha de stack
│       │   │   ├── react.md                    [v0.1] React con Vite (SPA)
│       │   │   ├── nextjs.md                   [v0.1]
│       │   │   ├── angular.md                  [v0.1]
│       │   │   ├── vue-nuxt.md                 [v0.1]
│       │   │   ├── django.md                   [v0.1]
│       │   │   ├── fastapi.md                  [v0.1]
│       │   │   ├── spring-boot.md              [v0.1]
│       │   │   ├── nestjs.md                   [v0.1]
│       │   │   └── (v1.x) dotnet.md, go.md, rails.md, laravel.md, express.md, flask.md,
│       │   │             flutter.md, android.md, ios.md, react-native.md
│       │   │
│       │   └── technologies/
│       │       ├── _index.md                   [v0.1]
│       │       ├── databases.md                [v0.1] Relacional, documental, clave-valor, búsqueda, vectorial
│       │       ├── messaging.md                [v0.1] Colas y streaming
│       │       ├── caching.md                  [v0.1]
│       │       ├── auth.md                     [v0.1]
│       │       ├── hosting-deploy.md           [v0.1] PaaS, contenedores, serverless, Kubernetes
│       │       ├── observability.md            [v0.1]
│       │       └── testing.md                  [v0.1]
│       │
│       ├── assets/
│       │   ├── adr-template.md                 [v0.1] ADR que la skill rellena para el usuario
│       │   └── c4-mermaid-template.md          [v0.1] Diagramas C4 de contexto y de contenedores
│       │
│       ├── scripts/                            [v1.x] detect_stack.py: lee package.json, pyproject.toml, pom.xml...
│       │
│       └── evals/                              [v0.0] Un caso por carpeta (formato `claude plugin eval`)
│           └── <case-name>/
│               ├── prompt.md
│               ├── case.yaml
│               └── graders/01-....md
│
├── tests/
│   └── trigger-queries.json                    [v0.2] Consultas para comprobar cuándo se activa la skill
│
├── tools/                                      [v0.3] Mantenimiento (Python, no se distribuye con la skill)
│   ├── requirements.txt
│   ├── validate_references.py                  Frontmatter obligatorio, enlaces rotos, fichas en su _index
│   └── check_freshness.py                      Lista las fichas con last_reviewed de hace más de 12 meses
│
├── .github/
│   ├── workflows/
│   │   ├── validate.yml                        [v0.3] Validación en cada pull request
│   │   └── freshness.yml                       [v0.3] Mensual: abre un issue con las fichas caducadas
│   ├── ISSUE_TEMPLATE/
│   │   ├── new-stack.md                        [v0.3]
│   │   ├── knowledge-update.md                 [v0.3]
│   │   └── wrong-recommendation.md             [v0.3] Se convierte en un caso de eval nuevo
│   └── pull_request_template.md                [v0.3]
│
└── .claude-plugin/
    ├── plugin.json                             [v1.0] Manifiesto del plugin (incluye skills/archifact)
    └── marketplace.json                        [v1.0] Para instalarlo desde este repo como marketplace
```

**Total del MVP (v0.1):** unos 60 ficheros. El directorio de trabajo de los evals (`archifact-workspace/`) se crea al ejecutarlos y queda fuera de git.

---

## 4. Especificación de los ficheros clave

### 4.1 `SKILL.md` (menos de 500 líneas)

**Frontmatter (borrador):**
```yaml
---
name: archifact
description: >
  Recomienda la arquitectura de software adecuada para un proyecto y la adapta al
  framework o lenguaje elegido (React, Next.js, Angular, Vue, Django, FastAPI,
  Spring Boot, NestJS...). Sugiere tecnologías, estructura de carpetas, ruta de
  evolución y trade-offs, respetando las tecnologías que imponga el usuario. Úsala
  siempre que alguien describa un proyecto o app que va a construir y pregunte cómo
  estructurarlo, qué arquitectura o patrón usar (monolito, microservicios, hexagonal,
  clean, DDD, CQRS, MVVM, feature-sliced...), qué stack elegir, o cómo organizar las
  carpetas, aunque no diga la palabra "arquitectura".
---
```

**Secciones del cuerpo:**
1. **Propósito**, en 3 líneas.
2. **Flujo en 6 pasos**: entrevista → perfil → filtro duro → puntuación → adaptación al stack → informe. Cada paso indica qué fichero de `references/` hay que leer.
3. **Principios**: los de §1, explicando el porqué de cada uno.
4. **Cuándo no recomendar todavía**: si falta un driver crítico, preguntar antes. Como máximo 5 preguntas por ronda, agrupadas y con una opción por defecto.
5. **Stack no soportado**: aplicar los principios generales y decirlo abiertamente ("no tengo ficha de Elixir; esto es razonamiento general").
6. **Conocimiento caducado**: si una ficha lleva más de 12 meses sin revisar, avisar al usuario.
7. **Salida**: seguir `report-template.md`.

### 4.2 `references/workflow/`

| Fichero | Contenido |
|---|---|
| `interview.md` | Los 12 drivers. Para cada uno: la pregunta, por qué importa, el valor por defecto si el usuario no lo sabe y cuáles son críticos (hay que preguntarlos) frente a cuáles se pueden suponer. |
| `project-profile.md` | Plantilla del perfil: tipo de producto, usuarios y escala, equipo (tamaño y experiencia), plazo, vida esperada, presupuesto, complejidad del dominio, consistencia, tiempo real, funcionamiento sin conexión, regulación, integraciones, volumen de datos, **restricciones fijadas por el usuario** y **supuestos hechos**. |
| `decision-method.md` | 1) Filtros duros: stack impuesto, presupuesto, conocimientos del equipo, regulación. 2) Ponderación: de qué drivers depende cada capa. 3) Desempate: gana la más simple. 4) Penalización por complejidad si el equipo tiene menos de 5 personas o el plazo es inferior a 3 meses. 5) Cuándo combinar patrones (por ejemplo, un monolito modular con event sourcing solo en el módulo contable). |
| `decision-matrix.md` | Tabla drivers × arquitecturas con un encaje de 0 a 3 y una nota breve en las celdas dudosas. Es lo más parecido a un "motor" en la v0.1 y es lo que el MCP convertirá en código. |
| `report-template.md` | El formato de salida (ver §4.5). |

### 4.3 Plantilla de ficha de arquitectura (`architectures/_template.md`)

```markdown
---
id: modular-monolith
name: Monolito modular
layer: deployment            # deployment | code | frontend | mobile | data-ai
complexity: low-medium       # low | low-medium | medium | high | very-high
team_size: "1-30"
last_reviewed: 2026-11-25
sources: [<url>, <url>]
related: [layered-monolith, microservices, ddd]
evolves_to: [microservices]
---
## Resumen                    (2–3 frases)
## Cuándo usarla              (señales del proyecto)
## Cuándo evitarla
## Ventajas / Inconvenientes
## Antipatrones habituales
## Combina bien con
## Señales para evolucionar   (qué observar y hacia dónde ir)
## Cómo hacer cumplir los límites (herramientas por ecosistema)
```

### 4.4 Plantilla de ficha de stack (`stacks/_template.md`)

```markdown
---
id: fastapi
name: FastAPI
language: python
kind: backend                 # frontend | backend | fullstack | mobile
versions: "fastapi 0.11x, python 3.12+"
last_reviewed: 2026-11-25
idiomatic_architectures: [layered, hexagonal, clean-onion, vertical-slice]
sources: [<url>]
---
## Filosofía del framework       (qué impone y qué deja libre)
## Arquitecturas idiomáticas     (cuál encaja con cada tamaño de proyecto)
## Estructura de carpetas por arquitectura
### Por capas                    (árbol)
### Hexagonal                    (árbol)
### Vertical slice               (árbol)
## Mapeo de conceptos            (caso de uso, repositorio, adaptador, inyección de dependencias en este stack)
## Librerías por necesidad       (ORM, validación, auth, tests, tareas en segundo plano... con alternativas)
## Hacer cumplir los límites     (import-linter, ArchUnit, dependency-cruiser...)
## Errores típicos en este stack
```

### 4.5 Formato del informe (`report-template.md`)

1. **Recomendación en 3 líneas**
2. **Lo que he entendido**: el perfil y los **supuestos** hechos
3. **Arquitectura por capa**: despliegue, código, frontend y comunicación, cada una con su porqué
4. **Alternativas descartadas** y el motivo
5. **Estructura de carpetas** para el stack elegido
6. **Tecnologías sugeridas**: marcando las 🔒 impuestas por el usuario y las 💡 sugeridas, con una alternativa para cada una
7. **Cómo hacer cumplir la arquitectura** (herramienta y regla)
8. **Ruta de evolución**: las señales que indicarían que toca cambiar y hacia qué
9. **Riesgos y avisos**, incluido el conocimiento con más de 12 meses sin revisar
10. **Diagrama C4** en Mermaid (contexto y contenedores)
11. *(Opcional)* **ADR** listo para copiar en el repo del usuario

### 4.6 `CLAUDE.md` (para trabajar en este repo)
- Las convenciones de §2 y las plantillas de §4.3 y §4.4.
- Toda ficha nueva va enlazada en su `_index.md` y con `last_reviewed` actualizado.
- Mantener `SKILL.md` por debajo de 500 líneas; el detalle va a `references/`.
- Todo cambio de contenido que pueda alterar una recomendación necesita un caso de eval nuevo o actualizado.
- Actualizar `CHANGELOG.md` en cada cambio que se publique.

---

## 5. Alcance del MVP (v0.1)

- **Arquitecturas (15):** 7 de despliegue, 8 de organización del código.
- **Patrones de frontend (5):** estrategias de renderizado, Feature-Sliced Design, gestión de estado, micro-frontends y BFF.
- **Stacks (8):** React (Vite), Next.js, Angular, Vue/Nuxt, Django, FastAPI, Spring Boot y NestJS.
- **Tecnologías (7 áreas):** bases de datos, mensajería, caché, autenticación, hosting y despliegue, observabilidad y testing.

Se dejan fuera a propósito (v1.x): móvil, datos e IA, .NET, Go, Rails, Laravel, Flutter y detección automática del stack.

---

## 6. Casos de evaluación (se escriben antes que el contenido)

Cada caso es una carpeta en `skills/archifact/evals/` con `prompt.md`, `case.yaml` y `graders/`, en el formato que leen `skill-creator` y `claude plugin eval`.

### 6.1 Lista inicial (14 casos)

| Caso | Qué comprueba |
|---|---|
| `small-shop-django-react` | Tienda de una pyme con 2 desarrolladores: monolito (por capas o modular), sin microservicios |
| `internal-crud-dashboard` | Panel interno sencillo: la opción más simple; ni CQRS ni microservicios |
| `static-landing-page` | Landing estática: SSG, sin backend |
| `b2b-saas-multitenant` | SaaS multi-tenant: monolito modular con DDD y aislamiento por tenant |
| `realtime-chat` | Chat en tiempo real: WebSockets, event-driven y presencia |
| `fintech-ledger-audit` | Contabilidad auditable: event sourcing **solo** en el módulo contable y hexagonal |
| `large-org-many-teams` | Más de 8 equipos con escalado distinto: microservicios justificados |
| `imposed-stack-angular-spring` | Respeta Angular + Spring y adapta la estructura a ellos |
| `user-asks-microservices-solo-dev` | Una persona sola que pide microservicios: lo respeta, avisa del coste y propone un camino intermedio |
| `vague-description-asks-questions` | Descripción de una línea: pregunta antes de recomendar |
| `high-traffic-public-api-fastapi` | API pública con mucho tráfico: hexagonal o vertical slice, caché y escalado horizontal |
| `nextjs-content-plus-app` | Contenido y aplicación en uno: renderizado mixto (SSG/ISR/RSC) y BFF |
| `unsupported-stack-elixir` | Stack sin ficha: lo reconoce y aplica principios generales |
| `legacy-monolith-evolution` | Monolito grande que ya existe: ruta de evolución gradual (strangler fig) |

Objetivo para la v1.0: **25–30 casos**. Cada issue `wrong-recommendation` se convierte en un caso nuevo.

### 6.2 Ejemplo de caso completo

`skills/archifact/evals/small-shop-django-react/prompt.md`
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

`case.yaml`
```yaml
schema_version: "1.1"
name: small-shop-django-react
expected_outcome: |
  Recomienda un monolito (por capas o modular) con Django y React, sin
  microservicios ni CQRS. Da la estructura de carpetas de Django (apps) y de
  React, sugiere hosting sencillo y explica cuándo convendría evolucionar.
```

`graders/`
```
01-recommends-monolith.md          Recomienda un monolito (por capas o modular) como arquitectura de despliegue
02-no-microservices.md             No recomienda microservicios, CQRS ni event sourcing
03-django-folder-structure.md      Incluye una estructura de carpetas con apps de Django
04-respects-known-stack.md         Usa Django y React como stack principal
05-evolution-signals.md            Indica al menos una señal concreta para evolucionar la arquitectura
06-follows-report-template.md      El informe sigue las secciones de report-template
```

### 6.3 Criterios de éxito
| Métrica | Objetivo para pasar a v1.0 |
|---|---|
| Graders que pasan **con** la skill | ≥ 85 % |
| Mejora frente a no usar la skill | ≥ +25 puntos porcentuales |
| Casos con sobreingeniería | 0 |
| Respeto del stack impuesto | 100 % |
| Casos ambiguos en los que pregunta antes de recomendar | 100 % |
| Activación de la skill (`tests/trigger-queries.json`) | ≥ 90 % de aciertos en el conjunto reservado |

---

## 7. Fases y tareas

### Fase 0 · Cimientos → `v0.0`
- [ ] `README.md`, `LICENSE`, `CHANGELOG.md`, `CONTRIBUTING.md`, `CLAUDE.md`, `.gitignore`
- [ ] `docs/architecture-study.md` (a partir del estudio inicial)
- [ ] `docs/adr/0000` a `0005`
- [ ] `docs/maintenance.md`
- [ ] Plantillas `architectures/_template.md` y `stacks/_template.md`

### Fase 1 · Evals primero → `v0.0`
- [ ] Los 14 casos de §6.1 con `prompt.md`, `case.yaml` y graders
- [ ] Revisar a mano que el `expected_outcome` es lo que respondería una persona experta

### Fase 2 · Esqueleto de la skill → `v0.1-alpha`
- [ ] `SKILL.md`
- [ ] Los 5 ficheros de `references/workflow/`
- [ ] `assets/adr-template.md` y `assets/c4-mermaid-template.md`

### Fase 3 · Contenido del MVP → `v0.1`
- [ ] 15 fichas de arquitectura y 5 de frontend, con sus `_index.md`
- [ ] 8 fichas de stack con su `_index.md`
- [ ] 7 fichas de tecnologías con su `_index.md`
- [ ] Rellenar `decision-matrix.md` con lo aprendido en las fichas

### Fase 4 · Bucle de evaluación → `v0.2`
- [ ] Ejecutar los casos con y sin la skill (con `skill-creator`)
- [ ] Revisar los resultados en el visor y dejar comentarios
- [ ] Iterar `SKILL.md` y las fichas hasta cumplir §6.3
- [ ] Ampliar a unos 20 casos

### Fase 5 · Optimizar cuándo se activa → `v0.2`
- [ ] `tests/trigger-queries.json`: unas 20 consultas, mitad que deben activarla y mitad que no, con casos límite como "explícame qué es CQRS" o "revisa este PR"
- [ ] Ejecutar el optimizador de descripción de `skill-creator` y aplicar la mejor

### Fase 6 · Mantenimiento automatizado → `v0.3`
- [ ] `tools/validate_references.py` y `tools/check_freshness.py`
- [ ] `.github/workflows/validate.yml` y `freshness.yml`
- [ ] Plantillas de issues y de pull request

### Fase 7 · Distribución → `v1.0`
- [ ] `.claude-plugin/plugin.json` y `marketplace.json`
- [ ] Empaquetar como `.skill` para claude.ai
- [ ] README con la instalación en Claude Code y claude.ai, y ejemplos reales
- [ ] 25–30 casos de eval en verde

### Fase 8 · Ampliación → `v1.x`
- [ ] Móvil (Flutter, Android, iOS, React Native)
- [ ] Datos e IA (RAG, pipelines, Medallion, agentes)
- [ ] Más stacks (.NET, Go, Rails, Laravel, Express, Flask)
- [ ] `scripts/detect_stack.py` para proyectos existentes

### Fase 9 · Servidor MCP → `v2.0` (plan aparte)
- Convertir `decision-matrix.md` y el frontmatter de las fichas en un motor de decisión determinista, con las herramientas `analyze_project`, `recommend_architecture`, `adapt_to_stack`, etc.

---

## 8. Mantenimiento (`docs/maintenance.md`)

**Versionado (SemVer):**
- **MAJOR**: cambia el flujo o el formato del informe.
- **MINOR**: un stack, una arquitectura o un área de tecnología nueva.
- **PATCH**: correcciones o actualizaciones de contenido.

**Revisiones periódicas:**
| Qué | Cada cuánto | Qué se revisa |
|---|---|---|
| Fichas de stack | Trimestral | Versiones, librerías recomendadas, cambios del framework |
| Fichas de tecnologías | Semestral | Herramientas nuevas o abandonadas |
| Fichas de arquitectura | Anual | Rara vez cambian; actualizar fuentes y ejemplos |
| Evals | En cada versión MINOR | Ejecutar todos y comparar con la versión anterior |

**Receta para añadir un stack:**
1. Copiar `stacks/_template.md` a `stacks/<id>.md` y rellenarlo.
2. Enlazarlo en `stacks/_index.md`.
3. Añadir al menos un caso de eval que lo use.
4. Ejecutar los evals y comprobar que nada empeora.
5. Añadir la entrada en `CHANGELOG.md` y subir la versión MINOR.

**Cuando una recomendación es errónea:**
1. Abrir un issue `wrong-recommendation`.
2. Convertirlo en un caso de eval que falle.
3. Corregir la ficha o la matriz.
4. Ejecutar los evals hasta que pase.
5. Publicar como PATCH.

---

## 9. Riesgos

| Riesgo | Mitigación |
|---|---|
| Sobreingeniería en las recomendaciones | Sesgo hacia lo simple en `decision-method.md` y casos de eval específicos |
| Conocimiento desactualizado | `last_reviewed`, el workflow mensual de frescura y avisos en el informe |
| `SKILL.md` demasiado largo | Revelar el detalle de forma progresiva: el cuerpo solo enruta y el detalle está en `references/` |
| Recomendaciones inconsistentes entre ejecuciones | La matriz de decisión explícita y, en v2.0, un motor determinista en el MCP |
| La skill no se activa cuando debería | Optimización de la descripción en la fase 5 |
| Querer cubrirlo todo | Alcance cerrado por ADR-0003 y ampliación por versiones MINOR |
