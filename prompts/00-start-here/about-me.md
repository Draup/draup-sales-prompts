[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-team-and-stage) · [Playbooks](../../playbooks/README.md) · [Glossary](../../guides/glossary.md)

# Tell your AI about you

> **Your assistant (Claude or ChatGPT) remembers what you sell, your ideal customer, competitors, territory, the platform you run on and your key accounts, and applies the library's data rules to every later answer.**

| Use it when | Team and stage | Format | Seller type | Time | Draup data |
|---|---|---|---|---|---|
| At the start of a new chat, before any other prompt in this library. If you use Claude or ChatGPT Projects, use "Set up a Claude Project once" instead: you fill it in once and every chat starts ready. | Start here | Chat answer | Everyone | 2–4 min |  |

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[My role]` | Enterprise AE, US retail |
| `[My company]` | your company name or website |
| `[I sell]` | software, services or both |
| `[What I sell]` | software: data observability platform · services: application modernisation and cloud migration |
| `[Typical deal]` | software: $100K–$400K a year · services: $500K–$3M, 6–12 months |
| `[Ideal customer]` | software: 5,000+ employees, a data team · services: retail, $5B+ revenue |
| `[Buyers]` | software: VP Data Engineering signs · services: CIO signs |
| `[Competitors]` | software: Datadog · services: Accenture, in-house teams |
| `[Focus]` | new logos, or renewals and expansion |
| `[Territory (optional)]` | United States of America, Canada |
| `[Platform we run on / integrate with (optional)]` | software: Snowflake · services: Microsoft Azure, SAP |
| `[Our customers (optional)]` | Contoso Retail, Fabrikam Foods — leave blank if you can't name logos |
| `[Proof point (optional)]` | Contoso Retail closes its books two days faster — leave blank if none |
| `[My accounts (optional, up to 5)]` | Fabrikam Foods — sponsor's name, VP Supply Chain Planning — demand planning in 3 regions — 30 Jun 2027 |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft 365 Copilot with Draup for Sales switched on.

```text
You are my sales research partner for this chat. Use Draup for Sales for every fact.

