# Contrato: ficha de arquitectura

**Ruta:** `skills/archifact/references/architectures/<capa>/<ID>.md` · **Máximo:** 120 líneas · **Plantilla:** `architectures/_TEMPLATE.md`

## Frontmatter

| Campo | Tipo | Obligatorio | Regla |
|---|---|---|---|
| `id` | texto | Sí | Minúsculas y guiones. El nombre del fichero es este `id` en mayúsculas (V-02) |
| `name` | texto | Sí | Nombre en español |
| `layer` | texto | Sí | `deployment`, `code` o `frontend`; coincide con la carpeta |
| `complexity` | entero | Sí | 1–5 |
| `team_size` | texto | Sí | Rango de personas, por ejemplo `"1-30"` |
| `last_reviewed` | fecha | Sí | `AAAA-MM-DD` (V-03) |
| `sources` | lista de URL | Sí | Mínimo 1 (V-04) |
| `related` | lista de ids | Sí | Ids existentes, o `[]` (V-05) |
| `evolves_to` | lista de ids | Sí | Ids existentes, o `[]` (V-05) |

## Cuerpo

| # | Título | Contenido |
|---|---|---|
| 1 | `# <name>` | Título |
| 2 | `## Qué es` | 2–3 frases |
| 3 | `## Cuándo usarla` | Lista de condiciones medibles, con referencia a los drivers. Ejemplo: "D03 entre 1 y 30" |
| 4 | `## Cuándo evitarla` | Lista de condiciones medibles |
| 5 | `## Ventajas e inconvenientes` | Tabla de 2 columnas |
| 6 | `## Errores frecuentes` | 3–5 |
| 7 | `## Combina bien con` | Enlaces a otras fichas |
| 8 | `## Señales para evolucionar` | Tabla: señal medible → `id` de la arquitectura siguiente |
| 9 | `## Hacer cumplir los límites` | Tabla: ecosistema → herramienta |

## Ejemplo de frontmatter

```yaml
---
id: modular-monolith
name: Monolito modular
layer: deployment
complexity: 2
team_size: "1-30"
last_reviewed: 2026-11-25
sources:
  - https://<fuente consultada>   # URL real; la plantilla no admite este texto
related: [layered-monolith, microservices, ddd]
evolves_to: [microservices]
---
```
