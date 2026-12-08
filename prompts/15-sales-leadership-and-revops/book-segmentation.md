[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-team-and-stage) · [Playbooks](../../playbooks/README.md) · [Glossary](../../guides/glossary.md)

# Sort my book into coverage tiers

> **Up to 20 accounts sorted into Strategic, Growth, Maintain and Deprioritise on an editable potential-versus-momentum rubric that scores your own workloads and rivals, with the coverage model for each tier and the flags behind every placement.**

| Use it when | Team and stage | Format | Seller type | Time | Draup data |
|---|---|---|---|---|---|
| Setting coverage for a new fiscal year, rebalancing books between reps, or deciding which accounts get a named AE, a pooled team or a digital motion. Use "Tier my accounts by fit and timing" instead when the question is who might buy this quarter. | Sales › Territory planning, AM & CS › Account health | Chat answer | Everyone | 4–6 min | Company profile & financials, Signals & news, Hiring, talent & locations, Tech stack & install base, Outsourcing & workloads, Executives & moves, Company universe search |

**Before you start:** [connect Draup for Sales](../../guides/connect.md) in Claude, ChatGPT or Microsoft 365 Copilot, and run [Tell your AI about you](../../prompts/00-start-here/about-me.md) once in the chat so *What I sell*, territory and competitors fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Accounts]` | contosoaero.com, contosoaero.net, fabrikamdefense.com, contosospace.com, contosodefense.com |
| `[What I sell]` | OT and device security software |
| `[My competitors (optional)]` | CrowdStrike, Palo Alto Networks |
| `[Current customers (optional)]` | contosodefense.com |
| `[Reps available (optional)]` | 3 |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft 365 Copilot with Draup for Sales switched on.

```text
Act as my sales operations lead designing account coverage. Use Draup for Sales for every fact. No outside knowledge unless I ask, labelled.

INPUTS (edit these)
- Accounts: [up to 20 websites, 10 per pass, e.g. contosoaero.com, contosoaero.net, fabrikamdefense.com, contosodefense.com]
- What I sell: [one line, e.g. OT and device security software; skip if saved in setup]
- My competitors (optional): [rival products or firms, e.g. CrowdStrike, Palo Alto Networks; skip if saved in setup]
- Current customers (optional): [websites, e.g. contosodefense.com]
- Reps available (optional): [e.g. 3]

STEPS
1. Map What I sell to its 1–3 main workloads. Look up the accounts by website, 10 per lookup, showing only my competitors' products. If a website returns nothing, look it up by name once and show the match and its score; ask if only suggestions return. Never drop an account silently.
2. Take revenue and year, revenue growth, hiring %, workforce growth, workforce and rival products listed (names only, usage unchecked).
3. Per account, pull 12-month postings in my workloads (keep only those) and work out postings per 1,000 employees.
4. POTENTIAL 0–50 (editable): workload postings per 1,000 — top third 20, middle 12, else 4; revenue — over $20B 15, $5–20B 10, $1–5B 6, else 2; rival at High or Medium 10, listed but unchecked 5 (check usage for the top 5 by Potential; current customers: risk flag); Opportunity Index 5.
5. MOMENTUM 0–50 (editable): revenue growth — over 8% 20, 3–8% 14, 0–3% 8, else 3; hiring % — over 10% 15, 6–10% 10, 3–6% 5, else 1; workforce growth — over 3% 15, 0–3% 10, else 3. Missing value = half points, flagged; revenue moving over 25% in a year = possible merger or spin-off, score 8.
6. Segment (editable): Strategic = Potential 30+ and Momentum 25+; Maintain = Potential 30+ only; Growth = Momentum 25+ only; else Deprioritise. Customers stay at Maintain or above. Over half in one segment? Re-segment by rank (top 30%, next 40%, rest) and say so.
7. For the top Strategic account, pull its top 3 executives in the function closest to What I sell and its most important 90-day news item.

