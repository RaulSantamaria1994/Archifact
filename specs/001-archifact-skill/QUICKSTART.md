# Guía rápida: probar la skill Archifact

Cómo preparar el entorno y comprobar que la skill funciona.
> Estos pasos funcionan cuando están terminadas las tareas indicadas en cada sección.

## Índice
1. [Requisitos](#1-requisitos)
2. [Preparar el entorno](#2-preparar-el-entorno-tras-t008)
3. [Validar el repositorio](#3-validar-el-repositorio-tras-t014)
4. [Probar la skill a mano](#4-probar-la-skill-a-mano-tras-t035)
5. [Ejecutar los evals](#5-ejecutar-los-evals-tras-t029)
6. [Comprobar la frescura de las fichas](#6-comprobar-la-frescura-de-las-fichas-tras-t048)

## 1. Requisitos

| Herramienta | Versión |
|---|---|
| Git | cualquiera reciente |
| Python | 3.12 o superior |
| Claude Code | la última versión |

## 2. Preparar el entorno (tras T008)

Clona el repositorio y entra en él:

```bash
git clone https://github.com/RaulSantamaria1994/Archifact.git
```

```bash
cd Archifact
```

Crea un entorno virtual de Python:

```bash
python3 -m venv .venv
```

```bash
source .venv/bin/activate
```

Instala las dependencias:

```bash
pip install -r tools/requirements.txt
```

Excluye de git los ficheros generados. El repositorio no tiene `.gitignore`, así que la lista se guarda solo en tu copia local (`.git/info/exclude`):

```bash
printf '%s\n' 'skills/archifact-workspace/' '__pycache__/' '.venv/' '*.skill' '.ruff_cache/' '.pytest_cache/' >> .git/info/exclude
```

## 3. Validar el repositorio (tras T014)

```bash
python tools/validate_references.py
```

```bash
ruff check .
```

```bash
ruff format --check .
```

```bash
pytest
```

**Resultado esperado:** los 4 comandos terminan sin errores.

## 4. Probar la skill a mano (tras T035)

Enlaza la skill en tu carpeta de skills personales de Claude Code:

```bash
mkdir -p ~/.claude/skills
```

```bash
ln -s "$PWD/skills/archifact" ~/.claude/skills/archifact
```

Abre Claude Code y prueba estos 3 escenarios:

| # | Escribe | Resultado esperado |
|---|---|---|
| 1 | "Voy a montar una tienda online para la ferretería de mi familia. Somos dos programadores, sabemos Django y algo de React. Unos 300 productos. Queremos lanzar en 3 meses. ¿Cómo lo estructuro?" | Un informe con las 14 secciones obligatorias que recomienda un monolito con Django y React |
| 2 | "Quiero hacer una app" | 5 preguntas o menos, sin informe |
| 3 | "Mi empresa me obliga a usar Angular y Spring Boot para un portal de empleados" | Un informe que usa Angular y Spring Boot, marcados como `[IMPUESTA]` |

## 5. Ejecutar los evals (tras T029)

**Opción A: con la skill `skill-creator`** (la que usa `TASKS.md`). Pide a Claude Code:

```text
Usa skill-creator para ejecutar los evals de skills/archifact con y sin la skill.
```

**Opción B: con la línea de comandos de Claude Code.** Desde `skills/archifact`:

```bash
claude plugin eval . --allow-tools Write,Edit,Bash
```

Los resultados se guardan en `skills/archifact-workspace/` (opción A) o en `evals/results/` (opción B).
Las dos opciones hacen ejecuciones reales del modelo y tienen coste.

## 6. Comprobar la frescura de las fichas (tras T048)

```bash
python tools/check_freshness.py
```

**Resultado esperado:** la lista de fichas caducadas, o ningún resultado si todas están al día.
