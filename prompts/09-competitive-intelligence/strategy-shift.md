[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-team-and-stage) · [Playbooks](../../playbooks/README.md) · [Glossary](../../guides/glossary.md)

# How a rival's strategy is shifting

> **How a competitor's stated priorities moved across its last three earnings calls, the acquisitions, leaders and cuts behind each shift, what changes in your deals and who to brief.**

| Use it when | Team and stage | Format | Seller type | Time | Draup data |
|---|---|---|---|---|---|
| After a rival's earnings call, a big acquisition or a leadership change. Use this for the strategic read; use "What a rival did this quarter" for a dated list of moves. | Sales › Qualify & compete, Marketing › Competitive positioning | Chat answer | Everyone | 4–6 min | Business priorities, Signals & news, Earnings-call transcripts, Funding & acquisitions |

**Before you start:** [connect Draup for Sales](../../guides/connect.md) in Claude, ChatGPT or Microsoft 365 Copilot, and run [Tell your AI about you](../../prompts/00-start-here/about-me.md) once in the chat so *What I sell*, territory and competitors fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Competitor]` | salesforce.com |
| `[What I sell]` | customer service platform |
| `[Area to watch (optional)]` | customer service and AI agents (optional) |
| `[Account to defend or win (optional)]` | thephonecompany.com (optional) |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft 365 Copilot with Draup for Sales switched on.

```text
Act as my competitive strategist who reads earnings calls. Use Draup for Sales for every fact. Don't use outside knowledge unless I ask, and label it if you do.

INPUTS (edit these)
- Competitor: [website, e.g. salesforce.com]
- What I sell: [one line, e.g. customer service platform — skip if you ran the start-here prompt]
- Area to watch (optional): [e.g. customer service and AI agents]
- Account to defend or win (optional): [website of a live deal or key customer, e.g. relecloud.com]

CONTEXT (why this matters)
A real shift shows on the call, in money and in people. Read a tech vendor's priorities as product moves.

STEPS
1. Find [Competitor] by website (no match: retry once by name, show match and score) and confirm the parent, not a subsidiary; if unsure, ask me.
2. List its earnings-call transcripts; note the latest three with fiscal quarter and release date.
3. Pull its key priorities grouped by function (up to 3 each, with fiscal quarter). Sort into New in the latest quarter, Repeated, and Older only. Focus on [Area to watch], or else on areas closest to [What I sell].
4. Search news for [Competitor], last 6 months (20+ items): executive moves, acquisitions, divestments, layoffs; mark the most important from the last 90 days.
5. Pull acquisitions in the last 12 months and reconcile with news. Flag announced-but-not-closed deals.
6. For each theme, link the priority, the money and the people.
7. If I gave [Account to defend or win], find it by website and pull its top 3 executives in the function closest to [What I sell] (one page of 10).

OUTPUT
- Bottom line: 2 sentences — the shift that matters most and what it means for [What I sell].
- Recommended next step: a named person (name, full title) at [Account to defend or win], the action this week, and [Competitor]'s dated move as the why-now; with no account given, name the role to brief.
- Table "Strategy read" (3): Shift | Strength (Strong = call + money + people; Moderate = two; Talk only) | Dated evidence | What changes in deals.
- Table "Money and people behind it" (up to 8): Date | Move | Size if given | Theme.
- "Trap question": one discovery question that exposes the rival's integration or execution risk.
- Detail: calls covered (Fiscal quarter | Release date) and priority shifts (Theme | New, Repeated or Fading | Latest quarter | Example priority).
- Gaps: what Draup lacked; ask in discovery.

RULES
- Keep only acquisitions and leadership items where [Competitor] is the actor and the event is in the window.
- Never estimate layoff numbers.
- Say where they'll bundle or discount, what new objection to expect, and where they're distracted.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Date and source every fact (headline for news); gaps are "Not in Draup", never filled from memory.
- Quarter and year labels follow the company's fiscal calendar and can run ahead of the calendar year; say so when they do.
- News: a question search plus the company feed (deals, M&A, executive moves, layoffs), company as actor. Drop stock chatter, charity, awards, political commentary, passing mentions, look-alikes and re-dated stories unless they bear on What I sell. Conflicting names or numbers: say so, repeat neither; single-source figures are unverified.
- The acquisitions table can miss deals; check 12 months of M&A news too. Divestments come from news only.
- People: pick by full profile title, not rank; check it fits the function (Draup names: IT, Sales & Marketing); flag subsidiary or branch staff. No C-level, EVP or "Head of"? Pull the next page of 10 in the function once for Chief, EVP, CIO or "Head of" titles. Mark "verify" any C-level profile whose tenure or past employers don't fit the parent; keep it out of drafted copy. Several share a title? Ask. Professional information only. Never show or use the demographic fields (gender, ethnicity, age), emails, phones or social links some profiles carry. End any list of people with one line: profiles found in the function, pages read, and how many were dropped and why.
- Phone-first: Bottom line and next step first; max 2 tables up front (5 columns, 10 rows); about 450 words above Detail, tables included.
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
How has [Competitor]'s strategy shifted across its last 3 earnings calls? Lead with the bottom line and who to brief. Rate each shift Strong, Moderate or Talk only, and say what changes in my deals.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Pull the latest call and quote the two passages that support the strongest shift.
```

```text
Which of my accounts run the products [Competitor] just acquired?
```

```text
Update my battlecard for [Competitor] with these shifts.
```

## Tips for better results

- "Talk only" themes are often marketing; Strong themes are what their reps will push next quarter.
- Acquisitions mid-integration are a classic opening: ask customers about roadmap certainty.

## Related prompts

- [Earnings call readout](../../prompts/01-account-research/earnings-call-readout.md): A quarter-by-quarter readout of stated priorities, cost programmes, investment themes and quotable lines, mapped to your offerings.
- [What a rival did this quarter](../../prompts/09-competitive-intelligence/recent-moves.md): The few moves a competitor made in the last 90 days that change your deals (customer wins, partnerships, launches, deals and leadership), the accounts to defend or attack, and the named person to call at the top one.
- [Competitor battlecard](../../prompts/09-competitive-intelligence/competitor-battlecard.md): Side by side on deals, workloads, verticals, delivery locations, hiring and recent wins, then their strengths, weak spots, landmines and win themes.

<details>
<summary>Under the hood: Draup tools this prompt typically uses</summary>

`get_account_id`, `get_account_transcripts`, `get_key_account_priorities`, `get_signal_news_v3`, `build_news_filters_v3`, `accounts_partnerships_mergers_v3`, `accounts_executives_key_executives_v3`

Status: **tested live**. Prompt id: `compete-strategy-shift`.

</details>

---

[Back to Competitive intelligence](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-team-and-stage) · [Playbooks](../../playbooks/README.md) · [Glossary](../../guides/glossary.md)
