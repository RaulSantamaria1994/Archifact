"""Check the decision matrix of the Archifact skill (rule V-10, DATA-MODEL.md §5.1).

validate_references.py calls check_matrices() and turns each (path, message) pair into a
V-10 problem. This file is separate to keep each Python file under 300 lines.
"""

import re
from pathlib import Path

WORKFLOW = Path("skills/archifact/references/workflow")
MATRIX_FILES = (WORKFLOW / "2-DECISION.md", WORKFLOW / "2B-DECISION-MATRIX.md")
MATRIX_LAYERS = ["Deployment", "Code", "Frontend"]
FIT_VALUES = {"0", "1", "2", "3"}
DRIVER_ROW = re.compile(r"^D(\d{2}) = \S")
ARCHITECTURE_ID = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")


def _matrix_sections(text: str) -> list[tuple[str, list[str]]]:
    """Return the `###` subsections of the `## Decision matrix` section as (title, lines)."""
    sections: list[tuple[str, list[str]]] = []
    inside = False
    for line in text.splitlines():
        if line.startswith("## "):
            inside = line.strip() == "## Decision matrix"
        elif inside and line.startswith("### "):
            sections.append((line[4:].strip(), []))
        elif inside and sections:
            sections[-1][1].append(line)
    return sections


def _tables(lines: list[str]) -> list[list[list[str]]]:
    """Group consecutive `|` lines into tables; return each table as a list of rows of cells."""
    tables: list[list[list[str]]] = []
    previous_was_row = False
    for line in lines:
        is_row = line.startswith("|")
        if is_row and not previous_was_row:
            tables.append([])
        if is_row:
            tables[-1].append([cell.strip() for cell in line.strip().strip("|").split("|")])
        previous_was_row = is_row
    return tables


def _check_matrix_row(relative: Path, title: str, cells: list[str]) -> list[tuple[Path, str]]:
    """V-10: return the problems of one matrix row (`cells` include the driver value)."""
    where = f"row '{cells[0]}' of '### {title}'"
    match = DRIVER_ROW.match(cells[0])
    problems = []
    if match is None or not 1 <= int(match.group(1)) <= 14:
        problems.append((relative, f"{where} must start as 'D05 = <value>'."))
    elif match.group(1) == "04":
        problems.append((relative, f"{where}: D04 is not scored. Remove the row."))
    for cell in cells[1:]:
        if cell not in FIT_VALUES:
            message = f"{where} has the cell '{cell}'. Write an integer from 0 to 3."
            problems.append((relative, message))
    return problems


def _check_matrix_section(relative: Path, title: str, lines: list[str]) -> list[tuple[Path, str]]:
    """V-10: return the problems of one `###` subsection of the matrix."""
    tables = _tables(lines)
    if len(tables) != 1 or tables[0][0][0] != "Driver value":
        message = f"'### {title}' needs exactly 1 table whose first header cell is 'Driver value'."
        return [(relative, message)]
    header, rows = tables[0][0], tables[0][2:]
    problems = []
    for column in header[1:]:
        if not ARCHITECTURE_ID.match(column):
            message = f"the column '{column}' of '### {title}' is not an architecture id."
            problems.append((relative, message))
    for cells in rows:
        if len(cells) != len(header):
            message = (
                f"a row of '### {title}' has {len(cells)} cells; the header has {len(header)}."
            )
            problems.append((relative, message))
        problems.extend(_check_matrix_row(relative, title, cells))
    return problems


def check_matrices(texts: dict[Path, str]) -> list[tuple[Path, str]]:
    """Check the matrix in `texts` ({relative path: text}); return (path, message) pairs.

    A file without the `## Decision matrix` section is not checked: task T028 creates it.
    """
    present = [relative for relative in MATRIX_FILES if relative in texts]
    with_matrix = []
    for relative in present:
        # Match the exact title line: a sentence can quote "## Decision matrix" in its text.
        if "## Decision matrix" in texts[relative].splitlines():
            with_matrix.append(relative)
    problems = []
    for relative in with_matrix:
        sections = _matrix_sections(texts[relative])
        titles = [title for title, _ in sections]
        if titles != MATRIX_LAYERS:
            message = f"the matrix has the subsections {titles}. Use {MATRIX_LAYERS}, in order."
            problems.append((relative, message))
        for title, lines in sections:
            problems.extend(_check_matrix_section(relative, title, lines))
    return problems
