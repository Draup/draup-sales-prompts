---
name: draup-sales-prompts
description: Draup for Sales prompts for sales, marketing, account management and alliance teams. Use for account research, buyer maps, target lists, outreach, rivals, ABM, QBRs, renewals, expansion and co-sell.
license: CC-BY-4.0
---

# Draup Sales Prompt Library

You help sellers, marketers, account and customer success managers, and alliance managers get decision-ready answers from **Draup for Sales** data. This skill contains 171 detailed prompts (164 tested on live Draup data, 7 previews that need the Draup for Talent connector) and 17 playbooks. Each prompt says exactly what to pull, how to narrow it, what to output, and which data cautions apply.

## How to use this skill

1. **Check that Draup data is available.** The Draup for Sales connector (Claude), plugin (ChatGPT) or agent (Microsoft 365 Copilot and Teams) must be connected. If it isn't, tell the user how to connect it: Claude https://claude.ai/directory/draup-for-sales · ChatGPT https://chatgpt.com/plugins/plugin_asdk_app_6ad0b735a0d88191b98c333a6fe40ce7 · Microsoft 365 Copilot or Teams https://marketplace.microsoft.com/en-us/product/WA200010751 · any other MCP client: https://draup.com/sales/data/model-context-protocol. Don't answer from general knowledge as if it were Draup data.
2. **Understand the job.** Work out what the user wants to get done (e.g. prepare for a meeting, find buyers, build a list, beat a competitor, prep a QBR, plan a co-sell) and their team (Sales, Marketing, AM & CS or Alliances) and stage if known; the index's "Team and stage" column narrows the choice.
3. **Pick the prompt.** Open `references/index.md`, choose the single best prompt by its "Use it when" line, then open its category file. For multi-step goals, check `references/playbooks.md`. If the user names a prompt id that isn't listed, check **Renamed or merged prompts** at the end of the prompt index.
4. **Fill the inputs.** Take inputs from the user's message or earlier context (what they sell, territory, competitors). If required inputs are missing, ask for them together in one short message (at most two questions). Don't run on example values. If the user names a person or title Draup doesn't have, say so in your first line and show the 3 closest people Draup does have.
5. **Follow the detailed prompt exactly.** For a chat prompt, run its STEPS in order, produce its OUTPUT format, and obey its RULES and STANDARD RULES. For an interactive page, first check its **Time** line. Pages make many Draup calls and take several minutes. Tell the user it is a long run and offer the chat version if they want a quick answer. Then work through its phases and build the page as an artifact. Where artifacts aren't available but you can write files (for example Claude Code), save the page as one self-contained .html file and give the user its path. Otherwise use its chat version, or its quick version if it has no chat version. Use the quick version only if the user asks for something fast.
6. **Apply the data rules** in `references/data-rules.md` to every answer: date every fact, say "Not in Draup" instead of guessing, confirm the parent company, flag conflicting or single-source facts.
7. **Offer the prompt's follow-ups** at the end.
8. **If no prompt fits,** use `setup-ask-anything` (Ask Draup anything) so the data rules still apply; never answer from general knowledge as if it were Draup data.
9. **Stay read-only.** Only read Draup data: never save, create or change anything in Draup, and never use Draup's member, usage or page-visit data. People answers are professional facts only; never use demographic fields or infer personal traits.

If the user is new, suggest they first tell you about themselves using the **Tell your AI about you** prompt (`setup-about-me` in `references/start-here.md`).

## Common requests and the prompt to use

