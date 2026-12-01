[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-sales-job) · [Playbooks](../../playbooks/README.md) · [Glossary](../../guides/glossary.md)

# Account pursuit pack for a deal

> **A pursuit pack for one named opportunity: who likely decides, the incumbent and how entrenched it is, your wedge, the risks with evidence, and a 30-day plan tied to your target close, opening with a named person and a dated why-now.**

| Use it when | Best for | Seller type | Time | Draup data |
|---|---|---|---|---|
| When an opportunity is qualified and you need a pursuit plan for a deal review or a pursuit kick-off. Use "Win plan against a rival" instead when the whole question is one competitor, and "Mutual action plan on their calendar" once the customer has agreed to a timeline. | Account Executive, Presales & Solutions, Services, SI & Staffing Seller, Sales Leader & RevOps | Everyone | 4–6 min | Priorities & opportunities, Executives & movement, Tech stack, Outsourcing deals, Hiring & job postings, News signals |

**Before you start:** [connect Draup for Sales](../../guides/connect.md) in Claude or ChatGPT, and run [Tell your AI about you](../../prompts/00-start-here/about-me.md) once in the chat so *What I sell*, territory and competitors fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Company]` | adventure-works.com |
| `[Opportunity]` | data platform migration for the logistics unit, in data engineering |
| `[What I sell]` | data platform modernisation services |
| `[Incumbent or rival (optional)]` | Databricks, or a services firm (default: my saved competitors) |
| `[Target close (optional)]` | end of March (default: 90 days from today) |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude or ChatGPT with Draup for Sales switched on.

```text
Act as my deal strategist. Use Draup for Sales for every fact.

INPUTS (edit these)
- Company: [website, e.g. adventure-works.com]
- Opportunity: [what the deal is and the area it lands in, e.g. data platform migration for the logistics unit, in data engineering]
- What I sell: [one line, e.g. data platform modernisation services — skip if you ran the start-here prompt]
- Incumbent or rival (optional): [vendor, product or services firm, e.g. Databricks; default: my saved competitors]
- Target close (optional): [e.g. end of March; default: 90 days from today]

STEPS
1. Find [Company] by website (no match: retry once by name; show the match and score) and confirm it is the parent, not a subsidiary, brand or sister company; if unsure, ask me. Use Draup's exact name from then on.
2. Match [Opportunity] to Draup's closest 1–2 workloads and the business function.
3. Pull the company's row in Draup's company directory by website: size, 3-year revenue, growth and top service providers.
4. Pull stated priorities in those workloads, the 5 newest. If none, search priority names once with a keyword from [Opportunity].
5. Who decides: pull executives in the workload, first page of 10. If no economic buyer (Chief, EVP, CIO or "Head of") appears, pull the function's next page of 10 once.
6. Incumbent: pull the makers ranked for the workload, then [Incumbent or rival]'s products across the whole stack with usage strength and last seen. For a services rival, pull its share of the active engagements in those workloads.
7. Build or buy: pull the 12-month monthly postings in the workload (last 3 months against the average).
8. Pull the 5 newest material news items from the last 90 days: leadership changes, deals and partnerships, acquisitions, layoffs.

OUTPUT
- Bottom line: 2 sentences — whether this looks winnable and on what angle, for [What I sell].
- Recommended next step: one person by name and full title, the action this week and why now (one dated fact from the last 90 days); say if either is missing.
- "Who decides" (up to 6): Name | Full title and unit | Likely role (Economic buyer, Technical buyer, Champion candidate, Blocker) | Linked priority + quarter.
- "Incumbent and how entrenched": Rival | Evidence (usage strength and last seen, or share of engagements) | Rating | What it protects.
- "The wedge": 3 bullets: fact → implication → the opening line I'd use.
- "Risks" (up to 5): Risk | Evidence (dated) | What I'd do. Check: entrenched incumbent, no stated priority, in-house build (rising postings), new leadership, cost pressure.
- "30-day plan" to [Target close] (4 rows): Week | Action | With whom | Proof to bring.
- "Ask me": up to 5 things only I know.
- Gaps: what Draup didn't have — worth asking in discovery.

