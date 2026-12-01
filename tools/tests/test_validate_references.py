"""Tests for tools/validate_references.py (rules V-01 to V-11 of DATA-MODEL.md §9).

These tests define the interface that the validator must offer:

- ``validate(root: Path) -> list[Problem]`` returns every problem found under ``root``.
  ``root`` has the same structure as the repository.
- ``Problem`` has 3 attributes: ``rule`` (for example ``"V-03"``), ``path`` (a ``Path``
  relative to ``root``) and ``message`` (what fails and how to fix it).
- Run as a script, ``python tools/validate_references.py [root]`` prints one problem per
  line with the format ``<path>: <rule> <message>`` and exits with code 1 if there are
  problems, or prints nothing and exits with code 0 if there are none.

The fixtures are described in tools/tests/fixtures/README.md.
"""

import importlib.util
import re
import shutil
import subprocess
import sys
from pathlib import Path
from types import ModuleType
from typing import Any

TESTS_DIR = Path(__file__).resolve().parent
SCRIPT = TESTS_DIR.parent / "validate_references.py"
MATRIX_SCRIPT = TESTS_DIR.parent / "validate_matrix.py"
VALID_ROOT = TESTS_DIR / "fixtures" / "valid"
INVALID_ROOT = TESTS_DIR / "fixtures" / "invalid"
SKILL = Path("skills/archifact")
REFERENCES = SKILL / "references"


def load_validator() -> ModuleType:
    """Load tools/validate_references.py as a module.

    Returns:
        The loaded module. Loading fails while the validator does not exist (task T014).
    """
    spec = importlib.util.spec_from_file_location("validate_references", SCRIPT)
    if spec is None or spec.loader is None:
        raise ImportError(f"Cannot load {SCRIPT}")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def problems_of(root: Path, rule: str) -> list[Any]:
    """Run the validator on a root folder and keep the problems of one rule.

    Args:
        root: Folder with the same structure as the repository.
        rule: Rule identifier, for example ``"V-03"``.

    Returns:
        The problems whose ``rule`` attribute equals ``rule``.
    """
    validator = load_validator()
    found = []
    for problem in validator.validate(root):
        if problem.rule == rule:
            found.append(problem)
    return found


def paths_of(problems: list[Any]) -> set[Path]:
    """Collect the paths of a list of problems.

    Args:
        problems: Problems returned by the validator.

    Returns:
        The set of paths, relative to the validated root.
    """
    paths = set()
    for problem in problems:
        paths.add(Path(problem.path))
    return paths


def copy_valid_root(tmp_path: Path) -> Path:
    """Copy the valid fixture to a temporary folder, so a test can break it.

    Args:
        tmp_path: Temporary folder given by pytest.

    Returns:
        The root of the copy.
    """
    root = tmp_path / "repo"
    shutil.copytree(VALID_ROOT, root)
    return root


def run_script(root: Path) -> subprocess.CompletedProcess[str]:
    """Run the validator as a script on a root folder.

    Args:
        root: Folder with the same structure as the repository.

    Returns:
        The finished process, with its exit code and its output as text.
    """
    command = [sys.executable, str(SCRIPT), str(root)]
    return subprocess.run(command, capture_output=True, text=True, check=False)


# --- Valid fixture -----------------------------------------------------------------------


def test_valid_fixture_has_no_problems() -> None:
    """The valid fixture breaks no rule."""
    validator = load_validator()
    assert validator.validate(VALID_ROOT) == []


# --- V-01 to V-11 ------------------------------------------------------------------------


def test_v01_reports_missing_mandatory_field() -> None:
    """V-01: the invalid architecture card has no `complexity` field."""
    problems = problems_of(INVALID_ROOT, "V-01")
    card = REFERENCES / "architectures/deployment/MONOLITH.md"
    assert card in paths_of(problems)
    assert any("complexity" in problem.message for problem in problems)


