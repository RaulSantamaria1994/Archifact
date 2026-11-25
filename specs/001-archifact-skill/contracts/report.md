# Contrato: informe de salida

Respuesta final de la skill. La plantilla vive en `skills/archifact/references/workflow/3-report.md`.
**Máximo:** 300 líneas.

## Secciones

Van siempre en este orden y con estos títulos.

| # | Título | Contenido | Requisito |
|---|---|---|---|
| 1 | `## Recomendación` | 3 líneas: la arquitectura de cada capa y el stack | FR-014 |
| 2 | `## Perfil del proyecto` | Tabla D01–D14: driver, valor y origen (`usuario` o `supuesto`) | FR-002 |
| 3 | `## Supuestos` | Lista de los valores supuestos, o "Ninguno" | FR-004 |
| 4 | `## Arquitectura por capa` | Para cada capa: la arquitectura elegida, los 3 drivers que más pesaron y su complejidad (1–5) | FR-008 |
| 5 | `## Puntuaciones` | Tabla con las 3 primeras de cada capa y su puntuación | FR-008 |
| 6 | `## Alternativas descartadas` | Cada una con el motivo en una frase | FR-009 |
| 7 | `## Estructura de carpetas` | Árbol con un comentario de una línea por carpeta | FR-010 |
| 8 | `## Tecnologías` | Tabla: necesidad, tecnología, etiqueta (`[IMPUESTA]` o `[SUGERIDA]`) y alternativa | FR-013 |
| 9 | `## Hacer cumplir la arquitectura` | La herramienta y 1 regla de ejemplo | FR-010 |
| 10 | `## Rendimiento` | 3 a 5 pautas tomadas de la ficha del stack | FR-010 |
| 11 | `## Evolución` | Tabla: señal medible y arquitectura siguiente | FR-016 |
| 12 | `## Riesgos y avisos` | Conflictos con restricciones, fichas caducadas y temas fuera de alcance, o "Ninguno" | FR-006, FR-017 |
| 13 | `## Diagrama` | Mermaid: C4 de contexto y de contenedores | — |
| 14 | `## Términos usados` | Cada término técnico del informe, con una línea de definición | FR-015 |
| 15 | `## ADR` | Solo si el usuario lo pide, rellenado desde `assets/adr-template.md` | FR-018 |

## Reglas
1. El informe sigue las reglas de redacción de la [constitución §4](../../../.specify/memory/constitution.md#4-reglas-de-redacción).
2. Si el usuario no tiene web (D01 = API), la capa frontend aparece como "No aplica".
3. El informe completo se escribe en el idioma del usuario.
