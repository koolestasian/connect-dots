"""Show the relationships between fields that a map of sourced links implies and no single source states.

Each line of the map is one sourced link between two things, from any field. The report shows:
- chains: short routes across fields whose two ends no link on the map joins
- hidden quantities: one thing that several fields depend on, and which of them have no link that measures it
- clashes: links that disagree about the direction of an effect
All of it is a lead for /connect-dots and never evidence.
Usage: python dots.py [word ...] [--names] [--map FILE]   (words: only leads that contain one of them)
Without --map it uses the project's own map (dots/links.jsonl or research/dots/links.jsonl, here or in a folder above),
and otherwise the shared one, ~/.connect-dots/links.jsonl.
"""

from __future__ import annotations

import argparse
import io
import json
import re
import sys
from collections import Counter, defaultdict
from collections.abc import Sequence
from pathlib import Path

SHARED = Path.home() / ".connect-dots" / "links.jsonl"
IN_PROJECT = ("dots/links.jsonl", "research/dots/links.jsonl")
# Which way influence runs, and its sign. "A needs B" and "A prices B" both mean B moves A.
# "A works_like B" is one mechanism under two names in two fields: what moves the one should move the other.
# Inconclusive evidence cannot settle a route. Analogies transfer questions without guaranteeing direction.
RELATIONS = {"raises": (1, 1), "lowers": (1, -1), "needs": (-1, 1), "prices": (-1, 0), "works_like": (1, 0),
             "measures": None, "pays_for": None, "no_effect": None, "inconclusive": None}
TEXT = ("from", "to", "field", "note")
MAX_LINKS = 4  # paths helped models most at about four steps and hardly at eight (HypoKG 2026)
SHOWN = 8
FILLER = {"a", "an", "and", "for", "in", "of", "on", "or", "the", "their", "to", "who", "with"}


def find_map(start: Path) -> Path:
    """The project's own map if it has one, otherwise the shared map."""
    for folder in (start, *start.parents):
        for place in IN_PROJECT:
            if (folder / place).is_file():
                return folder / place
    return SHARED


def load(text: str) -> list[dict]:
    """Read the links. A malformed line raises, so it cannot silently drop off the map."""
    links = []
    for number, line in enumerate(text.splitlines(), 1):
        if not line.strip():
            continue
        try:
            link = json.loads(line)
        except json.JSONDecodeError as e:
            raise ValueError(f"line {number}: not JSON ({e})") from None
        wrong = [k for k in TEXT if not isinstance(link.get(k), str) or not link[k].strip()]
        if link.get("rel") not in RELATIONS:
            wrong.append(f"rel (one of {', '.join(RELATIONS)})")
        wrong += [k for k in ("date", "added") if not re.fullmatch(r"(1[6-9]|20)\d\d(-\d\d){0,2}", str(link.get(k)))]
        if not re.match(r"https?://\S+$|[\w.-]+(/[\w. -]+)+$", str(link.get("source"))):
            wrong.append("source (a URL or a file path inside the project)")
        if not isinstance(link.get("read"), bool):
            wrong.append("read (true only if the source itself was opened)")
        if link.get("from") == link.get("to"):
            wrong.append("from and to are the same")
        if wrong:
            raise ValueError(f"line {number}: fix {'; '.join(wrong)}")
        links.append(link)
    return links


def influence(links: list[dict]) -> dict[str, list[tuple[str, int, dict]]]:
    """For each thing, what it moves: (thing moved, sign or 0 if unknown, the link)."""
    out = defaultdict(list)
    for link in links:
        if RELATIONS[link["rel"]]:
            way, sign = RELATIONS[link["rel"]]
            source, target = (link["from"], link["to"]) if way > 0 else (link["to"], link["from"])
            out[source].append((target, sign, link))
            if link["rel"] == "works_like":
                out[target].append((source, sign, link))
    return out


def holes(links: list[dict]) -> list[dict]:
    """Things that two or more fields depend on, where some of those fields have no link that measures it."""
    found = []
    for thing, moved in influence(links).items():
        fields = {link["field"] for _, _, link in moved if link["rel"] != "works_like"}
        measured = {x["field"] for x in links if x["rel"] == "measures" and x["to"] == thing}
        if len(fields) > 1 and fields - measured:
            found.append({"thing": thing, "fields": sorted(fields), "not measured in": sorted(fields - measured)})
    return sorted(found, key=lambda h: (-len(h["not measured in"]), h["thing"]))


def routes(links: list[dict]) -> list[dict]:
    """Every causal route of two to MAX_LINKS links that visits nothing twice."""
    moves, found = influence(links), []

    def walk(path: list[str], sign: int, used: list[dict]) -> None:
        if len(used) > 1:
            found.append({"path": path, "sign": sign, "links": used})
        if len(used) < MAX_LINKS:
            for target, step, link in moves.get(path[-1], []):
                if target not in path:
                    walk([*path, target], sign * step, [*used, link])

    for start in list(moves):
        walk([start], 1, [])
    return found


