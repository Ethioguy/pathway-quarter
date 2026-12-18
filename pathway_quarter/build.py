"""Render the program into a static, accessible website.

The output in ``site/`` has no server and no tracking. Learner progress stays in
the learner's own browser.
"""

from __future__ import annotations

import json
import shutil
from datetime import datetime, timezone
from pathlib import Path

from jinja2 import Environment, FileSystemLoader, select_autoescape

from .models import CONTENT_DIR, PHASE_COLORS, load_and_validate

PKG_DIR = Path(__file__).parent
SDG_STRIPE = [
    "#E5243B", "#DDA63A", "#4C9F38", "#C5192D", "#FF3A21", "#26BDE2", "#FCC30B",
    "#A21942", "#FD6925", "#DD1367", "#FD9D24", "#BF8B2E", "#3F7E44", "#0A97D9",
    "#56C02B", "#00689D", "#19486A",
]


def _env() -> Environment:
    env = Environment(
        loader=FileSystemLoader(PKG_DIR / "templates"),
        autoescape=select_autoescape(["html", "j2"]),
        trim_blocks=True,
        lstrip_blocks=True,
    )
    env.filters["tojson_safe"] = lambda v: json.dumps(v, ensure_ascii=False).replace("</", "<\\/")
    return env


def build_site(out_dir: Path | str = "site", content_dir: Path = CONTENT_DIR) -> Path:
    """Validate the content and write the website. Returns the path to index.html."""
    program, tracks = load_and_validate(content_dir)
    out = Path(out_dir)
    if out.exists():
        shutil.rmtree(out)
    shutil.copytree(PKG_DIR / "static", out)

    phases = {p["id"]: {**p, "hex": PHASE_COLORS[p["color"]]} for p in program["phases"]}
    data = {"weeks": program["weeks"], "tracks": tracks, "phases": phases}
    html = _env().get_template("index.html.j2").render(
        program=program,
        phases=phases,
        tracks=tracks,
        stripe_colors=SDG_STRIPE,
        data=data,
        built=datetime.now(timezone.utc).date().isoformat(),
    )
    index = out / "index.html"
    index.write_text(html, encoding="utf-8")
    (out / ".nojekyll").write_text("", encoding="utf-8")
    return index
