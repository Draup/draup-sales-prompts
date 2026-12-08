<p align="center"><img src="assets/banner.svg" alt="Draup Sales Prompt Library: ask Draup the questions that move deals" width="100%"></p>

<p align="center"><a href="https://claude.ai/directory/draup-for-sales"><img src="https://img.shields.io/badge/Claude-Draup%20for%20Sales%20connector-D97757?logo=claude" alt="Claude: Draup for Sales connector"></a> <a href="https://chatgpt.com/plugins/plugin_asdk_app_6ad0b735a0d88191b98c333a6fe40ce7"><img src="https://img.shields.io/badge/ChatGPT-Draup%20for%20Sales%20plugin-10A37F?logo=openai" alt="ChatGPT: Draup for Sales plugin"></a> <a href="https://marketplace.microsoft.com/en-us/product/WA200010751"><img src="https://img.shields.io/badge/Microsoft%20365%20Copilot%20%26%20Teams-Draup%20for%20Sales%20agent-4B53BC" alt="Microsoft 365 Copilot & Teams: Draup for Sales agent"></a> <img src="https://img.shields.io/badge/prompts-171-0b7476" alt="prompts: 171"> <img src="https://img.shields.io/badge/playbooks-17-0b7476" alt="playbooks: 17"> <a href="LICENSE"><img src="https://img.shields.io/badge/license-CC%20BY%204.0-555" alt="license: CC BY 4.0"></a></p>

<p align="center"><b>Ready-to-use prompts for Claude, ChatGPT and Microsoft Copilot that turn Draup's sales intelligence into account briefs, buyer maps, target lists and outreach.</b></p>

<p align="center"><a href="https://draup.github.io/draup-sales-prompts/"><b>Open the interactive library &rarr;</b></a></p>

<p align="center"><a href="https://claude.ai/directory/draup-for-sales"><b>Add to Claude</b></a> · <a href="https://chatgpt.com/plugins/plugin_asdk_app_6ad0b735a0d88191b98c333a6fe40ce7"><b>Add to ChatGPT</b></a> · <a href="https://marketplace.microsoft.com/en-us/product/WA200010751"><b>Add to Teams &amp; Copilot</b></a> · <a href="guides/use-as-a-skill.md">Use as a skill</a> · <a href="guides/connect.md#option-4-any-mcp-client-custom-connector">Other MCP clients</a> · <a href="https://draup.github.io/draup-sales-prompts/">Interactive library</a> · <a href="#download-the-guides">PDF guides</a></p>

## Start in 3 steps

**1. Connect Draup to your AI.** About two minutes. You need a Draup account with Draup for Sales access.

