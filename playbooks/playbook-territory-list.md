[Home](../README.md) · [Connect Draup](../guides/connect.md) · [Use as a skill](../guides/use-as-a-skill.md) · [All prompts](../README.md#find-prompts-by-team-and-stage) · [Playbooks](../playbooks/README.md) · [Glossary](../guides/glossary.md)

# Territory and list building: ICP to territories

> **Goal:** Turn what your best customers have in common into a sized list, tier it on fit and timing for what you sell, carve it into balanced territories, and send the first touches to the top tier.

**For:** Sales, Marketing · **Time:** About 15 min with quick versions, 45–60 min with detailed · **Steps:** 5

**Step 0.** [Connect Draup for Sales](../guides/connect.md) and run [Tell your AI about you](../prompts/00-start-here/about-me.md) so your assistant knows what you sell. Then run the steps below in the same chat. Interactive pages are long; if a page step runs out of room, start a new Claude chat and give it the same company and the earlier results.

## Step 1. ICP and lookalike builder

*Interactive page in Claude (75–110 Draup calls). In ChatGPT or Microsoft 365 Copilot, use the quick version below or the chat version in the full prompt.*

Finds the traits your best customers share, including activity in the work you sell, and turns them into a look-alike definition.

**Look for:** The definition and how many new companies it returns. It profiles 20 to 40 look-alikes, 40 by default. The customer data check (subsidiaries, venture arms) is in the chat version.

Open the full prompt: [ICP and lookalike builder](../prompts/06-prospecting-and-lists/icp-lookalike.md)

Quick version for any AI:

```text
Bottom line and next step first: find what my strongest clients for [What I sell] share in Draup (industry, HQ country, size band, the products they run, activity in my workloads), write it up as a look-alike definition, count the new companies it returns, then list the best 20 I don't serve yet with why each matches, and name who to call at the first one.
```

## Step 2. Size your ideal-customer list

Builds and counts the list. Reuse the definition from step 1 as its inputs, so the counts match.

**Look for:** A count that applies every filter, with distributors set aside, sized for your team, plus the 5 to start with.

Open the full prompt: [Size your ideal-customer list](../prompts/06-prospecting-and-lists/icp-list.md)

Quick version:

```text
Bottom line first: how many [Vertical] companies HQ'd in [Territory] with [Minimum employees]+ staff (running [Technology]) match every filter, distributors set aside. Then the 5 to start with, each with a dated why-now, and who to call first.
```

## Step 3. Tier my accounts by fit and timing

Scores up to 25 accounts from step 2 on fit and timing for what you sell.

**Look for:** A real spread across A, B and C; any account capped at C for low fit; and any website matched by name, with its score, to check.

Open the full prompt: [Tier my accounts by fit and timing](../prompts/11-account-planning/propensity-tiering.md)

Quick version:

```text
Bottom line and next step (named person, dated why-now) first. Tier [Accounts] for [What I sell] on fit (postings in my workloads, installed [Competitor]) and timing; Fit under 25 caps at C; show any name-matched website's score.
```

## Step 4. Carve balanced territories by geography

Carves the market into balanced territories, keeping whole regions together. Reuse the industry, country and size cut from step 2 so the counts match.

**Look for:** No territory more than about 10% off balance, holding and private-equity firms removed, and every single-account move listed. Over 100 accounts? Raise the size threshold first.

Open the full prompt: [Carve balanced territories by geography](../prompts/11-account-planning/territories.md)

Quick version:

```text
Bottom line and next step first. Count [Vertical] companies (primary industry) headquartered in [Country] with [Minimum employees]+ staff, drop owned, holding and private-equity firms, and split the rest into [Number of territories] territories by HQ region, balanced within 10%.
```

## Step 5. ABM cluster brief

*Interactive page in Claude (50–100 Draup calls). In ChatGPT or Microsoft 365 Copilot, use the quick version below or the chat version in the full prompt.*

Gives the A-tier accounts from step 3 a personalised first touch, 5 to 15 per run on the page, up to 10 per pass in the chat version.

**Look for:** Wave 1 accounts (Strong rows in the chat version) go to SDRs this week; the rest go to a nurture track.

Open the full prompt: [ABM cluster brief](../prompts/16-content-and-enablement/abm-cluster.md)

Quick version for any AI:

```text
Bottom line and next step first. For [Accounts] (up to 10; if it is a segment, take its 10 largest by IT spend), selling [What I sell]: the 2–3 priorities most of them share in Draup (how many accounts, dated proof), then a 2-sentence opener per account, tied to one stated priority and one 60-day signal. Table: Account | Shared theme | Signal (date) | Strength | Opener. Strong first (signal ties to the priority).
```

## What you finish with

A refined ICP, a sized list, A/B/C tiers with the scoring shown, territories per rep, and ready-to-send openers for the top tier.

---

[Home](../README.md) · [Connect Draup](../guides/connect.md) · [Use as a skill](../guides/use-as-a-skill.md) · [All prompts](../README.md#find-prompts-by-team-and-stage) · [Playbooks](../playbooks/README.md) · [Glossary](../guides/glossary.md)
