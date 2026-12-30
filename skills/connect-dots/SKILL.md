---
name: connect-dots
description: Find testable connections across fields using causal chains, shared mechanisms and independent traces of a hidden cause. Check evidence and prior work. Works in any project and on any subject - research, product, business, engineering, writing, policy. Use when the user says connect the dots, asks what other fields know about a problem, asks where something is heading or where an opening is, is stuck on a problem that its own field has not solved, or is about to choose a direction.
---

Find a testable connection between fields and show the user how to get ahead of it. Separate what each source measured, what you infer, what appears new within the search and what you recommend.

Use the subject, problem or trend in the user's request or skill invocation. If none is given, take the main open problem in this conversation, then the one the project's own notes put first. Say in one line which you took.

Use the host's available tools and respect its permissions. If parallel agents are unavailable or limited, work in batches or use the sequential procedure in step 4. Disclose missing checks and never count a self-review as independent.

Look for three patterns.

- **A hidden chain.** One field shows that A moves B. Another shows that B moves C. Test whether the first change could reach C and search for prior work.
- **One mechanism, two names.** The same thing happens in both fields, so what one has already solved or measured, the other can take.
- **A hidden cause leaves several traces.** A change H could produce A and C in different places. Ask what costly action would make sense before H becomes public. Trace reports back to their origins. Two stories repeating one announcement count once. Compare against an ordinary rival such as seasonal demand. Predict a third trace with a date and a place it should be absent. Keep this as a hypothesis until checked.

For a chain ask whether A changes B and whether changing B could move C in the receiving setting. B need never change A. For an analogy name the shared constraint and the condition that could reverse the prediction. A resemblance alone earns no credit.

## How

1. **Say the subject without its jargon.** One sentence: what moves what, and which part nobody can explain, predict or fix. Another field can only recognise its own problem in plain words. "Users drop out of onboarding" becomes "people stop partway through a sequence of steps whose reward comes at the end".
2. **Find the near half first.** In the subject's own field, open sources that show what moves the outcome, each with a number and something to compare it against. A bare share ("93% came back within a month") shows no movement, so leave it out here, not at the end. Pick four to eight of these movers, including dull or overlooked ones, and put each in plain words too. They are the Bs. Every link will hang on one, so without this step ideas arrive with only one side sourced. If fewer than three are left, report the search gap: say so before going on, because the search will probably come back empty, and use movers of the nearest outcome it has measured, marked as that. Note in a line what the field already borrows from others. In the same turn, run `dots.py --names`: reuse a name already on the map for any B that is the same thing, since halves found in earlier runs then join at once and need no search. Also try each search tool once, and give the agents only those that answered within a minute; one dead service can hold up a whole run.
   Before showing anyone the movers, make one independent pass using only the plain problem. Look for odd timing, a costly commitment, a missing expected action or a changed denominator. Record the dated observation and its usual comparison. Check whether an absence was actually observable. Keep clues without effect estimates for testing only. This pass can reveal a cause outside the initial list.

3. **Ask every discipline at once for the far half.** This is where the scale comes from, and it comes from different knowledge, not from more copies of the same agent. Send at least six fresh agents in one message, so that they run side by side: two for the natural sciences and medicine, two for engineering, operations and trades, two for people, markets, law, history and the arts. Each takes about four disciplines, mostly ones with no apparent connection to the subject. More agents with less to read each are faster than a few with a lot. Assign them fields to read, not characters to play. Give them the plain sentence, the movers and what the field already borrows, but never your own guesses about the answer. Ask: what does your field know that moves any of these, or that works the same way? Each returns up to four halves (the field, what moves which B, using the exact name of the B, why it does, the number, the source it opened), and lists separately the disciplines it searched and found empty and those it did not reach. They may add a B if they also source that it moves the outcome. They write no files. What people do counts as well as what they publish: job posts, laws with start dates, contracts, court filings, prices, products quietly dropped.

   Advice from next door is ordinary reading, not a hidden link. Research on retirement saving is next door to a budgeting app. If the people working on the subject would already know the field, look further away.
