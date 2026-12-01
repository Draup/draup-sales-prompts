[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-sales-job) · [Playbooks](../../playbooks/README.md) · [Glossary](../../guides/glossary.md)

# Full account report to share

> **One sectioned report on a company you can forward as is: a one-paragraph executive summary, then profile, financials, priorities, leaders, technology, service providers, hiring and recent news, each dated, with your own bottom line and next step kept on top for you.**

| Use it when | Best for | Seller type | Time | Draup data |
|---|---|---|---|---|
| When a manager, partner or new team member asks for "everything on this account" in one document, or you're opening an account file. Use "One-page account brief" instead when you're prepping your own call, and "10-minute pre-call snapshot" when you only have a few minutes. | Account Executive, Account & Customer Success Manager, Sales Leader & RevOps, Marketing & ABM, Services, SI & Staffing Seller | Everyone | 4–6 min | Company & financials, Priorities & opportunities, Executives & movement, Tech stack, Outsourcing deals, Hiring & job postings, News signals |

**Before you start:** [connect Draup for Sales](../../guides/connect.md) in Claude or ChatGPT, and run [Tell your AI about you](../../prompts/00-start-here/about-me.md) once in the chat so *What I sell*, territory and competitors fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Company]` | wideworldimporters.com |
| `[What I sell]` | cloud and data modernisation services |
| `[Audience (optional)]` | my account team (default), a partner, or my VP |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude or ChatGPT with Draup for Sales switched on.

```text
Act as my sales research analyst. Use Draup for Sales for every fact.

INPUTS (edit these)
- Company: [website, e.g. wideworldimporters.com]
- What I sell: [one line, e.g. cloud and data modernisation services — skip if you ran the start-here prompt]
- Audience (optional): [who will read it, e.g. a partner or my VP; default: my account team]

STEPS
1. Find [Company] by website (no match: retry once by name; show the match and score) and confirm it is the parent, not a subsidiary, brand or sister company; if unsure, ask me. Use Draup's exact name from then on.
2. Profile: description, industry, headquarters, workforce, year founded, ownership and parent.
3. Financials: latest fiscal-year revenue, EBITDA, IT spend and R&D spend with growth (if private, funding instead).
4. The company's row in Draup's company directory, found by website: 3-year revenue, postings in the last 90 days, closest competitors, top 10 service providers and outsourced headcount.
5. Stated priorities company-wide, newest first: the first 5 only (they are long).
6. Leaders: the first page of 10, company-wide.
7. Technology: makers ranked by number of products in use (top 9), with each maker's lead products.
8. Service providers: number of providers, active engagements and outsourced headcount.
9. Hiring: postings and locations in the last 12 months, then the monthly trend (average, and the last 3 months against it).
10. News: the 10 top-ranked items from the last 90 days; keep up to 5 after the noise rule.
11. Stop there: that is 11 lookups. Take the top rows of each.

OUTPUT
- Bottom line (for me): 2 sentences — the answer and what it means for [What I sell].
- Recommended next step (for me): one person by name and full title, what to do and why now (a dated fact from the last 90 days); say if either is missing.
- Then the report to share, headed "[Company]: account report, [month and year]. Source: Draup".
- Executive summary: one paragraph, up to 90 words, for [Audience].
- 1. Company profile: 5 bullets.
- 2. Financials: Metric | Latest FY | YoY, plus one line on the 3-year revenue direction.
- 3. Priorities (up to 5): Priority | Function | Source + quarter | What they said they'd do.
- 4. Leaders (up to 10): Name | Full title | Time in role.
- 5. Technology (up to 6): Maker | Products in use | Lead products.
- 6. Service providers: the totals, then up to 8 names.
- 7. Hiring: 12-month total, monthly average, direction of the last 3 months.
- 8. Recent news (up to 5): Date | What happened | Source.
- Gaps: what Draup didn't have, by section.

RULES
- Sections 1–8 are neutral facts for forwarding: no pitch, no competitor ratings, nothing about my deal.
- Judge a priority by its name and description. Ignore the generic use cases, technology tags and product lists Draup attaches to it.
- Product counts measure breadth, not spend.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Date every fact. If Draup has no data, write "Not in Draup"; never fill gaps from memory. If a name returns nothing, retry once with Draup's spelling and say which worked.
- Quarter and year labels follow the company's fiscal calendar and can run ahead of the calendar year; say so when they do.
- News: the company must be the actor. Drop noise (outages, stock chatter, charity, awards, political commentary, look-alikes, re-dated stories), but keep any item that bears directly on What I sell. If sources conflict on a name or number, say so and don't repeat either as fact.
- People: full profile title, not the seniority label; flag subsidiary or branch staff. Mark any senior profile whose tenure or past employers don't fit the company "verify" and keep it out of the next step. Professional information only. End any list of people with one line: profiles found in the function, pages read, and how many were dropped and why.
- Money: annual, millions of reporting currency. IT and R&D spend are modelled and move with revenue, so their growth isn't a signal.
- Phone-first: Bottom line and Recommended next step first; then the report sections in order, each with at most one table (5 columns and 10 rows max). Keep the whole reply to about 700 words including tables, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Full Draup report on [Company] to share: one-paragraph executive summary, then profile, financials, top 5 priorities, 10 leaders, technology makers, service providers, hiring trend and 5 dated news items. Top rows only, about 11 lookups. My bottom line and next step first; Gaps last.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Run "One-page account brief" on the same company for my own call prep.
```

```text
Expand section 5 with "IT landscape of one company".
```

```text
Expand section 4 with "Leadership map (org-chart view)".
```

```text
Rewrite the executive summary for a C-level reader in 60 words.
```

```text
Format sections 1–8 as a document I can paste into our account file.
```

## Tips for better results

- The first two lines are yours. Delete them before forwarding; everything from the report heading down is written to be shared.
- The report takes the top rows of each section on purpose. Ask for one section at a time if you need depth.
- Check names, titles and numbers before the report leaves your team; Draup's financial table can run a year behind a company's latest results.

## Related prompts

- [One-page account brief](../../prompts/01-account-research/account-brief.md): Bottom line and a named person to call with a dated why-now, the person you're meeting (or the 3 closest if Draup lacks them), then the priorities in your function, who likely owns them, any competitor in the stack rated Red/Amber/Green and the key numbers.
- [10-minute pre-call snapshot](../../prompts/01-account-research/precall-snapshot.md): Bottom line and who to contact first, then five lobby-length bullets: who they are, what just happened, where hiring in your function is moving, the priority closest to your offer, and one question to ask.
- [Which priority to anchor your pitch on](../../prompts/01-account-research/priorities-by-function.md): The single priority to lead with, who likely owns it by name, where the account's priorities cluster and the vendors linked to each.
- [Map the buying committee](../../prompts/02-buyers-and-stakeholders/buying-committee.md): Who to open with and which sponsor to reach later, by name, then a ranked phone-readable list of the people likely to buy, influence or block your deal in one function or workload.

<details>
<summary>Under the hood: Draup tools this prompt typically uses</summary>

`get_account_id`, `get_account_details_v3`, `get_account_financials_v3`, `get_universe_companies_v3`, `get_account_priorities_v3`, `accounts_executives_key_executives_v3`, `get_product_competitors`, `get_outsourcing_summary_v3`, `accounts_hiring_summary_v3`, `accounts_hiring_timeline_v3`, `get_top_signals`, `accounts_private_financials_v3`

Status: **tested live**. Prompt id: `research-full-account-report`.

</details>

---

[Back to Account research](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-sales-job) · [Playbooks](../../playbooks/README.md) · [Glossary](../../guides/glossary.md)
