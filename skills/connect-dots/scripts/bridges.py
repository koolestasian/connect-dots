"""Check whether two things from different fields are really unconnected in print, and what would connect them.

Don Swanson's method, run over OpenAlex's papers: one literature ties the subject to B, another ties B to the
candidate, and hardly anyone ties the two ends together. For each candidate this shows how many papers already join it
to the subject, against what chance would give; the Bs both ends share; and papers to open on each side.
It judges pairs that someone proposes. It does not propose them: a version that ranked topics by shared Bs did no better
than chance. A shared B is only a co-mention. It becomes a
relationship when a paper on each side says how the one moves the other.

Usage: python bridges.py SUBJECT CANDIDATE [CANDIDATE ...] [--until 1987]
  Names are OpenAlex keywords; a near name finds the closest. --until YEAR uses only papers up to that year.
OpenAlex gives each network 1,000 free requests a day (about 15 for the subject and 15 for each candidate); set
OPENALEX_API_KEY for more. Answers are cached in ~/.cache/connect-dots.
"""

from __future__ import annotations

import argparse
import hashlib
import io
import json
import math
import os
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

API = "https://api.openalex.org/"
CACHE = Path.home() / ".cache" / "connect-dots"
BRIDGES = 99  # OpenAlex takes at most 100 alternatives in one filter
MIN_SHARED = 3  # papers that must tie each end to a B
MIN_LIFT = 3.0  # how many times more often than chance they must appear together
SAME_THING = 0.2  # a B whose papers are this often about the subject is another name for it, not a bridge
TOO_BROAD = 0.005  # and one this rarely about it says nothing specific
FEW = 10  # fewer joint papers than this can be read one by one


def fetch(path: str, **query: str) -> dict:
    url = API + path + "?" + urllib.parse.urlencode(sorted(query.items()), safe=":,|")
    saved = CACHE / (hashlib.sha256(url.encode()).hexdigest()[:24] + ".json")
    if saved.exists():
        return json.loads(saved.read_text(encoding="utf-8"))
    key = os.environ.get("OPENALEX_API_KEY")
    for wait in (1, 3, 9, 0):
        try:
            with urllib.request.urlopen(url + (f"&api_key={key}" if key else ""), timeout=60) as r:
                text = r.read().decode("utf-8")
            break
        except urllib.error.HTTPError as e:
            said = e.read().decode("utf-8", "replace")
            spent = e.code == 429 and "budget" in said.lower()
            if e.code == 429 and wait and not spent:
                time.sleep(wait)  # too many at once
                continue
            why = "today's free allowance is used up, so this was not counted; search by hand or try tomorrow" if spent else said[:300]
            raise SystemExit(f"OpenAlex refused ({e.code}): {why}") from None
    CACHE.mkdir(parents=True, exist_ok=True)
    saved.write_text(text, encoding="utf-8")
    return json.loads(text)


def last(url: str) -> str:
    return url.rsplit("/", 1)[-1]


def groups(where: str, by: str) -> tuple[int, dict[str, tuple[str, int]]]:
    """How many papers match, and the 200 largest groups among them as id -> (name, count)."""
    d = fetch("works", filter=where, group_by=by, per_page="200")
    return d["meta"]["count"], {last(g["key"]): (g["key_display_name"], g["count"]) for g in d["group_by"]}


def sizes(ids: list[str], when: str, share: float) -> dict[str, float]:
    """Papers carrying each keyword. For a limited period, counted there or, failing that, scaled from all years."""
    out: dict[str, float] = {}
    for i in range(0, len(ids), 100):
        part = ids[i:i + 100]
        either = "|".join(part)
        out.update({last(k["id"]): k["works_count"] * share for k in fetch("keywords", filter=f"id:{either}", per_page="100")["results"]})
        if when:
            counted = groups(f"keywords.id:{either}{when}", "keywords.id")[1]
            out.update({k: float(counted[k][1]) for k in part if k in counted})
    return out


def lift(both: int, a: int, b: int, total: int) -> float:
    return both * total / (a * b) if a and b else 0.0