def chains(links: list[dict]) -> list[dict]:
    """Routes across fields whose ends nobody on the map has joined, most fields first, hubs last."""
    joined = {frozenset((x["from"], x["to"])) for x in links
              if x["rel"] != "inconclusive" and x["read"]}
    degree = Counter(end for x in links for end in (x["from"], x["to"]))
    candidates = []
    for r in routes(links):
        r["fields"] = {x["field"] for x in r["links"]}
        r["unread"] = sum(not x["read"] for x in r["links"])
        r["hub"] = max(degree[thing] for thing in r["path"][1:-1])
        same = [x["rel"] == "works_like" for x in r["links"]]
        crosses = not all(same) and (any(same) or len(r["fields"]) > 1)
        if crosses and frozenset((r["path"][0], r["path"][-1])) not in joined:
            candidates.append(r)
    candidates.sort(key=lambda r: (-len(r["fields"]), r["unread"], r["hub"], -len(r["path"]), r["path"]))
    best: list[dict] = []
    for r in candidates:
        route = "\0".join(r["path"])
        same_ends = any((r["path"][0], r["path"][-1]) == (b["path"][0], b["path"][-1]) for b in best)
        if not same_ends and not any(route in "\0".join(b["path"]) for b in best):
            best.append(r)
    return best


def clashes(links: list[dict]) -> list[str]:
    """Two links, or a link and a route, that push the same thing in opposite directions."""
    direct = defaultdict(set)
    for source, moved in influence(links).items():
        for target, sign, _ in moved:
            direct[source, target].add(sign)
    out = [f"{a} -> {b}: sources disagree on the direction" for (a, b), signs in direct.items() if {1, -1} <= signs]
    out += [f"{x['from']} -> {x['to']}: one source finds an effect and another finds none"
            for x in links if x["rel"] == "no_effect" and direct.get((x["from"], x["to"]))]
    for r in routes(links):
        ends = r["path"][0], r["path"][-1]
        if r["sign"] and -r["sign"] in direct.get(ends, ()):
            out.append(f"{ends[0]} -> {ends[1]}: the direct link and the route through {', '.join(r['path'][1:-1])} disagree")
    return sorted(set(out))


def lookalikes(links: list[dict]) -> list[tuple[str, str]]:
    """Names that probably mean one thing. Two names for one thing hide every route through it. Linked names are two things."""
    linked = {frozenset((x["from"], x["to"])) for x in links}
    names = sorted({end for x in links for end in (x["from"], x["to"])})
    words = {n: {w.rstrip("s") for w in re.findall(r"[a-z0-9]+", n.lower())} - FILLER for n in names}
    return [(a, b) for i, a in enumerate(names) for b in names[i + 1:]
            if frozenset((a, b)) not in linked and words[a] | words[b] and len(words[a] & words[b]) / len(words[a] | words[b]) >= 0.6]


def show(r: dict) -> str:
    ends = {1: "more of the first, more of the last", -1: "more of the first, less of the last", 0: "direction not known"}
    text = r["path"][0]
    for thing, link in zip(r["path"][1:], r["links"], strict=True):
        forward = link["to"] == thing
        step = "<-works_like->" if link["rel"] == "works_like" else f"--{link['rel']}-->" if forward else f"<--{link['rel']}--"
        text += f"\n    {step} {thing}{'' if link['read'] else ' [source not opened]'}"
    return f"  {text}\n    ({ends[r['sign']]}; fields: {', '.join(sorted(r['fields']))})"


def report(links: list[dict], only: Sequence[str] = ()) -> str:
    def keep(text: str) -> bool:
        return not only or any(re.search(r"\b" + re.escape(w), text, re.I) for w in only)

    def section(title: str, lines: list[str]) -> list[str]:
        lines = [x for x in lines if keep(x)]
        more = [f"  ... and {len(lines) - SHOWN} more; name a word to narrow it"] if len(lines) > SHOWN else []
        return ["", f"{title}: {len(lines) or 'none'}", *lines[:SHOWN], *more]

    things = {end for x in links for end in (x["from"], x["to"])}
    out = [f"Map (leads, not evidence): {len(links)} links, {len(things)} things, {len({x['field'] for x in links})} "
           f"fields; {sum(not x['read'] for x in links)} links not opened at source"]
    out += section("Chains nobody on the map has joined", [show(r) for r in chains(links)])
    out += section("Hidden quantities", [
        f"  {h['thing']}\n    (moves: {', '.join(h['fields'])}; not measured in: {', '.join(h['not measured in'])})" for h in holes(links)])
    out += section("Check scope and precision before relying on a null", [
        f"  {x['from']} -> {x['to']} [{x['rel']}{'' if x['read'] else ', source not opened'}] {x['note']}"
        for x in links if x["rel"] in {"no_effect", "inconclusive"}])
    out += section("Clashes", [f"  {x}" for x in clashes(links)])
    out += section("Names to compare before merging", [f"  {a} | {b}" for a, b in lookalikes(links)])
    return "\n".join(out)


def names(links: list[dict], only: list[str]) -> str:
    """Every thing on the map and the fields that mention it, so that a new link can use the same name."""
    seen = defaultdict(set)
    for x in links:
        for end in ("from", "to"):
            seen[x[end]].add(x["field"])
    return "\n".join(f"{n}  ({', '.join(sorted(f))})" for n, f in sorted(seen.items())
                     if not only or any(re.search(r"\b" + re.escape(w), n, re.IGNORECASE) for w in only))


def main() -> None:
    p = argparse.ArgumentParser(description=(__doc__ or "").splitlines()[0])
    p.add_argument("words", nargs="*")
    p.add_argument("--map", type=Path)
    p.add_argument("--names", action="store_true", help="list the things on the map, to reuse their exact names")
    args = p.parse_args()
    if isinstance(sys.stdout, io.TextIOWrapper):
        sys.stdout.reconfigure(encoding="utf-8")
    path = args.map or find_map(Path.cwd())
    print(f"Map file: {path}")
    if not path.is_file():
        print("It does not exist yet. Create it with one link per line.")
        return
    links = load(path.read_text(encoding="utf-8"))
    print(names(links, args.words) if args.names else report(links, args.words))


if __name__ == "__main__":
    main()
