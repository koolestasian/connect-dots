import importlib.util
import json
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("dots", ROOT / "skills" / "connect-dots" / "scripts" / "dots.py")
tool = importlib.util.module_from_spec(spec)
spec.loader.exec_module(tool)


def link(a, rel, b, field="health", **more):
    return {"from": a, "rel": rel, "to": b, "field": field, "date": "2026-12", "source": "https://x.org/a",
            "read": True, "note": "n", "added": "2026-12-29", **more}


def paths(links):
    return [r["path"] for r in tool.chains(links)]


def test_a_chain_crosses_fields_and_carries_the_direction():
    links = [link("aid", "raises", "exempt"), link("exempt", "lowers", "losses", "insurers")]
    (chain,) = tool.chains(links)
    assert chain["path"] == ["aid", "exempt", "losses"] and chain["sign"] == -1


def test_needs_and_prices_run_from_the_thing_depended_on():
    links = [link("rule", "raises", "losses"), link("fund", "prices", "losses", "finance")]
    assert paths(links) == [["rule", "losses", "fund"]]
    assert tool.chains(links)[0]["sign"] == 0


def test_no_chain_inside_one_field_or_between_ends_already_joined():
    one_field = [link("a", "raises", "b"), link("b", "raises", "c")]
    assert paths(one_field) == []
    two_fields = [link("a", "raises", "b"), link("b", "raises", "c", "law")]
    assert paths(two_fields) == [["a", "b", "c"]]
    assert paths([*two_fields, link("c", "measures", "a", "law")]) == []


def test_chains_stop_at_the_limit_and_shorter_copies_are_dropped():
    links = [link(f"s{i}", "raises", f"s{i + 1}", f"field {i}") for i in range(6)]
    found = paths(links)
    assert {len(p) - 1 for p in found} == {tool.MAX_LINKS}
    assert len(found) == 3


def test_a_loop_ends():
    assert paths([link("a", "raises", "b"), link("b", "raises", "a", "law")]) == []


def test_a_hidden_quantity_needs_two_fields_and_a_field_without_a_number():
    links = [link("silence", "raises", "losses"), link("silence", "lowers", "aid", "food"),
             link("fund", "pays_for", "silence", "finance"), link("study", "measures", "silence")]
    (hole,) = tool.holes(links)
    assert hole["thing"] == "silence" and hole["not measured in"] == ["food"]
    assert tool.holes([*links, link("other study", "measures", "silence", "food")]) == []
    assert tool.holes(links[:1]) == []


def test_linked_names_are_two_things_and_likeness_alone_is_no_chain():
    links = [link("gain from a second drug", "works_like", "gain from a second support"),
             link("gain from a second support", "works_like", "gain from a second lesson", "teaching")]
    assert tool.lookalikes(links[:1]) == [] and tool.chains(links) == []


def test_one_mechanism_in_two_fields_carries_what_moves_it_across():
    links = [link("more trials per plant", "raises", "yield forecasts", "breeding"),
             link("yield forecasts", "works_like", "forecasts for people", "breeding")]  # always spans two fields
    (chain,) = tool.chains(links)
    assert chain["path"] == ["more trials per plant", "yield forecasts", "forecasts for people"] and chain["sign"] == 0
    assert tool.holes(links) == []
    assert "<-works_like->" in tool.report(links)


def test_clashes_cover_opposite_links_routes_and_null_results():
    assert tool.clashes([link("a", "raises", "b"), link("a", "lowers", "b", "law")])
    assert tool.clashes([link("a", "raises", "b"), link("b", "raises", "c"), link("a", "lowers", "c")])
    assert tool.clashes([link("a", "raises", "b"), link("a", "no_effect", "b")])
    assert tool.clashes([link("a", "raises", "b"), link("a", "no_effect", "c")]) == []


def test_two_names_for_one_thing_are_called_out():
    links = [link("people who lose Medicaid", "raises", "x"), link("y", "raises", "the people losing Medicaid"),
             link("people that lose Medicaid", "raises", "z")]
    assert ("people that lose Medicaid", "people who lose Medicaid") in tool.lookalikes(links)


@pytest.mark.parametrize("bad", [{"rel": "relates to"}, {"source": "a colleague"}, {"read": "yes"}, {"date": "soon"},
                                 {"field": " "}, {"note": None}, {"to": "a"}])
def test_a_malformed_link_fails_loudly(bad):
    with pytest.raises(ValueError, match="line 1"):
        tool.load(json.dumps(link("a", "raises", "b") | bad))


def test_the_forgotten_half_may_be_very_old():
    assert tool.load(json.dumps(link("a", "raises", "b", date="1886-05")))


def test_words_narrow_the_report_and_unopened_sources_show():
    links = [link("aid", "raises", "exempt"), link("exempt", "lowers", "losses", "law", read=False)]
    assert "[source not opened]" in tool.report(links)
    assert "Chains nobody on the map has joined: none" in tool.report(links, ["tax"])
    assert "Chains nobody on the map has joined: none" in tool.report(links, ["ore"])  # not the end of "more"


def test_a_project_map_wins_over_the_shared_one(tmp_path, monkeypatch):
    monkeypatch.setattr(tool, "SHARED", tmp_path / "shared.jsonl")
    deep = tmp_path / "project" / "src" / "deep"
    deep.mkdir(parents=True)
    assert tool.find_map(deep) == tool.SHARED
    own = tmp_path / "project" / "research" / "dots" / "links.jsonl"
    own.parent.mkdir(parents=True)
    own.write_text("", encoding="utf-8")
    assert tool.find_map(deep) == own


def test_names_lists_each_thing_once_with_its_fields():
    links = [link("rain", "raises", "floods", "weather"), link("floods", "raises", "claims", "insurance")]
    assert tool.names(links, []).splitlines() == ["claims  (insurance)", "floods  (insurance, weather)", "rain  (weather)"]
    assert tool.names(links, ["flo"]) == "floods  (insurance, weather)"

@pytest.mark.parametrize("rel,read", [("inconclusive", True), ("no_effect", False)])
def test_unresolved_evidence_does_not_hide_a_route(rel, read):
    links = [link("a", "raises", "b"), link("b", "raises", "c", "law"),
             link("a", rel, "c", read=read, note="wide interval")]
    assert paths(tool.load("\n".join(map(json.dumps, links)))) == [["a", "b", "c"]]
    assert "wide interval" in tool.report(links)
    if read:
        assert not tool.clashes(links)
