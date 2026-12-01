[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-sales-job) · [Playbooks](../../playbooks/README.md) · [Glossary](../../guides/glossary.md)

# Where my offering has an opening

> **A ranked shortlist of accounts where one offering has an opening in your region, each scored out of 10 on four visible signals: a stated priority that matches, relevant hiring, a rival or gap in the stack, and a recent trigger, with the first account and person to call.**

| Use it when | Best for | Seller type | Time | Draup data |
|---|---|---|---|---|
| When you're launching or pushing one offering and need to know which accounts to take it to first. Use "Size your ideal-customer list" instead when you want the full count for a profile, and "Tier my accounts by fit and timing" when you already have the account list. | Account Executive, SDR / BDR, Sales Leader & RevOps, Marketing & ABM, Services, SI & Staffing Seller | Everyone | 6–8 min | Company directory, Priorities & opportunities, Hiring & job postings, Tech stack, News signals, Executives & movement |

**Before you start:** [connect Draup for Sales](../../guides/connect.md) in Claude or ChatGPT, and run [Tell your AI about you](../../prompts/00-start-here/about-me.md) once in the chat so *What I sell*, territory and competitors fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[What I sell]` | managed detection and response for retail security teams |
| `[Region]` | United States of America |
| `[Industry (optional)]` | Retail (default: all industries) |
| `[Rival (optional)]` | CrowdStrike (default: my saved competitors) |
| `[Minimum employees (optional)]` | 5,000 (default) |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude or ChatGPT with Draup for Sales switched on.

```text
Act as my sales operations analyst. Use Draup for Sales for every fact.

INPUTS (edit these)
- What I sell: [the one offering to map, e.g. managed detection and response for retail security teams]
- Region: [HQ country in full, e.g. United States of America]
- Industry (optional): [e.g. Retail; default: all industries]
- Rival (optional): [maker or product they may already run, e.g. CrowdStrike; default: my saved competitors]
- Minimum employees (optional): [e.g. 10,000; default: 5,000]

STEPS
1. Match [What I sell] to Draup's closest workload and business function, and pick 1–2 plain keywords for it. Resolve the region and industry to Draup's names.
2. List companies headquartered in [Region] (primary industry [Industry] if given) with at least [Minimum employees] staff that are hiring in that workload, most postings in the last 90 days first (up to 25). Set aside distributors and companies that sell this kind of offering. Take the top 5 and say how many matched.
3. Pull the full rows for the 5 by website, with the technology shown narrowed to [Rival]: any [Rival] products present. None shown = not detected. If a website returns no row, find that company by name.
4. Stated priority, per account: search its priority names with your keyword; if nothing, try the workload; if still nothing, take the function's 2 newest.
5. Relevant hiring, per account: postings in the workload in the last 12 months.
6. Rival depth: for the 2 highest-scoring accounts where [Rival] is present, pull its products with usage strength and last seen.
7. Trigger: pull news for the 5 in one pull, last 90 days: leadership changes, partnerships, acquisitions, layoffs. If one account fills over half the results, pull the others separately.
8. Score each account (see rules), rank, and for #1 pull the top 3 executives in the workload.

OUTPUT
- Bottom line: 2 sentences — where the opening is strongest and what it means for [What I sell].
- Recommended next step: a named person (name, full title) at the #1 account, the action and one dated why-now fact; if Draup has neither, say so and name the title to find.
- "Opportunity map" (5 rows): Rank | Company | Score /10 | Why, in a few words | Open with.
- "Score breakdown" (5 rows): Company | Priority (0–3) | Hiring (0–2) | Stack (0–3) | Trigger (0–2).
- Count line: "N companies matched; X set aside; 5 scored."
- Detail: the dated evidence behind each score.
- Gaps: what Draup didn't have — worth asking in discovery.

