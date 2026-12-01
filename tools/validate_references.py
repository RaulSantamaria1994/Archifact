"""Validate the knowledge files of the Archifact skill.

Applies rules V-01 to V-11 of specs/001-archifact-skill/DATA-MODEL.md §9.
The decision matrix rule (V-10) lives in validate_matrix.py.
Usage: python tools/validate_references.py [root]. The default root is the repository.
"""

import datetime as dt
import os
import re
import sys
from dataclasses import dataclass
from pathlib import Path

import yaml
from validate_matrix import check_matrices

SKILL = Path("skills/archifact")
REFERENCES = SKILL / "references"
EVALS = SKILL / "evals"
KIND_BY_FOLDER = {"architectures": "architecture", "stacks": "stack", "technologies": "technology"}
MANDATORY_FIELDS = {
    "architecture": ("id", "name", "layer", "complexity", "team_size", "last_reviewed")
    + ("sources", "related", "evolves_to"),
    "stack": ("id", "name", "language", "kind", "versions", "last_reviewed")
    + ("idiomatic_architectures", "sources"),
    "technology": ("id", "name", "last_reviewed", "sources"),
}
ID_LIST_FIELDS = ("related", "evolves_to", "idiomatic_architectures")
CARD_LINE_LIMITS = {"architecture": 120, "stack": 200, "technology": 150}
SKIPPED_FOLDERS = {".git", ".venv", "__pycache__", ".ruff_cache", ".pytest_cache"}
SKIPPED_FOLDERS |= {"node_modules", "archifact-workspace"}
LINK = re.compile(r"\[[^\]]*\]\(([^)\s]+)\)")
FENCED_BLOCK = re.compile(r"```.*?```", re.DOTALL)
DATE_FORMAT = re.compile(r"^\d{4}-\d{2}-\d{2}$")


@dataclass(frozen=True)
class Problem:
    """A broken rule: the rule id, the file path relative to the root and the message."""

    rule: str
    path: Path
    message: str

    def __str__(self) -> str:
        """Return the problem as one output line: `<path>: <rule> <message>`."""
        return f"{self.path.as_posix()}: {self.rule} {self.message}"


@dataclass(frozen=True)
class Card:
    """A knowledge card: its path relative to the root, its kind and its frontmatter."""

    path: Path
    kind: str
    fields: dict[str, object]


def _load_texts(root: Path) -> dict[Path, str]:
    """Read every `.md` and `.py` file under `root` once; return {relative path: text}."""
    texts = {}
    for pattern in ("*.md", "*.py"):
        for path in sorted(root.rglob(pattern)):
            relative = path.relative_to(root)
            if SKIPPED_FOLDERS.isdisjoint(relative.parts):
                texts[relative] = path.read_text(encoding="utf-8")
    return texts


def _frontmatter(text: str) -> dict[str, object]:
    """Return the YAML frontmatter of a Markdown text as a dict, or {} if it has none."""
    if not text.startswith("---\n"):
        return {}
    # BaseLoader keeps every value as text, so an impossible date such as 2026-13-45
    # becomes a V-03 problem instead of an exception (tools/tests/fixtures/README.md).
    fields = yaml.load(text.split("---\n", 2)[1], Loader=yaml.BaseLoader)
    return fields if isinstance(fields, dict) else {}


def _find_cards(texts: dict[Path, str]) -> list[Card]:
    """Return the cards among `texts`. Templates and indexes start with `_` and are not cards."""
    cards = []
    for relative, text in texts.items():
        if relative.suffix != ".md" or not relative.is_relative_to(REFERENCES):
            continue
        folder = relative.relative_to(REFERENCES).parts[0]
        if folder in KIND_BY_FOLDER and not relative.name.startswith("_"):
            cards.append(Card(relative, KIND_BY_FOLDER[folder], _frontmatter(text)))
    return cards


