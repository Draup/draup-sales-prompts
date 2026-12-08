[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-team-and-stage) · [Playbooks](../../playbooks/README.md) · [Glossary](../../guides/glossary.md)

# Carve balanced territories by geography

> **An industry-and-country account list, counted first, cleaned of holding and private-equity firms, and split into territories by HQ region, then balanced to within 10% on Draup-estimated IT spend, revenue or count.**

| Use it when | Team and stage | Format | Seller type | Time | Draup data |
|---|---|---|---|---|---|
| Advanced: annual territory planning or when a new rep joins; best run by RevOps or a sales leader. Use "Tier my accounts by fit and timing" instead to rank a list you already own. | Sales › Territory planning | Chat answer | Everyone | 4–6 min | Company universe search |

**Before you start:** [connect Draup for Sales](../../guides/connect.md) in Claude, ChatGPT or Microsoft 365 Copilot, and run [Tell your AI about you](../../prompts/00-start-here/about-me.md) once in the chat so *What I sell*, territory and competitors fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Vertical]` | Insurance, or Multiline Retail |
| `[Country]` | United States of America |
| `[Minimum employees]` | 10000 |
| `[Number of territories]` | 3 |
| `[Balance on (optional)]` | revenue |
| `[Accounts already owned (optional)]` | humongouslife.com, contosoinsurance.com |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft 365 Copilot with Draup for Sales switched on.

```text
Act as my RevOps territory planner. Use Draup for Sales for every fact. No outside knowledge unless I ask, labelled.

INPUTS (edit these)
- Vertical: [Draup industry or sub-industry, e.g. Insurance, or Multiline Retail]
- Country: [HQ country in full, e.g. United States of America; default: my territory from setup]
- Minimum employees: [e.g. 10000]
- Number of territories: [e.g. 3]
- Balance on (optional): [Draup-estimated IT spend (default), revenue or account count]
- Accounts already owned (optional): [Websites to exclude, e.g. humongouslife.com]

STEPS
1. Confirm Draup's names for the industry (or sub-industry) and country. If a broad industry mixes businesses I don't sell to (e.g. restaurants and cruise lines inside travel), say which and offer a sub-industry.
2. Count first: companies whose primary industry is [Vertical], HQ in [Country], with [Minimum employees]+ staff. If more than 100, stop and ask me to raise the threshold.
3. Pull them 10 at a time, largest first by the balance measure: HQ metro, employees, revenue, Draup-estimated IT spend.
4. Remove accounts already owned (match by website). Remove non-operating holding companies, conglomerates and private-equity or investment firms, and list them. Merge subsidiaries into parents. Flag misfiled companies (HQ, description or sub-industry doesn't fit what I sell) and possibly inactive ones.
5. Group accounts by HQ region (e.g. Northeast, Southeast, Central, West; or metros if there are more than 4 territories). Assign whole regions to territories, then move single accounts only if a territory is more than 10% off balance; list every move.
6. Count companies of the same size and country that have [Vertical] only as a secondary industry; list up to 5 that genuinely operate in it as "Consider adding". Don't assign them.

OUTPUT
- Bottom line: 2 sentences — universe size and how even the split is.
- Recommended next step: who on my team does what, by when (e.g. "RevOps lead reviews the moves with the three regional managers this week"). No account why-now needed.
- "Territory summary": Territory | Regions and main metros | Accounts | Total (USD M, fiscal year) | Share.
- "Moves for balance": each single account moved, from and to, and why.
- Gaps: what Draup didn't have — worth checking in our CRM.
- Detail: one table per territory (Account | HQ metro | Employees | Revenue | IT spend); "Removed" (holding, private-equity, owned); "Consider adding"; "Data flags" (misfiled, possibly inactive, no IT spend so placed by revenue, how many matches lack size data).

RULES
- Size limits drop companies with no workforce figure (often large private firms or mutuals); report how many and offer to include them.
- IT spend is a Draup estimate, often modelled from revenue, so balancing on it is close to balancing on revenue; say so.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Date every fact. If Draup has no data, write "Not in Draup"; never fill gaps from memory. If a name returns nothing, retry once with Draup's spelling and say which worked.
- Quarter and year labels follow the company's fiscal calendar and can run ahead of the calendar year; say so when they do.
- Pull lists 10 at a time; count first when a list could be long; every total applies all my conditions.
- Parent companies only; merge subsidiaries and alternate names of one company.
- Phone-first: bottom line and next step first; up front at most 2 tables (5 columns, 10 rows), the rest under "Detail"; about 450 words including tables, then offer more.
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Bottom line and next step first. Count [Vertical] companies (primary industry) headquartered in [Country] with [Minimum employees]+ staff, drop owned, holding and private-equity firms, and split the rest into [Number of territories] territories by HQ region, balanced within 10%.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Rebalance on account count instead.
```

```text
Add Draup's Opportunity Index score and show the top 5 per territory.
```

```text
Tier each territory's accounts by fit to what we sell.
```

```text
Export the assignments as a table I can paste into a spreadsheet.
```

## Tips for better results

- Geography comes first so each rep gets a coherent patch; balance is then fixed with a few named moves you can argue about.
- Large suppliers whose main industry is different won't appear in the main list. Check "Consider adding".
- Balancing on spend favours fairness of opportunity; balancing on count favours fairness of workload. Pick one.

## Related prompts

- [Tier my accounts by fit and timing](../../prompts/11-account-planning/propensity-tiering.md): Up to 25 accounts scored 0–100 on fit to what you sell (hiring in your workloads, installed competitors) and timing (news, hiring, growth), tiered A, B or C with a spread you can act on, and the driver behind each score.
- [Size your ideal-customer list](../../prompts/06-prospecting-and-lists/icp-list.md): The true count of companies matching every filter, distributors set aside, and the 5 accounts to start with, each with who to call and a dated why-now.

<details>
<summary>Under the hood: Draup tools this prompt typically uses</summary>

`build_company_filters_v3`, `get_universe_companies_v3`, `universe_get_entity_first_nlp_res`, `get_universe_companies_count`

Status: **tested live**. Prompt id: `plan-territories`.

</details>

---

[Back to Account planning and tiering](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-team-and-stage) · [Playbooks](../../playbooks/README.md) · [Glossary](../../guides/glossary.md)