RULES
- Draup can't see my deal: stage, budget, people I've met, procurement steps. Don't guess them; list them under "Ask me".
- Economic buyer and champion are candidates, never confirmed.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Date every fact. If Draup has no data, write "Not in Draup"; never fill gaps from memory. If a name returns nothing, retry once with Draup's spelling and say which worked.
- News: the company must be the actor. Drop noise (outages, stock chatter, charity, awards, political commentary, look-alikes, re-dated stories), but keep any item that bears directly on What I sell. If sources conflict on a name or number, say so and don't repeat either as fact.
- People: full profile title, not the seniority label; flag subsidiary or branch staff. Mark any senior profile whose tenure or past employers don't fit the company "verify" and keep it out of the next step. Professional information only. End any list of people with one line: profiles found in the function, pages read, and how many were dropped and why.
- Competitor rating: a [Competitor] product at High usage in the workloads I sell = Red, Medium = Amber, Low or undetected = Green (not counted as present; say so). New in 12 months at High or Medium adds a separate Amber. Services rival, by share of the account's active engagements in those workloads: 30%+ Red, 10–29% Amber, under 10% Green.
- Phone-first: Bottom line and Recommended next step first; at most 2 tables up front (5 columns and 10 rows max); reference tables under "Detail" at the end. Keep to about 550 words including tables, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Pursuit pack for my [Opportunity] at [Company] from Draup: who decides (named, by role), [Incumbent or rival] and how entrenched, my wedge, top risks with evidence, and a 30-day plan to [Target close]. Bottom line and a named next step with a dated why-now first.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Here is what I know: stage, budget and who I've met are [details]. Update the pack.
```

```text
Run "Win plan against a rival" on the incumbent.
```

```text
Run "Arm your champion to sell internally" for the champion candidate.
```

```text
Turn the 30-day plan into a checklist with dates.
```

```text
Draft the first email to the person in the next step, 90 words.
```

## Tips for better results

- Put the area in the Opportunity line ("…in data engineering"). It decides which priorities, people and tools the pack looks at.
- Draup sees the account, not your deal. Reply with stage, budget and who you've met, and ask for an update.
- For a services rival, the rating uses its share of the account's engagements in your area, not its total footprint.

## Related prompts

- [Win plan against a rival](../../prompts/08-deal-strategy/competitive-strategy.md): How entrenched a named rival is at the account (rated Red, Amber or Green), the pitch they'll likely make, your wedge, three landmine questions and the named person to align with first.
- [Mutual action plan on their calendar](../../prompts/08-deal-strategy/mutual-action-plan.md): A mutual action plan built backwards from your close date that respects the buyer's fiscal calendar, names buyer owners at each step, flags events that could move dates and says who to send the draft to.
- [Arm your champion to sell internally](../../prompts/08-deal-strategy/champion-pack.md): A forwardable brief your champion can use to sell the deal inside: why now in their company's words, cost of waiting, answers for the CFO, CIO and procurement, a 150-word internal email, and who to route it to.
- [Map the buying committee](../../prompts/02-buyers-and-stakeholders/buying-committee.md): Who to open with and which sponsor to reach later, by name, then a ranked phone-readable list of the people likely to buy, influence or block your deal in one function or workload.

<details>
<summary>Under the hood: Draup tools this prompt typically uses</summary>

`get_account_id`, `get_universe_companies_v3`, `get_account_priorities_v3`, `accounts_executives_key_executives_v3`, `get_product_competitors`, `get_account_tech_stack_products_v3`, `get_outsourcing_summary_v3`, `get_outsourcing_engagement_details`, `accounts_hiring_timeline_v3`, `get_news_feed_v3`

Status: **tested live**. Prompt id: `deals-pursuit-pack`.

</details>

---

[Back to Deal strategy and qualification](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-sales-job) · [Playbooks](../../playbooks/README.md) · [Glossary](../../guides/glossary.md)