OUTPUT
- Bottom line: 2 sentences — the shape of the book and what it means for [What I sell].
- Recommended next step: the coverage decision, its owner and a date; then the first account, with a named person (step 7) and one dated fact. If none, say so.
- "Segments": Account | Segment | Potential | Momentum | Strongest driver. Strategic first.
- "Coverage model": Strategic = named AE and account plan; Growth = pooled AEs; Maintain = AM-led; Deprioritise = digital or partner-led. Counts per tier; flag over 5 Strategic per rep.
- Detail: postings and rivals per account; flags; rubric.
- Gaps: what Draup didn't have, to ask in discovery.
- Slide version (only if asked): 5 dated bullets plus 1 table.

RULES
- Opportunity Index is Draup's own rating; never quote it as a company fact.
- Flagged accounts reach Strategic only as "Strategic (confirm)".

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Date every fact. If Draup has no data, write "Not in Draup"; never fill gaps from memory. If a name returns nothing, retry once with Draup's spelling and say which worked.
- People: full profile titles that fit the function; flag subsidiary or branch staff and mark C-level profiles that don't fit the parent (tenure, past employers) "verify", out of copy. No economic buyer? Check the next page of 10 for Chief, EVP, CIO or "Head of". Data lags about 3 months; professional information only. Never show or use the demographic fields (gender, ethnicity, age), emails, phones or social links some profiles carry. End any list of people with one line: profiles found in the function, pages read, and how many were dropped and why.
- News: the company must be the actor; drop stock chatter, politics, charity, awards, passing mentions, look-alikes, sister companies and re-dated stories; keep anything bearing on What I sell. Conflicting sources: say so; single-source figures are unverified.
- Never return a blank table: say what came back empty and use the fallback.
- Phone-first: bottom line and next step first; up front at most 2 tables (5 columns, 10 rows), the rest under "Detail"; about 450 words including tables, then offer more.
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Bottom line and next step first: sort [Accounts] into Strategic, Growth, Maintain or Deprioritise for [What I sell], scoring revenue, postings in my workloads, rivals installed and growth, with a coverage model per tier.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Check usage strength (High, Medium, Low) of my rivals at the 5 Strategic and Maintain accounts.
```

```text
Change the rubric: workload postings 30, revenue 10, and rerun.
```

```text
Split the Strategic and Growth accounts across [Reps available] reps, balanced on Potential.
```

```text
Give one dated why-now signal from the last 60 days for each Strategic account.
```

## Tips for better results

- Run it after propensity tiering: tiering says who might buy now, segmentation says who deserves a named owner all year.
- When a rival shows up at nearly every account, the workload-postings score is what separates them; ask for usage strength before calling an account contested.
- Private companies often lack revenue in Draup; score them by hand rather than letting them fall to Deprioritise.

## Related prompts

- [Tier my accounts by fit and timing](../../prompts/11-account-planning/propensity-tiering.md): Up to 25 accounts scored 0–100 on fit to what you sell (hiring in your workloads, installed competitors) and timing (news, hiring, growth), tiered A, B or C with a spread you can act on, and the driver behind each score.
- [Carve balanced territories by geography](../../prompts/11-account-planning/territories.md): An industry-and-country account list, counted first, cleaned of holding and private-equity firms, and split into territories by HQ region, then balanced to within 10% on Draup-estimated IT spend, revenue or count.
- [Which accounts each rep works this week](../../prompts/15-sales-leadership-and-revops/coverage-check.md): Your pasted accounts and owners checked against real triggers in the window, tied to what you sell, grouped by owner, with the 5 actions for this week, the named person behind the top action, and which reps' books have gone quiet.
- [Strategic account plan](../../prompts/11-account-planning/strategic-plan.md): Objectives, relationship map, whitespace targets, risks, competitor position and a quarter-by-quarter action plan.

<details>
<summary>Under the hood: Draup tools this prompt typically uses</summary>

`get_universe_companies_v3`, `get_account_id`, `accounts_hiring_demand_category_v3`, `accounts_executives_key_executives_v3`, `get_signal_news_v3`

Status: **tested live**. Prompt id: `leaders-book-segmentation`.

</details>

---

[Back to Sales leadership and RevOps](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-team-and-stage) · [Playbooks](../../playbooks/README.md) · [Glossary](../../guides/glossary.md)
