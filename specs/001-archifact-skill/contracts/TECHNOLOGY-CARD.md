# Contrato: ficha de tecnología

**Ruta:** `skills/archifact/references/technologies/<ID>.md` · **Máximo:** 150 líneas · **Plantilla:** `technologies/_TEMPLATE.md`

## Frontmatter

| Campo | Tipo | Obligatorio | Regla |
|---|---|---|---|
| `id` | texto | Sí | Minúsculas y guiones. El nombre del fichero es este `id` en mayúsculas (V-02) |
| `name` | texto | Sí | Nombre del área en español |
| `last_reviewed` | fecha | Sí | `AAAA-MM-DD` (V-03) |
| `sources` | lista de URL | Sí | Mínimo 1 (V-04) |

## Cuerpo

| # | Título | Contenido |
|---|---|---|
| 1 | `# <name>` | Título |
| 2 | `## Tipos` | Tabla: tipo, cuándo usarlo y 2 ejemplos |
| 3 | `## Cómo elegir` | Reglas basadas en los drivers. Ejemplo: "Si D09 = fuerte, usa una base de datos relacional" |
| 4 | `## Opciones por stack` | Tabla: `id` del stack → librería o cliente recomendado |
| 5 | `## Errores frecuentes` | 3–5 |