def _check_card(card: Card, today: dt.date) -> list[Problem]:
    """Apply the rules that need only one card (V-01 to V-04); return their problems."""
    problems = []
    contract = f"contracts/{card.kind.upper()}-CARD.md"
    for field in MANDATORY_FIELDS[card.kind]:
        if field not in card.fields:
            message = f"missing field '{field}'. Add it to the frontmatter ({contract})."
            problems.append(Problem("V-01", card.path, message))
    card_id = str(card.fields.get("id", ""))
    if card.path.name != f"{card_id.upper()}.md":
        message = f"the id is '{card_id}', so the file must be '{card_id.upper()}.md'. Rename it."
        problems.append(Problem("V-02", card.path, message))
    problems.extend(_check_date(card, today))
    sources = card.fields.get("sources", [])
    https = [source for source in sources if str(source).startswith("https://")]
    if "sources" in card.fields and not https:
        message = "'sources' has no URL that starts with 'https://'. Add a real source."
        problems.append(Problem("V-04", card.path, message))
    return problems


def _check_date(card: Card, today: dt.date) -> list[Problem]:
    """V-03: return a problem if `last_reviewed` is not a real past date in YYYY-MM-DD format."""
    if "last_reviewed" not in card.fields:
        return []
    value = str(card.fields["last_reviewed"])
    try:
        reviewed = dt.date.fromisoformat(value) if DATE_FORMAT.match(value) else None
    except ValueError:
        reviewed = None
    if reviewed is None:
        message = f"'last_reviewed' is '{value}'. Write a real date as YYYY-MM-DD."
        return [Problem("V-03", card.path, message)]
    if reviewed > today:
        message = f"'last_reviewed' ({value}) is in the future. Write the date of your review."
        return [Problem("V-03", card.path, message)]
    return []


def _check_ids(cards: list[Card]) -> list[Problem]:
    """V-02 and V-05: return repeated ids and links to architecture ids that do not exist."""
    problems = []
    first_path: dict[str, Path] = {}
    for card in cards:
        card_id = str(card.fields.get("id", ""))
        if card_id and card_id in first_path:
            message = f"the id '{card_id}' is repeated: {first_path[card_id]} uses it. Change one."
            problems.append(Problem("V-02", card.path, message))
        first_path.setdefault(card_id, card.path)
    known = {str(card.fields.get("id")) for card in cards if card.kind == "architecture"}
    for card in cards:
        for field in ID_LIST_FIELDS:
            values = card.fields.get(field, [])
            for value in values if isinstance(values, list) else [values]:
                if value not in known:
                    message = f"'{field}' has '{value}', which is not an architecture id."
                    problems.append(Problem("V-05", card.path, message + " Fix or remove it."))
    return problems


def _links(relative: Path, text: str) -> list[Path]:
    """Return the internal link targets of a Markdown text, as paths relative to the root."""
    targets = []
    for match in LINK.finditer(FENCED_BLOCK.sub("", text)):
        target = match.group(1).split("#")[0]
        # A ':' means a scheme such as https: or mailto:, so the link is external.
        if target and ":" not in target:
            targets.append(Path(os.path.normpath(relative.parent / target)))
    return targets


def _check_links(root: Path, texts: dict[Path, str]) -> list[Problem]:
    """V-07: return a problem for each internal Markdown link to a file that does not exist."""
    problems = []
    for relative, text in texts.items():
        if relative.suffix != ".md":
            continue
        for target in _links(relative, text):
            if not (root / target).exists():
                message = f"the link to '{target.as_posix()}' is broken. Fix the path or remove it."
                problems.append(Problem("V-07", relative, message))
    return problems


def _check_indexes(root: Path, texts: dict[Path, str], cards: list[Card]) -> list[Problem]:
    """V-06: return cards missing from their `_INDEX.md` and index links to missing cards."""
    problems = []
    listed: set[Path] = set()
    for folder in KIND_BY_FOLDER:
        index = REFERENCES / folder / "_INDEX.md"
        for target in _links(index, texts.get(index, "")):
            listed.add(target)
            if not (root / target).exists():
                message = f"links to '{target.as_posix()}', which is not a card. Fix the line."
                problems.append(Problem("V-06", index, message))
    for card in cards:
        index = REFERENCES / card.path.relative_to(REFERENCES).parts[0] / "_INDEX.md"
        if card.path not in listed:
            message = f"the card is not in {index.as_posix()}. Add a line with a link to it."
            problems.append(Problem("V-06", card.path, message))
    return problems


