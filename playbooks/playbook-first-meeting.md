[Home](../README.md) · [Connect Draup](../guides/connect.md) · [Use as a skill](../guides/use-as-a-skill.md) · [All prompts](../README.md#find-prompts-by-team-and-stage) · [Playbooks](../playbooks/README.md) · [Glossary](../guides/glossary.md)

# Be ready for a first meeting

> **Goal:** Walk into a first meeting knowing the account, the people in the room and the questions that will earn a second meeting.

**For:** Sales · **Time:** About 12 min with quick versions, 25–35 min with detailed · **Steps:** 4

**Step 0.** [Connect Draup for Sales](../guides/connect.md) and run [Tell your AI about you](../prompts/00-start-here/about-me.md) so your assistant knows what you sell. Then run the steps below in the same chat. Interactive pages are long; if a page step runs out of room, start a new Claude chat and give it the same company and the earlier results.

## Step 1. 10-minute pre-call snapshot

Gives you the 10-minute picture: size, two recent events, hiring in your function and its closest priority.

**Look for:** One priority and one dated event you can mention in the first two minutes. Check the company name it used is the parent, not a subsidiary.

Open the full prompt: [10-minute pre-call snapshot](../prompts/01-account-research/precall-snapshot.md)

Quick version:

```text
Call with [Company] in 10 minutes. Bottom line and who to contact first, then five 25-word bullets: size; 2 events from 90 days; hiring in the function closest to [What I sell]; its closest priority; one question.
```

## Step 2. Buying committee map

*Interactive page in Claude (40–60 Draup calls). In ChatGPT or Microsoft 365 Copilot, use the quick version below or the chat version in the full prompt.*

Shows who owns the problem and the budget in the function you sell into. Run it in the same chat so it reuses the company from step 1.

**Look for:** The entry point and sponsor it names first, and anyone flagged as subsidiary staff. If no C-level or "Head of" name appears, plan to ask who signs.

Open the full prompt: [Buying committee map](../prompts/02-buyers-and-stakeholders/buying-committee-map.md)

Quick version for any AI:

```text
Buying committee at [Company] for [What I sell] (map it to the closest Draup business function or workload and say which): entry point and sponsor by name first, then up to 10 people with full title, unit (flag subsidiaries), likely role and linked priority. No economic buyer? Check one more page.
```

## Step 3. Discovery questions built on their data

Turns the facts into hypothesis-led questions. Reuse the result from steps 1 and 2: run it in the same chat so it doesn't pull them again.

**Look for:** The 3 questions you'll definitely ask, and the one that tests whether the priority has budget this year.

Open the full prompt: [Discovery questions built on their data](../prompts/02-buyers-and-stakeholders/discovery-questions.md)

Quick version:

```text
Discovery prep for [Company]: bottom line and who else to invite, a 2-sentence opening insight, then 8 questions, each tied to a dated Draup fact, with the hypothesis and what a good answer tells me.
```

## Step 4. Competitor battlecard

*Interactive page in Claude (70–140 Draup calls). In ChatGPT or Microsoft 365 Copilot, use the quick version below or the chat version in the full prompt.*

Optional: run it when a known rival is in the deal. It works whether you sell software or services.

**Look for:** The win themes, the landmines to set and the objections to expect, with replies (in the chat version, the "how we win" points and any of the 10 end users that are this account's peers). Mark it internal use.

Open the full prompt: [Competitor battlecard](../prompts/09-competitive-intelligence/competitor-battlecard.md)

Quick version for any AI:

```text
Bottom line and next step first: internal battlecard on [Competitor] for my company: top customers in my workloads rated Red/Amber/Green by its share (services rival) or its largest installs rated by usage (software rival), 180 days of moves, three ways we win, trap questions, first account.
```

## What you finish with

A one-page meeting brief: account snapshot, who's who, an opening line, your discovery questions with the evidence behind each, and (if a rival is in play) the objection to expect.

---

[Home](../README.md) · [Connect Draup](../guides/connect.md) · [Use as a skill](../guides/use-as-a-skill.md) · [All prompts](../README.md#find-prompts-by-team-and-stage) · [Playbooks](../playbooks/README.md) · [Glossary](../guides/glossary.md)
