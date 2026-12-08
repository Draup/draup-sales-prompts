[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-team-and-stage) · [Playbooks](../../playbooks/README.md) · [Glossary](../../guides/glossary.md)

# Is this account ready for data platforms?

> **A 0–20 readiness score for data-platform modernisation at one account, with incumbents rated Red, Amber or Green (services rivals by share of engagements), a named owner with a dated why-now, an entry angle and four fact-based discovery questions.**

| Use it when | Team and stage | Format | Seller type | Time | Draup data |
|---|---|---|---|---|---|
| Before investing pursuit time in one account for a data-platform, lakehouse or analytics deal, or ahead of a first meeting. Use "Find accounts ripe for data platforms" instead to find accounts. | Sales › Qualify & compete, AM & CS › Expansion | Chat answer | Everyone | 4–6 min | Company profile & financials, Business priorities, Signals & news, Hiring, talent & locations, Tech stack & install base, Outsourcing & workloads, Deal records & providers, Executives & moves |

**Solution area:** Data platforms

**Before you start:** [connect Draup for Sales](../../guides/connect.md) in Claude, ChatGPT or Microsoft 365 Copilot, and run [Tell your AI about you](../../prompts/00-start-here/about-me.md) once in the chat so *What I sell*, territory and competitors fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Company]` | wideworldimporters.com |
| `[Competitor or incumbent (optional)]` | Databricks |
| `[What I sell]` | lakehouse modernisation and analytics services |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft 365 Copilot with Draup for Sales switched on.

```text
Act as my data-platform account strategist. Use Draup for Sales for every fact.

INPUTS (edit these)
- Company: [website, e.g. wideworldimporters.com]
- Competitor or incumbent (optional): [e.g. Databricks]
- What I sell: [one line, e.g. lakehouse modernisation and analytics services — skip if you ran the start-here prompt]

STEPS
1. Find [Company] by website (no match: retry once by name, show the match score); confirm it's the parent (ask if unsure). If it sells technology or services, drop priorities, news and hiring about its own products.
2. Money: latest revenue and growth, and Draup-estimated IT spend (direction only).
3. Intent: up to 6 priorities in Data Engineering, Business Intelligence & Analytics and Artificial Intelligence & Data Science naming data, analytics or a data outcome, newest first.
4. Current state: vendors ranked by products in Data Engineering and Business Intelligence & Analytics, sorted into legacy (Hadoop, Teradata, Informatica PowerCenter, older BI) and modern.
5. Capability: the top 15 data skills in postings, noting legacy and rising skills; last 5 full months vs the 5 before.
6. Incumbents: providers by active engagements at [Company] in the step-3 workloads, top 10, no agencies or research firms. Check any rival I named across the whole stack.
7. Owner: executives in Data Engineering or Business Intelligence & Analytics; keep data, analytics, CDO or CTO titles. If news names a different leader, say so.
8. Why now: the top 90-day news where [Company] is the actor, on data platforms, AI, leadership changes or acquisitions; if none, widen to 6 months and say so.

OUTPUT
- Bottom line: 2 sentences — verdict (Ready now 15+, Warming 10–14, Early under 10), score /20, and what it means for [What I sell].
- Recommended next step: the owner (name, full title), the action and the dated why-now; if missing, the title to find.
- "Readiness score": Dimension | Dated evidence | Score (0–4). Dimensions (editable): Intent, Legacy gap (legacy platforms still in use), Capability gap (4 = legacy skills still hired, platform skills rising), Buying pattern, Timing.
- "Incumbents": Vendor or provider | Footprint | Rating | Read. Rating: a services rival by share of active engagements in my workloads (30%+ Red, 10–29% Amber, under 10% Green); a software rival by usage (High Red; Medium or new in 12 months Amber; Low or absent Green; say if Low was ignored).
- "Entry angle": 2 sentences on one priority and one gap. "Discovery questions": 4, each opening with a dated fact.
- Gaps: what Draup didn't have.
- Detail: current state (Layer | Legacy | Modern | Read).