def test_v02_reports_file_name_that_does_not_match_id() -> None:
    """V-02: the card with `id: layered-monolith` is saved as MONOLITH.md."""
    problems = problems_of(INVALID_ROOT, "V-02")
    card = REFERENCES / "architectures/deployment/MONOLITH.md"
    assert card in paths_of(problems)


def test_v02_reports_repeated_id(tmp_path: Path) -> None:
    """V-02: two cards with the same `id` are reported.

    The copy also breaks the file-name part of V-02, so at least 2 problems are expected:
    1 for the file name and at least 1 for the repeated `id`.
    """
    root = copy_valid_root(tmp_path)
    stacks = root / REFERENCES / "stacks"
    shutil.copy(stacks / "FASTAPI.md", stacks / "FASTAPI-COPY.md")
    problems = problems_of(root, "V-02")
    assert len(problems) >= 2
    assert any("fastapi" in problem.message for problem in problems)


def test_v03_reports_impossible_date_without_crashing() -> None:
    """V-03: `2026-13-45` is reported as a problem instead of raising an exception."""
    problems = problems_of(INVALID_ROOT, "V-03")
    assert REFERENCES / "stacks/FASTAPI.md" in paths_of(problems)


def test_v03_reports_future_date(tmp_path: Path) -> None:
    """V-03: a `last_reviewed` date in the future is reported."""
    root = copy_valid_root(tmp_path)
    card = root / REFERENCES / "technologies/DATABASES.md"
    text = card.read_text(encoding="utf-8")
    card.write_text(text.replace("2026-11-25", "2999-01-01"), encoding="utf-8")
    problems = problems_of(root, "V-03")
    assert REFERENCES / "technologies/DATABASES.md" in paths_of(problems)


def test_v04_reports_source_without_https() -> None:
    """V-04: the only source of the invalid stack card starts with `http://`."""
    problems = problems_of(INVALID_ROOT, "V-04")
    assert REFERENCES / "stacks/FASTAPI.md" in paths_of(problems)


def test_v05_reports_unknown_id() -> None:
    """V-05: `evolves_to` points to `does-not-exist`."""
    problems = problems_of(INVALID_ROOT, "V-05")
    assert any("does-not-exist" in problem.message for problem in problems)


def test_v06_reports_card_missing_from_index() -> None:
    """V-06: MONOLITH.md is not listed in architectures/_INDEX.md."""
    problems = problems_of(INVALID_ROOT, "V-06")
    card = REFERENCES / "architectures/deployment/MONOLITH.md"
    assert card in paths_of(problems)


def test_v06_reports_index_line_without_card(tmp_path: Path) -> None:
    """V-06: an index line that points to a card that does not exist is reported."""
    root = copy_valid_root(tmp_path)
    index = root / REFERENCES / "stacks/_INDEX.md"
    line = "| [django](DJANGO.md) | Django | Python web framework |\n"
    index.write_text(index.read_text(encoding="utf-8") + line, encoding="utf-8")
    problems = problems_of(root, "V-06")
    assert REFERENCES / "stacks/_INDEX.md" in paths_of(problems)


def test_v07_reports_broken_internal_link(tmp_path: Path) -> None:
    """V-07: a Markdown link to a file that does not exist is reported."""
    root = copy_valid_root(tmp_path)
    card = root / REFERENCES / "technologies/DATABASES.md"
    link = "\nSee [the cache card](CACHING.md).\n"
    card.write_text(card.read_text(encoding="utf-8") + link, encoding="utf-8")
    problems = problems_of(root, "V-07")
    assert REFERENCES / "technologies/DATABASES.md" in paths_of(problems)


def test_v08_reports_card_over_line_limit() -> None:
    """V-08: the invalid technology card has 161 lines (limit: 150)."""
    problems = problems_of(INVALID_ROOT, "V-08")
    assert REFERENCES / "technologies/DATABASES.md" in paths_of(problems)