def pick_bridges(near: dict[str, int], size: dict[str, float], subject: int, total: int) -> list[str]:
    """The Bs that say most about the subject: seen with it often, far beyond chance, and studied for other reasons too."""
    weight = {}
    for b, n in near.items():
        x = lift(n, size.get(b, 0), subject, total)
        if n >= MIN_SHARED and x >= MIN_LIFT and TOO_BROAD <= n / size[b] <= SAME_THING:
            weight[b] = n * math.log(x)
    return sorted(weight, key=lambda b: (-weight[b], b))[:BRIDGES]


def resolve(subject: str) -> str:
    hits = fetch("keywords", search=subject, per_page="5")["results"]
    if not hits:
        raise SystemExit(f"OpenAlex has no keyword for {subject!r}; try a plainer or broader name")
    exact = [k for k in hits if k["display_name"].lower() == subject.lower() or last(k["id"]) == subject]
    if not exact:
        print(f"{subject!r} is read as {hits[0]['display_name']!r}; if that is something else, use another name")
    return last((exact or hits)[0]["id"])


def count(where: str) -> int:
    return fetch("works", filter=where, per_page="1", select="id")["meta"]["count"]


def describe(subject: str, until: int | None) -> dict:
    """The subject's own papers and the Bs that say most about it."""
    when = f",to_publication_date:{until}-12-31" if until else ""
    c = resolve(subject)
    papers, near = groups(f"keywords.id:{c}{when}", "keywords.id")
    if papers < 50:
        raise SystemExit(f"only {papers} papers on {c}; use a broader subject")
    total = count(f"has_abstract:true|false{when}")
    size = sizes(sorted(near), when, total / count("has_abstract:true|false"))
    bridges = pick_bridges({k: v[1] for k, v in near.items() if k != c}, size, papers, total)
    return {"id": c, "papers": papers, "bridges": bridges, "name": {k: v[0] for k, v in near.items()}, "size": size, "total": total, "when": when}


def check(s: dict, candidate: str) -> str:
    c, when, total, a = s["id"], s["when"], s["total"], resolve(candidate)
    papers = count(f"keywords.id:{a}{when}")
    both = count(f"keywords.id:{c},keywords.id:{a}{when}")
    chance = papers * s["papers"] / total
    _, near = groups(f"keywords.id:{a},keywords.id:{'|'.join(s['bridges'])}{when}", "keywords.id")
    via = {b: x for b in s["bridges"] if b != a and b in near and near[b][1] >= MIN_SHARED
           and (x := lift(near[b][1], papers, s["size"].get(b, 0), total)) >= MIN_LIFT}
    order = sorted(via, key=lambda b: (-near[b][1] * math.log(via[b]), b))
    verdict = ("no more than chance: unconnected in print" if both <= max(1.0, chance)
               else "only a few: read them, they may already say it" if both < FEW else "already studied together")
    lines = [f"{c} and {a}: {both} of {papers:,} papers join them, chance gives {chance:.1f} ({verdict})",
             f"  {len(order)} shared links: " + (", ".join(f"{s['name'][b]} ({near[b][1]})" for b in order[:12]) or "none, so this gives no route between them")]
    pairs = ([(a, c, 3)] if both else []) + [(end, b, 2) for b in order[:2] for end in (a, c)]
    for x, y, n in pairs:
        top = fetch("works", filter=f"keywords.id:{x},keywords.id:{y}{when}", sort="cited_by_count:desc", per_page=str(n),
                    select="id,doi,title,publication_year")["results"]
        lines += [f"    {x} + {y}: {w['title']} ({w['publication_year']}) {w['doi'] or w['id']}" for w in top]
    return "\n".join(lines)


def main() -> None:
    p = argparse.ArgumentParser(description=(__doc__ or "").splitlines()[0])
    p.add_argument("subject")
    p.add_argument("candidates", nargs="+")
    p.add_argument("--until", type=int)
    args = p.parse_args()
    if isinstance(sys.stdout, io.TextIOWrapper):
        sys.stdout.reconfigure(encoding="utf-8")
    s = describe(args.subject, args.until)
    print("\n".join(check(s, a) for a in args.candidates))


if __name__ == "__main__":
    main()
