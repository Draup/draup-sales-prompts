[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-team-and-stage) · [Playbooks](../../playbooks/README.md) · [Glossary](../../guides/glossary.md)

# Check sponsor risk and relationship gaps

> **A risk read on your executive sponsor (tenure, new bosses, announced changes), a coverage grid of who you know versus who matters, likely successors and the 3 named relationships to build next.**

| Use it when | Team and stage | Format | Seller type | Time | Draup data |
|---|---|---|---|---|---|
| Before a renewal or expansion, after a reorganisation, or when one sponsor carries the account. Use this for relationship coverage; use “Renewal risk radar” for the whole account's risk, including competitors. | AM & CS › Account health, AM & CS › Renewal & retention | Chat answer | Everyone | 4–6 min | Signals & news, Executives & moves |

**Before you start:** [connect Draup for Sales](../../guides/connect.md) in Claude, ChatGPT or Microsoft 365 Copilot, and run [Tell your AI about you](../../prompts/00-start-here/about-me.md) once in the chat so *What I sell*, territory and competitors fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Company]` | contosopay.com |
| `[Our sponsor]` | sponsor's name, SVP Data Platforms (or my saved account notes) |
| `[Who we know (optional)]` | Director Data Engineering; Head of IT Procurement (optional) |
| `[Business function (optional)]` | IT (optional) |
| `[What I sell]` | data platform services |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft 365 Copilot with Draup for Sales switched on.

```text
Act as my account relationship strategist. Use Draup for Sales for every fact. Don't use outside knowledge unless I ask, and label it if you do.

INPUTS (edit these)
- Company: [website, e.g. contosopay.com]
- Our sponsor: [name and title, e.g. sponsor's name, SVP Data Platforms — a title alone may match several people]
- Who we know (optional): [titles of other contacts, names optional]
- Business function (optional): [default is the one closest to What I sell, e.g. IT]
- What I sell: [one line, e.g. data platform services — skip if you ran the start-here prompt]

CONTEXT (why this matters)
Accounts are lost when one sponsor leaves or is overruled. Good coverage spans three levels in more than one unit; never guess at people's plans.

STEPS
1. Find [Company] by website (no match: retry once by name, show match and score) and confirm the parent, not a subsidiary; if unsure, ask me.
2. Use [Business function], or the one closest to [What I sell]; say which.
3. Pull senior leaders in the function, 10 per page, up to 3 pages. If fewer than 15 come back, add the top 20 leaders across the company (2 pages) to cover the C-suite.
4. Match [Our sponsor] and [Who we know] to profiles by name and title; unmatched contacts are "not found in Draup".
5. Search Draup's news for executive appointments, departures, interim roles and reorganisations at [Company] in the last 6 months; mark the most important from the last 90 days.
6. Rate sponsor risk: High (new leader above them in 12 months, unit reorganised, or under 6 months in title), Medium (over 6 years in title, or their function lead is interim), Low otherwise. Editable defaults.
7. Build the coverage grid: three levels by unit or region, each Known or Gap.

OUTPUT
- Bottom line: 2 sentences — sponsor risk and the biggest coverage gap. Add: people checked, pages, contacts matched.
- Recommended next step: a named person (name, full title) to build a relationship with next, the action this week and the dated why-now (or say none).
- "Sponsor read": one line: title, months in title, risk (High, Medium, Low) and the dated signals behind it.
- Table "Coverage grid": Level | up to 4 units or regions, each cell Known (who) or Gap (most senior person there).
- Table "Build next" (3): Person (name, title) | Why (dated fact) | Intro path through someone we know.
- Detail: likely successors or backups (up to 3, months in title) and leadership changes (Date | Change | Source).
- Gaps: what Draup lacked; ask in discovery.

RULES
- Sponsor risk is internal planning; never put it in customer-facing copy.
- Function tags can be loose (legal or scientific leaders under IT); drop clear mismatches and say how many.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Date and source every fact (headline for news); gaps are "Not in Draup", never filled from memory.
- People (professional information only): pick by full profile title, not rank; check it fits the function (Draup names: IT, Sales & Marketing); flag subsidiary or branch staff. No C-level, EVP or "Head of"? Pull the next page of 10 in the function once for Chief, EVP, CIO or "Head of" titles. Mark "verify" any C-level profile whose tenure or past employers don't fit the parent; keep it out of drafted copy. Several share a title? Ask. No personal contact details. End any list of people with one line: profiles found in the function, pages read, and how many were dropped and why. Never show or use the demographic fields (gender, ethnicity, age), emails, phones or social links some profiles carry.
- Leadership data can lag about 3 months; give the latest move date seen.
- If European executives return none, say profiles there may be restricted.
- News: a question search plus the company feed (deals, M&A, executive moves, layoffs), company as actor. Drop stock chatter, charity, awards, political commentary, passing mentions, look-alikes and re-dated stories unless they bear on What I sell. Conflicting names or numbers: say so, repeat neither; single-source figures are unverified.
- Phone-first: Bottom line and next step first; max 2 tables up front (5 columns, 10 rows); about 420 words above Detail, tables included.
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Rate [Our sponsor]'s risk at [Company] (tenure, new leaders above, announced changes). Lead with the risk and the named person to build a relationship with next, then a coverage grid and likely successors.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Draft a note from [Our sponsor] introducing us to [Gap leader].
```

```text
Prepare a 1-page executive-sponsor brief for our CEO to meet [Economic buyer].
```

```text
Run this again after the next earnings call and compare.
```

## Tips for better results

- Give your sponsor's name and title; several people often share a title.
- A brand-new CFO or CPO above your sponsor often triggers a vendor review within two quarters.

## Related prompts

- [Buying committee map](../../prompts/02-buyers-and-stakeholders/buying-committee-map.md): The buying committee by role, from economic buyer to user, with remit, tenure, recent moves and the angle for each person.
- [Renewal risk radar](../../prompts/11-account-planning/renewal-risk.md): A risk rating for each client with its drivers, from sponsor exits and vendor consolidation to GCC insourcing, and a save play for each.
- [New budget holders outside our footprint](../../prompts/12-expansion-and-cross-sell/new-budget-holders.md): Senior leaders new in role (about 18 months or less) in the functions you don't yet sell to, plus announced leadership changes, each with the priority they likely own, a first-90-days angle and the one to contact first.

<details>
<summary>Under the hood: Draup tools this prompt typically uses</summary>

`get_account_id`, `accounts_executives_key_executives_v3`, `get_signal_news_v3`, `build_news_filters_v3`

Status: **tested live**. Prompt id: `expand-sponsor-coverage`.

</details>

---

[Back to Expansion and cross-sell](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-team-and-stage) · [Playbooks](../../playbooks/README.md) · [Glossary](../../guides/glossary.md)