def _line_limit(relative: Path) -> int | None:
    """Return the line limit of a file (constitution §7), or None if it has no limit."""
    if relative.suffix == ".py":
        return 300
    if relative in (Path("AGENTS.md"), SKILL / "SKILL.md"):
        return 100 if relative.name == "AGENTS.md" else 250
    if not relative.is_relative_to(REFERENCES):
        return None
    folder = relative.relative_to(REFERENCES).parts[0]
    if relative.name == "_INDEX.md":
        return 60
    if folder == "workflow":
        return 200
    return CARD_LINE_LIMITS.get(KIND_BY_FOLDER.get(folder, ""))


def _check_line_limits(texts: dict[Path, str]) -> list[Problem]:
    """V-08: return a problem for each file with more lines than its limit."""
    problems = []
    for relative, text in texts.items():
        limit = _line_limit(relative)
        count = len(text.splitlines())
        if limit is not None and count > limit:
            message = f"has {count} lines; the limit is {limit}. Shorten it or split it."
            problems.append(Problem("V-08", relative, message))
    return problems


def _check_eval_case(root: Path, case: Path) -> list[Problem]:
    """V-09: return the problems of one test case folder (`case` is relative to the root)."""
    problems = []
    for name in ("prompt.md", "case.yaml"):
        if not (root / case / name).is_file():
            message = f"missing '{name}'. Create it (contracts/EVAL-CASE.md)."
            problems.append(Problem("V-09", case, message))
    if not list((root / case / "graders").glob("*.md")):
        problems.append(Problem("V-09", case, "has no grader. Add 1 file in 'graders/'."))
    if (root / case / "case.yaml").is_file():
        text = (root / case / "case.yaml").read_text(encoding="utf-8")
        name = (yaml.load(text, Loader=yaml.BaseLoader) or {}).get("name")
        if name != case.name:
            message = f"'name' is '{name}', but the folder is '{case.name}'. Make them equal."
            problems.append(Problem("V-09", case / "case.yaml", message))
    return problems


def _check_names(texts: dict[Path, str]) -> list[Problem]:
    """V-11: return a problem for each `.md` file whose name is not uppercase.

    The exceptions are `prompt.md` and the graders of a test case (constitution §5.1).
    """
    problems = []
    for relative in texts:
        in_eval = "evals" in relative.parts
        exception = in_eval and (relative.name == "prompt.md" or relative.parent.name == "graders")
        if relative.suffix == ".md" and relative.stem != relative.stem.upper() and not exception:
            message = f"the name must be uppercase. Rename it to '{relative.stem.upper()}.md'."
            problems.append(Problem("V-11", relative, message))
    return problems


def validate(root: Path) -> list[Problem]:
    """Apply rules V-01 to V-11 to the repository at `root`; return the problems, sorted."""
    texts = _load_texts(root)
    cards = _find_cards(texts)
    today = dt.date.today()
    problems = []
    for card in cards:
        problems.extend(_check_card(card, today))
    problems.extend(_check_ids(cards))
    problems.extend(_check_indexes(root, texts, cards))
    problems.extend(_check_links(root, texts))
    problems.extend(_check_line_limits(texts))
    if (root / EVALS).is_dir():
        for case in sorted((root / EVALS).iterdir()):
            if case.is_dir():
                problems.extend(_check_eval_case(root, case.relative_to(root)))
    for path, message in check_matrices(texts):
        problems.append(Problem("V-10", path, message))
    problems.extend(_check_names(texts))
    return sorted(problems, key=lambda problem: (problem.path.as_posix(), problem.rule))


def main(arguments: list[str]) -> int:
    """Validate the root given in `arguments` (default: the repository); return the exit code."""
    root = Path(arguments[1]) if len(arguments) > 1 else Path(__file__).resolve().parents[1]
    problems = validate(root)
    for problem in problems:
        print(problem)
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
