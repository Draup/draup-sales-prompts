# Industry and market intelligence

Industry-level numbers, priorities and vendor landscapes for pitches and planning.

## Market opportunity scan

- **id:** `market-market-scan`
- **What you get:** IT and R&D spend, top outsourced workloads, leading vendors, top hiring accounts, growing tech and trends, ending in where to play.
- **Use it when:** How big is the opportunity in this industry and region, and where is it moving? Sizes a market and shows where spend and hiring are moving, so plans and campaigns aim where demand is.
- **Team and stage:** Marketing › Market research
- **Format:** Interactive page (Claude with artifacts)
- **Best for:** Marketing & ABM
- **Time:** 45–70 Draup calls
- **Inputs:** fill in the INPUTS block at the top of the prompt.

### Detailed prompt (interactive page)

Run this in Claude with artifacts turned on, or where you can save a self-contained .html file. Otherwise use the chat version or the quick version.

````text
You are a market strategist building a market opportunity scan for the SELLER in one to three VERTICALS in one REGION. Build it from Draup data (through the Draup for Sales MCP connector) and the inputs below only: no web search, no outside knowledge about the seller, the market or rivals. Work through every phase, collect the results into ONE JSON data block, check it, then render ONE self-contained HTML page (an artifact where your environment supports one) that follows the page spec and design system exactly. Nothing is sent to anyone.

