[Home](../README.md) · [Connect Draup](../guides/connect.md) · [Use as a skill](../guides/use-as-a-skill.md) · [All prompts](../README.md#find-prompts-by-team-and-stage) · [Playbooks](../playbooks/README.md) · [Glossary](../guides/glossary.md)

# Account manager: risk, QBR, expansion

> **Goal:** For an existing customer, see what changed, rate the renewal risk, rebuild any lost relationships, walk into the QBR with a point of view, and leave with a named expansion play.

**For:** AM & CS, Sales · **Time:** About 15 min with quick versions, 45–60 min with detailed · **Steps:** 5

**Step 0.** [Connect Draup for Sales](../guides/connect.md) and run [Tell your AI about you](../prompts/00-start-here/about-me.md) so your assistant knows what you sell. Then run the steps below in the same chat. Interactive pages are long; if a page step runs out of room, start a new Claude chat and give it the same company and the earlier results.

## Step 1. What changed since [Date]

Lists what changed at the customer since a date you choose (up to 12 months back).

**Look for:** New leaders, new tools, hiring shifts or restructuring in the areas you serve, and the verdict: defend, expand or monitor.

Open the full prompt: [What changed since [Date]](../prompts/04-signals-and-timing/change-log.md)

Quick version:

```text
Bottom line first (customer: defend, expand or monitor; lost deal: reopen, wait or watch) and next step with a named person. Then up to 10 dated changes at [Company] since [Date] that matter for [What I sell].
```

## Step 2. Renewal risk radar

*Interactive page in Claude (50–300 Draup calls). In ChatGPT or Microsoft 365 Copilot, use the quick version below or the chat version in the full prompt.*

Rates renewal risk for this one customer Red, Amber or Green with dated evidence. Use the chat or short version (it also works in Claude): it checks your named sponsor, senior exits in their function, layoffs and competitor usage. Reuse step 1's changes as context. The interactive page in Claude reads a book of 3 to 15 clients, so use it when you review this customer alongside the others up for renewal.

**Look for:** Any Red row, and whether your named sponsor is still in role. A rival product with High usage in your workloads is Red; Medium or newly detected is Amber; Green means nothing found (unverified). On the interactive page, look for this customer's rating (High, Elevated, Watch or Low) and its top driver.

Open the full prompt: [Renewal risk radar](../prompts/11-account-planning/renewal-risk.md)

Quick version for any AI:

```text
Bottom line and next step (named person, dated why-now) first. Renewal risk on each client in [Company] (if several: one roll-up row each, worst first, then detail for the worst): Red/Amber/Green for our main sponsor, leader exits in the areas we serve, layoffs, growth, [Competitor] tools installed or new in our workloads, negative news; overall rating, 2 actions.
```

## Step 3. New leaders and warm intro paths

Run it only if steps 1–2 show a new leader or a sponsor change; reuse those names and add where they came from and the warm paths to them.

**Look for:** Decision-makers you haven't met, especially any who worked at one of your customers. Book the introduction before the renewal conversation starts.

Open the full prompt: [New leaders and warm intro paths](../prompts/02-buyers-and-stakeholders/new-leaders-warm-paths.md)

Quick version:

```text
New leaders at [Company] in [Workload]: bottom line and who to contact first, then hires and promotions in the last 6 months (date, name, title, came from) and any current leaders who worked at [Our customers].
```

## Step 4. QBR / EBR prep

*Interactive page in Claude (50–75 Draup calls). In ChatGPT or Microsoft 365 Copilot, use the quick version below or the chat version in the full prompt.*

Sets the outcomes you delivered against what changed in your sponsor's function. Reuse the result from step 1: tell it to use those changes instead of pulling them again, and paste your outcomes.

**Look for:** 3 talking points that link a dated change to value you delivered, and 3 asks: expansion, reference, executive sponsor.

Open the full prompt: [QBR / EBR prep](../prompts/11-account-planning/qbr-prep.md)

Quick version for any AI:

```text
Lead with 3 talking points, 3 asks and a next step naming a person. QBR for my client [Company], review on [Review date]: what changed in the last 90 days (priorities, leaders, hiring, news, stack changes), set against what we deliver there.
```

## Step 5. Best entry points: expand or new

Turns the account into the five best expansion moves for what you sell, each marked Expand or New.

**Look for:** The entry point with the strongest dated evidence and the fewest incumbents. Make it the expansion ask in the QBR, with its likely owner as your next meeting.

Open the full prompt: [Best entry points: expand or new](../prompts/11-account-planning/entry-points.md)

Quick version:

```text
Bottom line and next step (named owner, dated why-now) first. Top 5 entry points at [Company] for [What I sell] in [Business function or Workload]: initiative, Expand or New (we run [Already deployed]), dated evidence, incumbents, [Competitor] installed, likely owner.
```

## What you finish with

A dated change log, a RAG risk view with owners, a plan to meet new leaders, a QBR brief with talking points and 3 asks, and one expansion play with a named owner.

---

[Home](../README.md) · [Connect Draup](../guides/connect.md) · [Use as a skill](../guides/use-as-a-skill.md) · [All prompts](../README.md#find-prompts-by-team-and-stage) · [Playbooks](../playbooks/README.md) · [Glossary](../guides/glossary.md)
