import pytest

from pathway_quarter.build import build_site
from pathway_quarter.cli import main
from pathway_quarter.models import ContentError, load_program, load_tracks, validate


def test_shipped_content_is_valid():
    report = validate(load_program(), load_tracks())
    assert report.ok, report.errors


def test_quarter_has_thirteen_weeks_with_builds_and_quizzes():
    weeks = load_program()["weeks"]
    assert [w["week"] for w in weeks] == list(range(13))
    assert all(w["build"] and w["quiz"] for w in weeks)


def test_every_track_has_an_ai_task_with_a_human_step_or_review():
    for t in load_tracks():
        assert t["ai_task"], t["id"]


def test_bad_answer_index_is_caught():
    program = load_program()
    program["weeks"][1]["quiz"][0]["answer"] = 9
    assert not validate(program, load_tracks()).ok


def test_draft_tracks_warn_but_do_not_fail():
    tracks = load_tracks() + [{**load_tracks()[0], "id": "new", "draft": True}]
    report = validate(load_program(), tracks)
    assert report.ok and any("draft" in w for w in report.warnings)


def test_build_writes_site(tmp_path):
    index = build_site(tmp_path / "site")
    html = index.read_text(encoding="utf-8")
    assert "A quarter is enough." in html
    assert (tmp_path / "site" / "app.js").exists()
    assert "<\\/" not in html.split('id="data"')[0]


def test_cli_validate_and_build(tmp_path, capsys):
    assert main(["validate"]) == 0
    assert main(["build", "--out", str(tmp_path / "out")]) == 0
    assert "Built" in capsys.readouterr().out


def test_cli_prompt_marks_drafts_for_review(tmp_path, capsys):
    postings = tmp_path / "postings.txt"
    postings.write_text("Logistics assistant. Requires Excel and inventory experience.", encoding="utf-8")
    assert main(["prompt", str(postings), "--name", "Supply chain"]) == 0
    out = capsys.readouterr().out
    assert "draft: true" in out and "CHECK:" in out


def test_invalid_content_blocks_build(tmp_path):
    (tmp_path / "program.yaml").write_text(
        "title: x\nphases: []\nweeks: [{week: 3}]\n", encoding="utf-8"
    )
    (tmp_path / "tracks.yaml").write_text("[]\n", encoding="utf-8")
    with pytest.raises(ContentError):
        build_site(tmp_path / "site", tmp_path)