4. **Put all the halves side by side.** One agent rarely holds both halves of a hidden link, so they have to meet, but only once every group has answered alone. Agents that see each other's ideas first drift to the same few.
   - Write every half into one numbered list, near and far, from this run and from the map. One line each: what moves what, why it does, the number. Take the why from the source; a claim without its why can hardly be matched.
   - Hide three or four links in the list that are already known between two of its fields, both halves apart and unmarked. Also mix in plausible mismatches with different units, populations or timing. Set the answer key first. Report known recoveries and false matches separately, excluding controls from discoveries. Recovery tests joining only.
   - Give the whole list to two fresh agents that do not see each other. Ask which entries share a specific mechanism, join end to end, or independently point to the same hidden cause, so that what one field has measured gives another a prediction it could test. For each: what would break it, and whether they know of anyone who has joined the two. Tell them there may be none.
   - Make them read it all. Never shortlist by similarity score, embeddings or shared words: in our test that would have missed all 8 known links, and two agents who read the lists whole found all 8 between them.
   - Send each join back to the agent that supplied the other half: is this the same B, and what would break it?
   - Never vote. A hidden link is one that almost nobody knows, so a majority throws it out. One join with both halves sourced goes on to the next step. For a common cause, keep independent observations separate from proposed causal arrows. Never encode a guess as a measured effect. A join between two far fields that never reaches the subject goes on the map, not in the report.

   For more scale, do the same with whole collections of findings, if both fields have them. One agent read 250 findings against 1,500 in under five minutes. To cover more, add agents rather than longer lists. If you cannot start agents, take the groups one after another, write each one's halves down before starting the next, then read the full list yourself.
5. **Demand both sides.** This is where the precision comes from. A chain stays only with an opened source on each side, with a number that has something to compare against: one that A moves B, another that B moves C. For one mechanism with two names, one source that it works that way in each field. For a hidden cause require two independent dated observations with comparisons and evidence that the proposed cause could produce each. Label associations and check units, populations, timing, incentives and denominators before transferring any result. Do not ask for a source that measured the whole route from A to C: if there is one, the link is not hidden. B must be the same thing on both sides, not one word for two things. Open both sources of every link you will report, and of the nearest miss, yourself. A search summary is not a source; an abstract is, if it gives the number and the comparison, and you say that is all you read. If a site refuses, look for another copy.
6. **Check that it is hidden.** For subjects that papers cover, run `bridges.py "subject" "candidate"` on the links that survived step 5. It takes short topic names, not the sentence, and says which it used. It counts the papers that join the two against what chance would give, lists what both ends share, and names papers to open. Its free daily allowance is small; if it refuses, search with whatever paper search you have and say the pair was not counted. Then search in plain words and in each field's own words, because two fields rarely share a name for one thing. For products and markets, also search for anyone selling or doing it. Being used elsewhere is fine; what must be new is joining it to this subject. If someone has, credit them. Retain a known connection as an application only if it changes a decision. State the search scope and date. Zero hits cannot establish priority.
7. **Add it to the map.** One line for each sourced half, near and far, including those whose partner failed. Use the quantities actually measured in that field. Keep proposed transfers separate. A later run may supply it. Review legacy `no_effect` notes for missing bounds and proxy mismatches before treating them as settled. Then run `dots.py`. It walks links from every earlier run and prints chains that nobody proposed. Check those the same way.
8. **Say what else must be true.** State a prediction that could fail. Choose what the new mechanism predicts and the field's own explanation does not. Before looking, specify the population, comparison, expected direction, meaningful size, deadline and what would favor the rival. Respect project data rules. Label retrospective checks exploratory. Score the exact prediction even when it loses. A clean contradiction rejects that prediction within its scope. A proxy mismatch, missing outcome or imprecise estimate leaves the broader mechanism unresolved. Park it with one specific observation that would reopen it. Never rescue the original score by changing the test. Record only measured relations on the map. Keep unresolved predictions in the report.

9. **Turn each connection into a decision.** For every bet, prediction or useful connection you present, put the action beside it. Work back from the user's goal. If this happens, what gets scarce, who feels it first, and what could the user have ready before everyone else reacts?
   - **Prepare now.** Give one specific, inexpensive step and what it produces. Explain why starting early helps and what stays useful if the forecast misses. Prefer a step within the user's control.
   - **If X, do Y.** Name an observable early signal, where and when to check, and the concrete move it unlocks. The signal should arrive while there is still time to act. If the forecast itself comes true, say how to use the preparation. Label suggested thresholds as judgment calls. Keep the forecast's original resolution rule separate.
   - **Stop or switch.** Give the observation or deadline that makes further effort a bad trade and what to do instead. For a weak clue, the best action can be to wait for a specific trigger. If nothing would change a decision, say so. Never manufacture a business opportunity.

   Keep this brief. If several bets share one useful first step, show it once and point to it from each. Prioritize by lead time, downside and usefulness across outcomes as well as probability. For a product idea, name the prospective buyer and the smallest test of demand before building. Recommend actions within the user's constraints. A forecast gives no authority to spend, publish, trade or contact anyone.