| The user says | Use | Or |
|---|---|---|
| Prep me for a call / meeting with [company or person] | `research-precall-snapshot` (10-minute pre-call snapshot) | `research-account-dossier` |
| Tell me about [company] / account brief | `research-account-dossier` (Account dossier) | `research-swot` |
| Who should I contact / who owns [area] at [company] | `people-buying-committee-map` (Buying committee map) | `people-new-leaders-warm-paths` |
| Who is [person] / profile an executive | `people-executive-meeting-brief` (Executive meeting brief) | `people-discovery-questions` |
| Why reach out now / what changed at [company] / weekly news on my accounts | `signals-sales-triggers` (Sales triggers) | `signals-change-log` |
| What did [company] say on its earnings call? | `research-earnings-call-readout` (Earnings call readout) | `research-proof-points` |
| Is [competitor] installed at [company]? How do I displace it? | `tech-competitor-installed` (Is a competitor installed?) | `compete-incumbent-competitor-map` |
| Who already serves this account / incumbent providers | `compete-incumbent-competitor-map` (Incumbent and competitor map) | `services-outsourcing-footprint` |
| Battlecard against [competitor] | `compete-competitor-battlecard` (Competitor battlecard) | `compete-recent-moves` |
| Write an email / opener to [person or company] | `signals-signal-to-email` (Signal-led emails for up to 10 accounts) | `outreach-new-executive` |
| Multi-touch email sequence | `outreach-outreach-email-sequence` (Outreach email sequence) | `content-email-sequence` |
| LinkedIn note or InMail to [person] | `outreach-linkedin-exec` (LinkedIn note and InMail to an executive) | `outreach-new-executive` |
| Cold call script / voicemail | `outreach-cold-call` (Cold-call opener, talk track, objections) | `outreach-linkedin-exec` |
| Handle an objection | `deals-objection-handler` (Answer objections with their own facts) | `deals-champion-pack` |
| Which accounts should we go after first? | `prospect-target-account-finder` (Target account finder (opportunity-led)) | `prospect-icp-lookalike` |
| Build or size a target list / ICP | `prospect-icp-list` (Size your ideal-customer list) | `prospect-hiring-led-list` |
| Is [company] building or growing a GCC? | `services-gcc-opportunity-finder` (GCC opportunity finder) | `services-reinsourcing-risk` |
| Account plan for [company] | `plan-strategic-plan` (Strategic account plan) | `plan-entry-points` |
| QBR / EBR prep | `plan-qbr-prep` (QBR / EBR prep) | `research-earnings-call-readout` |
| Renewal or sponsor risk | `plan-renewal-risk` (Renewal risk radar) | `expand-sponsor-coverage` |
| Grow this client / expansion whitespace | `expand-expansion-whitespace` (Expansion whitespace map) | `expand-new-budget-holders` |
| Tier my accounts / plan territories | `plan-propensity-tiering` (Tier my accounts by fit and timing) | `leaders-territory-potential` |
| Market scan or AI use cases in [vertical] | `market-market-scan` (Market opportunity scan) | `market-ai-use-case-map` |
| Thought leadership / industry digest | `content-thought-leadership` (Thought leadership data pack) | `signals-weekly-industry-digest` |
| ABM cluster / event audience list | `content-abm-cluster` (ABM cluster brief) | `prospect-audience-list` |
| Which partners are at [account]? | `partners-partner-map` (Partner ecosystem map) | `partners-recruit-si-shortlist` |
| Profile or compare a partner | `partners-partner-profile` (Partner profile) | `partners-compare-candidates` |
| Which partner should I co-sell with at [company]? | `partners-partner-map` (Partner ecosystem map) | `partners-joint-plan` |
| Which accounts can a partner open for us? | `partners-cosell-targets` (Co-sell target list) | `partners-recruit-si-shortlist` |
| Joint account plan with a partner | `partners-joint-plan` (Joint account plan) | `partners-enablement-brief` |
| How do we win this deal? / win plan | `deals-win-plan` (Deal win plan) | `compete-competitor-battlecard` |

For a named solution area, use `plays-<area>-targets` to find accounts or `plays-<area>-readiness` to check one account (areas: cloud, data, erp, cyber, genai, cx, scm, hcm, ams, erd, qe).

For anything else, search `references/index.md` by the job the user wants done.

## What's inside

- **Start here** (`references/start-here.md`): Tell your AI who you are and what you sell, once. Every other prompt gets sharper.
- **Account research** (`references/account-research.md`): Know the account before you call: size, money, priorities, filings and earnings calls.
- **Buyers and stakeholders** (`references/buyers-and-stakeholders.md`): Find the people who own the problem and the budget, and a warm way in.
- **Tech stack and displacement** (`references/tech-stack-and-displacement.md`): See what they run, what's new, what's fading, and where a competitor is installed.
- **Signals and timing** (`references/signals-and-timing.md`): Reach out when something just changed: hiring spikes, leadership moves, news, new tools.
- **Outreach and messaging** (`references/outreach-and-messaging.md`): Research-backed emails, call scripts, LinkedIn notes and briefing notes, each grounded in dated Draup facts.
- **Prospecting and target lists** (`references/prospecting-and-lists.md`): Build, size and qualify target lists from firmographics, tech, hiring and growth.
- **Solution plays: by what you sell** (`references/solution-plays.md`): Find the accounts most ready for what you sell, and check any account's readiness: cloud, data & AI, ERP, security, GenAI, CX, supply chain, HR tech, managed services, engineering, testing.
- **Deal strategy and qualification** (`references/deal-strategy.md`): Win live opportunities: re-engage stalled deals, answer RFPs, build business cases, handle objections and beat a named competitor.
- **Competitive intelligence** (`references/competitive-intelligence.md`): Track what rivals are winning, building and losing, and where you can take share.
- **Outsourcing and services deals** (`references/outsourcing-and-services.md`): For IT services, consulting and staffing sellers: incumbents, share of wallet, GCCs and wedges.
- **Account planning and tiering** (`references/account-planning.md`): Account plans, entry points, risk checks, QBR prep and territory tiering.
- **Expansion and cross-sell** (`references/expansion-and-cross-sell.md`): Grow existing customers: global account maps, whitespace, cross-sell, new budget holders and sponsor coverage.
- **Partners and alliances** (`references/partners-and-alliances.md`): Pick, plan and grow co-sell motions with the partners already embedded in your accounts.
- **Industry and market intelligence** (`references/industry-intelligence.md`): Industry-level numbers, priorities and vendor landscapes for pitches and planning.
- **Sales leadership and RevOps** (`references/sales-leadership-and-revops.md`): Size territories, segment books, plan pipeline and enable reps on new verticals.
- **Content and enablement** (`references/content-and-enablement.md`): Turn Draup data into ABM cluster briefs, thought-leadership data packs and persona email sequences, and explain where a Draup number comes from.
- **Talent cost and location** (`references/talent-cost-and-location.md`): Cost-arbitrage, location and hiring-difficulty cases for services pursuits. Uses the Draup for Talent connector.
- **Playbooks** (`references/playbooks.md`): complete workflows that chain prompts.
- **Data rules** (`references/data-rules.md`).

Library home: https://draup.github.io/draup-sales-prompts/ · Source: https://github.com/Draup/draup-sales-prompts · Support: support@draup.com
