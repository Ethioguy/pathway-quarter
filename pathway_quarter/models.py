"""Load and validate the program content.

All content lives in YAML under ``pathway_quarter/content``. These checks keep the
site honest: every week has a build and a quiz, every quiz answer points at a real
option, and every track carries the fields the site needs.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

import yaml

CONTENT_DIR = Path(__file__).parent / "content"

PHASE_COLORS = {
    "sdg-04": "#C5192D",
    "sdg-08": "#A21942",
    "sdg-09": "#FD6925",
    "sdg-17": "#19486A",
}

TRACK_FIELDS = (
    "id", "name", "roles", "keywords", "where", "ai_task",
    "bullet", "story_question", "intro", "coach_move",
)
WEEK_FIELDS = ("week", "phase", "title", "gain", "points", "build", "coach_move", "quiz")


class ContentError(ValueError):
    """Raised when content breaks a rule. The message says where and how to fix it."""


@dataclass
class Report:
    errors: list[str] = field(default_factory=list)
    warnings: list[str] = field(default_factory=list)

    @property
    def ok(self) -> bool:
        return not self.errors


def load_yaml(path: Path) -> Any:
    with path.open(encoding="utf-8") as fh:
        return yaml.safe_load(fh)


def load_program(content_dir: Path = CONTENT_DIR) -> dict:
    return load_yaml(content_dir / "program.yaml")


def load_tracks(content_dir: Path = CONTENT_DIR) -> list[dict]:
    return load_yaml(content_dir / "tracks.yaml") or []


def validate(program: dict, tracks: list[dict]) -> Report:
    report = Report()
    err, warn = report.errors.append, report.warnings.append

    phases = {p["id"] for p in program.get("phases", [])}
    for p in program.get("phases", []):
        if p.get("color") not in PHASE_COLORS:
            err(f"phase '{p.get('id')}': color must be one of {sorted(PHASE_COLORS)}")

    weeks = program.get("weeks", [])
    numbers = [w.get("week") for w in weeks]
    if numbers != list(range(len(weeks))):
        err(f"weeks must run 0..{len(weeks) - 1} in order; found {numbers}")

    for w in weeks:
        where = f"week {w.get('week')}"
        for key in WEEK_FIELDS:
            if not w.get(key) and w.get(key) != 0:
                err(f"{where}: missing '{key}'")
        if w.get("phase") not in phases:
            err(f"{where}: phase '{w.get('phase')}' is not defined under phases")
        for i, q in enumerate(w.get("quiz") or [], 1):
            opts = q.get("options") or []
            if len(opts) < 2:
                err(f"{where}, question {i}: needs at least two options")
            if not isinstance(q.get("answer"), int) or not 0 <= q["answer"] < len(opts):
                err(f"{where}, question {i}: 'answer' must be the index of a real option")
            if not q.get("why"):
                warn(f"{where}, question {i}: add a 'why' so learners see the reasoning")

    for pkg in program.get("packages", []):
        bad = [n for n in pkg.get("weeks", []) if n not in numbers]
        if bad:
            err(f"package '{pkg.get('name')}': weeks {bad} do not exist")

    seen: set[str] = set()
    for t in tracks:
        tid = t.get("id", "?")
        for key in TRACK_FIELDS:
            if not t.get(key):
                err(f"track '{tid}': missing '{key}'")
        if tid in seen:
            err(f"track '{tid}': id is used twice")
        seen.add(tid)
        for key, parts in (("bullet", ("action", "result", "impact")), ("intro", ("role", "win"))):
            missing = [p for p in parts if not (t.get(key) or {}).get(p)]
            if missing:
                err(f"track '{tid}': '{key}' needs {missing}")
        if t.get("draft"):
            warn(f"track '{tid}' is a draft: a person must review it and remove 'draft: true'")
    return report


def load_and_validate(content_dir: Path = CONTENT_DIR) -> tuple[dict, list[dict]]:
    program, tracks = load_program(content_dir), load_tracks(content_dir)
    report = validate(program, tracks)
    if not report.ok:
        raise ContentError("Content problems:\n- " + "\n- ".join(report.errors))
    return program, tracks