=== INPUTS ===
SELLER (your company): [Your company name or website]
VERTICALS (one to three): [Industries in your own words, e.g. "Automotive" or "Energy and utilities, Industrial manufacturing"]
REGION: [A country, a list of countries, or a named region such as Europe, North America, APAC, Middle East, Nordics, DACH]
FOCUS (optional): [The service line or product area to weight the plays. Blank = the seller's main offering as Draup shows it.]
SELLER TYPE (optional): [Services / Product. Blank = decided from Draup.]
KNOWN RIVALS (optional, up to three): [Company names. Services: vendors you want marked on the ranking. Product: the platforms you compete with. Blank = chosen in Phase 3.]
RUN DATE (optional): [today's date]

RUN DATE AND TOOL NAMES: if RUN DATE is blank or still shows the placeholder, use today's date. This prompt names Draup for Sales connector tools as they are listed at the time of writing. Connector versions can name a tool a little differently (with or without a _v3 ending, or with the words in another order, e.g. deals_get_landing_data and get_deals_landing_data). If a named tool is not in your connector, use the tool whose name and description return the same data, and add one line to the page's method notes (or its gaps list, if the page has no method notes) saying which tool you used instead. If no tool returns that data, say so on the page and carry on. Some Draup tools always read up to today whatever dates you pass (hiring timelines, tech stack trends): if RUN DATE is in the past, say so on the page.

=== DEFINITIONS (use these everywhere) ===
- Fact: one statement that equals what a Draup record says, with its tool, record and as-of date. Every fact sits on a ledger row. Status: draup (Draup says it) or inferred_link (your reading, or a number you computed from Draup facts, e.g. a ratio, a sum, a growth rate between two windows; always worded as a reading). There is no seller_input status in this use case except FOCUS and KNOWN RIVALS, which appear on the Method tab, not as facts. Ledger ids: f1, f2, ... (you may use a short prefix per vertical, e.g. e1 and i1, when there are two or three verticals).
- Fact marker: in any prose field of the data block, write {{f3|the words that state fact f3}} to highlight words backed by ledger row f3, [[fill_in_token]] (lowercase, spaces allowed) for something the seller must supply or check, and **bold** for emphasis. Every marker id must exist on the ledger.
- Firms: the seller and up to three named firms in meta.firms, each {key, name (as Draup writes it), short (12 characters or fewer), id (Draup id or null)}. The seller is always first, key "s"; the others are "r1", "r2", "r3" in order. Services: the named firms are KNOWN RIVALS, else the top three regional vendors by deal records other than the seller, skipping a customer's own group entity (a bank listed as a vendor to itself) and vendors outside IT, engineering and BPO services (property, staffing, recruitment, advertising and marketing groups), and a vendor whose name suggests another country; those keep their place on the ranking with a note. Product: the rival platforms (Phase 3). Colours follow the order: seller teal, r1 orange, r2 violet, r3 ochre. Every other firm is a plain name with no firm key.
- Seller type: take two numbers, the seller's deal records as a service provider (get_deals_service_provider_v3) and the accounts_using of its top named product (get_account_key_solution_offerings_v3, skipping any "(Generic Product)" row and any product whose name does not plainly belong to the seller, since the list can carry name matches). Services = 1,000 or more deal records, or deal records at least five times the top product's accounts. Product = the top product is on 1,000 or more accounts and there are fewer than 1,000 deal records. Otherwise use the larger side and say so. An empty object from the deal-records call means 0 deal records (product companies show none or a few hundred). When deal records are 1,000 or more the product number is context only: record the first product that carries the seller's brand and note any near-name rows above it. The flagship set is the two or three named products on the most accounts; when the top one is an acquired or side product (its name does not carry the seller's brand while the next ones do), say so and lead the focus with the branded ones. A SELLER TYPE input overrides the rule (seller_type_given true); still record both numbers in meta.seller_type_reason, with markers.
- Vertical: a Draup primary vertical name (e.g. "Automotive", "Energy & Utilities", "Industrial", "Banking & Financial Services", "Insurance", "Hospitals & Healthcare Services"; plain words such as "Healthcare" or "Banking, Financial Services & Insurance" return 0). Resolve each input to one Draup name and test it (Phase 0). Show the seller's words beside the Draup name on the Method tab.
- Region: a list of countries, because Draup's location filters take countries. Write them as Draup does: "United States of America" (never "United States", which returns nothing in the deals tools), "United Kingdom", "Czechia" (not "Czech Republic"), "United Arab Emirates". Named regions, unless the seller lists countries: North America = United States of America, Canada; Europe = Germany, France, United Kingdom, Italy, Spain, Netherlands, Sweden, Switzerland, Belgium, Poland; DACH = Germany, Austria, Switzerland; Nordics = Sweden, Denmark, Norway, Finland; UK and Ireland = United Kingdom, Ireland; APAC = Japan, Australia, Singapore, India, South Korea, China; Middle East = United Arab Emirates, Saudi Arabia, Qatar, Israel; Latin America = Brazil, Mexico, Argentina, Chile, Colombia. At most ten countries. The country list is one inferred_link ledger row and is shown on the Method tab.
- Global vs regional: Draup's ecosystem tools (vertical IT spend, R&D spend, revenue, outsourcing workloads, vendors, customers, top hiring accounts, tech stacks, priorities, map data) take only the vertical and return global figures. Label every one of them "global" on the page, and never present them as the region's market. Regional size is company counts, the spend of named accounts, deal records, installs and job postings.
- Counts: deal records (one Draup record between a provider and a customer), companies, installs and job postings are counts, never contract value, market share by value or win rate. "Share" means a share of records among the rows shown and says so. A deal listing several workloads counts once in each. A ratio of a regional deals count to a global ecosystem count mixes two tools: call it approximate. When the universe list and the deals customer ranking give an account slightly different counts, quote the deals ranking and note the other.
- Installs (product): companies whose Draup tech stack holds the product. The seller is counted with the developer filter (any of its products); rivals with the tech_stacks filter on their competing products (a developer filter on Microsoft, Google or Amazon would count every product they make). Say so once in a gap.
- Windows: whole calendar months, so no month is partial. LAST12 = the 1st of the month 12 months before RUN DATE's month to the last day of the month before RUN DATE (RUN DATE 2026-12-03 gives 12-01-2025 to 11-30-2026); PRIOR12 = the 12 months before that (12-01-2024 to 11-30-2025); LAST24 = PRIOR12 start to LAST12 end. Write them as job_post_date ranges in MM-DD-YYYY. Market change = the change in the vertical's total regional postings from PRIOR12 to LAST12 (Phase 5 step 2). Draup growth percentages are used as given. No forecasts.
- Noise: Draup's growing and popular tech stack lists for a vertical are full of web, office, marketing, analytics-tag and small-business tools (Cloudflare, Tailwind CSS, Lucide, Canva, LinkedIn, Facebook Ads, Google Tag Manager, Google Sheets, QuickBooks, PHP, Microsoft Office). Use a keep-list instead: keep data, AI, cloud, DevOps, security (including a CDN vendor's security products, such as Cloudflare Bot Management, when the seller sells security), engineering and industry platforms; drop the rest and every "(Generic Product)" row that repeats a named product; say how many were left out in the block's sub line.
- Fit of a priority (our call): Direct = the seller's FOCUS delivers it; Adjacent = a use case or door-opener for the focus; Context = shapes how to sell (cost, partnerships, sustainability).
- Sensitive signal: layoffs, plant closures, breaches, lawsuits, executive exits, falling revenue framed as a hook. Never used as a hook or a play trigger; where one shapes a play, it sits under avoid. Falling revenue may shape the pitch (for example "lead with cost"), stated as our reading.
- Play: one segment (a sub-vertical, size band, country or group of named accounts) times one workload or product area. kind: attack (new logos), expand (where the seller already is), build (no right to win yet: a capability or practice to build), partner (a route through partners). Each play scores four things, each strong, some or weak (our reading, rule shown):
  size: one yardstick per seller type. Services: always the regional record pool of the play's workload, whatever segment or accounts the play names; strong = among the three largest regional pools, some = in the top 12, weak = smaller. Product: the summed Draup IT spend of the play's named entry accounts (from the Phase 4 lists), read against the other plays on the page, because regional company counts run past 1,000 for almost every segment and stop telling plays apart; strong = at least half the largest play's sum, some = at least a tenth of it, weak = less. A product partner play scores size by the services rule on its workload's regional pool rank. Say the sums in plays.rule.
  momentum: read against a baseline, because Draup postings can rise or fall across a whole vertical at once. Services: the play's workload postings against the market change. Product, per play and at the entry accounts (talent_demand_visualize_job_post_ym_v3 over LAST24 with the entry accounts as companies, exact get_account_id names, and the region's countries, once with the keywords below and once without): expand plays, postings naming the seller against all postings at those accounts; attack plays, postings naming the seller or any named rival (the category) against all postings there; partner plays, postings naming the seller at the partners against all postings at the partners. strong = growth 10 points or more above the market change (e.g. +32% against a market of -25%), or new to a top-25 list; some = within 10 points of the baseline, or too few postings to read (fewer than 20 in either window: say so, and give the category's change in the vertical as context, never as the score); weak = 10 points or more below it. Say the market change in plays.rule. Deal records carry no date window, so deals never give momentum.
  fit: strong = a Direct priority; some = Adjacent; weak = Context or none.
  right: services, strong = the seller is a top-five regional vendor in the workload or holds 5% or more of its regional records, some = 10 or more regional records in the workload or 1% or more of its regional pool, weak = less than that (a handful of records is not a right to win); product, strong = the seller is installed at most of the named entry accounts or leads installs in the segment, some = installed at same-segment peers but not at the entry accounts, weak = no installs in the segment. Attack plays: pull each entry account's stack (get_account_tech_stack_products_v3 with the account id and tech_stack_sub_categories set to the sub-categories of the seller's and rivals' products, e.g. ["Big Data Processing and Distribution Software","Data Warehouse Software","Analytics Platforms Software"]) and name in competition the incumbent products with a High or Medium usage index. An account whose stack shows the seller is not whitespace: drop it from the play.
  Partner plays: right scores the partner's position, by the rule for its kind: a services partner by its regional records in the workload (services rule; for any seller type, one get_deals_workloads_v3 call per partner named, with the vertical, countries and the partner as service_providers), a platform partner by its regional installs in the vertical (get_universe_companies_count_v3 with "tech_stack_developer_companies":{"or":["<developer>"]}, the vertical and the countries: strong = 100 or more or the most of the platforms checked, some = 10 or more, weak = fewer); then add whether the seller runs at or works with the entry accounts; say which. A product seller's partner play scores right on the seller's own link to the partners, never on the partners' share of the work: strong = Draup lists a partnership or investment between them, some = the partners name the seller in 20 or more regional postings in LAST12 (the momentum call above), weak = neither. The partners' own share goes in evidence. A services seller with no right to win anywhere should get at least one partner play with a platform partner from the growing tech stacks or products in postings.
  Confidence: High = three or four strong; Medium = two; Low = one or none. A play with a weak right to win is labelled build or partner, never dropped silently.

=== THE STORY AND THE TABS ===
| # | Tab (#id) | Question | Main visual |
| 1 | Scan on a page (#scan) | Where should the seller play in this market? | Position line, thesis, plays ranked with confidence, the market in four numbers, three movements, Do not, Copy scan |
| 2 | Market size (#size) | How big is the market, and where does it sit? | Global stat tiles, regional stat tiles, companies by country, IT and R&D hubs |
| 3 | Outsourced demand (#demand); product: Buyer demand | What work do these companies fund? | Workload table (region vs global, seller), hiring pairbars |
| 4 | Vendors & share (#vendors); product: Installs & rivals | Who wins the work, or who runs which platform? | Services: vendor ranking, rank vs global, leaders per workload, seller's customers. Product: installs bars, platform posting pairbars, footprint table, SI bars |
| 5 | Accounts to watch (#accounts) | Which accounts matter most, and is the seller there? | Largest accounts table, whitespace table (product), outsourced-to and hiring bars |
| 6 | Tech & talent (#tech) | What are they building with, and hiring for? | Growing stacks, products in postings pairbars, core skills, monthly postings |
| 7 | Priorities & trends (#priorities) | What does the industry say it is prioritising? | Priority cards by fit, startups |
| 8 | Where to play (#plays) | Where should the seller play, and how? | One card per play with scores, evidence, accounts, moves |
| 9 | Fact ledger (#ledger) | Can I trust it? | Claim check and every fact |
| ref | Method & gaps (#method) | How was it built? | Inputs, resolution, seller type, scoring rule, gaps, calls |
Never drop a tab. A tab with thin data keeps its place and says what Draup did not return. With two or three verticals, each block carries its vertical, and tabs 2 to 7 show a vertical switch (All plus one button per vertical).

=== PHASE 0: RESOLVE ===
1. get_account_id {"type":"universe","search_key":"<seller>"}; keep the id and the exact name. If the name differs beyond a legal suffix, read get_account_details_v3 to confirm; if nothing comes back, retry once with the legal name or web domain. Then get_account_details_v3 {"id":<id>} and get_account_financials_v3 {"id":<id>} (latest revenue and growth; a private company may have none, say so).
2. Seller type: get_deals_service_provider_v3 {"response_data":{"service_providers":{"OR":["<seller exact name>"]}},"pagination":{"limit":5,"offset":0}} (the filter is a contains match: use only the row whose name equals the seller's exact name) and get_account_key_solution_offerings_v3 {"id":<seller id>}. Apply the rule in DEFINITIONS.
3. Verticals: map each input to a Draup name with the DEFINITIONS examples first and test only the mapped name: ecosystem_get_vertical_it_spend {"analysis_entity":"<Draup vertical name>"} for each. When it returns nothing or a current_value of 0 (a near-miss name returns 0, not an error), run build_company_filters_v3 {"current_input":"<the seller's words>"} once, take the vertical it suggests (under verticals or primary_verticals) and test that; if still nothing, drop that vertical and say so in a method gap.
4. Region: turn REGION into a country list (DEFINITIONS). Check each country with get_universe_companies_count_v3 {"view_name":"About Company","pagination":{"limit":10,"offset":0},"response_data":{"primary_verticals":{"or":["<first vertical>"]},"hq_locations":{"or":["<country>"]}}}. A 0 usually means a spelling: try the other common form once (Czechia, Türkiye or Turkey, South Korea or Korea, Republic of); keep the count that works and drop a country only when both return 0, saying so. These per-country counts are used on the size tab. Then run Phase 3 step 2 (services) or Phase 4 step 5 now as the check that the deals and talent tools take the list (both take country names), and keep their results; if one returns nothing, try "United States" in place of "United States of America" there only, and record what worked in a method gap.
5. Focus: when FOCUS is blank, take the seller's main offering from get_account_key_solution_offerings_v3 (product) or its three largest workloads in the vertical globally (services, Phase 2 step 3, the call without hq_locations; regional counts are usually too small to rank) and say so on the Method tab. A product focus also needs one Draup workload for Phase 2 and momentum: name the deal workload that matches the flagship's category (a security product maps to Cybersecurity, a data platform to Data Engineering or AI & Data Science); if it is not in the regional limit-30 list, add one get_deals_workloads_v3 call with "workloads":{"OR":["<that workload>"]} added.
6. Windows: write LAST12, PRIOR12 and LAST24 (DEFINITIONS) as MM-DD-YYYY dates into a method resolution line before any talent call, and use exactly those dates in every job_post_date filter.

=== PHASE 1: MARKET SIZE (per vertical) ===
1. Global: ecosystem_get_vertical_it_spend, ecosystem_get_vertical_rnd_spend and ecosystem_get_vertical_revenue {"analysis_entity":"<V>"}: current_value (USD) and change_percentage each. Show values in billions with one decimal ("$277.4bn") and growth with one decimal.
2. Regional counts with get_universe_companies_count_v3, all countries in one "or" list: all companies; with "filters":{"employee_count":{"min":1}} (how many carry a staff count at all); then, only when 10% or more of the companies carry a staff count, the bands {"min":1,"max":999}, {"min":1000,"max":9999}, {"min":10000} (below 10%, skip the three band calls and say so in a gap); "filters":{"revenue":{"min":1000}} ($1bn+ revenue, values in USD millions). Show the staff-count coverage beside any band.
3. Hubs: ecosystem_vertical_map_data_it and ecosystem_vertical_map_data_r_and_d {"analysis_entity":"<V>"}: they return the global top 50 areas only. Keep the areas inside the region's countries (company_strength), up to 12 each; when few appear, say how many and that smaller hubs are not returned.
4. size.blocks per vertical: a stats block "<V> worldwide (Draup ecosystem totals)" [IT spend, R&D spend, revenue, R&D to IT ratio (our ratio)]; a stats block "<V> in <region>" [companies with per-country counts in the note, $1bn+ accounts, 1,000+ staff with coverage, and for a product seller the seller's installs as a share of companies (our ratio); for a services seller the summed IT spend of the 15 accounts in the Phase 4 accounts table, after its data-error rows are removed (our sum, "15 accounts, not a market total")]; bars of companies by country (when more than one country); bars of IT hubs and R&D hubs (span 1 each; when fewer than three areas fall in the region, put both in one block or in the regional stats note and say smaller hubs are not returned). For an engineering R&D focus, add bars of the region's share of the global outsourced pool for the focus workloads (our ratio, Phase 2).
5. size.read: two or three lines with markers: the size, direction and concentration of the market, and how the seller's reach compares.

=== PHASE 2: DEMAND (per vertical) ===
1. Global pool: ecosystem_get_vertical_outsourcing_workloads {"analysis_entity":"<V>"}: rows {name, size} (size is a record count).
2. Regional pool: get_deals_workloads_v3 {"response_data":{"primary_verticals":{"OR":["<V>"]},"hq_locations":{"OR":[<countries>]}},"pagination":{"limit":30,"offset":0}}: rows {key, count}.
3. Services only, the seller: the same call with "service_providers":{"OR":["<seller exact name>"]} added, limit 40 (regional), and once more without hq_locations (the vertical globally).
4. Hiring by workload (when a focus workload is not in either top 25, add one talent_demand_visualize_job_post_ym_v3 call with "workloads":{"or":["<focus workload>"]} in response_data over LAST24, and split it as in Phase 3): talent_demand_visualize_workloads_v3 {"response_data":{"primary_verticals":{"or":["<V>"]},"locations":{"or":[<countries>]}},"filters":{"job_post_date":{"min":"<LAST12 start>","max":"<LAST12 end>"}},"pagination":{"limit":25,"offset":0}} for LAST12, and again with PRIOR12. A workload in one window's top 25 and not the other's has no exact count for the missing window: never draw it as a pair; say it entered (or left) the top 25 and give the 25th row's count as the threshold. The hiring tool uses a different workload list from the deals tools (Software Testing, DevOps and Legacy Modernization, for example, are not in the hiring top 25; a workload-filtered series exists but is often tiny): match only names that plainly agree, and say which deal workloads have no hiring series.
5. demand.blocks per vertical: a table "What <V> companies outsource in the region" (workload, region records, global records, region share; services add seller records and seller share of the regional pool), the 12 to 16 largest regional pools, focus workloads highlighted with me_rows; services add bars of the seller's regional workloads (seller colour) and bars of its share of each regional pool (our ratio, "N of M" in sub); a pairbars block of hiring by workload (last 12 vs prior 12, delta as "+18%"), the 12 to 14 largest workloads present in both windows.
6. demand.read: two or three lines with markers: which workloads are large, which are growing, where the focus sits. Product sellers: frame the tab as "the work buyers fund": data, AI, cloud or engineering workloads that run on the seller's kind of product.

=== PHASE 3: VENDORS (services) OR INSTALLS AND RIVALS (product) ===
Services:
1. Global ranking: ecosystem_get_vertical_outsourcing_vendors {"analysis_entity":"<V>"}: rows {name, size} (top 50); note the seller's global rank and count. When the seller is not on it, its global records in the vertical come from get_deals_service_provider_v3 {"response_data":{"primary_verticals":{"OR":["<V>"]},"service_providers":{"OR":["<seller exact name>"]}},"pagination":{"limit":5,"offset":0}}; the rank-against-global table then says which tool each row's global count comes from.
2. Regional ranking: get_deals_service_provider_v3 {"response_data":{"primary_verticals":{"OR":["<V>"]},"hq_locations":{"OR":[<countries>]}},"pagination":{"limit":25,"offset":0}}. When the seller is not in the 25, one call with "service_providers":{"OR":["<seller exact name>"]} added gives its regional count; write "below 25th (row 25 holds N)". Draup has no total for the region: shares are against the top-25 sum and say so.
3. Named firms (DEFINITIONS, Firms): for the three named firms and regional ranks 4 and 5 (five calls; the seller's comes from Phase 2 step 3), get_deals_workloads_v3 with the vertical, the countries and "service_providers":{"OR":["<firm exact name>"]}, limit 20. The filter is a contains match and the rows are workloads, so a short name ("TCS", "HCL") can sum several entities: the step 2 rows show which provider names exist; when two share the stem, say so in a gap. This gives who leads each focus workload.
4. The seller's regional customers (the largest share names every account tied for it): get_deals_customer_v3 {"response_data":{"primary_verticals":{"OR":["<V>"]},"hq_locations":{"OR":[<countries>]},"service_providers":{"OR":["<seller exact name>"]}},"pagination":{"limit":100,"offset":0}}. Concentration (the share of the seller's regional records at its largest customer) is a position fact.
5. vendors.blocks: bars "Regional vendor ranking" (top 25, firm keys on named firms, seller marked me, its row added at the foot when below 25, with firm "s" and me true, named with the seller's name only: the renderer adds "(us)"); a table "Regional rank against global footprint" (vendor, regional rank, region records, share of top 25, global records, share of its global book in the region; our ratios), me_row on the seller; a leaders block "Who leads each <focus> workload" {workload, leaders [[name, records, firm key or null]] (top three among the named firms and the regional top 5), us (the seller's regional records, e.g. "50 records")}; bars of the seller's regional customers (seller colour).
Product:
1. Seller products: get_tech_stack_product_data {"id":<tech_stack_product_id>} for the seller's top three to five products from Phase 0 step 2: sub-category and developer (exact spelling, e.g. "Tessaline", "Corvane Software, Inc."). The flagship is the most-used product that carries the seller's brand or matches FOCUS, not simply the one on the most accounts (an acquired product without the brand is named as such on the Method tab). Its sub-category, and the sub-categories of the next products, are the names to use in step 2.
2. Rivals: KNOWN RIVALS when given; otherwise read the stack of the largest regional accounts that run the seller (fetch that list once at limit 15; Phase 4 step 3 reuses it): get_universe_companies_v3 (Phase 4 step 1 shape) with "tech_stack_developer_companies":{"or":["<seller developer>"]}, limit 15, then get_account_tech_stack_products_v3 {"id":<that account>,"response_data":{"tech_stack_sub_categories":{"or":[<sub-category names exactly as step 1 returned them, e.g. Data Warehouse Software, Analytics Platforms Software; never guessed names>]}},"pagination":{"limit":50,"offset":0}}. When that account shows fewer than three rival developers, read the second and third accounts the same way, then widen to the whole tech_stack_category of the flagship (e.g. Security Software) at the first account with limit 100 (the rows come alphabetically, so a capped page misses later names; page with offset when it is full). Run get_tech_stack_product_data on up to eight candidate products (sub-category, developer, accounts_total_count) and pick the three developers with the largest competing set (a developer's competing products summed, one product per sub-category, flagship or neighbouring). To see a candidate developer's other products, get_account_id {"type":"universe","search_key":"<developer>"} then get_account_key_solution_offerings_v3 {"id":<id>}; a large vendor's list may not reach its competing product, so fall back to the products found in account stacks. A candidate in a neighbouring sub-category (firewall management beside secure web gateway) is a loose rival: say so on the Method tab. Record in meta.resolution why each was picked or dropped. A rival's competing products are its tech_stacks names (e.g. "Google BigQuery", "Google Cloud Dataproc").
3. Installs, get_universe_companies_count_v3: for the seller with "tech_stack_developer_companies":{"or":["<seller developer>"]} and for each rival with "tech_stacks":{"or":[<its competing products>]}, in the response_data beside primary_verticals and hq_locations: all companies (no vertical, no region, once per firm); each vertical globally; each vertical in the region; each vertical in the region with "filters":{"employee_count":{"min":1000}}, only when the Phase 1 staff-count coverage is 10% or more (otherwise skip these calls and say so in a gap). For a like-for-like line, the seller may also be counted with tech_stacks on its flagship set; say which count each bar uses. For the seller only, per country when there is more than one (or the smaller countries, with the largest as the remainder, labelled as our subtraction).
4. Platform postings: talent_demand_visualize_job_post_ym_v3 {"response_data":{"primary_verticals":{"or":["<V>"]},"locations":{"or":[<countries>]},"keywords":{"or":["<one plain platform word, e.g. Tessaline>"]}},"filters":{"job_post_date":{"min":"<LAST24 start>","max":"<LAST12 end>"}}} once per firm per vertical. The tool returns calendar-month buckets keyed "MM-YYYY": sum them into LAST12 and PRIOR12 (growth is inferred_link). Below 20 postings in either window, write "too few to read" instead of a growth rate. A keyword can match other meanings (Snowflake also names a database schema, Palo Alto a city): use the full brand ("Palo Alto Networks") and say so in a gap. A multi-product brand ("Cisco", "Microsoft") counts postings for all its products: prefer the competing product's name when it has 20 or more postings in both windows, and say which was used. Never present postings as installs.
5. The services firms doing the work in the vertical: get_deals_service_provider_v3 with the vertical and countries, limit 10: partner candidates, not rivals.
6. vendors.blocks per vertical: bars of installs in the region (firm colours, seller me, legend true, span 1); pairbars of postings naming each platform (span 1); a table "footprint by platform" (platform, global installs in the vertical, region installs, region share of global, region installs at 1,000+ staff, share of regional companies; our ratios), me_row 0; bars of the services firms with the most regional deal records (span 1). Once for all verticals: bars of the seller's installs by country.
Both:
7. vendors.read: two or three lines with markers. meta.position: {line (one or two sentences with markers: services, the seller's regional rank, its strongest workloads and its customer concentration; product, the seller's installs against the rivals and its reach as a share of companies), rule (one plain sentence: what the position is read from, and that counts are records or companies, not value)}.

=== PHASE 4: ACCOUNTS TO WATCH (per vertical) ===
1. Largest accounts: get_universe_companies_v3 {"view_name":"About Company","pagination":{"limit":25,"offset":0,"sortBy":"it_spend","sortType":"DESC nulls last"},"response_data":{"primary_verticals":{"or":["<V>"]},"hq_locations":{"or":[<countries>]}}}. Check the rows come back in descending IT spend, and count how many carry an IT spend value: rows without one come last in Draup's own order and are unranked (say "N of 25 carry IT spend"). Tests below that compare against "the 25th account" use the last row with a value. Keep per row: account_name, hq_country, total_workforce, revenue {value, year}, revenue_growth, it_spend {value, year}, r_n_d_spend, service_providers (a list capped at 10 names), num_of_active_workflows. For an engineering R&D focus, run it again with sortBy "r_n_d_spend", limit 15; accounts with no R&D value sort last and drop out: name them in a gap.
2. Leave out rows that cannot be right and say so in the block note and a gap: IT spend above $0.15m per employee (Draup IT spend is a modelled share of revenue, so holding companies and asset managers with few staff run far above it), IT spend above 50% of revenue, data years more than two years before RUN DATE, and rows whose own description or industry field is plainly outside the vertical (a shopfitter or an investment firm under healthcare). A row whose name only suggests a foreign HQ (a regional tag on a foreign-named company) is flagged in the note, not dropped, because judging it needs outside knowledge.
3. Services: whether the seller works there = its regional records with that customer (Phase 3 step 4), else "Listed" when the account's service_providers names it, else "No record" (the provider list on an account is capped at 10 names: say so in the note). Product: whether the seller runs there, from two calls: the same list with "tech_stack_developer_companies":{"or":["<seller developer>"]} (accounts that run it) and with {"not":["<seller developer>"]} (whitespace), limit 15 each. An account in the largest-25 list and in neither 15-row list: "Yes*" when it carries an IT spend above every account in the whitespace list (our reading of two sorted lists); a row with no IT spend, or any other case, is "n/a", never "Yes*". When the largest whitespace account spends less than the 25th largest account, all 25 run the seller: say so, it is a finding.
4. Most outsourced-to accounts: get_deals_customer_v3 {"response_data":{"primary_verticals":{"OR":["<V>"]},"hq_locations":{"OR":[<countries>]}},"pagination":{"limit":30,"offset":0}} (all vendors). The rows carry only a name and a count, so never drop one: flag in the note rows that look outside the vertical or region (investment firms whose records may be portfolio deals, a phone maker or an agency under an industrial filter, a name that suggests another country).
5. Top hiring accounts in the region: talent_demand_top_companies_v3 {"response_data":{"primary_verticals":{"or":["<V>"]},"locations":{"or":[<countries>]}},"filters":{"job_post_date":{"min":"<LAST12 start>","max":"<LAST12 end>"}},"pagination":{"limit":25,"offset":0}}. The list includes employers HQ-ed elsewhere that hire in the region, and staffing and recruitment firms that Draup tags as ordinary companies (the tool's exclusions key does not remove them): keep every row and say in the note that names like recruitment agencies may be among them, without judging which by outside knowledge.
6. accounts.blocks per vertical: a table of the 15 largest accounts by IT spend (account, HQ, revenue with growth, IT spend in USD m, and the seller column), me_rows on the rows where the seller is absent (product) or present (services; say which in the sub); services with an R&D focus add the R&D-sorted table with the top providers; product adds the whitespace table (account, HQ, staff, revenue with growth, IT spend), 12 rows; bars of the most outsourced-to accounts (sub: the seller's records there, services); bars of the top hiring accounts. Optional when within budget: ecosystem_get_organization_increasing_workforce {"analysis_entity":"<V>"} as bars of the fastest-growing workforces (global list with no country field, growth in attrition_percent; keep only names that appear on another regional list on the page).
7. accounts.read: two or three lines with markers: who the big buyers are, which run or use the seller, where the whitespace is.

=== PHASE 5: TECH AND TALENT (per vertical) ===
1. ecosystem_get_vertical_techstack_growing {"analysis_entity":"<V>"} (companies adding each product, global): keep 10 to 16 products after the noise rule. For a product seller, say where the seller and its rivals appear, or that they do not. Popular stacks (ecosystem_get_vertical_techstack_popular) only when within budget.
2. talent_demand_visualize_digital_products_v3 with the Phase 2 step 4 filters, limit 30, for both windows: products named in postings (drop a "(Generic Product)" row that duplicates a named one, e.g. "Amazon Web Services (AWS) (Generic Product)" beside "AWS"). talent_demand_visualize_core_skills_v3, LAST12, limit 20. Every call on this tab and the hiring calls in Phase 2 use the whole-month windows (LAST12, PRIOR12), never the tool default, so every pair on the page compares the same months. talent_demand_visualize_job_post_ym_v3 over LAST24 (no keyword): the vertical's monthly postings; its LAST12 and PRIOR12 sums give the market change used for momentum (keys come as "MM-YYYY" ordered by count: re-sort by month and write them "YYYY-MM"). The series block shows the LAST12 months.
3. tech.blocks per vertical: bars of growing stacks (span 1, the seller's product as me with its colour if present); pairbars of products in postings (8 to 12 products relevant to the focus, span 1); bars of core skills (span 1); a series block of monthly postings (span 1, sub with the total as a marker). tech.read: two or three lines with markers.

=== PHASE 6: PRIORITIES AND TRENDS (per vertical) ===
1. ecosystem_get_vertical_key_priorities {"analysis_entity":"<V>"}: usually 50 priorities, five in each of ten functions. Keep the 8 to 12 that bear on the FOCUS, each {title (as Draup writes it), category (Draup's function), fit (DEFINITIONS), line (the first sentence of Draup's description), examples (the company names Draup's description gives)}. get_vertical_key_trends returns the same 50; call it only when priorities return nothing.
2. Startups: ecosystem_get_vertical_organization_top_startups {"analysis_entity":"<V>","response_data":{"locations":{"or":[<countries>]}}} (country names work here, though the tool describes city areas): name and momentum_index only (no funding fields); keep the top 10.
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
- No people on this page: the persona and committee use cases cover them.
- Never use he, she, him, her or his for anyone. No em dashes or en dashes anywhere. No flattery, no marketing adjectives. Plain, specific, numbers first.
- Call budget: about 45 to 70 Draup calls for a services seller in one vertical and 80 to 110 for a product seller (the per-play momentum pairs and the incumbent checks add about 20), plus about 30 for each extra vertical. Skip increasing workforce from the start when the region is a small part of the vertical (it is a global list and rarely names a regional company). Near the budget, skip in this order: popular tech stacks, increasing workforce, startups, the R&D-sorted accounts list, per-country seller installs, rival installs at 1,000+ staff, vendor workload mixes beyond the top three. Name what you skipped in a method gap.
- Record every Draup call in meta.calls as {n, tool, params (a short string), result (a short string)}.

=== DATA BLOCK ===
One JSON object.
{
 "meta": {"sample": null (always null in a real run; the page then reads "Prep only · nothing sent"), "seller", "seller_id", "seller_type": "services|product", "seller_type_given": bool, "seller_type_reason" (one sentence with markers on both numbers), "verticals": [{"name" (Draup name), "short", "given" (the seller's words)}], "region" (as given), "region_short", "countries": [], "focus", "built": "RUN DATE", "thesis", "lead_finding", "position": {"line", "rule"}, "kpis": [["label","value","note"]], "firms": [{"key","name","short","id"}], "field_nodes": [{"kind","v","lab","firm"}], "resolution": ["one line each: seller match, verticals, countries and spellings, rivals or named firms and why, install filters, seller type"], "calls": [{"n","tool","params","result"}], "gaps": [{"tab","text"}]},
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
If the chat includes the Draup market scan renderer file (market-scan-renderer.html): replace __TITLE__ with "[Seller] market scan: [vertical short names joined by 'and'], [region short]" (HTML-escaped: & becomes &amp;) and __DATA__ with the JSON (escape every "</" as "<\/"), and publish that file unchanged otherwise. The renderer draws every tab from the data, turns the markers into highlights and checks them on the ledger tab. Then skip the page spec below.
Otherwise write the page yourself: put the JSON in <script id="data" type="application/json"> and draw every panel from it with plain JavaScript (no external chart or UI libraries), so the words and numbers on the page are exactly those in the data. Turn {{id|words}} into <mark> elements with a tooltip (statement, value, tool, record, as of) that jump to the ledger row on double-click, [[x]] into a grey mono chip "[x]", and **x** into bold.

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
````

### Chat version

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

### Quick version

```text
Bottom line and next step first: a one-page snapshot of [Vertical] in [Region]: global size and growth plus the top-10 buyers' regional revenue, the 5 priorities that fit [What I sell] with dated company proof, and who to call first.
```

### Follow-ups

- Turn the top 3 priorities into a 5-slide point of view for [What I sell].
- Which 10 companies in [Vertical] in [Region] hire most per 1,000 staff right now?
- Show the outsourcing league table for this vertical in [Region] (services sellers).

### Tips

- Draup's industry totals are global and labelled so; the regional picture comes from company counts, named accounts' spend, deal records, installs and job postings in REGION.
- If one giant dominates a total (one retailer's R&D, say), the snapshot names it; discount the growth figure accordingly.
- Fit (Direct, Adjacent, Context) is Claude's call, not a Draup score. Challenge it.

## AI and emerging use-case map

- **id:** `market-ai-use-case-map`
- **What you get:** Use cases ranked by hiring and investment momentum, timed as now, next or later, with the leading accounts and the skills behind each.
- **Use it when:** Which AI and emerging use cases is this industry investing in, and who leads? Shows which AI bets an industry is actually funding, so your message rides real momentum.
- **Team and stage:** Marketing › Market research
- **Format:** Interactive page (Claude with artifacts)
- **Best for:** Marketing & ABM
- **Time:** 45–70 Draup calls
- **Solution area:** Generative AI
- **Inputs:** fill in the INPUTS block at the top of the prompt.

### Detailed prompt (interactive page)

Run this in Claude with artifacts turned on, or where you can save a self-contained .html file. Otherwise use the chat version or the quick version.

````text
You are a market strategist building an AI and emerging use-case map for the SELLER: which use cases of one THEME the leading companies in one VERTICAL and REGION are investing in, when each is likely to buy, who leads, and where the seller fits. Build it from Draup data (through the Draup for Sales MCP connector) and the inputs below only: no web search, no outside knowledge about the seller, the market or rivals. Work through every phase, collect the results into ONE JSON data block, check it, then render ONE self-contained HTML page (an artifact where your environment supports one) that follows the page spec and design system exactly. Nothing is sent to anyone.

=== INPUTS ===
SELLER (your company): [Your company name or website]
VERTICAL (one): [Industry in your own words, e.g. "Banking" or "Insurance"]
REGION: [A country, a list of countries, or a named region such as Europe, North America, DACH, Nordics, UK and Ireland, APAC, Middle East]
THEME (optional): [AI (default), intelligent automation, cloud, data, cybersecurity, IoT and edge, or your own words]
FOCUS (optional): [The offer you want to sell into these use cases. Blank = the seller's main offering as Draup shows it.]
SELLER TYPE (optional): [Services / Product. Blank = decided from Draup.]
ACCOUNTS (optional): [How many leading accounts to read, 8 to 20. Blank = 12.]
RUN DATE (optional): [today's date]

RUN DATE AND TOOL NAMES: if RUN DATE is blank or still shows the placeholder, use today's date. This prompt names Draup for Sales connector tools as they are listed at the time of writing. Connector versions can name a tool a little differently (with or without a _v3 ending, or with the words in another order, e.g. deals_get_landing_data and get_deals_landing_data). If a named tool is not in your connector, use the tool whose name and description return the same data, and add one line to the page's method notes (or its gaps list, if the page has no method notes) saying which tool you used instead. If no tool returns that data, say so on the page and carry on. Some Draup tools always read up to today whatever dates you pass (hiring timelines, tech stack trends): if RUN DATE is in the past, say so on the page.

=== DEFINITIONS (use these everywhere) ===
- Fact: one statement that equals what a Draup record says, with its tool, record and as-of date. Every fact sits on a ledger row. Status: draup (Draup says it) or inferred_link (your reading, or a number you computed from Draup facts, e.g. a count of accounts, a ratio, a growth rate between two windows; always worded as a reading; provider and product links on priorities are inferred_link too, because Draup infers them from deal and workload data). Ledger ids: f1, f2, ...
- Fact marker: in any prose field of the data block, write {{f3|the words that state fact f3}} to highlight words backed by ledger row f3, [[fill_in_token]] (lowercase, spaces allowed) for something the seller must supply, and **bold** for emphasis. Every marker id must exist on the ledger.
- Theme: map THEME to (a) Draup technology areas for the priority filter, (b) posting keywords, (c) name words that count in a priority name and (d) two search words for get_account_priorities_v3 (search_key matches part of a name, case-insensitive). Use these lists; for any other theme, build all four the same way and say so.
  AI: areas Artificial Intelligence, Generative AI, Machine Learning, Natural Language Processing, Deep Learning, Computer Vision; keywords "artificial intelligence", "machine learning", "generative ai", "genai", "large language model", "llm", "ai agent", "agentic", "deep learning", "nlp", "computer vision", "ai engineer", "prompt engineering"; name words AI, GenAI, generative, agentic, agent, machine learning, LLM, intelligent, predictive, copilot, chatbot; search words "AI", then "generative".
  Intelligent automation: areas Robotic Process Automation, Artificial Intelligence, Generative AI, Optical Character Recognition, Natural Language Processing; keywords "rpa", "robotic process automation", "intelligent automation", "process automation", "workflow automation", "intelligent document processing", "agentic", "ai agent", "uipath", "automation anywhere", "blue prism", "power automate"; name words automate, automation, automated, AI, agentic, intelligent, straight-through, digital workflow; search words "automat", then "AI".
  Data and analytics: areas Big Data, Analytics, Business Intelligence, Data Management, Machine Learning; keywords "data engineer", "data engineering", "data platform", "data lake", "data warehouse", "lakehouse", "analytics", "business intelligence", "data governance", "data science", "databricks", "snowflake", "power bi", "tableau"; name words data, analytics, analytical, insight, insights, business intelligence, BI, reporting, dashboard, data-driven, machine learning, predictive; search words "data", then "analytic". AI words count only when THEME names AI too ("data and AI"); otherwise a priority named only for AI is not stated for this theme.
  Cloud: areas Cloud, Cloud Computing, Container Technology, Edge Computing; keywords "cloud engineer", "cloud architect", "aws", "azure", "google cloud", "kubernetes", "cloud migration", "devops", "terraform", "multi-cloud"; name words cloud, hybrid cloud, multi-cloud, SaaS, migration, migrate, modernization, modernisation, platform; search words "cloud", then "moderni".
  Cybersecurity: areas Cybersecurity; keywords "cybersecurity", "information security", "security engineer", "soc analyst", "zero trust", "identity and access", "iam", "siem", "threat", "vulnerability"; name words cyber, cybersecurity, security, secure, zero trust, identity, threat, resilience; search words "secur", then "cyber".
  IoT and edge: areas Internet of Things, Edge Computing, Embedded Systems; keywords "iot", "internet of things", "edge computing", "embedded", "connected devices", "telematics", "digital twin", "scada"; name words IoT, connected, edge, sensor, smart, digital twin, telematics; search words "IoT", then "connected".
  Write all four lists into meta.theme and the Method tab.
- Stated: an account states a use-case group when one of its Draup priorities has a theme name word AND one of the group's job words in its priority_name. Match whole words, case-insensitive, singular or plural (service matches Services; risk matches Risks). The description alone does not count. The same account with the same or near-same name ("Cut IT Costs", "Reduce IT Costs") counts once, keeping the newest source. A stated priority that matches no group goes on a "Stated, not grouped" list (Use cases ranked tab) and still counts toward the accounts that state the theme. This is evidence of stated intent from an earnings call (Transcript) or news (Signal), with its quarter or month: never call it spend, adoption, a contract or a live deployment. A priority can count in more than one group.
- Group: 8 to 12 use-case groups, each a job the theme does in this vertical, with 3 to 12 job words fixed BEFORE you count (no tuning after). Never use generic words that fit every priority as job words: support, IT, products, growth, digital, transformation, business, strategy, solutions. Start from these families and keep those that fit, adding the vertical's own jobs: engineering and platforms (engineer, developer, software, code, SDLC, platform, modernization, cloud, data platform, infrastructure, AI adoption, enterprise AI); customer service (service, contact center, call center, assistant, chatbot, conversational, self-service, complaint); operations and finance (operations, operational, back-office, accounting, close, reconciliation, straight-through); risk, compliance and governance (risk, compliance, regulatory, governance, model risk, cyber, resilience); fraud and security (fraud, financial crime, AML, KYC, identity, scam); marketing, sales and personalisation (marketing, personalization, personalisation, cross-sell, customer experience, engagement, acquisition, next best); workforce and HR (workforce, talent, skills, employee, reskill, upskill, HR; reskilling counts here only, never in another group); documents and knowledge (document, contract, legal, paperwork, knowledge); and per vertical, e.g. banking: credit, lending, underwriting, mortgage; payments, cards, commerce; wealth, advisor, trading, portfolio. Insurance: underwriting, pricing; claims, first notice; distribution, broker, agent, policy. Healthcare: clinical, patient, care, diagnosis; revenue cycle, billing. Manufacturing: quality, maintenance, production, supply chain, factory. Retail: merchandising, store, inventory, demand. Telecom: network, RAN, 5G, fibre, fiber; field, site, energy; BSS, OSS, billing; B2B, enterprise, monetisation, monetization. Energy and utilities: grid, asset, outage, meter, generation, trading. Each group gets key (short slug), name (plain words), short (22 characters or fewer, for the matrix header) and line (one sentence on the job it does).
- Set aside before grouping, and show on the Use cases ranked tab: priorities about financing, building, selling or powering AI infrastructure as a line of business (data centres, GPUs, energy and power for AI, AI infrastructure funds; banks financing the AI boom and telcos selling AI infrastructure are not buying AI use cases; when Draup names the seller on such a priority, show that on the set-aside row). Networks built to carry AI traffic stay in the network group; priorities about sourcing, procuring or choosing vendors and partners (a buying signal: list them on Who leads, never as a use case); job cuts, reorganisation and restructuring (never a group, never a hook; reskilling and upskilling are not restructuring and stay in workforce).
- Region: a list of countries, because Draup's location filters take countries. Write them as Draup does: "United States of America" (never "United States"), "United Kingdom", "Czechia", "United Arab Emirates". Named regions, unless the seller lists countries: North America = United States of America, Canada; Europe = Germany, France, United Kingdom, Italy, Spain, Netherlands, Sweden, Switzerland, Belgium, Poland; DACH = Germany, Austria, Switzerland; Nordics = Sweden, Denmark, Norway, Finland; UK and Ireland = United Kingdom, Ireland; APAC = Japan, Australia, Singapore, India, South Korea, China; Middle East = United Arab Emirates, Saudi Arabia, Qatar, Israel. At most fifteen countries. Talent tools take the same country names; for the US use "united states of america" in talent locations.
- Vertical: one Draup primary vertical name (e.g. "Banking & Financial Services", "Insurance", "Hospitals & Healthcare Services", "Automotive", "Industrial", "Energy & Utilities", "Retail", "Telecommunications"). Plain words such as "Healthcare" or "BFSI" return 0. Show the seller's words beside the Draup name on the Method tab.
- Windows: whole calendar months. LAST12 = the 1st of the month 12 months before RUN DATE's month to the last day of the month before RUN DATE (RUN DATE 2026-12-04 gives 12-01-2025 to 11-30-2026); PRIOR12 = the 12 months before that; LAST24 = PRIOR12 start to LAST12 end; LAST6 = the last 6 months of LAST12; PRIOR6 = the 6 months before LAST6. SIGNALS = date_captured from RUN DATE minus one year plus one day to RUN DATE. Write them as MM-DD-YYYY. Recent = a source in the two most recent quarters before RUN DATE (from RUN DATE 2026-12-04: 2026-Q3, 2026-Q4, or a month from July 2026). A Transcript priority's source is its quarter, a Signal priority's its month; a fiscal quarter later than RUN DATE's calendar quarter (e.g. 2027-Q2) counts as recent and is shown as Draup gives it. Test every threshold on the unrounded number. Draup growth percentages are used as given. No forecasts.
- Theme accounts: the accounts read with at least one stated theme priority (grouped or not). Timing is measured against them, because with 8 to 20 accounts read a share of all accounts hides the leaders.
- Timing (ours, printed on the page): Now = stated by at least 40% of theme accounts and by at least 3 accounts, and the group's postings change -5% or better over 12 months (or "small base"); Next = the same share but postings fell more than 5%, or stated by 3 or more accounts with at least 2 recent, or stated by 2 or more accounts while the group's postings rose 25% or more; Later = anything thinner. timing_why says which test applied, with the numbers (e.g. "Stated by 5 of 9 theme accounts (56%), postings +12%"). share in the data block is n_accounts divided by theme accounts.
- Fit (ours): services, Direct = Draup names the seller in top_service_providers on stated priorities in the group at 2 or more accounts (or at the only account, when one account states it); Adjacent = named at one account of several, or not named but the seller has deal records with an account that states the group; Gap = neither. Product, Direct = one of the seller's products is in top_tech_stack on a stated priority in the group; Adjacent = no such link, but at least one account stating the group runs the seller (an install, not a link to the use case); Gap = neither. fit_why gives the accounts and counts.
- Counts: accounts, priorities, deal records, installs and job postings are counts, never contract value, market share or spend. Postings per group are keyword proxies: say so.
- Sensitive signal: layoffs, job cuts, restructuring, breaches, lawsuits, penalties, liability, executive exits. Never a hook or a play trigger; where one shapes a play, it sits under avoid.
- Play: one group times one offer. Format: point of view, event, offer or campaign. Confidence (ours, rule printed): High = a now or next group, Direct fit, and an entry account where Draup names the seller (services) or links the seller's product (product) on that account's own stated priority in the group; Medium = two of the three; Low = one. An entry account that only has deal records with the seller, or only runs the seller, does not meet the third test.

=== THE STORY AND THE TABS ===
| # | Tab (#id) | Question | Main visual |
| 1 | Map on a page (#map) | Which [theme] use cases are [vertical] companies in [region] investing in? | Now / next / later board, three groups to lead with, position, Do not, Copy map |
| 2 | Use cases ranked (#ranked) | Which use cases lead? | Ranking table and bubble chart (drawn from groups), set-aside table |
| 3 | Who leads (#leaders) | Which firms lead each use case? | Account by group matrix, top hiring bars, most groups bars, sourcing table, leaders per group |
| 4 | Now, next, later (#timing) | When is each use case likely to buy? | The rule, per-group evidence, monthly postings |
| 5 | Skills & products (#skills) | What does it take? | Skills and products in postings (pairbars), job titles, products linked to priorities, growing stack |
| 6 | Where we fit (#fit) | Where does the seller fit? | Footing stats, fit by group table, rival bars, seller-linked priorities |
| 7 | Plays (#plays) | What should the seller run, ranked? | One card per play |
| 8 | Fact ledger (#ledger) | Can I trust it? | Claim check and every fact |
| ref | Method & gaps (#method) | How was it built? | Inputs, theme mapping, accounts, job words, rules, gaps, calls |
Never drop a tab. A tab with thin data keeps its place and says what Draup did not return.

=== PHASE 0: RESOLVE ===
1. get_account_id {"type":"universe","search_key":"<seller>"}; keep the id and the exact name (confirm with get_account_details_v3 {"id":<id>} when the name differs beyond a legal suffix).
2. Seller type: get_deals_service_provider_v3 {"response_data":{"service_providers":{"OR":["<seller exact name>"]}},"pagination":{"limit":5,"offset":0}} (a contains match: use only the row whose name equals the seller's; an empty object means 0) and get_account_key_solution_offerings_v3 {"id":<seller id>} (products with accounts_using; skip "(Generic Product)" rows and names that plainly belong to someone else). Services = 1,000 or more deal records, or deal records at least five times the top product's accounts; Product = the top product on 1,000 or more accounts and fewer than 1,000 deal records; otherwise the larger side, said so. A SELLER TYPE input overrides (seller_type_given true); record both numbers in meta.seller_type_reason with markers.
3. Vertical and region: turn REGION into countries, then get_universe_companies_count_v3 {"view_name":"About Company","pagination":{"limit":10,"offset":0},"response_data":{"primary_verticals":{"or":["<V>"]},"hq_locations":{"or":[<all countries>]}}} gives the market count and tests the vertical name. When it returns 0, run build_company_filters_v3 {"current_input":"<the seller's words for the vertical>"} once and test the Draup name it suggests, then check countries one by one and fix spellings.
4. Theme and windows: write the theme's technology areas, posting keywords and name words, and the windows (DEFINITIONS), into meta.resolution before any other call.
5. Groups: write the 8 to 12 groups with their job words into meta.grouping (one paragraph) and the Method tab before reading any priority.

=== PHASE 1: THE LEADING ACCOUNTS AND THEIR STATED PRIORITIES ===
1. get_universe_companies_v3 {"view_name":"About Company","pagination":{"limit":<ACCOUNTS + 5>,"offset":0,"sortBy":"it_spend","sortType":"DESC nulls last"},"response_data":{"primary_verticals":{"or":["<V>"]},"hq_locations":{"or":[<countries>]}}}. Keep account_id, account_name, hq_country, total_workforce, revenue, it_spend. Leave out rows that cannot be right and say so in a gap: IT spend above $0.15m per employee, IT spend above half of revenue, or a description plainly outside the vertical. Flag (do not drop) firms whose IT spend rank rests on gross trading or pass-through revenue. When a parent and its own subsidiary both appear, read the one headquartered in the region (the parent when both are) and say so. Leave out suppliers to the vertical whose description says they sell to it (e.g. a network equipment maker listed under Telecommunications). Read the first ACCOUNTS that remain, in IT spend order.
2. For each account: get_account_priorities_v3 {"id":<id>,"search_key":"<the theme's first search word>","pagination":{"limit":8,"offset":0},"response_data":{"technology_areas":{"or":[<theme technology areas>]}}}. When fewer than 4 of the priorities returned have a theme name word as a whole word, make one more call with the theme's second search word and limit 6. Never use a two-letter search word other than the theme's own first word: search_key "AI" also matches maintain, retail and sustain, and as a second word it mostly returns that noise. Keep only priorities with a theme name word as a whole word. Each call returns about 25 to 35KB: right after each call, write one compact line per kept priority (account, priority_name, source quarter or month, business_function, the first three top_tech_stack names, the first three top_service_providers names, the first two applicable_usecases) and work from those lines; never copy descriptions forward. An account with no theme-named priority is a finding: record it, and it is not a theme account.
3. Count, with a script when you can: for each group, the accounts stating it (with each account's newest source and number of stated priorities), stated priorities, recent accounts, newest and oldest source, the products and providers named most often on its stated priorities, and up to four example priorities (exact names). Also count accounts with at least one theme-named priority, and the set-aside priorities by reason.
4. Draup's applicable_usecases on those priorities are broad: list the use cases named under each group's priorities as context only, never count them. A use case is off-industry when its name names another industry's work (e.g. "Patient Intake" on a telecom priority, "Claims" on a bank priority); list those as loose mappings (usecase, times seen, an account and priority).

=== PHASE 2: HIRING MOMENTUM PER GROUP ===
1. Theme total: talent_demand_visualize_job_post_ym_v3 {"response_data":{"primary_verticals":{"or":["<V>"]},"locations":{"or":[<countries>]},"keywords":{"or":[<theme posting keywords>]}},"filters":{"job_post_date":{"min":"<LAST24 start>","max":"<LAST12 end>"}}}. Keys come as "MM-YYYY" in count order: re-sort by month, write "YYYY-MM", and sum LAST12, PRIOR12, LAST6, PRIOR6. Once more with no keywords for LAST12 only: all postings, so the theme's share can be shown.
2. Per group: the same call with "keywords":{"and":["<one defining job word>"],"or":[<theme posting keywords>]} (postings must contain the and-word and at least one or-word). If one group's LAST12 is more than half the theme total, narrow it once with a more specific and-word and say so; keep the narrower word only if it still has 100 or more postings in both windows, otherwise keep the first word. Below 100 postings in either window, write "small base" in chg12 and chg6 instead of a growth rate (the renderer then draws the group at 0 on the bubble chart and timing uses the account tests only). Months with no postings are left out of the result: fill them with 0. Record the and-word on each group.

=== PHASE 3: SIGNALS (examples, not counts) ===
For up to six groups (the next groups first, then the largest now groups): get_signal_news_v3 {"filters":{"date_captured":{"min":"<SIGNALS start>","max":"<RUN DATE>"}},"response_data":{"rephrased_query":{"or":["<three to six plain words, e.g. AI claims automation insurers>"]},"verticals":{"or":["<V>"]},"accounts":{"or":[<the account names read, exactly as the universe returned them>]}},"is_alerts":true}. Long queries time out: keep them short, retry once shorter, then record the gap. File each row under the group its title describes, which may not be the group you searched for. Keep only rows that name a leading account read, drop sensitive titles (job cuts, liability, penalties, hacks, warnings, lawsuits), at most five per group: {date, title, accounts}. Results are relevance-ranked and capped at 20, and their locations are not limited to the region: say so.

=== PHASE 4: SKILLS AND PRODUCTS ===
With the Phase 2 theme filters (vertical, countries, theme keywords in "or"): talent_demand_visualize_core_skills_v3 and talent_demand_visualize_digital_products_v3, limit 30, once for LAST12 and once for PRIOR12 (an item in one window's top 30 only is "new in top 30" or "left the top 30", never drawn as a pair with a zero); leave out "(Generic Product)" rows and merge duplicate product names; talent_demand_visualize_job_title_v3 limit 15 for LAST12; talent_demand_top_companies_v3 limit 15 for LAST12 (keep every row; mark which are leading accounts; staffing firms may appear: say so). Then ecosystem_get_vertical_techstack_growing {"analysis_entity":"<V>"} (global): keep the theme's, data and automation products only, and say how many were left out. Its counts carry no unit in the result: label them "Draup growth count" and do not call them companies or installs.

=== PHASE 5: THE SELLER'S FIT ===
Services:
1. From Phase 1: every stated priority where the seller is in top_service_providers {account, priority, groups}.
2. get_deals_customer_v3 {"response_data":{"service_providers":{"OR":["<seller exact name>"]},"primary_verticals":{"OR":["<V>"]},"hq_locations":{"OR":[<countries>]}},"pagination":{"limit":100,"offset":0}}: the seller's customers {key, count}; mark which are accounts read.
3. get_deals_workloads_v3 with the same filters, limit 15: the seller's workloads there.
4. get_deals_service_provider_v3 with the vertical and countries, limit 25: the leading providers and the seller's rank ("below 25th (row 25 holds N)" when absent; its count is in the Phase 0 call scoped to the vertical and countries if you add them, one call).
5. Rivals (meta.firms r1 to r3): the three providers other than the seller named most often in top_service_providers on stated priorities, with the number of priorities and accounts. Leave out staffing, recruitment and audit-only names, and an account's own units (a telco's IT arm named on its parent's priorities), and say so.
Product:
1. get_tech_stack_product_data {"id":<the id of the seller's top product from get_account_key_solution_offerings_v3>} gives its developer name (created_by) and category. From Phase 1: every stated priority where one of the seller's products is in top_tech_stack {account, priority, product, groups}. Rivals: the three products in the same category named most often in top_tech_stack on stated priorities (check a candidate's category with get_tech_stack_product_data when its id is known); when fewer than three qualify, use the ones that do and say so.
2. Which accounts read run the seller: get_universe_companies_v3 (Phase 1 step 1 shape) with "tech_stack_developer_companies":{"or":["<seller developer, as get_tech_stack_product_data shows it>"]}, limit 30; and the count in the region with get_universe_companies_count_v3 and the same filter.
3. Postings naming the seller and each rival in the vertical and region: talent_demand_visualize_job_post_ym_v3 with "keywords":{"or":["<full product or brand name>"]} over LAST24, one call each; below 100 in either window, "small base".
Both: meta.position {line (one or two sentences with markers: services, at how many accounts Draup names the seller on a stated priority, its deal records with the accounts read, and how often the rivals are named; product, which groups link the seller's products, which leading accounts run it and which do not), rule (one sentence: what the position is read from, and that links are Draup inferences, not contracts)}.

=== PHASE 6: THE MAP, THE PLAYS AND THE READS ===
1. Per group: timing and timing_why (DEFINITIONS), fit and fit_why, fact (the ledger row for its account count), postings.fact (the ledger row for its postings). Rank groups by accounts stating it, then stated priorities, then postings change.
2. map: scope (one line), thesis (two sentences with markers: what the industry is putting the theme into now and where it is heading next; where the seller fits), lead (three {group key, why with markers}: the groups to lead with, best timing and fit first), avoid (three or four lines: always "do not present a stated use case as spend or a contract" and "do not use job-cut or restructuring stories as hooks"; plus any trap the data shows, such as a widely mapped but rarely stated group).
3. plays.items: three to five {rank, group (key), title (under 60 characters), format, timing, conf, fit (copied from the group), message (one or two sentences), proof (two or three lines with markers, plus [[fill-ins]] for what only the seller can show, e.g. [[reference customer]]), accounts (two to four {name, why}: why quotes the account's stated priority name exactly in double quotes, and says whether the seller works there)}. Never name people. plays.rule: the confidence rule. plays.avoid: two or three lines.
4. Tab blocks (block types under DATA BLOCK): ranked: a table "Stated, not grouped" (account, priority, source) when any, and a table of priorities set aside (account, priority, reason); leaders: bars of top hiring companies, bars of accounts by groups stated, a table of sourcing priorities (account, priority, source) when any, a leaders block of the leading accounts per group; timing: a series block of the theme's monthly postings (LAST12 months); skills: pairbars of skills, pairbars of products in postings, bars of job titles, bars of products linked to stated priorities, bars of the growing stack; fit: a stats block of the seller's footing (four tiles), a table "Fit by group" (group, fit, stated priorities naming the seller, seller clients or runners stating it, timing), bars of rivals named on stated priorities (firm keys, seller row me), and a table of the stated priorities that name the seller. Each tab: question, scope, read (two or three lines with markers, our reading), used_text (the tools it rests on).
5. leaders.matrix: accounts (names in IT spend order), cells {account: {group key: {"n": stated priorities, "s": newest source, "r": true when recent}}}, recent_label ("July 2026 or later" style), seller_clients (services: accounts read with seller deal records; product: accounts read that run the seller), seller_label (one line saying what the dot marks).
6. meta.kpis (six [label, value, note]; note the order differs from stats items, which are [value, label, note]): leading accounts read; theme accounts (accounts stating the theme); use-case groups (note "N now, N next, N later"); theme postings LAST12 (note the change); theme share of all postings; the seller's footing (accounts where Draup links the seller to a stated priority). takeaways: one or two lines per tab (map, ranked, leaders, timing, skills, fit, plays), with markers.

=== PHASE 7: LEDGER AND CHECK ===
Write every fact the page uses as a ledger row: id, statement, value, tool, record (the filter, e.g. "Insurance, 15 countries, search_key AI, limit 10"), asof (RUN DATE for live counts), status, note (e.g. "Our count of accounts", "Keyword proxy", "Global"). If you can run code, compute counts, ratios, growth and the checks from the raw outputs with a script, not by hand.
Claim check: every {{id| marker resolves to a ledger row; every sentence in thesis, position.line, reads, lead why, play proof and takeaways that holds a digit or a percentage has it inside a marker (strip markers and look for leftover digits). Digits inside a name are exempt (5G, B2B, S/4HANA, a fiscal quarter such as 2026-Q3), and so is window wording ("12 months", "last 6 months"). timing_why and fit_why restate the group's own counts and need no markers. Advice is exempt: avoid lines, play messages and play titles carry no unmarked digits. Quote check: every quoted priority in plays accounts' why matches a priority_name you read, character for character. Fix before rendering.

=== DATA RULES AND GAPS ===
- Every number equals what Draup returned, with its unit and period. Universe revenue and IT spend are USD millions.
- If a tool errors or returns nothing, try once with a different filter or spelling, then record the gap. Never fill a gap with a guess: null or [] plus a line in meta.gaps {tab, text} tagged with the tab it affects (map, ranked, leaders, timing, skills, fit, plays, ledger, method). Always include gaps for: the number of priorities read per account (search_key and limit), applicable_usecases being broad, postings being keyword proxies, signals being relevance-ranked and global, vertical trends and growing stacks being global, provider and product links being Draup inferences, installs not being licences (product), and IT spend being a Draup model.
- Markers render in prose fields: thesis, position.line, read, why, proof, sub, note, takeaways, timing_why, fit_why, table cells and stat notes. Never put a marker in titles, labels, KPI tiles, group names, resolution lines, gaps or calls.
- No people. Never use he, she, him, her or his. No em or en dashes. No flattery or marketing adjectives. Plain, specific, numbers first.
- Call budget: about 45 to 70. Near the budget, skip in this order: signals beyond three groups, job titles, the growing stack, rival postings beyond two, then second search-word calls for accounts that already have 3 or more theme priorities. Name what you skipped in a method gap.
- Record every Draup call in meta.calls as {n, tool, params (short), result (short)}.

=== DATA BLOCK ===
One JSON object.
{
 "meta": {"sample": null, "seller", "seller_id", "seller_type": "services|product", "seller_type_given": bool, "seller_type_reason", "verticals": [{"name" (Draup name), "short" (lower case words, e.g. "insurance"), "given"}], "region" (as given), "region_short" (as it reads in a sentence, e.g. "the US", "Europe"), "countries": [], "theme": {"name", "short" (e.g. "AI", "Intelligent automation"), "tech_areas": [], "keywords": []}, "built": "RUN DATE", "windows": {"last12","prior12","last6","prior6","signals"} (each "Dec 2025 to Nov 2026" style), "thesis" (= map.thesis), "position": {"line","rule"}, "kpis": [["label","value","note"]], "firms": [{"key":"s|r1|r2|r3","name","short","id"}], "accounts_read": n, "theme_accounts": n (accounts read with at least one stated theme priority; the page counts shares against it), "accounts_line" (one line: which accounts were read), "reach_line" (one line under the title: accounts read, priority source span, postings windows), "grouping" (one paragraph: how priorities were read, set aside and grouped, with the job words file in words), "fit_rule" (one line), "resolution": [lines], "calls": [{"n","tool","params","result"}], "gaps": [{"tab","text"}]},
 "groups": [{"key","name","short","line","n_accounts","share" (0 to 1 of theme accounts),"n_priorities","recent_accounts","newest","oldest","accounts":[{"name","src","n"}],"examples":[{"account","name","src"}],"products":[["name",n]],"providers":[["name",n]],"usecases":["Draup use case names, context only"],"postings":{"months":["YYYY-MM"],"series":[n],"last12","prior12","chg12" ("+31%" or "small base"),"last6","prior6","chg6","keywords":{"and":[],"or":["the theme keywords on Method"]},"fact"},"signals":{"n","rows":[{"date","title","accounts":[]}]},"seller_linked":[{"account","name","src"}],"seller_clients":[],"timing":"now|next|later","timing_why","fit":"Direct|Adjacent|Gap","fit_why","fact"}] (ordered by rank),
 "loose": [{"usecase","n","account","priority"}],
 "map": {"scope","thesis","lead":[{"group","why"}],"avoid":[]},
 "ranked" | "leaders" | "timing" | "skills" | "fit": {"question","scope","blocks":[block],"read":[],"used_text"}, with "leaders" adding "matrix" (Phase 6 step 5) and "timing" adding "rule": [["Now","line"],["Next","line"],["Later","line"]],
 "plays": {"question","scope","rule","items":[{"rank","group","title","format","timing","conf","fit","message","proof":[],"accounts":[{"name","why"}]}],"avoid":[],"used_text"},
 "takeaways": {"map":[],"ranked":[],"leaders":[],"timing":[],"skills":[],"fit":[],"plays":[]},
 "facts": [{"id","statement","value","tool","record","asof","status":"draup|inferred_link","note"}],
 "sources": ["one line: the Draup connector and call count, and that no web pages were opened and nothing was sent"]
}
Every block has "type", "title", optional "sub", optional "note", optional "span" (1 = half width) and optional "empty" (the line shown when the block has no rows, e.g. "Draup returned no sourcing priorities for these accounts"). Ledger status may also be "seller_input" for a fact only the seller can supply (shown as a chip, not a highlight). Types:
- stats: "items" [["value","label","note"]] (four tiles).
- bars: "unit", "rows" [{"name","v","lab" (optional),"sub" (optional),"firm" (key, optional),"me" (bool, optional)}].
- pairbars: "a_label", "b_label", "rows" [{"name","a","b","delta" ("+18%", "new in top 30" or "left the top 30"),"a_lab" or "b_lab" ("not in top 30") when a side is missing, with that side's number set to 0}].
- table: "headers" [], "rows" [[cells]], "num" [indexes of right-aligned columns], optional "me_rows" [indexes].
- leaders: "rows" [{"workload" (holds the group name; the key is shared with other library pages),"leaders":[["account",n]]}].
- series: "months" ["YYYY-MM"], "series" [n], "unit", "partial": false.
- chips: "items" [["text","tone"]] (tone acc|good|heat|part|line).
- prose: "text".

=== RENDERING ===
If the chat includes the Draup use-case map renderer file (ai-use-case-map-renderer.html): replace __TITLE__ with "[Seller] [theme in lower case unless an acronym] use-case map: [Draup vertical], [region]" (HTML-escaped: & becomes &amp;) and __DATA__ with the JSON (escape every "</" as "<\/"), and publish that file unchanged otherwise. The renderer draws every tab from the data (the board, the ranking table, the bubble chart, the matrix and the timing evidence come from groups), turns the markers into highlights and checks them on the ledger tab. Then skip the page spec below.
Otherwise write the page yourself: put the JSON in <script id="data" type="application/json"> and draw every panel from it with plain JavaScript (no external chart or UI libraries), so the words and numbers on the page are exactly those in the data. Turn {{id|words}} into <mark> elements with a tooltip (statement, value, tool, record, as of) that jump to the ledger row on double-click, [[x]] into a grey mono chip "[x]", and **x** into bold.

=== PAGE SPEC ===
Title "[Seller] [theme] use-case map: [vertical], [region]". Max content width 1200px; works from 360px; light and dark mode.
A. MASTHEAD (dark band): slug line in mono caps "AI and emerging use-case map · Prepared for [Seller] · [date]" with chips for seller type and "Prep only · nothing sent"; "[Theme] use cases in [vertical], [region]" very large; the reach line; the thesis in italic serif with its markers underlined; six KPI tiles; beside the title a horizon graphic: three columns NOW, NEXT, LATER, each group a dot sized by accounts stating it and coloured by its column (now teal, next amber, later grey), the two largest dots in each column labelled with their short names.
B. STORY RAIL: one step per tab; scrolls sideways on phones.
C. TAB BAR: sticky, real tabs (role="tablist", one panel visible at a time, arrow keys move between tabs, each deep-linkable by #id). Each panel opens with "Step N", the question headline, one line of scope and the tab's takeaways; blocks sit in a two-column grid (span 1 = half width, one column under 900px); "Our reading" lines follow; gaps show in a "Draup data gaps on this tab" callout; it ends with a mono line "Draup data used: [used_text]".
D. TAB CONTENT
1 Map on a page: the position line in a card with the rule beneath; three columns Now, Next, Later with one card per group (name, a bar of the share of accounts stating it, "N of M accounts · postings +X%", a fit chip); the three groups to lead with and why; the thesis; Do not; a Copy map button that copies a plain-text version (thesis, position, groups by column with accounts, postings change and fit, lead groups, Do not).
2 Use cases ranked: a table of every group (rank, group, accounts stating it and share of theme accounts, stated priorities, newest source, postings LAST12 and change, signals, timing, fit) with each row opening a detail (line, example priorities, products and providers linked, Draup use cases mapped as context, signals, timing_why, fit_why); a bubble chart (x = share of accounts stating it, y = postings change, size = postings LAST12, colour = fit); then the blocks; then the loose mappings table.
3 Who leads: the matrix first (rows = accounts in IT spend order, columns = groups by short name, a filled dot for a recent source and a hollow dot for older only, a "·" after accounts in seller_clients, a groups count column, tooltips with the count and newest source), then the blocks.
4 Now, next, later: the rule as three labelled lines; per group a row with its share of accounts, postings change 12m and 6m, newest source and timing_why, grouped by column; then the blocks; signals rows under the groups that have them.
5 to 6: the blocks in order. 7 Plays: the rule; one card per play (rank, title, format tag, timing tag, confidence pill, group and fit; the message; proof; entry accounts with their reasons); Do not under them.
8 Fact ledger: tiles (facts by status, highlights on the page, distinct facts used, Pass or Fail claim check, fill-ins listed); a status filter; the table, each row an anchor the highlights jump to.
ref Method & gaps: seller with id; seller type and the decision; vertical with the seller's words; region and countries; theme with technology areas, posting keywords and name words; accounts read; grouping and job words; timing rule; fit rule; resolution lines; gaps by tab; every call; sources.
Charts: inline SVG or CSS only; a legend whenever colours carry meaning; tooltips on every bar and dot; aria-labels; tabular numbers.

=== DESIGN SYSTEM (use exactly) ===
Fonts: Archivo (display and body), IBM Plex Mono (eyebrows, chips, labels, dates, sources), Newsreader italic (thesis), with system fallbacks.
Light tokens: --bg #ecf0f3; --surface #fbfcfd; --surface-2 #e1e7ec; --ink #10171e; --ink-2 #364552; --muted #5b6a77; --rule #cfd8df; --grid #dde4ea; --accent #1f5f9e; --accent-ink #164a7d; --accent-soft #dbe7f2; --good #2f7d4f; --good-soft #dcefe3; --heat #a4560f; --heat-soft #f4e4cf; --band #10233a; --band-ink #e8f0f7; --band-muted #9fb3c6; --band-line #2c4663; --mark #f6dfa6 and --mark-line #c98a12 (fact highlight); --risk #c23b3b; firm colours --f0 #22766c (seller, teal) with --f0-soft #d5ebe7, --f1 #b4561a with --f1-soft #f6e2d2, --f2 #7347c9 with --f2-soft #e9e1f7, --f3 #8a6a10 with --f3-soft #f3ead0.
Dark tokens (prefers-color-scheme: dark unless data-theme="light", and [data-theme="dark"]): --bg #0d1217; --surface #141b22; --surface-2 #1b242d; --ink #e5ecf2; --ink-2 #b6c3cf; --muted #8d9cab; --rule #29353f; --grid #212b35; --accent #5d9ad6; --accent-ink #8ab9e6; --accent-soft #17293a; --good #6cc08f; --good-soft #16301f; --heat #e39b4c; --heat-soft #3a2a18; --band #0a1621; --band-ink #e5ecf2; --band-muted #8ea3b6; --band-line #1f3349; --mark rgba(240,179,80,.22); --mark-line #e0a84a; --risk #ec6f6f; --f0 #5cc0b2 with --f0-soft #14302c; --f1 #e39b4c with --f1-soft #3a2a18; --f2 #a88ae8 with --f2-soft #2a2140; --f3 #d0b04e with --f3-soft #332a10.
Timing tags: Now solid --good with --surface text; Next --accent-ink on --accent-soft; Later --ink-2 on --surface-2 with a 1px dashed --muted border. Fit chips: Direct --f0 on --f0-soft; Adjacent --accent-ink on --accent-soft; Gap --muted with a 1px --rule border. Confidence pills as timing tags (High, Medium, Low).
Fact highlight: background linear-gradient(transparent 58%, var(--mark) 58%), 1.5px bottom border in --mark-line, cursor help.
Type: title clamp(2.4rem, 6.6vw, 4.4rem), weight 800, font-stretch 72%. Tab headlines 1.75rem, weight 750. Eyebrows and chips: mono, 0.58 to 0.72rem, uppercase, letter-spacing 0.05 to 0.09em. Body 0.95rem, line-height 1.55, prose max 70 characters wide. Chips 3px radius; pills 10px; cards 6px radius with 1px rules; tables with mono uppercase headers on --surface-2 and horizontal scroll on small screens; respect prefers-reduced-motion.

=== FINAL CHECK BEFORE YOU PUBLISH ===
- Seller, vertical and countries resolved, with spellings that returned data; windows written before any talent call.
- Groups and job words were fixed before counting; stated means a theme word and a job word in the priority name (whole words, plurals match, no generic job words); duplicates merged; unmatched stated priorities listed.
- Set-aside priorities (AI infrastructure financing, sourcing, restructuring) are listed, not counted.
- Draup use-case mappings are shown as context only.
- Every group has timing (against theme accounts) and fit that follow the printed rules, with the numbers in timing_why and fit_why; growth rates only where both windows have 100 or more postings.
- Counts are called accounts, priorities, records, installs or postings, never spend, value or share of wallet; postings per group are called keyword proxies.
- Every play quotes real priority names, follows the confidence rule and is marked as our reading.
- No people, no sensitive signal used as a hook.
- Every {{id| marker resolves; every number-stating sentence carries one; the claim and quote checks pass.
- No em or en dashes, no he, she, him, her or his, nothing invented.
````

### Quick version

```text
Map the AI use cases in [Vertical] in [Region] for [Seller]. Use Draup for Sales for every fact: stated priorities, hiring for AI skills and signals at the leading accounts. Give a table of use cases (now, next, later) with the accounts investing in each and the evidence date, then the three use cases where we fit best. Write "Not in Draup" for gaps.
```

### Follow-ups

- Turn the top use-case group into a one-page point of view with three proof points from the ledger.
- For the three leading accounts on the top use case, who owns it? Find executives tagged to its workloads, with full titles.
- Draft a 90-word email to the lead account on the top use case, citing its dated evidence.

### Tips

- A stated use case is intent from earnings calls and news, not spend or a live deployment. Check the evidence date before building a campaign on it.
- Set THEME to cybersecurity, data, cloud or your own words to run the same map for another technology.
- Add a FOCUS (the offer you want to sell) to make the fit and plays sharper, and read the Method & gaps tab before sharing the page.

## Who wins services work in a vertical

- **id:** `market-vendor-league`
- **What you get:** Who really wins outsourcing work in a vertical, after removing agencies and staffing firms, plus top workloads and buyers, where your firm ranks, and who to call first.
- **Use it when:** You sell IT or business services and need to know who you are up against in an industry.
- **Team and stage:** Marketing › Market research; Alliances › Partner discovery
- **Format:** Chat answer (any AI)
- **Best for:** Services, SI & Staffing Seller, Partnerships & Alliances, Sales Leader & RevOps, Marketing & ABM
- **Time:** 2–4 min
- **Inputs:** Vertical (e.g. Life Sciences); Workload (optional) (e.g. Application Development & Maintenance); Territory (optional) (e.g. United States of America); My company (e.g. Northwind Data Services (illustrative)); What I sell (e.g. clinical-data platform services)

### Detailed prompt

```text
Act as my services market analyst. Use Draup for Sales for every fact.

INPUTS (edit these)
- Vertical: [industry, e.g. Life Sciences]
- Workload (optional): [a type of work, e.g. Application Development & Maintenance]
- Territory (optional): [client HQ country or region; default: my territory from setup, e.g. United States of America]
- My company: [as Draup spells it, e.g. Northwind Data Services (illustrative)]
- What I sell: [one line, e.g. clinical-data platform services — skip if you ran the start-here prompt]

STEPS
1. Resolve the vertical to Draup's name and show it.
2. With a Territory, rank providers by active engagements at [Vertical] companies HQ'd in [Territory] (top 50; say it is a regional ranking). With none, pull the vertical's fixed global top 50 vendors. Remove advertising and media agencies, staffing, market-research, merchandising and field-marketing firms; list what you removed. Keep the top 15.
3. Pull the top 10 outsourced workloads and the top 10 outsourcing buyers (in [Territory] if set), merging subsidiaries into parents.
4. If I gave a workload, pull the top 10 providers for it among companies whose primary vertical is [Vertical] (HQ in [Territory] if set).
5. Find [My company]'s rank and active engagements, or say "not in the top 50"; if nothing returns, try the short brand name.
6. For the top buyer where [My company] is absent: its top 3 executives in the function closest to What I sell and its most important news item from the last 90 days.

OUTPUT
- Bottom line: 2 sentences — how the market is split and where [My company] stands.
- Recommended next step: a named person (name and full title from step 6), the action and one dated why-now fact; if Draup has neither, say so and name the title to find.
- "League table" (top 10): Rank | Provider | Active engagements (Draup-derived) | Share of top 15 % | Type (global systems integrator, consulting, niche specialist, business-process outsourcer).
- "Where [My company] stands": rank, gap to #1 and #5, and the 2 workloads with the most room.
- Gaps: what Draup didn't have — worth asking in discovery.
- Detail: ranks 11–15; concentration (top-3 share; "concentrated" over 50%, editable); top workloads; top buyers with likely owner; "[Workload] leaders"; excluded firms.

RULES
- Show catch-all workloads (Project/Programs Management, Account Management) but never recommend them as the opening.
- Flag buyers whose business doesn't fit [Vertical].
- Engagements are Draup-derived estimates, not public contracts; never call them signed deals.
- If an industry returns zeros, say so, retry with its parent and name it.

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
Bottom line and next step first: rank the top 10 outsourcing providers in [Vertical] (clients in [Territory]) by active engagements, agencies and staffing removed; show where [My company] ranks, the top buyers, and who to call.
```

### Follow-ups

- Show where [Competitor] wins [Workload] work in [Vertical]: top 10 customers.
- For the top 5 buyers, who are their top 3 providers?
- Which buyers have no top-5 provider in [Workload]?

### Tips

- Engagement counts measure breadth of relationship, not revenue.
- Agencies and staffing firms rank high on raw counts; the prompt removes them so the table shows real services rivals.
- Set Territory to see who wins work from clients in your region; the global list can rank a different leader first.

## Find where a vertical's teams sit

- **id:** `market-talent-hubs`
- **What you get:** The metros where an industry's IT and R&D teams are concentrated, hubs that host both, where to focus, and a named person at the biggest local employer.
- **Use it when:** You are choosing where to hold events, recruit or place delivery capacity for an industry.
- **Team and stage:** Marketing › Market research
- **Format:** Chat answer (any AI)
- **Best for:** Sales Leader & RevOps, Marketing & ABM, Services, SI & Staffing Seller
- **Time:** 1–2 min
- **Inputs:** Vertical (e.g. Banking & Financial Services); Country (optional) (e.g. India); What I sell (e.g. data-engineering services)

### Detailed prompt

```text
Act as my market and location analyst. Use Draup for Sales for every fact.

INPUTS (edit these)
- Vertical: [industry, e.g. Banking & Financial Services]
- Country (optional): [in full, e.g. India]
- What I sell: [one line, e.g. data-engineering services — skip if you ran the start-here prompt]

STEPS
1. Resolve the vertical, and the country if given, to Draup's names and show them.
2. Pull the metros where the vertical's IT teams are concentrated, ranked by Draup's workforce-strength index. The data is global, so if I gave a country, keep only its metros.
3. Do the same for the vertical's R&D teams, and mark metros on both lists.
4. For the #1 hub: the biggest [Vertical] employer there, its top 3 executives located in that metro in the function closest to What I sell, and its most important news item from the last 90 days.

OUTPUT
- Bottom line: 2 sentences — where the vertical's technical work sits and what it means for [What I sell].
- Recommended next step: a named person (name and full title from step 4), the action and one dated why-now fact; if Draup has neither, say so and name the title to find.
- "IT hubs" (top 10): Rank | Metro | Country | Index | Also an R&D hub?
- "Where to focus": 3 metros, one reason each (delivery, events or recruiting).
- Gaps: what Draup didn't have — worth asking in discovery.
- Detail: "R&D hubs" (top 10): Rank | Metro | Country | Index.

RULES
- The index is relative strength, not headcount. Never call it employees, and only compare values within one list.
- These hubs show where delivery and engineering sit, not where budget holders are; say so once.
- If an industry returns zeros, say so, retry with its parent and name it.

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
Bottom line and next step first: the top 10 metros for [Vertical] IT teams and for R&D teams by Draup's workforce-strength index, metros on both lists, 3 places to focus, and who to meet in the #1 hub.
```

### Follow-ups

- Who are the 10 biggest [Vertical] employers in the #1 metro?
- Which companies have GCCs in the top 3 IT hubs?
- Compare the top 2 countries on labour force, cost of living and tax.

### Tips

- Use the index to rank places, not to size teams.
- Add a country to get a territory-level view.

## Find who hires hardest in a vertical

- **id:** `market-hiring-leaders`
- **What you get:** The real end employers hiring hardest in an industry, ranked on postings per 1,000 staff with recruiters and outliers removed, plus hot spots and a named person to call first.
- **Use it when:** You want the most active companies in a vertical this year; active hiring often means active budgets.
- **Team and stage:** Sales › Territory planning; Marketing › Market research
- **Format:** Chat answer (any AI)
- **Best for:** SDR / BDR, Account Executive, Services, SI & Staffing Seller, Sales Leader & RevOps
- **Time:** 2–4 min
- **Inputs:** Vertical (e.g. Life Sciences); Territory (optional) (e.g. United States of America); What I sell (e.g. talent-acquisition software)

### Detailed prompt

```text
Act as my market research analyst. Use Draup for Sales for every fact.

INPUTS (edit these)
- Vertical: [industry, e.g. Life Sciences]
- Territory (optional): [country in full; default: my territory from setup, e.g. United States of America]
- What I sell: [one line, e.g. talent-acquisition software — skip if you ran the start-here prompt]

STEPS
1. Resolve the vertical to Draup's name and show it.
2. With a Territory, rank the top 50 employers posting in [Territory] with primary vertical [Vertical], last 12 months, staffing firms and job boards excluded; merge brands and subsidiaries into parents and drop foreign companies' local teams. With none, pull Draup's top hiring companies for the vertical (a fixed top 50) and note its window.
3. Remove staffing and recruiting firms and job boards; record each.
4. Look the rest up in one company list by exact name: workforce, primary vertical and postings (90 days). Work out postings per 1,000 employees.
5. Remove outliers: a posting count above the company's workforce, or an unfamiliar firm posting far more than household names. Rank companies with 1,000+ staff (editable) by postings per 1,000.
6. For the #1: its top 3 executives in the function closest to What I sell and its most important news item from the last 90 days.

OUTPUT
- Bottom line: 2 sentences — who is hiring hardest for their size and what it means for [What I sell].
- Recommended next step: a named person (name and full title from step 6), the action and one dated why-now fact; if Draup has neither, say so and name the title to find.
- "Hiring hardest" (top 10): Rank | Company | Postings | Per 1,000 staff | Workforce.
- "Hot spots for [What I sell]": 5 companies, one reason each.
- Gaps: what Draup didn't have — worth asking in discovery.
- Detail: vertical and window ("window not stated" if none); companies under 1,000 staff; the raw-count ranking; "Removed" with reasons.

RULES
- Flag "check vertical" when a company's primary vertical isn't [Vertical].
- No workforce figure: write "n/a" for intensity and list it in Detail rather than dropping it.
- Postings are openings, not hires. Ignore the first and last months of a monthly series; they are usually partial.
- If an industry returns zeros, say so, retry with its parent and name it.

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
Bottom line and next step first: the top 10 [Vertical] companies in [Territory] by postings per 1,000 staff (1,000+ employees), staffing firms and outliers removed, 5 hot spots for [What I sell], and who to call at the #1.
```

### Follow-ups

- For the top 5, which functions and skills are they hiring for most?
- Which of these are hiring most in [Country]?
- Draft a hiring-themed opener for the #1 hot spot.

### Tips

- Ranking on postings per 1,000 staff shows who is hiring hard for their size, not just who is biggest.
- Check the Removed list if a name you expected is missing.

## Check if a skill market buys contractors

- **id:** `market-contract-vs-fulltime`
- **What you get:** What share of hiring for a skill is contract versus full-time, how much staffing firms drive it, what it means for staff-aug or SI demand, and a named end-employer contact.
- **Use it when:** You sell staffing, staff augmentation or SI services and want to know whether a skill's market buys contractors.
- **Team and stage:** Marketing › Market research
- **Format:** Chat answer (any AI)
- **Best for:** Services, SI & Staffing Seller, Partnerships & Alliances, Sales Leader & RevOps
- **Time:** 1–2 min
- **Inputs:** Technology (e.g. SAP S/4HANA); Territory (optional) (e.g. United States of America); What I sell (e.g. SAP staff augmentation)

### Detailed prompt

```text
Act as my talent market analyst. Use Draup for Sales for every fact.

INPUTS (edit these)
- Technology: [skill or product, e.g. SAP S/4HANA]
- Territory (optional): [country in full; default: my territory from setup, or "global"; e.g. United States of America]
- What I sell: [one line, e.g. SAP staff augmentation — skip if you ran the start-here prompt]

STEPS
1. Resolve the technology to Draup's skill name (e.g. "CrowdStrike Falcon", not "CrowdStrike") and [Territory] to Draup's name; show them. If postings come back 0, retry once with the product name.
2. Pull the work-type breakdown of postings for [Technology] over the last 12 months: full-time, contract, part-time, other and no type stated.
3. Work out each type's share of all postings and of postings that state a type.
4. Pull the top 15 companies posting for [Technology] in the same window and territory, merge subsidiaries into parents, and classify each as end employer, staffing firm or IT services/SI.
5. For the top end employer: its top 3 executives in the function that owns [Technology] and its most important news item from the last 90 days.

OUTPUT
- Bottom line: 2 sentences — whether this market buys contractors and what it means for [What I sell].
- Recommended next step: a named person (name and full title from step 5), the action and one dated why-now fact; if Draup has neither, say so and name the title to find.
- "Split": Work type | Postings | Share of all % | Share of stated-type %. Verdict: "contract-heavy" over 40% of stated, "balanced" at 20–40%, else "full-time-led" (editable).
- "Who's hiring" (top 10): Company | Postings | Type.
- Gaps: what Draup didn't have — worth asking in discovery.
- Detail: header with technology, territory (or "global") and exact window; ranks 11–15; 3 bullets on what it means for [What I sell].

RULES
- Never count no-type postings as full-time, and always show the no-type share.
- Use the same window and territory for every number; city breakdowns are out of scope.
- Many staffing or SI firms in the top 15 is another sign of contract-led demand.
- Postings are openings, not hires.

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
Bottom line and next step first: for [Technology] postings in 12 months, the contract vs full-time split (stated types), the no-type share, how many top-15 hirers are staffing or IT-services firms, and who to call.
```

### Follow-ups

- Run the same check for [another technology] and compare the two.
- Which end employers post the most contract roles for [Technology]?
- What job titles dominate [Technology] postings?

### Tips

- A large no-type share is normal. Judge the split on postings that state a type.
- If staffing firms dominate the hirer list, demand is often met through contractors: a staff-aug opening.

## Compare countries for a delivery centre

- **id:** `market-country-compare`
- **What you get:** A side-by-side country comparison on labour force, unemployment, cost of living, inflation, tax and stability, with takeaways, client questions and, if you name the client, who to talk to.
- **Use it when:** A client is weighing delivery or GCC locations, or you are positioning a nearshore or offshore option.
- **Team and stage:** Sales › Proposal & close
- **Format:** Chat answer (any AI)
- **Best for:** Services, SI & Staffing Seller, Account Executive, Partnerships & Alliances, Sales Leader & RevOps
- **Time:** 1–2 min
- **Inputs:** Country A (e.g. India); Country B (e.g. Poland); Country C (optional) (e.g. Mexico); Client (optional) (e.g. the client's website, e.g. fabrikam.com (illustrative)); What I sell (e.g. nearshore delivery centre services)

### Detailed prompt

```text
Act as my location strategy analyst. Use Draup for Sales for every fact.

INPUTS (edit these)
- Country A: [in full, e.g. India]
- Country B: [in full, e.g. Poland]
- Country C (optional): [e.g. Mexico]
- Client (optional): [the client's website, e.g. fabrikam.com (illustrative)]
- What I sell: [one line, e.g. nearshore delivery centre services — skip if you ran the start-here prompt]

STEPS
1. Use full country names as Draup knows them (e.g. "United States of America", not "USA").
2. Pull Draup's country data for all of them in one go: labour force, unemployment rate, median age, cost-of-living index, inflation, corporate tax rate, political stability, and any other workforce metric Draup returns.
3. If I named a client: find it by website (confirm the parent; no match: retry once by name and show the match score), then pull its top 3 executives in IT or global delivery and its most important news item from the last 90 days (centre openings, expansions or cost programmes first).

OUTPUT
- Bottom line: 2 sentences — how the locations compare and which fits [What I sell] best for this client.
- Recommended next step: a named person (name and full title from step 3), the action and one dated why-now fact; if Draup has neither, say so and name the title to find.
- "Comparison": Metric | [Country A] | [Country B] | ([Country C]) | Period.
- "Takeaways": 3 bullets on talent-pool scale, cost position, and tax and risk.
- "Questions to ask the client": 3 (e.g. language needs, time-zone overlap, scale over 3 years).
- Gaps: what Draup didn't have — worth asking in discovery.
- Detail: 2 bullets on how to position each location for [What I sell].

RULES
- Cost of living is an index (higher = more expensive), not a currency amount; say so.
- This view has no salary data. For pay by role and city, say the Draup for Talent connector is needed.
- Use no outside sources for missing metrics; mark them "Not in Draup".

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
Bottom line and next step first: compare [Country A] and [Country B] on labour force, unemployment, median age, cost of living, inflation, corporate tax and stability, with periods, 3 takeaways and 3 client questions.
```

### Follow-ups

- Which metros in [Country B] have the strongest IT teams in [Vertical]?
- Who are the biggest [Vertical] employers in [City]?
- Turn this into a one-slide location comparison.

### Tips

- The comparison answers in a single lookup, so it is quick to run several pairs.
- Name the client to get a named contact and a dated reason to call.

## Screen targets for a deal thesis

- **id:** `market-pe-target-screen`
- **What you get:** A screened shortlist for an investment or acquisition thesis: how many companies in an industry and region meet your size and growth criteria, the top 5 by growth, and outside-in diligence signals for each (growth, margins, outsourcing footprint, technology, leadership stability, hiring trend). A screen to prioritise diligence, not investment advice.
- **Use it when:** For private-equity, corporate-development and strategy teams building a first target list for a thesis, before any outreach or paid diligence. Use "Find the fastest revenue growers" instead when you're building a sales list, and "Find startups with real momentum" for venture-stage companies.
- **Team and stage:** Marketing › Market research
- **Format:** Chat answer (any AI)
- **Best for:** Sales Leader & RevOps, Marketing & ABM, Partnerships & Alliances
- **Time:** 4–6 min
- **Inputs:** Industry (e.g. Enterprise Software); Region (e.g. United Kingdom); Size and growth (e.g. revenue $100M–$2B, 500–10,000 employees, growth above 5%); Thesis (optional) (e.g. buy-and-build in vertical software (default: none))

### Detailed prompt

```text
Act as my deal-sourcing analyst. Use Draup for Sales for every fact.

INPUTS (edit these)
- Industry: [e.g. Enterprise Software]
- Region: [HQ country in full, e.g. United Kingdom]
- Size and growth: [revenue range, employee range and minimum growth, e.g. revenue $100M–$2B, 500–10,000 employees, growth above 5%]
- Thesis (optional): [one line, e.g. buy-and-build in vertical software; default: none]

STEPS
1. Resolve the industry and region to Draup's names and turn [Size and growth] into ranges (revenue in USD millions, employees). Show them.
2. Count: list companies with primary industry [Industry], HQ in [Region] and those ranges. Say plainly that companies with no revenue or workforce figure in Draup, which includes most private companies, are left out by the ranges.
3. Rank: pull the full rows for the same filters sorted by revenue growth, top 10. Set aside, with a count per reason: financials more than 2 years old, growth below my minimum, subsidiaries, and companies whose description doesn't fit the industry. Keep the top 5.
4. For each of the 5, read from its row: 3-year revenue and latest growth, EBITDA and net margin, workforce growth, hiring and attrition rates (Draup estimates), outsourced headcount with engagements and top providers, product count with lead products, closest competitors.
5. Hiring trend: pull the 12-month monthly postings for each of the 5; compare the last 3 months with the average.
6. Leadership stability and events: pull news for the 5 in one pull, last 90 days: leadership changes, acquisitions and disposals, layoffs. If one company fills over half the results, pull the others separately.
7. For the #1 company, pull the top 3 executives company-wide. If any of the 5 is private, pull its funding.

OUTPUT
- Bottom line: 2 sentences — the count that met every criterion and what stands out for [Thesis].
- Recommended next step: the company to look at first, the first diligence question and why now (one dated fact from the last 90 days); name the CEO or CFO with full title where Draup has one, otherwise say so.
- One line: "Outside-in screen from Draup data to prioritise diligence. Not investment advice."
- "Shortlist" (5 rows): Company | Revenue ($M, FY) and growth | EBITDA margin | Hiring trend (last 3 months vs average) | Flag.
- "Outside-in diligence signals" (5 rows): Company | Outsourcing footprint | Technology | Leadership stability | Events (90 days).
- Screen line: "N matched the ranges; X set aside (by reason); companies with no revenue or workforce figure were never in the count."
- Detail: 3-year revenue, margins, providers and lead products for the 5; the set-aside list; news sources.
- Gaps: what Draup didn't have, which paid diligence would need to fill.

RULES
- Not investment advice. Give no valuation, price view or recommendation to buy, sell or hold.
- Growth is the last reported fiscal year. If news reports a later period that points the other way, show both and say the table may lag.
- Flag "check industry" when a description doesn't fit and "check HQ" when the business mainly operates elsewhere.
- Leaders of UK and European companies are often restricted in Draup, so the top profiles may be regional subsidiary officers; flag them.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Date every fact. If Draup has no data, write "Not in Draup"; never fill gaps from memory. If a name returns nothing, retry once with Draup's spelling and say which worked.
- Quarter and year labels follow the company's fiscal calendar and can run ahead of the calendar year; say so when they do.
- If sources conflict on a name or number, say so and don't repeat either as fact; treat single-source figures as unverified.
- Counts apply every filter I set.
- Money: annual, millions of reporting currency. IT and R&D spend are modelled and move with revenue, so their growth isn't a signal.
- People: full profile title, not the seniority label; flag subsidiary or branch staff. Mark any senior profile whose tenure or past employers don't fit the company "verify" and keep it out of the next step. Professional information only. Never show or use the demographic fields (gender, ethnicity, age), emails, phones or social links some profiles carry. End any list of people with one line: profiles found in the function, pages read, and how many were dropped and why.
- Phone-first: Bottom line and Recommended next step first; at most 2 tables up front (5 columns, 10 rows); reference tables go under "Detail". Keep to about 500 words including tables, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Screen [Industry] companies headquartered in [Region] for [Size and growth] using Draup. Give the count, the top 5 by revenue growth, and for each: 3-year revenue, margin, outsourcing footprint, technology, leadership changes and hiring trend. Flag stale financials. Not investment advice.
```

### Follow-ups

- Run “Account dossier” on the #1 company.
- Widen the screen: drop the growth minimum and show what changes.
- For the top 5, who are the closest competitors and are any of them also in the screen?
- Which of the 5 rely most on outside service providers, and for what work?
- Re-run the same screen for [another country].

### Tips

- Size ranges remove companies with no revenue or workforce figure, which is most private companies. For private targets, screen without the ranges and ask for funding data instead.
- Draup's industry tags are broad: a trading platform or a property portal can sit under software. Read the Flag column before you count a company in.
- Treat every figure as a pointer for diligence. Draup's financial table can run a year behind, and the prompt shows you where news disagrees with it.
