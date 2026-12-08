[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-team-and-stage) · [Playbooks](../../playbooks/README.md) · [Glossary](../../guides/glossary.md)

# Target account finder (opportunity-led)

> **A ranked shortlist with a fit score, momentum and the reason each account made the cut, plus the funnel from universe to shortlist.**

| Use it when | Team and stage | Format | Seller type | Time | Draup data |
|---|---|---|---|---|---|
| Which accounts in my market should we go after first? Territory time goes to the accounts most likely to buy, with a reason behind every rank that a manager can check. | Sales › Territory planning, Marketing › ICP & segmentation | Interactive page + chat version | Everyone | about 130 Draup calls | Business priorities, Signals & news, Hiring, talent & locations, Tech stack & install base, Deal records & providers, Executives & moves, Company universe search |

**What it produces:** an interactive page that answers "which accounts in my market are most likely to buy what I sell, and why now". You name the opportunities you sell (an ERP or CRM implementation, cybersecurity, AI, data platform, legacy modernization, software testing or anything else). The prompt turns each one into a Draup evidence pack, screens your market, pulls the best accounts across priorities, tech stack, outsourcing, hiring and signals, ranks every account for every opportunity, and names the person to approach.

**Where it sits:** Sales uses it in territory planning and Marketing in ICP and segmentation work, at the very start of the workflow, before any single account is researched. It pairs with the [**ICP and lookalike builder**](../../prompts/06-prospecting-and-lists/icp-lookalike.md) and the [**Market opportunity scan**](../../prompts/14-industry-intelligence/market-scan.md) on the marketing side. Take the accounts it ranks highest into an [**Account dossier**](../../prompts/01-account-research/account-dossier.md), [**Sales triggers**](../../prompts/04-signals-and-timing/sales-triggers.md) or a [**Buying committee map**](../../prompts/02-buyers-and-stakeholders/buying-committee-map.md).

**Built for your kind of seller:**
- **Services sellers** (for example an IT services firm): see their own deal footprint and the incumbent providers at each account.
- **Product sellers** (for example a data platform vendor): see their usage against the main rival product at each account, read as expand, win back or greenfield.

**What you need:** Claude (Opus or Sonnet) with artifacts turned on, and the Draup for Sales connector added and signed in. No web search is needed.

**How to use it:**
1. Copy the prompt below into a new Claude chat.
2. Fill in the INPUTS (edit these) block. OPPORTUNITIES is the core input: 1 to 3 things you sell, in your own words. RUN DATE can be left blank: Claude uses today's date.
3. Send it. A run with two opportunities makes about 10 Draup calls for the market and about 10 per shortlisted account, so a 12-account run is about 130 calls.

