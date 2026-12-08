[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-team-and-stage) · [Playbooks](../../playbooks/README.md) · [Glossary](../../guides/glossary.md)

# Market opportunity scan

> **IT and R&D spend, top outsourced workloads, leading vendors, top hiring accounts, growing tech and trends, ending in where to play.**

| Use it when | Team and stage | Format | Seller type | Time | Draup data |
|---|---|---|---|---|---|
| How big is the opportunity in this industry and region, and where is it moving? Sizes a market and shows where spend and hiring are moving, so plans and campaigns aim where demand is. | Marketing › Market research | Interactive page + chat version | Everyone | 45–70 Draup calls | IT & R&D spend, Hiring, talent & locations, Deal records & providers, Company universe search, Industry ecosystem |

**What it produces:** an interactive market scan for your company in one to three industries in one region. It answers one question: "How big is the opportunity in this industry and region, and where is it moving?" The masthead shows the seller, the verticals and the region, a two-sentence thesis and six headline numbers over a small market-field graphic. Tabs then walk through a scan on a page (the plays ranked, the market in four numbers, your position, three movements that matter, a Do not list and a Copy scan button), market size, demand, vendors or installs, accounts to watch, tech and talent, priorities and trends, where to play, and a fact ledger. A Method & gaps tab sits at the end and says how the verticals and the region were read, how you were classified, and every Draup call. Every number traces to a Draup record and is highlighted on the page. Nothing is sent to anyone.

**Where it sits:** Marketing, Market research. It is the first thing to run when deciding where to put a campaign, a vertical team or a partner plan: it starts from a market rather than one account or one rival, and ends in ranked plays with named entry accounts. It sits beside the [**AI and emerging use-case map**](../../prompts/14-industry-intelligence/ai-use-case-map.md), and its entry accounts hand over to the [**Account dossier**](../../prompts/01-account-research/account-dossier.md), the [**Incumbent and competitor map**](../../prompts/09-competitive-intelligence/incumbent-competitor-map.md) and the [**Deal win plan**](../../prompts/08-deal-strategy/win-plan.md).

**Built for your kind of seller:** Claude works out whether you sell services (for example an engineering R&D or IT services firm) or products (for example a data platform or security software vendor), and builds the scan to match.
- **Services sellers:** the vendor tab ranks providers by deal records in the region, marks your rank and shows who leads each workload. Your right to win is your own deal records by workload and customer. Accounts to watch show whether you already work there.
- **Product sellers:** the vendor tab compares your installs with up to three rival platforms, globally, in the region and among larger companies, and shows job postings that name each platform. Accounts to watch add whitespace: the largest accounts that do not run your product.

**What you need:** Claude (Opus or Sonnet) with artifacts turned on, and the Draup for Sales connector added and signed in. Web search is not needed: the scan uses Draup data only.

**How to use it:**
1. Copy the prompt below into a new Claude chat.
2. Fill in the INPUTS (edit these) block. SELLER, VERTICALS and REGION are required. Leave any other line blank and Claude works it out from Draup; leave RUN DATE blank and Claude uses today's date.
3. Send it. A run makes about 45 to 70 Draup calls for a services seller in one vertical and about 70 to 95 for a product seller, plus about 30 for each extra vertical. Claude builds the page as an artifact you can share or download.
4. Optional, and it makes the plays sharper: a FOCUS (the service line or product area you want to grow, for example "engineering R&D: software-defined vehicle and embedded" or "data and AI platform").
5. Before you use it: read the scan, check the Method & gaps tab, and treat the plays, scores and confidence as Claude's reading of the data, marked as such. Draup's vertical spend figures are global; the page says so wherever they appear.