def test_v09_reports_broken_test_case() -> None:
    """V-09: `broken-case` has no graders and its `name` does not match the folder."""
    problems = problems_of(INVALID_ROOT, "V-09")
    case = SKILL / "evals/broken-case"
    count = 0
    for path in paths_of(problems):
        if path == case or case in path.parents:
            count += 1
    assert count >= 1
    assert len(problems) >= 2


def test_v10_reports_invalid_matrix() -> None:
    """V-10: the matrix has a `?` cell, a `4` cell, a D04 row and no Frontend table."""
    problems = problems_of(INVALID_ROOT, "V-10")
    assert REFERENCES / "workflow/2-DECISION.md" in paths_of(problems)
    assert len(problems) >= 4


def test_v10_ignores_decision_file_without_matrix(tmp_path: Path) -> None:
    """V-10: a 2-DECISION.md without the matrix section is valid (T028 adds the matrix)."""
    root = copy_valid_root(tmp_path)
    decision = root / REFERENCES / "workflow/2-DECISION.md"
    decision.write_text("# Decision\n\n## Stack choice\n", encoding="utf-8")
    assert problems_of(root, "V-10") == []


def test_v10_ignores_matrix_title_quoted_in_text(tmp_path: Path) -> None:
    """V-10: a sentence that quotes `## Decision matrix` is not the matrix section."""
    root = copy_valid_root(tmp_path)
    decision = root / REFERENCES / "workflow/2-DECISION.md"
    text = "# Decision\n\nRead the fit in the `## Decision matrix` section.\n"
    decision.write_text(text, encoding="utf-8")
    assert problems_of(root, "V-10") == []


def test_v11_reports_lowercase_markdown_name(tmp_path: Path) -> None:
    """V-11: a `.md` file with a lowercase name outside the exceptions is reported."""
    root = copy_valid_root(tmp_path)
    (root / "docs").mkdir()
    (root / "docs/notes.md").write_text("# Notes\n", encoding="utf-8")
    problems = problems_of(root, "V-11")
    assert Path("docs/notes.md") in paths_of(problems)


def test_v11_accepts_eval_file_exceptions() -> None:
    """V-11: `prompt.md` and the graders of a test case keep their lowercase names."""
    assert problems_of(VALID_ROOT, "V-11") == []


# --- validate_matrix.py ------------------------------------------------------------------


def test_check_matrices_returns_path_and_message_pairs() -> None:
    """check_matrices() gives no pairs for the valid matrix and 4 or more for the invalid one."""
    spec = importlib.util.spec_from_file_location("validate_matrix", MATRIX_SCRIPT)
    if spec is None or spec.loader is None:
        raise ImportError(f"Cannot load {MATRIX_SCRIPT}")
    matrix = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(matrix)
    relative = REFERENCES / "workflow/2-DECISION.md"
    valid = {relative: (VALID_ROOT / relative).read_text(encoding="utf-8")}
    invalid = {relative: (INVALID_ROOT / relative).read_text(encoding="utf-8")}
    assert matrix.check_matrices(valid) == []
    pairs = matrix.check_matrices(invalid)
    assert len(pairs) >= 4
    assert all(path == relative for path, _ in pairs)


# --- Command line ------------------------------------------------------------------------


def test_script_exits_with_0_and_no_output_when_valid() -> None:
    """The script prints nothing and exits with code 0 on the valid fixture."""
    result = run_script(VALID_ROOT)
    assert result.returncode == 0
    assert result.stdout == ""


def test_script_exits_with_1_and_one_problem_per_line_when_invalid() -> None:
    """The script exits with code 1 and prints lines like `<path>: V-NN <message>`."""
    result = run_script(INVALID_ROOT)
    assert result.returncode == 1
    lines = result.stdout.splitlines()
    assert len(lines) >= 10
    for line in lines:
        assert re.match(r"^\S+: V-\d{2} .+$", line), line
