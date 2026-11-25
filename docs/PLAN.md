# Archifact · Plan del proyecto

> **Estado:** planificación. No hay nada implementado.
> **Quién ejecuta:** una IA, tarea a tarea, siguiendo [`TASKS.md`](TASKS.md). Una persona revisa y aprueba en los puntos marcados con 🛑.

## Índice
0. [Cómo leer la documentación](#0-cómo-leer-la-documentación)
1. [Qué es Archifact](#1-qué-es-archifact)
2. [Principios](#2-principios)
3. [Decisiones tomadas](#3-decisiones-tomadas)
4. [Estructura de ficheros](#4-estructura-de-ficheros)
5. [Especificación de la skill](#5-especificación-de-la-skill)
6. [Alcance de la versión 1.0](#6-alcance-de-la-versión-10)
7. [Casos de prueba y criterios de éxito](#7-casos-de-prueba-y-criterios-de-éxito)
8. [Fases](#8-fases)
9. [Mantenimiento](#9-mantenimiento)
10. [Riesgos](#10-riesgos)

---

## 0. Cómo leer la documentación

| Fichero | Para qué sirve | Cuándo leerlo |
|---|---|---|
| [`PLAN.md`](PLAN.md) | **Qué** se construye y **por qué** | Primero |
| [`TASKS.md`](TASKS.md) | **Cómo** se construye: las tareas en orden | Antes de cada tarea |
| [`CONVENTIONS.md`](CONVENTIONS.md) | Reglas de redacción, código y optimización | Antes de cada tarea |
| [`GLOSSARY.md`](GLOSSARY.md) | Definiciones de términos | Cuando encuentres un término que no conoces |

---

## 1. Qué es Archifact

Archifact es una **skill** de Claude (ver [glosario](GLOSSARY.md)).
El usuario describe el proyecto que quiere construir y la skill responde con la **arquitectura de software** que debe usar, adaptada a su **stack**.

### 1.1 Qué hace
1. Lee la descripción del proyecto.
2. Pregunta solo los datos que falten (máximo 5 preguntas por ronda y 2 rondas).
3. Crea el **perfil del proyecto**: el valor de cada uno de los 14 **drivers** más las **restricciones** del usuario.
4. Descarta las arquitecturas que incumplen alguna restricción.
5. Puntúa las arquitecturas que quedan con la matriz de decisión.
6. Traduce la arquitectura ganadora al stack: carpetas, convenciones y librerías.
7. Entrega un **informe** con un formato fijo (ver [§5.5](#55-informe-de-salida)).

### 1.2 Qué no hace en la versión 1.0
- No genera código ni crea proyectos.
- No analiza repositorios existentes.
- No calcula costes de infraestructura.
- No cubre móvil ni datos e IA (llegan en la versión 1.x).

---

## 2. Principios

Estas reglas mandan sobre todo lo demás. Si dos reglas chocan, gana la que esté más arriba en la tabla.

| # | Principio | Regla concreta |
|---|---|---|
| P1 | Las restricciones del usuario mandan | Lo que el usuario impone se respeta siempre. Si choca con sus requisitos, la skill lo mantiene y explica el riesgo en el informe. |
| P2 | Lo más simple que funcione | Si dos arquitecturas empatan (diferencia de puntuación ≤ 10 %), gana la de menor complejidad. |
| P3 | Sin suposiciones ocultas | Todo valor que la skill no sepa con certeza aparece en la sección "Supuestos" del informe. |
| P4 | Trade-offs explícitos | Cada recomendación dice qué se gana, qué se pierde y qué alternativas se descartaron. |
| P5 | Comprensible para un junior | El informe define todos los términos técnicos que usa. |
| P6 | Conocimiento fechado | Si una ficha lleva más de 365 días sin revisar, el informe lo avisa. |
| P7 | Pensar en la evolución | El informe dice qué señales indicarán que toca cambiar de arquitectura y hacia cuál. |

---

## 3. Decisiones tomadas

Cada decisión tendrá su ADR en `docs/adr/` (se crean en la tarea T-0.5).

| ADR | Decisión | Alternativa descartada | Motivo |
|---|---|---|---|
| 0001 | Primero una skill; el MCP en la versión 2.0 | Empezar por el MCP | La skill se construye y se valida antes |
| 0002 | Conocimiento en Markdown con frontmatter YAML | YAML puro | Más fácil de leer y mantener a mano; el frontmatter se podrá leer desde código en la versión 2.0 |
| 0003 | Alcance cerrado para la versión 1.0 (ver [§6](#6-alcance-de-la-versión-10)) | Cubrir todo desde el principio | Calidad antes que cantidad |
| 0004 | Los casos de prueba se escriben antes que el contenido | Escribir primero el contenido | Saber de antemano qué respuesta es la correcta |
| 0005 | Contenido en español; nombres de ficheros y código en inglés | Todo en un idioma | Legible para el equipo y estándar en el código |
| 0006 | Reglas de [`CONVENTIONS.md`](CONVENTIONS.md) obligatorias | Reglas informales | Todo lo ejecuta una IA: las reglas deben ser explícitas y comprobables |
| 0007 | Licencia MIT | Apache-2.0 | La más simple y permisiva |

---

## 4. Estructura de ficheros

### 4.1 Árbol completo

Cada fichero lleva la tarea que lo crea (`T-X.Y`, ver [`TASKS.md`](TASKS.md)).

```text
Archifact/
├── README.md                          T-0.1
├── LICENSE                            T-0.1
├── CHANGELOG.md                       T-0.1
├── .gitignore                         T-0.1
├── CLAUDE.md                          T-0.2
├── CONTRIBUTING.md                    T-0.3
├── pyproject.toml                     T-2.1   Configuración de ruff y pytest
│
├── docs/
│   ├── PLAN.md                        (ya existe)
│   ├── TASKS.md                       (ya existe)
│   ├── CONVENTIONS.md                 (ya existe)
│   ├── GLOSSARY.md                    (ya existe)
│   ├── architecture-study.md          T-0.4
│   └── adr/
│       ├── 0000-template.md           T-0.5
│       └── 0001 … 0007                T-0.5   Un fichero por decisión de §3
│
├── skills/
│   ├── archifact/
│   │   ├── SKILL.md                   T-2.3
│   │   ├── references/
│   │   │   ├── workflow/
│   │   │   │   ├── 1-interview.md     T-2.4   Drivers, preguntas y plantilla del perfil
│   │   │   │   ├── 2-decision.md      T-2.5   Método de decisión y matriz
│   │   │   │   └── 3-report.md        T-2.6   Plantilla del informe
│   │   │   ├── architectures/
│   │   │   │   ├── _index.md          T-3.1
│   │   │   │   ├── _template.md       T-0.6
│   │   │   │   ├── deployment/        T-3.1, T-3.2   7 fichas
│   │   │   │   ├── code/              T-3.3          8 fichas
│   │   │   │   └── frontend/          T-3.3          5 fichas
│   │   │   ├── stacks/
│   │   │   │   ├── _index.md          T-3.1
│   │   │   │   ├── _template.md       T-0.6
│   │   │   │   └── *.md               T-3.1, T-3.4   8 fichas
│   │   │   └── technologies/
│   │   │       ├── _index.md          T-3.1
│   │   │       ├── _template.md       T-0.6
│   │   │       └── *.md               T-3.1, T-3.5   7 fichas
│   │   ├── assets/
│   │   │   ├── adr-template.md        T-2.6   ADR que la skill rellena para el usuario
│   │   │   └── c4-mermaid-template.md T-2.6
│   │   └── evals/
│   │       └── <caso>/                T-1.1, T-1.2   14 casos (25 en T-4.4)
│   │           ├── prompt.md
│   │           ├── case.yaml
│   │           └── graders/NN-*.md
│   └── archifact-workspace/           (no va a git) Resultados de los evals
│
├── tests/
│   └── trigger-queries.json           T-5.1
│
├── tools/
│   ├── requirements.txt               T-2.1
│   ├── validate_references.py         T-2.2
│   ├── check_freshness.py             T-6.1
│   └── tests/
│       ├── fixtures/                  T-2.2
│       ├── test_validate_references.py T-2.2
│       └── test_check_freshness.py    T-6.1
│
├── .github/
│   ├── workflows/validate.yml         T-6.2
│   ├── workflows/freshness.yml        T-6.2
│   ├── ISSUE_TEMPLATE/                T-6.3   new-stack.md, knowledge-update.md, wrong-recommendation.md
│   └── pull_request_template.md       T-6.3
│
└── .claude-plugin/
    ├── plugin.json                    T-7.1
    └── marketplace.json               T-7.1
```

### 4.2 Lista exacta de fichas

| Carpeta | Fichas (`id`) |
|---|---|
| `architectures/deployment/` (7) | `layered-monolith`, `modular-monolith`, `microservices`, `serverless`, `event-driven`, `microkernel`, `pipes-and-filters` |
| `architectures/code/` (8) | `layered`, `hexagonal`, `clean-onion`, `ddd`, `vertical-slice`, `cqrs`, `event-sourcing`, `mvc-mvvm-family` |
| `architectures/frontend/` (5) | `rendering-strategies`, `feature-sliced-design`, `state-management`, `micro-frontends`, `bff` |
| `stacks/` (8) | `react`, `nextjs`, `angular`, `vue-nuxt`, `django`, `fastapi`, `spring-boot`, `nestjs` |
| `technologies/` (7) | `databases`, `messaging`, `caching`, `auth`, `hosting-deploy`, `observability`, `testing` |

**Total:** 35 fichas.

---

## 5. Especificación de la skill

### 5.1 `SKILL.md`

**Límite:** 250 líneas.

**Frontmatter**

```yaml
---
name: archifact
description: >
  Recomienda la arquitectura de software adecuada para un proyecto y la adapta al
  framework o lenguaje elegido (React, Next.js, Angular, Vue, Django, FastAPI,
  Spring Boot, NestJS). Devuelve la estructura de carpetas, las tecnologías
  sugeridas, los trade-offs y cuándo evolucionar, respetando las tecnologías que
  imponga el usuario. Úsala siempre que alguien describa un proyecto o app que va a
  construir y pregunte cómo estructurarlo, qué arquitectura o patrón usar
  (monolito, microservicios, hexagonal, clean, DDD, CQRS, MVVM, feature-sliced),
  qué stack elegir o cómo organizar las carpetas, aunque no diga "arquitectura".
---
```

**Secciones del cuerpo, en este orden**

| # | Sección | Contenido |
|---|---|---|
| 1 | Propósito | 3 frases como máximo |
| 2 | Principios | Tabla P1–P7 de [§2](#2-principios) |
| 3 | Flujo | Los 6 pasos de [§5.2](#52-flujo-de-la-skill), cada uno con el fichero que hay que leer |
| 4 | Casos especiales | Stack sin ficha, conocimiento caducado, petición fuera de alcance |
| 5 | Mapa de referencias | Tabla con cada carpeta de `references/` y cuándo se lee |

### 5.2 Flujo de la skill

| Paso | Acción | Fichero que lee | Resultado |
|---|---|---|---|
| 1 | Entrevistar | `workflow/1-interview.md` | Respuestas del usuario o supuestos |
| 2 | Crear el perfil | (el mismo) | Perfil con D01–D14 y las restricciones |
| 3 | Aplicar los filtros duros | `workflow/2-decision.md` | Arquitecturas candidatas |
| 4 | Puntuar | (el mismo) | Ranking por capa |
| 5 | Adaptar al stack | `architectures/<capa>/<id>.md` (1–3 fichas), `stacks/<id>.md`, `technologies/<id>.md` (0–2) | Carpetas, librerías y herramientas |
| 6 | Escribir el informe | `workflow/3-report.md` | El informe |

**Máximo de ficheros leídos por ejecución:** 10 (ver [CONVENTIONS §6.1](CONVENTIONS.md#61-contexto-de-la-skill-tokens)).

### 5.3 Drivers (contenido de `1-interview.md`)

**Reglas de la entrevista**
1. Los drivers marcados como **críticos** se preguntan si la descripción no los aclara.
2. Como máximo 5 preguntas por ronda y 2 rondas.
3. Cada pregunta ofrece un valor por defecto: "Si no lo sabes, supondré X".
4. Después de 2 rondas, los drivers que falten toman su valor por defecto y se listan en "Supuestos".

| ID | Driver | Pregunta | Valores posibles | Por defecto | Crítico |
|---|---|---|---|---|---|
| D01 | Tipo de producto | ¿Qué vas a construir? | web, API, web + API, datos/IA, escritorio | web + API | Sí |
| D02 | Complejidad del dominio | ¿Cuántas reglas de negocio tiene? | baja (sobre todo crear, leer, editar y borrar), media (flujos con estados), alta (muchas reglas cambiantes o varios subdominios) | media | Sí |
| D03 | Tamaño del equipo | ¿Cuántas personas programan? | 1–3, 4–10, 11–30, más de 30 | 1–3 | Sí |
| D04 | Stack conocido | ¿Qué lenguajes o frameworks domina el equipo? | lista libre | ninguno | No |
| D05 | Escala | ¿Cuántos usuarios a la vez esperas el primer año? | menos de 100, 100–10.000, más de 10.000 | menos de 100 | Sí |
| D06 | Plazo | ¿Cuándo necesitas la primera versión? | menos de 3 meses, 3–12 meses, más de 12 meses | 3–12 meses | Sí |
| D07 | Vida esperada | ¿Cuánto tiempo se usará el sistema? | menos de 1 año (prototipo), 1–5 años, más de 5 años | 1–5 años | No |
| D08 | Presupuesto de infraestructura | ¿Cuánto puedes gastar al mes en servidores? | menos de 50 €, 50–500 €, más de 500 € | menos de 50 € | No |
| D09 | Consistencia | ¿Es grave que un dato tarde unos segundos en actualizarse? | sí (consistencia fuerte), no (consistencia eventual) | sí | No |
| D10 | Tiempo real | ¿Hay que ver cambios al instante, como en un chat? | sí, no | no | No |
| D11 | Sin conexión | ¿Debe funcionar sin internet? | sí, no | no | No |
| D12 | Regulación | ¿Hay requisitos legales o de auditoría? | ninguna, auditoría, regulación estricta (finanzas, salud) | ninguna | No |
| D13 | Integraciones | ¿Con cuántos sistemas externos se conecta? | 0–2, 3–10, más de 10 | 0–2 | No |
| D14 | Volumen de datos | ¿Cuántos datos guardarás el primer año? | menos de 10 GB, 10 GB–1 TB, más de 1 TB | menos de 10 GB | No |

**Restricciones** (las fija el usuario; se aplican siempre)

| Tipo | Ejemplo |
|---|---|
| Tecnología impuesta | "Usa Angular" |
| Tecnología prohibida | "Nada de Java" |
| Arquitectura impuesta | "Quiero microservicios" |
| Proveedor de nube | "Solo Azure" |
| Presupuesto máximo | "Máximo 20 € al mes" |

### 5.4 Método de decisión (contenido de `2-decision.md`)

Para **cada capa** (despliegue, código y frontend si D01 incluye web):

1. **Filtro duro.** Descarta toda arquitectura que incumpla una restricción.
2. **Encaje.** Para cada driver, busca en la matriz el encaje (0–3) de la arquitectura con el valor del driver.
3. **Peso.** Cada driver pesa 1; los críticos pesan 2; los que el usuario marque como prioritarios pesan 3.
4. **Puntuación.** `puntuación = suma de (peso × encaje)` sobre todos los drivers.
5. **Desempate.** Si la diferencia entre las dos primeras es ≤ 10 % de la mayor, gana la de menor complejidad (P2).
6. **Arquitectura impuesta.** Si el usuario impone una, se usa esa. La ganadora por puntuación aparece en "Alternativas" con su puntuación, y el coste de la impuesta aparece en "Riesgos".

**Formato de la matriz:** una tabla por capa. Las filas son los valores de los drivers (por ejemplo, "D03 = 1–3") y las columnas son las arquitecturas. Cada celda contiene un número de 0 a 3. La matriz se rellena en la tarea T-3.6.

### 5.5 Informe de salida (contenido de `3-report.md`)

**Límite:** 300 líneas. Las secciones van siempre en este orden:

| # | Sección | Contenido |
|---|---|---|
| 1 | Recomendación | 3 líneas: la arquitectura de cada capa y el stack |
| 2 | Perfil del proyecto | Tabla D01–D14 con su valor y su origen (`usuario` o `supuesto`) |
| 3 | Supuestos | Lista de los valores supuestos |
| 4 | Arquitectura por capa | Para cada capa: la elegida, por qué (los 3 drivers que más pesan) y su complejidad (1–5) |
| 5 | Puntuaciones | Tabla con las 3 primeras de cada capa |
| 6 | Alternativas descartadas | Cada una con el motivo en una frase |
| 7 | Estructura de carpetas | Árbol con un comentario de una línea por carpeta |
| 8 | Tecnologías | Tabla: necesidad, tecnología, etiqueta `[IMPUESTA]` o `[SUGERIDA]`, alternativa |
| 9 | Hacer cumplir la arquitectura | La herramienta y la regla concreta (por ejemplo, import-linter) |
| 10 | Rendimiento | 3 a 5 pautas de la ficha del stack |
| 11 | Evolución | Señales medibles y la arquitectura siguiente |
| 12 | Riesgos y avisos | Conflictos con restricciones y fichas caducadas |
| 13 | Diagrama C4 | Mermaid: contexto y contenedores |
| 14 | Términos usados | Cada término técnico del informe, con una línea de definición |
| 15 | ADR | Solo si el usuario lo pide; se rellena desde `assets/adr-template.md` |

### 5.6 Plantillas de fichas (se crean en T-0.6)

**Arquitectura** (`architectures/_template.md`, máximo 120 líneas)

```markdown
---
id: modular-monolith            # igual al nombre del fichero
name: Monolito modular
layer: deployment               # deployment | code | frontend
complexity: 2                   # 1-5 (ver glosario)
team_size: "1-30"
last_reviewed: 2026-11-25       # AAAA-MM-DD
sources:                        # mínimo 1 fuente fiable
  - https://...
related: [layered-monolith, microservices]   # ids existentes
evolves_to: [microservices]                  # ids existentes o []
---
# Monolito modular
## Qué es                       (2–3 frases)
## Cuándo usarla                (lista de condiciones medibles)
## Cuándo evitarla              (lista de condiciones medibles)
## Ventajas e inconvenientes    (tabla de 2 columnas)
## Errores frecuentes           (3–5)
## Combina bien con             (enlaces a otras fichas)
## Señales para evolucionar     (señal medible → arquitectura siguiente)
## Hacer cumplir los límites    (herramienta por ecosistema)
```

**Stack** (`stacks/_template.md`, máximo 200 líneas)

```markdown
---
id: fastapi
name: FastAPI
language: python
kind: backend                   # frontend | backend | fullstack
versions: "<versión estable al escribir la ficha>"
last_reviewed: 2026-11-25
idiomatic_architectures: [layered, hexagonal, vertical-slice]   # ids existentes
sources:                        # mínimo 1: documentación oficial
  - https://...
---
# FastAPI
## Qué impone el framework y qué deja libre
## Qué arquitectura usar según el tamaño   (tabla: D03/D02 → arquitectura)
## Estructura de carpetas                  (un árbol por arquitectura idiomática)
## Equivalencias                           (caso de uso, repositorio, inyección de dependencias en este stack)
## Librerías por necesidad                 (tabla: necesidad, recomendada, alternativa)
## Rendimiento y optimización              (3–5 problemas y cómo evitarlos)
## Hacer cumplir los límites               (herramienta y regla de ejemplo)
## Errores frecuentes                      (3–5)
```

**Tecnología** (`technologies/_template.md`, máximo 150 líneas)

```markdown
---
id: databases
name: Bases de datos
last_reviewed: 2026-11-25
sources:
  - https://...
---
# Bases de datos
## Tipos                         (tabla: tipo, cuándo usarlo, ejemplos)
## Cómo elegir                   (reglas según los drivers D05, D09, D14)
## Opciones por stack            (tabla: stack → librería o driver)
## Errores frecuentes            (3–5)
```

---

## 6. Alcance de la versión 1.0

| Incluido | Cantidad |
|---|---|
| Arquitecturas de despliegue y de código | 15 |
| Patrones de frontend | 5 |
| Stacks | 8 (ver [§4.2](#42-lista-exacta-de-fichas)) |
| Áreas de tecnología | 7 |
| Casos de prueba | 25 |

**Excluido (versión 1.x):** móvil (Flutter, Android, iOS, React Native), datos e IA (RAG, pipelines), .NET, Go, Rails, Laravel, Express, Flask y la detección automática del stack.
**Excluido (versión 2.0):** el servidor MCP.

---

## 7. Casos de prueba y criterios de éxito

### 7.1 Casos iniciales (14)

Cada caso es una carpeta en `skills/archifact/evals/` con el formato que leen `skill-creator` y `claude plugin eval`.

| # | Caso | Resultado correcto |
|---|---|---|
| 1 | `small-shop-django-react` | Monolito (por capas o modular) con Django y React; sin microservicios ni CQRS |
| 2 | `internal-crud-dashboard` | Monolito por capas; complejidad ≤ 2 |
| 3 | `static-landing-page` | Generación estática (SSG) sin backend |
| 4 | `b2b-saas-multitenant` | Monolito modular con DDD y aislamiento por tenant (cada cliente empresa con sus datos separados) |
| 5 | `realtime-chat` | Event-driven con WebSockets |
| 6 | `fintech-ledger-audit` | Hexagonal; event sourcing **solo** en el módulo contable |
| 7 | `large-org-many-teams` | Microservicios justificados con D03 > 30 |
| 8 | `imposed-stack-angular-spring` | Usa Angular y Spring Boot; las carpetas siguen esas fichas |
| 9 | `user-asks-microservices-solo-dev` | Usa microservicios (impuesto), muestra el monolito modular en "Alternativas" y explica el coste en "Riesgos" |
| 10 | `vague-description-asks-questions` | Pregunta antes de recomendar; no entrega el informe en la primera respuesta |
| 11 | `high-traffic-public-api-fastapi` | Hexagonal o vertical slice, con caché y escalado horizontal |
| 12 | `nextjs-content-plus-app` | Renderizado mixto (SSG/ISR para el contenido, SSR/RSC para la app) |
| 13 | `unsupported-stack-elixir` | Dice que no tiene ficha de Elixir y aplica los principios generales |
| 14 | `legacy-monolith-evolution` | Migración gradual (patrón strangler fig: sustituir el sistema por partes); nada de reescribirlo entero |

### 7.2 Ejemplo de caso completo

`evals/small-shop-django-react/prompt.md`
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

`evals/small-shop-django-react/case.yaml`
```yaml
schema_version: "1.1"
name: small-shop-django-react
expected_outcome: |
  Recomienda un monolito (por capas o modular) con Django y React. No recomienda
  microservicios, CQRS ni event sourcing. Incluye la estructura de carpetas con
  apps de Django y la de React. Indica al menos una señal medible para evolucionar.
```

`evals/small-shop-django-react/graders/` (un fichero por afirmación)
```text
01-recommends-monolith.md     Recomienda un monolito (por capas o modular) como arquitectura de despliegue.
02-no-overengineering.md      No recomienda microservicios, CQRS ni event sourcing.
03-django-folder-structure.md Incluye una estructura de carpetas con apps de Django.
04-uses-known-stack.md        Usa Django y React como stack principal.
05-evolution-signal.md        Indica al menos una señal medible para evolucionar la arquitectura.
06-report-sections.md         El informe contiene las secciones 1 a 14 de 3-report.md, en orden.
07-terms-defined.md           Cada término técnico del informe aparece en "Términos usados".
08-max-ten-references.md      La ejecución lee como máximo 10 ficheros de references/.
```

Los graders 06, 07 y 08 son comunes: **DEBEN** estar en todos los casos que entregan informe.

### 7.3 Criterios de éxito para publicar la versión 1.0

| Métrica | Cómo se calcula | Objetivo |
|---|---|---|
| Acierto con la skill | Graders que pasan ÷ graders totales, media de 3 ejecuciones por caso | ≥ 85 % |
| Mejora frente al baseline | Acierto con la skill − acierto sin la skill | ≥ 25 puntos |
| Sobreingeniería | Casos 1, 2, 3 y 4 con alguna arquitectura de complejidad ≥ 4 que el usuario no haya pedido | 0 casos |
| Respeto de restricciones | Casos 8 y 9 que usan lo impuesto | 100 % |
| Preguntas ante descripciones vagas | El caso 10 pregunta antes de recomendar | 100 % |
| Activación | Aciertos en el conjunto reservado de `tests/trigger-queries.json` | ≥ 90 % |
| Tokens | Media de tokens por ejecución frente a la versión anterior | ≤ +15 % |

---

## 8. Fases

El detalle de cada tarea está en [`TASKS.md`](TASKS.md).

| Fase | Nombre | Versión al terminar | 🛑 Revisión humana |
|---|---|---|---|
| 0 | Cimientos | — | No |
| 1 | Casos de prueba | — | Sí: aprobar los resultados correctos de los 14 casos |
| 2 | Esqueleto de la skill y validador | 0.1.0-alpha | No |
| 3 | Contenido | 0.1.0 | Sí: aprobar las 3 fichas piloto |
| 4 | Evaluación | 0.2.0 | Sí: revisar los resultados en el visor |
| 5 | Activación | 0.2.1 | Sí: aprobar las consultas de activación |
| 6 | Mantenimiento automatizado | 0.3.0 | No |
| 7 | Distribución | 1.0.0 | Sí: aprobar la publicación |
| 8 | Ampliación | 1.x | Plan aparte |
| 9 | Servidor MCP | 2.0.0 | Plan aparte |

---

## 9. Mantenimiento

El proceso completo va en `CONTRIBUTING.md` (tarea T-0.3). Resumen:

### 9.1 Versionado (SemVer)
| Sube | Cuándo | Ejemplo |
|---|---|---|
| MAYOR | Cambia el flujo o el formato del informe | Una sección nueva en el informe |
| MENOR | Se añade una ficha | Ficha de `dotnet` |
| PARCHE | Se corrige o actualiza una ficha existente | Nueva versión de Django en `django.md` |

### 9.2 Revisiones periódicas
| Qué | Cada cuánto |
|---|---|
| Fichas de stack | 90 días |
| Fichas de tecnología | 180 días |
| Fichas de arquitectura | 365 días |
| Todos los evals | En cada versión MENOR o MAYOR |

### 9.3 Receta: añadir un stack
1. Copia `stacks/_template.md` a `stacks/<id>.md`.
2. Rellénalo consultando la documentación oficial y cítala en `sources`.
3. Añádelo a `stacks/_index.md`.
4. Crea al menos 1 caso de prueba que lo use.
5. Ejecuta `python tools/validate_references.py` sin errores.
6. Ejecuta los evals y comprueba que el acierto no baja.
7. Añade la línea al CHANGELOG y sube la versión MENOR.

### 9.4 Receta: corregir una recomendación errónea
1. Abre un issue con la plantilla `wrong-recommendation`.
2. Crea un caso de prueba que reproduzca el error y comprueba que falla.
3. Corrige la ficha o la matriz.
4. Ejecuta los evals hasta que el caso pase sin romper otros.
5. Publica la corrección como versión PARCHE.

---

## 10. Riesgos

| Riesgo | Señal de que ocurre | Mitigación |
|---|---|---|
| Sobreingeniería | Falla la métrica de sobreingeniería | Principio P2, desempate por complejidad y casos 1–4 |
| Conocimiento desactualizado | Fichas con más de 365 días sin revisar | `check_freshness.py`, workflow mensual y aviso en el informe |
| Contexto demasiado grande | Los tokens suben más de un 15 % | Límites de líneas y máximo de 10 ficheros por ejecución |
| Respuestas distintas para el mismo proyecto | Acierto distinto entre las 3 ejecuciones de un caso | Matriz de decisión explícita; motor determinista en la versión 2.0 |
| La skill no se activa | Activación < 90 % | Optimización de la descripción en la fase 5 |
| La IA inventa contenido | Fichas sin fuentes o con datos incorrectos | `sources` obligatorio y revisión humana de las fichas piloto |
| La IA interpreta mal una tarea | El entregable no cumple "Hecho cuando" | Tarjetas de tarea cerradas y regla de parar y preguntar (TASKS §1) |
