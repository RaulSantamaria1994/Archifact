# Modelo de datos: skill Archifact

Entidades que maneja la skill, sus campos y sus reglas de validación.
El formato exacto de cada fichero está en [`contracts/`](contracts/).

## Índice
1. [Driver](#1-driver)
2. [Restricción](#2-restricción)
3. [Perfil del proyecto](#3-perfil-del-proyecto)
4. [Fichas](#4-fichas)
5. [Matriz de decisión](#5-matriz-de-decisión)
6. [Puntuación](#6-puntuación)
7. [Informe](#7-informe)
8. [Caso de prueba](#8-caso-de-prueba)
9. [Reglas de validación](#9-reglas-de-validación)
10. [Relaciones](#10-relaciones)

---

## 1. Driver

Característica del proyecto que influye en la decisión. Hay 14.
Un driver **crítico** se pregunta si la descripción no lo aclara.

| ID | Driver | Pregunta | Valores posibles | Por defecto | Crítico |
|---|---|---|---|---|---|
| D01 | Tipo de producto | ¿Qué vas a construir? | web, API, web + API, escritorio | web + API | Sí |
| D02 | Complejidad del dominio | ¿Cuántas reglas de negocio tiene? | baja (sobre todo crear, leer, editar y borrar), media (flujos con estados), alta (muchas reglas cambiantes o varios subdominios) | media | Sí |
| D03 | Tamaño del equipo | ¿Cuántas personas programan? | 1–3, 4–10, 11–30, más de 30 | 1–3 | Sí |
| D04 | Stack conocido | ¿Qué lenguajes o frameworks domina el equipo? | lista libre | ninguno | No |
| D05 | Escala | ¿Cuántos usuarios a la vez esperas el primer año? | menos de 100, 100–10.000, más de 10.000 | menos de 100 | Sí |
| D06 | Plazo | ¿Cuándo necesitas la primera versión? | menos de 3 meses, 3–12 meses, más de 12 meses | 3–12 meses | Sí |
| D07 | Vida esperada | ¿Cuánto tiempo se usará? | menos de 1 año, 1–5 años, más de 5 años | 1–5 años | No |
| D08 | Presupuesto de infraestructura | ¿Cuánto puedes gastar al mes en servidores? | menos de 50 €, 50–500 €, más de 500 € | menos de 50 € | No |
| D09 | Consistencia | ¿Es grave que un dato tarde unos segundos en actualizarse? | sí (fuerte), no (eventual) | sí | No |
| D10 | Tiempo real | ¿Hay que ver cambios al instante, como en un chat? | sí, no | no | No |
| D11 | Sin conexión | ¿Debe funcionar sin internet? | sí, no | no | No |
| D12 | Regulación | ¿Hay requisitos legales o de auditoría? | ninguna, auditoría, estricta (finanzas, salud) | ninguna | No |
| D13 | Integraciones | ¿Con cuántos sistemas externos se conecta? | 0–2, 3–10, más de 10 | 0–2 | No |
| D14 | Volumen de datos | ¿Cuántos datos guardarás el primer año? | menos de 10 GB, 10 GB–1 TB, más de 1 TB | menos de 10 GB | No |

---

## 2. Restricción

Algo que el usuario impone. La skill siempre la respeta.

| Campo | Tipo | Valores |
|---|---|---|
| `type` | texto | `tecnología-impuesta`, `tecnología-prohibida`, `arquitectura-impuesta`, `proveedor`, `presupuesto-máximo` |
| `value` | texto | Lo que dice el usuario. Ejemplo: "Angular" |

**Regla:** si dos restricciones son incompatibles, la skill pregunta cuál manda (FR-005).

---

## 3. Perfil del proyecto

Resultado de la entrevista. Es la entrada del algoritmo de decisión.

| Campo | Tipo | Descripción |
|---|---|---|
| `drivers` | lista de 14 | Cada elemento tiene `id`, `value` y `origin` (`usuario` o `supuesto`) |
| `priorities` | lista de ids | Drivers que el usuario marca como prioritarios (peso 3) |
| `constraints` | lista de Restricción | Puede estar vacía |
| `stack` | id de stack, texto libre o vacío | Vacío si el usuario no tiene stack |

**Ciclo de vida:** `incompleto` (faltan drivers críticos) → `completo` (todos tienen valor) → `usado` (ya hay informe).
Si el usuario cambia un dato, el perfil vuelve a `completo` y se genera un informe nuevo.

---

## 4. Fichas

Ficheros de conocimiento. Hay 3 tipos y su formato está en `contracts/`.

| Tipo | Carpeta | Contrato | Límite de antigüedad |
|---|---|---|---|
| Arquitectura | `references/architectures/<capa>/` | [ARCHITECTURE-CARD.md](contracts/ARCHITECTURE-CARD.md) | 365 días |
| Stack | `references/stacks/` | [STACK-CARD.md](contracts/STACK-CARD.md) | 90 días |
| Tecnología | `references/technologies/` | [TECHNOLOGY-CARD.md](contracts/TECHNOLOGY-CARD.md) | 180 días |

### 4.1 Lista exacta de fichas (`id`)

| Carpeta | Fichas |
|---|---|
| `architectures/deployment/` (7) | `layered-monolith`, `modular-monolith`, `microservices`, `serverless`, `event-driven`, `microkernel`, `pipes-and-filters` |
| `architectures/code/` (8) | `layered`, `hexagonal`, `clean-onion`, `ddd`, `vertical-slice`, `cqrs`, `event-sourcing`, `mvc-mvvm-family` |
| `architectures/frontend/` (5) | `rendering-strategies`, `feature-sliced-design`, `state-management`, `micro-frontends`, `bff` |
| `stacks/` (8) | `react`, `nextjs`, `angular`, `vue-nuxt`, `django`, `fastapi`, `spring-boot`, `nestjs` |
| `technologies/` (7) | `databases`, `messaging`, `caching`, `auth`, `hosting-deploy`, `observability`, `testing` |

**Total:** 35 fichas.

---

## 5. Matriz de decisión

Tabla que dice cuánto encaja cada arquitectura con cada valor de driver. Vive en `references/workflow/2-DECISION.md`.

| Elemento | Definición |
|---|---|
| Tablas | 3, una por capa: despliegue, código y frontend |
| Filas | Cada valor posible de D01–D14. Ejemplo: "D03 = 1–3" |
| Columnas | Los `id` de las arquitecturas de esa capa |
| Celdas | Entero de 0 a 3: 0 = no encaja, 1 = encaja con esfuerzo, 2 = encaja, 3 = encaje ideal |

**Regla de coherencia:** un 0 corresponde a una condición de "Cuándo evitarla" de la ficha; un 3, a una de "Cuándo usarla".

---

## 6. Puntuación

Se calcula en cada ejecución y no se guarda en ningún fichero.

| Campo | Tipo | Descripción |
|---|---|---|
| `architecture_id` | id | Arquitectura puntuada |
| `layer` | `deployment`, `code` o `frontend` | Capa |
| `score` | entero ≥ 0 | Σ (peso × encaje) |
| `discarded_by` | restricción o vacío | Si la descartó un filtro duro |

---

## 7. Informe

Respuesta final de la skill. Formato en [`contracts/REPORT.md`](contracts/REPORT.md).

---

## 8. Caso de prueba

Carpeta de `evals/` con un prompt y el resultado esperado. Formato en [`contracts/EVAL-CASE.md`](contracts/EVAL-CASE.md).
Cada caso corresponde a un escenario de aceptación de [`SPEC.md`](SPEC.md) con el mismo identificador.

---

## 9. Reglas de validación

Las aplica `tools/validate_references.py`. Cada regla tiene al menos 1 test.

| ID | Regla |
|---|---|
| V-01 | Cada ficha tiene todos los campos obligatorios del frontmatter de su contrato. |
| V-02 | El nombre del fichero es el `id` en mayúsculas más `.md`, y el `id` no se repite en todo `references/`. Ejemplo: `id: fastapi` → `FASTAPI.md`. |
| V-03 | `last_reviewed` tiene formato `AAAA-MM-DD` y no es una fecha futura. |
| V-04 | `sources` tiene al menos 1 URL que empieza por `https://`. |
| V-05 | Los ids de `related`, `evolves_to` e `idiomatic_architectures` existen. |
| V-06 | Cada ficha aparece en el `_INDEX.md` de su carpeta, y cada línea del índice apunta a una ficha que existe. |
| V-07 | Los enlaces Markdown internos apuntan a ficheros que existen. |
| V-08 | Cada fichero respeta su límite de líneas ([constitución §7](../../.specify/memory/CONSTITUTION.md#7-límites-medibles)). |
| V-09 | Cada caso de prueba tiene `prompt.md`, `case.yaml` y al menos 1 grader, y `name` es igual al nombre de la carpeta. |
| V-10 | La matriz de decisión no tiene celdas vacías ni `?`, y todas son enteros de 0 a 3. |
| V-11 | Todo fichero `.md` del repositorio tiene el nombre en mayúsculas, salvo las excepciones de la [constitución §5.1](../../.specify/memory/CONSTITUTION.md#51-nombres). |

**Salida del validador:** un error por línea con el formato de la [constitución §6.8](../../.specify/memory/CONSTITUTION.md#6-reglas-de-código-python). Código de salida `0` si no hay errores y `1` si los hay.

---

## 10. Relaciones

```mermaid
erDiagram
    PERFIL ||--|{ DRIVER : "tiene 14"
    PERFIL ||--o{ RESTRICCION : "tiene 0..n"
    PERFIL ||--o| STACK : "usa 0..1"
    MATRIZ ||--|{ ARQUITECTURA : "puntúa"
    ARQUITECTURA }o--o{ ARQUITECTURA : "related / evolves_to"
    STACK }o--|{ ARQUITECTURA : "idiomatic_architectures"
    INFORME ||--|| PERFIL : "se basa en"
    INFORME }o--|{ ARQUITECTURA : "recomienda 1 por capa"
    CASO_DE_PRUEBA ||--|| ESCENARIO : "comprueba"
```