Do not rank ideas by how novel a model finds them, or by how many keywords they share. In the tests we found and ran, neither picked out the real ones.

## The tools

Both scripts use the Python standard library. Resolve `<skill-dir>` to the directory containing this SKILL.md, normally `~/.agents/skills/connect-dots`. Substitute its absolute path before running these commands. Keep the working directory in the user's project so the right map is selected.

```
uv run --no-project python "<skill-dir>/scripts/bridges.py" "subject" "candidate"
uv run --no-project python "<skill-dir>/scripts/dots.py" [word ...] [--names] [--map FILE]
```

Without `uv`, use `python3` or `python` (3.10 or later). If the host cannot run scripts, compare the sourced links manually and disclose that the automated checks were skipped. `bridges.py` sends the words you type to OpenAlex, a public index of papers.

## The map

Run `dots.py` from the project's folder, or name the file with `--map`; it prints which map it uses. A project's own map comes first: `dots/links.jsonl` or `research/dots/links.jsonl`, in the working folder or one above it. Otherwise it is the shared map, `~/.connect-dots/links.jsonl`, which grows across all projects. Create the shared one if neither exists. Start a project map only if the user wants one, or if the links should not be seen from other projects.

```json
{"from": "magnesium", "rel": "lowers", "to": "spasm of blood vessels", "field": "physiology", "date": "1984-04", "source": "https://...", "read": true, "note": "what was found, with the number", "added": "2026-12-29"}
```

`rel` is `raises`, `lowers`, `needs`, `prices`, `pays_for`, `measures`, `no_effect` (direct test rules out a meaningful effect, give bounds and scope in the note), `inconclusive` (direct test too imprecise, no directional inference) or `works_like` (one mechanism, two names; the note says which mechanism). Use `measures` when a field has a way to put a number on the thing itself. Name things as quantities, and reuse the names already there: two names for one thing hide every route through it, and one name for two things invents routes. `read` is true only if the source itself was opened; if that was only the abstract, say so in the note. `date` is when the source came out; a year is enough, and if it shows none, use the year you read it and say so.

## Report

Lead with the strongest testable inference, odds and resolution rule for forecasts. Score evidence, novelty and practical value separately. For the best unresolved clue, give the rival, cheapest deciding observation and stop condition. Then give the few that survived, strongest first. For each: the relationship in one plain sentence; the two halves with their sources and numbers; how many papers join them and what chance would give, if you counted; what it predicts; the best reason it may be wrong; and what it changes in the work at hand. Then how many links were proposed and how many survived, and why the best of the rest died. None is a fine answer; then give the nearest miss and what killed it. Say which links only appeared when the halves were read side by side, and how many of the hidden known links came back. Useful ideas with only one side sourced are not links: at most three, one line each, under a heading that says so.

Before finishing, check that every retained prediction or connection has its own actionable advice. Lead the recommendations with the one move worth making first. When saving bets, keep the actions beside them or link them by ID, preserving the original odds and tests.

These are leads. If the project has its own rules for evidence, bets or experiments, they decide what happens next.

## Keep private things private

Searches, `bridges.py` and the shared map get the plain sentence and public facts only: no names, client details, unpublished numbers or code from the project. Nothing about private individuals.

## Examples

**From forecast to action (illustrative).** If employers start closing jobs at an application cap, a good work sample takes longer to prepare than the window may stay open. Draft one now. Check the next ten suitable postings on employer sites. If two close before your next daily check, turn on instant alerts just for those employers and attach the relevant sample after checking fit. Otherwise keep the daily digest. Two in ten is a suggested time-management rule. It does not tell us why the jobs closed.

**A chain (Don Swanson, 1988).** Papers on migraine described spasm of blood vessels and a wave of silence crossing the brain. Papers on magnesium showed that it lowers both. Up to 1987 only a couple of papers mentioned the two together. He started from what was known to move migraine and looked for anything elsewhere that moved the same things. He proposed that magnesium helps migraine; trials came later, with mixed results.

**One mechanism, two names (Schoonderwoerd and colleagues, 1996).** Ants lay scent as they walk and scent fades, so shorter paths are marked faster and stale ones are forgotten. A telephone network has the same problem: find the quick route while conditions keep changing. They let simple "ants" mark routes through a simulated phone network, and it dropped fewer calls than fixed shortest-path routing. The shared part is reinforcement with fading. Take the fading away and both get stuck on old routes, which is a prediction either field can test.
