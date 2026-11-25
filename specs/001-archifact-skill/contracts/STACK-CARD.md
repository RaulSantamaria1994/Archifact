# Contrato: ficha de stack

**Ruta:** `skills/archifact/references/stacks/<ID>.md` · **Máximo:** 200 líneas · **Plantilla:** `stacks/_TEMPLATE.md`

## Frontmatter

| Campo | Tipo | Obligatorio | Regla |
|---|---|---|---|
| `id` | texto | Sí | Minúsculas y guiones. El nombre del fichero es este `id` en mayúsculas (V-02) |
| `name` | texto | Sí | Nombre oficial del framework |
| `language` | texto | Sí | Lenguaje principal en minúsculas: `python`, `typescript`, `java` |
| `kind` | texto | Sí | `frontend`, `backend` o `fullstack` |
| `versions` | texto | Sí | Versión estable consultada en la documentación oficial el día de la revisión |
| `last_reviewed` | fecha | Sí | `AAAA-MM-DD` (V-03) |
| `idiomatic_architectures` | lista de ids | Sí | Ids existentes (V-05) |
| `sources` | lista de URL | Sí | Mínimo 1; la primera es la documentación oficial (V-04) |

## Cuerpo

| # | Título | Contenido |
|---|---|---|
| 1 | `# <name>` | Título |
| 2 | `## Qué impone el framework` | Qué decide el framework y qué deja libre |
| 3 | `## Qué arquitectura usar` | Tabla: valores de D02 y D03 → arquitectura recomendada |
| 4 | `## Estructura de carpetas` | Un árbol por cada arquitectura idiomática, con un comentario por carpeta |
| 5 | `## Equivalencias` | Tabla: concepto (caso de uso, repositorio, inyección de dependencias) → cómo se hace en este stack |
| 6 | `## Librerías por necesidad` | Tabla: necesidad, recomendada, alternativa |
| 7 | `## Rendimiento y optimización` | 3–5 problemas frecuentes y cómo evitarlos |
| 8 | `## Hacer cumplir los límites` | Herramienta y 1 regla de ejemplo |
| 9 | `## Errores frecuentes` | 3–5 |

## Regla de contenido
La IA **NO DEBE** escribir versiones ni librerías de memoria. Las consulta en la documentación oficial y la cita en `sources`.
