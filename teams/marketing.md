[Home](../README.md) · [Connect Draup](../guides/connect.md) · [Use as a skill](../guides/use-as-a-skill.md) · [All prompts](../README.md#find-prompts-by-team-and-stage) · [Playbooks](../playbooks/README.md) · [Glossary](../guides/glossary.md)

# Prompts for Marketing

**For:** Product marketing, ABM, demand gen, market intelligence.

> Where is the market moving, and who should hear from us?

59 prompts across 6 stages. Prompts marked **Interactive page** build a page in Claude; the rest give a chat answer in any AI.

**First:** [connect Draup for Sales](../guides/connect.md), then run [Tell your AI about you](../prompts/00-start-here/about-me.md) once per chat so every answer is tailored to what you sell.

| Stage | What it's for | Prompts |
|---|---|---|
| [Market research](#market-research) | Size the market and spot what's emerging | 10 |
| [ICP & segmentation](#icp--segmentation) | Define the best-fit customer and tier accounts | 20 |
| [Competitive positioning](#competitive-positioning) | Position against named rivals | 10 |
| [Account-based marketing](#account-based-marketing) | One-to-few and one-to-one programmes | 7 |
| [Campaigns & events](#campaigns--events) | Build the audience and the message | 7 |
| [Content & thought leadership](#content--thought-leadership) | Publish data-backed points of view | 6 |

> **Before you trust a number**
> - Numbers: IT spend is a Draup estimate, often modelled from revenue, so use it for scale, not as a signal. Industry totals are global. Financials are in the company's reporting currency and fiscal year.
> - Freshness: news and hiring update continuously; leadership moves can lag by about three months, and brand-new executives may not appear yet.
> - People: some senior leaders have no function tag, so the prompts widen to C-level titles when needed. Draup can't search people by name.
> - Outsourcing engagements are Draup-derived records of work between a company and its providers, not published contracts.
> - Every drafted email ends with a "Check before sending" line listing any single-source or conflicting facts. Competitor tools are rated Red, Amber or Green by how entrenched they are.
> - Give the website the company actually uses (some parent companies use an unusual domain), and check names, titles and numbers before anything goes to a customer.

## Market research

Size the market and spot what's emerging.

| Prompt | What you get | Format | Time |
|---|---|---|---|
| [Market opportunity scan](../prompts/14-industry-intelligence/market-scan.md) | IT and R&D spend, top outsourced workloads, leading vendors, top hiring accounts, growing tech and trends, ending in where to play. | Interactive page + chat version | 45–70 Draup calls |
| [AI and emerging use-case map](../prompts/14-industry-intelligence/ai-use-case-map.md) | Use cases ranked by hiring and investment momentum, timed as now, next or later, with the leading accounts and the skills behind each. | Interactive page (Claude only) | 45–70 Draup calls |
| [Who wins services work in a vertical](../prompts/14-industry-intelligence/vendor-league.md) | Who really wins outsourcing work in a vertical, after removing agencies and staffing firms, plus top workloads and buyers, where your firm ranks, and who to call first. | Chat answer | 2–4 min |
| [Find where a vertical's teams sit](../prompts/14-industry-intelligence/talent-hubs.md) | The metros where an industry's IT and R&D teams are concentrated, hubs that host both, where to focus, and a named person at the biggest local employer. | Chat answer | 1–2 min |
| [Check if a skill market buys contractors](../prompts/14-industry-intelligence/contract-vs-fulltime.md) | What share of hiring for a skill is contract versus full-time, how much staffing firms drive it, what it means for staff-aug or SI demand, and a named end-employer contact. | Chat answer | 1–2 min |
| [Screen targets for a deal thesis](../prompts/14-industry-intelligence/pe-target-screen.md) | A screened shortlist for an investment or acquisition thesis: how many companies in an industry and region meet your size and growth criteria, the top 5 by growth, and outside-in diligence signals for each (growth, margins, outsourcing footprint, technology, leadership stability, hiring trend). A screen to prioritise diligence, not investment advice. | Chat answer | 4–6 min |
| [Who just picked a vendor](../prompts/04-signals-and-timing/vendor-selection-news.md) | A dated list of companies in your industry that just selected, deployed or replaced a vendor in your category: competitor wins to watch, peer proof, and the implementation partners involved, with a named person at the best account. | Chat answer | 4–6 min |
| [Find who hires hardest in a vertical](../prompts/14-industry-intelligence/hiring-leaders.md) | The real end employers hiring hardest in an industry, ranked on postings per 1,000 staff with recruiters and outliers removed, plus hot spots and a named person to call first. | Chat answer | 2–4 min |
| [Brief reps on a new industry](../prompts/15-sales-leadership-and-revops/vertical-enablement.md) | A rep-ready brief on an industry you're entering: the words to use, what it funds in your function, who buys and how the function is organised at a lead account, where your rivals already sit, the services firms you'll meet and 5 discovery questions. | Chat answer | 4–6 min |
| [Size a skill pool and its employers](../prompts/17-talent-cost-and-location/role-sizing.md) *(Preview: Talent connector)* | How many people hold a role in up to 3 countries, how fast supply is growing, and which companies employ the most, split into prospects and services competitors. | Chat answer | 2–4 min |

## ICP & segmentation

Define the best-fit customer and tier accounts.

| Prompt | What you get | Format | Time |
|---|---|---|---|
| [ICP and lookalike builder](../prompts/06-prospecting-and-lists/icp-lookalike.md) | An ICP drawn from your existing clients, the patterns behind your strongest accounts, and a lookalike list of companies you don't serve yet. | Interactive page + chat version | 75–110 Draup calls |
| [Target account finder (opportunity-led)](../prompts/06-prospecting-and-lists/target-account-finder.md) | A ranked shortlist with a fit score, momentum and the reason each account made the cut, plus the funnel from universe to shortlist. | Interactive page + chat version | about 130 Draup calls |
| [Size a vendor's install base](../prompts/03-tech-stack-and-displacement/vendor-install-base.md) | What a vendor sells and how many companies use each product, so you can size an attach, co-sell or competitive-replacement motion, with a named person at the vendor or a first target to approach. | Chat answer | 1–2 min |
| [Target list: companies running a competitor](../prompts/03-tech-stack-and-displacement/displacement-list.md) | A true count and a ranked list of parent companies in your industry and territory whose stack includes a competitor's products, with usage checked for the top 10 (only High or Medium counted), distributors and inactive names flagged, and a named person at the top account. | Chat answer | 4–6 min |
| [Size your ideal-customer list](../prompts/06-prospecting-and-lists/icp-list.md) | The true count of companies matching every filter, distributors set aside, and the 5 accounts to start with, each with who to call and a dated why-now. | Chat answer | 4–6 min |
| [Who's hiring for a tech or role](../prompts/06-prospecting-and-lists/hiring-led-list.md) | The end employers posting most for a technology or buyer role, cleaned of job boards and staffing firms, with hiring per 1,000 staff, who to call and a dated why-now. | Chat answer | 2–4 min |
| [Sell into your customer's competitors](../prompts/06-prospecting-and-lists/competitor-set.md) | Your customer's real competitors, ranked, with what happened at each in the last 90 days, a reference angle and a named person to call first. | Chat answer | 2–4 min |
| [Find the fastest revenue growers](../prompts/06-prospecting-and-lists/revenue-growth-screen.md) | The fastest-growing companies by revenue in your segment, with M&A-driven jumps set aside, a shortlist growing both revenue and headcount, and who to call first. | Chat answer | 2–4 min |
| [Find the biggest buyers of my service](../prompts/10-outsourcing-and-services/offering-to-buyers.md) | Your offering mapped to Draup workloads you approve, then the 20 companies in your territory that outsource them most, their incumbents, where the provider mix is fragmented, and who to call first. | Chat answer | 4–6 min |

<details>
<summary><b>By solution area (11 prompts)</b></summary>

| Solution area | Prompt | Time |
|---|---|---|
| Cloud migration | [Find accounts ripe for cloud migration](../prompts/07-solution-plays/cloud-targets.md) | 6–10 min |
| Data platforms | [Find accounts ripe for data platforms](../prompts/07-solution-plays/data-targets.md) | 6–10 min |
| ERP modernisation | [Find accounts ripe for ERP modernisation](../prompts/07-solution-plays/erp-targets.md) | 6–10 min |
| Cybersecurity | [Find accounts ripe for cybersecurity](../prompts/07-solution-plays/cyber-targets.md) | 6–10 min |
| Generative AI | [Find accounts ripe for generative AI](../prompts/07-solution-plays/genai-targets.md) | 6–10 min |
| Customer experience | [Find accounts ripe for CX change](../prompts/07-solution-plays/cx-targets.md) | 6–10 min |
| Supply chain | [Find accounts ripe for supply chain tech](../prompts/07-solution-plays/scm-targets.md) | 6–10 min |
| HR tech | [Find accounts ripe for HR tech](../prompts/07-solution-plays/hcm-targets.md) | 6–10 min |
| Application management (AMS) | [Find accounts ripe for AMS deals](../prompts/07-solution-plays/ams-targets.md) | 6–10 min |
| Engineering and R&D services | [Find accounts ripe for ER&D services](../prompts/07-solution-plays/erd-targets.md) | 6–10 min |
| Quality engineering | [Find accounts ripe for QE services](../prompts/07-solution-plays/qe-targets.md) | 6–10 min |

</details>

## Competitive positioning

Position against named rivals.

| Prompt | What you get | Format | Time |
|---|---|---|---|
| [Competitor battlecard](../prompts/09-competitive-intelligence/competitor-battlecard.md) | Side by side on deals, workloads, verticals, delivery locations, hiring and recent wins, then their strengths, weak spots, landmines and win themes. | Interactive page + chat version | 70–140 Draup calls |
| [Quarterly competitor watch for the team](../prompts/09-competitive-intelligence/quarterly-watch.md) | A one-page quarterly report on up to 3 rivals: a side-by-side scorecard including hiring in your space, each one's top moves and leadership changes, three team actions and a named account contact for the biggest threat. | Chat answer | 6–10 min |
| [Is a competitor installed?](../prompts/03-tech-stack-and-displacement/competitor-installed.md) | Whether a named competitor is really installed (High or Medium usage), where it sits, any overlapping product or one the account owns, the priorities that could trigger a switch, and three bullets on how to win. | Chat answer | 2–4 min |
| [What a rival did this quarter](../prompts/09-competitive-intelligence/recent-moves.md) | The few moves a competitor made in the last 90 days that change your deals (customer wins, partnerships, launches, deals and leadership), the accounts to defend or attack, and the named person to call at the top one. | Chat answer | 2–4 min |
| [What a rival is building next](../prompts/09-competitive-intelligence/hiring-signals.md) | What a competitor is likely building or selling next, read from its own job ads (rising workloads, skills and new roles in the last 5 months), with proof postings, a talk track and the named person to brief. | Chat answer | 4–6 min |
| [Rival head-to-head in one industry](../prompts/09-competitive-intelligence/vertical-head-to-head.md) | Two services firms compared in one industry and country by active engagements, shared and exclusive customers and workload mix, with the shared accounts to attack, the workloads where you lead and a named person at the top target. | Chat answer | 2–4 min |
| [How a rival's strategy is shifting](../prompts/09-competitive-intelligence/strategy-shift.md) | How a competitor's stated priorities moved across its last three earnings calls, the acquisitions, leaders and cuts behind each shift, what changes in your deals and who to brief. | Chat answer | 4–6 min |
| [Where a rival makes its money](../prompts/09-competitive-intelligence/revenue-mix.md) | A competitor's revenue by business unit and region with growth, plus what it sells most, read as where it will defend price and where it is exposed, with the dated move and person to act on. | Chat answer | 2–4 min |
| [Accounts where a rival is fading](../prompts/09-competitive-intelligence/fading-installs.md) | Your target accounts rated by how strong a rival's installed products are (Entrenched, Present, Thin or Fading), the successor already in place, and the best 3 takeout targets with a named person at the top one. | Chat answer | 4–6 min |
| [Profile a services firm, rival or partner](../prompts/10-outsourcing-and-services/competitor-profile.md) | A services firm's size, top customers, workloads and delivery hubs in your segment, ending in how to out-position it (rival) or where to team with it (partner), and a named person to act on. | Chat answer | 2–4 min |

## Account-based marketing

One-to-few and one-to-one programmes.

| Prompt | What you get | Format | Time |
|---|---|---|---|
| [ABM cluster brief](../prompts/16-content-and-enablement/abm-cluster.md) | Shared priorities, tech moves, signals and personas across the cluster, three or four messaging themes, content ideas and a hook per account. | Interactive page + chat version | 50–100 Draup calls |
| [Account dossier](../prompts/01-account-research/account-dossier.md) | An interactive dossier: thesis, headline numbers, ranked plays, install base or service footprint, partners and competition, people, priorities and financials. | Interactive page + chat version | 60–130 Draup calls |
| [Account SWOT, outside-in](../prompts/01-account-research/swot.md) | A SWOT of the account built only from dated Draup evidence, ending with where your offer fits and the named person to take it to. | Chat answer | 4–6 min |
| [Who uses [Technology] there](../prompts/02-buyers-and-stakeholders/personas-by-tool.md) | Which roles at the account use a given tool, grouped into three buyer personas with the message for each, and the senior person to target first. | Chat answer | 2–4 min |
| [Signal-led emails for up to 10 accounts](../prompts/04-signals-and-timing/signal-to-email.md) | For one account or up to 10 per pass: the most relevant recent signal (preferring your territory), the priority it supports, a fact check, and a short opener written in your persona's language that ends in one easy ask. | Chat answer | 4–6 min |
| [Benchmark an account against its peers](../prompts/06-prospecting-and-lists/peer-benchmark.md) | How an account compares with its closest peers on growth, hiring in what you sell, your competitors in the stack and recent news, with discovery questions and who to call. | Chat answer | 2–4 min |

<details>
<summary><b>By solution area (1 prompt)</b></summary>

| Solution area | Prompt | Time |
|---|---|---|
| Generative AI | [AI readiness against close peers](../prompts/11-account-planning/ai-readiness.md) | 4–6 min |

</details>

## Campaigns & events

Build the audience and the message.

| Prompt | What you get | Format | Time |
|---|---|---|---|
| [Event and campaign audience list](../prompts/06-prospecting-and-lists/audience-list.md) | Executives by title, function, level and location at target accounts, with why each fits, who is new in role, and a hook per person. | Interactive page (Claude only) | 60–110 Draup calls |
| [Outreach email sequence](../prompts/05-outreach-and-messaging/outreach-email-sequence.md) | Six emails in two threads over 14 days, to the person to start with and a second committee member, every fact traced in a fact ledger. | Interactive page (Claude only) | 30–45 Draup calls |
| [3-email sequence for one industry persona](../prompts/16-content-and-enablement/email-sequence.md) | A ready-to-load 3-email sequence for one persona in one industry, each email built on a priority in the persona's function and a dated move by a real company, plus the first account to load with a named contact. | Chat answer | 2–4 min |
| [Signal-led emails for up to 10 accounts](../prompts/04-signals-and-timing/signal-to-email.md) | For one account or up to 10 per pass: the most relevant recent signal (preferring your territory), the priority it supports, a fact check, and a short opener written in your persona's language that ends in one easy ask. | Chat answer | 4–6 min |
| [Who in my market just [did X]?](../prompts/04-signals-and-timing/news-question-templates.md) | A clean, dated list of the companies in your industry and country that just did one thing you choose (M&A, layoffs, leadership changes, expansion or new centres, funding, or partnerships), with source counts and a named person at the best account. | Chat answer | 4–6 min |
| [Email after a funding or investment](../prompts/05-outreach-and-messaging/funding.md) | A dated, fact-checked read of the account's latest raise or announced investment, where the money is going by function, and a 100-word email plus a LinkedIn note that ties it to one priority. | Chat answer | 2–4 min |
| [Is this inbound lead worth pursuing?](../prompts/06-prospecting-and-lists/inbound-qualification.md) | A fast Pursue now / Pursue / Nurture / Disqualify verdict on an inbound or referred account: your must-haves, urgency tied to what you sell, a bake-off check against your competitors, and a reply plan. | Chat answer | 1–2 min |

## Content & thought leadership

Publish data-backed points of view.

| Prompt | What you get | Format | Time |
|---|---|---|---|
| [Thought leadership data pack](../prompts/16-content-and-enablement/thought-leadership.md) | Headline statistics, trend charts, lines from earnings calls, named examples and a suggested outline for a white paper, blog or webinar. | Interactive page + chat version | 60–90 Draup calls |
| [Weekly industry digest](../prompts/04-signals-and-timing/weekly-industry-digest.md) | The week's top moves across a vertical, from deals and executive changes to M&A, GCCs and funding, with the so-what, as a shareable newsletter. | Interactive page + chat version | 60–80 Draup calls |
| [Monthly tracker for a market theme](../prompts/04-signals-and-timing/market-theme-tracker.md) | A monthly report on one theme across an industry or a set of companies: what is new since last month, who did what and when, what it means for what you sell, and a carry-forward list so next month's run only shows what changed. | Chat answer | 2–4 min |
| [Their leaders' own words on [Topic]](../prompts/01-account-research/proof-points.md) | Up to six verbatim leadership quotes on your topic with speaker and fiscal quarter, who to take them to, or the annual-filing sections to read when there's no call. | Chat answer | 2–4 min |
| [Peers' outsourcing deals for social proof](../prompts/10-outsourcing-and-services/peer-deals.md) | Recent outsourcing engagements at the prospect's peers in the work you sell, ready-to-use proof lines, and who to send them to and why now. | Chat answer | 2–4 min |
| [Explain where a Draup number comes from](../prompts/16-content-and-enablement/how-draup-knows.md) | A plain-English, shareable answer on how Draup builds a number (IT spend, outsourcing activity, talent flow and so on) and how far to trust it, written for the person who asked, with the help-centre link. | Chat answer | 1–2 min |

## Playbooks for you

- [**Take accounts from a rival services firm**](../playbooks/playbook-displacement-campaign.md): Find accounts where a rival services firm is the incumbent, pick the ones where it's weakest, and open with peer proof and a timely, evidence-based message.
- [**Territory and list building: ICP to territories**](../playbooks/playbook-territory-list.md): Turn what your best customers have in common into a sized list, tier it on fit and timing for what you sell, carve it into balanced territories, and send the first touches to the top tier.
- [**Break into a new industry**](../playbooks/playbook-new-industry.md): Learn a new industry fast, brief the team on its language and buyers, build a first account list, and launch outbound with a point of view.
- [**Build a quarter's pipeline for one solution**](../playbooks/playbook-solution-play.md): Go from one solution area (for example cloud migration, data, ERP, security or HR tech) to a scored target list, qualified accounts with a named buyer, the incumbents to work around, and timed first touches that cite each account's own evidence.
- [**Take accounts from a rival software vendor**](../playbooks/playbook-competitive-takeout.md): Pick a rival, understand where it's heading, find the accounts where its product is weakest, and open those accounts with a timely, evidence-based message.
- [**Sales leader plan: market to coverage**](../playbooks/playbook-plan-next-quarter-territory.md): As a sales leader, size the market for what you sell, pick where to add the next rep, tier the accounts, carve balanced territories, set coverage and next quarter's targets, then run the plan week to week.
- [**Launch a co-sell programme with a partner**](../playbooks/playbook-partner-program-launch.md): Choose the right services partner for an industry, check it's heading the right way, build the joint pipeline, plan the first account together and arm the partner's sellers.
- [**Run an ABM campaign for 10–20 accounts**](../playbooks/playbook-abm-campaign.md): Pick 10–20 target accounts, tier them, write each one a personalised opener from its own priorities and signals, multithread the top accounts, nurture the rest and refresh the list every week.

Prefer paper? [Download the Marketing cheat sheet (PDF)](../pdf/teams/marketing.pdf).

---

[Home](../README.md) · [Connect Draup](../guides/connect.md) · [Use as a skill](../guides/use-as-a-skill.md) · [All prompts](../README.md#find-prompts-by-team-and-stage) · [Playbooks](../playbooks/README.md) · [Glossary](../guides/glossary.md)
