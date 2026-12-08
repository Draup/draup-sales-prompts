[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-team-and-stage) · [Playbooks](../../playbooks/README.md) · [Glossary](../../guides/glossary.md)

# Monthly tracker for a market theme

> **A monthly report on one theme across an industry or a set of companies: what is new since last month, who did what and when, what it means for what you sell, and a carry-forward list so next month's run only shows what changed.**

| Use it when | Team and stage | Format | Seller type | Time | Draup data |
|---|---|---|---|---|---|
| When you track one theme (for example automation initiatives) for a team update, a newsletter or your own outreach, and want the same report every month. Use “Weekly industry digest” instead when you want all news for an industry, and “Sales triggers” for all triggers on your own accounts. | Marketing › Content & thought leadership, Sales › Territory planning, AM & CS › Account health | Chat answer | Everyone | 2–4 min | Business priorities, Signals & news, Executives & moves |

**Before you start:** [connect Draup for Sales](../../guides/connect.md) in Claude, ChatGPT or Microsoft 365 Copilot, and run [Tell your AI about you](../../prompts/00-start-here/about-me.md) once in the chat so *What I sell*, territory and competitors fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Theme]` | warehouse and store automation initiatives |
| `[Scope]` | Retail, or up to 10 websites such as northwindtraders.com, tailwindtraders.com |
| `[What I sell]` | robotics integration and warehouse software services |
| `[Since (optional)]` | the date of my last run (default: last 30 days) |
| `[Last report (optional)]` | paste last month's carry-forward list (default: none, this run is the baseline) |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft 365 Copilot with Draup for Sales switched on.

```text
Act as my market-signals analyst running a monthly tracker. Use Draup for Sales for every fact.