**Works in:** Claude only for the full prompt: it builds an interactive page as a Claude artifact, so turn artifacts on. For ChatGPT or Microsoft 365 Copilot, use the chat version below. The quick version works in any AI. [Jump to the chat version](#chat-version-for-chatgpt-and-microsoft-365-copilot).

## 1. Fill in

Edit these lines in the prompt's INPUTS block. Lines marked (optional) can be left blank; Claude works them out from Draup.

| Input | What to enter |
|---|---|
| `SELLER (your company)` | Your company name |
| `SELLER TYPE (optional)` | Services / Product. Blank = worked out from Draup. |
| `COMPETITOR PRODUCT (optional, product sellers)` | The rival you displace most, e.g. Tessaline Data Cloud. Blank = picked from Draup. |
| `OPPORTUNITIES` | 1 to 3 things you sell, in your words. Ready-made packs: ERP implementation, CRM implementation, Cybersecurity, AI, Data platform modernization, Legacy modernization, Software testing. Anything else gets a pack built for it. |
| `MARKET` | Your words, e.g. "US banks", "US healthcare and life sciences", "UK retail" |
| `SIZE` | e.g. revenue $5B+ |
| `EXCLUDE (optional)` | Companies or sub-verticals to leave out, e.g. existing customers |
| `SHORTLIST SIZE (optional)` | Accounts to pull deep. Blank = 12. |
| `RUN DATE (optional)` | Blank = today's date |

The chat version also asks for:

| Placeholder | What to enter |
|---|---|
| `[Industry]` | Retail (default: all industries) |
| `[Minimum employees]` | 5,000 (default) |

## 2. Copy the prompt (Claude)

Copy it with the button in the box's top-right corner, fill in the INPUTS block, and paste into a new Claude chat with artifacts on and Draup for Sales connected.

```text
You are a go-to-market analyst building an opportunity-led target account list. Use Draup data only, through the Draup for Sales MCP connector. Work through every phase in order, then render ONE self-contained HTML page (an artifact where your environment supports one) that follows the output spec and design system.

INPUTS (edit these)
- SELLER (your company): [Your company name]
- SELLER TYPE (optional): [Services / Product. Blank = decided in Phase 0.]
- COMPETITOR PRODUCT (optional, product sellers): [The rival you displace most, e.g. Tessaline Data Cloud. Blank = picked in Phase 1.]
- OPPORTUNITIES: [1 to 3 things you sell, in your words. Ready-made packs: ERP implementation, CRM implementation, Cybersecurity, AI, Data platform modernization, Legacy modernization, Software testing. Anything else gets a pack built in Phase 1.]
- MARKET: [Your words, e.g. "US banks", "US healthcare and life sciences", "UK retail"]
- SIZE: [e.g. revenue $5B+]
- EXCLUDE (optional): [Companies or sub-verticals to leave out, e.g. existing customers]
- SHORTLIST SIZE (optional): [Accounts to pull deep. Blank = 12.]
- RUN DATE (optional): [Blank = today's date]

RUN DATE AND TOOL NAMES: if RUN DATE is blank or still shows the placeholder, use today's date. This prompt names Draup for Sales connector tools as they are listed at the time of writing. Connector versions can name a tool a little differently (with or without a _v3 ending, or with the words in another order, e.g. deals_get_landing_data and get_deals_landing_data). If a named tool is not in your connector, use the tool whose name and description return the same data, and add one line to the page's method notes (or its gaps list, if the page has no method notes) saying which tool you used instead. If no tool returns that data, say so on the page and carry on. Some Draup tools always read up to today whatever dates you pass (hiring timelines, tech stack trends): if RUN DATE is in the past, say so on the page.

=== PHASE 0: RESOLVE THE SELLER ===
1. get_account_id for SELLER. Services sellers: note every name the seller trades under in Draup deal records (check with get_deals_service_provider_v3, response_data {"service_providers": {"OR": [<candidate names>]}}, and keep names that return records).
2. SELLER TYPE if blank: 1,000 or more deal records under the seller's names = SERVICES, otherwise PRODUCT. Say on the page how it was decided.
3. Product sellers: find Draup's exact developer name for the seller and for the competitor (Phase 1 rule on vendor names).

=== PHASE 1: ONE EVIDENCE PACK PER OPPORTUNITY ===
A pack has these fields:
- deal_filter: response_data for get_deals_customer_v3 (exact Draup workload names, or keywords when Draup has no workload, as for SAP and Salesforce).
- hiring_filter: response_data for talent_demand_top_companies_v3. Use workloads or job_titles. Never use a tool or product name as a keyword: it counts every job that mentions the tool (sales jobs that say they "use" a CRM), not jobs that build on it. Keywords are fine only for skills that only builders have (mainframe, COBOL).
- priority_workloads: exact Draup workload names for get_priorities_top_workloads_v3 and get_account_priorities_v3.
- priority_terms: words that make a priority name clearly about this opportunity (whole words only).
- tech_call: response_data for get_account_tech_stack_products_v3 (developer names exactly as Draup writes them, workloads, or categories).
- tech_products: the specific products that show need, matched on product name (whole words). Product counts on a broad call saturate at large accounts (every bank runs 200+ security products, every pharma company runs the same CRM), so the pack names the products that separate accounts.
- signal_words: whole-word terms checked against signal title and highlights.
- exec_filter: filters for accounts_executives_key_executives_v3 (workloads, or business_functions ["IT"] when no workload holds the buyers).
- buyer_titles: title words that mark the buyer.

VENDOR NAMES (applies to every pack and to the seller): tech filters match Draup's developer string word by word, so a near miss returns nothing and looks like absence. Draup writes "Salesforce.com" (also Tableau and MuleSoft; Tableau Cloud and Bridge are "Tableau Software"), "SAP SE", "Oracle Corporation", "IBM", "Microsoft", "Snowflake Inc.", "Databricks", "Veeva Systems". For any other vendor, run the tech call unfiltered on one large account in the market, read the developer_company values, and use that exact string. If a vendor filter returns zero rows at a large account, treat it as a name problem and check before reporting absence.

READY-MADE PACKS

ERP implementation (built around SAP, the most common ERP in Draup's data)
- deal_filter {"keywords": {"OR": ["SAP"]}} (drop non-IT providers from any provider list). hiring_filter job_titles ["SAP Consultant", "SAP Developer", "SAP ABAP Developer", "SAP Basis Administrator", "SAP Architect", "SAP Functional Consultant"].
- priority_workloads ["Enterprise Resource Planning", "Finance & Accounting", "Application Development & Maintenance"]; priority_terms SAP, S/4HANA, ERP, "finance transformation", "core systems".
- tech_call developer "SAP SE"; tech_products: ECC-era (SAP ERP, SAP R/3, SAP Business Suite) at High or Medium with S/4HANA absent or Low = migration not started (strongest need); both High = migration in flight.
- signal_words SAP, "S/4HANA", ERP, RISE. exec_filter business_functions ["IT"]; buyer_titles CIO, ERP, SAP, "Enterprise Applications", Finance Transformation.

CRM implementation (built around Salesforce, the most common CRM in Draup's data)
- deal_filter {"keywords": {"OR": ["Salesforce"]}}. hiring_filter job_titles ["Salesforce Developer", "Salesforce Architect", "Salesforce Administrator", "Salesforce Engineer", "Salesforce Consultant"].
- priority_workloads ["Customer Service & Support", "Customer Success", "Sales Enablement & Support", "Digital Marketing"]; priority_terms CRM, "customer engagement", "patient engagement", omnichannel, "customer experience", "member experience", Salesforce, Agentforce.
- tech_call developers "Salesforce.com", "Tableau Software", "Veeva Systems", "Microsoft" (categories Sales Software, Customer Service Software, Marketing Software, Life Sciences Software). Every large company runs Salesforce CRM, so score on: industry clouds and Agentforce products in use (Agentforce Health, Life Sciences Cloud, Financial Services Cloud, Agentforce Service or Sales, Data 360) at High or Medium; a rival CRM at High or Medium (Dynamics 365 Sales or Customer Service, Veeva CRM): consolidation or migration.
- signal_words Salesforce, CRM, Agentforce, "customer engagement". exec_filter business_functions ["IT"] (Customer Service workloads return contact-centre managers); buyer_titles CRM, Salesforce, Customer, Commercial, Digital, CIO, CTO, "Enterprise Applications", "Member Experience".

Cybersecurity
- deal_filter workloads ["Cybersecurity", "IT Risk Management"]. hiring_filter workloads ["Cybersecurity"].
- priority_workloads ["Cybersecurity", "IT Risk Management"]; priority_terms cyber, cybersecurity, "information security", "zero trust", identity, ransomware, "threat detection", "security operations".
- tech_call workloads ["Cybersecurity"] (page past 200). Score only products at High or Medium with last evidence in the last 12 months, and count distinct developers among them (sprawl, consolidation need). Raw product counts do not separate large accounts.
- signal_words cyber, cybersecurity, "data breach", ransomware, hacked, hackers, "data leak", cyberattack, "security incident". Not breach alone (matches "AML breach"), security (matches securities) or fraud. exec_filter workloads ["Cybersecurity"]; buyer_titles CISO, "Chief Information Security", "Information Security", Cyber, "Security Operations".

AI
- deal_filter and hiring_filter workloads ["Artificial Intelligence & Data Science"].
- priority_workloads ["Artificial Intelligence & Data Science"]; priority_terms AI, "artificial intelligence", generative, GenAI, agentic, "machine learning".
- tech_call workloads ["Artificial Intelligence & Data Science"]; score products at High or Medium in the last 12 months, and name generative AI platforms in use (Bedrock, Azure OpenAI, Vertex AI, OpenAI, Anthropic).
- signal_words AI, "artificial intelligence", GenAI, generative, agentic, "machine learning", LLM. exec_filter workloads ["Artificial Intelligence & Data Science"]; buyer_titles AI, "Artificial Intelligence", Data, Analytics, "Machine Learning".

Data platform modernization
- deal_filter workloads ["Data Engineering", "Business Intelligence & Analytics"]. hiring_filter workloads ["Data Engineering"].
- priority_workloads ["Data Engineering", "Business Intelligence & Analytics", "Cloud Computing"]; priority_terms data, analytics, "data platform", "first-party data", personalization.
- tech_call developers "Snowflake Inc.", "Databricks", "Teradata", "Cloudera", "Informatica", "Oracle Corporation", "Microsoft", "Google", "Amazon". tech_products (migration targets): Teradata, Cloudera, Hortonworks, Hadoop, Netezza, Exadata, Greenplum, Informatica PowerCenter, SQL Server 2016 and earlier, at High or Medium. Current SQL Server versions are not legacy.
- signal_words "data platform", "data cloud", Snowflake, Databricks, "data strategy", "cloud migration". exec_filter workloads ["Data Engineering", "Business Intelligence & Analytics"]; buyer_titles Data, Analytics, "Chief Data", CIO, Platform.

Legacy modernization
- deal_filter workloads ["Legacy Modernization"]. hiring_filter keywords ["mainframe", "COBOL"] (builder-only skills).
- priority_workloads ["Legacy Modernization", "Application Development & Maintenance", "Cloud Computing"]; priority_terms modernization, modernize, legacy, mainframe, "core banking", "core systems", "technical debt", migration.
- tech_call developer "IBM"; tech_products z/OS, CICS, IMS, Db2, COBOL, PL/I, JCL, AS/400, iSeries, IBM i, RPG.
- signal_words mainframe, modernization, legacy, "core banking", "core system", COBOL. exec_filter workloads ["Application Development & Maintenance", "Legacy Modernization"]; buyer_titles CIO, CTO, "Chief Information", "Chief Technology", Modernization, Mainframe, Core, Platform, Architecture.

Software testing
- deal_filter and hiring_filter workloads ["Software Testing"].
- priority_workloads ["Software Testing", "DevOps"]; priority_terms testing, "test automation", "quality engineering", release.
- tech_call workloads ["Software Testing"]; tech_products legacy test tools (Micro Focus UFT, QTP, LoadRunner) at High or Medium, and overlapping tools from different developers.
- signal_words outage, glitch, "app launch", "system failure". exec_filter workloads ["Software Testing"]; buyer_titles Quality, QA, Testing, "Digital Delivery", CIO.

ANY OTHER OPPORTUNITY: build the pack the same way and mark it "built for this run". Pick workload names from ecosystem_get_vertical_outsourcing_workloads; find developer names as in VENDOR NAMES; test the hiring_filter once and drop any filter whose top companies are clearly unrelated.

PRODUCT SELLERS: the seller's own product and the competitor form a platform pack: one tech call per account with both developer names. Position = Draup usage index of the seller's product against the competitor's.

=== PHASE 2: BUILD THE MARKET AND SHORTLIST ===
1. Map MARKET to Draup's primary verticals with build_company_filters_v3. A seller's market often spans several Draup verticals: healthcare = Hospitals & Healthcare Services + Life Sciences + Medical Devices + Insurance (payers); banks sit inside Banking & Financial Services with payments networks and asset managers. Use the country name exactly as Draup writes it ("United States of America").
2. get_universe_companies_v3 with primary_verticals, hq_locations and SIZE, sorted by revenue, paging until done. Keep id, name, revenue and sub_verticals.
3. FIT CHECK on sub-verticals: keep only companies the seller means by MARKET. Examples: banks = Retail Banking or Commercial & Corporate Banking (drops card networks, processors, asset managers, PE); healthcare payers = Insurance companies tagged Health Insurance & Managed Care (drops property, casualty and life insurers); retail = store and e-commerce retailers (drops wholesale and healthcare distributors, and companies whose main business is cloud). Apply EXCLUDE. List every company dropped and why.
4. SCREENS, per opportunity, on the vertical and country (not the universe), limit 100:
   a. Deals: get_deals_customer_v3 with the pack's deal_filter.
   b. Hiring: talent_demand_top_companies_v3 with the pack's hiring_filter, primary_verticals and locations.
   Services sellers: one more get_deals_customer_v3 with service_providers = the seller's names (the seller's footprint per account).
5. SCREEN SCORE per account = sum across opportunities of the percentile rank of its deal records and of its hiring postings within the kept universe (absent = 0). Shortlist the top SHORTLIST SIZE.
6. SHORTLIST HIRING, per opportunity: talent_demand_top_companies_v3 with companies = the shortlist's exact account names plus the hiring_filter. This gives a true count for every shortlisted account; an account missing from this call has 0 postings. Do not use the market screen for account hiring (accounts outside its top list look like zero).
List on the page the large companies that lead a screen but are not in the universe (private companies without reported revenue), so the reader can add them.

=== PHASE 3: PULL EACH SHORTLISTED ACCOUNT ===
Per account (about 10 calls for two opportunities):
1. get_priorities_top_workloads_v3 (once): the count of priorities per workload. The opportunity's priority count = the sum over its priority_workloads.
2. get_account_priorities_v3 per opportunity with the workloads filter, limit 15: priority names. Show names that contain a priority_term first; mark the rest "related" and do not present them as about the opportunity.
3. Tech per opportunity: the pack's tech_call, limit 200, paging while 200 come back. Count tech_products (or, for broad packs, products at High or Medium with last evidence in the last 12 months). Never use first-evidence dates (Draup holds dates that predate products). Product sellers: the platform call.
4. get_account_signals_v3 once, last 6 months, limit 50, no search key. For each opportunity keep a signal when (a) a signal_word appears as a whole word in the title or highlights, and (b) the account's name, short name or a known brand of it appears in the title (drops stories that only mention the account in passing, and clashes where an account's name is also a common word), and (c) it is not a stock comparison, investor-event notice or rating note, and (d) the account is the actor, not a shop that stocks someone else's product ("AI gimbal comes to Haverleigh Retail") or one of several companies in a generic story ("a major US bank"). Group stories about the same event.
5. accounts_hiring_demand_category_v3 (once) with filter_name workloads, demand_type "All", limit 100: the 13-month trend for workload-based opportunities. Trend = last 3 complete months against the 3 before.
6. Executives: one call per opportunity with the pack's exec_filter, plus one call with business_functions ["IT"] (shared by all opportunities), each limit 50. The level_in_orgs filter is ignored by Draup, and most C-level and senior executives carry no workload tag, so the IT call is what surfaces CIOs, CTOs and CISOs. Pool both calls and pick per opportunity: people at this account (account or raw_account_name, so a subsidiary counts for its parent) based in the market's country; title (bio) matches buyer_titles; not an HR, talent, finance, actuarial, legal or audit title; then level_in_org_designation C-Officer, Senior Leadership, Mid-Level Leadership, Director Level in that order; then sales_sorting_index. If no one matches the title words, write "no named buyer in Draup" rather than borrowing an unrelated executive. Banks title many mid-level staff SVP, so read the level field as well as the title.
If a call errors, retry once, then record the gap on the account.

=== PHASE 4: SCORE AND RANK ===
Score per account per opportunity, out of 100, six parts. Each part is the account's PERCENTILE RANK within the shortlist on that measure, times the weight (ties share the average rank):
- PRIORITIES 25: priority count across priority_workloads.
- TECH 20: the pack's tech count (product sellers: count of the competitor's and legacy products the seller replaces).
- OUTSOURCING 15: deal records for the opportunity.
- HIRING 15: 50% postings, 25% trend, 25% intensity (opportunity postings / all postings). Without a trend, postings carry the full 15.
- SIGNALS 10: min(1, kept signals / 3) × 10 (absolute, not ranked).
- SELLER POSITION 10: services = 0.4 + 0.6 × percentile of the seller's footprint deals (0.4 = new logo); product = 10 when the seller's usage index is at or above the competitor's (expand), 6 when present but below (win back), 3 when absent (greenfield).
BANDS by rank: top 3 Strong, next 4 Good, the rest Watch. Scores compare accounts within the shortlist only; say so on the page. WHY NOW is the newest dated evidence in one sentence. Draup has no contract end dates, so the score is need plus momentum, not renewal timing.

=== RULES AND CAUTIONS ===
- Draup data only. Seller offers not in the inputs are inferred; label them.
- Show 0 as 0 only when the call that would show it covered the account. A missing value is "unknown", never 0.
- Usage index is strength of evidence, not seat count. Product taxonomy can mislabel (a healthcare company with a banking-industry CRM product at High); flag mappings that look wrong.
- Deal records are historical outsourcing records, not live contracts.
- Flag companies whose HQ looks wrong for the market (an Irish-domiciled company in a US list).
- Every number carries its unit, period and source. No em dashes. Plain words, numbers first.
- Never use demographic fields some executive profiles carry.

=== OUTPUT SPEC (ONE HTML artifact) ===
Title: "[Seller] [Market] Targets", e.g. "Northwind Digital US Bank Targets". Max width 1180px, works at 360px, light and dark mode.
A. HEADER: eyebrow "Target account finder (opportunity-led) · Prepared for [Seller] · Draup data · [date]"; a question headline ("Where can [Seller] sell [opportunities] in [market]?"); two sentences naming the top account per opportunity and why; an input strip.
B. PACKS: one card per opportunity with its filters, tech products, signal words and buyer titles, and "ready-made" or "built for this run".
C. FUNNEL: universe, after fit check (with the drop list), shortlisted.
D. HEAT GRID: shortlisted accounts by opportunity, score and band per cell, a dot for seller presence.
E. RANKED LIST per opportunity: one card per account with a stacked bar of the six parts and rows for Priorities (count and the matching names), Tech (count and named products), Outsourcing (deal records), Hiring (postings, trend), Signals (kept stories with dates), Seller position, Buyer (name, title, location) and data gaps.
F. HOW THE SCORE WORKS: the six parts, weights and Draup sources; bands; the vendor names and vertical mapping used; Draup tools called with counts.

=== DESIGN SYSTEM ===
Fonts: Bricolage Grotesque 500/700 display, IBM Plex Sans 400 to 600 body, IBM Plex Mono for numbers and sources (Google Fonts, system fallbacks).
Light tokens: --bg #f3f5f6; --surface #ffffff; --line #dde3e7; --fg #14202a; --fg-2 #4a5b67; --accent #0b7a75; opportunity colours #257de0, #f47230, #8a5cf6; parts priorities #0b7a75, tech #257de0, outsourcing #f47230, hiring #f2a600, signals #ee7fac, position #8a99a3; bands Strong #0b7a75, Good #f2a600, Watch #8a99a3.
Dark tokens (prefers-color-scheme: dark and [data-theme="dark"]): --bg #0d1418; --surface #141d22; --line #25323a; --fg #e6eef1; --fg-2 #a7b6be; --accent #3fc1b6; opportunity colours #338ced, #e76624, #a27df8; parts #3fc1b6, #338ced, #e76624, #d28e05, #e24d8b, #6d7c86; bands #3fc1b6, #d28e05, #6d7c86.
Components: 12px card radius; monogram circles instead of logos; charts as inline SVG with aria-labels; tabular numbers.
```

## Chat version for ChatGPT and Microsoft 365 Copilot

A structured answer in the chat instead of an interactive page. Replace the `[bracketed]` parts in its INPUTS block.

```text
Act as my sales operations analyst. Use Draup for Sales for every fact.

INPUTS (edit these)
- What I sell: [the one offering to map, e.g. managed detection and response for retail security teams]
- Region: [HQ country in full, e.g. United States of America]
- Industry (optional): [e.g. Retail; default: all industries]
- Rival (optional): [maker or product they may already run, e.g. CrowdStrike; default: my saved competitors]
- Minimum employees (optional): [e.g. 10,000; default: 5,000]

STEPS
1. Match [What I sell] to Draup's closest workload and business function, and pick 1–2 plain keywords for it. Resolve the region and industry to Draup's names.
2. List companies headquartered in [Region] (primary industry [Industry] if given) with at least [Minimum employees] staff that are hiring in that workload, most postings in the last 90 days first (up to 25). Set aside distributors and companies that sell this kind of offering. Take the top 5 and say how many matched.
3. Pull the full rows for the 5 by website, with the technology shown narrowed to [Rival]: any [Rival] products present. None shown = not detected. If a website returns no row, find that company by name.
4. Stated priority, per account: search its priority names with your keyword; if nothing, try the workload; if still nothing, take the function's 2 newest.
5. Relevant hiring, per account: postings in the workload in the last 12 months.
6. Rival depth: for the 2 highest-scoring accounts where [Rival] is present, pull its products with usage strength and last seen.
7. Trigger: pull news for the 5 in one pull, last 90 days: leadership changes, partnerships, acquisitions, layoffs. If one account fills over half the results, pull the others separately.
8. Score each account (see rules), rank, and for #1 pull the top 3 executives in the workload.

OUTPUT
- Bottom line: 2 sentences — where the opening is strongest and what it means for [What I sell].
- Recommended next step: a named person (name, full title) at the #1 account, the action and one dated why-now fact; if Draup has neither, say so and name the title to find.
- "Opportunity map" (5 rows): Rank | Company | Score /10 | Why, in a few words | Open with.
- "Score breakdown" (5 rows): Company | Priority (0–3) | Hiring (0–2) | Stack (0–3) | Trigger (0–2).
- Count line: "N companies matched; X set aside; 5 scored."
- Detail: the dated evidence behind each score.
- Gaps: what Draup didn't have — worth asking in discovery.

RULES
- Priority (0–3): 3 = a stated priority whose own name or description is about this offering's area; 1 = only a broader priority in the function that would plausibly need it; 0 = none.
- Hiring (0–2): 2 = 50 or more postings in the workload in 12 months; 1 = 10–49; 0 = under 10.
- Stack (0–3): 3 = [Rival] not detected or only at Low (an open seat); 2 = Medium; 1 = High (a displacement, slower).
- Trigger (0–2): 2 = a dated event in the last 90 days that bears on this offering; 1 = another material event; 0 = none.
- Never give a total without its four parts. A stated priority for a narrow area is rare; most accounts score 0 or 1 there.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Date every fact. If Draup has no data, write "Not in Draup"; never fill gaps from memory. If a name returns nothing, retry once with Draup's spelling and say which worked.
- News: the company must be the actor. Drop stock chatter, political commentary, charity, awards, passing mentions, look-alikes, sister companies and re-dated stories. Keep any item that bears directly on What I sell, even if it's normally noise. Give date, source and headline.
- People (professional information only): check titles against the function; flag subsidiary or branch staff; mark C-level profiles whose tenure or past employers don't fit "verify" and keep them out of drafted copy. No senior owner: pull the next page of 10 in the function once and look for Chief, EVP, CIO or "Head of" titles. End any list of people with one line: profiles found in the function, pages read, and how many were dropped and why. Never show or use the demographic fields (gender, ethnicity, age), emails, phones or social links some profiles carry.
- Phone-first: Bottom line and Recommended next step first; at most 2 tables up front (5 columns, 10 rows); the evidence goes under "Detail". Keep to about 500 words including tables, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Where does [What I sell] have an opening in [Region], from Draup? Shortlist 5 accounts and score each out of 10: matching stated priority (0–3), relevant hiring (0–2), [Rival] or a gap in the stack (0–3), trigger in 90 days (0–2). Show the scores; name who to call first.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer (page or chat version).

```text
Score the next accounts on the list the same way.
```

```text
Re-rank with the tech stack weighted for displacement and show what moves in the top 5.
```

```text
Draft a 90-word email to the buyer named for the #1 account, opening with its newest dated why-now fact.
```

```text
Run “Account dossier” on the #1 account.
```

```text
Which shortlisted accounts already work with a service provider in this area?
```

## Tips for better results

- Name 1 to 3 offerings in your own words and keep each one narrow. Each gets its own evidence pack and its own ranking.
- Write MARKET as an industry plus a country ("US banks", "UK retail"). The page shows the funnel from universe to shortlist, with the companies it dropped and why.
- A run with the default 12 accounts makes about 130 Draup calls. For a faster first pass, set SHORTLIST SIZE to 6.
- Every score shows its parts, so you can argue with it. If your motion is displacement rather than greenfield, ask in a follow-up for different weights.
- Chat version (ChatGPT, Copilot): it maps one offering and scores 5 accounts out of 10. Ask for the next 5 rather than a longer first list.

## Related prompts

- [Account dossier](../../prompts/01-account-research/account-dossier.md): An interactive dossier: thesis, headline numbers, ranked plays, install base or service footprint, partners and competition, people, priorities and financials.
- [Sales triggers](../../prompts/04-signals-and-timing/sales-triggers.md): A digest of executive moves, deals, expansions, M&A, hiring shifts and risks across a watchlist, ranked Act now, This week or Watch.
- [Buying committee map](../../prompts/02-buyers-and-stakeholders/buying-committee-map.md): The buying committee by role, from economic buyer to user, with remit, tenure, recent moves and the angle for each person.
- [ICP and lookalike builder](../../prompts/06-prospecting-and-lists/icp-lookalike.md): An ICP drawn from your existing clients, the patterns behind your strongest accounts, and a lookalike list of companies you don't serve yet.
- [Event and campaign audience list](../../prompts/06-prospecting-and-lists/audience-list.md): Executives by title, function, level and location at target accounts, with why each fits, who is new in role, and a hook per person.
- [Tier my accounts by fit and timing](../../prompts/11-account-planning/propensity-tiering.md): Up to 25 accounts scored 0–100 on fit to what you sell (hiring in your workloads, installed competitors) and timing (news, hiring, growth), tiered A, B or C with a spread you can act on, and the driver behind each score.
- [Target list: companies running a competitor](../../prompts/03-tech-stack-and-displacement/displacement-list.md): A true count and a ranked list of parent companies in your industry and territory whose stack includes a competitor's products, with usage checked for the top 10 (only High or Medium counted), distributors and inactive names flagged, and a named person at the top account.

<details>
<summary>Under the hood: Draup tools this prompt typically uses</summary>

`accounts_executives_key_executives_v3`, `accounts_hiring_demand_category_v3`, `build_company_filters_v3`, `ecosystem_get_vertical_outsourcing_workloads`, `get_account_id`, `get_account_priorities_v3`, `get_account_signals_v3`, `get_account_tech_stack_products_v3`, `get_deals_customer_v3`, `get_deals_landing_data`, `get_deals_service_provider_v3`, `get_priorities_top_workloads_v3`, `get_universe_companies_v3`, `talent_demand_top_companies_v3`

Status: **tested live**. Prompt id: `prospect-target-account-finder`.

</details>

---

[Back to Prospecting and target lists](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-team-and-stage) · [Playbooks](../../playbooks/README.md) · [Glossary](../../guides/glossary.md)
