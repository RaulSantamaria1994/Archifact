"""Tests for tools/check_freshness.py (FR-022, DATA-MODEL.md §4).

These tests define the interface that the freshness checker must offer:

- ``AGE_LIMITS`` maps card kind to days: architecture 365, stack 90, technology 180.
- ``find_outdated(root: Path, today: date) -> list[Outdated]`` returns every card whose
  ``last_reviewed`` is older than its age limit on ``today``.
- ``Outdated`` has ``path`` (a ``Path`` relative to ``root``), ``kind``, ``last_reviewed``
  (a ``date``), ``age_days`` (int) and ``limit_days`` (int).
- Run as a script, ``python tools/check_freshness.py [root]`` prints one outdated card
  per line as ``<path>: <kind> last_reviewed <YYYY-MM-DD> is <N> days old (limit <L>).
  Review the sources and update last_reviewed.`` and exits with code 1 if there are
  outdated cards, or prints nothing and exits with code 0 if there are none. ``today``
  is the system date.

The fixtures are copies of tools/tests/fixtures/valid with ``last_reviewed`` rewritten.
"""

from __future__ import annotations

import datetime as dt
import importlib.util
import re
import shutil
import subprocess
import sys
from pathlib import Path
from types import ModuleType
from typing import Any

TESTS_DIR = Path(__file__).resolve().parent
SCRIPT = TESTS_DIR.parent / "check_freshness.py"
VALID_ROOT = TESTS_DIR / "fixtures" / "valid"
REFERENCES = Path("skills/archifact/references")
STACK_CARD = REFERENCES / "stacks/FASTAPI.md"
ARCHITECTURE_CARD = REFERENCES / "architectures/deployment/MODULAR-MONOLITH.md"
TECHNOLOGY_CARD = REFERENCES / "technologies/DATABASES.md"


def load_checker() -> ModuleType:
    """Load tools/check_freshness.py as a module.

    Returns:
        The loaded module. Loading fails while the script does not exist (task T048).
    """
    spec = importlib.util.spec_from_file_location("check_freshness", SCRIPT)
    if spec is None or spec.loader is None:
        raise ImportError(f"Cannot load {SCRIPT}")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def copy_valid_root(tmp_path: Path) -> Path:
    """Copy the valid fixture to a temporary folder, so a test can age a card.

    Args:
        tmp_path: Temporary folder given by pytest.

    Returns:
        The root of the copy.
    """
    root = tmp_path / "repo"
    shutil.copytree(VALID_ROOT, root)
    return root


def set_last_reviewed(root: Path, relative: Path, value: dt.date) -> None:
    """Rewrite ``last_reviewed`` of one card under ``root``.

    Args:
        root: Repository-shaped folder.
        relative: Card path relative to ``root``.
        value: Date to write.
    """
    card = root / relative
    text = card.read_text(encoding="utf-8")
    updated = re.sub(
        r"^last_reviewed: \d{4}-\d{2}-\d{2}$",
        f"last_reviewed: {value.isoformat()}",
        text,
        count=1,
        flags=re.MULTILINE,
    )
    card.write_text(updated, encoding="utf-8")


def find_on(root: Path, today: dt.date) -> list[Any]:
    """Run ``find_outdated`` on a root folder.

    Args:
        root: Repository-shaped folder.
        today: Date used as "today".

    Returns:
        The list of outdated cards.
    """
    return load_checker().find_outdated(root, today)


def paths_of(outdated: list[Any]) -> set[Path]:
    """Collect the paths of a list of outdated cards.

    Args:
        outdated: Items returned by ``find_outdated``.

    Returns:
        The set of paths, relative to the checked root.
    """
    return {Path(item.path) for item in outdated}


def run_script(root: Path) -> subprocess.CompletedProcess[str]:
    """Run the freshness checker as a script on a root folder.

    Args:
        root: Repository-shaped folder.

    Returns:
        The finished process, with its exit code and its output as text.
    """
    command = [sys.executable, str(SCRIPT), str(root)]
    return subprocess.run(command, capture_output=True, text=True, check=False)