| You use | Do this |
|---|---|
| **Claude** | [Add Draup for Sales from Claude's directory](https://claude.ai/directory/draup-for-sales), click **Connect** and sign in with your Draup account. |
| **ChatGPT** | [Add the Draup for Sales plugin](https://chatgpt.com/plugins/plugin_asdk_app_6ad0b735a0d88191b98c333a6fe40ce7) and sign in with your Draup account. |
| **Microsoft 365 Copilot or Teams** | [Get the Draup for Sales agent](https://marketplace.microsoft.com/en-us/product/WA200010751) from the Microsoft Marketplace (your admin may need to approve it). |
| **Claude Code, Cursor, VS Code or your own agent** | Add Draup as a custom MCP connector: [step-by-step setup](guides/connect.md#option-4-any-mcp-client-custom-connector). |

> **Want your AI to pick the prompt for you?** Add the whole library as a skill. [See below](#use-the-whole-library-as-a-skill).

**2. Tell your assistant about you, once.** Paste [Tell your AI about you](prompts/00-start-here/about-me.md) at the top of a new chat with your role, offering, territory and competitors. In Claude you can save it in a Project so it's always on.

**3. Pick a task and fill in the boxes.** In the [interactive library](https://draup.github.io/draup-sales-prompts/), choose a task, type your details into the form and press **Copy prompt**; it remembers your details for next time. Then paste into your AI. Prefer GitHub? Open any prompt below and replace the `[brackets]`. No prompt fits? Use [Ask Draup anything](prompts/00-start-here/ask-anything.md).

> Every answer opens with a two-line **bottom line** and closes with a **recommended next step** (who to contact, what to do, why now) and the **gaps** worth asking about in discovery.

<details>
<summary><b>How it works</b></summary>

```mermaid
flowchart LR
    A["1. You paste a prompt<br/>and fill in the account"] --> B["2. Claude, ChatGPT or Copilot<br/>plans the research"]
    B --> C["3. Draup for Sales<br/>returns live Draup data"]
    C --> D["4. You get a decision-ready answer:<br/>bottom line, tables,<br/>next step, gaps"]
```

</details>

## What you can do with it

| Job | What you get |
|---|---|
| **Walk into every meeting prepared** | A one-page brief on any account in two minutes: size, money, priorities and recent moves. |
| **Find the right people** | The buying committee, new leaders, and warm paths in through your existing customers. |
| **Reach out at the right moment** | Hiring spikes, new tools, news and leadership changes, with dates so you know how fresh each one is. |
| **Build better target lists** | Lists sized to your ICP, accounts using a competitor, companies hiring for what you sell. |
| **Win services deals** | The incumbent providers, how deep they go, and where the wedge is. |
| **Plan and grow accounts** | Account plans, risk checks, QBR prep and territory tiers backed by data. |
| **Market and partner with data** | Market scans, lookalike lists, ABM clusters, event audiences, partner maps and joint account plans. |

## Find prompts by team and stage

Prompts are grouped the way teams work: four teams, each with its own stages. Every stage starts with an **interactive page** for Claude, followed by quicker chat prompts that work in any AI. The [interactive library](https://draup.github.io/draup-sales-prompts/) has the same view with filters for format, seller type, Draup data and solution area.

### [Sales](teams/sales.md)

*Account executives, business development, pre-sales.* Which accounts, which people, and how do we win?

| Stage | What it's for | Start with | Prompts |
|---|---|---|---|
| [**Territory planning**](teams/sales.md#territory-planning) | Pick and rank the accounts to hunt | [Target account finder (opportunity-led)](prompts/06-prospecting-and-lists/target-account-finder.md) | 36 |
| [**Account research**](teams/sales.md#account-research) | Understand the account before the first touch | [Account dossier](prompts/01-account-research/account-dossier.md), [Earnings call readout](prompts/01-account-research/earnings-call-readout.md), [GCC opportunity finder](prompts/10-outsourcing-and-services/gcc-opportunity-finder.md) | 21 |
| [**Prospecting**](teams/sales.md#prospecting) | Find the trigger, the people and the message | [Sales triggers](prompts/04-signals-and-timing/sales-triggers.md), [Buying committee map](prompts/02-buyers-and-stakeholders/buying-committee-map.md), [Outreach email sequence](prompts/05-outreach-and-messaging/outreach-email-sequence.md) | 32 |
| [**Discovery & meetings**](teams/sales.md#discovery--meetings) | Walk into every first meeting prepared | [Executive meeting brief](prompts/02-buyers-and-stakeholders/executive-meeting-brief.md) | 6 |
| [**Qualify & compete**](teams/sales.md#qualify--compete) | Know the incumbents and the rivals | [Incumbent and competitor map](prompts/09-competitive-intelligence/incumbent-competitor-map.md), [Competitor battlecard](prompts/09-competitive-intelligence/competitor-battlecard.md) | 31 |
| [**Proposal & close**](teams/sales.md#proposal--close) | Build the win plan and the proposal story | [Deal win plan](prompts/08-deal-strategy/win-plan.md) | 14 |

### [Marketing](teams/marketing.md)

*Product marketing, ABM, demand gen, market intelligence.* Where is the market moving, and who should hear from us?

| Stage | What it's for | Start with | Prompts |
|---|---|---|---|
| [**Market research**](teams/marketing.md#market-research) | Size the market and spot what's emerging | [Market opportunity scan](prompts/14-industry-intelligence/market-scan.md), [AI and emerging use-case map](prompts/14-industry-intelligence/ai-use-case-map.md) | 10 |
| [**ICP & segmentation**](teams/marketing.md#icp--segmentation) | Define the best-fit customer and tier accounts | [ICP and lookalike builder](prompts/06-prospecting-and-lists/icp-lookalike.md), [Target account finder (opportunity-led)](prompts/06-prospecting-and-lists/target-account-finder.md) | 20 |
| [**Competitive positioning**](teams/marketing.md#competitive-positioning) | Position against named rivals | [Competitor battlecard](prompts/09-competitive-intelligence/competitor-battlecard.md) | 10 |
| [**Account-based marketing**](teams/marketing.md#account-based-marketing) | One-to-few and one-to-one programmes | [ABM cluster brief](prompts/16-content-and-enablement/abm-cluster.md), [Account dossier](prompts/01-account-research/account-dossier.md) | 7 |
| [**Campaigns & events**](teams/marketing.md#campaigns--events) | Build the audience and the message | [Event and campaign audience list](prompts/06-prospecting-and-lists/audience-list.md), [Outreach email sequence](prompts/05-outreach-and-messaging/outreach-email-sequence.md) | 7 |
| [**Content & thought leadership**](teams/marketing.md#content--thought-leadership) | Publish data-backed points of view | [Thought leadership data pack](prompts/16-content-and-enablement/thought-leadership.md), [Weekly industry digest](prompts/04-signals-and-timing/weekly-industry-digest.md) | 6 |

### [AM & CS](teams/account-management-and-cs.md)

*Client partners, account managers, delivery leads, CSMs.* What changed at my client, and where do we grow or defend?

| Stage | What it's for | Start with | Prompts |
|---|---|---|---|
| [**Onboarding & handover**](teams/account-management-and-cs.md#onboarding--handover) | Get the new account team up to speed | [Account dossier](prompts/01-account-research/account-dossier.md), [Buying committee map](prompts/02-buyers-and-stakeholders/buying-committee-map.md) | 10 |
| [**Account health**](teams/account-management-and-cs.md#account-health) | Watch the client from the outside in | [Sales triggers](prompts/04-signals-and-timing/sales-triggers.md), [Incumbent and competitor map](prompts/09-competitive-intelligence/incumbent-competitor-map.md) | 14 |
| [**QBR / EBR**](teams/account-management-and-cs.md#qbr--ebr) | Bring the client something new each review | [QBR / EBR prep](prompts/11-account-planning/qbr-prep.md), [Earnings call readout](prompts/01-account-research/earnings-call-readout.md), [Executive meeting brief](prompts/02-buyers-and-stakeholders/executive-meeting-brief.md) | 9 |
| [**Renewal & retention**](teams/account-management-and-cs.md#renewal--retention) | Spot churn early and protect revenue | [Renewal risk radar](prompts/11-account-planning/renewal-risk.md), [GCC opportunity finder](prompts/10-outsourcing-and-services/gcc-opportunity-finder.md) | 6 |
| [**Expansion**](teams/account-management-and-cs.md#expansion) | Upsell, cross-sell and grow share of wallet | [Expansion whitespace map](prompts/12-expansion-and-cross-sell/expansion-whitespace.md), [Strategic account plan](prompts/11-account-planning/strategic-plan.md) | 26 |

### [Alliances](teams/alliances-and-partnerships.md)

*Alliance, partner, channel and GSI managers.* Which partners, which accounts, and what's the joint plan?

| Stage | What it's for | Start with | Prompts |
|---|---|---|---|
| [**Partner discovery**](teams/alliances-and-partnerships.md#partner-discovery) | See which partners matter in an account or segment | [Partner ecosystem map](prompts/13-partners-and-alliances/partner-map.md) | 9 |
| [**Partner evaluation**](teams/alliances-and-partnerships.md#partner-evaluation) | Understand one partner in depth | [Partner profile](prompts/13-partners-and-alliances/partner-profile.md) | 4 |
| [**Co-sell targeting**](teams/alliances-and-partnerships.md#co-sell-targeting) | Agree the accounts to go after together | [Co-sell target list](prompts/13-partners-and-alliances/cosell-targets.md) | 2 |
| [**Joint account planning**](teams/alliances-and-partnerships.md#joint-account-planning) | Run the joint plan account by account | [Joint account plan](prompts/13-partners-and-alliances/joint-plan.md) | 3 |

<details>
<summary><b>The 26 interactive pages for Claude</b></summary>

Each one builds a shareable page as a Claude artifact from live Draup data: tabs, charts, a fact ledger and a method-and-gaps note. They need Claude with artifacts turned on. Most also come with a chat version for ChatGPT and Microsoft 365 Copilot.

| Prompt | Team and stage | What you get |
|---|---|---|
| [Target account finder (opportunity-led)](prompts/06-prospecting-and-lists/target-account-finder.md) | Sales › Territory planning; Marketing › ICP & segmentation | A ranked shortlist with a fit score, momentum and the reason each account made the cut, plus the funnel from universe to shortlist. |
| [Account dossier](prompts/01-account-research/account-dossier.md) | Sales › Account research; Marketing › Account-based marketing; AM & CS › Onboarding & handover | An interactive dossier: thesis, headline numbers, ranked plays, install base or service footprint, partners and competition, people, priorities and financials. |
| [Earnings call readout](prompts/01-account-research/earnings-call-readout.md) | Sales › Account research; AM & CS › QBR / EBR | A quarter-by-quarter readout of stated priorities, cost programmes, investment themes and quotable lines, mapped to your offerings. |
| [GCC opportunity finder](prompts/10-outsourcing-and-services/gcc-opportunity-finder.md) | Sales › Account research; AM & CS › Renewal & retention | GCC footprint, captive versus HQ work by function, hiring velocity by location, and the play: build-operate-transfer, augment or defend. |
| [Sales triggers](prompts/04-signals-and-timing/sales-triggers.md) | Sales › Prospecting; AM & CS › Account health | A digest of executive moves, deals, expansions, M&A, hiring shifts and risks across a watchlist, ranked Act now, This week or Watch. |
| [Buying committee map](prompts/02-buyers-and-stakeholders/buying-committee-map.md) | Sales › Prospecting; AM & CS › Onboarding & handover | The buying committee by role, from economic buyer to user, with remit, tenure, recent moves and the angle for each person. |
| [Outreach email sequence](prompts/05-outreach-and-messaging/outreach-email-sequence.md) | Sales › Prospecting; Marketing › Campaigns & events | Six emails in two threads over 14 days, to the person to start with and a second committee member, every fact traced in a fact ledger. |
| [Executive meeting brief](prompts/02-buyers-and-stakeholders/executive-meeting-brief.md) | Sales › Discovery & meetings; AM & CS › QBR / EBR | A bottom line and meeting card with objective, opener, lead plays, the ask and what to avoid, then how the executive operates and talking points. |
| [Incumbent and competitor map](prompts/09-competitive-intelligence/incumbent-competitor-map.md) | Sales › Qualify & compete; AM & CS › Account health | Each provider's share of active engagements, a vendor-by-workload heat grid, a where-to-play chart, and the platforms in use. |
| [Competitor battlecard](prompts/09-competitive-intelligence/competitor-battlecard.md) | Sales › Qualify & compete; Marketing › Competitive positioning | Side by side on deals, workloads, verticals, delivery locations, hiring and recent wins, then their strengths, weak spots, landmines and win themes. |
| [Deal win plan](prompts/08-deal-strategy/win-plan.md) | Sales › Proposal & close | Deal context, incumbents and rivals, the buying committee, win themes tied to stated priorities, proof points, risks and a 30-day action plan. |
| [Market opportunity scan](prompts/14-industry-intelligence/market-scan.md) | Marketing › Market research | IT and R&D spend, top outsourced workloads, leading vendors, top hiring accounts, growing tech and trends, ending in where to play. |
| [AI and emerging use-case map](prompts/14-industry-intelligence/ai-use-case-map.md) | Marketing › Market research | Use cases ranked by hiring and investment momentum, timed as now, next or later, with the leading accounts and the skills behind each. |
| [ICP and lookalike builder](prompts/06-prospecting-and-lists/icp-lookalike.md) | Marketing › ICP & segmentation | An ICP drawn from your existing clients, the patterns behind your strongest accounts, and a lookalike list of companies you don't serve yet. |
| [ABM cluster brief](prompts/16-content-and-enablement/abm-cluster.md) | Marketing › Account-based marketing | Shared priorities, tech moves, signals and personas across the cluster, three or four messaging themes, content ideas and a hook per account. |
| [Event and campaign audience list](prompts/06-prospecting-and-lists/audience-list.md) | Marketing › Campaigns & events | Executives by title, function, level and location at target accounts, with why each fits, who is new in role, and a hook per person. |
| [Thought leadership data pack](prompts/16-content-and-enablement/thought-leadership.md) | Marketing › Content & thought leadership | Headline statistics, trend charts, lines from earnings calls, named examples and a suggested outline for a white paper, blog or webinar. |
| [Weekly industry digest](prompts/04-signals-and-timing/weekly-industry-digest.md) | Marketing › Content & thought leadership | The week's top moves across a vertical, from deals and executive changes to M&A, GCCs and funding, with the so-what, as a shareable newsletter. |
| [QBR / EBR prep](prompts/11-account-planning/qbr-prep.md) | AM & CS › QBR / EBR | A 90-day change summary, the client's stated priorities, peer benchmarks, risks to raise, expansion ideas and an agenda with talking points. |
| [Renewal risk radar](prompts/11-account-planning/renewal-risk.md) | AM & CS › Renewal & retention | A risk rating for each client with its drivers, from sponsor exits and vendor consolidation to GCC insourcing, and a save play for each. |
| [Expansion whitespace map](prompts/12-expansion-and-cross-sell/expansion-whitespace.md) | AM & CS › Expansion | A workload grid of your footprint, competitor footprint and open space, a five-peer comparison, and ranked upsell and cross-sell plays. |
| [Strategic account plan](prompts/11-account-planning/strategic-plan.md) | AM & CS › Expansion | Objectives, relationship map, whitespace targets, risks, competitor position and a quarter-by-quarter action plan. |
| [Partner ecosystem map](prompts/13-partners-and-alliances/partner-map.md) | Alliances › Partner discovery | Partners ranked by engagements in the relevant workloads and tech, where each is strong, and a co-sell or displace call for each. |
| [Partner profile](prompts/13-partners-and-alliances/partner-profile.md) | Alliances › Partner evaluation | The partner's clients by vertical and region, its practices and workloads, its skills and hiring in your technology, its alliances and leaders. |
| [Co-sell target list](prompts/13-partners-and-alliances/cosell-targets.md) | Alliances › Co-sell targeting | The top accounts where the partner is active and your offering fits, with the entry point for each. |
| [Joint account plan](prompts/13-partners-and-alliances/joint-plan.md) | Alliances › Joint account planning | Joint plays, sponsors on both sides, the executives to reach, milestones and owners. |

</details>

<details>
<summary><b>12 good prompts to start with</b></summary>

| Prompt | What you get | Time |
|---|---|---|
| [10-minute pre-call snapshot](prompts/01-account-research/precall-snapshot.md) | Bottom line and who to contact first, then five lobby-length bullets: who they are, what just happened, where hiring in your function is moving, the priority closest to your offer, and one question to ask. | 1–2 min |
| [Account dossier](prompts/01-account-research/account-dossier.md) | An interactive dossier: thesis, headline numbers, ranked plays, install base or service footprint, partners and competition, people, priorities and financials. | 60–130 Draup calls |
| [Buying committee map](prompts/02-buyers-and-stakeholders/buying-committee-map.md) | The buying committee by role, from economic buyer to user, with remit, tenure, recent moves and the angle for each person. | 40–60 Draup calls |
| [Sales triggers](prompts/04-signals-and-timing/sales-triggers.md) | A digest of executive moves, deals, expansions, M&A, hiring shifts and risks across a watchlist, ranked Act now, This week or Watch. | 40–55 Draup calls |
| [Signal-led emails for up to 10 accounts](prompts/04-signals-and-timing/signal-to-email.md) | For one account or up to 10 per pass: the most relevant recent signal (preferring your territory), the priority it supports, a fact check, and a short opener written in your persona's language that ends in one easy ask. | 4–6 min |
| [Size your ideal-customer list](prompts/06-prospecting-and-lists/icp-list.md) | The true count of companies matching every filter, distributors set aside, and the 5 accounts to start with, each with who to call and a dated why-now. | 4–6 min |
| [Renewal risk radar](prompts/11-account-planning/renewal-risk.md) | A risk rating for each client with its drivers, from sponsor exits and vendor consolidation to GCC insourcing, and a save play for each. | 50–300 Draup calls |
| [QBR / EBR prep](prompts/11-account-planning/qbr-prep.md) | A 90-day change summary, the client's stated priorities, peer benchmarks, risks to raise, expansion ideas and an agenda with talking points. | 50–75 Draup calls |
| [Tier my accounts by fit and timing](prompts/11-account-planning/propensity-tiering.md) | Up to 25 accounts scored 0–100 on fit to what you sell (hiring in your workloads, installed competitors) and timing (news, hiring, growth), tiered A, B or C with a spread you can act on, and the driver behind each score. | 4–6 min |
| [Market opportunity scan](prompts/14-industry-intelligence/market-scan.md) | IT and R&D spend, top outsourced workloads, leading vendors, top hiring accounts, growing tech and trends, ending in where to play. | 45–70 Draup calls |
| [Outsourcing footprint and consolidation wedge](prompts/10-outsourcing-and-services/outsourcing-footprint.md) | How much the account outsources, to whom, how concentrated it is, and the workloads where a consolidation pitch for what you sell fits, ending with a named buyer and a dated why-now. | 2–4 min |
| [ABM cluster brief](prompts/16-content-and-enablement/abm-cluster.md) | Shared priorities, tech moves, signals and personas across the cluster, three or four messaging themes, content ideas and a hook per account. | 50–100 Draup calls |

</details>

<details>
<summary><b>Browse by topic folder</b></summary>

| Topic | What it covers | Prompts |
|---|---|---|
| [**Start here**](prompts/00-start-here/README.md) | Tell your AI who you are and what you sell, once. Every other prompt gets sharper. | 3 |
| [**Account research**](prompts/01-account-research/README.md) | Know the account before you call: size, money, priorities, filings and earnings calls. | 12 |
| [**Buyers and stakeholders**](prompts/02-buyers-and-stakeholders/README.md) | Find the people who own the problem and the budget, and a warm way in. | 8 |
| [**Tech stack and displacement**](prompts/03-tech-stack-and-displacement/README.md) | See what they run, what's new, what's fading, and where a competitor is installed. | 7 |
| [**Signals and timing**](prompts/04-signals-and-timing/README.md) | Reach out when something just changed: hiring spikes, leadership moves, news, new tools. | 11 |
| [**Outreach and messaging**](prompts/05-outreach-and-messaging/README.md) | Research-backed emails, call scripts, LinkedIn notes and briefing notes, each grounded in dated Draup facts. | 14 |
| [**Prospecting and target lists**](prompts/06-prospecting-and-lists/README.md) | Build, size and qualify target lists from firmographics, tech, hiring and growth. | 12 |
| [**Solution plays: by what you sell**](prompts/07-solution-plays/README.md) | Find the accounts most ready for what you sell, and check any account's readiness: cloud, data & AI, ERP, security, GenAI, CX, supply chain, HR tech, managed services, engineering, testing. | 22 |
| [**Deal strategy and qualification**](prompts/08-deal-strategy/README.md) | Win live opportunities: re-engage stalled deals, answer RFPs, build business cases, handle objections and beat a named competitor. | 10 |
| [**Competitive intelligence**](prompts/09-competitive-intelligence/README.md) | Track what rivals are winning, building and losing, and where you can take share. | 10 |
| [**Outsourcing and services deals**](prompts/10-outsourcing-and-services/README.md) | For IT services, consulting and staffing sellers: incumbents, share of wallet, GCCs and wedges. | 9 |
| [**Account planning and tiering**](prompts/11-account-planning/README.md) | Account plans, entry points, risk checks, QBR prep and territory tiering. | 11 |
| [**Expansion and cross-sell**](prompts/12-expansion-and-cross-sell/README.md) | Grow existing customers: global account maps, whitespace, cross-sell, new budget holders and sponsor coverage. | 8 |
| [**Partners and alliances**](prompts/13-partners-and-alliances/README.md) | Pick, plan and grow co-sell motions with the partners already embedded in your accounts. | 8 |
| [**Industry and market intelligence**](prompts/14-industry-intelligence/README.md) | Industry-level numbers, priorities and vendor landscapes for pitches and planning. | 8 |
| [**Sales leadership and RevOps**](prompts/15-sales-leadership-and-revops/README.md) | Size territories, segment books, plan pipeline and enable reps on new verticals. | 7 |
| [**Content and enablement**](prompts/16-content-and-enablement/README.md) | Turn Draup data into ABM cluster briefs, thought-leadership data packs and persona email sequences, and explain where a Draup number comes from. | 4 |
| [**Talent cost and location**](prompts/17-talent-cost-and-location/README.md) | Cost-arbitrage, location and hiring-difficulty cases for services pursuits. Uses the Draup for Talent connector. | 7 |

</details>

## Playbooks: complete workflows

Each playbook chains prompts into one end-to-end job. Run the steps in one chat.

| Playbook | Goal | Time |
|---|---|---|
| [**Be ready for a first meeting**](playbooks/playbook-first-meeting.md) | Walk into a first meeting knowing the account, the people in the room and the questions that will earn a second meeting. | About 12 min with quick versions, 25–35 min with detailed |
| [**Take accounts from a rival services firm**](playbooks/playbook-displacement-campaign.md) | Find accounts where a rival services firm is the incumbent, pick the ones where it's weakest, and open with peer proof and a timely, evidence-based message. | About 15 min with quick versions, 45–60 min with detailed |
| [**Monday routine: who to contact this week**](playbooks/playbook-weekly-signals.md) | Spend about half an hour each Monday finding which accounts and industry moves deserve action this week, and send the first touches. | About 15 min each week with quick versions, 30–40 min with detailed |
| [**Account manager: risk, QBR, expansion**](playbooks/playbook-protect-grow-customer.md) | For an existing customer, see what changed, rate the renewal risk, rebuild any lost relationships, walk into the QBR with a point of view, and leave with a named expansion play. | About 15 min with quick versions, 45–60 min with detailed |
| [**Outsourcing pursuit at a captive-centre account**](playbooks/playbook-gcc-services-pursuit.md) | Size an account's outsourcing and captive-centre (GCC) footprint, read its sourcing intent, check the main incumbent, and build a pursuit brief for the executive sponsor. | About 15 min with quick versions, 55–70 min with detailed |
| [**Co-sell an account with the right partner**](playbooks/playbook-partner-cosell.md) | Find where partners are already embedded at a target account, pick the right one to co-sell with, and open jointly. | About 12 min with quick versions, 35–45 min with detailed |
| [**Territory and list building: ICP to territories**](playbooks/playbook-territory-list.md) | Turn what your best customers have in common into a sized list, tier it on fit and timing for what you sell, carve it into balanced territories, and send the first touches to the top tier. | About 15 min with quick versions, 45–60 min with detailed |
| [**Break into a new industry**](playbooks/playbook-new-industry.md) | Learn a new industry fast, brief the team on its language and buyers, build a first account list, and launch outbound with a point of view. | About 15 min with quick versions, 45–60 min with detailed |
| [**Build a quarter's pipeline for one solution**](playbooks/playbook-solution-play.md) | Go from one solution area (for example cloud migration, data, ERP, security or HR tech) to a scored target list, qualified accounts with a named buyer, the incumbents to work around, and timed first touches that cite each account's own evidence. | About 20 min with quick versions, 60–75 min with detailed |
| [**A week of trigger-based outreach**](playbooks/playbook-trigger-outreach-week.md) | Turn one week of real account triggers into timely, multi-channel outreach: every message tied to a dated public fact, routed to the right person, with a call and voicemail behind each email and a clean re-open for stalled deals. | About 20 min of quick runs across the week, 60–90 min with detailed |
| [**Win a deal against a named rival**](playbooks/playbook-win-competitive-deal.md) | When a named rival is in your deal, size how entrenched it is, line up the people and the arguments, arm your champion, and close on a plan the buyer has agreed. | About 15 min with quick versions, 45–60 min with detailed |
| [**Revive a stalled deal or walk away**](playbooks/playbook-rescue-stalled-deal.md) | Decide whether a quiet deal is worth reviving, find a credible reason to re-engage, rebuild the case with the buyer's own numbers and set a realistic new close date. | About 15 min with quick versions, 40–50 min with detailed |
| [**Take accounts from a rival software vendor**](playbooks/playbook-competitive-takeout.md) | Pick a rival, understand where it's heading, find the accounts where its product is weakest, and open those accounts with a timely, evidence-based message. | About 20 min with quick versions, 60–90 min with detailed |
| [**Map a strategic customer, size the expansion**](playbooks/playbook-grow-strategic-account.md) | Map the whole customer, find the functions, units and sites you don't serve yet, secure the relationships that protect the account, and take a sized expansion case to your sponsor. | About 25 min with quick versions, 75–100 min with detailed |
| [**Sales leader plan: market to coverage**](playbooks/playbook-plan-next-quarter-territory.md) | As a sales leader, size the market for what you sell, pick where to add the next rep, tier the accounts, carve balanced territories, set coverage and next quarter's targets, then run the plan week to week. | About 25 min with quick versions, 70–90 min with detailed |
| [**Launch a co-sell programme with a partner**](playbooks/playbook-partner-program-launch.md) | Choose the right services partner for an industry, check it's heading the right way, build the joint pipeline, plan the first account together and arm the partner's sellers. | About 20 min with quick versions, 55–70 min with detailed |
| [**Run an ABM campaign for 10–20 accounts**](playbooks/playbook-abm-campaign.md) | Pick 10–20 target accounts, tier them, write each one a personalised opener from its own priorities and signals, multithread the top accounts, nurture the rest and refresh the list every week. | About 20 min with quick versions, 50–70 min with detailed |

## Use the whole library as a skill

Give your AI all the prompts at once. Then ask in plain words ("prep me for my call with Best For You Organics") and it picks the right prompt, fills it in and follows it.

| You use | Do this |
|---|---|
| **Claude** | Download the [skill zip](dist/draup-sales-prompts-skill.zip), then in Claude go to *Customize → Skills → + → Upload a skill*. |
| **Claude Code** | `/plugin marketplace add Draup/draup-sales-prompts` then `/plugin install draup-sales@draup-sales-prompts` (also connects Draup). |
| **ChatGPT** | Create a Project or custom GPT, upload [the one-file library](dist/draup-sales-prompts-all.md), and paste the [ready-made instructions](guides/use-as-a-skill.md#chatgpt-project-or-custom-gpt). |
| **Any AI that can browse** | Paste: *"Use the Draup Sales Prompt Library at https://draup.github.io/draup-sales-prompts/llms.txt for my request."* |

Step-by-step for each option, plus Claude Projects and Microsoft Copilot: [Use the library as a skill](guides/use-as-a-skill.md).

## Download the guides

Printable PDFs for sharing and offline reading:

| Guide | What's inside |
|---|---|
| [**Quick-start guide**](pdf/draup-sales-prompts-quick-start.pdf) | How to connect, the start-here prompt, the 12 most useful quick prompts, and tips. |
| [**Full prompt catalogue**](pdf/draup-sales-prompts-catalogue.pdf) | Every prompt by team and stage, with inputs, follow-ups and tips. Interactive pages are summarised; copy them online. |
| [**Playbooks**](pdf/draup-sales-prompts-playbooks.pdf) | Step-by-step workflows for common sales jobs. |
| [**Brief for your IT team**](pdf/draup-for-sales-connector-it-brief.pdf) | One page to share when IT blocks external connectors: what the connector can reach, the reviews it has passed and the controls admins keep. Also for [Draup for Talent](https://github.com/Draup/draup-talent-prompts/raw/main/pdf/draup-for-talent-connector-it-brief.pdf). |
| **Team cheat sheets** | Each team's stages with their quick prompts: [Sales](pdf/teams/sales.pdf) · [Marketing](pdf/teams/marketing.pdf) · [AM & CS](pdf/teams/account-management-and-cs.pdf) · [Alliances](pdf/teams/alliances-and-partnerships.pdf) |
| [**Skill for Claude (zip)**](dist/draup-sales-prompts-skill.zip) · [**One-file library**](dist/draup-sales-prompts-all.md) | Use the whole library as a skill in Claude, ChatGPT or any AI. |

## How every prompt is built

There are two formats. **Interactive pages** are long Claude prompts that work through phases, collect every fact into one checked data block with its source, and render a page: tabs, charts, a fact ledger and a method-and-gaps tab. **Chat prompts** give a structured answer in any AI. Both are written to get a decision-ready answer, not a data dump. A chat prompt has four parts:

| Part | What it does |
|---|---|
| **Inputs** | The few things you fill in, each with an example. |
| **Steps** | Exactly which Draup data to pull, in what order, and how to narrow it. |
| **Output** | The tables and sections you get back, with columns, top N and units spelled out. |
| **Rules** | Guardrails that keep answers honest: every number is dated, and missing data says "Not in Draup" instead of a guess. |

164 of 171 prompts were tested live against Draup data on public companies. The other 7 use the Draup for Talent connector and are marked *Preview*.

## The data behind the prompts

<details>
<summary>What Draup data the prompts use</summary>

| Draup data | What's in it |
|---|---|
| **Company profile & financials** | Firmographics, revenue by segment and region, financial statements and forecasts, and the account's own offerings. |
| **IT & R&D spend** | Draup's estimates of IT and R&D spend, for an account or a whole vertical. |
| **Business priorities** | The business priorities an account has stated, and the workloads behind each one. |
| **Signals & news** | Dated events at an account: executive moves, deals, expansions, M&A, risks and news. |
| **Earnings-call transcripts** | What leadership told investors on earnings calls, quarter by quarter. |
| **Hiring, talent & locations** | Job postings, skills in demand, talent flow and key delivery locations. |
| **Tech stack & install base** | The technology products an account runs, and which companies run a given product. |
| **Outsourcing & workloads** | Outsourced workloads and the details of each engagement. |
| **Deal records & providers** | Outsourcing deal records by customer, provider and delivery location. |
| **Executives & moves** | Key executives, their bios and remits, and who moved in or out. |
| **Funding & acquisitions** | Acquisitions, mergers, investments and funding rounds. Not alliance or partner-programme data. |
| **Company universe search** | Search across all companies by vertical, location, size and technology. |
| **Industry ecosystem** | Industry- and country-level views: vertical spend, vendors, trends, top employers, hiring accounts and startups, plus country workforce, cost and risk indicators. |
| **Talent cost & supply** | Base pay by role and city, talent pool size and growth, hiring difficulty, layoffs, employer brand (Draup for Talent connector). |

</details>

How to read each data type: [Data guide](guides/data-guide.md) · Terms explained: [Glossary](guides/glossary.md) · Connection details: [Draup's MCP documentation](https://draup.com/sales/data/model-context-protocol)

## Good to know

- **Your access applies.** Draup for Sales is read-only and shows what your Draup subscription covers.
- **Before you trust a number:**
  - Numbers: IT spend is a Draup estimate, often modelled from revenue, so use it for scale, not as a signal. Industry totals are global. Financials are in the company's reporting currency and fiscal year.
  - Freshness: news and hiring update continuously; leadership moves can lag by about three months, and brand-new executives may not appear yet.
  - People: some senior leaders have no function tag, so the prompts widen to C-level titles when needed. Draup can't search people by name.
  - Outsourcing engagements are Draup-derived records of work between a company and its providers, not published contracts.
  - Every drafted email ends with a "Check before sending" line listing any single-source or conflicting facts. Competitor tools are rated Red, Amber or Green by how entrenched they are.
  - Give the website the company actually uses (some parent companies use an unusual domain), and check names, titles and numbers before anything goes to a customer.
- **Keep customer data private.** Don't paste confidential CRM or customer data into prompts unless your company's AI policy allows it.
- **Tested in Claude.** The prompts were tested in Claude. Chat prompts are written in plain language so they work with the ChatGPT plugin and Microsoft 365 Copilot too; interactive pages need Claude with artifacts turned on.

## Help and contributing

- **Connection or access questions:** see [Connect Draup to your AI](guides/connect.md#troubleshooting) or email support@draup.com.
- **A prompt that could be better, or a new idea:** open an issue, or see [CONTRIBUTING.md](CONTRIBUTING.md) to submit a change.

## License

Prompts and guides: [Creative Commons Attribution 4.0](LICENSE). Code: [MIT](LICENSE-CODE). "Draup" is a trademark of Draup, Inc.; "Claude" is a trademark of Anthropic and "ChatGPT" of OpenAI. These licenses grant no trademark rights.

Free to use, share and adapt, including at work, as long as you credit *"Draup Sales Prompt Library by Draup, Inc."* and link back here. Data returned by Draup for Sales stays governed by your Draup agreement. Details: [NOTICE](NOTICE).

*Version 2.0.0 · updated 2026-12-07*
