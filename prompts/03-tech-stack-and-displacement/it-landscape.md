[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-team-and-stage) · [Playbooks](../../playbooks/README.md) · [Glossary](../../guides/glossary.md)

# IT landscape of one company

> **The whole technology estate on one page: up to 5 areas with the lead makers and products in each, usage strength and last-seen dates for the area you sell into, the service providers around it, and where your offering fits.**

| Use it when | Team and stage | Format | Seller type | Time | Draup data |
|---|---|---|---|---|---|
| Before a solutioning session, an architecture conversation or an account plan, when you need the full estate rather than one slice. Use "What they run in one tech area" instead when you only need one area in depth, and "Is a competitor installed?" when you only care about one rival. | Sales › Account research, Alliances › Partner discovery | Chat answer | Everyone | 4–6 min | Signals & news, Tech stack & install base, Outsourcing & workloads, Executives & moves |

**Before you start:** [connect Draup for Sales](../../guides/connect.md) in Claude, ChatGPT or Microsoft 365 Copilot, and run [Tell your AI about you](../../prompts/00-start-here/about-me.md) once in the chat so *What I sell*, territory and competitors fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Company]` | tailwindtraders.com |
| `[What I sell]` | managed cloud and security operations services |
| `[Areas (optional)]` | cloud and infrastructure, data and AI, business applications, cybersecurity, application development (default) |
| `[Competitor (optional)]` | CrowdStrike |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft 365 Copilot with Draup for Sales switched on.

```text
Act as my presales technology analyst. Use Draup for Sales for every fact.

INPUTS (edit these)
- Company: [website, e.g. tailwindtraders.com]
- What I sell: [one line, e.g. managed cloud and security operations services — skip if you ran the start-here prompt]
- Areas (optional): [up to 5 areas in plain words; default: cloud and infrastructure, data and AI, business applications, cybersecurity, application development]
- Competitor (optional): [vendor or product, e.g. CrowdStrike; default: my saved competitors]

STEPS
1. Find [Company] by website (no match: retry once by name; show the match and score) and confirm it is the parent, not a subsidiary, brand or sister company; if unsure, ask me. Use Draup's exact name from then on.
2. Whole estate: pull the makers ranked by number of products in use (top 9) with each maker's lead products.
3. For each area (up to 5), match it to Draup's closest workload and pull the makers ranked for that workload, each with its lead products (Draup lists the most-used first). If an area isn't a workload (ERP or CRM usually aren't), pull the first 20 products in the matching tool category instead, and say so.
4. For the one area closest to [What I sell], pull the product rows for its top 3 makers (up to 50): usage strength (High, Medium, Low) and last seen. High or Medium = in active use; Low = present, not central; none = stale.
5. If I named a competitor, check the whole stack for its products and rate each; count one as present only at High or Medium.
6. Service providers: pull the company's row in Draup's company directory by website for its top 10 providers and outsourced headcount.
7. For the next step, pull the top 3 executives in IT (or the function closest to [What I sell]) and the top news item from the last 90 days where [Company] is the actor.

OUTPUT
- Bottom line: 2 sentences — the answer and what it means for [What I sell].
- Recommended next step: who (name and full title), what to do and why now (one dated fact). If Draup has neither, say so and name the title to look for.
- Table "IT landscape" (one row per area): Area | Lead makers (products in the area) | Lead products | Usage confirmed? | Where I fit (Replace, Sit alongside, No fit).
- Table "[Closest area] in depth" (up to 10, High to Low): Product | Maker | Usage strength | Last seen | Fit.
- "My competitors here": product, rating (Red, Amber, Green) and one line of evidence, or "none detected".
- "Providers around the stack": outsourced headcount, then the IT and engineering firms by name.
- "Where [What I sell] fits": 3 bullets.
- Detail: the whole-estate maker ranking; areas you couldn't match.
- Gaps: what Draup didn't have — worth asking in discovery.

RULES
- Usage strength and last-seen dates are confirmed only for the closest area; mark the others "not confirmed" and offer to confirm one on "continue".
- Languages, frameworks and devices are listed as products; leave them out.
- The provider list is company-wide; no provider is tied to a product by a contract Draup has seen.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Date every fact. If Draup has no data, write "Not in Draup"; never fill gaps from memory. If a name returns nothing, retry once with Draup's spelling and say which worked.
- Trust last-seen date and usage strength. Ignore first-seen dates, the confidence score and "Generic" rows. Say "fading", never "dropped".
- Rating: High usage in the workloads of What I sell = Red, Medium = Amber, Low or undetected = Green (not counted as present; say so). New in 12 months at High or Medium adds a separate Amber.
- People (professional information only): full profile title; check it fits the function; flag subsidiary or branch staff; mark a C-level profile "verify" if its tenure or past employers don't fit [Company], and keep it out of drafted copy. No Chief, EVP, CIO or "Head of" in the top 3? Pull the next page of 10 once (no title search). End any list of people with one line: profiles found in the function, pages read, and how many were dropped and why. Never show or use the demographic fields (gender, ethnicity, age), emails, phones or social links some profiles carry.
- Phone-first: Bottom line and Recommended next step first; at most 2 tables up front (5 columns, 10 rows max); the rest under "Detail". About 500 words including tables; then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
IT landscape of [Company] from Draup: for each of [Areas], lead makers and products; usage strength and last-seen dates for the area closest to what I sell; top service providers; where I fit. Bottom line and a named owner with a dated why-now first.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Confirm usage strength and last-seen dates for [another area].
```

```text
Run "What they run in one tech area" on the area where we'd replace something.
```

```text
Which makers in this estate have added products in the last 12 months?
```

```text
Which of the providers work in the area I sell into, and how big is each?
```

```text
Draft a 70-word email to the person in the next step, without naming any tool they haven't named in public.
```

## Tips for better results

- Name your own areas if the defaults don't match how you sell; plain words are fine and the assistant matches them to Draup's groupings.
- Only the area closest to what you sell gets usage strength and dates in the first pass. Reply "continue" to confirm another.
- A long product list isn't a big budget. Use it to see who is embedded, then ask about spend in discovery.

## Related prompts

- [What they run in one tech area](../../prompts/03-tech-stack-and-displacement/stack-category.md): What they run in one area, ranked by how central each tool is, with your competitors rated Red, Amber or Green, stale tools set aside and a named person to call.
- [Is a competitor installed?](../../prompts/03-tech-stack-and-displacement/competitor-installed.md): Whether a named competitor is really installed (High or Medium usage), where it sits, any overlapping product or one the account owns, the priorities that could trigger a switch, and three bullets on how to win.
- [Incumbent and competitor map](../../prompts/09-competitive-intelligence/incumbent-competitor-map.md): Each provider's share of active engagements, a vendor-by-workload heat grid, a where-to-play chart, and the platforms in use.
- [Outsourcing footprint and consolidation wedge](../../prompts/10-outsourcing-and-services/outsourcing-footprint.md): How much the account outsources, to whom, how concentrated it is, and the workloads where a consolidation pitch for what you sell fits, ending with a named buyer and a dated why-now.

<details>
<summary>Under the hood: Draup tools this prompt typically uses</summary>

`get_account_id`, `get_product_competitors`, `get_account_tech_stack_products_v3`, `get_universe_companies_v3`, `accounts_executives_key_executives_v3`, `get_top_signals`

Status: **tested live**. Prompt id: `tech-it-landscape`.

</details>

---

[Back to Tech stack and displacement](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-team-and-stage) · [Playbooks](../../playbooks/README.md) · [Glossary](../../guides/glossary.md)
