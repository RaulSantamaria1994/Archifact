# Validator fixtures

Example files for the tests of `tools/validate_references.py` (tasks T013 and T014).
The validation rules V-01 to V-11 are defined in [`DATA-MODEL.md` §9](../../../specs/001-archifact-skill/DATA-MODEL.md#9-validation-rules).

## Structure

Each folder copies the structure of the repository, so a test can pass it to the validator as the repository root.

| Folder | Contents | Expected result |
|---|---|---|
| `valid/` | 1 card per type, their indexes, 1 test case and 1 matrix | 0 errors, exit code 0 |
| `invalid/` | 1 card per type, 1 test case and 1 matrix, each one with known errors | The errors of the table below, exit code 1 |

## Rules broken by `invalid/`

Paths start at `invalid/skills/archifact/`.

| File | Rule | Error |
|---|---|---|
| `references/architectures/deployment/MONOLITH.md` | V-01 | The mandatory field `complexity` is missing |
| `references/architectures/deployment/MONOLITH.md` | V-02 | The `id` is `layered-monolith`, but the file name is `MONOLITH.md` |
| `references/architectures/deployment/MONOLITH.md` | V-05 | `evolves_to` points to `does-not-exist` |
| `references/architectures/deployment/MONOLITH.md` | V-06 | The card is not in `architectures/_INDEX.md` |
| `references/stacks/FASTAPI.md` | V-03 | `last_reviewed` is `2026-13-45`, which is not a valid date. `yaml.safe_load` raises `ValueError` on it: the validator must report V-03, not crash. |
| `references/stacks/FASTAPI.md` | V-04 | The only source starts with `http://`, not `https://` |
| `references/technologies/DATABASES.md` | V-08 | 161 lines; the limit for technology cards is 150 |
| `references/workflow/2-DECISION.md` | V-10 | A `?` cell, a `4` cell, a `D04` row (D04 has no rows) and no `### Frontend` subsection |
| `evals/broken-case/` | V-09 | No `graders/` folder, and `name` in `case.yaml` is `other-name` |

## Notes for the validator

- PyYAML reads a valid `last_reviewed` (`2026-11-25`) as a `datetime.date`, not as text. The validator must accept both types.
- PyYAML raises `ValueError` on an impossible date such as `2026-13-45` (see `invalid/`). The validator must catch it and report a V-03 error.

## Rules tested with temporary files

These rules apply to the whole repository. A committed file that breaks them would also break the real check of the repository. The tests create those files in a temporary folder (`tmp_path` in `pytest`):

| Rule | Example to create |
|---|---|
| V-06 (second part) | An `_INDEX.md` line that points to a card that does not exist |
| V-07 | A Markdown link to a file that does not exist |
| V-11 | A `.md` file with a lowercase name outside the exceptions |

## How to change a fixture

1. Keep `valid/` free of errors: every change must still give 0 errors.
2. If you add an error to `invalid/`, add its row to the table above.
3. Do not add errors of V-06 (second part), V-07 or V-11 to committed files.
