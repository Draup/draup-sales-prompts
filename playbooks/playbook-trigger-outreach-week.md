[Home](../README.md) · [Connect Draup](../guides/connect.md) · [Use as a skill](../guides/use-as-a-skill.md) · [All prompts](../README.md#find-prompts-by-team-and-stage) · [Playbooks](../playbooks/README.md) · [Glossary](../guides/glossary.md)

# A week of trigger-based outreach

> **Goal:** Turn one week of real account triggers into timely, multi-channel outreach: every message tied to a dated public fact, routed to the right person, with a call and voicemail behind each email and a clean re-open for stalled deals.

**For:** Sales, AM & CS · **Time:** About 20 min of quick runs across the week, 60–90 min with detailed · **Steps:** 6

**Step 0.** [Connect Draup for Sales](../guides/connect.md) and run [Tell your AI about you](../prompts/00-start-here/about-me.md) so your assistant knows what you sell. Then run the steps below in the same chat. Interactive pages are long; if a page step runs out of room, start a new Claude chat and give it the same company and the earlier results.

## Step 1. Sales triggers

*Interactive page in Claude (40–55 Draup calls). In ChatGPT or Microsoft 365 Copilot, use the quick version below or the chat version in the full prompt.*

Monday: finds the week's real triggers across your watchlist (up to 6 accounts per run on the Claude page, up to 10 in the chat version).

**Look for:** Accounts with a dated trigger in the window and its type: leadership change, funding, acquisition, restructuring, new site or partnership. Accounts with nothing new feed Friday's step.

Open the full prompt: [Sales triggers](../prompts/04-signals-and-timing/sales-triggers.md)

Quick version for any AI:

```text
Bottom line and next step first (named person, dated why-now). For [Accounts], list the real triggers in the look-back window, including leadership changes effective in it, each with a so-what for [What I sell]; give quiet accounts their nearest item outside it. Look-back window in days (default 7): [Window].
```

## Step 2. Email a newly appointed executive

Tuesday: writes the trigger email. Use this prompt for leadership changes; swap in the matching trigger prompt for funding, acquisitions, restructuring, new sites, hiring surges or new technology.

**Look for:** One confirmed public fact and one stated priority per email, and nothing that reveals how you found it. For restructuring triggers, use the detailed version, which rates sensitivity.

Open the full prompt: [Email a newly appointed executive](../prompts/05-outreach-and-messaging/new-executive.md)

Quick version:

```text
Bottom line and next step first. Find the newest VP-and-above appointment in [Function or area] at [Company] in 6 months, fact-check it, match a priority, and write a 90-word email and follow-up. None? Say so, then write on a priority.
```

## Step 3. Emails to three buyers at one account

Wednesday: for the one or two accounts that matter most, opens three threads (economic buyer, technical buyer, champion), each on a different priority.

**Look for:** A named person for each role, or the title to find. Stagger the sends; never reuse a paragraph across threads.

Open the full prompt: [Emails to three buyers at one account](../prompts/05-outreach-and-messaging/multithread.md)

Quick version:

```text
Bottom line and next step first (who to email first, named). Give [Company]'s economic buyer, technical buyer and champion each a different priority, name a person for each, and write two emails each with a staggered send plan.
```

## Step 4. Cold-call opener, talk track, objections

Thursday: call the people you emailed. Reuse the facts from steps 2 and 3 so the call matches the email.

**Look for:** An opener that continues the email they received. Keep installed-tool findings in your prep notes, not in the script.

Open the full prompt: [Cold-call opener, talk track, objections](../prompts/05-outreach-and-messaging/cold-call.md)

Quick version:

```text
Bottom line and next step first (who to call, named, and why today). From 2 confirmed public facts and [Company]'s priorities, write a 25-word opener, a 150-word talk track, three objection replies and three discovery questions for a [Persona].
```

## Step 5. Voicemail script plus follow-up email

Thursday, when they don't pick up: a voicemail and a same-day follow-up email. Reuse the same fact as the step 4 call.

**Look for:** The same fact in the voicemail and the email, and a yes-or-no reply option in the email.

Open the full prompt: [Voicemail script plus follow-up email](../prompts/05-outreach-and-messaging/voicemail.md)

Quick version:

```text
Bottom line and next step first (who to call, named, and why now). From one confirmed 60-day fact and one [Company] priority, write a 60-word voicemail, an 80-word follow-up email and a 40-word day-4 voicemail for a [Persona].
```

## Step 6. Re-engage a stalled or ghosted account

Friday: for stalled or ghosted accounts, including those with nothing new in step 1, lists what changed and writes a re-engagement and a break-up email.

**Look for:** The verdict: reopen now, reopen via a new person, or wait. If a new leader appeared, send the new-person version too.

Open the full prompt: [Re-engage a stalled or ghosted account](../prompts/05-outreach-and-messaging/reengage.md)

Quick version:

```text
Bottom line first (reopen now, reopen via a new person, or wait) and the next step with a named person. List confirmed changes at [Company] since [Last contact date], then write a 90-word re-engagement email and a 60-word break-up email.
```

## What you finish with

A logged week of outreach: each Act now account touched by email, call and voicemail on a dated fact, the top accounts multi-threaded to three people, and every stalled deal either re-opened, handed to a new contact, or closed out politely with a date to revisit.

---

[Home](../README.md) · [Connect Draup](../guides/connect.md) · [Use as a skill](../guides/use-as-a-skill.md) · [All prompts](../README.md#find-prompts-by-team-and-stage) · [Playbooks](../playbooks/README.md) · [Glossary](../guides/glossary.md)
