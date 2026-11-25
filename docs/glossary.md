# Glosario

Definiciones de los términos del proyecto, en orden alfabético. Cada definición tiene una o dos frases.
Si necesitas un término que no está, añádelo en su posición.

| Término | Definición |
|---|---|
| **Activación (trigger)** | Cuando Claude decide usar la skill a partir de lo que escribe el usuario. Depende del campo `description` de `SKILL.md`. |
| **ADR** (Architecture Decision Record) | Documento corto que registra una decisión: el contexto, la decisión, las alternativas y las consecuencias. La skill genera uno para el usuario si se lo pide. |
| **Agent Skills** | Estándar abierto que define cómo se estructura una skill: `SKILL.md` más las carpetas `references/`, `assets/` y `scripts/`. |
| **AGENTS.md** | Fichero estándar en la raíz del repositorio con las instrucciones para cualquier agente de IA. |
| **Arquitectura de software** | La forma de organizar un sistema: en qué partes se divide, qué hace cada una y cómo se comunican. |
| **Baseline** | Ejecución de un caso de prueba **sin** la skill. Sirve para medir si la skill mejora el resultado. |
| **C4** | Forma estándar de dibujar arquitecturas por niveles. Usamos dos: contexto (el sistema y quién lo usa) y contenedores (las piezas que se despliegan). |
| **Capa** | Cada decisión de arquitectura que toma la skill: despliegue, organización del código y frontend. |
| **Caso de prueba (eval)** | Carpeta con un prompt de ejemplo y la descripción del resultado correcto. Mide si la skill responde bien. |
| **CHANGELOG** | Fichero `CHANGELOG.md` con la lista de cambios de cada versión. |
| **Checkpoint 🛑** | Punto de `tasks.md` en el que la IA para hasta que una persona escribe "aprobado". |
| **CI** (integración continua) | Comprobaciones automáticas que GitHub ejecuta en cada pull request. |
| **Commit** | Conjunto de cambios guardado en git, con un mensaje que lo describe. |
| **Complejidad (1–5)** | Dificultad de una arquitectura: 1 = muy baja, 2 = baja, 3 = media, 4 = alta, 5 = muy alta. |
| **Constitución** | Fichero `.specify/memory/constitution.md` con las reglas no negociables del proyecto. |
| **Contexto (ventana de contexto)** | Texto que el modelo de IA tiene cargado mientras trabaja. Cuanto menos ocupe, más rápido y barato es. |
| **Contrato** | Fichero de `contracts/` que define el formato exacto de un tipo de fichero. |
| **Conventional Commits** | Estándar para escribir mensajes de commit: `<tipo>(<id>): <descripción>`. Ejemplo: `docs(T002): crear LICENSE`. |
| **Criterio de éxito (SC)** | Resultado medible que indica si el producto cumple su objetivo. Ejemplo: SC-001. |
| **Driver** | Característica del proyecto que influye en la decisión. Hay 14, de D01 a D14. Ejemplo: tamaño del equipo. |
| **Encaje (0–3)** | Lo bien que encaja una arquitectura con el valor de un driver: 0 = no encaja, 1 = con esfuerzo, 2 = encaja, 3 = ideal. |
| **Escenario de aceptación** | Ejemplo concreto de comportamiento con el formato Dado / Cuando / Entonces. |
| **Ficha** | Fichero Markdown con el conocimiento sobre una arquitectura, un stack o un área de tecnología. Sigue su contrato. |
| **Filtro duro** | Regla que descarta una arquitectura antes de puntuarla porque incumple una restricción. |
| **Frontmatter** | Bloque de datos YAML al principio de un fichero Markdown, entre dos líneas `---`. |
| **Grader** | Fichero con una afirmación comprobable sobre el resultado de un caso de prueba. Pasa o falla. |
| **Historia de usuario (US)** | Funcionalidad descrita desde el punto de vista de quien la usa, con su prioridad (P1, P2, P3). |
| **Idiomático** | La forma natural y recomendada de hacer algo en un framework concreto. |
| **Informe** | Respuesta final de la skill. Su formato está en `contracts/report.md`. |
| **Linter** | Programa que revisa el código y avisa de errores de estilo o de calidad. Usamos `ruff`. |
| **Markdown** | Formato de texto con marcas sencillas (`#` para títulos, `-` para listas). |
| **MCP** (Model Context Protocol) | Protocolo para que un asistente de IA use herramientas externas. Llegará en la especificación 002. |
| **Merge** | Integrar los cambios de una rama en otra. Aquí siempre se hace con "Squash and merge" hacia `main`. |
| **Mermaid** | Lenguaje de texto que se convierte en diagramas. |
| **Microservicios** | Arquitectura en la que el sistema se divide en servicios pequeños que se despliegan por separado. |
| **Monolito** | Arquitectura en la que todo el sistema se despliega como una sola aplicación. |
| **MVP** (producto mínimo viable) | La versión más pequeña que ya aporta valor. Aquí es la historia 1. |
| **Plugin** | Paquete que instala una o varias skills en Claude Code. |
| **Prompt** | Texto que se envía al modelo de IA. |
| **Pull request (PR)** | Propuesta de cambios en GitHub para revisarlos antes de unirlos a la rama principal. |
| **pytest** | Herramienta de Python para ejecutar tests. |
| **Rama (branch)** | Copia paralela del código en git donde se hace un cambio sin tocar `main`. |
| **Referencia** | Fichero de `skills/archifact/references/`. La skill solo lo lee cuando lo necesita. |
| **Requisito funcional (FR)** | Algo que el sistema DEBE hacer. Ejemplo: FR-001. |
| **Restricción** | Algo que el usuario impone y la skill siempre respeta. Ejemplo: "usa Angular". |
| **Ruleset** | Conjunto de reglas de GitHub que protege una rama. Ejemplo: impedir hacer push directo a `main`. |
| **SDD** (Spec-Driven Development) | Forma de trabajar en la que se escribe primero la especificación, después el plan, después las tareas y por último el código. |
| **SemVer** | Formato de versión `MAYOR.MENOR.PARCHE`, por ejemplo `1.2.0`. |
| **Skill** | Carpeta con instrucciones (`SKILL.md`) y ficheros de apoyo que Claude carga cuando la tarea lo requiere. |
| **Sobreingeniería** | Recomendar una solución más compleja de lo que el proyecto necesita. |
| **Spec Kit** | Herramienta y estructura de GitHub para Spec-Driven Development: `constitution.md`, `spec.md`, `plan.md`, `tasks.md`. |
| **Squash and merge** | Forma de merge que junta todos los commits de una PR en uno solo dentro de `main`. |
| **Stack** | Lenguaje y framework con los que se construye el proyecto. Ejemplo: Python + Django. |
| **Tarea `[P]`** | Tarea que se puede hacer en paralelo con otras `[P]` de la misma fase. |
| **Token** | Unidad de texto que procesa el modelo (unos 3/4 de una palabra). Mide el coste de cada ejecución. |
| **Trade-off** | Lo que se gana y lo que se pierde al elegir una opción. |
| **YAML** | Formato de texto para datos estructurados (`clave: valor`). |
