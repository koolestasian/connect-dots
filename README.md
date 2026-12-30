# connect-dots

A skill for coding agents that looks for real connections between fields that don't read each other, tries to kill each one before showing it to you, and says what to do about the ones that survive.

In the 1980s Don Swanson noticed that papers on migraine and papers on magnesium described the two halves of one story, and almost nobody had put them together. This skill runs that kind of search on any subject: a research question, a product, a market or a trend.

## Install

### Claude Code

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

To update the plugin later, run in a terminal:

```
claude plugin marketplace update koolestasian
claude plugin update connect-dots@koolestasian
```

### Codex and other agents

Copy the folder `skills/connect-dots` into `~/.agents/skills/`, which Codex and some other agents read. Restart the agent, then ask it to "connect the dots" on something.

## What you need

- Claude Code, Codex or another agent that supports skills, with web search. If it can't run agents in parallel, the skill works through the fields one group at a time.
- Python 3.10 or later, or [uv](https://docs.astral.sh/uv/). There are no packages to install.
- Optional: an [OpenAlex](https://openalex.org) key in `OPENALEX_API_KEY`, if you use up the free daily allowance.

## What it does

1. Restates your subject in plain words, so other fields can recognise the problem.
2. Finds what is already measured in your subject's own field.
3. Looks for odd timing, costly commitments and missing actions that could point to a hidden cause.
4. Sends at least six agents to read unrelated disciplines at the same time.
5. Has two fresh agents compare everything found, with a few known links and false matches hidden in the list to check that the reading works.
6. Keeps a link only if there is an opened source on each side, then checks whether someone has already made it.
7. States a prediction that could prove the link wrong.
8. Puts an action beside each prediction: what to prepare now, what to do if an early signal appears, and when to stop.

It reports what survived, what died and why.

## Before you run it

- **It uses a lot of tokens.** One full run used about 800,000 tokens in the agents alone, before follow-up checks.
- **Often nothing survives.** That same run ended with no new link. The report then gives you the nearest miss.
- **What comes out is a lead, not a finding.** Check it before you rely on it.

## What it stores and sends

- Sourced links are saved on your computer in `~/.connect-dots/links.jsonl`, or in your project's `dots/links.jsonl` if you have one. Later runs build on them.
- `bridges.py` sends the topic names it checks to OpenAlex, a public index of papers, and caches the answers in `~/.cache/connect-dots`.
- Web searches go through whatever search tools your agent has. The skill tells it to keep names, client details and unpublished numbers out of them.

## Tests

```
uv run --no-project --with pytest pytest tests
```

## Licence

MIT
