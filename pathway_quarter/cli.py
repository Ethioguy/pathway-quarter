"""Command line for coaches and contributors.

    pathway validate              check the content
    pathway build [--out site]    build the website
    pathway new-track             add a job-type track (saved as a draft for human review)
    pathway prompt POSTINGS.txt   print an AI prompt that drafts a track from real postings
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

import yaml

from .build import build_site
from .models import CONTENT_DIR, TRACK_FIELDS, load_program, load_tracks, validate

PROMPT = """You are helping a career coach draft a job-type track for a 12-week program.
Below are real job postings for: {name}

{postings}

Draft ONE YAML block with exactly these keys:
id, name, roles (list), keywords (list, use the postings' exact words), where (list of job boards),
ai_task (one real task a newcomer could automate with a human approval step),
bullet (action, result, impact), story_question, intro (role, win), coach_move.

Rules:
- Use only facts supported by the postings. Write "CHECK:" before anything you are unsure of.
- Examples must be clearly illustrative, never about real named people.
- Keep every line short and plain.
- Add `draft: true`. A person will review every line before it is used.
"""


def _slug(text: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-") or "track"


def _ask(label: str, default: str = "") -> str:
    value = input(f"{label}{f' [{default}]' if default else ''}: ").strip()
    return value or default


def _list(text: str) -> list[str]:
    return [x.strip() for x in text.split(",") if x.strip()]


def cmd_validate(args: argparse.Namespace) -> int:
    report = validate(load_program(args.content), load_tracks(args.content))
    for w in report.warnings:
        print(f"warning: {w}")
    for e in report.errors:
        print(f"error: {e}", file=sys.stderr)
    print("Content is valid." if report.ok else "Content has errors.")
    return 0 if report.ok else 1


def cmd_build(args: argparse.Namespace) -> int:
    index = build_site(args.out, args.content)
    print(f"Built {index}")
    return 0


def cmd_new_track(args: argparse.Namespace) -> int:
    print("New job-type track. Separate list items with commas.")
    print("Use details from real postings and conversations; the track is saved as a draft for review.\n")
    name = _ask("Job type name")
    track = {
        "id": _slug(name),
        "name": name,
        "roles": _list(_ask("Entry roles")),
        "keywords": _list(_ask("Keywords repeated in postings")),
        "where": _list(_ask("Where to search", "LinkedIn, Company career pages")),
        "ai_task": _ask("One task to automate, with a human approval step"),
        "bullet": {
            "action": _ask("Example bullet: action verb", "Improved"),
            "result": _ask("Example bullet: result with a number"),
            "impact": _ask("Example bullet: impact"),
        },
        "story_question": _ask("Practice interview question"),
        "intro": {"role": _ask("Introduction: professional identity"), "win": _ask("Introduction: one win")},
        "coach_move": _ask("Coach move"),
        "draft": True,
    }
    missing = [k for k in TRACK_FIELDS if not track.get(k)]
    if missing:
        print(f"Not saved: please fill {missing}.", file=sys.stderr)
        return 1
    path = Path(args.content) / "tracks.yaml"
    with path.open("a", encoding="utf-8") as fh:
        fh.write("\n" + yaml.safe_dump([track], sort_keys=False, allow_unicode=True))
    print(f"Saved '{track['id']}' as a draft in {path}. Review it, then remove 'draft: true'.")
    return 0


def cmd_prompt(args: argparse.Namespace) -> int:
    postings = Path(args.postings).read_text(encoding="utf-8")
    print(PROMPT.format(name=args.name, postings=postings.strip()))
    return 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="pathway", description="Pathway Quarter tools")
    parser.add_argument("--content", default=str(CONTENT_DIR), help="content folder (default: built-in)")
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("validate", help="check the content").set_defaults(func=cmd_validate)
    b = sub.add_parser("build", help="build the website")
    b.add_argument("--out", default="site")
    b.set_defaults(func=cmd_build)
    sub.add_parser("new-track", help="add a draft job-type track").set_defaults(func=cmd_new_track)
    p = sub.add_parser("prompt", help="print an AI prompt to draft a track from postings")
    p.add_argument("postings", help="text file with pasted job postings")
    p.add_argument("--name", default="this job type")
    p.set_defaults(func=cmd_prompt)
    args = parser.parse_args(argv)
    args.content = Path(args.content)
    return args.func(args)


if __name__ == "__main__":
    raise SystemExit(main())