def test_age_limits_are_365_90_and_180() -> None:
    """The three age limits of DATA-MODEL.md §4 are architecture 365, stack 90, technology 180."""
    limits = load_checker().AGE_LIMITS
    assert limits["architecture"] == 365
    assert limits["stack"] == 90
    assert limits["technology"] == 180


def test_freshness_detects_old_card(tmp_path: Path) -> None:
    """A stack card reviewed 100 days ago is listed as outdated (SPEC scenario)."""
    today = dt.date(2026, 12, 1)
    root = copy_valid_root(tmp_path)
    set_last_reviewed(root, STACK_CARD, today - dt.timedelta(days=100))
    found = find_on(root, today)
    assert STACK_CARD in paths_of(found)
    stack = next(item for item in found if Path(item.path) == STACK_CARD)
    assert stack.kind == "stack"
    assert stack.age_days == 100
    assert stack.limit_days == 90


def test_architecture_limit_is_365_days(tmp_path: Path) -> None:
    """An architecture card is outdated after 365 days, not on day 365."""
    today = dt.date(2026, 12, 1)
    root = copy_valid_root(tmp_path)
    set_last_reviewed(root, ARCHITECTURE_CARD, today - dt.timedelta(days=365))
    assert ARCHITECTURE_CARD not in paths_of(find_on(root, today))
    set_last_reviewed(root, ARCHITECTURE_CARD, today - dt.timedelta(days=366))
    assert ARCHITECTURE_CARD in paths_of(find_on(root, today))


def test_stack_limit_is_90_days(tmp_path: Path) -> None:
    """A stack card is outdated after 90 days, not on day 90."""
    today = dt.date(2026, 12, 1)
    root = copy_valid_root(tmp_path)
    set_last_reviewed(root, STACK_CARD, today - dt.timedelta(days=90))
    assert STACK_CARD not in paths_of(find_on(root, today))
    set_last_reviewed(root, STACK_CARD, today - dt.timedelta(days=91))
    assert STACK_CARD in paths_of(find_on(root, today))


def test_technology_limit_is_180_days(tmp_path: Path) -> None:
    """A technology card is outdated after 180 days, not on day 180."""
    today = dt.date(2026, 12, 1)
    root = copy_valid_root(tmp_path)
    set_last_reviewed(root, TECHNOLOGY_CARD, today - dt.timedelta(days=180))
    assert TECHNOLOGY_CARD not in paths_of(find_on(root, today))
    set_last_reviewed(root, TECHNOLOGY_CARD, today - dt.timedelta(days=181))
    assert TECHNOLOGY_CARD in paths_of(find_on(root, today))


def test_fresh_cards_are_not_listed() -> None:
    """The valid fixture on 2026-12-01 has no outdated cards."""
    assert find_on(VALID_ROOT, dt.date(2026, 12, 1)) == []


def test_script_exits_with_0_when_fresh() -> None:
    """The script prints nothing and exits with code 0 when every card is within its limit."""
    result = run_script(VALID_ROOT)
    assert result.returncode == 0
    assert result.stdout == ""


def test_script_exits_with_1_and_lists_the_old_card(tmp_path: Path) -> None:
    """The script exits with code 1 and prints the stack card reviewed 100 days ago."""
    today = dt.date.today()
    root = copy_valid_root(tmp_path)
    reviewed = today - dt.timedelta(days=100)
    set_last_reviewed(root, STACK_CARD, reviewed)
    result = run_script(root)
    assert result.returncode == 1
    lines = result.stdout.splitlines()
    assert len(lines) == 1
    expected = (
        f"{STACK_CARD.as_posix()}: stack last_reviewed {reviewed.isoformat()} "
        "is 100 days old (limit 90). Review the sources and update last_reviewed."
    )
    assert lines[0] == expected