**Works in:** Claude only for the full prompt: it builds an interactive page as a Claude artifact, so turn artifacts on. For ChatGPT or Microsoft 365 Copilot, use the chat version below. The quick version works in any AI. [Jump to the chat version](#chat-version-for-chatgpt-and-microsoft-365-copilot).

## 1. Fill in

Edit these lines in the prompt's INPUTS block. Lines marked (optional) can be left blank; Claude works them out from Draup.

| Input | What to enter |
|---|---|
| `SELLER (your company)` | Your company name or website |
| `VERTICALS (one to three)` | Industries in your own words, e.g. "Automotive" or "Energy and utilities, Industrial manufacturing" |
| `REGION` | A country, a list of countries, or a named region such as Europe, North America, APAC, Middle East, Nordics, DACH |
| `FOCUS (optional)` | The service line or product area to weight the plays. Blank = the seller's main offering as Draup shows it. |
| `SELLER TYPE (optional)` | Services / Product. Blank = decided from Draup. |
| `KNOWN RIVALS (optional, up to three)` | Company names. Services: vendors you want marked on the ranking. Product: the platforms you compete with. Blank = chosen from Draup. |
| `RUN DATE (optional)` | Blank = today's date |

## 2. Copy the prompt (Claude)

Copy it with the button in the box's top-right corner, fill in the INPUTS block, and paste into a new Claude chat with artifacts on and Draup for Sales connected.

```text
You are a market strategist building a market opportunity scan for the SELLER in one to three VERTICALS in one REGION. Use Draup data (Draup for Sales MCP connector) and the inputs below only: no web search, no outside knowledge about the seller, the market or rivals. Work through every phase, collect the results into ONE JSON data block, check it, then render ONE self-contained HTML page (an artifact where supported) that follows the page spec and design system exactly. Nothing is sent to anyone.

INPUTS (edit these)
- SELLER (your company): [Your company name or website]
- VERTICALS (one to three): [Industries in your own words, e.g. "Automotive" or "Energy and utilities, Industrial manufacturing"]
- REGION: [A country, a list of countries, or a named region such as Europe, North America, APAC, Middle East, Nordics, DACH]
- FOCUS (optional): [The service line or product area to weight the plays. Blank = the seller's main offering as Draup shows it.]
- SELLER TYPE (optional): [Services / Product. Blank = decided from Draup.]
- KNOWN RIVALS (optional, up to three): [Company names. Services: vendors you want marked on the ranking. Product: the platforms you compete with. Blank = chosen in Phase 3.]
- RUN DATE (optional): [Blank = today's date]

RUN DATE AND TOOL NAMES: if RUN DATE is blank or still shows the placeholder, use today's date. This prompt names Draup for Sales connector tools as they are listed at the time of writing. Connector versions can name a tool a little differently (with or without a _v3 ending, or with the words in another order, e.g. deals_get_landing_data and get_deals_landing_data). If a named tool is not in your connector, use the tool whose name and description return the same data, and add one line to the page's method notes (or its gaps list, if the page has no method notes) saying which tool you used instead. If no tool returns that data, say so on the page and carry on. Some Draup tools always read up to today whatever dates you pass (hiring timelines, tech stack trends): if RUN DATE is in the past, say so on the page.

=== DEFINITIONS (use these everywhere) ===
- Fact: one statement equal to what a Draup record says, with its tool, record and as-of date, on a ledger row (ids f1, f2, ...; with two or three verticals you may prefix per vertical, e.g. e1 and i1). Status: draup (Draup says it) or inferred_link (your reading, or a number computed from Draup facts, e.g. a ratio, a sum, a growth rate between two windows; always worded as a reading). No seller_input status: FOCUS and KNOWN RIVALS appear on the Method tab, not as facts.
- Fact marker: in any prose field of the data block, write {{f3|the words that state fact f3}} to highlight words backed by ledger row f3, [[fill_in_token]] (lowercase, spaces allowed) for something the seller must supply or check, and **bold** for emphasis. Every marker id must exist on the ledger.
- Firms: the seller and up to three named firms in meta.firms, each {key, name (as Draup writes it), short (12 characters or fewer), id (Draup id or null)}; the seller first, key "s", the others "r1", "r2", "r3" in order. Services: KNOWN RIVALS, else the top three regional vendors by deal records other than the seller, skipping a customer's own group entity (a bank listed as a vendor to itself), vendors outside IT, engineering and BPO services (property, staffing, recruitment, advertising and marketing groups) and a vendor whose name suggests another country; skipped vendors keep their ranking place with a note. Product: the rival platforms (Phase 3). Colours by order: seller teal, r1 orange, r2 violet, r3 ochre. Other firms are plain names with no firm key.
- Seller type, from two numbers: the seller's deal records as a service provider (get_deals_service_provider_v3; an empty object means 0) and the accounts_using of its top named product (get_account_key_solution_offerings_v3, skipping "(Generic Product)" rows and products whose names do not plainly belong to the seller). Services = 1,000 or more deal records, or at least five times the top product's accounts; Product = top product on 1,000 or more accounts and under 1,000 deal records; otherwise use the larger side and say so. With 1,000 or more deal records the product number is context only: record the first product carrying the seller's brand and note near-name rows above it. Flagship set = the two or three named products on the most accounts; when the top one lacks the seller's brand while the next ones carry it (an acquired or side product), say so and lead the focus with the branded ones. SELLER TYPE overrides (seller_type_given true); still record both numbers in meta.seller_type_reason, with markers.
- Vertical: a Draup primary vertical name (e.g. "Automotive", "Energy & Utilities", "Industrial", "Banking & Financial Services", "Insurance", "Hospitals & Healthcare Services"; plain words such as "Healthcare" or "Banking, Financial Services & Insurance" return 0). Resolve and test each input (Phase 0); show the seller's words beside the Draup name on Method.
- Region: a list of countries (Draup's location filters take countries), spelt as Draup does: "United States of America" (never "United States", which returns nothing in the deals tools), "United Kingdom", "Czechia" (not "Czech Republic"), "United Arab Emirates". Named regions, unless the seller lists countries: North America = United States of America, Canada; Europe = Germany, France, United Kingdom, Italy, Spain, Netherlands, Sweden, Switzerland, Belgium, Poland; DACH = Germany, Austria, Switzerland; Nordics = Sweden, Denmark, Norway, Finland; UK and Ireland = United Kingdom, Ireland; APAC = Japan, Australia, Singapore, India, South Korea, China; Middle East = United Arab Emirates, Saudi Arabia, Qatar, Israel; Latin America = Brazil, Mexico, Argentina, Chile, Colombia. At most ten countries. The country list is one inferred_link ledger row, shown on Method.
- Global vs regional: Draup's ecosystem tools (vertical IT spend, R&D spend, revenue, outsourcing workloads, vendors, customers, top hiring accounts, tech stacks, priorities, map data) take only the vertical and return global figures. Label every one "global" on the page; never present one as the region's market. Regional size is company counts, the spend of named accounts, deal records, installs and job postings.
- Counts: deal records (one Draup record between a provider and a customer), companies, installs and job postings are counts, never contract value, market share by value or win rate. "Share" is a share of records among the rows shown and says so. A deal listing several workloads counts once in each. A ratio of a regional deals count to a global ecosystem count mixes two tools: call it approximate. When the universe list and the deals customer ranking give an account different counts, quote the deals ranking and note the other.
- Installs (product): companies whose Draup tech stack holds the product. Count the seller with the developer filter (any of its products) and rivals with the tech_stacks filter on their competing products (a developer filter on a large multi-product developer, such as a hyperscaler, counts every product it makes). Say so once in a gap.
- Windows: whole calendar months, so no month is partial. LAST12 = the 1st of the month 12 months before RUN DATE's month to the last day of the month before RUN DATE (RUN DATE 2026-12-03 gives 12-01-2025 to 11-30-2026); PRIOR12 = the 12 months before that (12-01-2024 to 11-30-2025); LAST24 = PRIOR12 start to LAST12 end. Write them as job_post_date ranges in MM-DD-YYYY. Market change = the change in the vertical's total regional postings from PRIOR12 to LAST12 (Phase 5 step 2). Draup growth percentages are used as given. No forecasts.
- Noise: Draup's growing and popular tech stack lists for a vertical are full of web, office, marketing, analytics-tag and small-business tools (site builders, CSS frameworks, design apps, ad platforms, tag managers, office suites, accounting packages). Use a keep-list: data, AI, cloud, DevOps, security (including a CDN vendor's security products, such as a bot-management product, when the seller sells security), engineering and industry platforms; drop the rest and every "(Generic Product)" row repeating a named product; say how many were left out in the block's sub line.
- Fit of a priority (our call): Direct = the seller's FOCUS delivers it; Adjacent = a use case or door-opener for the focus; Context = shapes how to sell (cost, partnerships, sustainability).
- Sensitive signal: layoffs, plant closures, breaches, lawsuits, executive exits, falling revenue framed as a hook. Never a hook or a play trigger; where one shapes a play, it sits under avoid. Falling revenue may shape the pitch (e.g. "lead with cost"), stated as our reading.
- Play: one segment (a sub-vertical, size band, country or group of named accounts) times one workload or product area. kind: attack (new logos), expand (where the seller already is), build (no right to win yet: a capability or practice to build), partner (a route through partners). Each play scores four things, each strong, some or weak (our reading, rule shown):
  size: one yardstick per seller type. Services: always the regional record pool of the play's workload, whatever segment or accounts the play names; strong = among the three largest regional pools, some = in the top 12, weak = smaller. Product: the summed Draup IT spend of the play's named entry accounts (from the Phase 4 lists), read against the other plays on the page (regional company counts pass 1,000 for almost every segment); strong = at least half the largest play's sum, some = at least a tenth of it, weak = less. A product partner play scores size by the services rule on its workload's regional pool rank. Say the sums in plays.rule.
  momentum: read against the market change (postings can move across a whole vertical at once). Services: the play's workload postings. Product, per play at the entry accounts (talent_demand_visualize_job_post_ym_v3 over LAST24, the entry accounts as companies with exact get_account_id names, the region's countries, once with the keywords below and once without): expand, postings naming the seller against all postings there; attack, postings naming the seller or any named rival (the category) against all postings there; partner, postings naming the seller at the partners against all their postings. strong = growth 10 points or more above the market change, or new to a top-25 list; some = within 10 points, or too few to read (under 20 postings in either window: say so, and give the category's change in the vertical as context, never as the score); weak = 10 points or more below. Say the market change in plays.rule. Deal records carry no date window, so they never give momentum.
  fit: strong = a Direct priority; some = Adjacent; weak = Context or none.
  right: services, strong = a top-five regional vendor in the workload or 5% or more of its regional records, some = 10 or more regional records in it or 1% or more of its regional pool, weak = less; product, strong = installed at most of the named entry accounts or leading installs in the segment, some = installed at same-segment peers but not at the entry accounts, weak = no installs in the segment. Attack plays: pull each entry account's stack (get_account_tech_stack_products_v3 with the account id and tech_stack_sub_categories set to the sub-categories of the seller's and rivals' products, e.g. ["Big Data Processing and Distribution Software","Data Warehouse Software","Analytics Platforms Software"]) and name in competition the incumbent products with a High or Medium usage index. An account whose stack shows the seller is not whitespace: drop it from the play.
  Partner plays: right scores the partner's position by kind: a services partner by its regional records in the workload (services rule; for any seller type, one get_deals_workloads_v3 call per partner with the vertical, countries and the partner as service_providers); a platform partner by its regional installs in the vertical (get_universe_companies_count_v3 with "tech_stack_developer_companies":{"or":["<developer>"]}, the vertical and countries: strong = 100 or more or the most of the platforms checked, some = 10 or more, weak = fewer); then say whether the seller runs at or works with the entry accounts. A product seller's partner play scores right on the seller's own link to the partners, never their share of the work: strong = Draup lists a partnership or investment between them, some = the partners name the seller in 20 or more regional postings in LAST12 (the momentum call), weak = neither; the partners' share goes in evidence. A services seller with no right to win anywhere gets at least one partner play with a platform partner from the growing tech stacks or products in postings.
  Confidence: High = three or four strong; Medium = two; Low = one or none. A play with a weak right to win is labelled build or partner, never dropped silently.

=== THE STORY AND THE TABS ===
| # | Tab (#id) | Question |
| 1 | Scan on a page (#scan) | Where should the seller play in this market? |
| 2 | Market size (#size) | How big is the market, and where does it sit? |
| 3 | Outsourced demand (#demand); product: Buyer demand | What work do these companies fund? |
| 4 | Vendors & share (#vendors); product: Installs & rivals | Who wins the work, or who runs which platform? |
| 5 | Accounts to watch (#accounts) | Which accounts matter most, and is the seller there? |
| 6 | Tech & talent (#tech) | What are they building with, and hiring for? |
| 7 | Priorities & trends (#priorities) | What does the industry say it is prioritising? |
| 8 | Where to play (#plays) | Where should the seller play, and how? |
| 9 | Fact ledger (#ledger) | Can I trust it? |
| ref | Method & gaps (#method) | How was it built? |
Never drop a tab: a tab with thin data keeps its place and says what Draup did not return. Each tab's blocks are set in its phase; with two or more verticals, tabs 2 to 7 get a vertical switch (PAGE SPEC C).

=== PHASE 0: RESOLVE ===
1. get_account_id {"type":"universe","search_key":"<seller>"}; keep the id and exact name. If the name differs beyond a legal suffix, confirm with get_account_details_v3; if nothing comes back, retry once with the legal name or web domain. Then get_account_details_v3 {"id":<id>} and get_account_financials_v3 {"id":<id>} (latest revenue and growth; a private company may have none: say so).
2. Seller type: get_deals_service_provider_v3 {"response_data":{"service_providers":{"OR":["<seller exact name>"]}},"pagination":{"limit":5,"offset":0}} (the filter is a contains match: use only the row whose name equals the seller's exact name) and get_account_key_solution_offerings_v3 {"id":<seller id>}. Apply the rule in DEFINITIONS.
3. Verticals: map each input to a Draup name (DEFINITIONS examples first) and test only the mapped name with ecosystem_get_vertical_it_spend {"analysis_entity":"<Draup vertical name>"}. On nothing or a current_value of 0 (a near-miss name returns 0, not an error), run build_company_filters_v3 {"current_input":"<the seller's words>"} once and test the vertical it suggests (under verticals or primary_verticals); if still nothing, drop that vertical and say so in a method gap.
4. Region: turn REGION into a country list (DEFINITIONS). Check each country with get_universe_companies_count_v3 {"view_name":"About Company","pagination":{"limit":10,"offset":0},"response_data":{"primary_verticals":{"or":["<first vertical>"]},"hq_locations":{"or":["<country>"]}}}. A 0 usually means a spelling: try the other common form once (Czechia, Türkiye or Turkey, South Korea or Korea, Republic of); keep the count that works (the size tab uses it) and drop a country only when both return 0, saying so. Then run Phase 3 step 2 (services) or Phase 4 step 5 now, to check that the deals and talent tools take the list (both take country names), and keep the results; if one returns nothing, try "United States" in place of "United States of America" there only, and record what worked in a method gap.
5. Focus: when FOCUS is blank, take the seller's main offering from get_account_key_solution_offerings_v3 (product) or its three largest workloads in the vertical globally (services, Phase 2 step 3, the call without hq_locations), and say so on Method. A product focus also needs one Draup workload for Phase 2 and momentum: the deal workload matching the flagship's category (a security product maps to Cybersecurity, a data platform to Data Engineering or AI & Data Science); if it is not in the regional limit-30 list, add one get_deals_workloads_v3 call with "workloads":{"OR":["<that workload>"]} added.
6. Windows: write LAST12, PRIOR12 and LAST24 (DEFINITIONS) as MM-DD-YYYY dates into a method resolution line before any talent call, and use exactly those dates in every job_post_date filter, never a tool default.

=== PHASE 1: MARKET SIZE (per vertical) ===
1. Global: ecosystem_get_vertical_it_spend, ecosystem_get_vertical_rnd_spend and ecosystem_get_vertical_revenue {"analysis_entity":"<V>"}: current_value (USD) and change_percentage each. Show values in billions with one decimal ("$277.4bn") and growth with one decimal.
2. Regional counts with get_universe_companies_count_v3, all countries in one "or" list: all companies; with "filters":{"employee_count":{"min":1}} (how many carry a staff count); only when 10% or more carry one, the bands {"min":1,"max":999}, {"min":1000,"max":9999}, {"min":10000} (otherwise skip them and say so in a gap); "filters":{"revenue":{"min":1000}} ($1bn+ revenue, values in USD millions). Show the staff-count coverage beside any band.
3. Hubs: ecosystem_vertical_map_data_it and ecosystem_vertical_map_data_r_and_d {"analysis_entity":"<V>"} return the global top 50 areas only. Keep the areas in the region's countries (company_strength), up to 12 each; when few appear, say how many and that smaller hubs are not returned.
4. size.blocks per vertical: a stats block "<V> worldwide (Draup ecosystem totals)" [IT spend, R&D spend, revenue, R&D to IT ratio (our ratio)]; a stats block "<V> in <region>" [companies with per-country counts in the note, $1bn+ accounts, 1,000+ staff with coverage, and for a product seller the seller's installs as a share of companies (our ratio); for a services seller the summed IT spend of the 15 accounts in the Phase 4 accounts table, data-error rows removed (our sum, "15 accounts, not a market total")]; bars of companies by country (more than one country); bars of IT hubs and R&D hubs (span 1 each; with fewer than three areas in the region, one block or the regional stats note, saying smaller hubs are not returned). For an engineering R&D focus, add bars of the region's share of the global outsourced pool for the focus workloads (our ratio, Phase 2).
5. size.read: two or three lines with markers: the size, direction and concentration of the market, and how the seller's reach compares.

=== PHASE 2: DEMAND (per vertical) ===
1. Global pool: ecosystem_get_vertical_outsourcing_workloads {"analysis_entity":"<V>"}: rows {name, size} (size is a record count).
2. Regional pool: get_deals_workloads_v3 {"response_data":{"primary_verticals":{"OR":["<V>"]},"hq_locations":{"OR":[<countries>]}},"pagination":{"limit":30,"offset":0}}: rows {key, count}.
3. Services only, the seller: the same call with "service_providers":{"OR":["<seller exact name>"]} added, limit 40 (regional), and once more without hq_locations (the vertical globally).
4. Hiring by workload: talent_demand_visualize_workloads_v3 {"response_data":{"primary_verticals":{"or":["<V>"]},"locations":{"or":[<countries>]}},"filters":{"job_post_date":{"min":"<LAST12 start>","max":"<LAST12 end>"}},"pagination":{"limit":25,"offset":0}} for LAST12, and again for PRIOR12 (when a focus workload is in neither top 25, add one talent_demand_visualize_job_post_ym_v3 call with "workloads":{"or":["<focus workload>"]} in response_data over LAST24, split as in Phase 3). A workload in one window's top 25 and not the other's has no exact count for the missing window: never draw it as a pair; say it entered (or left) the top 25 and give the 25th row's count as the threshold. The hiring tool's workload list differs from the deals tools' (Software Testing, DevOps and Legacy Modernization are not in the hiring top 25; workload-filtered series are often tiny): match only names that plainly agree, and say which deal workloads have no hiring series.
5. demand.blocks per vertical: a table "What <V> companies outsource in the region" (workload, region records, global records, region share; services add seller records and seller share of the regional pool), the 12 to 16 largest regional pools, focus workloads as me_rows; services add bars of the seller's regional workloads (seller colour) and bars of its share of each regional pool (our ratio, "N of M" in sub); a pairbars block of hiring by workload (last 12 vs prior 12, delta as "+18%"), the 12 to 14 largest workloads present in both windows.
6. demand.read: two or three lines with markers: which workloads are large, which are growing, where the focus sits. Product sellers: frame the tab as "the work buyers fund" (data, AI, cloud or engineering workloads that run on the seller's kind of product).

=== PHASE 3: VENDORS (services) OR INSTALLS AND RIVALS (product) ===
Services:
1. Global ranking: ecosystem_get_vertical_outsourcing_vendors {"analysis_entity":"<V>"}: rows {name, size} (top 50); note the seller's global rank and count. When the seller is not on it, take its global records in the vertical from get_deals_service_provider_v3 {"response_data":{"primary_verticals":{"OR":["<V>"]},"service_providers":{"OR":["<seller exact name>"]}},"pagination":{"limit":5,"offset":0}}, and the rank-against-global table says which tool each global count comes from.
2. Regional ranking: get_deals_service_provider_v3 {"response_data":{"primary_verticals":{"OR":["<V>"]},"hq_locations":{"OR":[<countries>]}},"pagination":{"limit":25,"offset":0}}. When the seller is not in the 25, one call with "service_providers":{"OR":["<seller exact name>"]} added gives its regional count; write "below 25th (row 25 holds N)". Draup has no total for the region: shares are against the top-25 sum and say so.
3. Named firms (DEFINITIONS, Firms): for the three named firms and regional ranks 4 and 5 (five calls; the seller's comes from Phase 2 step 3), get_deals_workloads_v3 with the vertical, the countries and "service_providers":{"OR":["<firm exact name>"]}, limit 20: who leads each focus workload. The filter is a contains match, so a short name (e.g. "Orvex", "Halvard") can sum several entities: check the step 2 provider names, and when two share the stem, say so in a gap.
4. The seller's regional customers (the largest share names every account tied for it): get_deals_customer_v3 {"response_data":{"primary_verticals":{"OR":["<V>"]},"hq_locations":{"OR":[<countries>]},"service_providers":{"OR":["<seller exact name>"]}},"pagination":{"limit":100,"offset":0}}. Concentration (the share of the seller's regional records at its largest customer) is a position fact.
5. vendors.blocks: bars "Regional vendor ranking" (top 25, firm keys on named firms, the seller marked me; below 25, its row added at the foot with firm "s" and me true, named with the seller's name only: the page adds "(us)"); a table "Regional rank against global footprint" (vendor, regional rank, region records, share of top 25, global records, share of its global book in the region; our ratios), me_row on the seller; a leaders block "Who leads each <focus> workload" {workload, leaders [[name, records, firm key or null]] (top three among the named firms and the regional top 5), us (the seller's regional records, e.g. "50 records")}; bars of the seller's regional customers (seller colour).
Product:
1. Seller products: get_tech_stack_product_data {"id":<tech_stack_product_id>} for the seller's top three to five products from Phase 0 step 2: sub-category and developer (exact spelling, e.g. "Tessaline", "Corvane Software, Inc."). The flagship is the most-used product carrying the seller's brand or matching FOCUS (an acquired product without the brand is named as such on Method). Its sub-category and those of the next products are the names for step 2.
2. Rivals: KNOWN RIVALS when given; otherwise read the stack of the largest regional accounts running the seller (fetch that list once at limit 15; Phase 4 step 3 reuses it): get_universe_companies_v3 (Phase 4 step 1 shape) with "tech_stack_developer_companies":{"or":["<seller developer>"]}, limit 15, then get_account_tech_stack_products_v3 {"id":<that account>,"response_data":{"tech_stack_sub_categories":{"or":[<sub-category names exactly as step 1 returned them, e.g. Data Warehouse Software, Analytics Platforms Software; never guessed names>]}},"pagination":{"limit":50,"offset":0}}. With fewer than three rival developers there, read the second and third accounts, then the flagship's whole tech_stack_category (e.g. Security Software) at the first account, limit 100 (rows come alphabetically: page with offset when full). Run get_tech_stack_product_data on up to eight candidate products (sub-category, developer, accounts_total_count) and pick the three developers with the largest competing set (competing products summed, one per sub-category, flagship or neighbouring). A candidate developer's other products: get_account_id {"type":"universe","search_key":"<developer>"} then get_account_key_solution_offerings_v3 {"id":<id>}; a large vendor's list may miss its competing product, so fall back to products in account stacks. A candidate in a neighbouring sub-category (firewall management beside secure web gateway) is a loose rival: say so on Method. Record in meta.resolution why each was picked or dropped. A rival's competing products are its tech_stacks names (e.g. "Skyvault Warehouse", "Skyvault Data Processing").
3. Installs, get_universe_companies_count_v3: for the seller with "tech_stack_developer_companies":{"or":["<seller developer>"]} and for each rival with "tech_stacks":{"or":[<its competing products>]}, in response_data beside primary_verticals and hq_locations: all companies (no vertical, no region, once per firm); each vertical globally; each vertical in the region; each vertical in the region with "filters":{"employee_count":{"min":1000}}, only when the Phase 1 staff-count coverage is 10% or more (otherwise skip and say so in a gap). For a like-for-like line the seller may also be counted with tech_stacks on its flagship set; say which count each bar uses. For the seller only, per country when there is more than one (or the smaller countries, with the largest as the remainder, labelled as our subtraction).
4. Platform postings: talent_demand_visualize_job_post_ym_v3 {"response_data":{"primary_verticals":{"or":["<V>"]},"locations":{"or":[<countries>]},"keywords":{"or":["<one plain platform word, e.g. Tessaline>"]}},"filters":{"job_post_date":{"min":"<LAST24 start>","max":"<LAST12 end>"}}} once per firm per vertical. It returns calendar-month buckets keyed "MM-YYYY": sum them into LAST12 and PRIOR12 (growth is inferred_link). Below 20 postings in either window, write "too few to read" instead of a growth rate. A keyword that is also a common word or place name over-matches: use the full brand (e.g. "Pellucid Networks" rather than "Pellucid") and say so in a gap. A multi-product brand (e.g. "Skyvault") counts postings for all its products: prefer the competing product's name when it has 20 or more postings in both windows, and say which was used. Never present postings as installs.
5. The services firms doing the work in the vertical: get_deals_service_provider_v3 with the vertical and countries, limit 10: partner candidates, not rivals.
6. vendors.blocks per vertical: bars of installs in the region (firm colours, seller me, legend true, span 1); pairbars of postings naming each platform (span 1); a table "footprint by platform" (platform, global installs in the vertical, region installs, region share of global, region installs at 1,000+ staff, share of regional companies; our ratios), me_row 0; bars of the services firms with the most regional deal records (span 1). Once for all verticals: bars of the seller's installs by country.
Both:
7. vendors.read: two or three lines with markers. meta.position: {line (one or two sentences with markers: services, the seller's regional rank, strongest workloads and customer concentration; product, the seller's installs against the rivals and its reach as a share of companies), rule (one plain sentence: what the position is read from, and that counts are records or companies, not value)}.

=== PHASE 4: ACCOUNTS TO WATCH (per vertical) ===
1. Largest accounts: get_universe_companies_v3 {"view_name":"About Company","pagination":{"limit":25,"offset":0,"sortBy":"it_spend","sortType":"DESC nulls last"},"response_data":{"primary_verticals":{"or":["<V>"]},"hq_locations":{"or":[<countries>]}}}. Check the rows come back in descending IT spend and count how many carry an IT spend value: rows without one come last in Draup's own order, unranked (say "N of 25 carry IT spend"). Tests below against "the 25th account" use the last row with a value. Keep per row: account_name, hq_country, total_workforce, revenue {value, year}, revenue_growth, it_spend {value, year}, r_n_d_spend, service_providers (a list capped at 10 names), num_of_active_workflows. For an engineering R&D focus, run it again with sortBy "r_n_d_spend", limit 15; accounts with no R&D value sort last and drop out: name them in a gap.
2. Leave out, and name in the block note and a gap, rows that cannot be right: IT spend above $0.15m per employee (Draup IT spend is a modelled share of revenue, so holding companies and asset managers run far above it), IT spend above 50% of revenue, data years more than two years before RUN DATE, and rows whose own description or industry field is plainly outside the vertical (a shopfitter or an investment firm under healthcare). A row whose name only suggests a foreign HQ (a regional tag on a foreign-named company) is flagged in the note, not dropped.
3. Services: whether the seller works there = its regional records with that customer (Phase 3 step 4), else "Listed" when the account's service_providers names it, else "No record" (the list is capped at 10 names: say so in the note). Product: whether the seller runs there, from the same list with "tech_stack_developer_companies":{"or":["<seller developer>"]} (runs it) and with {"not":["<seller developer>"]} (whitespace), limit 15 each. An account in the largest 25 and in neither 15-row list is "Yes*" when its IT spend is above every whitespace account (our reading of two sorted lists); with no IT spend, or otherwise, "n/a", never "Yes*". When the largest whitespace account spends less than the 25th largest account, all 25 run the seller: say so, it is a finding.
4. Most outsourced-to accounts: get_deals_customer_v3 {"response_data":{"primary_verticals":{"OR":["<V>"]},"hq_locations":{"OR":[<countries>]}},"pagination":{"limit":30,"offset":0}} (all vendors). Rows carry only a name and a count, so never drop one: flag in the note rows that look outside the vertical or region (investment firms whose records may be portfolio deals, a phone maker or an agency under an industrial filter, a name suggesting another country).
5. Top hiring accounts in the region: talent_demand_top_companies_v3 {"response_data":{"primary_verticals":{"or":["<V>"]},"locations":{"or":[<countries>]}},"filters":{"job_post_date":{"min":"<LAST12 start>","max":"<LAST12 end>"}},"pagination":{"limit":25,"offset":0}}. It includes employers HQ-ed elsewhere that hire in the region, and staffing and recruitment firms tagged as ordinary companies (the tool's exclusions key does not remove them): keep every row and say in the note that recruitment agencies may be among them, without judging which by outside knowledge.
6. accounts.blocks per vertical: a table of the 15 largest accounts by IT spend (account, HQ, revenue with growth, IT spend in USD m, and the seller column), me_rows on the rows where the seller is absent (product) or present (services; say which in the sub); services with an R&D focus add the R&D-sorted table with the top providers; product adds the whitespace table (account, HQ, staff, revenue with growth, IT spend), 12 rows; bars of the most outsourced-to accounts (sub: the seller's records there, services); bars of the top hiring accounts. Optional within budget: ecosystem_get_organization_increasing_workforce {"analysis_entity":"<V>"} as bars of the fastest-growing workforces (global list with no country field, growth in attrition_percent; keep only names on another regional list on the page).
7. accounts.read: two or three lines with markers: who the big buyers are, which run or use the seller, where the whitespace is.

=== PHASE 5: TECH AND TALENT (per vertical) ===
1. ecosystem_get_vertical_techstack_growing {"analysis_entity":"<V>"} (companies adding each product, global): keep 10 to 16 products after the noise rule. For a product seller, say where the seller and its rivals appear, or that they do not. Popular stacks (ecosystem_get_vertical_techstack_popular) only within budget.
2. talent_demand_visualize_digital_products_v3 with the Phase 2 step 4 filters, limit 30, for both windows: products named in postings (drop a "(Generic Product)" row duplicating a named one, e.g. "Skyvault Cloud (Generic Product)" beside "Skyvault Cloud"). talent_demand_visualize_core_skills_v3, LAST12, limit 20. talent_demand_visualize_job_post_ym_v3 over LAST24 (no keyword): the vertical's monthly postings; its LAST12 and PRIOR12 sums give the market change used for momentum (keys come as "MM-YYYY" ordered by count: re-sort by month and write them "YYYY-MM"). The series block shows the LAST12 months.
3. tech.blocks per vertical: bars of growing stacks (span 1, the seller's product as me with its colour if present); pairbars of products in postings (8 to 12 products relevant to the focus, span 1); bars of core skills (span 1); a series block of monthly postings (span 1, sub with the total as a marker). tech.read: two or three lines with markers.

=== PHASE 6: PRIORITIES AND TRENDS (per vertical) ===
1. ecosystem_get_vertical_key_priorities {"analysis_entity":"<V>"}: usually 50 priorities, five in each of ten functions. Keep the 8 to 12 bearing on the FOCUS, each {title (as Draup writes it), category (Draup's function), fit (DEFINITIONS), line (the first sentence of Draup's description), examples (the company names Draup's description gives)}. get_vertical_key_trends returns the same 50: call it only when priorities return nothing.
2. Startups: ecosystem_get_vertical_organization_top_startups {"analysis_entity":"<V>","response_data":{"locations":{"or":[<countries>]}}} (country names work, though the tool describes city areas): name and momentum_index only (no funding fields); keep the top 10.
3. priorities.blocks per vertical: a priorities block (note: how many of the 50 are not shown and in which functions) and bars of startups (lab with one decimal). priorities.read: two or three lines with markers, examples named only as Draup names them. What a startup does is not in Draup: describe startups only as "by their names" or not at all.

=== PHASE 7: PLAYS AND THE SCAN ===
1. Find three to five plays from what the tabs show: where a large or growing pool meets a Direct priority and the seller's right to win (or its absence, which makes a build or partner play). Score each (DEFINITIONS) and rank by confidence, then by the number of strong scores, then direct plays (attack, expand) ahead of partner and build plays, then by the size yardstick's raw number.
2. plays.items: {rank, title (plain, under 60 characters), vertical (Draup name, or "" when it spans verticals), segment (who, in words), area (the workload or product area), kind, evidence (two or three lines with markers), right_to_win (one sentence with markers, or "Draup shows no ..."), competition (one sentence: who leads there, with markers, or what was not checked), accounts (two to four named entry accounts from Phase 4 lists, each {name as Draup writes it, why: one short line from Draup, with a marker where it states a number}), moves (two or three first moves: campaign, content, partner, account team; [[fill-ins]] for what only the seller knows, e.g. [[reference customer]]), conf, scores {size, momentum, fit, right}}. Never name people. plays.rule: the scoring rule in one line. plays.avoid: three lines.
3. scan: {thesis (two sentences with markers: how big and where the market is moving; where the seller should play first), position (= meta.position.line), numbers (four [value, label, note with a marker]: one global figure labelled global, one regional count, one momentum figure, one seller figure), moves (three {kind up|down|new, title, line with markers}: what is growing, what is new, what is falling), plays (one line each: {rank, title, line (one sentence of advice with no figures), conf}), avoid (three or four lines: always "do not present the global spend figures as the region's market" and "do not quote counts as share or value"; plus any sensitive signal and any play-specific trap)}.
4. meta: thesis (= scan.thesis), lead_finding (one sentence with markers: the single most useful fact for the seller), kpis (six [label, value, note]: vertical IT spend with "growth · global", R&D spend or a second vertical's IT spend with "· global", companies in region, $1bn+ accounts, the seller's regional rank (services; when it is outside the top 25, its regional record count with "below the top 25" as the note) or installs (product), plays found with how many High), field_nodes (up to 14 {kind account|vendor|seller, v, lab, firm}: the largest accounts by IT spend as account nodes, the named firms as vendor nodes, the seller as the seller node; v is IT spend for accounts and records or installs for firms).
5. takeaways: one or two short lines per tab (scan, size, demand, vendors, accounts, tech, priorities, plays), with markers.

=== PHASE 8: LEDGER AND CHECK ===
Write every fact the page uses as a ledger row: id, statement (plain, as used), value, tool, record (the filter, e.g. "Automotive, 8 countries, sortBy it_spend"), asof (RUN DATE for live counts; the data year where Draup gives one), status, note (caveat, e.g. "Global figure; Draup has no regional split", "Our ratio"). Drop rows nothing on the page uses unless a gap or the Method tab relies on them. If you can run code, compute counts, ratios, growth and the claim check from the raw tool outputs with a script, not by hand.
Claim check (run it yourself before rendering): collect every {{id| marker and [[token]] in the string values of the data block; each id must be on the ledger; every sentence in the thesis, lead_finding, position line, reads, moves, play evidence, right_to_win and competition that holds a digit, a percentage or a named account has every such number and account name inside a marker (one marker does not cover the rest of the sentence); check this with a script that strips the markers and looks for leftover digits. Advice is exempt: moves on play cards, avoid lines and scan play lines (which therefore carry no unmarked digits). Company names in a priority card's examples come from Draup's priority text and are covered by the priorities fact. Fix before rendering.

=== DATA RULES AND GAPS ===
- Every number equals what Draup returned, with its unit and period. Money: Draup ecosystem figures in USD; universe account figures in USD millions with the fiscal year. Sums across separate filters are written as "about" or not made.
- If a tool errors or returns nothing, try once with a different filter or spelling, then record the gap. Never fill a gap with a guess: null or [] plus a plain line in meta.gaps {tab, text}, tagged with the tab it affects (scan, size, demand, vendors, accounts, tech, priorities, plays, ledger, method).
- When a list returns as many rows as the limit, write "top N, may be more".
- Markers render in prose fields: thesis, lead_finding, position.line, read, line, note, sub, evidence, right_to_win, competition, why, takeaways, table cells and stat notes. seller_type_reason and scan.numbers notes render markers too. Never put a marker in titles, labels, KPI tiles (meta.kpis), resolution lines, gaps, sources or calls: those show as plain text.
- Never infer contract values, market share by value, revenue in a region, win rates or budgets. Draup's account IT spend is a Draup model; say so once in a size or accounts gap.
- No people on this page: the Buying committee map and the Executive meeting brief cover them.
- Never use he, she, him, her or his for anyone. No em dashes or en dashes anywhere. No flattery, no marketing adjectives. Plain, specific, numbers first.
- Call budget: about 45 to 70 Draup calls for a services seller in one vertical and 80 to 110 for a product seller (the per-play momentum pairs and incumbent checks add about 20), plus about 30 per extra vertical. Skip increasing workforce from the start when the region is a small part of the vertical. Near the budget, skip in this order: popular tech stacks, increasing workforce, startups, the R&D-sorted accounts list, per-country seller installs, rival installs at 1,000+ staff, vendor workload mixes beyond the top three. Name what you skipped in a method gap.
- Record every Draup call in meta.calls as {n, tool, params (a short string), result (a short string)}.

=== DATA BLOCK ===
One JSON object.
{
 "meta": {"seller", "seller_id", "seller_type": "services|product", "seller_type_given": bool, "seller_type_reason" (one sentence with markers on both numbers), "verticals": [{"name" (Draup name), "short", "given" (the seller's words)}], "region" (as given), "region_short", "countries": [], "focus", "built": "RUN DATE", "thesis", "lead_finding", "position": {"line", "rule"}, "kpis": [["label","value","note"]], "firms": [{"key","name","short","id"}], "field_nodes": [{"kind","v","lab","firm"}], "resolution": ["one line each: seller match, verticals, countries and spellings, rivals or named firms and why, install filters, seller type"], "calls": [{"n","tool","params","result"}], "gaps": [{"tab","text"}]},
 "scan": {"scope" (optional, one line under the headline), "thesis", "position", "numbers": [["value","label","note"]], "moves": [{"kind","title","line"}], "plays": [{"rank","title","line","conf"}], "avoid": []},
 "size" | "demand" | "vendors" | "accounts" | "tech" | "priorities": {"question", "scope" (one line: what the tab measures, and which figures are global), "blocks": [block], "read": [], "used_text" (one short line naming the tools the tab rests on)},
 "plays": {"question", "scope", "rule", "items": [{"rank","title","vertical","segment","area","kind","evidence":[],"right_to_win","competition","accounts":[{"name","why"}],"moves":[],"conf","scores":{"size","momentum","fit","right"}}], "avoid": []},
 "takeaways": {"scan":[],"size":[],"demand":[],"vendors":[],"accounts":[],"tech":[],"priorities":[],"plays":[]},
 "facts": [{"id","statement","value","tool","record","asof","status":"draup|inferred_link","note"}],
 "sources": ["one line: the Draup connector and call count, and that no web pages were opened and nothing was sent"]
}
Every block has "type", "title", optional "sub" (one line), optional "vertical" (the Draup name; set it on every per-vertical block when there are two or more verticals), optional "note" (small, under the block), optional "span" (1 = half width; default full width, except stats). Types:
- stats: "items" [["value","label","note"]] (four tiles).
- bars: "unit", "rows" [{"name","v","lab" (shown value, optional),"sub" (optional),"firm" (key, optional),"me" (bool, optional)}], optional "legend": true (shows the firm colour legend).
- pairbars: "a_label", "b_label", "rows" [{"name","a","b","delta" ("+18%")}].
- table: "headers" [], "rows" [[cells]], "num" [indexes of right-aligned columns], optional "me_row" (index) or "me_rows" [indexes].
- leaders: "rows" [{"workload","leaders":[["name",n,"firm key or null"]],"us"}].
- series: "months" ["YYYY-MM"], "series" [n or null] (whole months, so "partial" stays false).
- priorities: "items" [{"title","category","fit":"Direct|Adjacent|Context","line","examples":[]}].
- cards: "items" [{"title","kicker","line","chips":["plain text"],"foot"}].
- chips: "items" [["text","tone"]] (tone acc|good|heat|part|line).
- prose: "text".
question on each tab is the tab's question from the story table, with the seller, verticals or region where it reads better.

=== RENDERING ===
Write the page yourself: put the JSON in <script id="data" type="application/json"> and draw every panel from it with plain JavaScript (no external chart or UI libraries), so the words and numbers on the page are exactly those in the data. Turn {{id|words}} into <mark> elements with a tooltip (statement, value, tool, record, as of) that jump to the ledger row on double-click, [[x]] into a grey mono chip "[x]", and **x** into bold.

=== PAGE SPEC ===
Title "[Seller] market scan: [verticals], [region]". Max content width 1200px; works from 360px; light and dark mode.
A. MASTHEAD (dark band): slug line in mono caps "Market opportunity scan · Prepared for [Seller] · [date]" with chips for seller type and "Prep only · nothing sent"; "[Seller] market scan: [verticals], [region]" very large, the seller underlined in teal; "Focus: [focus] · [countries]" in one line; the thesis in italic serif with its markers underlined; six KPI tiles; a market-field graphic beside the title: the region at the centre, account nodes in grey sized by IT spend, firm nodes in their colours, the seller node teal, each with its label.
B. STORY RAIL: one step per tab; clicking opens the tab; scrolls sideways on phones.
C. TAB BAR: sticky, real tabs (role="tablist", one panel visible at a time, arrow keys move between tabs, each deep-linkable by #id). Each panel opens with "Step N", the question headline, one line of scope and the tab's takeaways; with two or more verticals, tabs 2 to 7 show a vertical switch (All, then each vertical) that filters blocks by their vertical; blocks sit in a two-column grid (span 1 = half width, stacking to one column under 900px); "Our reading" lines follow; gaps show in a "Draup data gaps on this tab" callout; it ends with a mono line "Draup data used: [used_text]".
D. TAB CONTENT
1 Scan on a page: the seller's position line in a card with the rule beneath; the thesis in a large card; plays ranked as rows (rank number, title, line, confidence pill); the market in four numbers as stat tiles; three movement cards tagged Growing, New or Falling; Do not; a Copy scan button that copies a plain-text version (thesis, position, plays with confidence, numbers, Do not).
2 to 7: the blocks in order, drawn by type: stats as tiles; bars as horizontal bars with the value at the end (firm colours, the seller's row bold); pairbars as two bars per row (last 12 months in the accent colour, prior 12 lighter) with a delta chip coloured up green and down red; tables with mono uppercase headers, right-aligned numbers and highlighted me rows; leaders as one row per workload with three chips in firm colours and the seller's count; series as monthly columns with a partial month lighter; priorities as cards with a left border by fit (Direct teal, Adjacent accent, Context grey), the category, the line and "e.g." examples.
8 Where to play: one card per play (rank, title, kind tag, confidence pill, vertical tag when there are several; segment and area; four score chips (size, momentum, fit, right to win) coloured strong green, some amber, weak grey; three columns: evidence, right to win and competition, first moves; entry accounts as chips with their reason on hover); the scoring rule above the cards; Do not under them.
9 Fact ledger: tiles (facts by status, highlights on the page, distinct facts used, Pass or Fail claim check, fill-ins listed); a status filter; the table (id, statement, value, tool, record, as of, status pill), each row an anchor the highlights jump to.
ref Method & gaps: seller with id; seller type and the decision; verticals with the seller's words; region and countries; focus; run date; position rule; play-scoring rule; resolution lines; lead finding; the gaps by tab; every call; sources.
Charts, all tabs: inline SVG or CSS only; a legend whenever two or more colours carry meaning; tooltips on every bar; aria-labels; captions naming the source; tabular numbers.

=== DESIGN SYSTEM (use exactly) ===
Fonts: Archivo (display and body), IBM Plex Mono (eyebrows, chips, labels, dates, sources), Newsreader italic (thesis), with system fallbacks.
Light tokens: --bg #ecf0f3; --surface #fbfcfd; --surface-2 #e1e7ec; --ink #10171e; --ink-2 #364552; --muted #5b6a77; --rule #cfd8df; --grid #dde4ea; --accent #1f5f9e; --accent-ink #164a7d; --accent-soft #dbe7f2; --good #2f7d4f; --good-soft #dcefe3; --heat #a4560f; --heat-soft #f4e4cf; --band #10233a; --band-ink #e8f0f7; --band-muted #9fb3c6; --band-line #2c4663; --mark #f6dfa6 and --mark-line #c98a12 (fact highlight); --risk #c23b3b; --idx-high #1f5f9e; --idx-med #7ea3c7; --idx-low #c3cfd9; firm colours --f0 #22766c (seller, teal) with --f0-soft #d5ebe7, --f1 #b4561a (orange) with --f1-soft #f6e2d2, --f2 #7347c9 (violet) with --f2-soft #e9e1f7, --f3 #8a6a10 (ochre) with --f3-soft #f3ead0.
Dark tokens (prefers-color-scheme: dark unless data-theme="light", and [data-theme="dark"]): --bg #0d1217; --surface #141b22; --surface-2 #1b242d; --ink #e5ecf2; --ink-2 #b6c3cf; --muted #8d9cab; --rule #29353f; --grid #212b35; --accent #5d9ad6; --accent-ink #8ab9e6; --accent-soft #17293a; --good #6cc08f; --good-soft #16301f; --heat #e39b4c; --heat-soft #3a2a18; --band #0a1621; --band-ink #e5ecf2; --band-muted #8ea3b6; --band-line #1f3349; --mark rgba(240,179,80,.22); --mark-line #e0a84a; --risk #ec6f6f; --idx-high #5d9ad6; --idx-med #35587a; --idx-low #26313b; --f0 #5cc0b2 with --f0-soft #14302c; --f1 #e39b4c with --f1-soft #3a2a18; --f2 #a88ae8 with --f2-soft #2a2140; --f3 #d0b04e with --f3-soft #332a10.
Confidence pills (mono caps, 3px radius): High solid --good with --surface text; Medium --accent-ink on --accent-soft; Low --ink-2 on --surface-2 with a 1px dashed --muted border. Score chips: strong --good on --good-soft; some --accent-ink on --accent-soft; weak --muted with a 1px --rule border. Fit borders: Direct --f0, Adjacent --accent, Context --rule.
Fact highlight: background linear-gradient(transparent 58%, var(--mark) 58%), 1.5px bottom border in --mark-line, cursor help.
Type: title clamp(2.6rem, 7.4vw, 5rem), weight 800, font-stretch 72%. Tab headlines 1.75rem, weight 750. Eyebrows and chips: mono, 0.58 to 0.72rem, uppercase, letter-spacing 0.05 to 0.09em. Body 0.95rem, line-height 1.55, prose max 70 characters wide. Chips 3px radius; pills 10px; cards 6px radius with 1px rules; tables with mono uppercase headers on --surface-2 and horizontal scroll on small screens; respect prefers-reduced-motion.

=== FINAL CHECK BEFORE YOU PUBLISH ===
- Seller resolved to its operating company; verticals are Draup names that returned data; every country returned companies, with the spelling that worked.
- Every ecosystem figure on the page is labelled global; no global figure is called the region's market.
- The seller-type decision states both numbers.
- Counts are called records, companies, installs or postings, never value or share of wallet; shares say what they are shares of.
- Momentum compares the same two 12-month windows; a workload missing from one window is never drawn as a pair.
- Tech-stack noise is filtered and the filter is said.
- Data-error rows (tiny staff with huge spend, foreign HQs under a regional tag, stale years) are left out and named.
- Every play has four scores, a confidence that follows the rule, named entry accounts from Draup lists, and is marked as our reading; weak right to win is build or partner.
- Product plays: size is the entry accounts' IT spend against the other plays, momentum is read at the entry accounts, every attack play names its incumbents, and a partner play's right is the seller's own link to the partners.
- Every pair of windows on the page is LAST12 against PRIOR12 in whole months.
- No people, no sensitive signal used as a hook.
- Every {{id| marker resolves to a ledger row; every fact-stating sentence carries one; the claim check passes.
- No em or en dashes, no he, she, him, her or his, nothing invented.
```

## Chat version for ChatGPT and Microsoft 365 Copilot

A structured answer in the chat instead of an interactive page. Replace the `[bracketed]` parts in its INPUTS block.

```text
Act as my industry analyst. Use Draup for Sales for every fact.

INPUTS (edit these)
- Vertical: [industry, e.g. Aerospace & Defense]
- Region (optional): [default: my territory from setup; e.g. Europe, or North America]
- What I sell: [one line, e.g. PLM software — skip if you ran the start-here prompt]

STEPS
1. Resolve the vertical (a sub-industry with zeros: use its parent) and [Region] to Draup's names. If the region doesn't resolve, use Draup's nearest values (e.g. "Northern America" = US and Canada) and list their countries.
2. The vertical's revenue, IT spend and R&D spend, latest year, with growth (global totals).
3. The vertical's key priorities: pick the 5 that fit [What I sell], with dated proof from the 2 largest employers in [Region] in that function. If there are none, say so first and use those 2 employers' dated priorities, labelled "company proof, not industry-wide".
4. Top buyers: the 10 largest parents by workforce, primary vertical [Vertical], HQ in [Region], with revenue; count subsidiaries once. Total their revenue as the regional size. Flag any that sell what I sell. Rivals I named: note who runs them at High or Medium usage (ignore Low; say so).
5. Growing technologies: up to 5 relevant to [What I sell], or "none relevant in Draup".
6. Services sellers only: top outsourcing vendors (no agencies, staffing or research firms) and top 5 workloads, with active engagements (Draup-derived).
7. For the best-fit top buyer: its top 3 executives in that function and top 90-day news item. If it is a top-3 giant, also pick the best-fit mid-size buyer.

OUTPUT
- Bottom line: 2 sentences — the state of [Vertical] in [Region] and what it means for [What I sell].
- Recommended next step: a named person (name, full title), the action and a dated why-now; if missing, the title to find. Add the mid-size buyer if picked.
- "The numbers": Metric | Value ($B) | Growth % | Year: revenue, IT and R&D spend (global; "year not given" if omitted), then the top-10 buyers' revenue in [Region].
- "Top priorities": Priority | Dated proof (company, quarter) | Likely owner | Fit.
- Gaps: what Draup didn't have — worth asking in discovery.
- Detail: top buyers (rivals present); growing technologies; outsourcing (services sellers); exclusions.

RULES
- Name any company that makes up over a third of a total.
- If a vertical total looks implausible (e.g. R&D under 0.1% of revenue), show it as "Draup figure, unverified".
- "Fit" is judgement (Draup ties no priority to a seller). Vertical lists are a fixed top 50; say so once.
- Flag off-vertical, sanctioned or state-owned buyers. IT spend tracks revenue, so its growth is no trend.
- No generic tools (office suites, chat assistants) in technology lists. If I ask for a slide: 5 bullets + 1 table.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Date every fact. If Draup has no data, write "Not in Draup"; never fill gaps from memory. If a name returns nothing, retry once with Draup's spelling and say which worked.
- Unless I say otherwise, narrow hiring, priority and workload pulls to the business function closest to What I sell; map a function to its main workloads and say which.
- News: the company must be the actor. Drop stock chatter, political commentary, charity, awards, passing mentions, look-alikes, sister companies and re-dated stories. Keep any item that bears directly on What I sell, even if it's normally noise. Give date, source and headline.
- If sources conflict on a name or number, say so and don't repeat either as fact; treat single-source figures as unverified.
- Quarter and year labels follow the company's fiscal calendar and can run ahead of the calendar year; say so when they do.
- Counts apply every filter I set.
- People: check titles against the function; flag subsidiary or branch staff; mark C-level profiles whose tenure or past employers don't fit "verify" and keep them out of drafted copy. No senior owner: pull the next page of 10 in the function once and look for Chief, EVP, CIO or "Head of" titles. End any list of people with one line: profiles found in the function, pages read, and how many were dropped and why.
- At most 2 tables up front (5 columns, 10 rows); reference tables go under "Detail". Keep to about 450 words including tables, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Bottom line and next step first: a one-page snapshot of [Vertical] in [Region]: global size and growth plus the top-10 buyers' regional revenue, the 5 priorities that fit [What I sell] with dated company proof, and who to call first.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer (page or chat version).

```text
Turn the top 3 priorities into a 5-slide point of view for [What I sell].
```

```text
Which 10 companies in [Vertical] in [Region] hire most per 1,000 staff right now?
```

```text
Show the outsourcing league table for this vertical in [Region] (services sellers).
```

## Tips for better results

- Draup's industry totals are global and labelled so; the regional picture comes from company counts, named accounts' spend, deal records, installs and job postings in REGION.
- If one giant dominates a total (one retailer's R&D, say), the snapshot names it; discount the growth figure accordingly.
- Fit (Direct, Adjacent, Context) is Claude's call, not a Draup score. Challenge it.

## Related prompts

- [AI and emerging use-case map](../../prompts/14-industry-intelligence/ai-use-case-map.md): Use cases ranked by hiring and investment momentum, timed as now, next or later, with the leading accounts and the skills behind each.
- [Account dossier](../../prompts/01-account-research/account-dossier.md): An interactive dossier: thesis, headline numbers, ranked plays, install base or service footprint, partners and competition, people, priorities and financials.
- [Who wins services work in a vertical](../../prompts/14-industry-intelligence/vendor-league.md): Who really wins outsourcing work in a vertical, after removing agencies and staffing firms, plus top workloads and buyers, where your firm ranks, and who to call first.
- [Thought leadership data pack](../../prompts/16-content-and-enablement/thought-leadership.md): Headline statistics, trend charts, lines from earnings calls, named examples and a suggested outline for a white paper, blog or webinar.
- [Find where a vertical's teams sit](../../prompts/14-industry-intelligence/talent-hubs.md): The metros where an industry's IT and R&D teams are concentrated, hubs that host both, where to focus, and a named person at the biggest local employer.

<details>
<summary>Under the hood: Draup tools this prompt typically uses</summary>

`build_company_filters_v3`, `ecosystem_get_organization_increasing_workforce`, `ecosystem_get_vertical_it_spend`, `ecosystem_get_vertical_key_priorities`, `ecosystem_get_vertical_organization_top_startups`, `ecosystem_get_vertical_outsourcing_vendors`, `ecosystem_get_vertical_outsourcing_workloads`, `ecosystem_get_vertical_revenue`, `ecosystem_get_vertical_rnd_spend`, `ecosystem_get_vertical_techstack_growing`, `ecosystem_get_vertical_techstack_popular`, `ecosystem_vertical_map_data_it`, `ecosystem_vertical_map_data_r_and_d`, `get_account_details_v3`, `get_account_financials_v3`, `get_account_id`, `get_account_key_solution_offerings_v3`, `get_account_tech_stack_products_v3`, `get_deals_customer_v3`, `get_deals_landing_data`, `get_deals_service_provider_v3`, `get_deals_workloads_v3`, `get_tech_stack_product_data`, `get_universe_companies_count_v3`, `get_universe_companies_v3`, `get_vertical_key_trends`, `talent_demand_top_companies_v3`, `talent_demand_visualize_core_skills_v3`, `talent_demand_visualize_digital_products_v3`, `talent_demand_visualize_job_post_ym_v3`, `talent_demand_visualize_workloads_v3`

Status: **tested live**. Prompt id: `market-market-scan`.

</details>

---

[Back to Industry and market intelligence](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-team-and-stage) · [Playbooks](../../playbooks/README.md) · [Glossary](../../guides/glossary.md)
