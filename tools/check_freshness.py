"""List outdated knowledge cards of the Archifact skill.

A card is outdated when last_reviewed is older than its age limit
(DATA-MODEL.md §4): architecture 365 days, stack 90 days, technology 180 days.
Usage: python tools/check_freshness.py [root]. The default root is the repository.
Prints one line per outdated card and exits with code 1, or prints nothing and
exits with code 0 if every card is within its limit.
"""

import datetime as dt
import sys
from dataclasses import dataclass
from pathlib import Path

import yaml

REFERENCES = Path("skills/archifact/references")
KIND_BY_FOLDER = {
    "architectures": "architecture",
    "stacks": "stack",
    "technologies": "technology",
}
AGE_LIMITS = {"architecture": 365, "stack": 90, "technology": 180}


@dataclass(frozen=True)
class Outdated:
    """A card whose last_reviewed is older than the age limit of its kind."""

    path: Path
    kind: str
    last_reviewed: dt.date
    age_days: int
    limit_days: int

    def __str__(self) -> str:
        """Return one output line: path, kind, date, age, limit and how to fix it."""
        reviewed = self.last_reviewed.isoformat()
        return (
            f"{self.path.as_posix()}: {self.kind} last_reviewed {reviewed} "
            f"is {self.age_days} days old (limit {self.limit_days}). "
            "Review the sources and update last_reviewed."
        )


def _frontmatter(text: str) -> dict[str, object]:
    """Return the YAML frontmatter of a Markdown text as a dict, or {} if it has none."""
    if not text.startswith("---\n"):
        return {}
    fields = yaml.load(text.split("---\n", 2)[1], Loader=yaml.BaseLoader)
    return fields if isinstance(fields, dict) else {}


def _kind_of(relative: Path) -> str | None:
    """Return the card kind from the folder under references/, or None if it is not a card."""
    if relative.suffix != ".md" or relative.name.startswith("_"):
        return None
    if not relative.is_relative_to(REFERENCES):
        return None
    folder = relative.relative_to(REFERENCES).parts[0]
    return KIND_BY_FOLDER.get(folder)


def _parse_date(value: object) -> dt.date | None:
    """Return a date if value is YYYY-MM-DD, or None if it is missing or invalid."""
    text = str(value)
    try:
        return dt.date.fromisoformat(text)
    except ValueError:
        return None


def _card_age(relative: Path, text: str, today: dt.date) -> Outdated | None:
    """Return an Outdated item if this file is a card older than its limit."""
    kind = _kind_of(relative)
    if kind is None:
        return None
    reviewed = _parse_date(_frontmatter(text).get("last_reviewed", ""))
    if reviewed is None:
        return None
    limit_days = AGE_LIMITS[kind]
    age_days = (today - reviewed).days
    if age_days <= limit_days:
        return None
    return Outdated(relative, kind, reviewed, age_days, limit_days)


def find_outdated(root: Path, today: dt.date) -> list[Outdated]:
    """List cards under root whose last_reviewed is older than the age limit on today.

    Args:
        root: Folder with the same structure as the repository.
        today: Date used as "today".

    Returns:
        Outdated cards, sorted by path.
    """
    found: list[Outdated] = []
    cards_root = root / REFERENCES
    if not cards_root.is_dir():
        return found
    for path in sorted(cards_root.rglob("*.md")):
        relative = path.relative_to(root)
        item = _card_age(relative, path.read_text(encoding="utf-8"), today)
        if item is not None:
            found.append(item)
    return found


def main(argv: list[str] | None = None) -> int:
    """Run the checker on argv[1] or the repository and print outdated cards.

    Args:
        argv: Command-line arguments without the program name. None reads sys.argv.

    Returns:
        1 if there are outdated cards, 0 if there are none.
    """
    args = sys.argv[1:] if argv is None else argv
    root = Path(args[0]) if args else Path(__file__).resolve().parent.parent
    outdated = find_outdated(root, dt.date.today())
    for item in outdated:
        print(item)
    return 1 if outdated else 0


if __name__ == "__main__":
    raise SystemExit(main())
