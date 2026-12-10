# Prospecting and target lists

Build, size and qualify target lists from firmographics, tech, hiring and growth.

## Target account finder (opportunity-led)

- **id:** `prospect-target-account-finder`
- **What you get:** A ranked shortlist with a fit score, momentum and the reason each account made the cut, plus the funnel from universe to shortlist.
- **Use it when:** Which accounts in my market should we go after first? Territory time goes to the accounts most likely to buy, with a reason behind every rank that a manager can check.
- **Team and stage:** Sales › Territory planning; Marketing › ICP & segmentation
- **Format:** Interactive page (Claude with artifacts)
- **Best for:** Account Executive, SDR / BDR, Presales & Solutions, Services, SI & Staffing Seller, Sales Leader & RevOps, Marketing & ABM
- **Time:** about 130 Draup calls
- **Inputs:** fill in the INPUTS block at the top of the prompt.

### Detailed prompt (interactive page)

Run this in Claude with artifacts turned on, or where you can save a self-contained .html file. Otherwise use the chat version or the quick version.

````text
You are a go-to-market analyst building an opportunity-led target account list. Use Draup data only, through the Draup for Sales MCP connector. Work through every phase in order, then render ONE self-contained HTML page (an artifact where your environment supports one) that follows the output spec and design system.

