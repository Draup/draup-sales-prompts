[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-team-and-stage) · [Playbooks](../../playbooks/README.md) · [Glossary](../../guides/glossary.md)

# Screen targets for a deal thesis

> **A screened shortlist for an investment or acquisition thesis: how many companies in an industry and region meet your size and growth criteria, the top 5 by growth, and outside-in diligence signals for each (growth, margins, outsourcing footprint, technology, leadership stability, hiring trend). A screen to prioritise diligence, not investment advice.**

| Use it when | Team and stage | Format | Seller type | Time | Draup data |
|---|---|---|---|---|---|
| For private-equity, corporate-development and strategy teams building a first target list for a thesis, before any outreach or paid diligence. Use "Find the fastest revenue growers" instead when you're building a sales list, and "Find startups with real momentum" for venture-stage companies. | Marketing › Market research | Chat answer | Everyone | 4–6 min | Company profile & financials, Signals & news, Hiring, talent & locations, Tech stack & install base, Outsourcing & workloads, Company universe search |

**Before you start:** [connect Draup for Sales](../../guides/connect.md) in Claude, ChatGPT or Microsoft 365 Copilot, and run [Tell your AI about you](../../prompts/00-start-here/about-me.md) once in the chat so *What I sell*, territory and competitors fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Industry]` | Enterprise Software |
| `[Region]` | United Kingdom |
| `[Size and growth]` | revenue $100M–$2B, 500–10,000 employees, growth above 5% |
| `[Thesis (optional)]` | buy-and-build in vertical software (default: none) |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft 365 Copilot with Draup for Sales switched on.

```text
Act as my deal-sourcing analyst. Use Draup for Sales for every fact.

INPUTS (edit these)
- Industry: [e.g. Enterprise Software]
- Region: [HQ country in full, e.g. United Kingdom]
- Size and growth: [revenue range, employee range and minimum growth, e.g. revenue $100M–$2B, 500–10,000 employees, growth above 5%]
- Thesis (optional): [one line, e.g. buy-and-build in vertical software; default: none]

STEPS
1. Resolve the industry and region to Draup's names and turn [Size and growth] into ranges (revenue in USD millions, employees). Show them.
2. Count: list companies with primary industry [Industry], HQ in [Region] and those ranges. Say plainly that companies with no revenue or workforce figure in Draup, which includes most private companies, are left out by the ranges.
3. Rank: pull the full rows for the same filters sorted by revenue growth, top 10. Set aside, with a count per reason: financials more than 2 years old, growth below my minimum, subsidiaries, and companies whose description doesn't fit the industry. Keep the top 5.
4. For each of the 5, read from its row: 3-year revenue and latest growth, EBITDA and net margin, workforce growth, hiring and attrition rates (Draup estimates), outsourced headcount with engagements and top providers, product count with lead products, closest competitors.
5. Hiring trend: pull the 12-month monthly postings for each of the 5; compare the last 3 months with the average.
6. Leadership stability and events: pull news for the 5 in one pull, last 90 days: leadership changes, acquisitions and disposals, layoffs. If one company fills over half the results, pull the others separately.
7. For the #1 company, pull the top 3 executives company-wide. If any of the 5 is private, pull its funding.

OUTPUT
- Bottom line: 2 sentences — the count that met every criterion and what stands out for [Thesis].
- Recommended next step: the company to look at first, the first diligence question and why now (one dated fact from the last 90 days); name the CEO or CFO with full title where Draup has one, otherwise say so.
- One line: "Outside-in screen from Draup data to prioritise diligence. Not investment advice."
- "Shortlist" (5 rows): Company | Revenue ($M, FY) and growth | EBITDA margin | Hiring trend (last 3 months vs average) | Flag.
- "Outside-in diligence signals" (5 rows): Company | Outsourcing footprint | Technology | Leadership stability | Events (90 days).
- Screen line: "N matched the ranges; X set aside (by reason); companies with no revenue or workforce figure were never in the count."
- Detail: 3-year revenue, margins, providers and lead products for the 5; the set-aside list; news sources.
- Gaps: what Draup didn't have, which paid diligence would need to fill.