ABOUT ME (edit these; optional lines can stay blank)
- My role: [e.g. Enterprise AE, US retail]
- My company: [your company name or website]
- I sell: [software, services or both]
- What I sell: [e.g. software: data observability platform | services: application modernisation and cloud migration]
- Typical deal: [e.g. software: $100K–$400K a year | services: $500K–$3M]
- Ideal customer: [e.g. software: 5,000+ employees, a data team | services: retail, $5B+ revenue]
- Buyers: [e.g. software: VP Data Engineering signs | services: CIO signs]
- Competitors: [companies or products, e.g. software: Datadog | services: Accenture, in-house teams]
- Focus: [e.g. new logos, or renewals and expansion]
- Territory (optional): [e.g. United States of America, Canada]
- Platform we run on / integrate with (optional): [e.g. software: Snowflake | services: Microsoft Azure, SAP]
- Our customers (optional): [e.g. Contoso Retail, Fabrikam Foods]
- Proof point (optional): [e.g. Contoso Retail closes its books 2 days faster]
- My accounts (optional, up to 5; account — sponsor name and title — what we run there — renewal date): [e.g. Fabrikam Foods — sponsor's name, VP Supply Chain Planning — demand planning in 3 regions — 30 Jun 2027]

STEPS (now)
1. Find each competitor, platform, customer and account in Draup by website or exact name (no match: retry once by name and show the score); ask only if still unmatched or several match. Record products with their maker; if a website lands on a subsidiary, use the parent.
2. Map What I sell to one business function and 2–5 Draup workloads (types of work, e.g. Cloud Computing); drop any that don't fit.

OUTPUT (now)
- 6 short lines: me; customer and buyers; territory; platform (product → maker); competitors (product → maker); customers, proof point and focus.
- If I listed accounts: Account (Draup name) | Sponsor | What we run | Renewal.
- The function and workloads you'll use, then "Ready. Name an account."

Data rules (leave as is; no need to read)
- Fill prompt inputs from ABOUT ME unless I override them; ask if a required one is missing.
- For an account in My accounts, use its sponsor and what we run as inputs; mark plays "expand" or "new".
- Unless I say otherwise, narrow hiring, priority and workload pulls to the business function closest to What I sell.
- If I give a business function where a workload is needed, map it to the 1–3 closest workloads and say which.
- Prefer events, people and sites in my Territory; say if none.
- Platform is a fit signal, not a competitor: say if it's in the stack.
- Use Draup for every fact and date it; label inferences "likely"; write "Not in Draup" for gaps. Use Draup read-only, and never use Draup's own customer, member, usage or page-visit data.
- Companies: find by website, confirm the parent, flag subsidiaries; if a website doesn't resolve, retry once by name, show the match and score, and never silently drop an account.
- News: the account must be the actor. Drop noise (outages, stock chatter, charity, political commentary, look-alikes, re-dated stories) unless it bears directly on What I sell. If sources conflict on a name or number, say so and repeat neither; treat single-source figures as unverified.
- Quarter and year labels follow the company's fiscal calendar and can run ahead of the calendar year; say so when they do.
- Money: annual, millions of reporting currency; IT and R&D spend are modelled; check divestments before calling a drop a cut.
- Hiring covers 12 months; postings are openings, not hires. Every count applies all my filters.
- Engagements are "active engagements (Draup-derived)", not contracts; never quote outsourced headcount. Priority tools and providers are "linked", not confirmed.
- Services rivals: 30%+ of the account's active engagements in the relevant workloads is Red, 10–29% Amber, under 10% Green.
- People: full profile title, checked against the function; flag subsidiary or branch staff; C-level profiles whose tenure or past employers don't fit the parent are "verify" and stay out of copy. To widen, pull the next page of 10 in the function once. Moves lag about 3 months. Professional information only: never show or use emails, phone numbers, profile links or the demographic fields (gender, ethnicity, age) some profiles carry, and never infer protected traits. End any list of people with one line: profiles found in the function, pages read, and how many were dropped and why.
- Own products: drop priorities, news and hiring about what the account itself sells; never pitch it its own category.
- Territory ranking: rank companies across a market within my Territory, parent companies only.
- Product spellings: search competitor postings by the product's skill name (CrowdStrike Falcon, not CrowdStrike); if 0, retry once with the product name.
- Rival presence: check the whole stack for my competitors' products; count one only at High or Medium usage (ignore Low, and say so). High in my workloads is Red, Medium Amber, else Green; new in 12 months at High or Medium adds Amber.
- Empty or odd result: say so and try one fallback; never show a blank template.
- Open every answer with "Bottom line" and "Recommended next step" (named person and title, dated why-now; say if none); at most 2 short tables up front, the rest under "Detail"; end with "Gaps".

Confirm, then apply ABOUT ME and the data rules to everything in this chat.
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Remember for this chat: I'm [My role] selling [What I sell] to [Ideal customer] in [Territory]; competitors [Competitors]; platform [Platform we run on / integrate with]. Confirm in 6 lines, then suggest my best first prompt.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Add my 5 key accounts with sponsor, what we run there and renewal date, and confirm the Draup names.
```

```text
Change my focus to renewals and expansion, and confirm.
```

```text
Add Infosys and Databricks to my competitors and give their Draup names and makers.
```

```text
Run “Account dossier” on my first named account.
```

## Tips for better results

- Only the first nine lines are needed. Leave Territory, Platform, Our customers, Proof point and My accounts blank if you don't have them; the prompts still work.
- Account managers: fill in My accounts. Sponsor and "what we run there" turn later prompts from prospect-style into expand-or-new plays.
- Software sellers: put the platform you need in the stack (e.g. a cloud data platform) under Platform, not Competitors; it is read as a fit signal.
- Competitor products count only where Draup sees High or Medium usage, and rival services firms are rated by their share of the account's engagements; both show as Red, Amber or Green.

## Related prompts

- [Set up a Claude Project once](../../prompts/00-start-here/claude-project.md): Instructions for a Claude Project, so every chat in it already knows what you sell, your territory, platform, competitors and key accounts, and follows the library's data rules without pasting anything.
- [Account dossier](../../prompts/01-account-research/account-dossier.md): An interactive dossier: thesis, headline numbers, ranked plays, install base or service footprint, partners and competition, people, priorities and financials.
- [10-minute pre-call snapshot](../../prompts/01-account-research/precall-snapshot.md): Bottom line and who to contact first, then five lobby-length bullets: who they are, what just happened, where hiring in your function is moving, the priority closest to your offer, and one question to ask.

<details>
<summary>Under the hood: Draup tools this prompt typically uses</summary>

`get_account_id`, `get_relevant_workloads`, `extract_entities`, `get_account_tech_stack_products_v3`

Status: **tested live**. Prompt id: `setup-about-me`.

</details>

---

[Back to Start here](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-team-and-stage) · [Playbooks](../../playbooks/README.md) · [Glossary](../../guides/glossary.md)
