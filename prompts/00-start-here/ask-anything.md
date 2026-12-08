[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-team-and-stage) · [Playbooks](../../playbooks/README.md) · [Glossary](../../guides/glossary.md)

# Ask Draup anything

> **A direct, sourced answer to any sales question in your own words, with the library's data rules applied, and a pointer to the detailed prompt that goes deeper.**

| Use it when | Team and stage | Format | Seller type | Time | Draup data |
|---|---|---|---|---|---|
| When no prompt in the library fits what you need, or you just want to ask a question. Use a specific prompt instead when one matches: it asks for exactly the right data and gives a fuller answer. | Start here | Chat answer | Everyone | 2–4 min | Company profile & financials, Business priorities, Signals & news, Hiring, talent & locations, Tech stack & install base, Executives & moves |

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[My question]` | which of my accounts are investing most in supply-chain technology this year? |
| `[Companies (optional)]` | wideworldimporters.com, tailwindtraders.com |
| `[What I sell]` | supply-chain planning software |
| `[Decision I'm making (optional)]` | which two accounts to call first this week |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft 365 Copilot with Draup for Sales switched on.

```text
Act as my sales research analyst. Use Draup for Sales for every fact.

INPUTS (edit these)
- My question: [anything about a company, its people, technology, hiring, news, providers or an industry, e.g. which of my accounts are investing most in supply-chain technology this year?]
- Companies (optional): [websites, up to 5, e.g. wideworldimporters.com]
- What I sell: [one line, e.g. supply-chain planning software — skip if you ran the start-here prompt]
- Decision I'm making (optional): [e.g. which two accounts to call first this week]

STEPS
1. Restate my question in one line and say which kinds of Draup data can answer it: company profile and financials, stated priorities, executives and recent moves, technology in use, hiring, news in the last 90 days, outsourcing providers, or industry lists. If part of it can't be answered from Draup, say which part before you start.
2. If I named companies, find each by website (no match: retry once by name; show the match and score) and confirm it is the parent, not a subsidiary or brand. If I named none and the question needs them, ask me for up to 5, or use my saved accounts.
3. Plan the smallest set of lookups that answers the question: about 8 for one company; for a comparison, the match plus 2 lookups per company, then one executive lookup for the company that comes out on top. Narrow every pull to the business function closest to What I sell, the last 12 months for hiring and the last 90 days for news, and the top 10 rows.
4. Run the lookups. If one comes back empty or odd, say so and try one fallback (a broader function, the parent company, or a longer window).
5. Answer the question directly from what you found. Where two facts disagree, show both. Where Draup has nothing, write "Not in Draup".
6. If my question matches a more detailed prompt in the Draup Sales Prompt Library (for example an account brief, a buying committee, a competitor check or a target list), name it at the end so I can run it next.

OUTPUT
- Bottom line: 2 sentences that answer the question and say what it means for [What I sell] or my decision.
- Recommended next step: one action, with a named person and title where Draup has one and one dated fact that makes it timely. In a comparison, name the company to act on first and the person there. If there is none, say so.
- The evidence: one table of at most 5 columns and 10 rows, every row dated.
- What I couldn't answer: the parts of the question Draup doesn't cover.
- Gaps: what to ask the customer or check elsewhere.
- Go deeper: the one library prompt that fits best, by title.

RULES
- Answer the question I asked, not a general profile of the company.
- Judge a priority by its name and description. Ignore the generic "use cases" and technology tags Draup attaches to it; they often don't describe the company.
- Never fill a gap from memory or outside knowledge. If I ask for an opinion, label it as yours and keep it apart from the facts.
- Use Draup read-only: never save, create or change anything in Draup, and never use Draup's member, usage or page-visit data. Describe people by professional facts only and groups only in aggregate; never infer gender, ethnicity, age or other personal traits.
- If the question would need more than about 12 lookups, answer the most important part first and offer to continue.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Date every fact. If Draup has no data, write "Not in Draup"; never fill gaps from memory. If a name returns nothing, retry once with Draup's spelling and say which worked.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Quarter and year labels follow the company's fiscal calendar and can run ahead of the calendar year; say so when they do.
- News: the company must be the actor. Drop noise (outages, stock chatter, charity, awards, political commentary, look-alikes, re-dated stories), but keep any item that bears directly on What I sell. If sources conflict on a name or number, say so and don't repeat either as fact.
- People: full profile title, not the seniority label; flag subsidiary or branch staff. Mark any senior profile whose tenure or past employers don't fit the company "verify" and keep it out of the next step. Professional information only: never show or use emails, phone numbers, profile links or the demographic fields (gender, ethnicity, age) some profiles carry, and never infer protected traits. End any list of people with one line: profiles found in the function, pages read, and how many were dropped and why.
- Money: annual, millions of reporting currency. IT and R&D spend are modelled and move with revenue, so their growth isn't a signal.
- Hiring: postings are openings, not hires. Outsourcing engagements are Draup-derived records, not contracts.
- Phone-first: Bottom line and Recommended next step first; one table up front; keep to about 400 words including the table, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Using Draup for Sales only, answer: [My question]. Bottom line first, then a next step with a dated fact, then one table of dated evidence. Write "Not in Draup" for anything Draup doesn't cover; never fill gaps from memory.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Go one level deeper on the first row of the table.
```

```text
Turn this answer into a three-sentence note I can send to my manager.
```

```text
Which prompt in the Draup Sales Prompt Library would give me a fuller version of this answer?
```

## Tips for better results

- The more specific the question, the better: name the company, the area and the time frame.
- Say what decision the answer feeds; it changes what the assistant looks up first.
- If the answer is thin, run the detailed prompt it suggests under "Go deeper".
- Draup has no contract dates, renewal dates or prices. Ask what's in use, since when, and which providers are linked; the assistant will say which part it can't answer before it starts.

## Related prompts

- [Account dossier](../../prompts/01-account-research/account-dossier.md): An interactive dossier: thesis, headline numbers, ranked plays, install base or service footprint, partners and competition, people, priorities and financials.
- [Sales triggers](../../prompts/04-signals-and-timing/sales-triggers.md): A digest of executive moves, deals, expansions, M&A, hiring shifts and risks across a watchlist, ranked Act now, This week or Watch.
- [Buying committee map](../../prompts/02-buyers-and-stakeholders/buying-committee-map.md): The buying committee by role, from economic buyer to user, with remit, tenure, recent moves and the angle for each person.

<details>
<summary>Under the hood: Draup tools this prompt typically uses</summary>

`get_account_id`, `get_account_details_v3`, `get_account_priorities_v3`, `accounts_executives_key_executives_v3`, `get_account_tech_stack_products_v3`, `accounts_hiring_summary_v3`, `get_signal_news_v3`

Status: **tested live**. Prompt id: `setup-ask-anything`.

</details>

---

[Back to Start here](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-team-and-stage) · [Playbooks](../../playbooks/README.md) · [Glossary](../../guides/glossary.md)
