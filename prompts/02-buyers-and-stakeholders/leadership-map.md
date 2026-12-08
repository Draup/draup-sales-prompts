[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-team-and-stage) · [Playbooks](../../playbooks/README.md) · [Glossary](../../guides/glossary.md)

# Leadership map (org-chart view)

> **A map of one company's leaders by function and seniority level, with subsidiary leaders set apart, recent arrivals and new-in-role leaders marked, and a named person to start with. A map by function and seniority, not a reporting chart: Draup has no reporting lines.**

| Use it when | Team and stage | Format | Seller type | Time | Draup data |
|---|---|---|---|---|---|
| When you're asked for "the org chart" of an account, or you need to see how leadership is laid out before planning coverage. Use “Buying committee map” instead when you want the people who decide on one deal, and "New leaders and warm intro paths" when you only want who just arrived. | Sales › Account research, AM & CS › Onboarding & handover | Chat answer | Everyone | 4–6 min | Signals & news, Executives & moves |

**Before you start:** [connect Draup for Sales](../../guides/connect.md) in Claude, ChatGPT or Microsoft 365 Copilot, and run [Tell your AI about you](../../prompts/00-start-here/about-me.md) once in the chat so *What I sell*, territory and competitors fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Company]` | northwindtraders.com |
| `[Functions (optional)]` | IT, Supply Chain (up to 2; default: the function closest to What I sell) |
| `[Region (optional)]` | United States of America (default: all regions) |
| `[What I sell]` | supply-chain planning software |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft 365 Copilot with Draup for Sales switched on.

```text
Act as my sales stakeholder analyst. Use Draup for Sales for every fact.

INPUTS (edit these)
- Company: [website, e.g. northwindtraders.com]
- Functions (optional): [up to 2 business functions to map in depth, e.g. IT, Supply Chain; default: the function closest to What I sell]
- Region (optional): [e.g. United States of America; default: all regions]
- What I sell: [one line, e.g. supply-chain planning software — skip if you ran the start-here prompt]

STEPS
1. Find [Company] by website (no match: retry once by name; show the match and score) and confirm it is the parent, not a subsidiary, brand or sister company; if unsure, ask me. Use Draup's exact name from then on.
2. Pull the company-wide leadership list, 10 per page, first 2 pages (Draup ranks the most senior first).
3. For each function I named (default: the one closest to [What I sell]), pull its first page of 10, with region only if I gave one. If no Chief, EVP, SVP or "Head of" title appears, pull the next page of 10 once (there is no title search, and the seniority filter is ignored).
4. Place each person by full profile title, never the seniority label: Level 1 (CEO and company-wide C-level), Level 2 (EVP, SVP, and heads, CFOs or CIOs of a division, group or segment), Level 3 (VP and regional heads). Many senior profiles carry no function tag: place them by title and say so.
5. Set apart anyone whose profile employer is a subsidiary or acquired brand.
6. Mark "New to company" (under 12 months there; give the previous employer) and "New in role" (under 12 months in the title, longer at the company).
7. Pull the top news item from the last 90 days where [Company] is the actor, for the next step.

OUTPUT
- Bottom line: 2 sentences — how leadership is laid out and what it means for [What I sell].
- Recommended next step: one person by name and full title, what to do and why now (one dated fact); if either is missing, say so and name the title to look for.
- One line, word for word: "Draup has no reporting lines. This is a map by function and seniority, not a reporting chart."
- "Top of the house" (up to 10): Level | Name | Full title | Function | Flag (New to company, New in role, verify).
- "[function] leaders", one table per function (up to 10): Level | Name | Full title and unit | Time in role | Flag.
- "Subsidiaries and brands": Name | Full title | Unit.
- "Recent arrivals and new in role": Name | Full title | Since (approx.) | Came from.
- Gaps: what Draup didn't have — worth asking in discovery.

RULES
- Never draw lines between people or write "reports to". Write "likely sits within [division]" only when a title names that division, and label it inferred.
- Say how many profiles you reviewed out of Draup's total.
- A division CFO or CIO is not the company's CFO or CIO, even when Draup labels the profile C-level.
- Draup's leadership data lags about 3 months, so the newest hires may be missing.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Date every fact. If Draup has no data, write "Not in Draup"; never fill gaps from memory. If a name returns nothing, retry once with Draup's spelling and say which worked.
- People: full profile title, not the seniority label; check it fits the function; flag subsidiary or branch staff; list everyone sharing a title (VP and SVP are mid-level in banks and consultancies). Mark C-level profiles whose tenure or past employers don't fit [Company] "verify" and keep them out of drafted copy. Professional information only. Never show or use the demographic fields (gender, ethnicity, age), emails, phones or social links some profiles carry. End any list of people with one line: profiles found in the function, pages read, and how many were dropped and why.
- News: [Company] must be the actor. Drop noise (outages, stock chatter, charity, awards, political commentary, look-alikes, re-dated stories), but keep any item that bears directly on What I sell, even if it's normally noise. If sources conflict on a name or number, say so and don't repeat either as fact. Treat single-source figures as unverified.
- Phone-first: Bottom line and Recommended next step first; at most 2 tables up front (5 columns and 10 rows max); the other tables under "Detail". Keep everything above the first table to about 150 words, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Leadership map of [Company] from Draup: top leaders company-wide, then leaders in [Functions], grouped by level from full titles. Set subsidiary leaders apart; mark new to company and new in role. Draup has no reporting lines, so say plainly this is not a reporting chart.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Run “Buying committee map” for the function where my offering lands.
```

```text
Add the next page of 10 for [Function] and update the map.
```

```text
Which of these leaders came from companies that are our customers?
```

```text
Turn the map into a one-slide outline I can paste into an account plan, keeping the no-reporting-lines line.
```

## Tips for better results

- Draup knows each leader's title, function, level and time in role, but not who reports to whom. Treat any reporting line as something to confirm in discovery.
- Name one or two functions. A map of every function at once runs long and thin.
- Division CFOs and CIOs often outrank the label Draup gives them or sit below it; the prompt places people by their full title for that reason.

## Related prompts

- [Buying committee map](../../prompts/02-buyers-and-stakeholders/buying-committee-map.md): The buying committee by role, from economic buyer to user, with remit, tenure, recent moves and the angle for each person.
- [New leaders and warm intro paths](../../prompts/02-buyers-and-stakeholders/new-leaders-warm-paths.md): Leaders who joined or were promoted recently in your area, where they came from, and current leaders who used to work at your customers, so you know who to congratulate and who can introduce you.
- [Executive meeting brief](../../prompts/02-buyers-and-stakeholders/executive-meeting-brief.md): A bottom line and meeting card with objective, opener, lead plays, the ask and what to avoid, then how the executive operates and talking points.

<details>
<summary>Under the hood: Draup tools this prompt typically uses</summary>

`get_account_id`, `accounts_executives_key_executives_v3`, `get_top_signals`

Status: **tested live**. Prompt id: `people-leadership-map`.

</details>

---

[Back to Buyers and stakeholders](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-team-and-stage) · [Playbooks](../../playbooks/README.md) · [Glossary](../../guides/glossary.md)
