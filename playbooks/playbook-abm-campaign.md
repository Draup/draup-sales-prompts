[Home](../README.md) · [Connect Draup](../guides/connect.md) · [Use as a skill](../guides/use-as-a-skill.md) · [All prompts](../README.md#find-prompts-by-team-and-stage) · [Playbooks](../playbooks/README.md) · [Glossary](../guides/glossary.md)

# Run an ABM campaign for 10–20 accounts

> **Goal:** Pick 10–20 target accounts, tier them, write each one a personalised opener from its own priorities and signals, multithread the top accounts, nurture the rest and refresh the list every week.

**For:** Marketing, Sales · **Time:** About 20 min with quick versions, 50–70 min with detailed · **Steps:** 5

**Step 0.** [Connect Draup for Sales](../guides/connect.md) and run [Tell your AI about you](../prompts/00-start-here/about-me.md) so your assistant knows what you sell. Then run the steps below in the same chat. Interactive pages are long; if a page step runs out of room, start a new Claude chat and give it the same company and the earlier results.

## Step 1. Tier my accounts by fit and timing

Scores up to 25 candidate accounts on fit and timing for what you sell; keep the top 10–20 for the campaign.

**Look for:** A and B accounts for the campaign, any account capped at C for low fit, and websites matched by name, with their score, to check before you load them.

Open the full prompt: [Tier my accounts by fit and timing](../prompts/11-account-planning/propensity-tiering.md)

Quick version:

```text
Bottom line and next step (named person, dated why-now) first. Tier [Accounts] for [What I sell] on fit (postings in my workloads, installed [Competitor]) and timing; Fit under 25 caps at C; show any name-matched website's score.
```

## Step 2. ABM cluster brief

*Interactive page in Claude (50–100 Draup calls). In ChatGPT or Microsoft 365 Copilot, use the quick version below or the chat version in the full prompt.*

On the interactive page, give it 5 to 15 accounts; it returns the 3–4 themes they share, waves (1–3) and a one-line hook per account. With more accounts, split into two clusters, e.g. by industry. In the chat and short versions, it writes a 2-sentence opener per account from one priority and one 60-day signal, up to 10 per pass (run it twice for 20: accounts 1–10, then 11–20).

**Look for:** Wave 1 accounts (Strong rows in the chat version) launch in week 1; the rest go to the nurture sequence in step 4. Check no hook pitches a technology account its own product category.

Open the full prompt: [ABM cluster brief](../prompts/16-content-and-enablement/abm-cluster.md)

Quick version for any AI:

```text
Bottom line and next step first. For [Accounts] (up to 10; if it is a segment, take its 10 largest by IT spend), selling [What I sell]: the 2–3 priorities most of them share in Draup (how many accounts, dated proof), then a 2-sentence opener per account, tied to one stated priority and one 60-day signal. Table: Account | Shared theme | Signal (date) | Strength | Opener. Strong first (signal ties to the priority).
```

## Step 3. Emails to three buyers at one account

For the 2–3 A-tier accounts in wave 1 (Strong rows in the chat version), opens three threads (economic buyer, technical buyer, champion). Reuse step 2's priority and signal for that account.

**Look for:** A named person for each role, a different priority per thread and a staggered send plan.

Open the full prompt: [Emails to three buyers at one account](../prompts/05-outreach-and-messaging/multithread.md)

Quick version:

```text
Bottom line and next step first (who to email first, named). Give [Company]'s economic buyer, technical buyer and champion each a different priority, name a person for each, and write two emails each with a staggered send plan.
```

## Step 4. 3-email sequence for one industry persona

Writes the 3-email nurture sequence for your main persona in the campaign's main industry.

**Look for:** Emails that open with a dated industry move, never presented as your customer. Load the accounts in waves 2 and 3 (no Strong row in the chat version) from step 2.

Open the full prompt: [3-email sequence for one industry persona](../prompts/16-content-and-enablement/email-sequence.md)

Quick version:

```text
Bottom line and next step first: a 3-email sequence (120 words each, with subjects) for a [Persona] in [Vertical], on 3 [Business function] priorities, each with a dated company example, plus the first account to load.
```

## Step 5. Sales triggers

*Interactive page in Claude (40–55 Draup calls). In ChatGPT or Microsoft 365 Copilot, use the quick version below or the chat version in the full prompt.*

Every Monday of the campaign, checks your campaign accounts for new triggers (up to 6 per run on the Claude page, up to 10 in the chat version; run it again for the rest).

**Look for:** A new trigger at a nurture account: move it to a personal touch that week, using the person and so-what it names.

Open the full prompt: [Sales triggers](../prompts/04-signals-and-timing/sales-triggers.md)

Quick version for any AI:

```text
Bottom line and next step first (named person, dated why-now). For [Accounts], list the real triggers in the look-back window, including leadership changes effective in it, each with a so-what for [What I sell]; give quiet accounts their nearest item outside it. Look-back window in days (default 7): [Window].
```

## What you finish with

A tiered campaign list of 10–20 accounts, a sourced opener for each, three-person threads at the top accounts, a nurture sequence for the rest and a weekly trigger check that moves accounts from nurture to personal outreach.

---

[Home](../README.md) · [Connect Draup](../guides/connect.md) · [Use as a skill](../guides/use-as-a-skill.md) · [All prompts](../README.md#find-prompts-by-team-and-stage) · [Playbooks](../playbooks/README.md) · [Glossary](../guides/glossary.md)
