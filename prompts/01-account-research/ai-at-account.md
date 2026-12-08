[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-team-and-stage) · [Playbooks](../../playbooks/README.md) · [Glossary](../../guides/glossary.md)

# What this account is doing with AI

> **A dated picture of one account's AI activity: the AI priorities leadership has stated, whether hiring, tools in use and news back them up, and who owns AI, with a named person and a why-now.**

| Use it when | Team and stage | Format | Seller type | Time | Draup data |
|---|---|---|---|---|---|
| Before an AI, data or automation conversation, or when leadership asks "what is this account doing with AI?". Use "AI readiness against close peers" instead when you need a peer comparison, and "Are they really investing in X?" for a topic other than AI. | Sales › Account research, AM & CS › Onboarding & handover | Chat answer | Everyone | 4–6 min | Business priorities, Signals & news, Hiring, talent & locations, Tech stack & install base, Executives & moves |

**Solution area:** Generative AI

**Before you start:** [connect Draup for Sales](../../guides/connect.md) in Claude, ChatGPT or Microsoft 365 Copilot, and run [Tell your AI about you](../../prompts/00-start-here/about-me.md) once in the chat so *What I sell*, territory and competitors fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Company]` | lamnahealthcare.com |
| `[What I sell]` | AI engineering and data platform services |
| `[Focus (optional)]` | generative AI (default: all AI and machine learning) |
| `[Competitor (optional)]` | Databricks |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft 365 Copilot with Draup for Sales switched on.

```text
Act as my sales research analyst. Use Draup for Sales for every fact.

INPUTS (edit these)
- Company: [website, e.g. lamnahealthcare.com]
- What I sell: [one line, e.g. AI engineering and data platform services — skip if you ran the start-here prompt]
- Focus (optional): [e.g. generative AI; default: all AI and machine learning]
- Competitor (optional): [vendor or product, e.g. Databricks; default: my saved competitors]

STEPS
1. Find [Company] by website (no match: retry once by name; show the match and score) and confirm it is the parent, not a subsidiary, brand or sister company; if unsure, ask me. Use Draup's exact name from then on.
2. Stated AI priorities: pull priorities in Draup's AI and data science workload, the 5 newest. If none, search priority names for "AI" once. Keep only those whose name or description describes AI work, with source and quarter.
3. AI hiring: pull the 12-month monthly postings in the same workload (total, and the last 3 months against the average), then the 3 newest postings: title, date, location and any AI tools named.
4. AI tools: pull the makers ranked for the workload with their lead products, then the product rows for the top 3 AI makers (and [Competitor] if named) for usage strength and last seen.
5. Who owns AI: pull the first 5 executives tagged to the workload; check each full title is an AI or data role.
6. AI news: search the last 90 days for [Company]'s AI initiatives, deployments, partnerships and investments. Keep only items where [Company] itself builds, buys or deploys AI; drop items where AI is just the market it serves, and say how many you dropped.

OUTPUT
- Bottom line: 2 sentences — what [Company] is doing with AI and what it means for [What I sell].
- Recommended next step: one person by name and full title, what to do and why now (a dated fact from the last 90 days); say if either is missing.
- "AI priorities they've stated" (up to 5): Priority | Function | Source + quarter | What they said they'd do.
- "Does the evidence back the words?" (4 rows: Hiring, Tools, Ownership, News): Signal | What Draup shows | Date | Read (Backed, Mixed, Words only).
- "Who owns AI" (up to 5): Name | Full title | Unit | Time in role.
- "Why this matters for [What I sell]": 3 bullets: fact → implication → action.
- Detail: the 3 postings; AI tools with usage strength and last seen; news sources.
- Gaps: what Draup didn't have — worth asking in discovery.

RULES
- Judge a priority by its name and description. Ignore the generic use cases, technology tags and product lists Draup attaches: a priority tagged "Artificial Intelligence" isn't an AI priority unless its own words say so.
- An AI tool at Low usage means people are trying it, not that it is standard.
- Don't invent a maturity score or a spend figure; Draup has neither.
- If there is no stated AI priority, say so first; tools and postings alone don't make a strategy.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Date every fact. If Draup has no data, write "Not in Draup"; never fill gaps from memory. If a name returns nothing, retry once with Draup's spelling and say which worked.
- Quarter and year labels follow the company's fiscal calendar and can run ahead of the calendar year; say so when they do.
- Trust last-seen date and usage strength. Ignore first-seen dates, the confidence score and "Generic" rows. Say "fading", never "dropped".
- News: the company must be the actor. Drop noise (outages, stock chatter, charity, awards, political commentary, look-alikes, re-dated stories), but keep any item that bears directly on What I sell. If sources conflict on a name or number, say so and don't repeat either as fact.
- People: full profile title, not the seniority label; flag subsidiary or branch staff. Mark any senior profile whose tenure or past employers don't fit the company "verify" and keep it out of the next step. Professional information only. Never show or use the demographic fields (gender, ethnicity, age), emails, phones or social links some profiles carry. End any list of people with one line: profiles found in the function, pages read, and how many were dropped and why.
- Phone-first: Bottom line and Recommended next step first; at most 2 tables up front (5 columns and 10 rows max); reference tables under "Detail" at the end. Keep to about 500 words including tables, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
What is [Company] doing with AI, from Draup: stated AI priorities with quarter, AI hiring over 12 months, AI tools in use with usage strength, AI news in 90 days, and who owns AI. Say whether the evidence backs the words. Named next step first.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Run "AI readiness against close peers" to see how this compares with 3 peers.
```

```text
Which service providers are attached to these AI priorities?
```

```text
Show the AI job titles they posted most in the last 12 months.
```

```text
Draft a 90-word email to the person in the next step that quotes one stated priority.
```

## Tips for better results

- The most useful row is the mismatch: an AI priority stated on an earnings call with thin hiring behind it often means they'll buy help.
- Use Focus to narrow to generative AI or another slice; left blank, the prompt covers all AI and machine learning.
- News about a company selling into the AI boom isn't news about its own AI. The prompt drops those items and tells you how many.

## Related prompts

- [AI readiness against close peers](../../prompts/11-account-planning/ai-readiness.md): A read on the account's AI hiring, priorities, new tools and outsourced AI work, its AI hiring compared with up to 4 close peers, and who to raise it with.
- [Are they really investing in X?](../../prompts/04-signals-and-timing/investing-in-x.md): A Yes / Early / No verdict on whether hiring, headcount and stated priorities back up a technology theme, with proof postings, three talking points and a named person to call.
- [Is this account ready for generative AI?](../../prompts/07-solution-plays/genai-readiness.md): A 0–20 readiness score for generative AI at one account, with incumbents rated Red, Amber or Green (services rivals by share of engagements), a named owner with a dated why-now, an entry angle and four fact-based discovery questions.
- [Which priority to anchor your pitch on](../../prompts/01-account-research/priorities-by-function.md): The single priority to lead with, who likely owns it by name, where the account's priorities cluster and the vendors linked to each.

<details>
<summary>Under the hood: Draup tools this prompt typically uses</summary>

`get_account_id`, `get_account_priorities_v3`, `accounts_hiring_timeline_v3`, `accounts_hiring_job_postings_v3`, `get_product_competitors`, `get_account_tech_stack_products_v3`, `accounts_executives_key_executives_v3`, `get_signal_news_v3`

Status: **tested live**. Prompt id: `research-ai-at-account`.

</details>

---

[Back to Account research](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-team-and-stage) · [Playbooks](../../playbooks/README.md) · [Glossary](../../guides/glossary.md)
