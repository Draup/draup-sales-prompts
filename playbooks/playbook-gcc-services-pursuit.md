[Home](../README.md) · [Connect Draup](../guides/connect.md) · [Use as a skill](../guides/use-as-a-skill.md) · [All prompts](../README.md#find-prompts-by-team-and-stage) · [Playbooks](../playbooks/README.md) · [Glossary](../guides/glossary.md)

# Outsourcing pursuit at a captive-centre account

> **Goal:** Size an account's outsourcing and captive-centre (GCC) footprint, read its sourcing intent, check the main incumbent, and build a pursuit brief for the executive sponsor.

**For:** Sales · **Time:** About 15 min with quick versions, 55–70 min with detailed · **Steps:** 5

**Step 0.** [Connect Draup for Sales](../guides/connect.md) and run [Tell your AI about you](../prompts/00-start-here/about-me.md) so your assistant knows what you sell. Then run the steps below in the same chat. Interactive pages are long; if a page step runs out of room, start a new Claude chat and give it the same company and the earlier results.

## Step 1. Outsourcing footprint and consolidation wedge

Shows who the account outsources to, for which work, and how concentrated it is.

**Look for:** Workloads with many small providers (a consolidation play) or one dominant incumbent (a displacement or second-vendor play). Note the #1 IT provider: step 4 uses it.

Open the full prompt: [Outsourcing footprint and consolidation wedge](../prompts/10-outsourcing-and-services/outsourcing-footprint.md)

Quick version:

```text
Bottom line and a next step (named person, dated why-now) first. Then size [Company]'s outsourcing: active engagements, top 10 IT and services providers by share, concentrated or long tail, and up to 3 consolidation wedges for [What I sell].
```

## Step 2. GCC opportunity finder

*Interactive page in Claude (70–90 Draup calls). In ChatGPT or Microsoft 365 Copilot, use the quick version below or the chat version in the full prompt.*

Maps the account's company-owned offshore centres: where, which functions are hiring and roughly how big. Name 3 peers in its industry when you run it, or it will guess.

**Look for:** Whether the centres look expanding, flat or shrinking, which functions sit there, and the play it recommends (build-operate-transfer, augment or defend). Treat site size as indicative.

Open the full prompt: [GCC opportunity finder](../prompts/10-outsourcing-and-services/gcc-opportunity-finder.md)

Quick version for any AI:

```text
Bottom line and next step (named person, dated why-now) first. Map [Company]'s capability centres in Draup: metro, functions hiring, 12-month postings, indicative size, likely new sites and peers' centre counts. Give a maturity read and the services play.
```

## Step 3. Is outsourced work coming back in-house?

Checks whether the account is building in-house what it used to outsource. Run it on the function closest to what you sell, and reuse the result from step 1 (outsourced workloads) and step 2 (capability centres) instead of pulling them again.

**Look for:** Workloads labelled re-insourcing risk: position augmentation or transition support there, not pure outsourcing. Capability gap and cost takeout are your openings.

Open the full prompt: [Is outsourced work coming back in-house?](../prompts/10-outsourcing-and-services/reinsourcing-risk.md)

Quick version:

```text
Bottom line and next step (named person, dated why-now) first. For [Company]'s top 10 outsourced workloads in my function, compare in-house postings over time, check capability centres, and label each: re-insourcing risk, capability gap, cost takeout or no signal.
```

## Step 4. A rival's footprint and your wedge

Shows how deep the incumbent is and where it's thin. For [Competitor], use the #1 IT provider from step 1.

**Look for:** The 3 thin workloads you'll lead with, and the incumbent's strongest areas to avoid.

Open the full prompt: [A rival's footprint and your wedge](../prompts/10-outsourcing-and-services/competitor-at-account.md)

Quick version:

```text
Bottom line and next step (named person, dated why-now) first. How big is [Competitor] at [Company] in Draup: rank, engagements, tier, delivery locations, and 3 thin workloads matching [What I sell]? If it's absent, analyse the largest provider.
```

## Step 5. Brief for a C-level pursuit meeting

Pulls it together into a Go or Not-yet brief. For [Business function], use the function closest to what you sell, and tell it to use the wedges from steps 1 and 4 and the labels from step 3.

**Look for:** The 3 workloads to lead with, the named buyer, the Go or Not-yet call and the 90-day plan.

Open the full prompt: [Brief for a C-level pursuit meeting](../prompts/11-account-planning/cxo-pursuit-brief.md)

Quick version:

```text
Bottom line and next step (named buyer, dated why-now) first. Build a C-level pursuit brief for [Company]'s [Business function] leader: 3 workloads to lead with (priorities plus incumbents), buyers, a Go or Not-yet check, meeting-1 questions and a 90-day plan.
```

## What you finish with

A CXO pursuit brief: outsourcing and GCC picture, sourcing intent by workload, the incumbent's weak spots, the lead offer, buyers, a go/no-go call and a 90-day plan.

---

[Home](../README.md) · [Connect Draup](../guides/connect.md) · [Use as a skill](../guides/use-as-a-skill.md) · [All prompts](../README.md#find-prompts-by-team-and-stage) · [Playbooks](../playbooks/README.md) · [Glossary](../guides/glossary.md)
