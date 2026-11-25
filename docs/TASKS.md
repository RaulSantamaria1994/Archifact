# Archifact · Tareas

Lista ordenada de tareas para construir la skill. La ejecuta una IA.
Lee antes [`PLAN.md`](PLAN.md) (qué y por qué) y [`CONVENTIONS.md`](CONVENTIONS.md) (reglas).

## Índice
1. [Protocolo de ejecución](#1-protocolo-de-ejecución)
2. [Formato de una tarea](#2-formato-de-una-tarea)
3. [Estado](#3-estado)
4. [Fase 0 · Cimientos](#fase-0--cimientos)
5. [Fase 1 · Casos de prueba](#fase-1--casos-de-prueba)
6. [Fase 2 · Esqueleto de la skill y validador](#fase-2--esqueleto-de-la-skill-y-validador)
7. [Fase 3 · Contenido](#fase-3--contenido)
8. [Fase 4 · Evaluación](#fase-4--evaluación)
9. [Fase 5 · Activación](#fase-5--activación)
10. [Fase 6 · Mantenimiento automatizado](#fase-6--mantenimiento-automatizado)
11. [Fase 7 · Distribución](#fase-7--distribución)

---

## 1. Protocolo de ejecución

La IA **DEBE** seguir estos pasos en cada tarea:

1. Lee `CLAUDE.md` (cuando exista), [`CONVENTIONS.md`](CONVENTIONS.md) y la tarjeta de la tarea.
2. Comprueba que todas las tareas de "Depende de" están marcadas como hechas en [§3](#3-estado). Si alguna no lo está, para.
3. Lee los ficheros de "Leer antes".
4. Crea o modifica **solo** los ficheros de "Crear o modificar". No añadas nada más.
5. Si algo es ambiguo, contradictorio o falta información: **para y pregunta a la persona**. No supongas.
6. Comprueba cada punto de "Hecho cuando". Desde T-2.2, ejecuta también `python tools/validate_references.py`.
7. Añade una línea al `CHANGELOG.md`, en `[Unreleased]`.
8. Marca la tarea como hecha en [§3](#3-estado).
9. Haz un commit con el mensaje `T-X.Y: <descripción en imperativo>`.
10. Si la tarea tiene 🛑, **para** hasta que la persona apruebe.

**Ramas:** una por fase (`fase-0-cimientos`, `fase-1-casos-de-prueba`, …), con una pull request al terminar la fase.

---

## 2. Formato de una tarea

```markdown
### T-X.Y · Título
- **Objetivo:** una frase.
- **Depende de:** tareas previas.
- **Leer antes:** ficheros.
- **Crear o modificar:** rutas exactas.
- **Pasos:** lista numerada.
- **Hecho cuando:** lista de comprobaciones verificables.
```

---

## 3. Estado

| Tarea | Título | Hecha |
|---|---|---|
| T-0.1 | Ficheros raíz | [ ] |
| T-0.2 | `CLAUDE.md` | [ ] |
| T-0.3 | `CONTRIBUTING.md` | [ ] |
| T-0.4 | Estudio de arquitecturas | [ ] |
| T-0.5 | ADR | [ ] |
| T-0.6 | Plantillas de fichas | [ ] |
| T-1.1 | Prompts y `case.yaml` de los 14 casos | [ ] |
| T-1.2 | Graders de los 14 casos | [ ] |
| T-1.3 | 🛑 Revisión de los casos | [ ] |
| T-2.1 | Configuración de Python | [ ] |
| T-2.2 | Validador | [ ] |
| T-2.3 | `SKILL.md` | [ ] |
| T-2.4 | `1-interview.md` | [ ] |
| T-2.5 | `2-decision.md` | [ ] |
| T-2.6 | `3-report.md` y assets | [ ] |
| T-3.1 | 🛑 Fichas piloto e índices | [ ] |
| T-3.2 | Fichas de despliegue | [ ] |
| T-3.3 | Fichas de código y frontend | [ ] |
| T-3.4 | Fichas de stack | [ ] |
| T-3.5 | Fichas de tecnología | [ ] |
| T-3.6 | Matriz de decisión | [ ] |
| T-3.7 | Validación del contenido | [ ] |
| T-4.1 | Primera ejecución de los evals | [ ] |
| T-4.2 | 🛑 Calificación y visor | [ ] |
| T-4.3 | Iteración hasta cumplir los criterios | [ ] |
| T-4.4 | Ampliar a 25 casos | [ ] |
| T-5.1 | 🛑 Consultas de activación | [ ] |
| T-5.2 | Optimizar la descripción | [ ] |
| T-6.1 | Comprobador de frescura | [ ] |
| T-6.2 | Workflows de GitHub | [ ] |
| T-6.3 | Plantillas de issues y PR | [ ] |
| T-7.1 | Manifiesto del plugin | [ ] |
| T-7.2 | Paquete `.skill` | [ ] |
| T-7.3 | 🛑 Publicar la versión 1.0.0 | [ ] |

---

## Fase 0 · Cimientos

### T-0.1 · Ficheros raíz
- **Objetivo:** crear los ficheros básicos del repositorio.
- **Depende de:** —
- **Leer antes:** `PLAN.md` §1 y §3.
- **Crear o modificar:** `README.md`, `LICENSE`, `CHANGELOG.md`, `.gitignore`.
- **Pasos:**
  1. `README.md` con estas secciones: Qué es, Estado, Instalación ("pendiente"), Documentación (enlaces a los 4 ficheros de `docs/`).
  2. `LICENSE` con el texto MIT, el año 2026 y el titular del repositorio.
  3. `CHANGELOG.md` en formato *Keep a Changelog*, con la sección `[Unreleased]`.
  4. `.gitignore` con: `skills/archifact-workspace/`, `__pycache__/`, `.venv/`, `*.skill`, `.ruff_cache/`, `.pytest_cache/`.
- **Hecho cuando:**
  - [ ] Existen los 4 ficheros.
  - [ ] `README.md` tiene 80 líneas o menos y las 4 secciones.

### T-0.2 · `CLAUDE.md`
- **Objetivo:** dar a la IA las instrucciones permanentes del repositorio.
- **Depende de:** T-0.1.
- **Leer antes:** `CONVENTIONS.md`, este fichero (§1).
- **Crear o modificar:** `CLAUDE.md`.
- **Pasos:**
  1. Escribe estas secciones: Qué es el proyecto (2 frases), Documentos obligatorios (enlaces), Protocolo (enlace a TASKS §1), Reglas clave (las 10 más importantes de CONVENTIONS, una línea cada una), Comandos (validar, lint, tests).
- **Hecho cuando:**
  - [ ] Tiene 80 líneas o menos.
  - [ ] No copia contenido de CONVENTIONS; solo resume y enlaza.

### T-0.3 · `CONTRIBUTING.md`
- **Objetivo:** documentar cómo se mantiene el proyecto.
- **Depende de:** T-0.1.
- **Leer antes:** `PLAN.md` §9.
- **Crear o modificar:** `CONTRIBUTING.md`.
- **Pasos:**
  1. Secciones: Versionado, Revisiones periódicas, Añadir un stack, Añadir una arquitectura, Corregir una recomendación, Ejecutar los evals.
  2. Pasa a ese fichero las recetas de PLAN §9.3 y §9.4, paso a paso.
- **Hecho cuando:**
  - [ ] Cada receta tiene pasos numerados y el comando exacto donde corresponda.

### T-0.4 · Estudio de arquitecturas
- **Objetivo:** dejar por escrito el material de partida para las fichas.
- **Depende de:** T-0.1.
- **Leer antes:** `PLAN.md` §4.2.
- **Crear o modificar:** `docs/architecture-study.md`.
- **Pasos:**
  1. Para cada una de las 20 arquitecturas y patrones de PLAN §4.2: definición (2 frases), cuándo usarla, cuándo evitarla y complejidad (1–5).
  2. Añade una tabla con los 8 stacks y su arquitectura idiomática.
- **Hecho cuando:**
  - [ ] Cubre los 20 `id` de arquitectura y los 8 stacks.
  - [ ] Tiene índice (más de 100 líneas).

### T-0.5 · ADR
- **Objetivo:** registrar las decisiones de PLAN §3.
- **Depende de:** T-0.1.
- **Leer antes:** `PLAN.md` §3.
- **Crear o modificar:** `docs/adr/0000-template.md` y `docs/adr/0001-…` a `docs/adr/0007-…`.
- **Pasos:**
  1. La plantilla tiene estas secciones: Estado, Contexto, Decisión, Alternativas, Consecuencias.
  2. Crea un ADR por cada fila de PLAN §3, con estado "Aceptado".
- **Hecho cuando:**
  - [ ] Existen 8 ficheros y cada uno tiene 40 líneas o menos.

### T-0.6 · Plantillas de fichas
- **Objetivo:** crear las 3 plantillas que seguirán todas las fichas.
- **Depende de:** T-0.1.
- **Leer antes:** `PLAN.md` §5.6.
- **Crear o modificar:** `skills/archifact/references/architectures/_template.md`, `.../stacks/_template.md`, `.../technologies/_template.md`.
- **Pasos:**
  1. Copia la estructura de PLAN §5.6.
  2. Debajo de cada encabezado, explica en una línea qué va en esa sección.
- **Hecho cuando:**
  - [ ] Las 3 plantillas tienen exactamente el frontmatter y los encabezados de PLAN §5.6.

---

## Fase 1 · Casos de prueba

### T-1.1 · Prompts y `case.yaml` de los 14 casos
- **Objetivo:** escribir la entrada y el resultado esperado de cada caso.
- **Depende de:** T-0.1.
- **Leer antes:** `PLAN.md` §7.1 y §7.2.
- **Crear o modificar:** `skills/archifact/evals/<caso>/prompt.md` y `case.yaml` para los 14 casos.
- **Pasos:**
  1. Escribe cada prompt como lo escribiría un usuario real: entre 2 y 6 frases, con detalles concretos (equipo, plazo, usuarios).
  2. El caso 10 tiene una sola frase vaga.
  3. Copia el bloque de configuración de PLAN §7.2 sin cambios.
  4. `expected_outcome` amplía la columna "Resultado correcto" de PLAN §7.1.
- **Hecho cuando:**
  - [ ] Existen 14 carpetas con los nombres de PLAN §7.1.
  - [ ] En cada `case.yaml`, `name` es igual al nombre de la carpeta y `schema_version` es `"1.1"`.

### T-1.2 · Graders de los 14 casos
- **Objetivo:** convertir cada resultado esperado en afirmaciones comprobables.
- **Depende de:** T-1.1.
- **Leer antes:** `PLAN.md` §7.2.
- **Crear o modificar:** `skills/archifact/evals/<caso>/graders/NN-*.md`.
- **Pasos:**
  1. Escribe de 4 a 8 graders por caso. Cada uno es una única afirmación que se puede comprobar.
  2. Añade los graders comunes 06, 07 y 08 de PLAN §7.2 en los casos que entregan informe (todos menos el 10).
  3. Usa el bloque `type: llm`, `focus: trace` y `weight: 1` en todos.
- **Hecho cuando:**
  - [ ] Todos los casos tienen entre 4 y 8 graders.
  - [ ] Ningún grader usa palabras vagas (CONVENTIONS §2.4).

### T-1.3 · 🛑 Revisión de los casos
- **Objetivo:** que una persona confirme que los resultados esperados son correctos.
- **Depende de:** T-1.2.
- **Leer antes:** —
- **Crear o modificar:** los casos que la persona pida cambiar.
- **Pasos:**
  1. Presenta una tabla con: caso, prompt resumido y `expected_outcome`.
  2. Aplica los cambios que pida la persona.
- **Hecho cuando:**
  - [ ] La persona escribe "aprobado".

---

## Fase 2 · Esqueleto de la skill y validador

### T-2.1 · Configuración de Python
- **Objetivo:** preparar el entorno de las herramientas.
- **Depende de:** T-0.1.
- **Leer antes:** `CONVENTIONS.md` §5.
- **Crear o modificar:** `pyproject.toml`, `tools/requirements.txt`.
- **Pasos:**
  1. `pyproject.toml`: `requires-python = ">=3.12"`, configuración de `ruff` (longitud de línea 100, reglas `E`, `F`, `I`, `B`, `UP`, `C90` con complejidad máxima 8) y de `pytest` (`testpaths = ["tools/tests"]`).
  2. `tools/requirements.txt`: `PyYAML`, `pytest` y `ruff`, con las versiones fijadas.
- **Hecho cuando:**
  - [ ] `pip install -r tools/requirements.txt` termina sin errores.
  - [ ] `ruff check .` se ejecuta.

### T-2.2 · Validador
- **Objetivo:** comprobar automáticamente que las fichas y los casos cumplen las reglas.
- **Depende de:** T-2.1, T-0.6, T-1.2.
- **Leer antes:** `CONVENTIONS.md` §3, §5 y §8; `PLAN.md` §5.6.
- **Crear o modificar:** `tools/validate_references.py`, `tools/tests/test_validate_references.py`, `tools/tests/fixtures/`.
- **Pasos:** el script comprueba que:
  1. Cada ficha tiene los campos obligatorios del frontmatter de su plantilla.
  2. `id` es igual al nombre del fichero y no se repite.
  3. `last_reviewed` tiene formato `AAAA-MM-DD`.
  4. `sources` tiene al menos 1 URL.
  5. Los `id` de `related`, `evolves_to` e `idiomatic_architectures` existen.
  6. Cada ficha aparece en el `_index.md` de su carpeta.
  7. Los enlaces Markdown internos apuntan a ficheros que existen.
  8. Cada fichero respeta su límite de líneas (CONVENTIONS §8).
  9. Cada caso de prueba tiene `prompt.md`, `case.yaml` y al menos 1 grader, y su `name` es igual al de la carpeta.
  10. Termina con código de salida `0` si todo está bien y `1` si hay errores. Imprime un error por línea con el formato de CONVENTIONS §5.2.9.
- **Hecho cuando:**
  - [ ] Hay al menos 1 test por comprobación (10 o más tests) y todos pasan.
  - [ ] `ruff check` y `ruff format --check` terminan sin avisos.
  - [ ] Ninguna función supera 30 líneas.

### T-2.3 · `SKILL.md`
- **Objetivo:** escribir el punto de entrada de la skill.
- **Depende de:** T-0.6.
- **Leer antes:** `PLAN.md` §2, §5.1 y §5.2.
- **Crear o modificar:** `skills/archifact/SKILL.md`.
- **Pasos:**
  1. Copia el frontmatter de PLAN §5.1.
  2. Escribe las 5 secciones de PLAN §5.1, en orden.
  3. En el flujo, cada paso nombra el fichero exacto que hay que leer.
  4. Explica el porqué de cada principio en una frase.
- **Hecho cuando:**
  - [ ] Tiene 250 líneas o menos.
  - [ ] Cada fichero mencionado existe o está planificado en PLAN §4.1.

### T-2.4 · `1-interview.md`
- **Objetivo:** definir la entrevista y el perfil.
- **Depende de:** T-2.3.
- **Leer antes:** `PLAN.md` §5.3.
- **Crear o modificar:** `skills/archifact/references/workflow/1-interview.md`.
- **Pasos:**
  1. Incluye las reglas de la entrevista, la tabla de drivers D01–D14 y la tabla de restricciones.
  2. Añade la plantilla del perfil del proyecto (tabla de driver, valor y origen, más la lista de restricciones).
  3. Pon 1 ejemplo: una descripción de usuario y el perfil que resulta.
- **Hecho cuando:**
  - [ ] Tiene 200 líneas o menos.
  - [ ] Los 14 drivers tienen pregunta, valores, valor por defecto y si son críticos.

### T-2.5 · `2-decision.md`
- **Objetivo:** definir el método de decisión.
- **Depende de:** T-2.4.
- **Leer antes:** `PLAN.md` §2 y §5.4.
- **Crear o modificar:** `skills/archifact/references/workflow/2-decision.md`.
- **Pasos:**
  1. Escribe los 6 pasos de PLAN §5.4.
  2. Crea la matriz vacía: una tabla por capa, con las columnas de los `id` de PLAN §4.2 y las filas de los valores de D01–D14. Las celdas se dejan como `?` y se rellenan en T-3.6.
  3. Pon 1 ejemplo completo de cálculo con 3 arquitecturas.
- **Hecho cuando:**
  - [ ] El ejemplo de cálculo da el mismo resultado si se repite a mano.
  - [ ] Tiene 200 líneas o menos. Si la matriz no cabe, va en `2b-decision-matrix.md` y `2-decision.md` enlaza a ella.

### T-2.6 · `3-report.md` y assets
- **Objetivo:** fijar el formato del informe.
- **Depende de:** T-2.3.
- **Leer antes:** `PLAN.md` §5.5.
- **Crear o modificar:** `skills/archifact/references/workflow/3-report.md`, `skills/archifact/assets/adr-template.md`, `skills/archifact/assets/c4-mermaid-template.md`.
- **Pasos:**
  1. `3-report.md`: las 15 secciones con su título exacto y una instrucción de una línea para cada una.
  2. Añade un informe de ejemplo corto para el caso `small-shop-django-react`.
  3. `adr-template.md`: las mismas secciones que `docs/adr/0000-template.md`.
  4. `c4-mermaid-template.md`: un diagrama de contexto y uno de contenedores, con huecos `<...>` para rellenar.
- **Hecho cuando:**
  - [ ] Cada fichero tiene 200 líneas o menos.
  - [ ] Los diagramas Mermaid de ejemplo se renderizan sin errores.

---

## Fase 3 · Contenido

**Reglas para todas las fichas**
- Sigue la plantilla al pie de la letra.
- Consulta la documentación oficial antes de escribir. **NO DEBES** escribir versiones ni librerías de memoria.
- Cita cada fuente en `sources`.
- Pon la fecha del día en `last_reviewed`.

### T-3.1 · 🛑 Fichas piloto e índices
- **Objetivo:** validar la calidad con 1 ficha de cada tipo antes de escribir el resto.
- **Depende de:** T-0.6, T-2.2.
- **Leer antes:** las 3 plantillas, `docs/architecture-study.md`, `CONVENTIONS.md` §2 y §6.3.
- **Crear o modificar:** `architectures/deployment/modular-monolith.md`, `stacks/fastapi.md`, `technologies/databases.md` y los 3 `_index.md`.
- **Pasos:**
  1. Escribe las 3 fichas.
  2. Crea los 3 `_index.md` con una tabla: `id`, nombre, una línea de descripción y enlace. De momento solo incluyen las fichas piloto.
  3. Presenta las 3 fichas a la persona.
- **Hecho cuando:**
  - [ ] El validador termina sin errores.
  - [ ] La persona escribe "aprobado". Sus correcciones se aplican también a las plantillas.

### T-3.2 · Fichas de despliegue
- **Objetivo:** completar `architectures/deployment/`.
- **Depende de:** T-3.1.
- **Leer antes:** la ficha piloto `modular-monolith.md`.
- **Crear o modificar:** las 6 fichas restantes de PLAN §4.2 y `architectures/_index.md`.
- **Pasos:** sigue el mismo formato y nivel de detalle que la ficha piloto.
- **Hecho cuando:**
  - [ ] Hay 7 fichas en `deployment/` y el validador termina sin errores.

### T-3.3 · Fichas de código y frontend
- **Objetivo:** completar `architectures/code/` y `architectures/frontend/`.
- **Depende de:** T-3.1.
- **Leer antes:** la ficha piloto `modular-monolith.md`.
- **Crear o modificar:** 8 fichas en `code/`, 5 en `frontend/` y `architectures/_index.md`.
- **Pasos:** sigue el mismo formato que la ficha piloto.
- **Hecho cuando:**
  - [ ] Hay 13 fichas nuevas y el validador termina sin errores.

### T-3.4 · Fichas de stack
- **Objetivo:** completar `stacks/`.
- **Depende de:** T-3.1, T-3.2, T-3.3 (las fichas de stack enlazan a las de arquitectura).
- **Leer antes:** la ficha piloto `fastapi.md`.
- **Crear o modificar:** las 7 fichas restantes de PLAN §4.2 y `stacks/_index.md`.
- **Pasos:** sigue el mismo formato que la ficha piloto, incluida la sección "Rendimiento y optimización".
- **Hecho cuando:**
  - [ ] Hay 8 fichas en `stacks/` y el validador termina sin errores.

### T-3.5 · Fichas de tecnología
- **Objetivo:** completar `technologies/`.
- **Depende de:** T-3.1.
- **Leer antes:** la ficha piloto `databases.md`.
- **Crear o modificar:** las 6 fichas restantes de PLAN §4.2 y `technologies/_index.md`.
- **Pasos:** sigue el mismo formato que la ficha piloto.
- **Hecho cuando:**
  - [ ] Hay 7 fichas en `technologies/` y el validador termina sin errores.

### T-3.6 · Matriz de decisión
- **Objetivo:** rellenar las celdas `?` de la matriz.
- **Depende de:** T-3.2, T-3.3.
- **Leer antes:** `2-decision.md` y todas las fichas de arquitectura.
- **Crear o modificar:** `references/workflow/2-decision.md` (o `2b-decision-matrix.md`).
- **Pasos:**
  1. Para cada celda, aplica la escala de encaje 0–3 del glosario.
  2. Cada valor 0 o 3 **DEBE** coincidir con "Cuándo evitarla" o "Cuándo usarla" de la ficha.
  3. Calcula a mano la puntuación de los casos 1, 4 y 7 de PLAN §7.1 y comprueba que gana la arquitectura esperada.
- **Hecho cuando:**
  - [ ] No queda ninguna celda `?`.
  - [ ] Los 3 cálculos de comprobación dan el resultado esperado.

### T-3.7 · Validación del contenido
- **Objetivo:** cerrar la versión 0.1.0.
- **Depende de:** T-3.4, T-3.5, T-3.6.
- **Crear o modificar:** `CHANGELOG.md`.
- **Pasos:**
  1. Ejecuta el validador, ruff y pytest.
  2. Mueve `[Unreleased]` a `[0.1.0]` en el CHANGELOG.
- **Hecho cuando:**
  - [ ] Los 3 comandos terminan sin errores.
  - [ ] Hay 35 fichas.

---

## Fase 4 · Evaluación

Esta fase usa la skill `skill-creator`. Los resultados van en `skills/archifact-workspace/iteration-N/` y no se suben a git.

### T-4.1 · Primera ejecución de los evals
- **Objetivo:** medir el punto de partida.
- **Depende de:** T-3.7.
- **Pasos:**
  1. Ejecuta los 14 casos **con** y **sin** la skill, 1 vez cada uno (iteración 1).
  2. Guarda `timing.json` (tokens y duración) de cada ejecución.
- **Hecho cuando:**
  - [ ] Hay 28 ejecuciones con salida y `timing.json`.

### T-4.2 · 🛑 Calificación y visor
- **Objetivo:** que la persona vea los resultados.
- **Depende de:** T-4.1.
- **Pasos:**
  1. Califica cada grader y guarda `grading.json`.
  2. Genera `benchmark.json` con el script de agregación de `skill-creator`.
  3. Genera el visor con `generate_review.py` y entrégaselo a la persona.
- **Hecho cuando:**
  - [ ] La persona envía sus comentarios (`feedback.json`).

### T-4.3 · Iteración hasta cumplir los criterios
- **Objetivo:** alcanzar los criterios de PLAN §7.3.
- **Depende de:** T-4.2.
- **Pasos:**
  1. Corrige `SKILL.md`, las referencias o la matriz según los comentarios y los graders que fallan.
  2. Ejecuta una nueva iteración (1 ejecución por caso).
  3. Repite hasta 5 iteraciones como máximo. Si en la quinta no se cumplen los criterios, para e informa a la persona.
  4. Cuando se cumplan, haz una ejecución final con 3 ejecuciones por caso para confirmarlo.
- **Hecho cuando:**
  - [ ] La ejecución final cumple todas las métricas de PLAN §7.3, salvo la de activación (fase 5).

### T-4.4 · Ampliar a 25 casos
- **Objetivo:** cubrir más situaciones.
- **Depende de:** T-4.3.
- **Pasos:**
  1. Crea 11 casos nuevos: al menos 1 por cada stack y 1 por cada arquitectura de despliegue que aún no tengan caso.
  2. Pasa la revisión de T-1.3 con los casos nuevos.
  3. Ejecuta los 25 casos (3 ejecuciones por caso).
- **Hecho cuando:**
  - [ ] Los 25 casos cumplen PLAN §7.3.
  - [ ] El CHANGELOG pasa a `[0.2.0]`.

---

## Fase 5 · Activación

### T-5.1 · 🛑 Consultas de activación
- **Objetivo:** crear el conjunto que mide cuándo se activa la skill.
- **Depende de:** T-4.3.
- **Crear o modificar:** `tests/trigger-queries.json`.
- **Pasos:**
  1. Escribe 20 consultas realistas: 10 que deben activar la skill y 10 que no.
  2. Las que no deben activarla son casos límite. Ejemplos: "explícame qué es CQRS", "revisa este pull request", "corrige este error de Django".
  3. Presenta las 20 consultas a la persona.
- **Hecho cuando:**
  - [ ] La persona escribe "aprobado".

### T-5.2 · Optimizar la descripción
- **Objetivo:** que la skill se active cuando debe.
- **Depende de:** T-5.1.
- **Pasos:**
  1. Ejecuta el optimizador de descripción de `skill-creator` (5 iteraciones).
  2. Aplica la descripción con mejor resultado en el conjunto reservado.
  3. Enseña a la persona la descripción anterior y la nueva, con sus resultados.
- **Hecho cuando:**
  - [ ] La activación es ≥ 90 % en el conjunto reservado.

---

## Fase 6 · Mantenimiento automatizado

### T-6.1 · Comprobador de frescura
- **Objetivo:** detectar las fichas caducadas.
- **Depende de:** T-2.2.
- **Leer antes:** `PLAN.md` §9.2.
- **Crear o modificar:** `tools/check_freshness.py`, `tools/tests/test_check_freshness.py`.
- **Pasos:**
  1. Lee `last_reviewed` de cada ficha.
  2. Aplica el límite de su tipo: 90 días para stacks, 180 para tecnologías y 365 para arquitecturas.
  3. Imprime la lista de fichas caducadas. Termina con código de salida `1` si hay alguna.
- **Hecho cuando:**
  - [ ] Los tests pasan y `ruff` no da avisos.

### T-6.2 · Workflows de GitHub
- **Objetivo:** automatizar las comprobaciones.
- **Depende de:** T-6.1.
- **Crear o modificar:** `.github/workflows/validate.yml`, `.github/workflows/freshness.yml`.
- **Pasos:**
  1. `validate.yml`: se ejecuta en cada pull request; ejecuta el validador, `ruff check`, `ruff format --check` y `pytest`.
  2. `freshness.yml`: se ejecuta el día 1 de cada mes; si hay fichas caducadas, abre un issue con la lista.
- **Hecho cuando:**
  - [ ] Los dos workflows pasan en una pull request de prueba.

### T-6.3 · Plantillas de issues y PR
- **Objetivo:** que los cambios futuros sigan el proceso.
- **Depende de:** T-0.3.
- **Crear o modificar:** `.github/ISSUE_TEMPLATE/new-stack.md`, `knowledge-update.md`, `wrong-recommendation.md` y `.github/pull_request_template.md`.
- **Pasos:**
  1. Cada plantilla pide exactamente los datos que necesita su receta de `CONTRIBUTING.md`.
  2. `wrong-recommendation.md` pide: el prompt usado, la respuesta recibida y la respuesta esperada.
  3. La plantilla de PR incluye la lista de comprobación de "Hecho cuando" genérica: validador, ruff, pytest, evals y CHANGELOG.
- **Hecho cuando:**
  - [ ] Existen los 4 ficheros. El CHANGELOG pasa a `[0.3.0]`.

---

## Fase 7 · Distribución

### T-7.1 · Manifiesto del plugin
- **Objetivo:** que la skill se pueda instalar como plugin de Claude Code.
- **Depende de:** T-4.4, T-5.2.
- **Crear o modificar:** `.claude-plugin/plugin.json`, `.claude-plugin/marketplace.json`.
- **Pasos:**
  1. Consulta la documentación oficial de plugins de Claude Code y sigue su formato.
  2. Prueba a instalar el plugin desde el repositorio.
- **Hecho cuando:**
  - [ ] La skill aparece y funciona en Claude Code tras instalar el plugin.

### T-7.2 · Paquete `.skill`
- **Objetivo:** que la skill se pueda instalar en claude.ai.
- **Depende de:** T-7.1.
- **Pasos:**
  1. Empaqueta con el script de empaquetado de `skill-creator`.
  2. Comprueba que el paquete no incluye `evals/` ni `archifact-workspace/`.
- **Hecho cuando:**
  - [ ] El fichero `.skill` se genera y no se sube a git (está en `.gitignore`).

### T-7.3 · 🛑 Publicar la versión 1.0.0
- **Objetivo:** cerrar la versión 1.0.
- **Depende de:** T-7.2.
- **Crear o modificar:** `README.md`, `CHANGELOG.md`.
- **Pasos:**
  1. Completa la sección Instalación del README para Claude Code y claude.ai, y añade 1 ejemplo real de informe.
  2. Pasa el CHANGELOG a `[1.0.0]`.
  3. Pide a la persona que apruebe la publicación.
  4. Con la aprobación, crea la etiqueta `v1.0.0` y una release en GitHub con el `.skill` adjunto.
- **Hecho cuando:**
  - [ ] La release `v1.0.0` existe y tiene el `.skill` adjunto.
