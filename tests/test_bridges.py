import importlib.util
import io
import urllib.error
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("bridges", ROOT / "skills" / "connect-dots" / "scripts" / "bridges.py")
tool = importlib.util.module_from_spec(spec)
spec.loader.exec_module(tool)


def test_lift_is_one_at_chance_and_safe_when_nothing_is_known():
    assert tool.lift(10, 100, 1000, 10_000) == 1.0
    assert tool.lift(5, 0, 1000, 10_000) == 0.0


def test_bridges_leave_out_other_names_broad_topics_and_chance():
    near = {"spasm": 40, "sick headache": 90, "medicine": 60, "noise": 2, "weather": 10}
    size = {"spasm": 1000, "sick headache": 100, "medicine": 50_000, "noise": 20, "weather": 9000}
    assert tool.pick_bridges(near, size, subject=1000, total=1_000_000) == ["spasm"]


def subject():
    return {"id": "migraine", "papers": 1000, "bridges": ["spasm", "calcium"], "name": {"spasm": "spasm", "calcium": "calcium"},
            "size": {"spasm": 1000, "calcium": 2000}, "total": 1_000_000, "when": ""}


@pytest.mark.parametrize(("both", "verdict"), [(2, "unconnected in print"), (5, "only a few"), (40, "already studied together")])
def test_a_pair_is_judged_on_exact_joint_papers(monkeypatch, both, verdict):
    monkeypatch.setattr(tool, "resolve", lambda name: name)
    monkeypatch.setattr(tool, "count", lambda where: both if "migraine" in where else 2000)
    monkeypatch.setattr(tool, "groups", lambda where, by: (50, {"spasm": ("spasm", 30), "calcium": ("calcium", 2)}))
    monkeypatch.setattr(tool, "fetch", lambda path, **q: {"results": [
        {"id": "W1", "doi": None, "title": q["filter"], "publication_year": 1984}]})
    text = tool.check(subject(), "magnesium")
    assert verdict in text and f"{both} of 2,000" in text
    assert "1 shared links: spasm (30)" in text  # calcium has too few papers to count
    assert text.count("(1984) W1") == 3  # one that joins them, and one on each side


def test_a_name_that_was_swapped_for_another_is_reported(monkeypatch, capsys):
    monkeypatch.setattr(tool, "fetch", lambda path, **q: {"results": [{"id": "https://x.org/keywords/a-b", "display_name": "A b"}]})
    assert tool.resolve("a B") == "a-b" and capsys.readouterr().out == ""
    assert tool.resolve("something else") == "a-b" and "is read as 'A b'" in capsys.readouterr().out


def test_a_spent_allowance_is_said_plainly_and_not_retried(monkeypatch, tmp_path):
    calls = []

    def refuse(url, timeout):
        calls.append(url)
        raise urllib.error.HTTPError(url, 429, "", {}, io.BytesIO(b"Insufficient budget ($0.0009 remaining)"))

    monkeypatch.setattr(tool, "CACHE", tmp_path)
    monkeypatch.setattr(tool.urllib.request, "urlopen", refuse)
    with pytest.raises(SystemExit, match="was not counted"):
        tool.fetch("works", filter="x")
    assert len(calls) == 1
