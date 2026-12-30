# connect-dots

A Claude Code skill that looks for real connections between fields that don't read each other, and tries to kill each one before showing it to you.

In the 1980s Don Swanson noticed that papers on migraine and papers on magnesium described the two halves of one story, and almost nobody had put them together. This skill runs that kind of search on any subject: a research question, a product, a market or a trend.

## Install

In Claude Code:

```
/plugin marketplace add koolestasian/connect-dots
/plugin install connect-dots@koolestasian
```

Then start it with a subject:

```
/connect-dots:connect-dots why do people stop using budgeting apps
```

You can also just ask Claude to "connect the dots" on something.

**Without the plugin system:** copy the folder `skills/connect-dots` into `~/.claude/skills/`. The command is then `/connect-dots`.

## What you need

- Claude Code with web search.
- Python 3.10 or later, or [uv](https://docs.astral.sh/uv/). There are no packages to install.
- Optional: an [OpenAlex](https://openalex.org) key in `OPENALEX_API_KEY`, if you use up the free daily allowance.

## What it does

1. Restates your subject in plain words, so other fields can recognise the problem.
2. Finds what is already measured in your subject's own field.
3. Sends at least six agents to read unrelated disciplines at the same time.
4. Has two fresh agents compare everything found, with a few known links hidden in the list to check that the reading works.
5. Keeps a link only if there is an opened source on each side, then checks whether someone has already made it.
6. States a prediction that could prove the link wrong.

It reports what survived, what died and why.

## Before you run it

- **It uses a lot of tokens.** One full run used about 800,000 tokens in the agents alone, before follow-up checks.
- **Often nothing survives.** That same run ended with no new link. The report then gives you the nearest miss.
- **What comes out is a lead, not a finding.** Check it before you rely on it.

## What it stores and sends

- Sourced links are saved on your computer in `~/.connect-dots/links.jsonl`, or in your project's `dots/links.jsonl` if you have one. Later runs build on them.
- `bridges.py` sends the topic names it checks to OpenAlex, a public index of papers, and caches the answers in `~/.cache/connect-dots`.
- Web searches go through whatever search tools your Claude Code has. The skill tells Claude to keep names, client details and unpublished numbers out of them.

## Tests

```
uv run --no-project --with pytest pytest tests
```

## Licence

MIT
