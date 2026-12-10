[Home](../README.md) · [Connect Draup](../guides/connect.md) · [Use as a skill](../guides/use-as-a-skill.md) · [All prompts](../README.md#find-prompts-by-team-and-stage) · [Playbooks](../playbooks/README.md) · [Glossary](../guides/glossary.md)

# Prompts for Sales

**For:** Account executives, business development, pre-sales.

> Which accounts, which people, and how do we win?

140 prompts across 6 stages. Prompts marked **Interactive page** build a page in Claude; the rest give a chat answer in any AI.

**First:** [connect Draup for Sales](../guides/connect.md), then run [Tell your AI about you](../prompts/00-start-here/about-me.md) once per chat so every answer is tailored to what you sell.

| Stage | What it's for | Prompts |
|---|---|---|
| [Territory planning](#territory-planning) | Pick and rank the accounts to hunt | 36 |
| [Account research](#account-research) | Understand the account before the first touch | 21 |
| [Prospecting](#prospecting) | Find the trigger, the people and the message | 32 |
| [Discovery & meetings](#discovery--meetings) | Walk into every first meeting prepared | 6 |
| [Qualify & compete](#qualify--compete) | Know the incumbents and the rivals | 31 |
| [Proposal & close](#proposal--close) | Build the win plan and the proposal story | 14 |

> **Before you trust a number**
> - Numbers: IT spend is a Draup estimate, often modelled from revenue, so use it for scale, not as a signal. Industry totals are global. Financials are in the company's reporting currency and fiscal year.
> - Freshness: news and hiring update continuously; leadership moves can lag by about three months, and brand-new executives may not appear yet.
> - People: some senior leaders have no function tag, so the prompts widen to C-level titles when needed. Draup can't search people by name.
> - Outsourcing engagements are Draup-derived records of work between a company and its providers, not published contracts.
> - Every drafted email ends with a "Check before sending" line listing any single-source or conflicting facts. Competitor tools are rated Red, Amber or Green by how entrenched they are.
> - Give the website the company actually uses (some parent companies use an unusual domain), and check names, titles and numbers before anything goes to a customer.

## Territory planning

Pick and rank the accounts to hunt.

| Prompt | What you get | Format | Time |
|---|---|---|---|
| [Target account finder (opportunity-led)](../prompts/06-prospecting-and-lists/target-account-finder.md) | A ranked shortlist with a fit score, momentum and the reason each account made the cut, plus the funnel from universe to shortlist. | Interactive page + chat version | about 130 Draup calls |
| [Size a vendor's install base](../prompts/03-tech-stack-and-displacement/vendor-install-base.md) | What a vendor sells and how many companies use each product, so you can size an attach, co-sell or competitive-replacement motion, with a named person at the vendor or a first target to approach. | Chat answer | 1–2 min |
| [Target list: companies running a competitor](../prompts/03-tech-stack-and-displacement/displacement-list.md) | A true count and a ranked list of parent companies in your industry and territory whose stack includes a competitor's products, with usage checked for the top 10 (only High or Medium counted), distributors and inactive names flagged, and a named person at the top account. | Chat answer | 4–6 min |
| [Size your ideal-customer list](../prompts/06-prospecting-and-lists/icp-list.md) | The true count of companies matching every filter, distributors set aside, and the 5 accounts to start with, each with who to call and a dated why-now. | Chat answer | 4–6 min |
| [Who's hiring for a tech or role](../prompts/06-prospecting-and-lists/hiring-led-list.md) | The end employers posting most for a technology or buyer role, cleaned of job boards and staffing firms, with hiring per 1,000 staff, who to call and a dated why-now. | Chat answer | 2–4 min |
| [Sell into your customer's competitors](../prompts/06-prospecting-and-lists/competitor-set.md) | Your customer's real competitors, ranked, with what happened at each in the last 90 days, a reference angle and a named person to call first. | Chat answer | 2–4 min |
| [Find the fastest revenue growers](../prompts/06-prospecting-and-lists/revenue-growth-screen.md) | The fastest-growing companies by revenue in your segment, with M&A-driven jumps set aside, a shortlist growing both revenue and headcount, and who to call first. | Chat answer | 2–4 min |
| [Spot scale-up and cost-out buyers](../prompts/06-prospecting-and-lists/growth-and-cost-out.md) | Who in a vertical is adding people fast (scale-up buyers) and who is shrinking (cost-out buyers), with merged or closed companies removed and a named person to call first. | Chat answer | 4–6 min |
| [Find startups with real momentum](../prompts/06-prospecting-and-lists/startups.md) | The startups in a vertical that Draup scores for momentum, with what they do, funding, hiring, why they'd buy and a named person to contact first. | Chat answer | 4–6 min |
| [Find the biggest logos in your city](../prompts/06-prospecting-and-lists/territory-logos.md) | The largest employers in a vertical in one metro, by Draup-estimated local headcount, with global capability centres (GCCs) called out and a named person to call first. | Chat answer | 1–2 min |
| [Accounts where a rival is fading](../prompts/09-competitive-intelligence/fading-installs.md) | Your target accounts rated by how strong a rival's installed products are (Entrenched, Present, Thin or Fading), the successor already in place, and the best 3 takeout targets with a named person at the top one. | Chat answer | 4–6 min |
| [A rival's customers you can win](../prompts/10-outsourcing-and-services/competitor-customers.md) | A ranked list of a rival's customers in your industry and country, how entrenched it is at each, and the 3 to attack first, with a named buyer at the best one. | Chat answer | 2–4 min |
| [Find the biggest buyers of my service](../prompts/10-outsourcing-and-services/offering-to-buyers.md) | Your offering mapped to Draup workloads you approve, then the 20 companies in your territory that outsource them most, their incumbents, where the provider mix is fragmented, and who to call first. | Chat answer | 4–6 min |
| [Tier my accounts by fit and timing](../prompts/11-account-planning/propensity-tiering.md) | Up to 25 accounts scored 0–100 on fit to what you sell (hiring in your workloads, installed competitors) and timing (news, hiring, growth), tiered A, B or C with a spread you can act on, and the driver behind each score. | Chat answer | 4–6 min |
| [Carve balanced territories by geography](../prompts/11-account-planning/territories.md) | An industry-and-country account list, counted first, cleaned of holding and private-equity firms, and split into territories by HQ region, then balanced to within 10% on Draup-estimated IT spend, revenue or count. | Chat answer | 4–6 min |
| [Find who hires hardest in a vertical](../prompts/14-industry-intelligence/hiring-leaders.md) | The real end employers hiring hardest in an industry, ranked on postings per 1,000 staff with recruiters and outliers removed, plus hot spots and a named person to call first. | Chat answer | 2–4 min |
| [Which region gets the next rep](../prompts/15-sales-leadership-and-revops/territory-potential.md) | A ranked comparison of 2–5 countries for one industry, or 2–4 industries in one country: how many sizeable accounts each holds, how many are active in the work you sell, where your rivals are really in use, and the revenue at stake, with where to add the next rep and the first account to open. | Chat answer | 6–8 min |
| [Which cities to base reps and events](../prompts/15-sales-leadership-and-revops/metro-heatmap.md) | A ranked map of the metros in one country where an industry's people, big local employers and the employers active in your workloads concentrate, telling you where to base reps, run events, or assign a named-account owner instead. | Chat answer | 4–6 min |
| [Sort my book into coverage tiers](../prompts/15-sales-leadership-and-revops/book-segmentation.md) | Up to 20 accounts sorted into Strategic, Growth, Maintain and Deprioritise on an editable potential-versus-momentum rubric that scores your own workloads and rivals, with the coverage model for each tier and the flags behind every placement. | Chat answer | 4–6 min |
| [Board slides: where we hunt next quarter](../prompts/15-sales-leadership-and-revops/where-to-hunt-slide.md) | Three board-ready slides for one industry — the market in numbers, the 8 accounts to hunt next quarter chosen on fit with what you sell, and what the team needs — with speaker notes and every number dated and sourced. | Chat answer | 4–6 min |
| [Next quarter's target accounts, ranked by triggers](../prompts/15-sales-leadership-and-revops/pipeline-targets.md) | A territory-wide list of accounts ranked by distinct triggers in the last 90 days, activity in the work you sell and rival presence, with one dated why-now each, the person to call at the top account, and the off-list companies acting in your territory. | Chat answer | 8–12 min |
| [Brief reps on a new industry](../prompts/15-sales-leadership-and-revops/vertical-enablement.md) | A rep-ready brief on an industry you're entering: the words to use, what it funds in your function, who buys and how the function is organised at a lead account, where your rivals already sit, the services firms you'll meet and 5 discovery questions. | Chat answer | 4–6 min |
| [Which accounts each rep works this week](../prompts/15-sales-leadership-and-revops/coverage-check.md) | Your pasted accounts and owners checked against real triggers in the window, tied to what you sell, grouped by owner, with the 5 actions for this week, the named person behind the top action, and which reps' books have gone quiet. | Chat answer | 4–6 min |
| [Size a skill pool and its employers](../prompts/17-talent-cost-and-location/role-sizing.md) *(Preview: Talent connector)* | How many people hold a role in up to 3 countries, how fast supply is growing, and which companies employ the most, split into prospects and services competitors. | Chat answer | 2–4 min |
| [Monthly tracker for a market theme](../prompts/04-signals-and-timing/market-theme-tracker.md) | A monthly report on one theme across an industry or a set of companies: what is new since last month, who did what and when, what it means for what you sell, and a carry-forward list so next month's run only shows what changed. | Chat answer | 2–4 min |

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

## Account research

Understand the account before the first touch.

| Prompt | What you get | Format | Time |
|---|---|---|---|
| [Account dossier](../prompts/01-account-research/account-dossier.md) | An interactive dossier: thesis, headline numbers, ranked plays, install base or service footprint, partners and competition, people, priorities and financials. | Interactive page + chat version | 60–130 Draup calls |
| [Earnings call readout](../prompts/01-account-research/earnings-call-readout.md) | A quarter-by-quarter readout of stated priorities, cost programmes, investment themes and quotable lines, mapped to your offerings. | Interactive page + chat version | 25–40 Draup calls |
| [GCC opportunity finder](../prompts/10-outsourcing-and-services/gcc-opportunity-finder.md) | GCC footprint, captive versus HQ work by function, hiring velocity by location, and the play: build-operate-transfer, augment or defend. | Interactive page + chat version | 70–90 Draup calls |
| [Is their budget growing or shrinking?](../prompts/01-account-research/budget-posture.md) | A verdict on whether the account's budget is growing, holding or shrinking, the deal size and pitch that fit, and who to take it to. | Chat answer | 2–4 min |
| [Which priority to anchor your pitch on](../prompts/01-account-research/priorities-by-function.md) | The single priority to lead with, who likely owns it by name, where the account's priorities cluster and the vendors linked to each. | Chat answer | 2–4 min |
| [Which region should own this account](../prompts/01-account-research/buying-center.md) | Which region should own the pursuit, where to hold the first meeting and with whom, backed by revenue by region, top metros and where your function's leaders sit. | Chat answer | 2–4 min |
| [Business units worth targeting first](../prompts/01-account-research/business-units.md) | The two business units to target first, ranked by growth, with the priority behind each and a named leader to approach. | Chat answer | 2–4 min |
| [Openings from their recent acquisitions](../prompts/01-account-research/acquisitions.md) | The top 3 integration openings from the account's acquisitions in the last 3 years, who likely owns each, and an optional read of its strategic investments. | Chat answer | 2–4 min |
| [Private company funding and who signs](../prompts/01-account-research/private-funding.md) | How much a private company has raised, its last round and valuation, whether it is in growth mode, and who signs, by name. | Chat answer | 1–2 min |
| [Account SWOT, outside-in](../prompts/01-account-research/swot.md) | A SWOT of the account built only from dated Draup evidence, ending with where your offer fits and the named person to take it to. | Chat answer | 4–6 min |
| [Leadership map (org-chart view)](../prompts/02-buyers-and-stakeholders/leadership-map.md) | A map of one company's leaders by function and seniority level, with subsidiary leaders set apart, recent arrivals and new-in-role leaders marked, and a named person to start with. A map by function and seniority, not a reporting chart: Draup has no reporting lines. | Chat answer | 4–6 min |
| [What they run in one tech area](../prompts/03-tech-stack-and-displacement/stack-category.md) | What they run in one area, ranked by how central each tool is, with your competitors rated Red, Amber or Green, stale tools set aside and a named person to call. | Chat answer | 2–4 min |
| [IT landscape of one company](../prompts/03-tech-stack-and-displacement/it-landscape.md) | The whole technology estate on one page: up to 5 areas with the lead makers and products in each, usage strength and last-seen dates for the area you sell into, the service providers around it, and where your offering fits. | Chat answer | 4–6 min |
| [Benchmark an account against its peers](../prompts/06-prospecting-and-lists/peer-benchmark.md) | How an account compares with its closest peers on growth, hiring in what you sell, your competitors in the stack and recent news, with discovery questions and who to call. | Chat answer | 2–4 min |
| [Outsourcing footprint and consolidation wedge](../prompts/10-outsourcing-and-services/outsourcing-footprint.md) | How much the account outsources, to whom, how concentrated it is, and the workloads where a consolidation pitch for what you sell fits, ending with a named buyer and a dated why-now. | Chat answer | 2–4 min |
| [Best entry points: expand or new](../prompts/11-account-planning/entry-points.md) | The five best ways in for what you sell, each marked Expand (we already serve it) or New, with dated evidence, incumbents, any installed competitor and the likely owner. | Chat answer | 2–4 min |
| [Where they're building teams](../prompts/11-account-planning/expansion-footprint.md) | The metros where the account is adding people in one function, with capability centres and likely new sites called out, net hiring over a stated window, and who to call. | Chat answer | 2–4 min |
| [Who they lose talent to](../prompts/11-account-planning/talent-competitors.md) | The companies an account loses people to and hires from, with net flow: the employers it competes with for skills, credible benchmark peers, and who to raise it with. | Chat answer | 1–2 min |
| [Map a customer's units, sites and leaders](../prompts/12-expansion-and-cross-sell/account-map.md) | A one-page map of a customer: business units and regions with growth, key sites, the units and brands its leaders sit in and recent acquisitions, marked Ours, Adjacent or Open, with the top white space and who leads it. | Chat answer | 4–6 min |

<details>
<summary><b>By solution area (2 prompts)</b></summary>

| Solution area | Prompt | Time |
|---|---|---|
| Generative AI | [What this account is doing with AI](../prompts/01-account-research/ai-at-account.md) | 4–6 min |
| Generative AI | [AI readiness against close peers](../prompts/11-account-planning/ai-readiness.md) | 4–6 min |

</details>

## Prospecting

Find the trigger, the people and the message.

| Prompt | What you get | Format | Time |
|---|---|---|---|
| [Sales triggers](../prompts/04-signals-and-timing/sales-triggers.md) | A digest of executive moves, deals, expansions, M&A, hiring shifts and risks across a watchlist, ranked Act now, This week or Watch. | Interactive page + chat version | 40–55 Draup calls |
| [Buying committee map](../prompts/02-buyers-and-stakeholders/buying-committee-map.md) | The buying committee by role, from economic buyer to user, with remit, tenure, recent moves and the angle for each person. | Interactive page + chat version | 40–60 Draup calls |
| [Outreach email sequence](../prompts/05-outreach-and-messaging/outreach-email-sequence.md) | Six emails in two threads over 14 days, to the person to start with and a second committee member, every fact traced in a fact ledger. | Interactive page (Claude only) | 30–45 Draup calls |
| [New leaders and warm intro paths](../prompts/02-buyers-and-stakeholders/new-leaders-warm-paths.md) | Leaders who joined or were promoted recently in your area, where they came from, and current leaders who used to work at your customers, so you know who to congratulate and who can introduce you. | Chat answer | 2–4 min |
| [Warm paths among current leaders](../prompts/02-buyers-and-stakeholders/warm-paths-current-leaders.md) | Senior leaders at the account who used to work at your customers, partners or your own company, who on your side to ask for the intro, and why now. | Chat answer | 2–4 min |
| [Who uses [Technology] there](../prompts/02-buyers-and-stakeholders/personas-by-tool.md) | Which roles at the account use a given tool, grouped into three buyer personas with the message for each, and the senior person to target first. | Chat answer | 2–4 min |
| [What tools they adopted this year](../prompts/03-tech-stack-and-displacement/recent-adoptions.md) | The tools first detected at the account in the last 12 months, labelled as competing with, complementing or unrelated to what you sell, with any new competitor product flagged Amber first and a named person to call. | Chat answer | 2–4 min |
| [Signal-led emails for up to 10 accounts](../prompts/04-signals-and-timing/signal-to-email.md) | For one account or up to 10 per pass: the most relevant recent signal (preferring your territory), the priority it supports, a fact check, and a short opener written in your persona's language that ends in one easy ask. | Chat answer | 4–6 min |
| [Are they hiring more than usual?](../prompts/04-signals-and-timing/hiring-spike.md) | A plain-English verdict on whether job postings in the function you sell into are running above or below normal, which workloads drive it, whether it's seasonal, and who to call. | Chat answer | 2–4 min |
| [Are they really investing in X?](../prompts/04-signals-and-timing/investing-in-x.md) | A Yes / Early / No verdict on whether hiring, headcount and stated priorities back up a technology theme, with proof postings, three talking points and a named person to call. | Chat answer | 2–4 min |
| [Which tools their job ads are building](../prompts/04-signals-and-timing/practice-shift.md) | The software tools in the account's job ads, matched against its installed stack and sorted into New, Building, Core and Coasting, so you see where people and budget are moving before it hits the press, with a named person to call. | Chat answer | 2–4 min |
| [Who in my market just [did X]?](../prompts/04-signals-and-timing/news-question-templates.md) | A clean, dated list of the companies in your industry and country that just did one thing you choose (M&A, layoffs, leadership changes, expansion or new centres, funding, or partnerships), with source counts and a named person at the best account. | Chat answer | 4–6 min |
| [Who just picked a vendor](../prompts/04-signals-and-timing/vendor-selection-news.md) | A dated list of companies in your industry that just selected, deployed or replaced a vendor in your category: competitor wins to watch, peer proof, and the implementation partners involved, with a named person at the best account. | Chat answer | 4–6 min |
| [What changed since [Date]](../prompts/04-signals-and-timing/change-log.md) | A dated log of what changed at an account since a date you choose, ranked by impact on your deal, with competitor tools rated and a clear call: reopen, wait or watch for a lost deal; defend, expand or monitor for a customer. | Chat answer | 4–6 min |
| [Email a newly appointed executive](../prompts/05-outreach-and-messaging/new-executive.md) | The newest senior appointments in your area at one account, checked against a second source, the stated priority that fits the new remit, and a 90-word first-90-days email plus a short follow-up. | Chat answer | 2–4 min |
| [Email after a funding or investment](../prompts/05-outreach-and-messaging/funding.md) | A dated, fact-checked read of the account's latest raise or announced investment, where the money is going by function, and a 100-word email plus a LinkedIn note that ties it to one priority. | Chat answer | 2–4 min |
| [Email after an acquisition](../prompts/05-outreach-and-messaging/acquisition.md) | The account's recent deals sorted by type and status and fact-checked, the integration work it has described in its own words, and a 100-word email to a named reader aimed at that integration problem. | Chat answer | 2–4 min |
| [Email during cost cuts or restructuring](../prompts/05-outreach-and-messaging/restructuring.md) | A private read of the account's cost pressure and restructuring news, a sensitivity rating, and a careful 90-word email built on the company's own stated savings goal, with a softer alternative and a named reader. | Chat answer | 2–4 min |
| [Email after a new site or centre](../prompts/05-outreach-and-messaging/new-site.md) | The account's newest centres, leases and expansions, fact-checked and matched against its location footprint and local hiring, plus a 100-word email and a LinkedIn note aimed at what the site is being staffed for. | Chat answer | 4–6 min |
| [Email on a hiring surge](../prompts/05-outreach-and-messaging/hiring-surge.md) | Which function is hiring above its own normal, the workloads and roles driving it, a named reader, and a 100-word email on the capability the surge is building, with no counting of their job ads in the copy. | Chat answer | 2–4 min |
| [Email on a new or rival tool](../prompts/05-outreach-and-messaging/new-technology.md) | Whether a technology or rival product is really in use at the account, how central it is (rated Red, Amber or Green if it's a competitor), where it shows up in public job ads, the priority it links to, and a 100-word email that never reveals stack tracking. | Chat answer | 2–4 min |
| [Cold-call opener, talk track, objections](../prompts/05-outreach-and-messaging/cold-call.md) | A 10-second opener, a 60-second talk track and three objection replies for one named person, each built on a fact-checked public fact or stated priority, plus three discovery questions. | Chat answer | 2–4 min |
| [LinkedIn note and InMail to an executive](../prompts/05-outreach-and-messaging/linkedin-exec.md) | A confirmed profile for one named executive, a 300-character connection note with no pitch, a 110-word InMail tied to a stated priority in their remit, and a short message for after they accept. | Chat answer | 2–4 min |
| [Voicemail script plus follow-up email](../prompts/05-outreach-and-messaging/voicemail.md) | A 25-second voicemail for a named person built on one confirmed public fact, the matching same-day follow-up email, and a shorter second voicemail for day 4. | Chat answer | 1–2 min |
| [Emails to three buyers at one account](../prompts/05-outreach-and-messaging/multithread.md) | A thread map for one account (economic buyer, technical buyer and champion), each named from Draup and tied to a different stated priority, with two fact-checked emails per person and a staggered send plan. | Chat answer | 4–6 min |
| [Re-engage a stalled or ghosted account](../prompts/05-outreach-and-messaging/reengage.md) | A dated, fact-checked list of what changed since your last contact, a reopen-or-wait call, a re-engagement email built on the change, a polite break-up email, and a version for a new person if one appeared. | Chat answer | 2–4 min |
| [Customer alumni now at your targets](../prompts/11-account-planning/follow-champions.md) | Senior people who recently left one of your customers, where they went, and which new employers are on your target list, with any champions you name flagged first. | Chat answer | 2–4 min |
| [Roles the client can't hire: staffing pitch](../prompts/17-talent-cost-and-location/hard-to-hire.md) *(Preview: Talent connector)* | Which of an account's roles are hardest to hire in its key location, with supply, demand and pay, turned into a staffing or managed-services pitch. | Chat answer | 4–6 min |
| [Do layoffs open an outsourcing deal?](../prompts/17-talent-cost-and-location/layoff-pool.md) *(Preview: Talent connector)* | Where and in which roles a company has cut jobs in the last 12 months, read as a possible outsourcing trigger, plus which skills are now more available in the market. | Chat answer | 2–4 min |
| [Employer-brand gaps for an RPO pitch](../prompts/17-talent-cost-and-location/employer-brand.md) *(Preview: Talent connector)* | How a company scores as an employer against its hiring rivals, its three weakest areas from employee reviews, and RPO or employer-branding angles. | Chat answer | 2–4 min |
| [New budget holders outside our footprint](../prompts/12-expansion-and-cross-sell/new-budget-holders.md) | Senior leaders new in role (about 18 months or less) in the functions you don't yet sell to, plus announced leadership changes, each with the priority they likely own, a first-90-days angle and the one to contact first. | Chat answer | 2–4 min |
| [3-email sequence for one industry persona](../prompts/16-content-and-enablement/email-sequence.md) | A ready-to-load 3-email sequence for one persona in one industry, each email built on a priority in the persona's function and a dated move by a real company, plus the first account to load with a named contact. | Chat answer | 2–4 min |

## Discovery & meetings

Walk into every first meeting prepared.

| Prompt | What you get | Format | Time |
|---|---|---|---|
| [Executive meeting brief](../prompts/02-buyers-and-stakeholders/executive-meeting-brief.md) | A bottom line and meeting card with objective, opener, lead plays, the ask and what to avoid, then how the executive operates and talking points. | Interactive page + chat version | 25–40 Draup calls |
| [10-minute pre-call snapshot](../prompts/01-account-research/precall-snapshot.md) | Bottom line and who to contact first, then five lobby-length bullets: who they are, what just happened, where hiring in your function is moving, the priority closest to your offer, and one question to ask. | Chat answer | 1–2 min |
| [Their leaders' own words on [Topic]](../prompts/01-account-research/proof-points.md) | Up to six verbatim leadership quotes on your topic with speaker and fiscal quarter, who to take them to, or the annual-filing sections to read when there's no call. | Chat answer | 2–4 min |
| [Discovery questions built on their data](../prompts/02-buyers-and-stakeholders/discovery-questions.md) | An opening insight and eight discovery questions, each built on a dated fact about the account, with the hypothesis behind it and what a good answer tells you. | Chat answer | 2–4 min |
| [One-page brief before a C-level meeting](../prompts/05-outreach-and-messaging/exec-briefing.md) | A one-page, send-ahead briefing note for a C-level meeting (what you understand they're working on, what you'll bring, a 30-minute agenda and two questions), built only on confirmed facts, with a cover email and a private prep sheet of sensitivities. | Chat answer | 2–4 min |
| [Brief for a C-level pursuit meeting](../prompts/11-account-planning/cxo-pursuit-brief.md) | A one-page pursuit brief for a C-level meeting: the 3 workloads to lead with, the buyers, incumbents, a Go or Not-yet evidence check, what to learn in meeting 1 and a 90-day plan. | Chat answer | 4–6 min |

## Qualify & compete

Know the incumbents and the rivals.

| Prompt | What you get | Format | Time |
|---|---|---|---|
| [Incumbent and competitor map](../prompts/09-competitive-intelligence/incumbent-competitor-map.md) | Each provider's share of active engagements, a vendor-by-workload heat grid, a where-to-play chart, and the platforms in use. | Interactive page + chat version | 50–70 Draup calls |
| [Competitor battlecard](../prompts/09-competitive-intelligence/competitor-battlecard.md) | Side by side on deals, workloads, verticals, delivery locations, hiring and recent wins, then their strengths, weak spots, landmines and win themes. | Interactive page + chat version | 70–140 Draup calls |
| [Pre-fill MEDDPICC from outside-in data](../prompts/02-buyers-and-stakeholders/meddpicc-prefill.md) | A MEDDPICC sheet (the deal-qualification checklist) pre-filled with what Draup can show — metrics, buyer candidates, pain, competition rated Red/Amber/Green — and clear 'must discover' flags for the rest. | Chat answer | 4–6 min |
| [Is a competitor installed?](../prompts/03-tech-stack-and-displacement/competitor-installed.md) | Whether a named competitor is really installed (High or Medium usage), where it sits, any overlapping product or one the account owns, the priorities that could trigger a switch, and three bullets on how to win. | Chat answer | 2–4 min |
| [Fading tools and replacement windows](../prompts/03-tech-stack-and-displacement/fading-stack.md) | The tools that have gone quiet in one area, what seems to be taking their place, and the 3 best-timed replacement windows, each with a dated reason and a named person to call. | Chat answer | 2–4 min |
| [Priorities with no hiring behind them](../prompts/04-signals-and-timing/priorities-vs-hiring.md) | Which stated priorities in your function have hiring behind them and which don't: the gaps where the account may need to buy rather than build, with a named person to call. | Chat answer | 2–4 min |
| [Is this inbound lead worth pursuing?](../prompts/06-prospecting-and-lists/inbound-qualification.md) | A fast Pursue now / Pursue / Nurture / Disqualify verdict on an inbound or referred account: your must-haves, urgency tied to what you sell, a bake-off check against your competitors, and a reply plan. | Chat answer | 1–2 min |
| [RFP research and bid/no-bid call](../prompts/08-deal-strategy/rfp-research.md) | A bid, bid-to-learn or qualify-out call on an RFP, with the likely evaluation priorities, who is already there, the named panel member to reach, three win themes and the questions to submit in the Q&A window. | Chat answer | 6–10 min |
| [Answer objections with their own facts](../prompts/08-deal-strategy/objection-handler.md) | Which objections are real and which are cover, with a short reply and a question back for each, built on dated facts about the account, and the named person to take the answer to. | Chat answer | 4–6 min |
| [What a rival did this quarter](../prompts/09-competitive-intelligence/recent-moves.md) | The few moves a competitor made in the last 90 days that change your deals (customer wins, partnerships, launches, deals and leadership), the accounts to defend or attack, and the named person to call at the top one. | Chat answer | 2–4 min |
| [What a rival is building next](../prompts/09-competitive-intelligence/hiring-signals.md) | What a competitor is likely building or selling next, read from its own job ads (rising workloads, skills and new roles in the last 5 months), with proof postings, a talk track and the named person to brief. | Chat answer | 4–6 min |
| [Where a rival's people are going](../prompts/09-competitive-intelligence/talent-drain.md) | Who a competitor loses people to and hires from, its workforce trend, the clients absorbing its staff (a sign of insourcing or delivery strain) and the named person to talk to at the most exposed client. | Chat answer | 2–4 min |
| [Rival head-to-head in one industry](../prompts/09-competitive-intelligence/vertical-head-to-head.md) | Two services firms compared in one industry and country by active engagements, shared and exclusive customers and workload mix, with the shared accounts to attack, the workloads where you lead and a named person at the top target. | Chat answer | 2–4 min |
| [How a rival's strategy is shifting](../prompts/09-competitive-intelligence/strategy-shift.md) | How a competitor's stated priorities moved across its last three earnings calls, the acquisitions, leaders and cuts behind each shift, what changes in your deals and who to brief. | Chat answer | 4–6 min |
| [Where a rival makes its money](../prompts/09-competitive-intelligence/revenue-mix.md) | A competitor's revenue by business unit and region with growth, plus what it sells most, read as where it will defend price and where it is exposed, with the dated move and person to act on. | Chat answer | 2–4 min |
| [A rival's footprint and your wedge](../prompts/10-outsourcing-and-services/competitor-at-account.md) | How deep a rival services firm is at the account (or, if it's absent, who really is), how it delivers, and the workloads where it's weakest: your wedge, with a named buyer and a dated why-now. | Chat answer | 2–4 min |
| [Profile a services firm, rival or partner](../prompts/10-outsourcing-and-services/competitor-profile.md) | A services firm's size, top customers, workloads and delivery hubs in your segment, ending in how to out-position it (rival) or where to team with it (partner), and a named person to act on. | Chat answer | 2–4 min |
| [How their vendor mix compares with peers](../prompts/10-outsourcing-and-services/vendor-mix-benchmark.md) | Where the account outsources more or less than its industry, which leading industry providers it doesn't use yet, and who to raise it with. | Chat answer | 2–4 min |
| [Quarterly competitor watch for the team](../prompts/09-competitive-intelligence/quarterly-watch.md) | A one-page quarterly report on up to 3 rivals: a side-by-side scorecard including hiring in your space, each one's top moves and leadership changes, three team actions and a named account contact for the biggest threat. | Chat answer | 6–10 min |
| [Is outsourced work coming back in-house?](../prompts/10-outsourcing-and-services/reinsourcing-risk.md) | For each outsourced workload, whether the account is building the same skills in-house — re-insourcing risk, capability gap or cost takeout — plus fast-growing in-house teams outside its outsourced list. | Chat answer | 4–6 min |

<details>
<summary><b>By solution area (11 prompts)</b></summary>

| Solution area | Prompt | Time |
|---|---|---|
| Cloud migration | [Is this account ready for cloud migration?](../prompts/07-solution-plays/cloud-readiness.md) | 4–6 min |
| Data platforms | [Is this account ready for data platforms?](../prompts/07-solution-plays/data-readiness.md) | 4–6 min |
| ERP modernisation | [Is this account ready for ERP modernisation?](../prompts/07-solution-plays/erp-readiness.md) | 4–6 min |
| Cybersecurity | [Is this account ready for security investment?](../prompts/07-solution-plays/cyber-readiness.md) | 4–6 min |
| Generative AI | [Is this account ready for generative AI?](../prompts/07-solution-plays/genai-readiness.md) | 4–6 min |
| Customer experience | [Is this account ready for CX change?](../prompts/07-solution-plays/cx-readiness.md) | 4–6 min |
| Supply chain | [Is this account ready for supply-chain tech?](../prompts/07-solution-plays/scm-readiness.md) | 4–6 min |
| HR tech | [Is this account ready for HR tech?](../prompts/07-solution-plays/hcm-readiness.md) | 4–6 min |
| Application management (AMS) | [Is this account ready for AMS consolidation?](../prompts/07-solution-plays/ams-readiness.md) | 4–6 min |
| Engineering and R&D services | [Is this account ready for ER&D services?](../prompts/07-solution-plays/erd-readiness.md) | 4–6 min |
| Quality engineering | [Is this account ready for QE services?](../prompts/07-solution-plays/qe-readiness.md) | 4–6 min |

</details>

## Proposal & close

Build the win plan and the proposal story.

| Prompt | What you get | Format | Time |
|---|---|---|---|
| [Deal win plan](../prompts/08-deal-strategy/win-plan.md) | Deal context, incumbents and rivals, the buying committee, win themes tied to stated priorities, proof points, risks and a 30-day action plan. | Interactive page + chat version | 70–120 Draup calls |
| [Re-open a stalled deal](../prompts/08-deal-strategy/stalled-reentry.md) | A reopen, wait or walk-away verdict on a stalled deal, tested against why it stalled, with the named person to call, the dated change that justifies it and a 90-word re-entry email. | Chat answer | 4–6 min |
| [Business-case inputs from their numbers](../prompts/08-deal-strategy/business-case-inputs.md) | The size of the prize as a range, built on the account's own revenue, margin, spend, outsourcing and hiring, with every number labelled, a worked example you can edit and the named owner to validate it with. | Chat answer | 4–6 min |
| [Pick a realistic signature window](../prompts/08-deal-strategy/budget-timing.md) | Whether your close date fits the buyer's fiscal calendar and budget posture, the events that move money in the next two quarters, the best 4–8 week signature window and the named person to confirm it with. | Chat answer | 2–4 min |
| [Prepare for their procurement team](../prompts/08-deal-strategy/procurement-landscape.md) | The procurement stance to expect (consolidate, cost-down, re-bid or strategic), who already supplies the work in scope and how concentrated they are, the pressure procurement is under and the named procurement lead to reach. | Chat answer | 4–6 min |
| [Arm your champion to sell internally](../prompts/08-deal-strategy/champion-pack.md) | A forwardable brief your champion can use to sell the deal inside: why now in their company's words, cost of waiting, answers for the CFO, CIO and procurement, a 150-word internal email, and who to route it to. | Chat answer | 4–6 min |
| [Reality-check a forecasted deal](../prompts/08-deal-strategy/forecast-check.md) | An outside-in score of a forecasted deal on pain, money, timing, people and competition, a recommended forecast category, the questions to ask the rep and the named buyer to verify with. | Chat answer | 4–6 min |
| [Mutual action plan on their calendar](../prompts/08-deal-strategy/mutual-action-plan.md) | A mutual action plan built backwards from your close date that respects the buyer's fiscal calendar, names buyer owners at each step, flags events that could move dates and says who to send the draft to. | Chat answer | 4–6 min |
| [Peers' outsourcing deals for social proof](../prompts/10-outsourcing-and-services/peer-deals.md) | Recent outsourcing engagements at the prospect's peers in the work you sell, ready-to-use proof lines, and who to send them to and why now. | Chat answer | 2–4 min |
| [Compare countries for a delivery centre](../prompts/14-industry-intelligence/country-compare.md) | A side-by-side country comparison on labour force, unemployment, cost of living, inflation, tax and stability, with takeaways, client questions and, if you name the client, who to talk to. | Chat answer | 1–2 min |
| [Explain where a Draup number comes from](../prompts/16-content-and-enablement/how-draup-knows.md) | A plain-English, shareable answer on how Draup builds a number (IT spend, outsourcing activity, talent flow and so on) and how far to trust it, written for the person who asked, with the help-centre link. | Chat answer | 1–2 min |
| [Offshore saving case from market pay](../prompts/17-talent-cost-and-location/offshoring-cost-case.md) *(Preview: Talent connector)* | A per-FTE and team-level base-pay gap for moving a role offshore, with the talent supply and hiring difficulty to show the team can be staffed. | Chat answer | 4–6 min |
| [Best city for a delivery team](../prompts/17-talent-cost-and-location/delivery-location.md) *(Preview: Talent connector)* | A ranked shortlist of metros in one country for a delivery team, scored on talent supply, cost, hiring difficulty and location risk with editable weights, plus the client's existing footprint. | Chat answer | 4–6 min |
| [Is our rate defensible against market pay?](../prompts/17-talent-cost-and-location/pay-benchmark.md) *(Preview: Talent connector)* | Market pay for a role by employer, including named competitors, the markup a proposed or quoted rate implies, and the rate you'd need at your target markup. | Chat answer | 2–4 min |

## Playbooks for you

- [**Be ready for a first meeting**](../playbooks/playbook-first-meeting.md): Walk into a first meeting knowing the account, the people in the room and the questions that will earn a second meeting.
- [**Take accounts from a rival services firm**](../playbooks/playbook-displacement-campaign.md): Find accounts where a rival services firm is the incumbent, pick the ones where it's weakest, and open with peer proof and a timely, evidence-based message.
- [**Monday routine: who to contact this week**](../playbooks/playbook-weekly-signals.md): Spend about half an hour each Monday finding which accounts and industry moves deserve action this week, and send the first touches.
- [**Account manager: risk, QBR, expansion**](../playbooks/playbook-protect-grow-customer.md): For an existing customer, see what changed, rate the renewal risk, rebuild any lost relationships, walk into the QBR with a point of view, and leave with a named expansion play.
- [**Outsourcing pursuit at a captive-centre account**](../playbooks/playbook-gcc-services-pursuit.md): Size an account's outsourcing and captive-centre (GCC) footprint, read its sourcing intent, check the main incumbent, and build a pursuit brief for the executive sponsor.
- [**Co-sell an account with the right partner**](../playbooks/playbook-partner-cosell.md): Find where partners are already embedded at a target account, pick the right one to co-sell with, and open jointly.
- [**Territory and list building: ICP to territories**](../playbooks/playbook-territory-list.md): Turn what your best customers have in common into a sized list, tier it on fit and timing for what you sell, carve it into balanced territories, and send the first touches to the top tier.
- [**Break into a new industry**](../playbooks/playbook-new-industry.md): Learn a new industry fast, brief the team on its language and buyers, build a first account list, and launch outbound with a point of view.
- [**Build a quarter's pipeline for one solution**](../playbooks/playbook-solution-play.md): Go from one solution area (for example cloud migration, data, ERP, security or HR tech) to a scored target list, qualified accounts with a named buyer, the incumbents to work around, and timed first touches that cite each account's own evidence.
- [**A week of trigger-based outreach**](../playbooks/playbook-trigger-outreach-week.md): Turn one week of real account triggers into timely, multi-channel outreach: every message tied to a dated public fact, routed to the right person, with a call and voicemail behind each email and a clean re-open for stalled deals.
- [**Win a deal against a named rival**](../playbooks/playbook-win-competitive-deal.md): When a named rival is in your deal, size how entrenched it is, line up the people and the arguments, arm your champion, and close on a plan the buyer has agreed.
- [**Revive a stalled deal or walk away**](../playbooks/playbook-rescue-stalled-deal.md): Decide whether a quiet deal is worth reviving, find a credible reason to re-engage, rebuild the case with the buyer's own numbers and set a realistic new close date.
- [**Take accounts from a rival software vendor**](../playbooks/playbook-competitive-takeout.md): Pick a rival, understand where it's heading, find the accounts where its product is weakest, and open those accounts with a timely, evidence-based message.
- [**Map a strategic customer, size the expansion**](../playbooks/playbook-grow-strategic-account.md): Map the whole customer, find the functions, units and sites you don't serve yet, secure the relationships that protect the account, and take a sized expansion case to your sponsor.
- [**Sales leader plan: market to coverage**](../playbooks/playbook-plan-next-quarter-territory.md): As a sales leader, size the market for what you sell, pick where to add the next rep, tier the accounts, carve balanced territories, set coverage and next quarter's targets, then run the plan week to week.
- [**Launch a co-sell programme with a partner**](../playbooks/playbook-partner-program-launch.md): Choose the right services partner for an industry, check it's heading the right way, build the joint pipeline, plan the first account together and arm the partner's sellers.
- [**Run an ABM campaign for 10–20 accounts**](../playbooks/playbook-abm-campaign.md): Pick 10–20 target accounts, tier them, write each one a personalised opener from its own priorities and signals, multithread the top accounts, nurture the rest and refresh the list every week.

Prefer paper? [Download the Sales cheat sheet (PDF)](../pdf/teams/sales.pdf).

---

[Home](../README.md) · [Connect Draup](../guides/connect.md) · [Use as a skill](../guides/use-as-a-skill.md) · [All prompts](../README.md#find-prompts-by-team-and-stage) · [Playbooks](../playbooks/README.md) · [Glossary](../guides/glossary.md)
