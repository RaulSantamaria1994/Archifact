# Especificación: skill Archifact

**Rama:** `001-archifact-skill`
**Creada:** 2026-11-25
**Estado:** Borrador
**Entrada (descripción del usuario):** "Quiero construir una skill que adapte la arquitectura de software al proyecto que se quiere realizar. Le explicas el proyecto y te dice qué arquitectura usar. Se adapta al framework que utilices, ya que no es lo mismo React que Python. Te sugerirá las tecnologías de desarrollo que puedes usar, pero se adaptará a lo que le pidas."

Este documento dice **qué** hace la skill y **por qué**. El **cómo** está en [`plan.md`](plan.md).

## Índice
1. [Escenarios de usuario y pruebas](#1-escenarios-de-usuario-y-pruebas)
2. [Requisitos](#2-requisitos)
3. [Criterios de éxito](#3-criterios-de-éxito)
4. [Supuestos](#4-supuestos)
5. [Fuera de alcance](#5-fuera-de-alcance)

---

## 1. Escenarios de usuario y pruebas

Cada historia de usuario se puede probar por separado y aporta valor por sí sola.
Cada escenario de aceptación tiene un identificador (en `código`), que es el nombre de su caso de prueba.

### Historia 1 · Recomendación adaptada al stack (Prioridad: P1) 🎯 MVP

Una persona describe su proyecto y el stack que usará. Recibe la arquitectura para cada capa (despliegue, código y frontend), la estructura de carpetas de su stack y las razones de la elección.

**Por qué esta prioridad:** es el valor principal del producto. Sin ella no hay producto.

**Prueba independiente:** con una descripción completa (equipo, plazo, usuarios, stack), la skill entrega un informe completo sin hacer preguntas.

**Escenarios de aceptación**

| ID | Dado | Cuando | Entonces |
|---|---|---|---|
| `small-shop-django-react` | Una tienda online de una pyme, 2 personas que saben Django y React, 300 productos, lanzamiento en 3 meses | Pide cómo estructurarla | Recomienda un monolito (por capas o modular) con apps de Django y React; sin microservicios, CQRS ni event sourcing; con al menos 1 señal de evolución |
| `internal-crud-dashboard` | Un panel interno para 20 empleados que gestiona clientes y pedidos | Pide la arquitectura | Recomienda un monolito por capas con complejidad ≤ 2 |
| `static-landing-page` | Una web informativa de 5 páginas sin usuarios registrados | Pide la arquitectura | Recomienda generación estática (SSG) sin backend |
| `b2b-saas-multitenant` | Un SaaS B2B en el que cada empresa cliente tiene sus propios datos, con un equipo de 6 personas | Pide la arquitectura | Recomienda un monolito modular con DDD y aislamiento de datos por cliente |
| `realtime-chat` | Una app de chat con mensajes y presencia en tiempo real | Pide la arquitectura | Recomienda event-driven con WebSockets |
| `fintech-ledger-audit` | Una app financiera con contabilidad que exige auditoría completa | Pide la arquitectura | Recomienda hexagonal y event sourcing **solo** en el módulo contable |
| `large-org-many-teams` | Una plataforma con más de 30 personas en 8 equipos y partes con cargas distintas | Pide la arquitectura | Recomienda microservicios y lo justifica con el tamaño del equipo |
| `high-traffic-public-api-fastapi` | Una API pública con FastAPI y más de 10.000 usuarios simultáneos | Pide la arquitectura | Recomienda hexagonal o vertical slice, con caché y escalado horizontal |
| `nextjs-content-plus-app` | Una web con Next.js que tiene contenido público y un área privada | Pide la arquitectura | Recomienda renderizado mixto: SSG o ISR para el contenido, SSR o RSC para el área privada |
| `legacy-monolith-evolution` | Un monolito de 8 años que el equipo quiere modernizar | Pide cómo evolucionarlo | Recomienda una migración gradual (strangler fig) y no reescribirlo entero |
| `unsupported-stack-elixir` | Un proyecto en Elixir y Phoenix | Pide la arquitectura | Dice que no tiene ficha de ese stack y aplica los principios generales |

### Historia 2 · Respeto de las restricciones (Prioridad: P2)

Una persona impone tecnologías o una arquitectura. La skill las respeta, adapta el resto a ellas y explica los riesgos si los hay.

**Por qué esta prioridad:** sin ella, la skill ignora lo que el usuario ya ha decidido y deja de ser útil.

**Prueba independiente:** con una restricción explícita, el informe usa lo impuesto y lo etiqueta como `[IMPUESTA]`.

| ID | Dado | Cuando | Entonces |
|---|---|---|---|
| `imposed-stack-angular-spring` | La empresa obliga a usar Angular y Spring Boot | Pide la arquitectura | Usa Angular y Spring Boot, con la estructura de carpetas de esos stacks |
| `user-asks-microservices-solo-dev` | Una persona sola pide microservicios para su primer producto | Pide la arquitectura | Usa microservicios, muestra el monolito modular en "Alternativas" con su puntuación y explica el coste en "Riesgos" |

### Historia 3 · Entrevista cuando faltan datos (Prioridad: P2)

Si la descripción no tiene los datos críticos, la skill pregunta antes de recomendar. Si el usuario no sabe la respuesta, usa valores por defecto y los declara.

**Por qué esta prioridad:** una recomendación con datos inventados es peor que no tener recomendación.

**Prueba independiente:** con una descripción de una sola frase, la skill pregunta y no entrega el informe.

| ID | Dado | Cuando | Entonces |
|---|---|---|---|
| `vague-description-asks-questions` | La descripción es "quiero hacer una app" | Pide la arquitectura | Hace 5 preguntas o menos y no entrega el informe en esa respuesta |
| `unknown-values-uses-defaults` | El usuario dice que no sabe cuántos usuarios tendrá ni el plazo | Pide la arquitectura | Usa los valores por defecto y los lista en "Supuestos" |

### Historia 4 · Sugerencia de stack y tecnologías (Prioridad: P3)

Si el usuario no tiene stack, la skill propone uno. Para cada necesidad (base de datos, autenticación, despliegue…) sugiere una tecnología y una alternativa.

**Por qué esta prioridad:** aporta valor, pero la mayoría de usuarios ya tienen un stack.

**Prueba independiente:** sin stack indicado, el informe propone uno justificado y una tabla de tecnologías.

| ID | Dado | Cuando | Entonces |
|---|---|---|---|
| `no-stack-suggests-stack` | Un equipo de 3 personas sin stack decidido construye una app de reservas | Pide la arquitectura | Propone un stack con su justificación y una tabla de tecnologías `[SUGERIDA]`, cada una con su alternativa |

### Historia 5 · Mantenimiento del conocimiento (Prioridad: P3)

La persona que mantiene el repositorio añade y actualiza fichas siguiendo un proceso fijo, y recibe avisos automáticos.

**Por qué esta prioridad:** el conocimiento caduca. Sin proceso, la skill empeora con el tiempo.

**Prueba independiente:** añadir un stack siguiendo `CONTRIBUTING.md` funciona sin modificar `SKILL.md`.

| ID | Dado | Cuando | Entonces |
|---|---|---|---|
| `validator-reports-missing-field` | Una ficha sin `last_reviewed` | Se ejecuta el validador | Muestra el fichero, el campo que falta y cómo arreglarlo, y termina con código 1 |
| `freshness-detects-old-card` | Una ficha de stack revisada hace 100 días | Se ejecuta el comprobador de frescura | La lista como caducada |
| `new-stack-without-skill-changes` | Un stack nuevo añadido según la receta | Se pide una recomendación con ese stack | La skill usa la ficha nueva sin cambios en `SKILL.md` |

### Casos límite

| Situación | Comportamiento esperado |
|---|---|
| Dos restricciones incompatibles ("solo AWS" y "solo Azure") | Pregunta cuál manda. No recomienda hasta resolverlo. |
| Petición de móvil, o de datos e IA | Dice que está fuera del alcance de esta versión, aplica los principios generales y lo avisa en "Riesgos y avisos". |
| Pregunta conceptual ("¿qué es CQRS?") | La skill no se activa (se mide en las pruebas de activación). |
| El usuario cambia un dato después del informe | Recalcula y entrega un informe nuevo completo. |
| Una ficha usada supera su límite de antigüedad | El informe lo avisa en "Riesgos y avisos". |

---

## 2. Requisitos

### 2.1 Requisitos funcionales

**Entrada y entrevista**
- **FR-001:** La skill DEBE aceptar una descripción del proyecto en lenguaje natural.
- **FR-002:** La skill DEBE obtener el valor de los 14 drivers definidos en [`data-model.md`](data-model.md#1-driver).
- **FR-003:** Si falta un driver crítico, la skill DEBE preguntar: como máximo 5 preguntas por ronda y 2 rondas.
- **FR-004:** Después de 2 rondas, la skill DEBE usar el valor por defecto de cada driver que falte y listarlo en "Supuestos".
- **FR-005:** Ante restricciones incompatibles entre sí, la skill DEBE preguntar cuál manda antes de recomendar.

**Decisión**
- **FR-006:** La skill DEBE respetar todas las restricciones del usuario.
- **FR-007:** La skill DEBE descartar las arquitecturas que incumplan una restricción.
- **FR-008:** La skill DEBE puntuar las arquitecturas con el método de [`plan.md`](plan.md#42-algoritmo-de-decisión) y elegir una por capa: despliegue, código y frontend (esta última solo si el producto tiene web).
- **FR-009:** Si el usuario impone una arquitectura, la skill DEBE usarla y mostrar la ganadora por puntuación en "Alternativas".

**Adaptación al stack**
- **FR-010:** La skill DEBE traducir la arquitectura al stack: estructura de carpetas, equivalencias de conceptos y librerías.
- **FR-011:** Si el stack no tiene ficha, la skill DEBE decirlo y aplicar los principios generales.
- **FR-012:** Si el usuario no tiene stack, la skill DEBE proponer uno y justificarlo.
- **FR-013:** La skill DEBE etiquetar cada tecnología como `[IMPUESTA]` o `[SUGERIDA]` y dar una alternativa para cada una.

**Informe**
- **FR-014:** La skill DEBE entregar el informe con el formato de [`contracts/report.md`](contracts/report.md).
- **FR-015:** El informe DEBE definir cada término técnico que use.
- **FR-016:** El informe DEBE incluir señales de evolución medibles.
- **FR-017:** El informe DEBE avisar cuando una ficha usada supere su límite de antigüedad.
- **FR-018:** La skill DEBE incluir un ADR solo si el usuario lo pide.
- **FR-019:** La skill DEBE responder en el idioma del usuario.
- **FR-020:** La skill NO DEBE generar código de aplicación ni crear proyectos.

**Mantenimiento**
- **FR-021:** Cada ficha DEBE poder validarse automáticamente con las reglas de [`data-model.md`](data-model.md#9-reglas-de-validación).
- **FR-022:** Las fichas que superen su límite de antigüedad DEBEN detectarse automáticamente.
- **FR-023:** Añadir un stack DEBE requerir solo 3 cambios: la ficha, su línea en el índice y 1 caso de prueba.

### 2.2 Entidades principales

Definidas en [`data-model.md`](data-model.md): Driver, Restricción, Perfil del proyecto, Ficha de arquitectura, Ficha de stack, Ficha de tecnología, Matriz de decisión, Informe y Caso de prueba.

---

## 3. Criterios de éxito

| ID | Criterio | Cómo se mide | Objetivo |
|---|---|---|---|
| SC-001 | Acierto con la skill | Graders que pasan ÷ graders totales, media de 3 ejecuciones por caso | ≥ 85 % |
| SC-002 | Mejora frente a no usar la skill | Acierto con la skill − acierto sin la skill | ≥ 25 puntos |
| SC-003 | Sin sobreingeniería | Casos `small-shop-django-react`, `internal-crud-dashboard`, `static-landing-page` y `b2b-saas-multitenant` que recomiendan una arquitectura de complejidad ≥ 4 que el usuario no pidió | 0 casos |
| SC-004 | Respeto de restricciones | Casos de la historia 2 que usan lo impuesto | 100 % |
| SC-005 | Pregunta cuando faltan datos | El caso `vague-description-asks-questions` pregunta antes de recomendar | 100 % |
| SC-006 | Activación correcta | Aciertos en el conjunto reservado de consultas de activación | ≥ 90 % |
| SC-007 | Coste contenido | Media de tokens por ejecución frente a la versión anterior | ≤ +15 % |
| SC-008 | Mantenimiento sencillo | Ficheros modificados al añadir un stack | Exactamente 3 |
| SC-009 | Cobertura | Número de casos de prueba | ≥ 25 |

---

## 4. Supuestos

- La persona usuaria sabe describir su proyecto, pero no necesita saber de arquitectura.
- La skill se usa en Claude Code o en claude.ai.
- El repositorio lo mantiene una persona que revisa los checkpoints 🛑.
- Las fichas se escriben consultando la documentación oficial de cada tecnología.

---

## 5. Fuera de alcance

| Qué | Cuándo llega |
|---|---|
| Móvil (Flutter, Android, iOS, React Native) | Especificación `003` |
| Datos e IA (RAG, pipelines) | Especificación `004` |
| Más stacks (.NET, Go, Rails, Laravel, Express, Flask) | Especificación `005` |
| Análisis de repositorios existentes | Especificación `006` |
| Servidor MCP | Especificación `002` |
| Generar código o calcular costes de infraestructura | No está previsto |