INPUTS (edit these)
- Theme: [what to track, in plain words, e.g. warehouse and store automation initiatives]
- Scope: [one industry, e.g. Retail — or up to 10 company websites, e.g. northwindtraders.com, tailwindtraders.com]
- What I sell: [one line, e.g. robotics integration and warehouse software services — skip if you ran the start-here prompt]
- Since (optional): [date of my last run; default: last 30 days]
- Last report (optional): [paste last month's carry-forward list; default: none]

STEPS
1. Restate [Theme] as one plain search question that says what counts (deployments, pilots, investments, vendor selections) and what doesn't. Resolve the industry or each website to Draup's name. Show the question, scope and window.
2. Search the news for that question inside the window: one search narrowed to the industry, or to my companies (if one company fills over half the results, search the others separately). A search returns the 20 best matches, not the newest.
3. Keep only items where a company in scope is the one doing the thing. Apply the noise rule; also drop distributors and items with no concrete action. Count drops by reason.
4. Date each item by when it happened, not when it was captured. Anything that happened before the window but was written about again goes under "Earlier, re-covered". Merge repeat coverage and count sources.
5. Compare with [Last report]: mark each item New, Update or Repeat (drop it). With no last report, everything is New and this run is the baseline.
6. For each kept item write who did what, any number, one "so what" for [What I sell], and a tag: Act now (this week), Plan (next touch) or Watch.
7. For the top Act-now company, pull the top 3 executives in the function that owns the theme, and search its stated priorities once with a theme keyword.

OUTPUT
- Bottom line: 2 sentences — what moved on [Theme] this month and what it means for [What I sell].
- Recommended next step: who (name and full title), what to do and why now (one dated fact); if neither, say so and name the title to look for.
- "New this month" (Act now first, then newest; up to 10): Date | Company | What they did (with any number) | So what | Tag.
- "Updates on earlier items": Date | Company | What changed.
- "Earlier, re-covered": company, original date and one line each.
- "Pattern": up to 2 bullets, or "No pattern yet".
- "Quiet" (company scope only): companies with nothing on theme.
- "Carry forward": a plain list (Date | Company | Item) of everything kept, to paste into Last report next month.
- Detail: sources per item; whether the top company's priorities name the theme; drops by reason.
- Gaps: what Draup didn't have — worth asking in discovery.

RULES
- Every item needs an event date inside the window; drop anything you can't date.
- A count of news items is not a market size. Call something a pattern only with 3 or more companies behind it, and name them.
- Keep the search question's wording the same every month so runs compare.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Date every fact. If Draup has no data, write "Not in Draup"; never fill gaps from memory. If a name returns nothing, retry once with Draup's spelling and say which worked.
- News noise: drop stock chatter, charity, sponsorships, awards, political commentary, passing mentions, look-alike names, sister companies, recruitment ads, supplier press releases, bank branches, registrar notices, single-store sales and re-dated old stories (use the event date). Outages, incidents, breaches and regulatory inquiries count for security, reliability, IT operations or compliance sellers; keep any item that bears directly on What I sell. Give source, headline and link (if any) per item.
- People (professional information only): check each full title against the function; flag subsidiary or branch staff and mark any C-level profile whose tenure or past employers don't fit the parent "verify" (kept out of copy). End any list of people with one line: profiles found in the function, pages read, and how many were dropped and why. Never show or use the demographic fields (gender, ethnicity, age), emails, phones or social links some profiles carry.
- Phone-first: Bottom line and Recommended next step first; up front at most 2 tables (5 columns, 10 rows); the rest under "Detail". About 450 words including tables; then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Monthly Draup tracker for [Theme] across [Scope]: items new since [Since], dated by event date — who did what, any number, and what it means for what I sell. Drop suppliers, awards and re-covered older stories. End with a carry-forward list for next month.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Run it again next month: here is the carry-forward list as Last report.
```

```text
Run "Signal-led emails for up to 10 accounts" on the Act-now companies.
```

```text
Narrow the theme to [sub-theme] and re-run the same window.
```

```text
Which of these companies are in my saved accounts?
```

```text
Write this up as a 150-word update for my team, with dates and sources.
```

## Tips for better results

- Save the "Carry forward" block. Pasting it into Last report next month is what turns this from a search into a tracker.
- Keep the Theme wording stable from month to month, and say what counts ("deployments, pilots and vendor selections") so supplier marketing gets dropped.
- An industry scope finds companies you weren't watching; a company scope tells you which of your accounts were quiet. Run both if you need both.
- Older announcements get re-reported for weeks. The prompt dates each item by when it happened and lists re-coverage separately.

## Related prompts

- [Weekly industry digest](../../prompts/04-signals-and-timing/weekly-industry-digest.md): The week's top moves across a vertical, from deals and executive changes to M&A, GCCs and funding, with the so-what, as a shareable newsletter.
- [Sales triggers](../../prompts/04-signals-and-timing/sales-triggers.md): A digest of executive moves, deals, expansions, M&A, hiring shifts and risks across a watchlist, ranked Act now, This week or Watch.
- [Who in my market just [did X]?](../../prompts/04-signals-and-timing/news-question-templates.md): A clean, dated list of the companies in your industry and country that just did one thing you choose (M&A, layoffs, leadership changes, expansion or new centres, funding, or partnerships), with source counts and a named person at the best account.
- [Signal-led emails for up to 10 accounts](../../prompts/04-signals-and-timing/signal-to-email.md): For one account or up to 10 per pass: the most relevant recent signal (preferring your territory), the priority it supports, a fact check, and a short opener written in your persona's language that ends in one easy ask.

<details>
<summary>Under the hood: Draup tools this prompt typically uses</summary>

`build_news_filters_v3`, `get_signal_news_v3`, `get_account_id`, `accounts_executives_key_executives_v3`, `get_account_priorities_v3`

Status: **tested live**. Prompt id: `signals-market-theme-tracker`.

</details>

---

[Back to Signals and timing](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-team-and-stage) · [Playbooks](../../playbooks/README.md) · [Glossary](../../guides/glossary.md)