RULES
- Not investment advice. Give no valuation, price view or recommendation to buy, sell or hold.
- Growth is the last reported fiscal year. If news reports a later period that points the other way, show both and say the table may lag.
- Flag "check industry" when a description doesn't fit and "check HQ" when the business mainly operates elsewhere.
- Leaders of UK and European companies are often restricted in Draup, so the top profiles may be regional subsidiary officers; flag them.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Date every fact. If Draup has no data, write "Not in Draup"; never fill gaps from memory. If a name returns nothing, retry once with Draup's spelling and say which worked.
- Quarter and year labels follow the company's fiscal calendar and can run ahead of the calendar year; say so when they do.
- If sources conflict on a name or number, say so and don't repeat either as fact; treat single-source figures as unverified.
- Counts apply every filter I set.
- Money: annual, millions of reporting currency. IT and R&D spend are modelled and move with revenue, so their growth isn't a signal.
- People: full profile title, not the seniority label; flag subsidiary or branch staff. Mark any senior profile whose tenure or past employers don't fit the company "verify" and keep it out of the next step. Professional information only. Never show or use the demographic fields (gender, ethnicity, age), emails, phones or social links some profiles carry. End any list of people with one line: profiles found in the function, pages read, and how many were dropped and why.
- Phone-first: Bottom line and Recommended next step first; at most 2 tables up front (5 columns, 10 rows); reference tables go under "Detail". Keep to about 500 words including tables, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Screen [Industry] companies headquartered in [Region] for [Size and growth] using Draup. Give the count, the top 5 by revenue growth, and for each: 3-year revenue, margin, outsourcing footprint, technology, leadership changes and hiring trend. Flag stale financials. Not investment advice.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Run “Account dossier” on the #1 company.
```

```text
Widen the screen: drop the growth minimum and show what changes.
```

```text
For the top 5, who are the closest competitors and are any of them also in the screen?
```

```text
Which of the 5 rely most on outside service providers, and for what work?
```

```text
Re-run the same screen for [another country].
```

## Tips for better results

- Size ranges remove companies with no revenue or workforce figure, which is most private companies. For private targets, screen without the ranges and ask for funding data instead.
- Draup's industry tags are broad: a trading platform or a property portal can sit under software. Read the Flag column before you count a company in.
- Treat every figure as a pointer for diligence. Draup's financial table can run a year behind, and the prompt shows you where news disagrees with it.

## Related prompts

- [Find the fastest revenue growers](../../prompts/06-prospecting-and-lists/revenue-growth-screen.md): The fastest-growing companies by revenue in your segment, with M&A-driven jumps set aside, a shortlist growing both revenue and headcount, and who to call first.
- [Find startups with real momentum](../../prompts/06-prospecting-and-lists/startups.md): The startups in a vertical that Draup scores for momentum, with what they do, funding, hiring, why they'd buy and a named person to contact first.
- [Market opportunity scan](../../prompts/14-industry-intelligence/market-scan.md): IT and R&D spend, top outsourced workloads, leading vendors, top hiring accounts, growing tech and trends, ending in where to play.
- [Benchmark an account against its peers](../../prompts/06-prospecting-and-lists/peer-benchmark.md): How an account compares with its closest peers on growth, hiring in what you sell, your competitors in the stack and recent news, with discovery questions and who to call.

<details>
<summary>Under the hood: Draup tools this prompt typically uses</summary>

`build_company_filters_v3`, `get_universe_companies_v3`, `accounts_hiring_timeline_v3`, `get_news_feed_v3`, `accounts_executives_key_executives_v3`, `accounts_private_financials_v3`

Status: **tested live**. Prompt id: `market-pe-target-screen`.

</details>

---

[Back to Industry and market intelligence](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-team-and-stage) · [Playbooks](../../playbooks/README.md) · [Glossary](../../guides/glossary.md)
