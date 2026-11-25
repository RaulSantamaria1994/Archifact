# Convenciones

Reglas obligatorias para todo lo que se escriba en este repositorio: documentos, fichas, la skill y el código.
La IA que ejecute las tareas **DEBE** leer este fichero antes de empezar cada tarea.

## Índice
1. [Palabras normativas](#1-palabras-normativas)
2. [Redacción](#2-redacción)
3. [Nombres de ficheros y carpetas](#3-nombres-de-ficheros-y-carpetas)
4. [Formato Markdown](#4-formato-markdown)
5. [Código Python](#5-código-python)
6. [Optimización](#6-optimización)
7. [Git](#7-git)
8. [Límites medibles](#8-límites-medibles)

---

## 1. Palabras normativas

Estas palabras tienen un significado fijo en todos los documentos.

| Palabra | Significado |
|---|---|
| **DEBE** | Obligatorio. No cumplirlo es un error. |
| **NO DEBE** | Prohibido. Hacerlo es un error. |
| **PUEDE** | Opcional. Se decide según el caso. |

---

## 2. Redacción

Aplica a documentos, fichas, `SKILL.md` y al informe que genera la skill.

1. Escribe frases de **25 palabras como máximo**, con una idea por frase.
2. Usa el **imperativo** en las instrucciones: "Lee", "Crea", "Comprueba".
3. Usa **números concretos**. Escribe "3 personas", no "pocas personas".
4. **NO DEBES** usar palabras vagas: "quizás", "podría", "etc.", "algunos", "normalmente", "a veces", "y similares".
5. **Define cada término técnico** la primera vez que aparezca en un fichero. Hazlo con un enlace a `docs/GLOSSARY.md` o con una definición breve entre paréntesis.
6. Prefiere **listas y tablas** antes que párrafos.
7. Pon **un ejemplo concreto** en cada regla que no sea evidente.
8. Cada fichero trata **un solo tema**.
9. No repitas información. Cada dato vive en **un único fichero**; los demás enlazan a él.
10. Escribe para una persona **junior**: si un párrafo necesita conocimientos previos, enlaza donde aprenderlos.

**Ejemplo**

- ❌ "Normalmente conviene usar microservicios cuando el equipo es grande y hay ciertas necesidades de escalado."
- ✅ "Usa microservicios si hay más de 30 personas en el equipo **y** al menos 2 partes del sistema tienen cargas distintas."

---

## 3. Nombres de ficheros y carpetas

| Elemento | Regla | Ejemplo |
|---|---|---|
| Ficheros y carpetas | Inglés, minúsculas, palabras separadas por guiones (kebab-case) | `modular-monolith.md` |
| Fichas | El nombre del fichero **DEBE** ser igual al campo `id` del frontmatter | `id: fastapi` → `fastapi.md` |
| Ficheros que se leen en orden | Prefijo numérico | `1-interview.md` |
| Plantillas e índices | Prefijo `_` | `_template.md`, `_index.md` |
| Casos de prueba | Describen qué se comprueba | `small-shop-django-react` |
| Graders | Número de 2 cifras y descripción | `01-recommends-monolith.md` |
| ADR | Número de 4 cifras y descripción | `0001-skill-before-mcp.md` |

**Idioma**
- El contenido de documentos, fichas y comentarios del código va en **español**.
- Los identificadores del código (variables, funciones) y los nombres de ficheros van en **inglés**.
- La skill **DEBE** responder en el idioma en que escriba el usuario.

---

## 4. Formato Markdown

1. Cada fichero tiene un único título `#`.
2. Los niveles de encabezado van en orden (`##` y luego `###`), sin saltarse ninguno.
3. Los ficheros de más de 100 líneas **DEBEN** tener un índice al principio.
4. Los bloques de código **DEBEN** indicar el lenguaje (` ```python `, ` ```yaml `, ` ```bash `).
5. Los enlaces internos son relativos: `[glosario](../docs/GLOSSARY.md)`.
6. Las tablas tienen como máximo 6 columnas.

---

## 5. Código Python

Aplica a `tools/` y a `skills/archifact/scripts/`.

### 5.1 Entorno
- **Versión:** Python 3.12.
- **Dependencias de ejecución:** solo `PyYAML`. Cualquier dependencia nueva necesita un ADR.
- **Dependencias de desarrollo:** `pytest` y `ruff`.

### 5.2 Legibilidad (prioridad 1)
1. Los nombres **DEBEN** ser descriptivos y en inglés: `count_lines`, no `cl`.
2. Cada función hace **una sola cosa** y tiene **30 líneas como máximo**.
3. Cada fichero tiene **300 líneas como máximo**.
4. Todas las funciones **DEBEN** tener *type hints* (tipos en parámetros y retorno).
5. Todas las funciones **DEBEN** tener un docstring en español que diga qué hace, qué recibe y qué devuelve.
6. Los comentarios explican **por qué**, no **qué**.
7. **NO DEBES** usar: comprensiones anidadas, lambdas de más de una expresión, metaprogramación, `global` ni importaciones con `*`.
8. Usa funciones. Usa clases solo cuando haya un estado que mantener (y entonces, `dataclass`).
9. Los mensajes de error **DEBEN** decir: el fichero, la línea si se conoce, qué falla y cómo arreglarlo.
   - Ejemplo: `stacks/fastapi.md: falta el campo 'last_reviewed' en el frontmatter. Añádelo con formato AAAA-MM-DD.`

### 5.3 Calidad
1. `ruff check` y `ruff format --check` **DEBEN** terminar sin avisos.
2. Cada función pública **DEBE** tener al menos un test en `pytest`.
3. Los tests usan ficheros de ejemplo en `tools/tests/fixtures/`, nunca las fichas reales.

### 5.4 Rendimiento
1. Recorre cada fichero **una sola vez**.
2. Lee los ficheros con `pathlib` y codificación `utf-8` explícita.
3. **No optimices sin medir.** Si una optimización hace el código más difícil de leer, gana la legibilidad, salvo que una medición demuestre que hace falta.

### 5.5 Ejemplo de estilo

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

## 6. Optimización

En este proyecto se optimizan tres cosas.

### 6.1 Contexto de la skill (tokens)
El objetivo es que cada ejecución cargue el mínimo texto posible.

1. `SKILL.md` solo contiene el flujo y **qué fichero leer en cada paso**. El detalle va en `references/`.
2. La skill lee las referencias **bajo demanda**: nunca carga todas las fichas a la vez.
3. Una ejecución **NO DEBE** leer más de **10 ficheros** de `references/`.
4. Cada fichero respeta su límite de líneas (ver [§8](#8-límites-medibles)).
5. Sin contenido duplicado entre fichas: si un dato ya existe en una, las demás enlazan.
6. Los evals registran los tokens de cada ejecución. La media **NO DEBE** subir más de un 15 % entre versiones salvo que el CHANGELOG lo justifique.

### 6.2 Código propio (`tools/`, `scripts/`)
Ver [§5.4](#54-rendimiento).

### 6.3 Recomendaciones que da la skill
1. La skill recomienda la estructura con **menos capas y menos carpetas** que cumpla los requisitos.
2. Cada ficha de stack **DEBE** incluir una sección "Rendimiento y optimización" con los 3 a 5 problemas de rendimiento más frecuentes en ese framework y cómo evitarlos.
   - Ejemplo en Django: consultas N+1, que se evitan con `select_related` y `prefetch_related`.
3. Las estructuras de carpetas que propone la skill **DEBEN** poder explicarse a una persona junior en 5 frases o menos.

---

## 7. Git

| Elemento | Regla | Ejemplo |
|---|---|---|
| Rama | Una por fase | `fase-0-cimientos` |
| Commit | Uno por tarea, con mensaje `T-X.Y: descripción` en imperativo | `T-0.1: crear ficheros raíz` |
| Pull request | Una por fase, con la lista de tareas completadas | — |
| CHANGELOG | Cada tarea añade su línea en la sección `[Unreleased]` | — |

---

## 8. Límites medibles

| Fichero | Máximo de líneas | Quién lo comprueba |
|---|---|---|
| `SKILL.md` | 250 | Validador |
| `references/workflow/*.md` | 200 | Validador |
| Ficha de arquitectura | 120 | Validador |
| Ficha de stack | 200 | Validador |
| Ficha de tecnología | 150 | Validador |
| `_index.md` | 60 | Validador |
| `CLAUDE.md` | 80 | Validador |
| Fichero Python | 300 | Validador |
| Función Python | 30 | Revisión de la tarea ("Hecho cuando") |
| Informe generado por la skill | 300 | Grader de los evals |

"Validador" es `tools/validate_references.py` (tarea T-2.2).
