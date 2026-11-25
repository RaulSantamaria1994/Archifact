# Glosario

Definiciones de los términos que aparecen en el proyecto. Cada definición tiene una o dos frases.
Si un término no está aquí y lo necesitas, añádelo en orden alfabético.

| Término | Definición |
|---|---|
| **ADR** (Architecture Decision Record) | Documento corto que registra una decisión: el contexto, la decisión tomada, las alternativas y sus consecuencias. Se guarda en `docs/adr/`. |
| **Arquitectura de software** | La forma de organizar un sistema: en qué partes se divide, qué hace cada parte y cómo se comunican. |
| **Baseline** | Ejecución de un caso de prueba **sin** la skill. Sirve para comparar y medir si la skill mejora el resultado. |
| **C4** | Forma estándar de dibujar arquitecturas en niveles. Usamos dos: *contexto* (el sistema y quién lo usa) y *contenedores* (las piezas que se despliegan, como la web, la API o la base de datos). |
| **Capa** | Cada una de las decisiones de arquitectura que toma la skill: despliegue, organización del código, frontend y comunicación. |
| **Caso de prueba (eval)** | Carpeta con un prompt de ejemplo y la descripción del resultado correcto. Sirve para medir si la skill responde bien. |
| **CHANGELOG** | Fichero `CHANGELOG.md` con la lista de cambios de cada versión. |
| **CI** (integración continua) | Comprobaciones automáticas que GitHub ejecuta en cada pull request (validador, linter, tests). |
| **Commit** | Un conjunto de cambios guardado en git con un mensaje que lo describe. |
| **Complejidad (1–5)** | Nivel de dificultad de una arquitectura: 1 = muy baja, 2 = baja, 3 = media, 4 = alta, 5 = muy alta. |
| **Contexto (ventana de contexto)** | Texto que el modelo de IA tiene cargado mientras trabaja. Tiene un tamaño máximo; cuanto menos se ocupe, más rápido y barato es. |
| **Driver** | Característica del proyecto que influye en la decisión de arquitectura. Ejemplo: tamaño del equipo. Hay 14, con identificadores de D01 a D14. |
| **Encaje (0–3)** | Lo bien que encaja una arquitectura con el valor de un driver: 0 = no encaja, 1 = encaja con esfuerzo, 2 = encaja, 3 = encaje ideal. |
| **expected_outcome** | Campo de `case.yaml` que describe en texto el resultado correcto de un caso de prueba. |
| **Ficha** | Fichero Markdown con el conocimiento sobre una arquitectura, un stack o un área de tecnología. Sigue siempre su plantilla. |
| **Filtro duro** | Regla que descarta una arquitectura antes de puntuarla, porque incumple una restricción del usuario. |
| **Frontmatter** | Bloque de datos en formato YAML al principio de un fichero Markdown, entre dos líneas `---`. |
| **Grader** | Fichero con una afirmación comprobable sobre el resultado de un caso de prueba. Ejemplo: "Recomienda un monolito". Cada grader pasa o falla. |
| **Idiomático** | La forma natural y recomendada de hacer algo en un framework concreto. |
| **Informe** | La respuesta final que la skill entrega al usuario. Sigue `references/workflow/3-report.md`. |
| **Linter** | Programa que revisa el código y avisa de errores de estilo o de calidad. Usamos `ruff`. |
| **Markdown** | Formato de texto con marcas sencillas (`#` para títulos, `-` para listas). Todos los documentos del proyecto lo usan. |
| **MCP** (Model Context Protocol) | Protocolo para que un asistente de IA use herramientas externas. Se usará en la versión 2.0. |
| **Mermaid** | Lenguaje de texto que se convierte en diagramas. La skill lo usa para los diagramas C4. |
| **Microservicios** | Arquitectura en la que el sistema se divide en servicios pequeños que se despliegan por separado. |
| **Monolito** | Arquitectura en la que todo el sistema se despliega como una sola aplicación. |
| **Plugin** | Paquete que instala en Claude Code una o varias skills a la vez. |
| **Prompt** | Texto que se le envía al modelo de IA. |
| **Pull request (PR)** | Propuesta de cambios en GitHub para revisarlos antes de unirlos a la rama principal. |
| **pytest** | Herramienta de Python para ejecutar tests. |
| **Referencia** | Fichero dentro de `skills/archifact/references/`. La skill solo lo lee cuando lo necesita. |
| **Restricción** | Algo que el usuario impone y que la skill siempre respeta. Ejemplo: "usa Angular" o "nada de AWS". |
| **Revisión humana** | Punto del plan en el que la IA se detiene y una persona revisa y aprueba antes de continuar. Se marca con 🛑. |
| **SemVer** (versionado semántico) | Formato de versión `MAYOR.MENOR.PARCHE`, por ejemplo `1.2.0`. Las reglas de cuándo sube cada número están en `CONTRIBUTING.md`. |
| **Skill** | Carpeta con instrucciones (`SKILL.md`) y ficheros de apoyo que Claude carga cuando la tarea lo requiere. |
| **Sobreingeniería** | Recomendar una solución más compleja de lo que el proyecto necesita. |
| **Stack** | Conjunto de lenguaje y framework con el que se construye el proyecto. Ejemplo: Python + Django. |
| **Token** | Unidad de texto que procesa el modelo de IA (aproximadamente 3/4 de una palabra). Mide el coste de cada ejecución. |
| **Trade-off** | Lo que se gana y lo que se pierde al elegir una opción. |
| **Activación (trigger)** | Cuando Claude decide usar la skill a partir de lo que escribe el usuario. Depende del campo `description` de `SKILL.md`. |
| **YAML** | Formato de texto para datos estructurados (`clave: valor`). Se usa en el frontmatter y en `case.yaml`. |