RULES
- Legacy skills in current job ads mean the old platform isn't retired; check usage before calling a vendor the standard.
- Competitor absent: analyse who is there. Big company, thin data: say "in-house or thin data", not Early.
- Products show footprint, not spend (say "fading", never "dropped"); engagements are Draup estimates, not contracts.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Date every fact. If Draup has no data, write "Not in Draup"; never fill gaps from memory. If a name returns nothing, retry once with Draup's spelling and say which worked.
- News: the company must be the actor. Drop stock chatter, political commentary, charity, awards, passing mentions, look-alikes, sister companies and re-dated stories. Keep any item that bears directly on What I sell, even if it's normally noise. Give date, source and headline.
- If sources conflict on a name or number, say so and don't repeat either as fact; treat single-source figures as unverified.
- Quarter and year labels follow the company's fiscal calendar and can run ahead of the calendar year; say so when they do.
- Counts apply every filter I set.
- People (professional information only): check titles against the function; flag subsidiary or branch staff; mark C-level profiles whose tenure or past employers don't fit "verify" and keep them out of drafted copy. No senior owner: pull the next page of 10 in the function once and look for Chief, EVP, CIO or "Head of" titles. End any list of people with one line: profiles found in the function, pages read, and how many were dropped and why. Never show or use the demographic fields (gender, ethnicity, age), emails, phones or social links some profiles carry.
- At most 2 tables up front (5 columns, 10 rows); reference tables go under "Detail". Keep to about 500 words including tables, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Bottom line and next step first: score [Company]'s readiness for data-platform modernisation (0–20) on five dated dimensions, rate the incumbents, name the owner with a dated why-now, and give 4 discovery questions.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Map the buying committee around the owner you found.
```

```text
Turn the entry angle into a 100-word email to the person in the next step.
```

```text
Show the 10 most recent data-engineering postings with title, date and the tools named.
```

```text
Re-score after I tell you what I learned in discovery.
```

## Tips for better results

- Add your rival or the incumbent you replace: finding it, or not, is often the deciding line.
- Legacy skills still in job ads (for example Hadoop) often mean the old platform is far from retired.
- A low score with a strong trigger is usually worth a call; a high score with no trigger is a nurture.

## Related prompts

- [Find accounts ripe for data platforms](../../prompts/07-solution-plays/data-targets.md): A ranked list of companies in your industry and territory most ready to buy data-platform modernisation, scored 0–10 and ranked on hiring per 1,000 staff, with a named person to call at the top 3 and a dated why-now.
- [Which tools their job ads are building](../../prompts/04-signals-and-timing/practice-shift.md): The software tools in the account's job ads, matched against its installed stack and sorted into New, Building, Core and Coasting, so you see where people and budget are moving before it hits the press, with a named person to call.
- [What they run in one tech area](../../prompts/03-tech-stack-and-displacement/stack-category.md): What they run in one area, ranked by how central each tool is, with your competitors rated Red, Amber or Green, stale tools set aside and a named person to call.
- [AI readiness against close peers](../../prompts/11-account-planning/ai-readiness.md): A read on the account's AI hiring, priorities, new tools and outsourced AI work, its AI hiring compared with up to 4 close peers, and who to raise it with.
- [Buying committee map](../../prompts/02-buyers-and-stakeholders/buying-committee-map.md): The buying committee by role, from economic buyer to user, with remit, tenure, recent moves and the angle for each person.

<details>
<summary>Under the hood: Draup tools this prompt typically uses</summary>

`get_account_id`, `get_account_financials_v3`, `get_account_priorities_v3`, `get_account_tech_stack_products_v3`, `accounts_hiring_demand_category_v3`, `get_deals_service_provider_v3`, `accounts_executives_key_executives_v3`, `get_signal_news_v3`

Status: **tested live**. Prompt id: `plays-data-readiness`.

</details>

---

[Back to Solution plays: by what you sell](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-team-and-stage) · [Playbooks](../../playbooks/README.md) · [Glossary](../../guides/glossary.md)