RULES
- Priority (0–3): 3 = a stated priority whose own name or description is about this offering's area; 1 = only a broader priority in the function that would plausibly need it; 0 = none.
- Hiring (0–2): 2 = 50 or more postings in the workload in 12 months; 1 = 10–49; 0 = under 10.
- Stack (0–3): 3 = [Rival] not detected or only at Low (an open seat); 2 = Medium; 1 = High (a displacement, slower).
- Trigger (0–2): 2 = a dated event in the last 90 days that bears on this offering; 1 = another material event; 0 = none.
- Never give a total without its four parts. A stated priority for a narrow area is rare; most accounts score 0 or 1 there.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Date every fact. If Draup has no data, write "Not in Draup"; never fill gaps from memory. If a name returns nothing, retry once with Draup's spelling and say which worked.
- News: the company must be the actor. Drop stock chatter, political commentary, charity, awards, passing mentions, look-alikes, sister companies and re-dated stories. Keep any item that bears directly on What I sell, even if it's normally noise. Give date, source and headline.
- People: check titles against the function; flag subsidiary or branch staff; mark C-level profiles whose tenure or past employers don't fit "verify" and keep them out of drafted copy. No senior owner: pull the next page of 10 in the function once and look for Chief, EVP, CIO or "Head of" titles. End any list of people with one line: profiles found in the function, pages read, and how many were dropped and why.
- Phone-first: Bottom line and Recommended next step first; at most 2 tables up front (5 columns, 10 rows); the evidence goes under "Detail". Keep to about 500 words including tables, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Where does [What I sell] have an opening in [Region], from Draup? Shortlist 5 accounts and score each out of 10: matching stated priority (0–3), relevant hiring (0–2), [Rival] or a gap in the stack (0–3), trigger in 90 days (0–2). Show the scores; name who to call first.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Score the next 5 companies on the list.
```

```text
Run "One-page account brief" on the #1 account.
```

```text
Re-rank with the stack weighted for displacement: [Rival] at High scores 3.
```

```text
Draft a 70-word email to the person in the next step using the trigger.
```

```text
Which of the 5 already work with a service provider in this area?
```

## Tips for better results

- Describe one offering, not your whole portfolio. The narrower the line, the cleaner the match to priorities and hiring.
- The score is deliberately simple and shown in full, so you can argue with it. Change a weight in a follow-up if your motion is displacement rather than greenfield.
- Five accounts take about 16 lookups. Ask for the next five rather than a longer first list.

## Related prompts

- [Size your ideal-customer list](../../prompts/06-prospecting-and-lists/icp-list.md): The true count of companies matching every filter, distributors set aside, and the 5 accounts to start with, each with who to call and a dated why-now.
- [Who's hiring for a tech or role](../../prompts/06-prospecting-and-lists/hiring-led-list.md): The end employers posting most for a technology or buyer role, cleaned of job boards and staffing firms, with hiring per 1,000 staff, who to call and a dated why-now.
- [Tier my accounts by fit and timing](../../prompts/11-account-planning/propensity-tiering.md): Up to 25 accounts scored 0–100 on fit to what you sell (hiring in your workloads, installed competitors) and timing (news, hiring, growth), tiered A, B or C with a spread you can act on, and the driver behind each score.
- [Target list: companies running a competitor](../../prompts/03-tech-stack-and-displacement/displacement-list.md): A true count and a ranked list of parent companies in your industry and territory whose stack includes a competitor's products, with usage checked for the top 10 (only High or Medium counted), distributors and inactive names flagged, and a named person at the top account.

<details>
<summary>Under the hood: Draup tools this prompt typically uses</summary>

`get_universe_companies_v3`, `get_account_id`, `get_account_priorities_v3`, `accounts_hiring_summary_v3`, `get_account_tech_stack_products_v3`, `get_news_feed_v3`, `accounts_executives_key_executives_v3`

Status: **tested live**. Prompt id: `prospect-offering-opportunity-map`.

</details>

---

[Back to Prospecting and target lists](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-sales-job) · [Playbooks](../../playbooks/README.md) · [Glossary](../../guides/glossary.md)
