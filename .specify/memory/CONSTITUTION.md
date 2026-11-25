# Constitución de Archifact

Reglas no negociables del proyecto. Toda especificación, plan, tarea y línea de código **DEBE** cumplirlas.
Si un documento contradice esta constitución, gana la constitución.

## Índice
1. [Palabras normativas](#1-palabras-normativas)
2. [Principios del producto](#2-principios-del-producto)
3. [Principios de ingeniería](#3-principios-de-ingeniería)
4. [Reglas de redacción](#4-reglas-de-redacción)
5. [Reglas de nombres y formato](#5-reglas-de-nombres-y-formato)
6. [Reglas de código Python](#6-reglas-de-código-python)
7. [Límites medibles](#7-límites-medibles)
8. [Flujo de desarrollo](#8-flujo-de-desarrollo)
9. [Gobierno](#9-gobierno)

---

## 1. Palabras normativas

| Palabra | Significado |
|---|---|
| **DEBE** | Obligatorio. No cumplirlo es un error. |
| **NO DEBE** | Prohibido. Hacerlo es un error. |
| **PUEDE** | Opcional. Se decide según el caso. |

---

## 2. Principios del producto

Definen cómo se comporta la skill. Si dos principios chocan, gana el de número menor.

### I. Las restricciones del usuario mandan
Lo que el usuario impone (tecnología, arquitectura, proveedor, presupuesto) se respeta siempre.
Si choca con sus requisitos, la skill lo mantiene y explica el riesgo en el informe.

### II. Lo más simple que funcione
Si dos arquitecturas empatan (diferencia de puntuación ≤ 10 %), gana la de menor complejidad.
La skill recomienda la estructura con menos capas y carpetas que cumpla los requisitos.

### III. Sin suposiciones ocultas
Todo valor que la skill no conozca con certeza aparece en la sección "Supuestos" del informe.

### IV. Trade-offs explícitos
Cada recomendación dice qué se gana, qué se pierde y qué alternativas se descartaron.

### V. Comprensible para un junior
El informe define cada término técnico que usa.
Las estructuras de carpetas que propone se pueden explicar en 5 frases o menos.

### VI. Conocimiento fechado y con fuentes
Cada ficha tiene fecha de revisión (`last_reviewed`) y al menos 1 fuente (`sources`).
Si una ficha supera su límite de antigüedad, el informe lo avisa.

### VII. Pensar en la evolución
El informe dice qué señales medibles indicarán que toca cambiar de arquitectura y hacia cuál.

---

## 3. Principios de ingeniería

Definen cómo se construye el proyecto.

### VIII. Primero la especificación
Todo cambio de comportamiento empieza en `specs/<NNN>-<nombre>/SPEC.md`.
El orden es siempre: especificación → plan → tareas → implementación.

### IX. Primero los evals
- Los casos de prueba de una historia de usuario se escriben y se aprueban **antes** de implementarla.
- Los tests de una herramienta Python se escriben **antes** que su código y deben fallar al principio.

### X. Lenguaje explícito
Toda la documentación sigue las [reglas de redacción](#4-reglas-de-redacción).
Una instrucción que admite dos interpretaciones es un error.

### XI. Optimización medible
- **Contexto de la skill:** una ejecución lee como máximo 10 ficheros de `references/`.
- **Coste:** la media de tokens por ejecución no sube más de un 15 % entre versiones, salvo que el CHANGELOG lo justifique.
- **Código:** no se optimiza sin medir. Si una optimización resta legibilidad, gana la legibilidad.

### XII. Una sola fuente de verdad
Cada dato vive en un único fichero. Los demás enlazan a él.

### XIII. Ejecución por IA con control humano
- La IA ejecuta las tareas de `TASKS.md` en orden, una a la vez.
- La IA lee los documentos en el orden fijo de `AGENTS.md` §1 al inicio de cada sesión, sin fiarse de la memoria de la conversación.
- Si algo es ambiguo, contradictorio o falta información, la IA **DEBE** parar y preguntar. **NO DEBE** suponer.
- En cada checkpoint marcado con 🛑, la IA **DEBE** parar hasta que una persona apruebe.

### XIV. Todo cambio pasa por una pull request
- Todo cambio se hace en una rama nueva creada desde `main` actualizado.
- Todo cambio entra en `main` mediante una pull request con la integración continua en verde.
- Solo una persona hace el merge, siempre con "Squash and merge". La IA **NO DEBE** hacer merge, aprobar PR ni hacer push a `main`.
- El procedimiento está en [`CONTRIBUTING.md`](../../CONTRIBUTING.md).

---

## 4. Reglas de redacción

Aplican a la documentación, las fichas, `SKILL.md` y el informe que genera la skill.

1. Escribe frases de 25 palabras como máximo, con una idea por frase.
2. Usa el imperativo en las instrucciones: "Lee", "Crea", "Comprueba".
3. Usa números concretos. Escribe "3 personas", no "pocas personas".
4. **NO DEBES** usar palabras vagas: "quizás", "podría", "etc.", "algunos", "normalmente", "a veces", "y similares".
5. Define cada término técnico la primera vez que aparezca en un fichero, con un enlace a [`docs/GLOSSARY.md`](../../docs/GLOSSARY.md) o con una definición breve entre paréntesis.
6. Prefiere listas y tablas antes que párrafos.
7. Pon un ejemplo concreto en cada regla que no sea evidente.
8. Cada fichero trata un solo tema.

**Ejemplo**
- ❌ "Normalmente conviene usar microservicios cuando el equipo es grande."
- ✅ "Usa microservicios si hay más de 30 personas en el equipo y al menos 2 partes del sistema tienen cargas distintas."

---

## 5. Reglas de nombres y formato

### 5.1 Nombres
| Elemento | Regla | Ejemplo |
|---|---|---|
| Ficheros Markdown | Nombre en inglés y en **MAYÚSCULAS**, con guiones; extensión `.md` en minúsculas | `DATA-MODEL.md` |
| Ficheros Markdown con nombre estándar | El nombre que fija su estándar, también en mayúsculas | `README.md`, `CODE_OF_CONDUCT.md`, `PULL_REQUEST_TEMPLATE.md` |
| Resto de ficheros | Inglés, minúsculas y guiones (kebab-case). Los ficheros Python usan guion bajo, porque Python no admite guiones en los nombres de módulo. | `trigger-queries.json`, `validate_references.py` |
| Carpetas | Inglés, minúsculas y guiones (kebab-case) | `references/stacks/` |
| Fichas | El nombre del fichero es el campo `id` en mayúsculas. El `id` va en minúsculas. | `id: fastapi` → `FASTAPI.md` |
| Ficheros que se leen en orden | Prefijo numérico | `1-INTERVIEW.md` |
| Plantillas e índices | Prefijo `_` | `_TEMPLATE.md`, `_INDEX.md` |
| Especificaciones | `specs/<NNN>-<nombre>/` con 3 cifras | `specs/001-archifact-skill/` |

**Excepción a las mayúsculas:** los ficheros de un caso de prueba (`evals/<caso>/prompt.md` y `evals/<caso>/graders/*.md`). Su nombre lo fija el formato de `claude plugin eval`, y cambiarlo rompería la herramienta.

### 5.2 Idioma
- La documentación, las fichas y los comentarios del código van en **español**.
- Los identificadores de código y los nombres de ficheros van en **inglés**.
- La skill responde en el idioma del usuario.

### 5.3 Markdown
1. Un único título `#` por fichero, y encabezados en orden, sin saltar niveles.
2. Los ficheros de más de 100 líneas tienen un índice al principio.
3. Los bloques de código indican el lenguaje.
4. Los enlaces internos son relativos.
5. Las tablas tienen como máximo 6 columnas.

---

## 6. Reglas de código Python

Aplican a `tools/` y a `skills/archifact/scripts/`.

1. Versión Python 3.12. La única dependencia de ejecución es `PyYAML`; las de desarrollo, `pytest` y `ruff`. Añadir otra dependencia exige actualizar esta constitución.
2. Los nombres son descriptivos y en inglés: `count_lines`, no `cl`.
3. Cada función hace una sola cosa y tiene 30 líneas como máximo.
4. Todas las funciones llevan *type hints* (tipos en parámetros y retorno) y un docstring en español que dice qué hace, qué recibe y qué devuelve.
5. Los comentarios explican **por qué**, no **qué**.
6. **NO DEBES** usar: comprensiones anidadas, lambdas de más de una expresión, metaprogramación, `global` ni importaciones con `*`.
7. Usa funciones. Usa una `dataclass` solo si hay estado que guardar.
8. Los mensajes de error dicen: el fichero, la línea si se conoce, qué falla y cómo arreglarlo.
   - Ejemplo: `stacks/FASTAPI.md: falta el campo 'last_reviewed'. Añádelo con formato AAAA-MM-DD.`
9. Lee los ficheros con `pathlib` y `encoding="utf-8"`. Recorre cada fichero una sola vez.
10. `ruff check` y `ruff format --check` terminan sin avisos. Cada función pública tiene al menos un test en `pytest`.

**Ejemplo de estilo**

```python
from pathlib import Path


def count_lines(file_path: Path) -> int:
    """Cuenta las líneas de un fichero de texto.

    Args:
        file_path: Ruta del fichero que se va a contar.

    Returns:
        Número de líneas del fichero.
    """
    text = file_path.read_text(encoding="utf-8")
    return len(text.splitlines())
```

---

## 7. Límites medibles

| Elemento | Máximo | Quién lo comprueba |
|---|---|---|
| `SKILL.md` | 250 líneas | Validador |
| `references/workflow/*.md` | 200 líneas | Validador |
| Ficha de arquitectura | 120 líneas | Validador |
| Ficha de stack | 200 líneas | Validador |
| Ficha de tecnología | 150 líneas | Validador |
| `_INDEX.md` | 60 líneas | Validador |
| `AGENTS.md` | 100 líneas | Validador |
| Fichero Python | 300 líneas | Validador |
| Función Python | 30 líneas | Revisión de la tarea |
| Informe generado | 300 líneas | Grader común de los evals |
| Ficheros de `references/` leídos en una ejecución | 10 | Grader común de los evals |

"Validador" es `tools/validate_references.py`.

---

## 8. Flujo de desarrollo

### 8.1 Spec-Driven Development (SDD)
1. **Especificar:** `SPEC.md` dice **qué** y **por qué**, sin detalles técnicos.
2. **Planificar:** `PLAN.md`, `RESEARCH.md`, `DATA-MODEL.md`, `contracts/` y `QUICKSTART.md` dicen **cómo**.
3. **Dividir:** `TASKS.md` lista las tareas en orden.
4. **Implementar:** se ejecutan las tareas una a una.

### 8.2 Git
El procedimiento completo está en [`CONTRIBUTING.md`](../../CONTRIBUTING.md). Resumen:

| Elemento | Regla | Ejemplo |
|---|---|---|
| Rama | Una por cambio (una tarea = un cambio), creada desde `main` | `docs/T002-license` |
| Commit | Conventional Commits: `<tipo>(<id>): <descripción en imperativo>` | `docs(T002): crear LICENSE` |
| Pull request | Una por rama, con el mismo título que el commit | — |
| Merge | Squash and merge, solo lo hace una persona | — |
| CHANGELOG | Cada PR añade su línea en `[Unreleased]` | — |
| Versiones | SemVer (ver `CONTRIBUTING.md` §8) | `1.2.0` |

### 8.3 Definición de hecho (todas las tareas)
- [ ] Se cumple lo que pide la tarea y su contrato en `contracts/`.
- [ ] El validador, `ruff` y `pytest` terminan sin errores (desde que existen).
- [ ] El CHANGELOG tiene la línea de la tarea (desde que existe).
- [ ] La tarea está marcada `[X]` en `TASKS.md`.
- [ ] La PR está abierta con la plantilla completa y la integración continua en verde.
- [ ] Una persona ha hecho el merge. **Hasta el merge, la tarea no está hecha.**

---

## 9. Gobierno

1. Esta constitución está por encima de cualquier otro documento del repositorio.
2. Cambiarla exige una pull request que explique el motivo y actualice los documentos afectados.
3. Versionado de la constitución: MAYOR = se elimina o redefine un principio; MENOR = se añade un principio o una regla; PARCHE = aclaraciones.

**Versión:** 1.2.0 · **Ratificada:** 2026-11-25 · **Última modificación:** 2026-11-25

| Versión | Cambio |
|---|---|
| 1.2.0 | Nombres de ficheros Markdown en mayúsculas (§5.1) |
| 1.1.0 | Principio XIV (flujo por ramas y pull requests) y orden de lectura fijo en el principio XIII |
| 1.0.0 | Versión inicial |