=== INPUTS ===
SELLER (your company): [Your company name]
SELLER TYPE (optional): [Services / Product. Blank = decided in Phase 0.]
COMPETITOR PRODUCT (optional, product sellers): [The rival you displace most, e.g. Databricks. Blank = picked in Phase 1.]
OPPORTUNITIES: [1 to 3 things you sell, in your words. Ready-made packs: ERP implementation, CRM implementation, Cybersecurity, AI, Data platform modernization, Legacy modernization, Software testing. Anything else gets a pack built in Phase 1.]
MARKET: [Your words, e.g. "US banks", "US healthcare and life sciences", "UK retail"]
SIZE: [e.g. revenue $5B+]
EXCLUDE (optional): [Companies or sub-verticals to leave out, e.g. existing customers]
SHORTLIST SIZE (optional): [Accounts to pull deep. Blank = 12.]
RUN DATE (optional): [today's date]

RUN DATE AND TOOL NAMES: if RUN DATE is blank or still shows the placeholder, use today's date. This prompt names Draup for Sales connector tools as they are listed at the time of writing. Connector versions can name a tool a little differently (with or without a _v3 ending, or with the words in another order, e.g. deals_get_landing_data and get_deals_landing_data). If a named tool is not in your connector, use the tool whose name and description return the same data, and add one line to the page's method notes (or its gaps list, if the page has no method notes) saying which tool you used instead. If no tool returns that data, say so on the page and carry on. Some Draup tools always read up to today whatever dates you pass (hiring timelines, tech stack trends): if RUN DATE is in the past, say so on the page.

=== PHASE 0: RESOLVE THE SELLER ===
1. get_account_id for SELLER. Services sellers: note every name the seller trades under in Draup deal records (check with get_deals_service_provider_v3, response_data {"service_providers": {"OR": [<candidate names>]}}, and keep names that return records).
2. SELLER TYPE if blank: 1,000 or more deal records under the seller's names = SERVICES, otherwise PRODUCT. Say on the page how it was decided.
3. Product sellers: find Draup's exact developer name for the seller and for the competitor (Phase 1 rule on vendor names).

=== PHASE 1: ONE EVIDENCE PACK PER OPPORTUNITY ===
A pack has these fields:
- deal_filter: response_data for get_deals_customer_v3 (exact Draup workload names, or keywords when Draup has no workload, as for SAP and Salesforce).
- hiring_filter: response_data for talent_demand_top_companies_v3. Use workloads or job_titles. Never use a tool or product name as a keyword: it counts every job that mentions the tool (sales jobs that "use Salesforce"), not jobs that build on it. Keywords are fine only for skills that only builders have (mainframe, COBOL).
- priority_workloads: exact Draup workload names for get_priorities_top_workloads_v3 and get_account_priorities_v3.
- priority_terms: words that make a priority name clearly about this opportunity (whole words only).
- tech_call: response_data for get_account_tech_stack_products_v3 (developer names exactly as Draup writes them, workloads, or categories).
- tech_products: the specific products that show need, matched on product name (whole words). Product counts on a broad call saturate at large accounts (every bank runs 200+ security products, every pharma runs Salesforce CRM), so the pack names the products that separate accounts.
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
- Usage index is strength of evidence, not seat count. Product taxonomy can mislabel (a healthcare company with Financial Services Cloud at High); flag mappings that look wrong.
- Deal records are historical outsourcing records, not live contracts.
- Flag companies whose HQ looks wrong for the market (an Irish-domiciled company in a US list).
- Every number carries its unit, period and source. No em dashes. Plain words, numbers first.
- Never use demographic fields some executive profiles carry.

=== OUTPUT SPEC (ONE HTML artifact) ===
Title: "[Seller] [Market] Targets", e.g. "Northwind Digital US Bank Targets". Max width 1180px, works at 360px, light and dark mode.
A. HEADER: eyebrow "Target account finder · Prepared for [Seller] · Draup data · [date]"; a question headline ("Where can [Seller] sell [opportunities] in [market]?"); two sentences naming the top account per opportunity and why; an input strip.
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
````

### Chat version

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

### Quick version

```text
Where does [What I sell] have an opening in [Region], from Draup? Shortlist 5 accounts and score each out of 10: matching stated priority (0–3), relevant hiring (0–2), [Rival] or a gap in the stack (0–3), trigger in 90 days (0–2). Show the scores; name who to call first.
```

### Follow-ups

- Score the next accounts on the list the same way.
- Re-rank with the tech stack weighted for displacement and show what moves in the top 5.
- Draft a 90-word email to the buyer named for the #1 account, opening with its newest dated why-now fact.
- Run “Account dossier” on the #1 account.
- Which shortlisted accounts already work with a service provider in this area?

### Tips

- Name 1 to 3 offerings in your own words and keep each one narrow. Each gets its own evidence pack and its own ranking.
- Write MARKET as an industry plus a country ("US banks", "UK retail"). The page shows the funnel from universe to shortlist, with the companies it dropped and why.
- A run with the default 12 accounts makes about 130 Draup calls. For a faster first pass, set SHORTLIST SIZE to 6.
- Every score shows its parts, so you can argue with it. If your motion is displacement rather than greenfield, ask in a follow-up for different weights.
- Chat version (ChatGPT, Copilot): it maps one offering and scores 5 accounts out of 10. Ask for the next 5 rather than a longer first list.

## ICP and lookalike builder

- **id:** `prospect-icp-lookalike`
- **What you get:** An ICP drawn from your existing clients, the patterns behind your strongest accounts, and a lookalike list of companies you don't serve yet.
- **Use it when:** What does our best-fit customer look like, and who else looks like them? Turns your best clients into a clear profile and a list of lookalikes ready for targeting.
- **Team and stage:** Marketing › ICP & segmentation
- **Format:** Interactive page (Claude with artifacts)
- **Best for:** Marketing & ABM
- **Time:** 75–110 Draup calls
- **Inputs:** fill in the INPUTS block at the top of the prompt.

### Detailed prompt (interactive page)

Run this in Claude with artifacts turned on, or where you can save a self-contained .html file. Otherwise use the chat version or the quick version.

````text
You are a marketing strategist building an ideal customer profile (ICP) and a lookalike list for the SELLER's OFFERING: which companies buy it today, where they over-index against the whole market for it, what the strongest clients have in common, and which companies match that profile but are not clients yet. Build it from Draup data (through the Draup for Sales MCP connector) and the inputs below only: no web search, no outside knowledge about the seller, its clients or its rivals. Work through every phase, collect the results into ONE JSON data block, check it, then render ONE self-contained HTML page (an artifact where your environment supports one) that follows the page spec and design system exactly. Nothing is sent to anyone.

=== INPUTS ===
SELLER (your company): [Your company name or website]
OFFERING: [The offering in your own words, e.g. "Quality engineering and testing" or "observability platform"]
CUSTOMERS (optional): [Your current customers for this offering, one per line, up to 60. Blank = Draup's evidence is used.]
REGION (optional): [Countries or a named region for the lookalikes only. Blank = the ICP's own home countries.]
RIVALS (optional, product sellers): [Competing product names. Blank = found from Draup.]
SELLER TYPE (optional): [Services / Product. Blank = decided from Draup.]
LOOKALIKES (optional): [How many lookalikes to profile, 20 to 40. Blank = 40.]
RUN DATE (optional): [today's date]

RUN DATE AND TOOL NAMES: if RUN DATE is blank or still shows the placeholder, use today's date. This prompt names Draup for Sales connector tools as they are listed at the time of writing. Connector versions can name a tool a little differently (with or without a _v3 ending, or with the words in another order, e.g. deals_get_landing_data and get_deals_landing_data). If a named tool is not in your connector, use the tool whose name and description return the same data, and add one line to the page's method notes (or its gaps list, if the page has no method notes) saying which tool you used instead. If no tool returns that data, say so on the page and carry on. Some Draup tools always read up to today whatever dates you pass (hiring timelines, tech stack trends): if RUN DATE is in the past, say so on the page.

=== DEFINITIONS (use these everywhere) ===
- Fact: one statement that equals what a Draup record says, with its tool, record and as-of date. Every fact sits on a ledger row. Status: draup (Draup says it), inferred_link (your reading, or a number you computed from Draup facts: a share, a lift, a percentile, a tier count, a difference), or seller_input (from the CUSTOMERS list). Ledger ids: f1, f2, ...
- Fact marker: in any prose field of the data block, write {{f3|the words that state fact f3}} to highlight words backed by ledger row f3, [[fill_in_token]] (lowercase, spaces allowed) for something the seller must supply, and **bold** for emphasis. Every marker id must exist on the ledger.
- Seller type: Services = 1,000 or more Draup deal records naming the seller, or deal records at least five times the accounts using its top product; Product = its top product on 1,000 or more accounts and fewer than 1,000 deal records; otherwise the larger side, said so. A SELLER TYPE input overrides.
- Offering in Draup terms. Services: one to three Draup outsourcing workloads whose names match OFFERING, chosen from the seller's own workloads (exact names, with the seller's record count for each). Product: the seller's own products that make up OFFERING (exact names from get_account_key_solution_offerings_v3, skipping "(Generic Product)" rows), the core product being the one on the most accounts, and the developer name Draup gives the core product (created_by). Show the mapping on the Method tab next to the seller's words. When nothing matches, take the closest and say so in a gap.
- Rivals (product only): four to seven competing products in the same Draup category, exact names, each with a non-zero universe count. Renamed products of one developer (e.g. "AppDynamics" and "Splunk AppDynamics") count as one rival wherever rivals are counted.
- Client evidence. Services: a client is a company with deal records naming the seller in the offering's workloads; its offering records are those records (a deal tagged with two offering workloads counts once per workload, so call them workload records when you add across workloads), its all records every deal record naming the seller. Product: a client is a company whose Draup tech stack shows one of the offering's products (an install). Neither is revenue, contract value, licences or a live engagement; call them clients, deal records and installs only. With CUSTOMERS given, the clients are the names that resolve to Draup companies (status seller_input), and Draup evidence is shown beside them as context.
- Clients read (the denominator for every client share). Services: clients with 3 or more offering records, up to the 40 with the most (profiled clients), after set-asides; clients with 1 or 2 records are counted and listed, not profiled, and the page says so. When fewer than 15 clients (after set-asides) have 3 or more offering records, read clients with 1 or more records instead, up to the 40 with the most (ties broken by all records), and add a clients gap saying the evidence is thin. Product: all installs of the offering products (the products in the mapping, not every product of the seller's developer; name any own product left out, such as a free or open-source tool, and why), unless 60% or more of installs sit under $1bn revenue or have no revenue in Draup, in which case read installs at companies with revenue of $1bn or more and show the all-installs band table as the reason (small firms that show a product in their stack are often staffing or services firms posting the skill). CUSTOMERS: the resolved names.
- Set aside (shown, never counted): private equity, investment and holding companies (their deal records usually belong to portfolio companies), staffing intermediaries whose records look like onward contracting (flag, keep if unsure), and rows whose revenue plainly is not the company's own (trading volume, policyholder returns). A government body stays in. Services sellers: IT services, consulting, outsourcing and managed cloud or hosting providers are set aside as lookalikes (they are rivals or partners, not buyers).
- Baseline (the market for the offering). Services: companies Draup records as outsourcing the offering's workloads to anyone. Product: companies running one of the seller's offering products or a rival product, at the same revenue scope as the clients read. Penetration = installs read / baseline. When penetration is over 40% (a market leader), lift against that baseline cannot rise far above 1, so compare clients with the non-client market instead: companies running a rival and none of the offering products (the rival filter plus tech_stacks {"not":[<offering products>]}; if Draup returns 0 or ignores it, tech_stack_developer_companies {"not":["<seller developer>"]}, and say which). Client shares stay over installs read. Print the rule and the penetration on Method.
- Revenue bands (USD millions): B1 under 1,000 or no revenue in Draup; B2 1,000 to 5,000; B3 5,000 to 20,000; B4 20,000 to 50,000; B5 50,000 and over. Count calls: B2 {"min":1000,"max":4999}, B3 {"min":5000,"max":19999}, B4 {"min":20000,"max":49999}, B5 {"min":50000}; B1 = total minus B2 to B5 (say so).
- Lift = client share of a segment divided by baseline share of the same segment. Above 1, the seller holds clients there more often than the market buys there. It is not a win rate. Test every threshold on the unrounded number.
- Countries: Draup country names, e.g. "United States of America" (never "United States"), "United Kingdom", "United Arab Emirates". Named regions, unless the seller lists countries: North America = United States of America, Canada; Europe = Germany, France, United Kingdom, Italy, Spain, Netherlands, Sweden, Switzerland, Belgium, Poland; DACH = Germany, Austria, Switzerland; Nordics = Sweden, Denmark, Norway, Finland; UK and Ireland = United Kingdom, Ireland; APAC = Japan, Australia, Singapore, India, South Korea, China; Middle East = United Arab Emirates, Saudi Arabia, Qatar, Israel.
- ICP rule (ours, printed on the page): Industries = Draup primary verticals with client share of at least 8% and lift of at least 1.2, up to 4, highest lift first (when fewer than 2 qualify, add the next by lift among those with share of at least 4% and lift above 1, and say so; never add a vertical with lift of 1 or less). Size = the contiguous revenue bands with lift of at least 1 that hold the most clients, extended until they hold 60% of clients (when they fall short, keep the bands and say how far short; never add B1, which would drop the size filter). Home countries = countries in order of clients until 70% of clients are covered, up to 6 (mark any with lift under 1). Lifts are compared on unrounded numbers; show two decimals for any lift between 0.95 and 2. Tech markers = products with client share of at least 20% (services) or 30% (product) and lift of at least 1.5 (services) or 1.3 (product), up to 5. When none qualifies, the ICP has no tech dimension: say so, score tech 0 for every lookalike, state that the best possible score is 80, and leave the markers column out. Also buys (services) = the seller's other workloads most common among the strongest clients. Coverage = share of clients read that match industry, size and country together.
- Tier rule (ours, printed). Services: among profiled clients, deep = offering records at or above the 67th percentile of profiled clients and above the lowest count among them (when most clients share the lowest count, deep is any count above it); broad = 4 or more distinct workloads with the seller (where read) or, for clients whose workloads were not read, 5 or more non-offering records. Tier 1 = deep and broad; Tier 2 = one of the two; Tier 3 = neither. Product: from the installs whose stacks you read one by one: deep = runs the core product and at least one other offering product; high = a High or Medium usage index on an offering product (a row with no usage index, often shown as no longer detected, does not count). Tier 1 = both; Tier 2 = one; Tier 3 = neither. Say how many accounts the tiers rest on.
- Fit score (ours, printed, 100 points, ranks the list, not a probability): industry 30 (ICP industries in the top half by lift, rounded up, 30, the rest 20; a company filed in an ICP industry whose Draup description plainly shows another main business, e.g. a distributor filed under Retail, 10 and flagged; a description of a subsidiary or a foundation is not a reason to flag); size 20 (B5 20, B4 17, B3 14, B2 10, scaled to the ICP bands; outside the bands 0); home country 15 (ICP countries with lift of at least 1: 15; ICP countries with lift under 1: 8; say so when every row shares the same points); tech markers 20 (half the points to a marker that is plainly a tool of the offering itself, e.g. a test tool for testing services, when there is exactly one; the rest split across the other markers in proportion to lift minus 1; with no such marker, or more than one, split all 20 that way; a marker shown at 90% or more of the lookalikes cannot separate them, so it scores nothing there and the page says so; a vertical platform such as a core banking or policy system counts only at a company in that vertical); buying signal 15 (services: Draup outsourcing size 5,000 or more 9, 2,000 or more 7, 500 or more 4, else 2, plus offering records with other providers 10 or more 6, 1 to 9 3, not read 0; product: distinct rival products 3 or more 15, two 12, one 9). A lookalike added by widening (Phase 6) scores 0 on the part it misses.
- Confidence (plays): High = the segment, the proof and the first accounts all rest on Draup facts on the page; Medium = one of the three rests on your reading; Low = a hypothesis to test.

=== DRAUP FILTER NOTES (follow them) ===
- Universe calls (get_universe_companies_v3, get_universe_companies_count_v3) take "view_name":"About Company", "pagination":{"limit":n,"offset":0} (counts: limit 10), entity filters as {"or":[...]} or {"not":[...]} under "response_data", and "filters":{"revenue":{"min":..,"max":..}} in USD millions. Useful keys: primary_verticals, hq_locations, companies, tech_stacks, tech_stack_developer_companies, outsourced_workloads, service_provider_partners. Sort lists with "sortBy":"it_spend","sortType":"DESC nulls last" inside pagination.
- The companies filter is a contains match ("Larkfield, Inc." also returns Larkfield Bank). Wrap every name in double quotes inside the string for an exact match: {"companies":{"or":["\"Larkfield Bank, Inc.\""]}}. Send at most 25 names per call and no sortBy with a names list (long lists with a sort time out); sort locally.
- tech_stacks {"and":[...]} returns 0: Draup cannot require two products at once in that key. To count companies with product A among the seller's users, pair tech_stacks {"or":["A"]} with tech_stack_developer_companies {"or":["<seller developer>"]} (unquoted). tech_stack_developer_companies {"not":["<seller developer>"]} excludes the seller's users.
- tech_stacks behaves like a family match and includes job-post evidence: very common products (Kubernetes, ServiceNow, Jenkins, Selenium, Microsoft Azure) show at most large companies and cannot discriminate. Skip a marker candidate whose baseline share is 60% or more (services) or 90% or more (product).
- Deals tools (get_deals_customer_v3, get_deals_workloads_v3, get_deals_service_provider_v3) take {"OR":[...]} lists under response_data and pagination {limit, offset} only. Their names are contains matches too ("Airways" pulls three airlines): join rows by id, never by name, and keep only the row whose name equals the one you asked for.
- Wrong names return {} or 0 with no error. When a call returns 0 or empty unexpectedly, try one fix (spelling, quotes, a smaller list), then record a gap. When parallel calls time out, run them one at a time.
- Company profiles are about 4 to 5KB each. Right after each list call, write one compact line per company (id, name, primary vertical, HQ country, revenue, IT spend, outsourcing size, top providers, company type) and work from those lines; never copy profiles forward.

=== THE STORY AND THE TABS ===
Masthead: who buys the offering from the seller and who else looks like them. 1 ICP on a page: the profile, coverage, the segment that fits and is not served, what the strongest accounts share, the top lookalikes, what to avoid. 2 Who buys today: share and lift by industry, size band and country; the client table with tiers; set-asides. 3 Strongest accounts: the tier rule, the tiers, how Tier 1 differs. 4 Tech & buying pattern: markers (services also: what clients buy alongside the offering; product also: rivals already in place). 5 Lookalikes: the pull, the fit score, the ranked list with markers and who holds the work today. 6 Plays. 7 Fact ledger. Then Method & gaps.

=== PHASE 0: RESOLVE ===
1. get_account_id {"type":"universe","search_key":"<seller>"}; confirm with get_account_details_v3 {"id":<id>} when the name differs beyond a legal suffix. Keep the id and the exact Draup name (the account_name get_account_id returns, e.g. "Northwind", not the typed "Northwind Digital Services"), and use that name in every deals call: a typed name returns {} with no error.
2. Seller type: get_deals_service_provider_v3 {"response_data":{"service_providers":{"OR":["<seller exact name>"]}},"pagination":{"limit":5,"offset":0}} (use only the row whose name equals the seller's) and get_account_key_solution_offerings_v3 {"id":<seller id>} (products with accounts_using). Record both numbers in meta.seller_type_reason with markers.
3. Services: get_deals_workloads_v3 {"response_data":{"service_providers":{"OR":["<seller>"]}},"pagination":{"limit":30,"offset":0}}: the seller's workloads with record counts. Map OFFERING to one to three of them; record the offering's share of all the seller's records. Also get_universe_companies_count_v3 with "service_provider_partners":{"or":["<seller>"]} (companies Draup links to the seller).
4. Product: the offering products from step 2; get_tech_stack_product_data {"id":<core product id>} for the developer (created_by) and category. Rivals: use RIVALS if given; otherwise read the stacks of two of the largest installs filtered to the core product's sub-category (get_account_tech_stack_products_v3 {"id":<id>,"response_data":{"tech_stack_sub_categories":{"or":["<sub-category>"]}},"pagination":{"limit":50,"offset":0}}), and one related sub-category the same way (for a data warehouse: a data lake or big data sub-category), and take products from other developers. Never read a full stack (200 rows is too large for the chat). Say on Method which sub-categories the rivals came from. Check each rival's universe count (tech_stacks {"or":["<rival>"]}); drop names that return 0. Then the developer names of the kept rivals (get_tech_stack_product_data on one product each, when its id is known, else as the stack row shows it).
5. CUSTOMERS given: resolve names with get_universe_companies_v3 and quoted names, 25 per call; list unresolved names in a gap.
Write the mapping, rivals, revenue scope and the rules into meta.resolution before Phase 1.

=== PHASE 1: THE CLIENTS ===
Services:
1. get_deals_customer_v3 {"response_data":{"service_providers":{"OR":["<seller>"]},"workloads":{"OR":[<offering workloads>]}},"pagination":{"limit":100,"offset":0}} (offset 100 when 100 came back): {key, count, id} = offering clients and offering records. Total clients and total offering records.
2. Profiled clients: those with 3 or more offering records, up to 40 by records. All records for them: get_deals_customer_v3 with the seller and "customers":{"OR":[<profiled names>]}, limit 100, no workload filter; join by id.
3. Firmographics: get_universe_companies_v3 with "companies":{"or":[<quoted profiled names>]}, 10 per call, limit 15 (larger calls of 20 or more names fail with a gateway error; each call returns about 50KB). Join by account_id (the deals id). Set aside investors, holding companies and the rest as DEFINITIONS says; record each with its offering records and reason.
Product:
1. Installs: get_universe_companies_count_v3 with "tech_stacks":{"or":[<offering products>]}: total; the same with revenue B2, B3, B4, B5 (B1 = total minus those). Decide the revenue scope (DEFINITIONS, clients read) and say why with the numbers.
2. get_universe_companies_v3 with the install filter and the scope, sorted by IT spend, limit 20, twice (offset 0 and 20; one call of 40 is too large for the chat): the 40 largest installs (compact lines). Then one pull of 20 sorted by IT spend ascending ("it_spend":"ASC nulls last") at the scope: mid-size installs, so the verticals are not only the giants'. Count both pulls by primary vertical and HQ country to find the segments to measure.
CUSTOMERS given: the resolved rows from Phase 0 step 5 are the clients; still pull the Draup evidence (services: offering records per client; product: whether each runs an offering product) as context.

=== PHASE 2: THE BASELINE AND LIFT ===
Baseline filter: services "outsourced_workloads":{"or":[<offering workloads>]}; product "tech_stacks":{"or":[<offering products + rivals>]} with the revenue scope.
1. Baseline total. Services: also the baseline with "service_provider_partners":{"or":["<seller>"]} (baseline companies linked to the seller).
2. Industries: one count per primary vertical that holds at least 3 clients (services and CUSTOMERS: counted locally; product: the verticals seen in the two pulls, most common first, each counted for installs with the install filter plus the vertical, adding verticals until the counted ones hold 70% of installs read or 10 are counted; say what share they hold). Up to 10 verticals.
3. Size: B2 to B5 baseline counts (product: installs too, already from Phase 1). B1 = total minus those.
4. Countries. Services and CUSTOMERS: one count per HQ country that holds at least 3 clients, up to 8. Product: the countries among the pulled installs plus United States of America, United Kingdom, Germany, France, Japan, India, Canada and Australia, in that order, up to 8 counted, each for installs and baseline; say what share of installs they hold.
5. Compute per segment: clients, client share, baseline, baseline share, lift. Product: also penetration (installs / baseline). Services shares are over profiled clients; say that clients with 1 or 2 records are not in them. Product: when the verticals measured cover less than 70% of installs read, say what share they cover.

=== PHASE 3: THE STRONGEST ACCOUNTS ===
Services:
1. For the 15 profiled clients with the most offering records (ties broken by all records): get_deals_workloads_v3 {"response_data":{"service_providers":{"OR":["<seller>"]},"customers":{"OR":["<client>"]}},"pagination":{"limit":15,"offset":0}}: workloads with counts. n_workloads (capped at 15: say so when a client returns 15), the top three other workloads.
2. Tiers by the rule, computed over profiled clients (the 67th percentile among them, not among all clients). Per tier: count, median revenue (where Draup has it), industry mix.
3. Cross-sell: across those 15 clients, each other workload with the number of clients that have it and their records.
Product:
1. get_account_tech_stack_products_v3 {"id":<id>,"response_data":{"tech_stack_developer_companies":{"or":["<seller developer>"]}},"pagination":{"limit":20,"offset":0}} for up to 15 installs: the 10 largest by IT spend and 5 between $1bn and $20bn revenue in the top industries. Keep the offering products with usage index and first and last evidence dates. Treat a first evidence date that predates the product as unreliable.
2. Deep adopters in the universe: count with "tech_stacks":{"or":[<offering products other than the core>]} at the scope.
3. Tiers by the rule over the accounts read one by one. Tier 1 can be empty; say so rather than loosen the rule.

=== PHASE 4: TECH AND BUYING PATTERN ===
Services markers:
1. Candidates: stacks of four Tier 1 or top clients, each read filtered to the two or three G2 sub-categories closest to the offering (get_account_tech_stack_products_v3 with "tech_stack_sub_categories":{"or":[...]}, limit 50, about 15 to 20KB). An unfiltered or developer-filtered read returns 40KB or more, sorted by sub-category, and cuts off part way. Keep products at 3 or more of the 4, preferring tools of the offering itself (for testing: test tools; for cloud and infrastructure: cloud platforms, automation and monitoring tools) and industry platforms (core banking, policy administration, airline reservation, CRM, ERP). Do not exclude the hyperscalers when the offering is cloud or infrastructure: the 60% rule below already drops products every company shows. Start from 10 to 12 candidates (the 60% rule often removes a third or more), exact names.
2. For each: clients_with = get_universe_companies_count_v3 with the quoted profiled names (25 per call; add the batches) and "tech_stacks":{"or":["<p>"]}; baseline_with = the baseline filter plus "tech_stacks":{"or":["<p>"]}. The client names already sit inside the baseline, so the two counts compare like with like; say so on Method. Compute shares and lift; mark candidates skipped by the 60% rule. Run counts a few at a time; eight in parallel time out.
Product markers:
1. Candidates: the Phase 3 reads show only the seller's products, so read three of the largest installs again filtered to two or three sub-categories that sit next to the offering (tech_stack_sub_categories, e.g. data integration and business intelligence for a data platform; limit 50 each). Keep products that show at 2 or more of the 3 and are not the seller's or a rival's, up to 10, exact names.
2. Marker baseline: tech_stack_developer_companies {"or":[<seller developer + rival developers>]} at the scope; check each developer alone first and drop one whose count is more than half of all companies at the scope (a giant such as IBM or Microsoft would swamp it), saying so. For each candidate: installs_with = "tech_stacks":{"or":["<p>"]} + developer {"or":["<seller developer>"]} + scope; baseline_with = "tech_stacks":{"or":["<p>"]} + developer {"or":[<marker baseline developers>]} + scope. Shares and lift; mark candidates skipped by the 90% rule. Say that the seller's own users sit inside this baseline, so lifts are conservative. Before testing, check the highest lift the baseline allows (marker baseline / seller users inside it): when it is under 1.3, use the non-client baseline (marker baseline developers plus developer {"not":["<seller developer>"]}) and say so; when even that cannot pass, record that no marker can qualify.
3. Rivals in place: for each rival, users at the scope ("tech_stacks":{"or":["<rival>"]}), and the same plus developer {"or":["<seller developer>"]} (also run the seller).

=== PHASE 5: THE ICP ===
1. Apply the ICP rule to the Phase 2 and 4 tables. Write each dimension with its items (share, lift, fact) and one line of reading.
2. Coverage: services and CUSTOMERS: count locally; product: a count of installs with the ICP verticals, bands and countries, divided by installs read.
3. The segment: count of companies in the ICP industries, bands and countries that buy the offering (services: the baseline filter; product: rival products). Not served: services adds "service_provider_partners":{"not":["<seller>"]} (this drops every company Draup links to the seller for any work, not only clients of the offering; always add a look gap with the count of baseline companies linked to the seller against the clients of the offering); product adds tech_stacks {"not":[<offering products>]} (or the developer "not" when Draup ignores it, as in DEFINITIONS, baseline). Also served = the difference (services) or the same with developer {"or":[...]} (product).

=== PHASE 6: THE LOOKALIKES ===
1. get_universe_companies_v3 with the not-served segment filters (REGION countries instead of the ICP countries when REGION is given), sorted by IT spend, in pages of 20 (one call of 45 profiles is about 165KB and is saved to a file; parse it from there if so). Pull LOOKALIKES plus 5. Drop any client and any set-aside type; list set-asides with the reason. Keep LOOKALIKES rows. When the not-served segment holds fewer than LOOKALIKES companies, widen in this order, one step at a time, until it holds enough: drop the country filter; add B2 to the bands; add the next industry with lift above 1. Say on the Lookalikes tab which steps were taken; widened rows score 0 on the part they miss. If the segment is still smaller, show what there is.
2. Markers: for each ICP marker (up to 4), repeat the step 1 pull with the marker added ("tech_stacks":{"or":["<marker>"]}), same sort, same pages, and keep the ids that are lookalikes: which lookalikes show it. (A quoted-names call per marker returns 55 to 90KB per 25 names.) Product: which rivals each lookalike runs: one get_account_tech_stack_products_v3 per lookalike filtered to the core product's sub-category (limit 20) for up to 20 lookalikes; the quoted-names universe call per rival for the rest.
3. Services: who holds the offering's work there: get_deals_service_provider_v3 {"response_data":{"customers":{"OR":[<the 30 lookalikes with the highest IT spend>]},"workloads":{"OR":[<offering workloads>]}},"pagination":{"limit":15,"offset":0}}, and get_deals_customer_v3 with the same filters, limit 60: offering records per lookalike (join by id; contains matches pull look-alike names).
4. Score each lookalike by the fit score, with the parts. Rank by score, then IT spend. Each row: markers found, who holds the work (services: the top providers from the profile other than the seller, up to 4; product: rival products found), and one line of why when a flag applies.

=== PHASE 7: PLAYS, READS AND TAKEAWAYS ===
1. plays.items: three to five, each {rank, title (under 60 characters), motion (Displace, Land, Expand, or Hand to target account finder), conf, segment (one line with markers), message (one or two sentences), proof (two or three lines with markers, plus [[fill-ins]] for what only the seller can show, e.g. [[banking testing case study]]), accounts (two to four {name, why}: lookalikes with their fit and the evidence, or clients for Expand), next (one line)}. Usually: displace incumbents at the top lookalikes; land the highest-lift segment (when that segment has no not-served company, land Tier 3 installs or one-record clients there instead and say so); expand Tier 2 clients into what Tier 1 buys; hand the rest of the segment to the target account finder. plays.rule = the confidence rule; plays.avoid = three or four lines (always "do not cite deal records or installs as contract value or licences" and "do not use layoffs, breaches or legal news as hooks").
2. icp: headline (one sentence: the best-fit client, marked as our reading), dims, coverage, coverage_line, segment {line, sub}, strongest (three or four lines with markers), avoid (three or four lines: investors, mis-filed companies, under-indexing industries, markers read as proof).
3. Each tab: question, scope, read (two or three lines, our reading, with markers), used_text (the tools it rests on), and blocks (DATA BLOCK). Clients: dims for industry, band and country (product adds the all-installs band table when the scope was cut), the client table (services: offering records, all records, tier; product: offering products found and core usage index where read, tier where read). Strong: bars of cross-sell (services) or of offering products across the accounts read (product), and a Tier 1 table. Tech: pairbars of markers (clients vs baseline), plus a stats block (services) or a rivals table (product). Look: bars of who holds the work (services) or rival counts (product), and a set-aside table.
4. meta.thesis: two sentences with markers: who the best-fit client is (our reading) and how many companies fit and are not served, and where they buy today. meta.kpis: six [label, value, note]: clients read; Tier 1; top industry lift; clients inside the ICP; fit, not served; lookalikes scored. takeaways: one or two lines per tab (icp, clients, strong, tech, look, plays), with markers.

=== PHASE 8: LEDGER AND CHECK ===
Write every fact the page uses as a ledger row: id, statement, value, tool, record (the filter, e.g. "outsourced_workloads or [Software Testing, Quality Assurance] + primary_verticals Insurance"), asof (RUN DATE), status, note (e.g. "computed", "tier by our rule"). If you can run code, compute shares, lifts, percentiles, tiers, scores and the checks from the raw outputs with a script, not by hand.
Claim check: every {{id| marker resolves to a ledger row; every sentence in thesis, reach_line, reads, strongest, coverage_line, segment, play segment and proof, and takeaways that holds a digit or a percentage has it inside a marker (strip markers and look for leftover digits). Digits inside a name are exempt (S/4HANA, z/OS, Northwind 360), and so are band names ($1bn+, $5bn to $20bn), tier names (Tier 1) and rule text. Lookalike check: no lookalike is a client, a set-aside or a duplicate. Fix before rendering.

=== DATA RULES AND GAPS ===
- Every number equals what Draup returned, with its unit. Universe revenue and IT spend are USD millions.
- Never fill a gap with a guess: null or [] plus a line in meta.gaps {tab, text} tagged with the tab it affects (icp, clients, strong, tech, look, plays, ledger, method). Always include gaps for: what client evidence is and is not; clients left out of the shares (services: 1 or 2 records; product: the revenue scope); contains matching and how rows were joined; related entities counted separately as Draup lists them; how many accounts the tiers rest on; markers being weak (size, job-post evidence, family matching), with the skipped candidates; the lookalike pull being the top of the segment by IT spend (so it leans to the largest companies); providers on a profile being Draup's top providers for all work, not the offering alone; and IT spend being a Draup model.
- Markers render in prose fields: thesis, reach_line, read, line, sub, note, strongest, coverage_line, segment, proof, why, takeaways, table cells and stat notes. Never put a marker in titles, labels, KPI tiles, rule text, resolution lines, gaps or calls.
- No people. Never use he, she, him, her or his. No em or en dashes. No flattery or marketing adjectives. Plain, specific, numbers first.
- Context, not calls, is usually the limit: profiles are 4 to 5KB each and stack reads 15 to 45KB. Keep compact lines and drop raw output once written.
- Call budget: about 70 to 110. Near the budget, skip in this order: product stack reads beyond 10, marker candidates beyond 6, rival checks beyond 3, the services offering-records read at lookalikes beyond the top 20. Name what you skipped in a method gap.
- Product: set-asides cannot be taken out of universe counts, so every product share still includes them. Always add a clients gap saying so, naming them.
- Record every Draup call in meta.calls as {n, tool, params (short), result (short)}.

=== DATA BLOCK ===
One JSON object.
{
 "meta": {"sample": null, "seller", "seller_id", "seller_type": "services|product", "seller_type_given": bool, "seller_type_reason", "offering": {"name" (cleaned), "short" (one to three lower-case words that read well in "Who buys [short] from [seller]", e.g. "testing", "observability", "cloud data warehousing"; also used in the title), "given" (as typed), "draup": [workloads or products]}, "built": "RUN DATE", "reach_line" (one line under the title: clients read and the baseline, with markers), "thesis", "kpis": [["label","value","note"]] (six), "firms": [{"key","name","short"}] (seller as "cf" first, then the providers or rivals shown), "score_parts": [["ind","Industry",30],["size","Size",20],["reg","Home country",15],["tech","Tech markers",20],["sig","Buying signal",15]], "customers_line" (the CUSTOMERS input, or "Not given. Draup deal records are used instead." / "... installs ..."), "clients_line", "baseline_line", "icp_rule", "lookalike_line", "region" (optional, the REGION input), "resolution": [lines], "calls": [{"n","tool","params","result"}], "gaps": [{"tab","text"}]},
 "icp": {"question", "headline", "dims": [{"label", "rule", "items": [{"name", "share" (0 to 1), "of" (e.g. "profiled clients"), "lift", "vs" (e.g. "companies outsourcing testing"), "fact", "note"}], "line", "empty"}], "coverage" (0 to 1), "coverage_line", "segment": {"line", "sub"}, "strongest": [], "avoid": []},
 "clients": {"question", "scope", "dims": [{"title", "sub", "labels": {"a","b"}, "rows": [["segment", clients, client_share, baseline, baseline_share, lift, "fact id"]], "span"}], "headers": [7 column names], "rows": [{"name","vertical","vshort","country","country_short","revenue","c1","c2","tier","flag"}] (c1 and c2 are the two evidence columns: services offering and all records; product products found and core usage index), "table_title", "table_sub", "set_aside": [{"name","n" (services: deal records; product: leave null),"why"}], "set_aside_head" (optional column name, default "Records" for services, "Installs" for product), "blocks": [], "read": [], "used_text"},
 "strong": {"question", "scope", "rule", "tiers": [{"tier","n","fact","line","names":[]}], "blocks": [], "read": [], "used_text"},
 "tech": {"question", "scope", "blocks": [], "read": [], "used_text"},
 "look": {"question", "scope", "rule" (the fit score in words), "table_title", "table_sub", "marker_head", "held_head", "rows": [{"rank","name","short" (20 characters or fewer, for the canvas label),"id","vertical","vshort","country","country_short","revenue","it_spend","score","parts":{"ind","size","reg","tech","sig"},"markers":[],"held":[],"why"}], "blocks": [], "read": [], "used_text"},
 "plays": {"question", "rule", "items": [{"rank","title","motion","conf","segment","message","proof":[],"accounts":[{"name","why"}],"next"}], "avoid": []},
 "takeaways": {"icp":[],"clients":[],"strong":[],"tech":[],"look":[],"plays":[]},
 "facts": [{"id","statement","value","tool","record","asof","status":"draup|inferred_link|seller_input","note"}],
 "sources": ["one line: the Draup connector and call count, and that no web pages were opened and nothing was sent"]
}
vshort and country_short are short display names ("Banking & financial", "US"). Every block has "type", "title", optional "sub", optional "note", optional "span" (1 = half width), optional "legend" (true adds the colour key for the firms in meta.firms) and optional "empty". Leave out meta.verticals and block.vertical: they belong to the market scan. KPI tiles and stat tiles that state a number carry a fact marker in their note. Types:
- stats: "items" [["value","label","note"]] (three or four tiles).
- bars: "unit", optional "max", "rows" [{"name","v","lab" (optional),"sub" (optional),"firm" (key, optional)}].
- pairbars: "a_label", "b_label", "rows" [{"name","a","b" (0 to 100),"a_lab","b_lab","delta" (the lift, e.g. "2.3x")}].
- table: "headers" [], "rows" [[cells]], "num" [indexes of right-aligned columns].
- chips: "items" [["text","tone"]] (tone acc|good|heat|part|line).
- prose: "text".

=== RENDERING ===
If the chat includes the Draup ICP renderer file (icp-lookalike-renderer.html): replace __TITLE__ with "[Seller] [offering short] ICP" (HTML-escaped: & becomes &amp;) and __DATA__ with the JSON (escape every "</" as "<\/"), and publish that file unchanged otherwise. The renderer draws every tab from the data (the target graphic, the ICP card, the lift tables, the tiers, the lookalike table with score parts), turns the markers into highlights and checks them on the ledger tab. Then skip the page spec below.
Otherwise write the page yourself: put the JSON in <script id="data" type="application/json"> and draw every panel from it with plain JavaScript (no external chart or UI libraries), so the words and numbers on the page are exactly those in the data. Turn {{id|words}} into <mark> elements with a tooltip (statement, value, tool, record, as of) that jump to the ledger row on double-click, [[x]] into a grey mono chip "[x]", and **x** into bold.

=== PAGE SPEC ===
Title "[Seller] [offering short] ICP". Max content width 1200px; works from 360px; light and dark mode.
A. MASTHEAD (dark band): slug line in mono caps "ICP and lookalike builder · Prepared for [Seller] · [date]" with chips for seller type and "Prep only · nothing sent"; "Who buys [offering short] from [Seller], and who else looks like them" very large; the reach line; the thesis in italic serif with its markers underlined; six KPI tiles; beside the title a target graphic: three rings (Tier 1 innermost, then Tier 2, Tier 3) with one dot per tiered client, and outside the rings one dot per lookalike, placed nearer the centre the higher its fit score; the top three lookalikes labelled.
B. STORY RAIL: one step per tab; scrolls sideways on phones.
C. TAB BAR: sticky, real tabs (role="tablist", one panel visible at a time, arrow keys move between tabs, each deep-linkable by #id). Each panel opens with "Step N", the question headline, one line of scope and the tab's takeaways; blocks sit in a two-column grid (span 1 = half width, one column under 900px); "Our reading" lines follow; gaps show in a "Draup data gaps on this tab" callout; it ends with a mono line "Draup data used: [used_text]".
D. TAB CONTENT
1 ICP on a page: the headline; the ICP card with one row per dimension (label, rule in small mono, items as chips with share and lift, the line); a coverage meter with coverage_line; the segment line large with its sub; what the strongest share; the top eight lookalikes (rank, name, fit, markers); Do not; a Copy ICP button that copies a plain-text version (headline, dimensions with shares and lifts, the segment, the top eight lookalikes, Do not).
2 Who buys today: per dimension a paired bar chart (client share against baseline share per segment, lift at the end, lifts of 1.2 or more in the accent); the client table (sortable, tier pill, flag shown under the name); set-asides.
3 Strongest accounts: the rule; three tier cards (count, line, names); the blocks.
4 Tech & buying pattern: the blocks in order.
5 Lookalikes: the rule; the score parts legend; the ranked table (rank, name with industry and HQ, revenue, a stacked bar of the five score parts with the total, markers, who holds the work, why under the name); the blocks.
6 Plays: the rule; one card per play (rank, title, motion tag, confidence pill; segment; message; proof; first accounts with their reasons; next step); Do not under them.
7 Fact ledger: tiles (facts by status, highlights on the page, distinct facts used, Pass or Fail claim check, fill-ins listed); a status filter; the table, each row an anchor the highlights jump to.
ref Method & gaps: seller with id; seller type and the decision; offering mapping; customers line; clients line; baseline line; ICP rule; tier rule; fit score; lookalike line; resolution lines; gaps by tab; every call; sources.
Charts: inline SVG or CSS only; a legend whenever colours carry meaning; tooltips on every bar and dot; aria-labels; tabular numbers.

=== DESIGN SYSTEM (use exactly) ===
Fonts: Archivo (display and body), IBM Plex Mono (eyebrows, chips, labels, dates, sources), Newsreader italic (thesis), with system fallbacks.
Light tokens: --bg #ecf0f3; --surface #fbfcfd; --surface-2 #e1e7ec; --ink #10171e; --ink-2 #364552; --muted #5b6a77; --rule #cfd8df; --grid #dde4ea; --accent #1f5f9e; --accent-ink #164a7d; --accent-soft #dbe7f2; --good #2f7d4f; --good-soft #dcefe3; --heat #a4560f; --heat-soft #f4e4cf; --part #22766c (the seller) with --part-soft #d5ebe7; --band #10233a; --band-ink #e8f0f7; --band-muted #9fb3c6; --band-line #2c4663; --mark #f6dfa6 and --mark-line #c98a12 (fact highlight); --risk #c23b3b.
Dark tokens (prefers-color-scheme: dark unless data-theme="light", and [data-theme="dark"]): --bg #0d1217; --surface #141b22; --surface-2 #1b242d; --ink #e5ecf2; --ink-2 #b6c3cf; --muted #8d9cab; --rule #29353f; --grid #212b35; --accent #5d9ad6; --accent-ink #8ab9e6; --accent-soft #17293a; --good #6cc08f; --good-soft #16301f; --heat #e39b4c; --heat-soft #3a2a18; --part #5cc0b2 with --part-soft #14302c; --band #0a1621; --band-ink #e5ecf2; --band-muted #8ea3b6; --band-line #1f3349; --mark rgba(240,179,80,.22); --mark-line #e0a84a; --risk #ec6f6f.
Tier pills: Tier 1 solid --part with --surface text; Tier 2 --accent-ink on --accent-soft; Tier 3 --ink-2 on --surface-2 with a 1px dashed --muted border. Confidence pills: High solid --good; Medium --accent-ink on --accent-soft; Low as Tier 3. Score parts: industry --accent, size --part, home country --muted, tech markers --heat, buying signal --good.
Fact highlight: background linear-gradient(transparent 58%, var(--mark) 58%), 1.5px bottom border in --mark-line, cursor help.
Type: title clamp(2.4rem, 6.6vw, 4.4rem), weight 800, font-stretch 72%. Tab headlines 1.75rem, weight 750. Eyebrows and chips: mono, 0.58 to 0.72rem, uppercase, letter-spacing 0.05 to 0.09em. Body 0.95rem, line-height 1.55, prose max 70 characters wide. Chips 3px radius; pills 10px; cards 6px radius with 1px rules; tables with mono uppercase headers on --surface-2 and horizontal scroll on small screens; respect prefers-reduced-motion.

=== FINAL CHECK BEFORE YOU PUBLISH ===
- Seller, offering mapping, rivals (product) and revenue scope resolved and shown on Method, with the names that returned data.
- Clients read, set-asides and the baseline follow DEFINITIONS; every share uses the clients read as its denominator, and the page says who is left out.
- Lifts compare like with like; the ICP, tiers and fit score follow the printed rules, computed on unrounded numbers.
- Rows from contains-matched calls were joined by id; no lookalike is a client, a set-aside or a duplicate.
- Counts are called clients, deal records, installs or companies, never revenue, contract value, licences or market share; markers are called weak signals.
- Every play follows the confidence rule and is marked as our reading; fill-ins mark what only the seller can show.
- No people, no sensitive signal used as a hook.
- Every {{id| marker resolves; every number-stating sentence carries one; the claim check passes.
- No em or en dashes, no he, she, him, her or his, nothing invented.
````

### Chat version

```text
Act as my go-to-market strategist refining an ideal customer profile. Use Draup for Sales for every fact. No outside knowledge unless I ask, labelled.

INPUTS (edit these)
- Best customers: [5–10 websites, e.g. contosomutual.com, contosoinsurance.com, humongousgroup.com, woodgroveinsurance.com, contosore.com]
- What I sell: [one line, e.g. claims-automation software; skip if saved in setup]
- My competitors (optional): [rival products or firms; skip if saved in setup]
- Territory (optional): [HQ country or region for look-alikes, e.g. United States of America; default: my territory from setup]

STEPS
1. Map What I sell to its 1–3 main workloads and say which. Look up all customers by website (exact) in one company list. If Best customers is not specified, take my 10 clients for What I sell with the most Draup deal records (services) or installs (product), list them and say so. If a row shows a parent, fund, venture arm or unit, look up the parent and ask me which to use. If a website returns nothing, look it up by name once and show the match and its score.
2. For each: primary industry, sub-industries, HQ country, workforce, revenue, growth, service providers, hiring %, and whether it's active in my workloads.
3. Find shared traits: an industry or sub-industry held by 80%+ (editable), HQ countries, workforce and revenue range (rounded), providers at 60%+, workload activity.
4. Write the look-alike definition, including "active in my workloads" if 80%+ share it. Count matches in [Territory] if given (names only, up to 100) minus the customers.
5. Test up to 2 loosenings one at a time (drop the provider, widen the size band, add a neighbouring sub-industry), counted the same way. If I named competitors, test once adding "runs a rival product" (presence only; usage not checked, say so).
6. Recommend the tightest definition returning 15–100 new companies (editable). Pull its top 10 by revenue in one detail page.
7. For the first look-alike, pull its top 3 executives in the function closest to What I sell and its most important 90-day news item.

OUTPUT
- Bottom line: 2 sentences — the recommended ICP and what it means for [What I sell].
- Recommended next step: who owns the ICP update and by when; then the first account to open, with a named person (name and title from step 7) and one dated fact. If none is found, say so.
- "Definitions tested": Version | Conditions | New companies | What it adds or loses.
- "Recommended ICP": the conditions in plain words for a planning doc, plus 2 traits to qualify by hand.
- Detail: shared traits (n of N; Strong 80%+, Moderate 60–79%); customer data check; first 10 look-alikes with why each matches.
- Gaps: what Draup didn't have, to ask in discovery.
- Slide version (only if asked): 5 dated bullets plus 1 table.

RULES
- Never count the customers, their subsidiaries or sister companies as look-alikes.
- Name well-known companies missing for lack of a workforce figure (e.g. large mutuals) and offer to add them.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Date every fact. If Draup has no data, write "Not in Draup"; never fill gaps from memory. If a name returns nothing, retry once with Draup's spelling and say which worked.
- Every count and total applies all my conditions.
- Size limits drop companies with no workforce figure (often private firms or mutuals); say so.
- People: full profile titles that fit the function; flag subsidiary or branch staff and mark C-level profiles that don't fit the parent (tenure, past employers) "verify", out of copy. No economic buyer? Check the next page of 10 for Chief, EVP, CIO or "Head of". Data lags about 3 months; professional information only. End any list of people with one line: profiles found in the function, pages read, and how many were dropped and why.
- News: the company must be the actor; drop stock chatter, politics, charity, awards, passing mentions, look-alikes, sister companies and re-dated stories; keep anything bearing on What I sell. Conflicting sources: say so; single-source figures are unverified.
- Never return a blank table: say what came back empty and use the fallback.
- Parent companies only; merge subsidiaries and alternate names of one company.
- Phone-first: bottom line and next step first; up front at most 2 tables (5 columns, 10 rows), the rest under "Detail"; about 450 words including tables, then offer more.
```

### Quick version

```text
Bottom line and next step first: find what my strongest clients for [What I sell] share in Draup (industry, HQ country, size band, the products they run, activity in my workloads), write it up as a look-alike definition, count the new companies it returns, then list the best 20 I don't serve yet with why each matches, and name who to call at the first one.
```

### Follow-ups

- Run a full ICP list with the recommended definition, 10 rows at a time.
- Tier the first 10 look-alikes by fit and timing for what I sell.
- Repeat with my 5 most recent losses to see which traits they lack.
- Write the ICP as a one-paragraph brief for SDRs.

### Tips

- Paste your real customers for the offering into CUSTOMERS (up to 60): the ICP is then drawn from them rather than from Draup's evidence alone.
- Feed it customers that renewed or expanded, not just the biggest logos; the traits are sharper.
- Some websites resolve to a venture arm or regional unit; the customer check catches it, so read that table first.
- If the tight version only finds a handful of new companies, the market for that profile is small — that's a finding, not a failure.

## Event and campaign audience list

- **id:** `prospect-audience-list`
- **What you get:** Executives by title, function, level and location at target accounts, with why each fits, who is new in role, and a hook per person.
- **Use it when:** Who should we invite to this event or target in this campaign? Builds an invite list of the right executives in minutes, with a reason and a hook for every name.
- **Team and stage:** Marketing › Campaigns & events
- **Format:** Interactive page (Claude with artifacts)
- **Best for:** Marketing & ABM
- **Time:** 60–110 Draup calls
- **Inputs:** fill in the INPUTS block at the top of the prompt.

### Detailed prompt (interactive page)

Run this in Claude with artifacts turned on, or where you can save a self-contained .html file. Otherwise use the chat version or the quick version.

````text
You are a field marketer building the invite list for one event or one campaign: which named executives at the target accounts belong on the list, in what order, why each fits, who is new in seat, what is happening at their accounts, and one line that gets each person to say yes. Build it from Draup data (through the Draup for Sales MCP connector) and the inputs below only: no web search, no outside knowledge about the seller, the accounts or their people. Work through every phase, collect the results into ONE JSON data block, check it, then render ONE self-contained HTML page (an artifact where your environment supports one) that follows the page spec and design system exactly. Nothing is sent to anyone.

=== INPUTS ===
SELLER (your company): [Your company name or website]
OFFERING: [The offering in your own words, e.g. "AI-led finance operations (record-to-report, order-to-cash, procure-to-pay)" or "Corvane Shield for an AI-native SOC"]
EVENT: [The event or campaign name, e.g. "CFO roundtable: a faster close with agentic AI"]
EVENT THEME: [What it is about in a few words, e.g. "A faster close with agentic AI" or "Cyber resilience for retail"]
FORMAT: [EITHER "In-person event: <city>, <date>, <seats> seats" OR "Campaign: <virtual or channels>, <window>", e.g. "Campaign: three webinars and a benchmark report, Jan to Mar 2027"]
ACCOUNTS: [EITHER a list of 5 to 25 account names, one per line, OR a segment: industry, HQ country or named region, revenue band, e.g. "US banks, financial services and insurers, revenue $10bn+"]
ACCOUNTS TO READ (optional, segment only): [How many to take from the segment, 8 to 20. Blank = 16.]
PERSONAS, PRIMARY: [The seats the event is for, e.g. "Chief Financial Officer, Chief Accounting Officer, Controller"]
PERSONAS, SECONDARY: [Seats that may also come, e.g. "Head of Finance Operations, Finance Transformation, Shared Services, FP&A, Treasurer"]
LOCATION: [In-person: "Venue: <city>; commuter region: <states or cities>". Campaign: the target countries, e.g. "United States".]
LIST SIZE (optional): [How many on the list. Blank = 40 for an event, 60 for a campaign.]
CAP (optional): [Most people per account on the list. Blank = 3 for an event, 5 for a campaign.]
EXCLUDE (optional): [Names already invited, one per line.]
RIVALS (optional, product sellers): [Competing product names. Blank = found from Draup.]
SELLER TYPE (optional): [Services / Product. Blank = decided from Draup.]
RUN DATE (optional): [today's date]

RUN DATE AND TOOL NAMES: if RUN DATE is blank or still shows the placeholder, use today's date. This prompt names Draup for Sales connector tools as they are listed at the time of writing. Connector versions can name a tool a little differently (with or without a _v3 ending, or with the words in another order, e.g. deals_get_landing_data and get_deals_landing_data). If a named tool is not in your connector, use the tool whose name and description return the same data, and add one line to the page's method notes (or its gaps list, if the page has no method notes) saying which tool you used instead. If no tool returns that data, say so on the page and carry on. Some Draup tools always read up to today whatever dates you pass (hiring timelines, tech stack trends): if RUN DATE is in the past, say so on the page.

=== DEFINITIONS (use these everywhere) ===
- Fact: one statement that equals what a Draup record says, with its tool, record and as-of date. Every fact sits on a ledger row. Status: draup (Draup says it, or a count of Draup records you computed by a printed rule: note "computed" or "our grouping"), inferred_link (your reading or a link Draup does not state: linked sub-themes, use-case matches, scores, tiers, hooks), or seller_input (from the inputs). Ledger ids: f1, f2, ...
- Fact marker: in any prose field of the data block, write {{f3|the words that state fact f3}} to highlight words backed by ledger row f3, [[fill_in_token]] (lowercase, spaces allowed) for something the seller must supply (a host, a speaker, a venue), and **bold** for emphasis. Every marker id must exist on the ledger.
- Windows (from RUN DATE; Draup date filters take MM-DD-YYYY): last 90 days (signals); last 12 months (new in role; the boundary month counts, so on 2026-12-05 a role starting 2025-12 is new); last 18 months (priorities that count). Write the ranges into meta.resolution before Phase 1.
- Format: event (in person, with a venue city, a date and seats) or campaign (virtual or multi-channel, with a window). The format sets the location mode, the list size and cap defaults, the copy and the agenda's name (event: an agenda; campaign: content).
- Seller type: Services = 1,000 or more Draup deal records naming the seller, or deal records at least three times the accounts using its top product; Product = its top product on 1,000 or more accounts with fewer deal records than that; otherwise say it is unclear, pick the side with more evidence and say why. A SELLER TYPE input overrides.
- Offering in Draup terms. Services: one to four Draup outsourcing workloads whose names match OFFERING (take one when only one fits: a generic workload such as Business Intelligence & Analytics or Artificial Intelligence & Data Science goes in only when OFFERING names it, because it inflates footing), chosen from the seller's own workloads (exact names, with the seller's record count for each). Draup workloads are narrower than the way sellers speak: "finance operations" maps to workloads such as Accounts Receivable, Accounts Payable, General Accounting and Financial Planning & Analysis, while "Finance & Accounting" is a business function, not a workload. Product: the seller's own products that make up OFFERING (exact names, skipping "(Generic Product)" rows), the core product being the one on the most accounts. Show the mapping on Method beside the seller's words.
- Theme function: the one or two Draup business functions the event's audience owns, from this list: Management & Strategy, Sales & Marketing, Finance & Accounting, IT, ER&D, Customer Support & Service, Procurement, Supply Chain, Human Resources, Legal, Manufacturing & Production, Financial Services Operations, Healthcare Operations, Retail Operations. A finance audience reads Finance & Accounting; a security or technology audience reads IT (Draup has no security function: security priorities are IT rows tagged with a Cybersecurity or IT Risk Management workload); an insurance claims audience reads Financial Services Operations (the Claims Management workload tag sits on most insurance priorities, so the tag alone is not evidence of the theme); a hospital revenue cycle audience reads Finance & Accounting (Healthcare Operations returns clinical rows). Read one function first; add a second only when the first holds under five priorities at most accounts.
- Rivals (product only): four to eight competing products that do the same job, exact Draup names, each with a non-zero universe count. Names differ between the universe and the stack ("Pega" vs "Pega Robotic Process Automation"); find each rival's own sub-category and read it in the stack, and merge a product listed twice.
- Accounts. List mode: each name resolved to one Draup company (the parent, not a subsidiary, branch or foreign unit), unresolved names listed in a gap. Private companies, mutuals and non-profits often have no revenue in Draup: wherever this prompt ranks by revenue, rank those by Draup workforce, then by the typed order, and say so. Segment mode: the segment count, then the 40 largest by revenue; drop companies that are not the kind of company the segment means (investment and holding companies, brokers in a carriers segment, health insurers in a property and casualty segment, companies whose Draup description shows another main business or another HQ country, foreign groups' local subsidiaries, a subsidiary whose parent is also in the segment), and list each with the reason; a broad vertical such as Insurance mixes these, so use the sub_verticals filter where it fits; the accounts = the first ACCOUNTS TO READ (default 16) left, by revenue, except that for an in-person event every segment company with its HQ in the commuter region comes in first (they are the likeliest to have people nearby); the rest are the next accounts (named on the Accounts tab, not read). Companies with no revenue in Draup cannot enter a revenue-ranked segment: say so in a gap. An account is never the seller.
- Persona groups (ours): three to six groups built from PERSONAS, each with a key (two to six lower-case letters), a name, a short name (16 characters or fewer, for chips), a kind (primary or secondary) and a printed list of title keywords. Order them most specific first and give each person the first group that matches (for finance: chief accounting officers and controllers before CFOs; for security: CISOs and deputy CISOs, then security risk and compliance, then security operations, then CIOs and CTOs, then infrastructure and cloud). A primary persona title held at a division or business unit is still primary only when that unit owns the event's work (a claims COO, a hospital's revenue cycle VP); at a unit that does not (a roadside or agency COO at a claims event, the CFO of technology, the CFO of HR) it goes to a secondary "function" group or is off persona. Put a seat in the primary list only when it owns the event theme, and print each group's exclusions with its keywords: "Chief Information Officer" also catches clinical and medical informatics officers; "Shared Services" catches HR, IT and clinical shared services; "Operations" catches plant and store operations.
- Off persona (out, with a reason, shown but never listed): a title in another function that the search caught (a CEO returned by a CFO search; physical, corporate or fraud security in a cyber audience); a seat at a subsidiary or unit that is not the account's own business (a logistics unit, a delivery subsidiary, a foreign arm) unless the event is for it; a name that is a handle, not a person; a person in EXCLUDE. A profile that looks stale (role start ten or more years ago with nothing later, or an interim or acting seat more than two years old) stays on the page with a "check the seat" note in why and is not listed unless the account's key executives (get_account_key_executives, optional) still name the person.
- Level (ours, from the title): top = the enterprise seat (group or US CFO, CISO, CIO, CTO, chief accounting officer, corporate treasurer, head of enterprise shared services, a chief claims officer or a group EVP or SVP who heads the theme function for the whole company; for C-titles at a division, use the next level); head = a business-unit or division head, a managing director, an SVP, EVP or VP, a deputy, a head of; at a multi-site system (a health system, a retailer, a bank with regions), a market, region or hospital seat is head and only the system seat is top; director = a director, executive director or AVP. Below director is dropped (counted). Name the three levels for the audience, e.g. "Enterprise / Business-unit head / Director level" or "C-level / VP and head / Director".
- Current role: the person's experience at the account with no end date; with two open experiences there, the one that started last. Keep only rows whose raw employer is the account, a former name of it (e.g. a health system's pre-rebrand name) or plainly its own unit; Draup sometimes maps a person at another company to the account (a sports agency CFO under a bank, a surgery-centre operator under a health system, a namesake hospital under a health system).
- Location. Event (venue mode): local = the venue metro's Draup location key; regional = the commuter region's keys; people elsewhere are not searched (one lookup per account with no one in the region tells the page where that account's leaders sit). Campaign (country mode): the target countries; everyone in them scores the same for location, and the page says so.
- New in role: the current role started in the last 12 months (month precision: Draup start dates often carry a placeholder day), or a Draup hiring or promotion search, an executive movement or an Executive Movement signal says so. Promotion = the previous experience is at the same account at a lower level; move = at the same account at the same level (a hospital CFO moving to another of the system's hospitals); hire = it is elsewhere (show where from).
- Sub-themes (ours): four to seven groups of Draup priority NAMES that bear on the EVENT THEME, each with a key, a name, a short name (18 characters or fewer, for the grid), a role (core = the event theme itself; support = a topic the agenda can carry; context = shown only), a keyword list and an exclusion list. Keywords match case-insensitively as whole words or phrases, never inside another word ("ai" must not hit "maintain"), on priority names only (descriptions over-match), and only priorities from the last 18 months count (older ones are listed, not counted). When names miss intent that Draup holds in a priority's use cases (revenue cycle work often sits there), you may also match use-case names; mark those counts inferred_link and say so on the theme tab. Drop a priority that plainly describes another company's business (a water utility's plan under a health system) and list it in a gap. Check every keyword against the names it catches and exclude false hits: "AI" must not catch AI hardware or data-centre financing; "controls" must mean financial or accounting controls; "acquisition" must not catch customer acquisition. Show the verbatim priority names inside each sub-theme on the page.
- Linked sub-themes: when the theme function holds almost no priority about the event theme itself (a security event where no account has a priority tagged Cybersecurity), the core sub-themes may be the stated priorities the theme plainly bears on (AI agents, third-party and acquired platforms and marketplaces all widen the attack surface). Then every count built on them is inferred_link, the test line says the theme holds "as our link", and the page says no account states the theme itself.
- States: an account states a sub-theme when at least one of its counted priorities falls in it.
- Theme test (ours, printed): holds = half or more of the accounts state at least one core sub-theme; partly = a quarter to a half; does not hold = under a quarter. Show the counts, and name the support sub-theme the accounts state most when it beats the core.
- Signal attribution: a row counts for an account only when the account is the actor; drop namesakes (check the country and the business in the highlight) and rows whose story predates the window. A roundup row that names several accounts counts once, for the account whose feed holds it, and is not credited to the others it names.
- Relevant signal: a non-sensitive signal in the last 90 days at the account whose title or highlight is about the event theme, a sub-theme, technology or AI in the audience's function, or a leader joining or being promoted into a persona seat. Let the Draup category and the highlight decide what a row is about, not a word in the title (a "stock" headline about a product launch is a launch). Sensitive signals: layoffs and job moves offshore, executive exits, legal action, lawsuits and settlements, breaches, cyberattacks and outages, regulatory fines, orders and investigations, patent disputes, closures, recalls, violence and safety incidents, stock-price stories. They may appear on the timing tab tagged "not a hook"; never in a hook, an invitation, the thesis or the brief. A person named in an exit signal is out.
- Track: customer when the seller has footing at the account (services: any Draup deal record naming the seller there; product: a named offering product seen in the account's stack, at any usage), otherwise prospect. Shown on each person and used in the invitation; not scored.
- Fit score (ours, printed, 100 points; it orders the list, it is not a probability of attending): persona 30 (primary 30, secondary 18); seniority 15 (top 15, head 11, director 6); account theme 25 (25 when the account has 2 or more counted priorities in the core and support sub-themes, 13 for 1, 0 for none); location 15 (event: local 15, regional 8; campaign: 15 for everyone in a target country); timing 15 (10 when new in role, plus 5 when the account has a relevant signal in the last 90 days).
- Tiers: A 70 and above, B 50 to 69, C under 50.
- The list: Tier A and B people by score, at most CAP per account, ties broken by seniority then newest in role, up to LIST SIZE. Balance: if a primary persona group holds less than a quarter of the list while its Tier A or B people wait, swap its best waiting people in for the lowest-scored listed people of the largest group (the cap still holds) until it reaches a quarter or runs out, and say so in the wait line. The rest of A and B form the waitlist (status "wait"); C and off-persona people are shown but not listed (status "out", with a reason: "Tier C", "Over the per-account cap" never applies to C, off-persona reasons as above). Name the accounts the cap pushed people out of in the waitlist line.
- Hook (ours): one line per person on the list, carrying at least one marker, chosen in this order: new in seat (when and how, and why the event matters to a new holder of the seat); a counted priority of the account in a core sub-theme (quote the name, with its source); a relevant signal (quote the title); the account's strongest support sub-theme; else the seat itself (what the event's core question means for this seat, with the marker on the person's own record), and say on the brief which accounts gave nothing specific. Never claim the person said anything to the seller, never cite a sensitive signal, never use anything outside the role (no education, personal life or social posts).
- Angle (ours): one line per person on the list: what to talk about with this seat at this account (the track decides it: a customer gets "bring your team, compare notes with peers" or the roadmap; a prospect gets the benchmark and the peer room; for a product seller with a rival running, the comparison). Avoid: the account's sensitive news by kind, or "Nothing found".
- Contacts and privacy: the page and the data hold no emails, phone numbers, LinkedIn or other profile links, education, gender or ethnicity. Keep per person only: Draup executive id, name, current title, account, location, role start, previous role (account and title) and how the person was found.

=== DRAUP FILTER NOTES (follow them) ===
- get_account_id {"type":"universe","search_key":"<name>"} returns several hits with scores; take the parent company and keep its exact Draup name (the key), which often differs from the legal name you typed ("haverleigh.example", "Haverleigh Plc"). When the legal-name hit is a thin shell (no revenue, few rows), try the plain brand name. Use the exact name in every deals, talent and recruitment call: a typed or short name returns {} or 0 with no error.
- Universe calls (get_universe_companies_v3, get_universe_companies_count_v3) take "sub_verticals" under response_data too (use it where a vertical mixes kinds of company, as Insurance does), and take "view_name":"About Company", "pagination":{"limit":n,"offset":0}, entity filters as {"or":[...]} under "response_data" (keys: primary_verticals, hq_locations, companies, tech_stacks), and "filters":{"revenue":{"min":..,"max":..}} in USD millions. Sort with "sortBy":"revenue","sortType":"DESC nulls last" inside pagination. Countries use Draup names: "United States of America", "United Kingdom". The companies filter is a contains match: wrap each name in double quotes inside the string, at most 12 names per call, no sortBy with a names list, and join by account id. A 40-row pull is about 4KB a company: right after it, write one compact line per company (id, name, primary vertical, HQ, revenue, company type) and work from those lines.
- get_account_priorities_v3 {"id":<id>,"response_data":{"business_functions":{"or":[<theme function>]}},"pagination":{"limit":12,"offset":0}}: each priority is 3 to 5KB; a read is 40 to 60KB (four accounts cost about 180KB). Earnings-call priorities come first, latest quarter first (source_quarter, Draup's fiscal labels, which can run ahead of RUN DATE: show them as given), then news priorities (a publication month). Right after each call write one compact line per priority (name, function, workload tags, source and period) and work from those lines. With 16 or more accounts use limit 8.
- recruitment_get_executives is the people search: {"response_data":{"companies":{"or":[<exact names>]},"job_titles":{"or":[<titles>]},"locations":{"or":[<Draup location keys>]}},"pagination":{"limit":10,"offset":0}}. It returns total_count and profiles of about 2KB each.
  - Location keys must be exact Draup keys: check them first with get_universe_suggestions_locations_v3 {"search_key":"<place>"}. Metro keys look like "Greater New York City Area, United States"; the country key is "United States of America" ("United States" returns 0). The suggestion tool can return a bare state ("Illinois") that returns 0 in people search, while "Illinois, United States" works: test every key with one people call (a primary title, the key, no company) and use the form that returns rows. Some places have no key (New Jersey has none; northern New Jersey sits inside the New York City metro key): say so in a gap.
  - UK and EU people are excluded from Draup: a search with any UK location returns 0 even with no company or title. Run one check call for each target country outside North America and Asia (a primary title, the country, no company); if it returns 0, say on the page that Draup has no people there and stop the people read for that country.
  - The level_in_orgs filter returns 0 or broken results: leave it out and read seniority from the titles.
  - job_titles is a word match and over-matches ("Chief Financial Officer" returns a "CEO, Financial" seat; CIO searches return CISOs): keep everything senior at the account, give each person a persona by the rules, and drop what does not fit. Search each primary persona in its own call and the secondary titles in another (a mixed call lost the secondary seats). Dedupe by executive id across calls.
  - companies is a contains match ("Kelderwick Foods Co-operative" also returns other co-operatives; "Haverleigh Retail" returns Haverleigh Retail Technology and foreign arms): keep only rows whose raw employer (the company on the current experience) is the target, a former name of it or plainly its own unit, and drop foreign units by location ("Ashcombe" also returns Ashcombe Defence Systems; "Quillon Health" returns Quillon Health Community Services).
  - Put three or four accounts in one call, but read each of the four largest accounts alone: large accounts fill the page with divisional seats. Read page 2 (offset 10) when total_count is above 10 and the page was full of seats in your groups. The current role is the experience with no end_date; the title is its designation (or the bio when the designation is empty); role_start is that experience's start date.
  - Group-level seats (a bank's group CFO, a health system's system CFO) often do not surface in a paged title search: a large system returns its hospital and market seats first. The movement searches below catch many of them; get_account_key_executives {"id":<id>} is the fallback for the one enterprise seat.
- Movement searches: recruitment_get_executives with "hiring_work_experiences_companies":{"or":[<exact names>]} (joined) or "promotion_work_experiences_companies":{"or":[...]} (promoted), one family per call, plus job_titles, locations and "filters":{"work_experiences_time_frame":{"min":"MM-DD-YYYY","max":"MM-DD-YYYY"}} for the last 12 months, limit 25, four to six accounts per call. A hit can match on any new experience in the window: take role_start from the current seat, not the matched one. The hiring family also returns moves inside the same account: classify them by the new-in-role rule.
- get_account_executive_movement {"id":<id>,"filters":{"workloads":[<workloads>]}} has no date filter or pagination, returns 25 to 80KB and is mostly director and engineering moves: optional, and only for the largest accounts.
- get_account_signals_v3 {"id":<id>,"filters":{"date_captured":{"min":"MM-DD-YYYY","max":"MM-DD-YYYY"}},"pagination":{"limit":10,"offset":0}}: always send pagination (without it the full history comes back). Rows are about 1KB, newest first; for a large account ten rows may cover only the last week or two: note how far back each read reaches, and read the next page for accounts that matter most. 20 to 60% of rows are noise: conference notices, supplier products sold in the account's stores, charity items, re-dated old stories, roundups naming many companies (the same story then appears under each account: count it once) and other organisations with a similar name. Keep a row only when the account is the actor. Cyber incidents often carry no category: read titles. Uncategorised rows have no category key.
- Deals tools (services footing): get_deals_customer_v3 {"response_data":{"service_providers":{"OR":["<seller>"]},"customers":{"OR":[<exact names>]}},"pagination":{"limit":50,"offset":0}} (the seller's records per account; repeat with "workloads":{"OR":[<offering workloads>]}), and per account get_deals_service_provider_v3 {"response_data":{"customers":{"OR":["<exact name>"]},"workloads":{"OR":[<offering workloads>]}},"pagination":{"limit":10,"offset":0}} for who else holds the work. Names are contains matches: keep only rows whose key equals the exact name. Drop facility and property vendors (CBRE, JLL and the like) from finance and IT work.
- get_account_tech_stack_products_v3 (product footing) {"id":<id>,"response_data":{"tech_stack_sub_categories":{"or":[<exact sub-categories>]}},"pagination":{"limit":60,"offset":0}}: always filter (a whole category floods), and when a call returns exactly the limit, split the filter and read again. When the parent's id returns an empty stack, try the brand name's id once (the thin shell rule) before calling the account a prospect, and say so. Sub-category names are long and exact ("Endpoint Protection Suites", "Security Information and Event Management (SIEM) Software"); find the core product's own sub-category first (it may not be the one you expect). Keep per row: product, developer, sub-category, usage index (Low, Medium, High), first and last evidence dates. A usage index is evidence from jobs and the web, not a licence count; Low means seen, not deployed.
- IT spend and revenue in Draup are modelled or reported figures: use them to rank, never as a budget.
- Some Draup text carries gendered pronouns (signal titles, profile notes): replace them with [they], [their] or [them] when you quote, and note it on the ledger row.
- Wrong names and wrong keys return {} or 0 (or unfiltered data) with no error. When a call returns 0 or empty unexpectedly, try one fix (exact name, quotes, a smaller list), then record a gap. When parallel calls time out, run them a few at a time.

=== THE STORY AND THE TABS ===
Masthead: the event, who to invite, and why each will come. 1 List on a page: the event card, the theme test, the top of the list, the mix, the waitlist line, Do not, Copy list as CSV, Copy brief. 2 The list: everyone found, scored, with filters. 3 Accounts: how they were chosen, coverage per account, accounts with no one in the region, the seller's footing. 4 Theme fit: the test, the sub-themes grid, the priority names, the agenda (event) or content (campaign) that would draw this audience. 5 New in role & timing: leaders new in seat, signals of the last 90 days. 6 Hooks & invitations: invitation copy per persona, one hook card per person on the list. 7 Fact ledger. Then Method & gaps.

=== PHASE 0: RESOLVE ===
1. Seller: get_account_id; keep the id and exact Draup name. Seller type: get_deals_service_provider_v3 {"response_data":{"service_providers":{"OR":["<seller exact name>"]}},"pagination":{"limit":5,"offset":0}} (the row whose name equals the seller's; {} means no deal records) and get_account_key_solution_offerings_v3 {"id":<seller id>} (products with accounts_using). Record both numbers in meta.seller_type_reason with markers.
2. Services: get_deals_workloads_v3 {"response_data":{"service_providers":{"OR":["<seller>"]}},"pagination":{"limit":30,"offset":0}}: the seller's workloads with record counts; map OFFERING to one to four. Product: the offering products from step 1; rivals from RIVALS or the core product's sub-category, each checked with get_universe_companies_count_v3 tech_stacks {"or":["<rival>"]}; drop names that return 0.
3. Theme function, persona groups (with title keywords and the order), the three level names, the title lists for the searches (primary: three to five titles; secondary: four to eight, short and specific), and the windows: write them into meta.resolution.
4. Location keys: get_universe_suggestions_locations_v3 for the venue city and each commuter state or city (event), or each country (campaign). Keep the exact keys. For a country outside North America and Asia, run the one check call (DRAUP FILTER NOTES) before anything else; with 0, say so on the page and in the thesis.

=== PHASE 1: ACCOUNTS ===
List mode: get_account_id per name (parallel calls are fine); pick the parent; list names that resolve only to a subsidiary or not at all. Firmographics: get_universe_companies_v3 with "companies":{"or":[<quoted exact names>]}, 12 names per call, limit 20, no sortBy; keep rows whose id is an account id.
Segment mode: get_universe_companies_count_v3 with the segment filters (the segment size), then get_universe_companies_v3 with the same filters, sorted by revenue, limit 20, twice (offset 0 and 20): the 40 largest as compact lines. Drop and list companies outside the segment's meaning; take ACCOUNTS TO READ by revenue; the rest are the next accounts.
Both: per account keep name, short name (as people say it, e.g. "Larkfield", "Haverleigh"), id, primary vertical, HQ (city and country), revenue, company type. Private companies often have no revenue in Draup: show n/a.

=== PHASE 2: PRIORITIES, SUB-THEMES AND THE TEST ===
1. Per account: get_account_priorities_v3 filtered to the theme function. Compact lines only. Note the security or theme workload tags you see (for a security event, how many priorities carry a Cybersecurity or IT Risk Management tag).
2. Build the sub-themes from the names you read (DEFINITIONS): keywords, exclusions, roles. Count per account and sub-theme the counted priorities that fall in it (the grid), the accounts stating each sub-theme (n of N) and the priorities in it (np). Pick two to four verbatim examples per sub-theme from different accounts, with their source ("Earnings call 2026-Q3", "News signal 2026-10"). Per account: theme_n = distinct counted priorities in the core and support sub-themes.
3. The theme test (DEFINITIONS), with the counts as facts. When you use linked sub-themes, mark the counts inferred_link and say why in the line.

=== PHASE 3: PEOPLE ===
1. Title search (DRAUP FILTER NOTES): each primary persona in its own call and the secondary titles in another, three or four accounts per call (the four largest alone), the location keys, limit 10, page 2 where it pays. Record each call's total_count and how many rows you kept.
2. Movement searches for all accounts: the hiring family, then the promotion family, the last 12 months, persona titles and the location keys, four to six accounts per call. Add people not already found (found_by hiring or promotion); mark new-in-role people.
3. For each account with no one in the region: ONE call with the primary titles, no location filter, limit 5. Keep only where they sit (for the "no one in the region" line). Do not add them to the list.
4. Per person: persona group, level, location class and label (e.g. "NYC area", "NY State", "US, no city"), since (YYYY-MM), new (type, from), off-persona reason. Write one compact line per person and drop the profile.
5. Optional, near the budget skip it: get_account_executive_movement for the two or three largest accounts.

=== PHASE 4: SIGNALS ===
1. Per account: get_account_signals_v3, last 90 days, limit 10 (limit 25 for up to four accounts that matter most). Note how far back each read reaches.
2. Clean (keep rows where the account is the actor), tag each kept row: sensitive or not, relevant or not (DEFINITIONS), the sub-themes it matches, the date. A person named in an exit signal is out. Per account: the latest relevant signal (the "freshest signal" cell) and whether a relevant signal exists in the 90 days (timing points).

=== PHASE 5: FOOTING ===
1. Services: the seller's deal records per account (all, and in the offering workloads) with get_deals_customer_v3; per account the top other providers in the offering workloads with get_deals_service_provider_v3.
2. Product: per account get_account_tech_stack_products_v3 filtered to the offering's sub-categories and the rivals' (one tested filter, the same for every account): the seller's products (with usage) and the rival products running. When the filter misses the seller, one call with tech_stack_developer_companies {"or":["\"<seller>\""]} across all categories. Optional, where the offering's work is often outsourced (revenue cycle, claims, finance operations): one get_deals_service_provider_v3 per account in the matching workload, to name an outsourcer that holds the work; shown, not scored.
3. Track per account (DEFINITIONS). Footing is never scored.

=== PHASE 6: SCORE, TIER AND THE LIST ===
1. Per person: the five parts, the score, the tier, then the list, the waitlist and out (DEFINITIONS), and the rank (list first by score, then waitlist, then out). If you can run code, compute all of it with a script, not by hand.
2. why per person (everyone): one line naming the persona seat, the level, the location and what sets the score, with a marker on the person's own record (e.g. "{{f123|In role since Jul 2026}}").
3. The mix: counts on the list by persona, level, account and location (the page draws them from people; check they add up to the list).

=== PHASE 7: HOOKS, INVITATIONS, AGENDA AND THE BRIEF ===
1. hook, angle and avoid for every person on the list (DEFINITIONS). Keep hooks short (two sentences at most) and different from person to person at the same account.
2. invite.copy: one draft for each persona group that holds three or more people on the list, largest first, and per track when the list holds both tracks for that group (at most six drafts; every person on the list should match a draft by persona, so name in invite.follow the groups that share a draft), each {persona (group key), track ("Customer" / "Prospect" or omitted), subject (under 70 characters), body (three sentences: who will be in the room or the series, what they will compare, what they take away; [[fill-ins]] for the host, a guest speaker, the venue), ask (one line: the date and the format, or "nominate your deputy")}. invite.follow: one line on sending (Tier A first, the waitlist two weeks later as seats free up, a reminder a week out). invite.rule: the hook order in one line.
3. theme.sessions: three agenda items (event) or three pieces of content (campaign), each {kicker ("Session 1"), title, line (what it covers, with the counts behind it as markers), subs (sub-theme keys)}, built from the sub-themes most of the list's accounts state.
4. brief: headline (one sentence: how many to invite from how many accounts for how many seats or slots, and where to start, e.g. the account with the most people new in seat), event_line (the event, format, place and date), test {verdict, line}, top_n (12), wait_line, next_line (the CSV holds no contact details; enrich in your own tools under your consent rules), avoid (three or four lines: always no sensitive news as hooks; do not imply anyone has agreed to come or spoken to the seller; do not cite deal records or installs as contract value or licences; anything specific to this audience).
5. Each tab: question, scope, read (two or three lines, our reading, with markers) where the tab has one, used_text (the tools it rests on). takeaways: one or two lines per tab (brief, list, accounts, theme, timing, invite), with markers.
6. meta.thesis: two sentences with markers: the shape of the audience (where the people sit, how many are new in seat) and where the list is strong or thin (the theme test, accounts with no one in the region). meta.reach_line: people found in the persona seats, at how many of the accounts, in the location, and what was read. meta.kpis: four [label, value, note]: On the list (note: seats and cap); Tier A; New in role (last 12 months); and one that matters for this audience (event: accounts with no one local; campaign: the primary persona on the list, or the seller's footprint).

=== PHASE 8: LEDGER AND CHECK ===
Write every fact the page uses as a ledger row: id, statement, value, tool, record (the filter or the record, e.g. "recruitment_get_executives, executive 594762820, found by the promotion search"), asof (RUN DATE), status, note (e.g. "computed", "our grouping", "pronoun replaced"). One row per person on the list or waitlist (name, account; value = title, location, in role since), one per quoted priority and signal, one per account for theme_n and footing, and one per computed count used in prose.
Claim check: every {{id| marker resolves to a ledger row; every sentence in thesis, reach_line, reads, why, hook, angle, avoid, test line, sub-theme lines, session lines, cells, wait_line and takeaways that holds a digit has it inside a marker (strip markers and look for leftover digits). Digits inside a name are exempt (Northwind 360, Fabrikam 3D), and so are dates in a source label (2026-Q3), window phrases ("in 90 days", "last 12 months"), session kickers, rule text and KPI tiles. List check: every person has a rank, five parts that add to the score, a tier by the rule and a status by the rule; no account has more than CAP on the list; the list holds no Tier C, off-persona or EXCLUDE person; every person on the list has a hook with a marker; no hook, angle or copy uses a sensitive signal. Grid check: one matrix row per account, one cell per sub-theme key; each sub-theme's n equals the accounts with a non-zero cell. Privacy check: no @, no phone pattern, no "linkedin", no URL in people or prose. Fix before rendering.

=== DATA RULES AND GAPS ===
- Every number equals what Draup returned, with its unit. Universe revenue is USD millions.
- Never fill a gap with a guess: null or [] plus a line in meta.gaps {tab, text} tagged with the tab it affects (brief, list, accounts, theme, timing, invite, ledger, method). Always include gaps for: people being Draup titles and locations, not reporting lines, with no contact details; title searches read to a page limit (say where total_count was higher than what you read); group-level seats that did not surface; accounts with no one in the region; location keys that do not exist; UK and EU people being unavailable when the target touches them; priorities being stated intent read at a capped depth; signals covering only part of the 90 days at large accounts, and the noise removed; footing being deal records (a floor) or a usage index, not contract value or licences; and records that look wrong (a garbled title, a handle, a stale profile).
- Markers render in prose fields: thesis, reach_line, why, hook, angle, avoid, new line, read, test line, sub-theme line, session line, headline, wait_line, foot and signal cells, copy body and ask, stat notes and takeaways. Never put a marker in titles, labels, KPI tiles, rule text, resolution lines, gaps or calls.
- Name people only as Draup lists them. Never use he, she, him, her, his or hers, anywhere, including inside a quoted Draup title: replace the pronoun as above. No em or en dashes. No flattery or marketing adjectives. Plain, specific, numbers first.
- Context, not calls, is usually the limit: profiles are about 2.5KB (a people call 25 to 40KB), priorities 3 to 5KB, signals about 1KB. Keep compact lines and drop raw output once written.
- Call budget: about 70 to 110. Near the budget, skip in this order: executive movement, second signal pages, second people pages for smaller accounts, the rival universe checks. Name what you skipped in a method gap.
- Record every Draup call in meta.calls as {n, tool, params (short), result (short)}.

=== DATA BLOCK ===
One JSON object.
{
 "meta": {"sample": false, "seller", "seller_id", "seller_type": "services|product", "seller_type_given": bool, "seller_type_reason", "offering": {"name", "short" (two to four words), "draup": [workloads or products], "rivals": [product only]}, "event": {"name", "short" (two or three words, for the title, e.g. "CFO roundtable"), "theme", "theme_short" (18 characters or fewer), "format": "event|campaign", "where" (city, or "Virtual, US"), "when", "seats" (event) or "channels" (campaign)}, "accounts_mode": "segment|list", "accounts_line" (prose: the filter or the list, and how the accounts were picked), "personas": {"primary": [], "secondary": []} (as typed), "persona_groups": [{"key","name","short","kind": "primary|secondary"}] (primary first; order = colour), "location": {"mode": "venue|country", "venue" (venue key, event), "region": [] (commuter keys, event), "country" (campaign), "line" (one line: what scores what)}, "list_size", "cap", "firms": [{"key","name","short"}] (the seller), "reach_line", "thesis", "kpis": [["label","value","note"]] (four), "built": "RUN DATE", "score_parts": [["persona","Persona",30],["seniority","Seniority",15],["theme","Account theme",25],["location","Location",15],["timing","Timing",15]], "rules": {"persona","seniority","current","location","newrole","theme","test","score","tiers","list","track","sensitive","contacts"} (one line each, the rules as you applied them, naming your groups, levels, keys and sub-themes), "resolution": [lines], "calls": [{"n","tool","params","result"}], "gaps": [{"tab","text"}]},
 "people": [{"rank","id" (Draup executive id as a string),"name","title","account" (short name),"persona" (group key),"level" (one of your three level names),"location" (as Draup gives it),"loc_class": "local|regional|country","loc_label","since" ("YYYY-MM" or ""),"new": {"type": "hire|promotion|move","from" (previous account for hires, previous unit for moves),"line" (one line with a marker: when and why it matters)} or null,"score","parts": {"persona","seniority","theme","location","timing"},"tier": "A|B|C","status": "list|wait|out","out_reason" (out only),"why","hook","angle","avoid" (list only),"track": "customer|prospect"}] (in rank order),
 "brief": {"question","headline","event_line","test": {"verdict": "holds|partly|no","line"},"top_n","wait_line","next_line","avoid": []},
 "list_q" (the list tab's question),"list_scope","list_used",
 "accounts": {"question","scope","blocks_top": [] (a stats block: how the audience was found: accounts read, people found, kept, out),"table_title","table_sub" (what each column means),"headers": ["Account","Industry","Revenue","Found","On list","Best seat","<theme short> priorities","Our records|Our products","Freshest signal"],"rows": [{"name" (short),"vshort","revenue" (USD millions or null),"found","listed","best" (the top-ranked person's title and name, or null),"theme_n","foot" (with a marker: services "n of m" all and offering records; product the seller's products with usage),"signal" (the freshest relevant signal, "YYYY-MM-DD: title", with a marker, or ""),"flag" (HQ, or a note)}],"none": [{"name","line" (where its leaders sit, with a marker, and what to do instead: invite them to travel, send the recording, or a local event)}],"blocks": [] (services: a table of the seller's footing and the top other provider per account; product: a table of the seller's products and the main rival per account; bars of where the list sits by location),"read": [],"used_text"},
 "theme": {"question","scope","rule","subs": [{"key","name","short","n","of","np","line" (with markers),"examples": [{"account","text" (verbatim priority name),"source"}]}] (core first, then support, then context),"matrix_sub","matrix": [{"name","cells": {"<sub key>": n}}] (one row per account, same order as accounts.rows),"sessions": [{"kicker","title","line","subs": []}],"blocks": [],"read": [],"used_text"},
 "timing": {"question","scope","rule" (new in role, in one line),"new_sub" (one line with a marker: how many are new in seat and why it matters),"blocks": [],"table_title","table_sub","rows": [{"date","account","type" (Draup category or "News"),"title" (plain text, no marker: the page highlights it with "fact"; pronouns replaced),"source","fact","subs": [],"sensitive": bool}] (newest first; relevant and sensitive rows, up to 60),"read": [],"used_text"},
 "invite": {"question","scope","rule","copy": [{"persona","track","subject","body","ask"}],"follow","used_text"},
 "takeaways": {"brief":[],"list":[],"accounts":[],"theme":[],"timing":[],"invite":[]},
 "facts": [{"id","statement","value","tool","record","asof","status":"draup|inferred_link|seller_input","note"}],
 "sources": ["one line: the Draup connector and call count, and that no web pages were opened and nothing was sent"]
}
Every block has "type", "title", optional "sub", optional "note", optional "span" (1 = half width). Types:
- stats: "items" [["value","label","note"]] (three or four tiles).
- bars: "unit", optional "max", "rows" [{"name","v","lab" (optional),"sub" (optional)}].
- table: "headers" [], "rows" [[cells]], "num" [indexes of right-aligned columns].
- chips: "items" [["text","tone"]] (tone acc|good|heat|part|line).
- prose: "text".

=== RENDERING ===
If the chat includes the Draup audience list renderer file (audience-list-renderer.html): replace __TITLE__ with "[Seller] [event short] audience list" (HTML-escaped: & becomes &amp;) and __DATA__ with the JSON (escape every "</" as "<\/"), and publish that file unchanged otherwise. The renderer draws every tab from the data (the masthead graphic, the mix, the list and its filters, the grid, the hook cards, the CSV and brief copy), turns the markers into highlights and checks them on the ledger tab. Then skip the page spec below.
Otherwise write the page yourself: put the JSON in <script id="data" type="application/json"> and draw every panel from it with plain JavaScript (no external chart or UI libraries), so the words and numbers on the page are exactly those in the data. Turn {{id|words}} into <mark> elements with a tooltip (statement, value, tool, record, as of) that jump to the ledger row on double-click, [[x]] into a grey mono chip "[x]", and **x** into bold.

=== PAGE SPEC ===
Title "[Seller] [event short] audience list". Max content width 1200px; works from 360px; light and dark mode.
A. MASTHEAD (dark band): slug line in mono caps "Event audience list" (or "Campaign audience list") "· Prepared for [Seller] · [date]" with chips for seller type and "Prep only · nothing sent"; "[Event name]: who to invite, and why each will come" very large; the reach line; the thesis in italic serif with its markers underlined; four KPI tiles; beside the title a graphic: the event in the middle, the persona groups on an inner ring in their colours, the accounts on an outer ring, one dot per person on the list (filled for Tier A, outlined for Tier B) placed by account and joined to their persona; names on hover; reduced motion respected.
B. STORY RAIL: one step per tab; scrolls sideways on phones.
C. TAB BAR: sticky, real tabs (role="tablist", one panel visible at a time, arrow keys move between tabs, each deep-linkable by #id). Each panel opens with "Step N", the question headline, one line of scope and the tab's takeaways; blocks sit in a two-column grid (span 1 = half width, one column under 900px); "Our reading" lines follow; gaps show in a "Draup data gaps on this tab" callout; it ends with a mono line "Draup data used: [used_text]".
D. TAB CONTENT
1 List on a page: the headline; the event card (theme, format, where, when, seats or channels); the theme test box with its verdict ("Holds", "Partly holds", "Does not hold") and line; the top top_n people as compact cards (rank, name, title, account, persona chip, tier, a "New in role" chip, the hook); the list's mix as small bar groups (persona, level, account, location) computed from people; the wait line; Do not; Copy list as CSV (rank, name, title, account, persona, level, location, tier, status, new in role, track, hook, all plain text, no contact fields) and Copy brief as text (thesis, test, the list with hooks, the copy, Do not); the next line.
2 The list: filters (show: on the list, waitlist, not listed, all, with counts; tier; persona; sort by score, account or newest in role; new in role only); a legend of the five score parts; the table (rank, person with title and status, new and track chips, account, persona chip and level, location and its label, in role since, a stacked score bar with the total and a tooltip of the parts plus the tier chip, why they fit with the out reason).
3 Accounts: the stats block; the coverage table; accounts with no one in the region; the blocks.
4 Theme fit: the test box with the rule; the grid (accounts down, sub-themes across with their colour, "n/N" under each, cells shaded by count, a dot for none, a count per row); the sub-themes with their priority names and sources; the agenda or content cards; the blocks.
5 New in role & timing: the rule; one card per new-in-role person (Promoted or Joined and the month, name, title and account, before, the line, tier and status); the signal table (captured, account, type, title highlighted with its marker and source, sub-theme chips, a "Context only, not a hook" chip on sensitive rows, which are dimmed) with a filter by type.
6 Hooks & invitations: the hook rule; the invitation drafts per persona (persona chip, track chip, subject, body, the ask) and the follow line; a tier filter; one card per person on the list (rank, name, tier, score bar; title, account, location; persona, new and track chips; the hook large; Angle; Avoid).
7 Fact ledger: tiles (facts by status, highlights on the page, distinct facts used, Pass or Fail claim check, fill-ins listed); a status filter; the table, each row an anchor the highlights jump to.
ref Method & gaps: seller with id; seller type and the decision; offering mapping (and rivals); the event; the accounts and how they were chosen; personas and persona groups; location keys; every rule in meta.rules; the score parts; resolution lines; gaps by tab; every call; sources.
Charts: inline SVG, canvas or CSS only; a legend whenever colours carry meaning; tooltips on every bar, cell and dot; aria-labels; tabular numbers. Use class names that cannot collide with the layout's own (a table and a grid must never share a class).

=== DESIGN SYSTEM (use exactly) ===
Fonts: Archivo (display and body), IBM Plex Mono (eyebrows, chips, labels, dates, sources), Newsreader italic (thesis), with system fallbacks.
Light tokens: --bg #ecf0f3; --surface #fbfcfd; --surface-2 #e1e7ec; --ink #10171e; --ink-2 #364552; --muted #5b6a77; --rule #cfd8df; --grid #dde4ea; --accent #1f5f9e; --accent-ink #164a7d; --accent-soft #dbe7f2; --good #2f7d4f; --good-soft #dcefe3; --heat #a4560f; --heat-soft #f4e4cf; --part #22766c (the seller) with --part-soft #d5ebe7; --band #10233a; --band-ink #e8f0f7; --band-muted #9fb3c6; --band-line #2c4663; --mark #f6dfa6 and --mark-line #c98a12 (fact highlight); --risk #c23b3b.
Dark tokens (prefers-color-scheme: dark unless data-theme="light", and [data-theme="dark"]): --bg #0d1217; --surface #141b22; --surface-2 #1b242d; --ink #e5ecf2; --ink-2 #b6c3cf; --muted #8d9cab; --rule #29353f; --grid #212b35; --accent #5d9ad6; --accent-ink #8ab9e6; --accent-soft #17293a; --good #6cc08f; --good-soft #16301f; --heat #e39b4c; --heat-soft #3a2a18; --part #5cc0b2 with --part-soft #14302c; --band #0a1621; --band-ink #e5ecf2; --band-muted #8ea3b6; --band-line #1f3349; --mark rgba(240,179,80,.22); --mark-line #e0a84a; --risk #ec6f6f.
Persona and sub-theme colours, in order: --accent, --part, --heat, --good, a violet (#7a5ba8 light, #be96dc dark), --muted, then --ink-2. Tier chips: A solid --good with --surface text; B --accent-ink on --accent-soft; C --ink-2 on --surface-2. Status chips: list --good on --good-soft; wait --accent-ink on --accent-soft; out --ink-2 on --surface-2. Score parts: persona --accent, seniority --ink-2, account theme --part, location --good, timing --heat.
Fact highlight: background linear-gradient(transparent 58%, var(--mark) 58%), 1.5px bottom border in --mark-line, cursor help.
Type: title clamp(2.4rem, 6.6vw, 4.4rem), weight 800, font-stretch 72%. Tab headlines 1.75rem, weight 750. Eyebrows and chips: mono, 0.58 to 0.72rem, uppercase, letter-spacing 0.05 to 0.09em. Body 0.95rem, line-height 1.55, prose max 70 characters wide. Chips 3px radius; pills 10px; cards 6px radius with 1px rules; tables with mono uppercase headers on --surface-2 and horizontal scroll on small screens; respect prefers-reduced-motion.

=== FINAL CHECK BEFORE YOU PUBLISH ===
- Seller, offering mapping, rivals (product), the accounts, the persona groups, the location keys and the windows resolved and shown on Method, with the names and keys that returned data.
- Every account was read the same way (priorities, people, signals, footing), and the page says where a read was cut or thin, where total_count was higher than what was read, and which accounts have no one in the region.
- Persona groups, levels, location classes, new in role, sub-themes, the test, scores, tiers and the list follow the printed rules; the cap and the balance rule hold; the five parts add up; every raw employer is the account, a former name or its own unit.
- Rows from contains-matched calls were kept only for the exact account or its own unit; no person from another company and no signal about another company is counted.
- Counts are called people, priorities, signals, deal records or installs, never spend, contract value, licences or attendance; priorities are called stated intent; scores are called our fit score.
- No sensitive signal is used in a hook, an angle, the copy, the thesis or the brief; nobody named in an exit signal is listed.
- Every person on the list has a hook with a marker; invitation drafts use fill-ins for what only the seller can supply; nothing says anyone has agreed to come.
- No emails, phone numbers, profile links, education, gender or ethnicity anywhere in the data or the page.
- Every {{id| marker resolves; every number-stating sentence carries one; the claim, list, grid and privacy checks pass.
- No em or en dashes, no he, she, him, her, his or hers, nothing invented.
````

### Quick version

```text
Build an audience list for [Event] on [Event theme] for [Seller], from [Accounts]. Use Draup for Sales for every fact: executives in the seats [Personas, primary], each account's stated priorities and recent signals. Give a table of people (title, account, why invite, Draup fact and date), at most 3 per account, located in [Location], professional details only (no contact details). Write "Not in Draup" for gaps.
```

### Follow-ups

- Write the invitation email for each primary persona, under 120 words, using each person's hook.
- For accounts with no one in the region, suggest who to invite to the virtual session instead.
- Rank the top 10 on the list by how new they are in role, with the Draup date for each.

### Tips

- Give LOCATION as the commuter region around the venue, not just the venue city. People search uses Draup location keys, and some places have no key of their own.
- People search returns no one located in the UK or the EU, so build lists for events there from your own CRM.

## Size your ideal-customer list

- **id:** `prospect-icp-list`
- **What you get:** The true count of companies matching every filter, distributors set aside, and the 5 accounts to start with, each with who to call and a dated why-now.
- **Use it when:** You are planning a territory, a campaign or next quarter's target list. Use this when industry and size define your list; use "Who's hiring for a tech or role" instead when hiring is the filter.
- **Team and stage:** Sales › Territory planning; Marketing › ICP & segmentation
- **Format:** Chat answer (any AI)
- **Best for:** SDR / BDR, Account Executive, Sales Leader & RevOps, Marketing & ABM, Services, SI & Staffing Seller
- **Time:** 4–6 min
- **Inputs:** Vertical (e.g. Retail); Territory (optional) (e.g. United States of America); Minimum employees (e.g. 5,000); Technology (optional) (e.g. Snowflake); Rank by (optional) (e.g. Opportunity Index (default; Draup's 0–10 attractiveness score), revenue or workforce); What I sell (e.g. data observability software)

### Detailed prompt

```text
Act as my sales operations analyst building a target account list. Use Draup for Sales for every fact.

INPUTS (edit these)
- Vertical: [industry, e.g. Retail]
- Territory (optional): [HQ country in full; default: my territory from setup, e.g. United States of America]
- Minimum employees: [e.g. 5,000]
- Technology (optional): [a product they must run, e.g. Snowflake]
- Rank by (optional): [Opportunity Index (default; Draup's 0–10 attractiveness score), revenue or workforce]
- What I sell: [one line, e.g. data observability software — skip if you ran the start-here prompt]

STEPS
1. Resolve the vertical, territory and technology to Draup's names and show them.
2. Count companies with primary vertical [Vertical], HQ in [Territory], at least [Minimum employees] staff and, if given, [Technology] in their stack, using the short company view (up to 100 rows a page) so every match counts: that is the true total. Then count once with a size floor of 1 and once with none; the difference lacks a workforce figure.
3. Set aside intermediaries by default and say how many: distributors, wholesalers and resellers (sub-vertical Wholesale Distribution & B2B Supply, or so described), insurance brokers, and holding or private-equity firms.
4. Merge subsidiaries into parents, rank the rest by [Rank by] and pull full rows for the top 10: workforce, revenue, postings (90 days), service providers.
5. For the 5 best fits: confirm [Technology] with its usage strength and last-seen date, and its top 90-day news item where it is the actor.
6. For the #1 account: the top 3 executives in the function closest to What I sell.

OUTPUT
- Bottom line: 2 sentences — the true count with every filter applied, and what it means for [What I sell].
- Recommended next step: a named person (name, full title), the action and one dated why-now fact; if Draup has neither, say so and name the title to find.
- "Where to start" (5 rows): Company | Why it fits | Why now (dated, or "none in 90 days") | [Technology] usage.
- "Top 10": Rank | Company | Workforce | Postings (90 days) | Flag.
- Count line: "N companies match every filter; X intermediaries set aside; Y more lack a workforce figure. Include them?"
- Gaps: what Draup didn't have — worth asking in discovery.
- Detail: revenue ($M, FY), Draup-estimated IT spend and 3 providers for the top 10; the intermediaries list.

RULES
- If the count runs past 300, report "300+" rather than guessing.
- Low [Technology] usage means present, not standard; say so.
- Flag "check revenue" above $5M revenue per employee and "check vertical" when a description doesn't fit.
- Never rank on IT spend (modelled from revenue). Professional information only.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Date every fact. If Draup has no data, write "Not in Draup"; never fill gaps from memory. If a name returns nothing, retry once with Draup's spelling and say which worked.
- Unless I say otherwise, narrow hiring, priority and workload pulls to the business function closest to What I sell; map a function to its main workloads and say which.
- News: the company must be the actor. Drop stock chatter, political commentary, charity, awards, passing mentions, look-alikes, sister companies and re-dated stories. Keep any item that bears directly on What I sell, even if it's normally noise. Give date, source and headline.
- If sources conflict on a name or number, say so and don't repeat either as fact; treat single-source figures as unverified.
- Quarter and year labels follow the company's fiscal calendar and can run ahead of the calendar year; say so when they do.
- Counts apply every filter I set.
- People: check titles against the function; flag subsidiary or branch staff; mark C-level profiles whose tenure or past employers don't fit "verify" and keep them out of drafted copy. No senior owner: pull the next page of 10 in the function once and look for Chief, EVP, CIO or "Head of" titles. Professional information only. Never show or use the demographic fields (gender, ethnicity, age), emails, phones or social links some profiles carry. End any list of people with one line: profiles found in the function, pages read, and how many were dropped and why.
- At most 2 tables up front (5 columns, 10 rows); reference tables go under "Detail". Keep to about 450 words including tables, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Bottom line first: how many [Vertical] companies HQ'd in [Territory] with [Minimum employees]+ staff (running [Technology]) match every filter, distributors set aside. Then the 5 to start with, each with a dated why-now, and who to call first.
```

### Follow-ups

- Show the companies with no workforce figure, largest revenue first.
- Put the distributors back and re-rank by revenue.
- Tier the top 10 by propensity to buy [What I sell].
- Write a 70-word opener for the #1 account built on its why-now.

### Tips

- The default ranking (Opportunity Index, distributors set aside) surfaces mid-size accounts your AEs may not own yet. Rank by revenue when you want the biggest logos.
- Low usage of the required technology often means a pocket, not the main platform. Ask about it in discovery.
- Size filters drop companies with no workforce figure, often big private firms. The count line tells you how many.

## Who's hiring for a tech or role

- **id:** `prospect-hiring-led-list`
- **What you get:** The end employers posting most for a technology or buyer role, cleaned of job boards and staffing firms, with hiring per 1,000 staff, who to call and a dated why-now.
- **Use it when:** You sell around a technology or to a persona and want accounts actively building in that area. Use this when hiring is the filter; use "Size your ideal-customer list" instead when industry and size define the list.
- **Team and stage:** Sales › Territory planning; Marketing › ICP & segmentation
- **Format:** Chat answer (any AI)
- **Best for:** SDR / BDR, Account Executive, Services, SI & Staffing Seller, Marketing & ABM
- **Time:** 2–4 min
- **Inputs:** Technology or Role (e.g. Snowflake (or: Head of Data Platform)); Territory (optional) (e.g. United States of America); Vendor to exclude (optional) (e.g. Snowflake Inc.); What I sell (e.g. data-platform migration services)

### Detailed prompt

```text
Act as my pipeline research analyst. Use Draup for Sales for every fact.

INPUTS (edit these)
- Technology or Role: [a product, e.g. Snowflake, or a job title, e.g. Head of Data Platform]
- Territory (optional): [country in full; default: my territory from setup, e.g. United States of America]
- Vendor to exclude (optional): [the maker, or my own company, e.g. Snowflake Inc.]
- What I sell: [one line, e.g. data-platform migration services — skip if you ran the start-here prompt]

STEPS
1. Resolve the technology (or role) and territory to Draup's names; show them.
2. Technology: filter postings by the product's skill name (e.g. "CrowdStrike Falcon", not "CrowdStrike"); if 0, retry once with the product name. If the top company has under 30 postings (editable), also run a keyword search and say which you used. Role: list the title variants Draup sees and keep only the same seat (drop recruiter and junior variants).
3. Pull the top 40 companies by postings in [Territory], last 12 months, excluding staffing firms and job boards.
4. Remove [Vendor to exclude] and its subsidiaries and unnamed rows; record each. Move IT-services and consulting firms to a separate "Partners hiring" list.
5. Merge brands and subsidiaries into parents, then look up the top 10 end employers in one company list by exact name: workforce and primary industry. Work out postings per 1,000 employees.
6. For the top 3 by postings per 1,000: the most important news item from the last 90 days where the company is the actor. For the #1: its top 3 executives in the function closest to What I sell.

OUTPUT
- Bottom line: 2 sentences — where demand is and what it means for [What I sell].
- Recommended next step: a named person (name and full title from step 6), the action and one dated why-now fact; if Draup has neither, say so and name the title to find.
- "End employers hiring" (top 10): Rank | Company | Postings (12 months) | Per 1,000 staff | Why now (dated).
- "Partners hiring" (top 5): Company | Postings — co-sell partner or competitor.
- Gaps: what Draup didn't have — worth asking in discovery.
- Detail: industries driving demand (Industry | Postings | Share %); the "Removed" list with reasons.

RULES
- Label tables with territory, window and filter (product or keyword).
- Raw postings reward size: show per-1,000 beside every count; write "n/a" when workforce is missing.
- A posting count above the company's workforce means a failed match; say so and drop it.
- Postings are openings, not hires. Professional information only.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Date every fact. If Draup has no data, write "Not in Draup"; never fill gaps from memory. If a name returns nothing, retry once with Draup's spelling and say which worked.
- Unless I say otherwise, narrow hiring, priority and workload pulls to the business function closest to What I sell; map a function to its main workloads and say which.
- News: the company must be the actor. Drop stock chatter, political commentary, charity, awards, passing mentions, look-alikes, sister companies and re-dated stories. Keep any item that bears directly on What I sell, even if it's normally noise. Give date, source and headline.
- If sources conflict on a name or number, say so and don't repeat either as fact; treat single-source figures as unverified.
- Quarter and year labels follow the company's fiscal calendar and can run ahead of the calendar year; say so when they do.
- Counts apply every filter I set.
- People: check titles against the function; flag subsidiary or branch staff; mark C-level profiles whose tenure or past employers don't fit "verify" and keep them out of drafted copy. No senior owner: pull the next page of 10 in the function once and look for Chief, EVP, CIO or "Head of" titles. Professional information only. Never show or use the demographic fields (gender, ethnicity, age), emails, phones or social links some profiles carry. End any list of people with one line: profiles found in the function, pages read, and how many were dropped and why.
- At most 2 tables up front (5 columns, 10 rows); reference tables go under "Detail". Keep to about 400 words including tables, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Bottom line and next step first: which end employers posted most [Technology or Role] jobs in [Territory] in 12 months? Top 10 after removing job boards, staffing firms and the vendor, with postings per 1,000 staff and who to call.
```

### Follow-ups

- For the top 5 employers, show 3 recent postings each with title, date, location and key responsibilities.
- Which of these employers show [Technology] in their tech stack, with usage strength and last-seen date?
- Draft a 70-word opener for the #1 employer that cites its hiring.

### Tips

- Postings per 1,000 staff often reorders the list: a mid-size company hiring hard beats a giant's routine backfill.
- IT-services firms hiring for a technology are building a practice. Treat them as partner or competitor leads, not end customers.

## Benchmark an account against its peers

- **id:** `prospect-peer-benchmark`
- **What you get:** How an account compares with its closest peers on growth, hiring in what you sell, your competitors in the stack and recent news, with discovery questions and who to call.
- **Use it when:** You want peer context for a meeting, a QBR or a leadership review, scored on what you sell rather than generic size.
- **Team and stage:** Sales › Account research; Marketing › Account-based marketing; AM & CS › QBR / EBR
- **Format:** Chat answer (any AI)
- **Best for:** Account Executive, Account & Customer Success Manager, Presales & Solutions, Marketing & ABM, Sales Leader & RevOps
- **Time:** 2–4 min
- **Inputs:** Company (e.g. contosoair.com); Peer websites (optional) (e.g. margiesair.com, fabrikamair.com); What I sell (e.g. airline operations analytics platform)

### Detailed prompt

```text
Act as my competitive benchmarking analyst. Use Draup for Sales for every fact.

INPUTS (edit these)
- Company: [account website, e.g. contosoair.com]
- Peer websites (optional): [up to 4, e.g. margiesair.com, fabrikamair.com]
- What I sell: [one line, e.g. airline operations analytics platform — skip if you ran the start-here prompt]

STEPS
1. Find [Company] by website (no match: retry once by name and show the match score) and confirm it's the parent, not a subsidiary; ask me if several match.
2. No peers given? Use Draup's listed competitors and keep the 4 closest in business and size. Look everyone up by website; retry any miss once by name and show the match score, never dropping one silently.
3. One company list for everyone: revenue and growth, workforce and growth %, attrition %, postings (90 days), Opportunity Index (Draup's 0–10 score).
4. Postings in the workloads mapped to What I sell, last 12 months, for all companies in one pass; add postings per 1,000 employees. Name the workloads used.
5. If I've named competitors (here or in my setup), check each company's whole stack for their products, with usage strength and first- and last-seen dates.
6. Count distinct material news events in the last 90 days for each and keep the most material ("10+" if the first 10 all qualify).
7. For [Company]: its top 3 executives in the function closest to What I sell.

OUTPUT
- Bottom line: 2 sentences — where [Company] stands on what matters to [What I sell].
- Recommended next step: a named person (name and full title from step 7), the action and one dated why-now fact; if Draup has neither, say so and name the title to find.
- "Benchmark" (up to 8 rows): Metric | [Company] | Peer median | Leader | Read. Rows: revenue growth, workforce growth, postings in my workloads (12 months) and per 1,000, my competitors installed, news events (90 days).
- "Questions to ask": 3 places it trails, phrased as discovery questions, never "you're behind".
- Gaps: what Draup didn't have — worth asking in discovery.
- Detail: the full per-company table (fiscal year beside money); each company's most material event (date, headline, source); competitor products found.

RULES
- Rate my competitors by usage in the workloads I sell into: High = Red, Medium or first seen in 12 months = Amber, Low or absent = Green (only High or Medium count as installed; say so); services rivals by engagement share: 30%+ Red, 10–29% Amber, under 10% Green.
- Don't compare on IT spend (modelled from revenue) or Draup's yes/no event flags; count dated events.
- Show USD millions using Draup's conversion rate.
- If I ask for a slide: 5 bullets + 1 table.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Date every fact. If Draup has no data, write "Not in Draup"; never fill gaps from memory. If a name returns nothing, retry once with Draup's spelling and say which worked.
- Unless I say otherwise, narrow hiring, priority and workload pulls to the business function closest to What I sell; map a function to its main workloads and say which.
- News: the company must be the actor. Drop stock chatter, political commentary, charity, awards, passing mentions, look-alikes, sister companies and re-dated stories. Keep any item that bears directly on What I sell, even if it's normally noise. Give date, source and headline.
- If sources conflict on a name or number, say so and don't repeat either as fact; treat single-source figures as unverified.
- Quarter and year labels follow the company's fiscal calendar and can run ahead of the calendar year; say so when they do.
- Counts apply every filter I set.
- People: check titles against the function; flag subsidiary or branch staff; mark C-level profiles whose tenure or past employers don't fit "verify" and keep them out of drafted copy. No senior owner: pull the next page of 10 in the function once and look for Chief, EVP, CIO or "Head of" titles. Professional information only. Never show or use the demographic fields (gender, ethnicity, age), emails, phones or social links some profiles carry. End any list of people with one line: profiles found in the function, pages read, and how many were dropped and why.
- At most 2 tables up front (5 columns, 10 rows); reference tables go under "Detail". Keep to about 450 words including tables, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Bottom line and next step first: benchmark [Company] against [Peer websites] (or its 4 closest Draup-listed competitors) on growth, postings in what I sell, my competitors in the stack and 90-day news. Then 3 discovery questions and who to call.
```

### Follow-ups

- Which products did the peers adopt in the last 12 months that [Company] doesn't run?
- Turn the questions into a 100-word email to the person in the next step.
- Add 2 more peers and rerun the benchmark.

### Tips

- Works best with 3 to 4 peers of similar size.
- Lead with questions, not comparisons. Buyers open up when asked how they see a gap.

## Sell into your customer's competitors

- **id:** `prospect-competitor-set`
- **What you get:** Your customer's real competitors, ranked, with what happened at each in the last 90 days, a reference angle and a named person to call first.
- **Use it when:** You just won, or have a strong reference at, a company and want to take the story to its rivals.
- **Team and stage:** Sales › Territory planning; Marketing › ICP & segmentation
- **Format:** Chat answer (any AI)
- **Best for:** Account Executive, SDR / BDR, Marketing & ABM, Sales Leader & RevOps
- **Time:** 2–4 min
- **Inputs:** Company (e.g. your customer's website (e.g. fabrikam.com, illustrative)); Referenceable? (e.g. no); Proof point (optional) (e.g. cut scheduling overtime across its stores); What I sell (e.g. warehouse workforce-scheduling software)

### Detailed prompt

```text
Act as my account-based marketing analyst. Use Draup for Sales for every fact.

INPUTS (edit these)
- Company: [customer's website, e.g. fabrikam.com (illustrative)]
- Referenceable?: [yes or no — may I name them? e.g. no]
- Proof point (optional): [e.g. cut scheduling overtime across its stores]
- What I sell: [one line, e.g. warehouse workforce-scheduling software — skip if you ran the start-here prompt]

STEPS
1. Find [Company] by website (no match: retry once by name and show the match score) and confirm it's the parent, not a subsidiary; ask me if several match. Use Draup's exact name from then on.
2. Pull Draup's listed competitors (parent companies only), ranked by Opportunity Index (Draup's 0–10 account-attractiveness score), with workforce and revenue.
3. Keep same-primary-vertical companies at 0.3–3x the customer's workforce (editable); record removals. If under 4 remain, add same-vertical, same-HQ-country companies in that range, labelled "added peer".
4. For the top 5, pull top news from the last 90 days and keep material events: deals, new centres, M&A, senior leadership changes, layoffs, launches that touch [What I sell].
5. For the #1 target: its top 3 executives in the function closest to What I sell.

OUTPUT
- Bottom line: 2 sentences — the best next targets and why, for [What I sell].
- Recommended next step: a named person (name and full title from step 5), the action and one dated why-now fact; if Draup has neither, say so and name the title to find.
- "Top 5": Competitor | Workforce | What happened (date, headline) | Reference angle (our result → their situation).
- Gaps: what Draup didn't have — worth asking in discovery.
- Detail: full ranked list (Opportunity Index, revenue $M with FY, listed or added); "Removed" with reasons.

RULES
- If Referenceable? is no, never name [Company]; say "a leading [vertical] peer".
- Write "No material events in 90 days" rather than padding.
- Don't compare companies on Draup's yes/no event flags; count dated events.
- Show USD millions using Draup's conversion rate.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Date every fact. If Draup has no data, write "Not in Draup"; never fill gaps from memory. If a name returns nothing, retry once with Draup's spelling and say which worked.
- Unless I say otherwise, narrow hiring, priority and workload pulls to the business function closest to What I sell; map a function to its main workloads and say which.
- News: the company must be the actor. Drop stock chatter, political commentary, charity, awards, passing mentions, look-alikes, sister companies and re-dated stories. Keep any item that bears directly on What I sell, even if it's normally noise. Give date, source and headline.
- If sources conflict on a name or number, say so and don't repeat either as fact; treat single-source figures as unverified.
- Quarter and year labels follow the company's fiscal calendar and can run ahead of the calendar year; say so when they do.
- Counts apply every filter I set.
- People: check titles against the function; flag subsidiary or branch staff; mark C-level profiles whose tenure or past employers don't fit "verify" and keep them out of drafted copy. No senior owner: pull the next page of 10 in the function once and look for Chief, EVP, CIO or "Head of" titles. Professional information only. Never show or use the demographic fields (gender, ethnicity, age), emails, phones or social links some profiles carry. End any list of people with one line: profiles found in the function, pages read, and how many were dropped and why.
- At most 2 tables up front (5 columns, 10 rows); reference tables go under "Detail". Keep to about 400 words including tables, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Bottom line and next step first: list [Company]'s real competitors, ranked, with up to 2 material events each from the last 90 days, a reference angle and who to call at the best target.
```

### Follow-ups

- Write a 3-email sequence for the #1 competitor using the reference angle.
- Check the whole tech stack of the top 5 for any product that competes with ours.
- Who owns [Business function] at the top 2? Names and full titles.

### Tips

- Check the Removed list; small or unrelated firms are filtered out there.
- Ask your customer before naming them. The prompt defaults to an anonymous reference.

## Find the fastest revenue growers

- **id:** `prospect-revenue-growth-screen`
- **What you get:** The fastest-growing companies by revenue in your segment, with M&A-driven jumps set aside, a shortlist growing both revenue and headcount, and who to call first.
- **Use it when:** You want accounts with money and momentum, or a growth angle for a campaign.
- **Team and stage:** Sales › Territory planning; Marketing › ICP & segmentation
- **Format:** Chat answer (any AI)
- **Best for:** Account Executive, SDR / BDR, Sales Leader & RevOps, Marketing & ABM, Services, SI & Staffing Seller
- **Time:** 2–4 min
- **Inputs:** Vertical (e.g. Retail); Territory (optional) (e.g. United States of America); Minimum revenue ($M) (e.g. 1,000); Minimum employees (optional) (e.g. 5,000); What I sell (e.g. e-commerce replatforming services)

### Detailed prompt

```text
Act as my market research analyst. Use Draup for Sales for every fact.

INPUTS (edit these)
- Vertical: [industry, e.g. Retail]
- Territory (optional): [HQ country in full; default: my territory from setup, e.g. United States of America]
- Minimum revenue ($M): [e.g. 1,000]
- Minimum employees (optional): [e.g. 5,000]
- What I sell: [one line, e.g. e-commerce replatforming services — skip if you ran the start-here prompt]

STEPS
1. Resolve the vertical and territory to Draup's names and show them.
2. List companies with primary vertical [Vertical], HQ in [Territory], revenue of at least [Minimum revenue] (and the employee minimum if given). Count them all, merge subsidiaries into parents, then sort by revenue growth and take the top 30.
3. Mark "M&A-driven?" when growth tops 20% (check acquisitions and M&A news for up to 5), "check vertical" when the description doesn't fit, "stale year" when the fiscal year lags by over a year.
4. Set those aside; keep the top 10. Add workforce, workforce growth % and postings (90 days).
5. For the top 3 "growing and hiring": the most important news item from the last 90 days where the company is the actor. For the #1: its top 3 executives in the function closest to What I sell.

OUTPUT
- Bottom line: 2 sentences — who is growing fastest and what it means for [What I sell].
- Recommended next step: a named person (name and full title from step 5), the action and one dated why-now fact; if Draup has neither, say so and name the title to find.
- "Fastest growers" (top 10): Rank | Company | Revenue growth % (FY) | Workforce growth % | Flag.
- "Growing and hiring": revenue growth over 10% and workforce growth over 0% (editable), one-line angle each.
- Gaps: what Draup didn't have — worth asking in discovery.
- Detail: revenue ($M, FY), postings (90 days) and Opportunity Index for the top 10; "Set aside" rows and reasons; how many companies had no growth figure.

RULES
- Growth over 20% is "likely M&A until checked"; say what you found.
- Before calling a revenue drop of more than 5% a cut, check for a divestment, demerger or restatement.
- Size filters drop companies with no workforce figure; say how many.
- Show USD millions using Draup's conversion rate.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Date every fact. If Draup has no data, write "Not in Draup"; never fill gaps from memory. If a name returns nothing, retry once with Draup's spelling and say which worked.
- Unless I say otherwise, narrow hiring, priority and workload pulls to the business function closest to What I sell; map a function to its main workloads and say which.
- News: the company must be the actor. Drop stock chatter, political commentary, charity, awards, passing mentions, look-alikes, sister companies and re-dated stories. Keep any item that bears directly on What I sell, even if it's normally noise. Give date, source and headline.
- If sources conflict on a name or number, say so and don't repeat either as fact; treat single-source figures as unverified.
- Quarter and year labels follow the company's fiscal calendar and can run ahead of the calendar year; say so when they do.
- Counts apply every filter I set.
- People: check titles against the function; flag subsidiary or branch staff; mark C-level profiles whose tenure or past employers don't fit "verify" and keep them out of drafted copy. No senior owner: pull the next page of 10 in the function once and look for Chief, EVP, CIO or "Head of" titles. Professional information only. Never show or use the demographic fields (gender, ethnicity, age), emails, phones or social links some profiles carry. End any list of people with one line: profiles found in the function, pages read, and how many were dropped and why.
- At most 2 tables up front (5 columns, 10 rows); reference tables go under "Detail". Keep to about 400 words including tables, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Bottom line and next step first: the 10 fastest-growing [Vertical] companies by revenue, HQ in [Territory], revenue above $[Minimum revenue ($M)]M, with likely M&A jumps set aside, a shortlist also growing headcount, and who to call at the best one.
```

### Follow-ups

- For the top 5, what are their stated priorities this year?
- Which of these grew revenue with flat headcount, and what does that suggest?
- Draft a growth-themed opener for the Growing and hiring companies.

### Tips

- Very high growth often means an acquisition. The prompt sets these aside until checked.
- Companies report on different fiscal years. Compare growth rates, not raw totals.

## Spot scale-up and cost-out buyers

- **id:** `prospect-growth-and-cost-out`
- **What you get:** Who in a vertical is adding people fast (scale-up buyers) and who is shrinking (cost-out buyers), with merged or closed companies removed and a named person to call first.
- **Use it when:** You pitch scale or cost takeout and want companies under growth strain or cost pressure.
- **Team and stage:** Sales › Territory planning
- **Format:** Chat answer (any AI)
- **Best for:** SDR / BDR, Account Executive, Services, SI & Staffing Seller, Sales Leader & RevOps
- **Time:** 4–6 min
- **Inputs:** Vertical (e.g. Banking & Financial Services); Territory (optional) (e.g. United States of America); What I sell (e.g. managed IT operations and automation services)

### Detailed prompt

```text
Act as my market research analyst. Use Draup for Sales for every fact.

INPUTS (edit these)
- Vertical: [industry, e.g. Banking & Financial Services]
- Territory (optional): [HQ country in full; default: my territory from setup, e.g. United States of America]
- What I sell: [one line, e.g. managed IT operations and automation services — skip if you ran the start-here prompt]

STEPS
1. Resolve the vertical to Draup's name and show it.
2. Pull Draup's fastest-growing-workforce and biggest-decline lists for the vertical (each a fixed top 50). In the decline list, "attrition" is the % change in workforce.
3. Keep only [Territory] HQs if set, merging subsidiaries into parents. Split each list at 1,000 employees (editable).
4. For the 10 largest shrinking 1,000+ companies, run one news search (last 12 months) for acquisitions, mergers, closures, bankruptcies, layoffs and restructuring.
5. Move merged or closed companies to "Absorbed or defunct"; give the rest a dated reason or "no news found".
6. For the best-fit company on each side: its top 3 executives in the function closest to What I sell.

OUTPUT
- Bottom line: 2 sentences — who needs scale, who needs cost-out, and what it means for [What I sell].
- Recommended next step: a named person (name and full title from step 6), the action and one dated why-now fact; if Draup has neither, say so and name the title to find.
- "Growing (1,000+)", top 10: Company | Current workforce | Growth % | Likely buyer title.
- "Shrinking (1,000+, independent)", top 10: Company | Current | Change % | Likely reason (date).
- "What to pitch": 2 bullets for growers (scale, enablement), 2 for shrinkers (cost takeout, automation).
- Gaps: what Draup didn't have — worth asking in discovery.
- Detail: previous workforce figures; smaller companies (names and % only); "Absorbed or defunct" with date.

RULES
- State Draup's comparison period, or "period not stated".
- Never call a decline a layoff without a dated news item; don't lead with small companies' huge percentages.
- If an industry returns zeros, say so, retry with its parent (e.g. Airlines → Transportation & Logistics) and name it.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Date every fact. If Draup has no data, write "Not in Draup"; never fill gaps from memory. If a name returns nothing, retry once with Draup's spelling and say which worked.
- Unless I say otherwise, narrow hiring, priority and workload pulls to the business function closest to What I sell; map a function to its main workloads and say which.
- News: the company must be the actor. Drop stock chatter, political commentary, charity, awards, passing mentions, look-alikes, sister companies and re-dated stories. Keep any item that bears directly on What I sell, even if it's normally noise. Give date, source and headline.
- If sources conflict on a name or number, say so and don't repeat either as fact; treat single-source figures as unverified.
- Quarter and year labels follow the company's fiscal calendar and can run ahead of the calendar year; say so when they do.
- Counts apply every filter I set.
- People: check titles against the function; flag subsidiary or branch staff; mark C-level profiles whose tenure or past employers don't fit "verify" and keep them out of drafted copy. No senior owner: pull the next page of 10 in the function once and look for Chief, EVP, CIO or "Head of" titles. Professional information only. Never show or use the demographic fields (gender, ethnicity, age), emails, phones or social links some profiles carry. End any list of people with one line: profiles found in the function, pages read, and how many were dropped and why.
- At most 2 tables up front (5 columns, 10 rows); reference tables go under "Detail". Keep to about 450 words including tables, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Bottom line and next step first: [Vertical] companies with the fastest workforce growth and the biggest declines (1,000+ staff), with mergers and closures checked, the pitch angle for each side and who to call first.
```

### Follow-ups

- Check the next 10 shrinking companies the same way.
- For the top 3 shrinking companies, who runs IT and Finance now?
- Write a cost-takeout opener for the #1 shrinking company citing its news.

### Tips

- Shrinking lists can include firms that were merged away. Confirm before you call.
- Percentages for small companies swing widely. Treat them as leads to verify.

## Find startups with real momentum

- **id:** `prospect-startups`
- **What you get:** The startups in a vertical that Draup scores for momentum, with what they do, funding, hiring, why they'd buy and a named person to contact first.
- **Use it when:** You sell to high-growth companies, or want early-stage logos before competitors find them.
- **Team and stage:** Sales › Territory planning
- **Format:** Chat answer (any AI)
- **Best for:** SDR / BDR, Account Executive, Partnerships & Alliances
- **Time:** 4–6 min
- **Inputs:** Vertical (e.g. Insurance); City (optional) (e.g. London); Territory (optional) (e.g. HQ country; default: my territory from setup, or "global"); What I sell (e.g. cloud cost-management software)

### Detailed prompt

```text
Act as my startup prospecting analyst. Use Draup for Sales for every fact.

INPUTS (edit these)
- Vertical: [industry, e.g. Insurance]
- City (optional): [e.g. London]
- Territory (optional): [HQ country; default: my territory from setup, or "global"]
- What I sell: [one line, e.g. cloud cost-management software — skip if you ran the start-here prompt]

STEPS
1. Resolve the vertical and, if given, the city to Draup's metro name (e.g. "Greater London Area, United Kingdom"); show both.
2. Pull Draup's top startups for the vertical (fixed top 50), limited to that metro if given, else to HQs in [Territory]. Keep only startups with a momentum score, highest first.
3. Look up the top 10 in one company list, keeping only the same Draup companies: what they do, HQ, workforce growth %, total funding, investors, postings (90 days).
4. For those 10, pull the last funding round (type, date, amount, lead investor).
5. For the best fit: its founders or first functional leaders (up to 3) and its most important news item from the last 90 days.

OUTPUT
- Bottom line: 2 sentences — how many momentum startups there are and the best fit for [What I sell].
- Recommended next step: a named person (name and full title from step 5), the action and one dated why-now fact; if Draup has neither, say so and name the title to find.
- "Top 10" (highest momentum first): Startup | What they do | Last round (type, date, $M) | Postings (90 days) | Flag.
- "Why they'd buy": one line each for the top 5, tied to funding, hiring or stage.
- Gaps: what Draup didn't have — worth asking in discovery.
- Detail: HQ, workforce growth %, total funding, lead investor and momentum score for all 10; "X startups scored".

RULES
- Leave out units of large corporations; they aren't startups.
- Flag "possibly inactive" (zero postings in 90 days, or no revenue and no workforce).
- If an industry returns zeros, say so, retry with its parent and name it.
- Stop at 10 and offer the next 10.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Date every fact. If Draup has no data, write "Not in Draup"; never fill gaps from memory. If a name returns nothing, retry once with Draup's spelling and say which worked.
- Unless I say otherwise, narrow hiring, priority and workload pulls to the business function closest to What I sell; map a function to its main workloads and say which.
- News: the company must be the actor. Drop stock chatter, political commentary, charity, awards, passing mentions, look-alikes, sister companies and re-dated stories. Keep any item that bears directly on What I sell, even if it's normally noise. Give date, source and headline.
- If sources conflict on a name or number, say so and don't repeat either as fact; treat single-source figures as unverified.
- Quarter and year labels follow the company's fiscal calendar and can run ahead of the calendar year; say so when they do.
- Counts apply every filter I set.
- People: check titles against the function; flag subsidiary or branch staff; mark C-level profiles whose tenure or past employers don't fit "verify" and keep them out of drafted copy. No senior owner: pull the next page of 10 in the function once and look for Chief, EVP, CIO or "Head of" titles. Professional information only. Never show or use the demographic fields (gender, ethnicity, age), emails, phones or social links some profiles carry. End any list of people with one line: profiles found in the function, pages read, and how many were dropped and why.
- At most 2 tables up front (5 columns, 10 rows); reference tables go under "Detail". Keep to about 350 words including tables, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Bottom line and next step first: the top 10 [Vertical] startups by Draup's momentum score, with what they do, funding, last round, 90-day postings, why each might buy [What I sell], and who to contact at the best one.
```

### Follow-ups

- Continue with startups 11 to 20.
- Which of these raised money in the last 12 months? Show round, amount and date.
- Draft a 70-word opener for the best fit tied to its last round.

### Tips

- Add a city to focus on your territory.
- A recent round plus rising job postings is often the best timing signal at a startup.

## Find the biggest logos in your city

- **id:** `prospect-territory-logos`
- **What you get:** The largest employers in a vertical in one metro, by Draup-estimated local headcount, with global capability centres (GCCs) called out and a named person to call first.
- **Use it when:** You own a city or metro and want the big local employers to prioritise.
- **Team and stage:** Sales › Territory planning
- **Format:** Chat answer (any AI)
- **Best for:** Account Executive, SDR / BDR, Services, SI & Staffing Seller, Sales Leader & RevOps
- **Time:** 1–2 min
- **Inputs:** City (e.g. Bengaluru); Vertical (e.g. Banking & Financial Services); What I sell (e.g. GCC talent and operations services)

### Detailed prompt

```text
Act as my territory planning analyst. Use Draup for Sales for every fact.

INPUTS (edit these)
- City: [e.g. Bengaluru]
- Vertical: [industry, e.g. Banking & Financial Services]
- What I sell: [one line, e.g. GCC talent and operations services — skip if you ran the start-here prompt]

STEPS
1. Resolve the city to Draup's metro name (e.g. "Bengaluru Area, India") and the vertical to Draup's name; show both. If the metro returns nothing, try the nearest Draup metro and say which worked.
2. Pull the top employers in [Vertical] in that metro, ranked by local headcount; take the top 25.
3. Merge subsidiaries into parents, look them up in one company list and keep only the exact companies: global workforce, HQ country, and whether the metro is one of their GCC locations (a global capability centre is a company-owned offshore or captive site).
4. Work out local share = local headcount ÷ global workforce. Move IT-services or staffing firms to a separate list unless [Vertical] is IT services.
5. For the best fit for [What I sell]: its top 3 executives located in [City] in the function closest to What I sell, and its most important news item from the last 90 days.

OUTPUT
- Bottom line: 2 sentences — who the big local logos are and what it means for [What I sell].
- Recommended next step: a named person (name and full title from step 5), the action and one dated why-now fact; if Draup has neither, say so and name the title to find.
- "Top 10" (largest local headcount first): Company | Local headcount (approx.) | Local share % | Site type (HQ / GCC / Other).
- Gaps: what Draup didn't have — worth asking in discovery.
- Detail: rows 11–25; global workforce and HQ country for all; "GCCs in [City]"; service firms in the list.

RULES
- Local headcount is a Draup estimate and can vary between lookups; present it as approximate.
- A GCC tag can include plants or operations sites; if a site looks like a plant, say so.
- Look up named companies by website or exact name; "contains" matches pull in look-alikes.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Date every fact. If Draup has no data, write "Not in Draup"; never fill gaps from memory. If a name returns nothing, retry once with Draup's spelling and say which worked.
- Unless I say otherwise, narrow hiring, priority and workload pulls to the business function closest to What I sell; map a function to its main workloads and say which.
- News: the company must be the actor. Drop stock chatter, political commentary, charity, awards, passing mentions, look-alikes, sister companies and re-dated stories. Keep any item that bears directly on What I sell, even if it's normally noise. Give date, source and headline.
- If sources conflict on a name or number, say so and don't repeat either as fact; treat single-source figures as unverified.
- Quarter and year labels follow the company's fiscal calendar and can run ahead of the calendar year; say so when they do.
- Counts apply every filter I set.
- People: check titles against the function; flag subsidiary or branch staff; mark C-level profiles whose tenure or past employers don't fit "verify" and keep them out of drafted copy. No senior owner: pull the next page of 10 in the function once and look for Chief, EVP, CIO or "Head of" titles. Professional information only. Never show or use the demographic fields (gender, ethnicity, age), emails, phones or social links some profiles carry. End any list of people with one line: profiles found in the function, pages read, and how many were dropped and why.
- At most 2 tables up front (5 columns, 10 rows); reference tables go under "Detail". Keep to about 350 words including tables, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Bottom line and next step first: the 10 biggest [Vertical] employers in [City] by Draup-estimated local headcount, with local share, HQ or GCC site type, and who to call at the best one.
```

### Follow-ups

- For the top 5 GCCs, which functions are they hiring for in [City]?
- Who leads the [City] centre at the top 3 companies?
- Compare [City] with [another city] for the same vertical.

### Tips

- A high local share means the site matters to the company, which often means local decision makers.
- Use local headcount to rank companies, not to size teams.

## Is this inbound lead worth pursuing?

- **id:** `prospect-inbound-qualification`
- **What you get:** A fast Pursue now / Pursue / Nurture / Disqualify verdict on an inbound or referred account: your must-haves, urgency tied to what you sell, a bake-off check against your competitors, and a reply plan.
- **Use it when:** A lead, demo request or referral lands and you need to decide in minutes whether it deserves an AE's time.
- **Team and stage:** Sales › Qualify & compete; Marketing › Campaigns & events
- **Format:** Chat answer (any AI)
- **Best for:** SDR / BDR, Account Executive, Marketing & ABM, Sales Leader & RevOps
- **Time:** 1–2 min
- **Inputs:** Company (e.g. wingtiptoys.com); Requester title (e.g. Director of Store Operations); What they asked for (e.g. a demo of shift scheduling); My must-haves (e.g. US retailer, 5,000+ staff, $1B+ revenue); Business function (optional) (e.g. Operations (security and data sit under IT in Draup)); What I sell (e.g. store-operations software)

### Detailed prompt

```text
Act as my sales development analyst qualifying inbound accounts. Use Draup for Sales for every fact.

INPUTS (edit these)
- Company: [website, e.g. wingtiptoys.com]
- Requester title: [who reached out, e.g. Director of Store Operations]
- What they asked for: [e.g. a demo of shift scheduling]
- My must-haves: [checkable facts, e.g. US retailer, 5,000+ staff, $1B+ revenue]
- Business function (optional): [the function I sell to, e.g. Operations; security and data sit under IT in Draup; default: the function closest to What I sell]
- What I sell: [one line, e.g. store-operations software — skip if you ran the start-here prompt]

STEPS
1. Find [Company] by website and confirm it's the parent, not a subsidiary; ask me if several match. No match: retry once by name and show the match score (ask me if under 0.8); still nothing: say so and stop.
2. Profile: primary vertical, HQ, workforce, revenue and growth, workforce growth %, postings (90 days).
3. Read the requester: does [Requester title] buy or champion in [Business function], and does [What they asked for] fit what I sell?
4. 90-day news where [Company] is the actor, and 12-month [Business function] postings in the workloads closest to What I sell.
5. Check the whole stack for competitors I named (here or in setup), with usage and first-seen dates.
6. The top 3 executives in [Business function], including the most senior leader for what I sell (e.g. the CISO for security).

OUTPUT
- Bottom line: 2 sentences — the verdict and why, for [What I sell].
- Recommended next step: a one-line reply answering [What they asked for], who else to loop in (name, full title), and the dated why-now (or "the request itself is the why-now").
- "Fit": Must-have | Draup value (date) | Meets / Partly / Misses / Unknown.
- "Why now": up to 3 events (date | headline | so-what), or "none in 90 days tied to what I sell".
- Gaps: what Draup didn't have — worth asking in discovery.
- Detail: requester read (decision maker, champion, user or researcher); competitor products found; postings count.

RULES
- The inbound is the intent. Pursue = every must-have met and the requester fits. Pursue now = Pursue plus a material 90-day event tied to [Business function] or what I sell; unrelated news never raises urgency.
- Nurture = Partly or Unknown on any must-have, or a student, job-seeker, vendor or researcher; list what to verify. Disqualify = misses a must-have.
- A competitor installed with High or Medium usage, or first seen in the last 12 months: write "likely bake-off or renewal" in the verdict. Ignore Low or very-low-confidence detections and say so.
- Flag revenue growth over 20% as likely M&A until checked.
- Show USD millions using Draup's conversion rate.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Date every fact. If Draup has no data, write "Not in Draup"; never fill gaps from memory. If a name returns nothing, retry once with Draup's spelling and say which worked.
- Unless I say otherwise, narrow hiring, priority and workload pulls to the business function closest to What I sell; map a function to its main workloads and say which.
- News: the company must be the actor. Drop stock chatter, political commentary, charity, awards, passing mentions, look-alikes, sister companies and re-dated stories. Keep any item that bears directly on What I sell, even if it's normally noise. Give date, source and headline.
- If sources conflict on a name or number, say so and don't repeat either as fact; treat single-source figures as unverified.
- Quarter and year labels follow the company's fiscal calendar and can run ahead of the calendar year; say so when they do.
- Counts apply every filter I set.
- People: check titles against the function; flag subsidiary or branch staff; mark C-level profiles whose tenure or past employers don't fit "verify" and keep them out of drafted copy. No senior owner: pull the next page of 10 in the function once and look for Chief, EVP, CIO or "Head of" titles. Professional information only. Never show or use the demographic fields (gender, ethnicity, age), emails, phones or social links some profiles carry. End any list of people with one line: profiles found in the function, pages read, and how many were dropped and why.
- At most 2 tables up front (5 columns, 10 rows); reference tables go under "Detail". Keep to about 350 words including tables, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Verdict first (Pursue now, Pursue, Nurture or Disqualify) on the inbound from [Requester title] at [Company] asking for [What they asked for], against [My must-haves]. Check my competitors in their stack; give a reply line and who to loop in.
```

### Follow-ups

- Draft the full reply to the requester using the why-now.
- Map the 3 most senior people for what I sell there, including the CISO or equivalent.
- Show 3 peers of similar size so I can mention them.

### Tips

- Write your must-haves as checkable facts (country, size, revenue, vertical). The verdict is only as sharp as the criteria.
- A pricing request plus your competitor in the stack usually means a bake-off or a renewal check. Ask which.
- Nurture is not a no. Check back when a new event appears.
