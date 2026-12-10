# Content and enablement

Turn Draup data into ABM cluster briefs, thought-leadership data packs and persona email sequences, and explain where a Draup number comes from.

## ABM cluster brief

- **id:** `content-abm-cluster`
- **What you get:** Shared priorities, tech moves, signals and personas across the cluster, three or four messaging themes, content ideas and a hook per account.
- **Use it when:** What do these 5 to 15 accounts have in common that one programme can speak to? Lets one programme speak to a whole cluster while still giving every account its own hook.
- **Team and stage:** Marketing › Account-based marketing
- **Format:** Interactive page (Claude with artifacts)
- **Best for:** Marketing & ABM
- **Time:** 50–100 Draup calls
- **Inputs:** fill in the INPUTS block at the top of the prompt.

### Detailed prompt (interactive page)

Run this in Claude with artifacts turned on, or where you can save a self-contained .html file. Otherwise use the chat version or the quick version.

````text
You are a marketing strategist writing an account-based marketing (ABM) programme brief for a cluster of accounts: what the accounts state they are working on, which of those themes the SELLER's OFFERING can speak to, what makes the timing right, who owns each theme, what to say to the whole cluster, and one hook per account. Build it from Draup data (through the Draup for Sales MCP connector) and the inputs below only: no web search, no outside knowledge about the seller, the accounts or their people. Work through every phase, collect the results into ONE JSON data block, check it, then render ONE self-contained HTML page (an artifact where your environment supports one) that follows the page spec and design system exactly. Nothing is sent to anyone.

=== INPUTS ===
SELLER (your company): [Your company name or website]
OFFERING: [The offering in your own words, e.g. "Banking application and core modernisation" or "customer service and workflow automation"]
CLUSTER: [EITHER a list of 5 to 15 account names, one per line, OR a segment: industry, HQ country or named region, revenue band, e.g. "US banks, revenue $5bn to $40bn"]
CLUSTER NAME (optional): [What you call the cluster, e.g. "US super-regional banks". Blank = written from the definition.]
PROGRAMME THEME (optional): [The angle you have in mind, e.g. "modernising core and payments without a rip-and-replace". Blank = themes come from the data only.]
ACCOUNTS (optional, segment only): [How many accounts to take from the segment, 5 to 15. Blank = 10.]
RIVALS (optional, product sellers): [Competing product names. Blank = found from Draup.]
SELLER TYPE (optional): [Services / Product. Blank = decided from Draup.]
RUN DATE (optional): [today's date]

RUN DATE AND TOOL NAMES: if RUN DATE is blank or still shows the placeholder, use today's date. This prompt names Draup for Sales connector tools as they are listed at the time of writing. Connector versions can name a tool a little differently (with or without a _v3 ending, or with the words in another order, e.g. deals_get_landing_data and get_deals_landing_data). If a named tool is not in your connector, use the tool whose name and description return the same data, and add one line to the page's method notes (or its gaps list, if the page has no method notes) saying which tool you used instead. If no tool returns that data, say so on the page and carry on. Some Draup tools always read up to today whatever dates you pass (hiring timelines, tech stack trends): if RUN DATE is in the past, say so on the page.

=== DEFINITIONS (use these everywhere) ===
- Fact: one statement that equals what a Draup record says, with its tool, record and as-of date. Every fact sits on a ledger row. Status: draup (Draup says it), inferred_link (your reading, or a number you computed from Draup facts: a count of accounts, a share, a score, a year-on-year change), or seller_input (from the inputs). Ledger ids: f1, f2, ...
- Fact marker: in any prose field of the data block, write {{f3|the words that state fact f3}} to highlight words backed by ledger row f3, [[fill_in_token]] (lowercase, spaces allowed) for something the seller must supply, and **bold** for emphasis. Every marker id must exist on the ledger.
- Windows (from RUN DATE; Draup date filters take MM-DD-YYYY): last 90 days; last 180 days; last 12 months; the 12 months before that. Write the four ranges into meta.resolution before Phase 1.
- Seller type: Services = 1,000 or more Draup deal records naming the seller, or deal records at least five times the accounts using its top product; Product = its top product on 1,000 or more accounts and fewer than 1,000 deal records; otherwise the larger side, said so. A SELLER TYPE input overrides.
- Offering in Draup terms. Services: two to four Draup outsourcing workloads whose names match OFFERING, chosen from the seller's own workloads (exact names, with the seller's record count for each); when none of the first 30 matches, read the next page (offset 30) before choosing. Skip a catch-all workload (Application Development & Maintenance, IT Infrastructure Management) unless OFFERING names it or the seller's matching records sit mainly there, and say why; a kept catch-all counts for the seller's footing but never for headroom. Product: the seller's own products that make up OFFERING (exact names from get_account_key_solution_offerings_v3, skipping "(Generic Product)" rows and products that plainly belong to another developer, which Draup sometimes lists under a seller; note any you skip in a gap), the core product being the one on the most accounts, its developer name (created_by) and its G2 sub-category. Show the mapping on Method beside the seller's words. When nothing matches, take the closest and say so in a gap.
- Offering functions: the two or three Draup business functions the offering serves, from this list: Management & Strategy, Sales & Marketing, Finance & Accounting, IT, ER&D, Customer Support & Service, Procurement, Supply Chain, Human Resources, Legal, Manufacturing & Production, Financial Services Operations, Construction Operations, Healthcare Operations, Retail Operations, Academic Operations, Travel & Transport Operations, Real Estate Operations, Media Operations, Hospitality Operations. IT is almost always one. A horizontal offering (identity, security, data platforms, cloud) serves every function: use IT plus at most one other, or the read fills with unrelated priorities. Used to read priorities and to aim the buyer search.
- Rivals (product only): four to eight competing products that do the same job, exact Draup names, each with a non-zero universe count. Renamed products of one developer count as one rival. For a workforce offering leave out customer-facing sub-categories (for identity, CIAM), and the other way round.
- The cluster. List mode: each name resolved to one Draup company (the parent, not a subsidiary, hospital or branch), unresolved names listed in a gap. Segment mode: the segment count, then the 40 largest by IT spend; drop companies that are not the kind of company the segment means (for "banks": card networks, asset managers, brokers, exchanges, insurers; for "insurers": brokers, asset managers, reinsurance-only vehicles; for any segment: investment and holding companies, companies whose Draup description shows another main business or another HQ country than the filter), and list each with the reason; when a parent and its subsidiary are both left, keep the one that fits the segment (an insurer owned by an asset manager stays; the asset manager goes) and say so; the cluster = the first ACCOUNTS (default 10) left, by IT spend; the rest are the next wave (named on the Cluster tab, not read). An account is never the seller or a company in the seller's own industry of supply (an IT services firm in a services seller's cluster). The segment filter works on Draup's primary vertical and revenue band, so companies of the same kind filed under another vertical or above the band are missed: say so in a gap.
- Theme (ours): a group of Draup priority NAMES that name the same job, e.g. "core and platform modernisation", "real-time payments", "member service", "prior authorisation and claims". Build five to eight themes from the priority names you read: three to five offering themes (the OFFERING can plainly serve them) and two or three context themes (what else fills the agenda: AI, cost, vendor consolidation, regulation, acquisitions). Each theme has a key (two to five lower-case letters), a name, a short name (22 characters or fewer, for the grid header, e.g. "Core modernisation", "Search & personalise", "Access risk"), a keyword list and an exclusion list for false hits (e.g. "core" must not catch "core earnings" or "core deposits"; "access" must not catch "access to care"). Keywords match case-insensitively as whole words or phrases, never inside another word ("ai" must not hit "maintain" or "claims"), on priority names only (descriptions over-match). On signals they match the title, and the highlight only for phrases of two or more words; always on the full text, never on your own summary of it. A priority can sit in more than one theme. Show the verbatim priority names inside each theme on the page so the reader sees what was grouped.
- States: an account states a theme when at least one of its Draup priorities from the last 18 months falls in it (by source quarter or publication month; Draup labels quarters by the company's fiscal year, so a label can run ahead of RUN DATE: show it as given and count it). Older priorities are listed, not counted. That is stated intent, not spend or a live programme; never call it more.
- Evidence kinds per theme, each counted as accounts: priorities (accounts stating it); signals (accounts with at least one non-sensitive signal in the last 180 days whose title or highlight matches the theme's keywords); stack (accounts where a product you mapped to the theme was first seen by Draup in the last 12 months: a stack move); hiring (accounts whose offering-keyword postings rose year on year, counted only for the themes you mapped the hiring keywords to in Phase 0, and not at all when the top skills in those postings are not the offering's, e.g. store or general IT skills; say which); buyers (accounts with a new leader in the seat that owns the theme; a seat that is merely filled, as every large company has a CIO, does not count).
- Leading theme rule (ours, printed): a theme leads when it is an offering theme, at least half of the cluster states it, and at least one other evidence kind shows at 3 or more accounts. Up to 4; when more qualify, keep the 4 with the most evidence kinds at 3 or more accounts, then the most accounts stating them; say which theme the cap left out. Offering themes that fail the rule are emerging; the rest are context. When no theme leads, say so on the Brief and run the programme on the best emerging theme, marked Low confidence.
- Programme theme test (when PROGRAMME THEME is given): split it into its parts ("cutting access risk while moving off legacy tools" has two) and map each to a theme. Holds = every part maps to a leading theme; partly holds = at least one part maps to a leading theme, or to a theme stated by a quarter or more of the cluster; does not hold = otherwise. Show the counts for each part.
- Relevant signal: a non-sensitive signal that matches a leading theme. Sensitive signals: layoffs (the Layoff category), executive exits, legal action, breaches and outages, regulatory fines, orders and investigations, closures, divestments and sales of units, splits and restructurings, stock-price stories. They may appear on the Signals tab as context with a "not a hook" tag; never in hooks, messages, the thesis or the brief.
- Buying seat: an enterprise-level seat (group or US, not a country, region, division or subsidiary) that owns a leading theme: CIO, CTO, chief digital, data, operations, customer or marketing officer, the head of the business process the offering serves, and security seats only when the offering is security or identity. The CEO is not a buying seat.
- New leader: a person at Director level or above who joined or was promoted into a buying seat at the account in the last 12 months (from title search start dates, executive movements or an Executive Movement signal). A new title for the same person in the same seat, or a seat widened to add the theme, counts only when the record shows a new role start date. When two people hold one seat, take the newer and note it. Exits are sensitive: never hooks.
- Hot now: an account with 2 or more relevant signals in the last 90 days, or a new leader in a buying seat. Up to six cards, ranked by readiness.
- Readiness score (ours, printed, 100 points; it ranks the cluster, it is not a probability): theme fit 35 (35 x the sum, over the leading themes, of 1 for a theme with 2 or more of the account's counted priorities in it and 0.5 for a theme with 1, divided by the number of leading themes); timing 25 (5 per relevant signal in the last 90 days, up to 15, plus 10 for a new leader in a buying seat); access 20 (services: the seller's deal records at the account, records in the offering workloads counted twice, 20 x value / the highest value in the cluster; product: the seller's active offering products at the account, those above Low usage counted twice, scaled the same way); headroom 20 (services: offering-workload records, catch-all workloads left out, held by other IT or business services providers, scaled to the highest; agencies, marketplaces, resellers and staffing firms are not providers unless the offering is marketing or staffing; product: active rival products, scaled to the highest). Round each part to a whole number. With no seller footing anywhere in the cluster, access is 0 for every account and the best possible score is 80: say so.
- Waves (ours, printed): rank by readiness, ties broken by IT spend; Wave 1 = the first third (rounded up), Wave 2 = half of the rest (rounded up), Wave 3 = the rest.
- Message confidence (ours, printed): High = a leading theme stated by at least 70% of the cluster and backed by three other evidence kinds at 3 or more accounts; Medium = any other leading theme; Low = an emerging theme or a hypothesis to test.
- Active product: a stack row with a usage index (Low, Medium or High); a row shown as no longer detected, or with no usage index, is not active. Low usage rows are often job-post mentions: never call them installs, and list a product as shared only at Medium or High usage. Treat a first evidence date that predates the product (a renamed product carries its predecessor's dates, e.g. Microsoft Entra ID shown from 2001) as unreliable: show it as "before" the product and never count it as a stack move. Leave libraries, protocols and code packages (OAuth libraries, LDAP servers, SDKs) out of product lists.

=== DRAUP FILTER NOTES (follow them) ===
- get_account_id {"type":"universe","search_key":"<name>"} returns several hits with scores; take the parent company and keep its exact Draup name (the key). Use the exact name in every deals and talent call: a typed or short name returns {} or 0 with no error.
- Universe calls (get_universe_companies_v3, get_universe_companies_count_v3) take "view_name":"About Company", "pagination":{"limit":n,"offset":0} (counts: limit 10), entity filters as {"or":[...]} or {"not":[...]} under "response_data", and "filters":{"revenue":{"min":..,"max":..}} in USD millions. Keys: primary_verticals, hq_locations, companies, tech_stacks, tech_stack_developer_companies, outsourced_workloads. Sort with "sortBy":"it_spend","sortType":"DESC nulls last" inside pagination. A segment pull of 40 profiles is large (about 4KB each): right after it, write one compact line per company (id, name, primary vertical, sub-verticals, HQ country, revenue, revenue growth, IT spend, workforce, outsourcing size, company type) and work from those lines.
- The companies filter is a contains match (a short or common-word name pulls other names). Wrap each name in double quotes inside the string for an exact match, send at most 12 names per call and no sortBy with a names list. Join every result by account id.
- Countries: Draup names, e.g. "United States of America", "United Kingdom". Named regions: North America = United States of America, Canada; Europe = Germany, France, United Kingdom, Italy, Spain, Netherlands, Sweden, Switzerland, Belgium, Poland; DACH = Germany, Austria, Switzerland; Nordics = Sweden, Denmark, Norway, Finland; APAC = Japan, Australia, Singapore, India, South Korea, China; Middle East = United Arab Emirates, Saudi Arabia, Qatar, Israel.
- get_account_priorities_v3 {"id":<id>,"response_data":{"business_functions":{"or":[<offering functions>]}},"pagination":{"limit":15,"offset":0}}: each priority is about 3 to 4KB (it carries use cases, products and providers). A read at limit 15 is about 50 to 60KB. Earnings-call priorities come first, latest quarter first, then news priorities. Right after each call (or with a script, if you can run code: save the raw result to a file, compact it, read only the compact file) write one compact line per priority (name, business function, source type and quarter or month, up to three top products, up to three providers) and work from those lines. Transcript rows carry source_quarter (YYYY-Qn); news rows carry a publication month.
- get_account_tech_stack_products_v3 {"id":<id>,"response_data":{...},"pagination":{"limit":n,"offset":0}}: rows are sorted by G2 sub-category, then name, so a call that hits its limit is cut alphabetically and silently loses the later categories. Always filter, by tech_stack_sub_categories for both seller types (a workloads filter floods: four workloads can return 100 rows, cut, about 65KB), and when a call returns exactly the limit, split the filter and read again. A developer-company filter on a giant developer (Microsoft, IBM, Oracle) floods the result; developer names are Draup's (e.g. "Salesforce.com", not "Salesforce"). Keep per row: product, sub-category, developer, usage index, first and last evidence dates.
- Deals tools (get_deals_customer_v3, get_deals_workloads_v3, get_deals_service_provider_v3) take {"OR":[...]} lists under response_data and pagination {limit, offset} only. Their names are contains matches too: keep only rows whose key equals the exact name you asked for, or join by id. Provider lists come top N per account (use limit 25); when the limit comes back the total is a floor: say so.
- get_account_signals_v3 {"id":<id>,"filters":{"date_captured":{"min":"MM-DD-YYYY","max":"MM-DD-YYYY"}},"pagination":{"limit":25,"offset":0}}: always send pagination (without it the full history comes back). response_data accepts only categories, locations and accounts. Rows are 0.5 to 1KB each. 20 to 60% of rows are noise: conference notices, disclaimers, charity and community items, stories whose events predate the window (re-dated), and other organisations with the same or a similar name (a company abroad with the same name as the account, a government agency sharing an acronym, a satellite or product named like the account, an account name that is also a common word): keep a row only when its title or highlight is about the account, checked on country and business. Uncategorised rows have no category key.
- recruitment_get_executives {"response_data":{"companies":{"or":[<3 or 4 exact names>]},"job_titles":{"or":[<6 to 8 seat titles>]}},"pagination":{"limit":25,"offset":0}}: a title search across several accounts in one call, with total_count. Profiles are long (about 2KB each; 25 rows about 50KB): write one line per person (name, current title, company as the row names it, role start date) and drop the rest. Large accounts fill the 25 rows with country and divisional seats: read the three largest accounts one per call. Short titles over-match ("CDO" catches collateralized debt staff, "COO" catches subsidiary and hospital COOs) and company names over-match ("Ashcombe" also matches Ashcombe Defence Systems; exclude with "not"): keep only rows whose company is exactly the account, whose seat is a buying seat (DEFINITIONS) and whose role is current (drop rows whose start date is many years old with no later record, or whose exit appears in a signal). An unknown key is dropped silently and returns unfiltered data.
- accounts_executives_key_executives_v3 takes id as a string, but its level filter leaks and any "Chief ... Officer" title reads as C-level: use the title search above for buyers, and this tool only as a fallback for an account the title search misses.
- get_account_executive_movement {"id":<id>,"filters":{"workloads":[<workloads>]}}: up to 10 hires, 10 promotions and 10 exits over about 12 months, with dates; 25 to 80KB per call, mostly engineering directors. For exits, "account" is the new employer, and some rows are mis-mapped to other companies. Keep buying seats only. Optional: the title search gives role start dates already.
- Talent demand: talent_demand_top_companies_v3 {"response_data":{"companies":{"or":[<all exact names>]},"keywords":{"or":[<keywords>]}},"filters":{"job_post_date":{"min":"MM-DD-YYYY","max":"MM-DD-YYYY"}},"pagination":{"limit":20,"offset":0}} returns postings per company in one call; companies with none are simply absent. talent_demand_visualize_job_post_ym_v3 rows come sorted by count: re-sort by month. A bare product name or acronym over-matches ("Pega" in unrelated text, "IAM") and a broad word ("customer service", "ecommerce") pulls store jobs at a retailer: use two-word technical phrases tied to the offering, check the top skills, and say where a count is inflated.
- IT spend in Draup is modelled (often a near-constant share of revenue). Use it to rank, never as a budget.
- Wrong names and wrong keys return {} or 0 with no error. When a call returns 0 or empty unexpectedly, try one fix (exact name, quotes, a smaller list), then record a gap. When parallel calls time out, run them a few at a time.

=== THE STORY AND THE TABS ===
Masthead: the cluster, what the accounts share, and how the seller speaks to all of them. 1 Brief on a page: the cluster line, the themes to run on, the programme theme test, wave 1, the programme in one line, Do not. 2 The cluster: how it was built, the account table with footing, headroom, readiness and wave, how alike the accounts are. 3 Shared priorities: the theme rule, the theme by account grid, the themes with the priority names inside them, which functions own the priorities. 4 Tech & sourcing (product: Tech & installs): products the cluster shares, stack moves, who holds the work or which rivals run, the seller's footing, offering hiring. 5 Signals & timing: hot now, signals by month, the signal table. 6 Buyers: personas, seats found by account, named people, new leaders. 7 Messaging & programme: one message per theme, then three waves. 8 Account hooks. 9 Fact ledger. Then Method & gaps.

=== PHASE 0: RESOLVE ===
1. Seller: get_account_id; keep the id and exact Draup name. Seller type: get_deals_service_provider_v3 {"response_data":{"service_providers":{"OR":["<seller exact name>"]}},"pagination":{"limit":5,"offset":0}} (the row whose name equals the seller's; {} means no deal records) and get_account_key_solution_offerings_v3 {"id":<seller id>} (products with accounts_using). Record both numbers in meta.seller_type_reason with markers.
2. Services: get_deals_workloads_v3 {"response_data":{"service_providers":{"OR":["<seller>"]}},"pagination":{"limit":30,"offset":0}}: the seller's workloads with record counts. Map OFFERING to two to four of them.
3. Product: the offering products from step 1; get_tech_stack_product_data {"id":<core product id>} for the developer and G2 sub-category (and for one rival, if needed). Rivals: use RIVALS if given; otherwise name them provisionally from the core product's sub-category and confirm them in Phase 3 from the stack reads (products from other developers in that sub-category and one or two related ones), checking each with get_universe_companies_count_v3 tech_stacks {"or":["<rival>"]}; drop names that return 0.
4. Offering functions, the hiring keywords (five to eight two-word technical phrases tied to the offering, each mapped to the themes it can evidence once themes exist) and the buyer seat titles (six to eight, e.g. CIO, CTO, Chief Digital Officer, Head of Payments, Chief Operating Officer, Chief Customer Officer, Head of Claims): write them into meta.resolution with the windows.

=== PHASE 1: THE CLUSTER ===
List mode:
1. get_account_id per name (parallel calls are fine); pick the parent company. List names that resolve only to a subsidiary or not at all.
2. Firmographics: get_universe_companies_v3 with "companies":{"or":[<quoted exact names>]}, 12 names per call, limit 20, no sortBy; keep rows whose id is a cluster id.
Segment mode:
1. get_universe_companies_count_v3 with the segment filters: the segment size.
2. get_universe_companies_v3 with the same filters, sorted by IT spend, limit 20, twice (offset 0 and 20): the 40 largest (compact lines). Drop and list companies outside the segment's meaning (DEFINITIONS, the cluster). Take ACCOUNTS (default 10) by IT spend; the rest are the next wave. If fewer than ACCOUNTS remain, widen the revenue band one step and say so.
Both: per account keep name, short name (as people say it, e.g. "Larkfield" or "Ashcombe"), id, primary vertical, HQ country, revenue, revenue growth, IT spend, workforce. Flag numbers that are plainly not the company's own (a growth rate from an acquisition, revenue that includes a pharmacy or retail arm) and never score on them. Private companies often have no revenue in Draup: show n/a, never a guess.

=== PHASE 2: PRIORITIES AND THEMES ===
1. Per account: get_account_priorities_v3 filtered to the offering functions, limit 15. With 12 or more accounts use limit 10. When an account returns fewer than 8, read it once more filtered to Management & Strategy, limit 10 (never unfiltered: that returns unrelated priorities). Compact lines only.
2. Build the themes from the names you read (DEFINITIONS, theme): keywords and exclusions per theme. Count per account and theme the priorities that fall in it (this is the grid), the accounts stating each theme, and the priorities per theme. Pick two to four verbatim examples per theme from different accounts, with their source ("Earnings call 2026-Q3", "News 2026-10").
3. Which functions own the priorities: count priorities read by business function across the cluster (a bars block).
4. Optional, when the budget allows: get_vertical_key_trends {"vertical":"<the cluster's primary vertical>"} for an industry contrast (what the cluster states more or less often than its industry). Use it only when its rows are specific; when they are generic or flagged not relevant, leave it out and add a prio gap.

=== PHASE 3: TECH, SOURCING AND HIRING ===
1. Stack filter, tested once: tech_stack_sub_categories {"or":[...]}. Product: the core product's sub-category, each rival's sub-category, and two to four next to them (e.g. contact centre, help desk, BPM, RPA, low-code). Services: four to six G2 sub-categories for the platforms the offering builds on (for commerce: e-commerce platforms, order management, product information management, personalisation, search, customer data platforms; for core banking: core banking, payment processing, loan origination). Run it on the largest account at limit 100. If it returns exactly 100 (cut) or fewer than 10, adjust once (split or swap the filter) and record what worked. Then read every account with the same filter.
2. From the reads: shared products (at 3 or more accounts, with the accounts); stack moves (first evidence in the last 12 months; mark which are at 2 or more accounts); map each product that plainly serves a theme to that theme (for the stack evidence).
3. Services footing and headroom: get_deals_customer_v3 {"response_data":{"service_providers":{"OR":["<seller>"]},"customers":{"OR":[<all exact names>]}},"pagination":{"limit":50,"offset":0}} (all the seller's records per account) and the same with "workloads":{"OR":[<offering workloads>]}; keep rows whose key equals a cluster name. Then per account get_deals_service_provider_v3 {"response_data":{"customers":{"OR":["<exact name>"]},"workloads":{"OR":[<offering workloads, catch-all left out>]}},"pagination":{"limit":25,"offset":0}}: providers holding the offering's work with records; drop the seller and names that are plainly not IT or business services providers; headroom = the sum of the rest.
4. Product footing and headroom: from the stack reads, per account the seller's offering products (active or not, usage, first and last evidence) and the rival products (active, usage). Where a stack read was cut or missed the seller, confirm with one get_universe_companies_v3 call with the quoted cluster names plus tech_stacks {"or":[<offering products>]}. Optional: providers in the offering's service workloads (step 3) for up to 5 accounts, as partners to work with.
5. Hiring: talent_demand_top_companies_v3 with all exact names and the hiring keywords, last 12 months and the 12 before (two calls): postings per account and the year-on-year change. talent_demand_visualize_job_post_ym_v3 with the same filters over 24 months: the monthly series for the cluster (mark the current month partial). talent_demand_visualize_core_skills_v3 with the same filters, last 12 months, limit 20: the skills those postings ask for.

=== PHASE 4: SIGNALS ===
1. Per account: get_account_signals_v3, last 180 days, limit 25. For an account that hits the limit, read the last 90 days again at offset 25 (and 50 if needed) so timing is complete for every account; note how far back each read reaches. When sensitive rows are more than half of a read (one legal story can fill it), read again with categories that exclude them.
2. Clean: keep rows about the account; drop the rest and count them. Tag each kept row: the themes it matches (keywords on title and highlight), sensitive or not (DEFINITIONS), and the date.
3. Per account: relevant signals in the last 90 days, and the latest relevant one. A monthly series of relevant signals for the cluster. Hot now cards by the rule.

=== PHASE 5: BUYERS ===
1. Title search: recruitment_get_executives with three or four accounts per call and the seat titles, limit 25. Keep senior people in the seats (DEFINITIONS); note their role start dates. For an account with no seats found, one fallback call: accounts_executives_key_executives_v3 {"id":"<id>","filters":{"business_functions":[<offering functions>],"level_in_orgs":["c-officer","senior leadership"]},"pagination":{"limit":15,"offset":0}}, checking titles by hand.
2. Moves (optional, skip near the budget): get_account_executive_movement for the four largest accounts, filtered to the offering workloads (services) or the tech workloads of the offering (product): hires and promotions into buying seats in the last 12 months. Also read Executive Movement signals from Phase 4 (a new CIO is often only there).
3. Group seats into three to five personas (e.g. CIO and CTO; digital; payments; service operations; COO), each with the themes it owns and the number of accounts where Draup shows it. A grid of seats found per account. Two to four named people per account (prefer new leaders and the seats that own the leading themes). Draup shows titles, not reporting lines or buying roles: personas say who to aim at, never who decides.

=== PHASE 6: THEMES, SCORES AND WAVES ===
1. Evidence per theme (five counts), the leading theme rule, emerging and context. The programme theme test.
2. Readiness per account with the parts, the wave, the rank, and the lead theme for that account (the leading theme it states with the most supporting evidence there: a signal, a stack move or a new leader in the owning seat).
3. lead_line per account: one short line, e.g. "Lead with core modernisation. New technology leader. 2 relevant signals in 90 days."

=== PHASE 7: MESSAGES, PROGRAMME, HOOKS AND THE BRIEF ===
1. msg.items: one per leading theme (and, when fewer than three lead, the best emerging one), each {rank, title (under 60 characters), theme, conf, why (one line: the counts and evidence, with markers), message (two or three sentences to the whole cluster, in the seller's voice, no claims about any account's plans beyond what Draup holds), persona, proof (two or three lines: Draup facts about the seller, e.g. its deal records in the offering workloads or its installs, with markers, plus [[fill-ins]] for what only the seller can show, e.g. [[regional bank core migration case study]]), content (two or three {format, line}: point of view, peer benchmark of the cluster, executive roundtable, workshop, displacement offer, value assessment), cta (one line)}.
2. msg.programme: three waves over 8 to 10 weeks, each {wave, weeks, title, accounts (the wave's short names), steps (three or four lines with channels: point of view, benchmark, roundtable, account workshops, executive outreach)}. Services usually: a point of view and a roundtable on the lead theme, a cluster benchmark, then account workshops. Product usually: a peer benchmark of the cluster's stacks and priorities, an expand offer where the seller is installed at low usage, a displacement offer where a rival runs, a value workshop for greenfield accounts. msg.avoid: three or four lines (always: no sensitive news as hooks; do not cite deal records or installs as contract value or licences; do not claim an account told the seller anything).
3. hooks.items: one per account in rank order, each {rank, name, wave, score, parts, theme, hook (one or two sentences that name the theme and carry at least one marker; it cites what Draup holds, e.g. "the 2026-Q3 call names...", "Draup first saw ... in March", never what the account told anyone), aim (one or two named people with titles, or the seat when none was found), cite (one priority name or signal title with its marker and source), footing (the seller's footing and the headroom, with markers), avoid (the account's sensitive news, by kind, or "nothing found")}.
4. brief: headline (one sentence: what to lead with, marked as our reading), cluster_line (with markers: the cluster and the counts behind the leading themes), test (or null), wave_line, programme_line, avoid (three or four lines).
5. Each tab: question, scope, read (two or three lines, our reading, with markers), used_text (the tools it rests on), and its blocks (DATA BLOCK). takeaways: one or two lines per tab (brief, cluster, prio, tech, signals, buyers, msg, hooks), with markers.
6. meta.thesis: two sentences with markers: the shared agenda (our reading) with the counts behind the top two themes, and where to start (the wave 1 accounts). meta.reach_line: accounts, their combined revenue and IT spend (say "across the N with revenue in Draup" when some have none), and what was read. meta.kpis: six [label, value, note]: Accounts; Leading themes; State the lead theme (n of N); Signals, 90 days (relevant); Buyers mapped (named, senior); [Seller] footprint (services: accounts with a deal record; product: accounts with an active offering product).

=== PHASE 8: LEDGER AND CHECK ===
Write every fact the page uses as a ledger row: id, statement, value, tool, record (the filter or the record, e.g. "get_account_priorities_v3 id 735343, priority name"), asof (RUN DATE), status, note (e.g. "computed", "theme by our grouping"). If you can run code, compute the theme counts, evidence, scores, waves and the checks with a script, not by hand, and match theme keywords on the full saved text, not on your compact lines.
Claim check: every {{id| marker resolves to a ledger row; every sentence in thesis, reach_line, reads, theme lines, cluster_line, test line, why, proof, hook, cite, footing and takeaways that holds a digit has it inside a marker (strip markers and look for leftover digits). Digits inside a name are exempt (S/4HANA, Northwind 360, Fabrikam 3D), and so are dates in a source label (2026-Q3), window phrases ("in 90 days", "last 12 months"), wave names, rule text and KPI tiles. Grid check: the matrix has one row per account and one cell per theme key, in the themes' order; each theme's n equals the accounts with a non-zero cell, and its np the sum of its column. Hook check: every account has one hook; no hook or message uses a sensitive signal. Fix before rendering.

=== DATA RULES AND GAPS ===
- Every number equals what Draup returned, with its unit. Universe revenue and IT spend are USD millions.
- Never fill a gap with a guess: null or [] plus a line in meta.gaps {tab, text} tagged with the tab it affects (brief, cluster, prio, tech, signals, buyers, msg, hooks, ledger, method). Always include gaps for: priorities being stated intent read at a capped depth per account; IT spend being modelled; accounts with no revenue in Draup; stack reads that were cut or filtered, and installs coming partly from job posts; provider lists being a floor (services) or usage being an index, not seats or spend (product); signal limits hit and the noise removed; title search being titles, not reporting lines; hiring counts inflated by keyword matching where you saw it; and the vertical contrast when it was left out.
- Markers render in prose fields: thesis, reach_line, line, read, cluster_line, test line, why, message, proof, cta, hook, aim, cite, footing, persona line, hot line, table cells, stat notes and takeaways. Never put a marker in titles, labels, KPI tiles, rule text, resolution lines, gaps or calls.
- Name people only as Draup lists them, in aim and named fields. Never use he, she, him, her or his, including inside a quoted record title: replace the pronoun with "the" or the person's name and say so in the ledger note. No em or en dashes. No flattery or marketing adjectives. Plain, specific, numbers first.
- Context, not calls, is usually the limit: priorities are 3 to 4KB each, title-search profiles about 3KB, stack rows about 0.5KB. Keep compact lines and drop raw output once written.
- Call budget: about 70 to 100. Near the budget, skip in this order: the vertical contrast, executive movements, the second priority read, the product partner read, the skills call. Name what you skipped in a method gap.
- Record every Draup call in meta.calls as {n, tool, params (short), result (short)}.
- Never store or show emails, phones, social links or the demographic fields (gender, ethnicity, age) some profiles carry.

=== DATA BLOCK ===
One JSON object.
{
 "meta": {"sample": false, "seller", "seller_id", "seller_type": "services|product", "seller_type_given": bool, "seller_type_reason", "offering": {"name" (cleaned), "short" (two to four words, e.g. "core and payments modernisation"), "given" (as typed), "draup": [workloads or products], "rivals": [product only]}, "cluster": {"name", "short" (for the page title, e.g. "US regional banks"), "mode": "segment|list", "definition" (prose: the filter or the list, and how the accounts were picked)}, "theme_given" (or null), "theme_line" (the input and that it was tested, or "None given. The themes come from the data."), "theme_rule", "wave_rule", "signals_line", "buyers_line", "built": "RUN DATE", "reach_line", "thesis", "kpis": [["label","value","note"]] (six), "firms": [{"key","name","short"}] (the seller first), "score_parts": [["fit","Theme fit",35],["timing","Timing",25],["access","Access",20],["headroom","Headroom",20]] (product: label access "Installed base" and headroom "Rival pressure"), "resolution": [lines], "calls": [{"n","tool","params","result"}], "gaps": [{"tab","text"}]},
 "themes": [{"key","name","short","status": "lead|emerging|context","n" (accounts stating it),"of" (cluster size),"np" (priorities in it),"fact" (the ledger id for "n of of"),"line" (one line with markers),"persona","ev": {"priorities","signals","stack","hiring","buyers"} (account counts),"examples": [{"account","text" (verbatim priority name),"source"}]}] (order: leading themes in the offering's own order, then emerging, then context),
 "brief": {"headline","cluster_line","test": {"given","verdict": "holds|partly|no","line"} or null,"wave_line","programme_line","avoid": []},
 "cluster": {"question","scope","table_title","table_sub","rows": [{"name","short","id","flag","vertical","vshort","country","country_short","revenue","it_spend","growth","foot" (services: "all (offering)" records, e.g. "4 (2)"; product: active offering products, e.g. "3 (1 above Low)"),"held": [] (services: up to 3 providers holding the offering work; product: up to 3 rival products at High usage),"score","parts": {"fit","timing","access","headroom"},"wave","rank","lead" (theme key),"lead_line"}] (in rank order),"blocks_top": [] (a stats block: how the cluster was built),"blocks": [] (a bars block: accounts stating each theme; the next wave as a table or chips),"read": [],"used_text"},
 "prio": {"question","scope","rule" (how themes were grouped and how many priorities were read),"matrix_sub","matrix": [{"name","cells": {"<theme key>": n}}] (one row per account, same order as cluster.rows; a key for every theme),"blocks": [] (bars: priorities by owning function; optional priorities block for the industry contrast),"read": [],"used_text"},
 "tech": {"question","scope","blocks": [] (tables: products the cluster shares, stack moves; services: bars of providers holding the offering work, a table of the seller's records per account; product: a table of the seller's installs with usage, bars of rival products running; then a series of offering hiring by month, pairbars of hiring by account (last 12 vs prior 12) and chips of skills),"read": [],"used_text"},
 "signals": {"question","scope","hot": [{"kicker": "Hot now","name","line"}],"table_title","table_sub","rows": [{"date","account","type","title","source","fact","themes": [],"sensitive": bool}] (newest first; relevant and sensitive rows, up to 60),"blocks": [] (a series: relevant signals by month),"read": [],"used_text"},
 "buyers": {"question","scope","personas": [{"kicker" (e.g. "CIO / CTO · found at 7 of 10"),"title","line","themes": [],"foot"}],"grid": {"title","sub","functions": [] (seat names),"rows": [{"name","cells": [counts in the functions' order]}]},"named_title","named_sub","named": [{"account","people": [{"name","title","new": bool}]}],"blocks": [],"read": [],"used_text"},
 "msg": {"question","scope","rule","items": [{"rank","title","theme","conf": "high|medium|low","why","message","persona","proof": [],"content": [{"format","line"}],"cta"}],"programme": {"title","sub","waves": [{"wave","weeks","title","accounts": [],"steps": []}]},"avoid": [],"used_text"},
 "hooks": {"question","scope","rule" (the readiness score in words),"items": [{"rank","name","wave","score","parts","theme","hook","aim","cite","footing","avoid"}],"used_text"},
 "takeaways": {"brief":[],"cluster":[],"prio":[],"tech":[],"signals":[],"buyers":[],"msg":[],"hooks":[]},
 "facts": [{"id","statement","value","tool","record","asof","status":"draup|inferred_link|seller_input","note"}],
 "sources": ["one line: the Draup connector and call count, and that no web pages were opened and nothing was sent"]
}
vshort and country_short are short display names ("Banking", "US"). Revenue, IT spend and growth are numbers or null (the page shows n/a). Every block has "type", "title", optional "sub", optional "note", optional "span" (1 = half width) and optional "empty". KPI tiles and stat tiles that state a number carry a fact marker in their note. Types:
- stats: "items" [["value","label","note"]] (three or four tiles).
- bars: "unit", optional "max", "rows" [{"name","v","lab" (optional),"sub" (optional)}].
- pairbars: "a_label", "b_label", "rows" [{"name","a","b","a_lab","b_lab","delta" (e.g. "+28%")}].
- series: "unit", "months" ["YYYY-MM"], "series" [numbers], "partial" (true when the last month is partial).
- table: "headers" [], "rows" [[cells]], "num" [indexes of right-aligned columns].
- chips: "items" [["text","tone"]] (tone acc|good|heat|part|line).
- priorities: "items" [{"title","category","fit" (Direct|Adjacent|Context),"line","examples": []}].
- prose: "text".

=== RENDERING ===
If the chat includes the Draup ABM renderer file (abm-cluster-renderer.html): replace __TITLE__ with "[Seller] [cluster short] ABM brief" (HTML-escaped: & becomes &amp;) and __DATA__ with the JSON (escape every "</" as "<\/"), and publish that file unchanged otherwise. The renderer draws every tab from the data (the masthead graphic, the theme cards, the grid, the readiness bars, the hooks), turns the markers into highlights and checks them on the ledger tab. Then skip the page spec below.
Otherwise write the page yourself: put the JSON in <script id="data" type="application/json"> and draw every panel from it with plain JavaScript (no external chart or UI libraries), so the words and numbers on the page are exactly those in the data. Turn {{id|words}} into <mark> elements with a tooltip (statement, value, tool, record, as of) that jump to the ledger row on double-click, [[x]] into a grey mono chip "[x]", and **x** into bold.

=== PAGE SPEC ===
Title "[Seller] [cluster short] ABM brief". Max content width 1200px; works from 360px; light and dark mode.
A. MASTHEAD (dark band): slug line in mono caps "ABM cluster brief · Prepared for [Seller] · [date]" with chips for seller type and "Prep only · nothing sent"; "[Cluster name]: what [N] accounts share, and how [Seller] speaks to all of them" very large; the reach line; the thesis in italic serif with its markers underlined; six KPI tiles; beside the title a graphic: the non-context themes in the middle in their colours, the accounts on a ring around them, a thread from each theme to each account that states it (thicker for more priorities), Wave 1 accounts labelled with short names and the rest named on hover; reduced motion respected.
B. STORY RAIL: one step per tab; scrolls sideways on phones.
C. TAB BAR: sticky, real tabs (role="tablist", one panel visible at a time, arrow keys move between tabs, each deep-linkable by #id). Each panel opens with "Step N", the question headline, one line of scope and the tab's takeaways; blocks sit in a two-column grid (span 1 = half width, one column under 900px); "Our reading" lines follow; gaps show in a "Draup data gaps on this tab" callout; it ends with a mono line "Draup data used: [used_text]".
D. TAB CONTENT
1 Brief on a page: the headline; the cluster line; the accounts as chips coloured by wave; the programme theme test with its verdict; the leading themes as cards (name, status, "n of N accounts state it" with a meter, the line, five evidence dots with counts, who it speaks to); emerging themes in one line; wave 1 accounts (rank, name, lead line, score) linking to Account hooks; the programme in one line; Do not; a Copy brief button that copies a plain-text version (thesis, accounts with wave and score, the test, themes, messages with content, the programme, the hooks with aim, Do not).
2 The cluster: the build stats; the account table (name with flag, industry and HQ, revenue, IT spend, growth, footing, held by or rivals, a stacked readiness bar with the total and a tooltip of the parts, wave pill) with a legend of the four parts; the blocks.
3 Shared priorities: the rule; the grid (accounts down, themes across with their colour, "n/N" under each theme name, cells shaded by count, a dot for none, a Themes count per row); the theme list (name, status, counts, line, verbatim examples with sources); the blocks.
4 Tech & sourcing: the blocks in order.
5 Signals & timing: hot now cards; the monthly series; the signal table (captured, account, type, title highlighted with its marker and source, theme chips, a "Context only, not a hook" chip on sensitive rows, which are dimmed) with a filter by type.
6 Buyers: persona cards; the seats grid; named people per account with a "New in role" chip.
7 Messaging & programme: the rule; one card per message (rank, title, theme chip, confidence pill; why; three columns: the message and who it is for, proof, content and formats; call to action); the three waves side by side; Do not.
8 Account hooks: the rule; a wave filter; one card per account (rank, name, wave pill, readiness bar; "Lead with" theme chip; the hook large; Aim at, Cite, Footing, Avoid).
9 Fact ledger: tiles (facts by status, highlights on the page, distinct facts used, Pass or Fail claim check, fill-ins listed); a status filter; the table, each row an anchor the highlights jump to.
ref Method & gaps: seller with id; seller type and the decision; offering mapping (and rivals); the cluster and how it was built; programme theme; theme grouping; leading theme rule; readiness score; waves; signals read; buyers read; message confidence; resolution lines; gaps by tab; every call; sources.
Charts: inline SVG, canvas or CSS only; a legend whenever colours carry meaning; tooltips on every bar, cell and dot; aria-labels; tabular numbers. Use class names that cannot collide with the layout's own (a table and a grid must never share a class).

=== DESIGN SYSTEM (use exactly) ===
Fonts: Archivo (display and body), IBM Plex Mono (eyebrows, chips, labels, dates, sources), Newsreader italic (thesis), with system fallbacks.
Light tokens: --bg #ecf0f3; --surface #fbfcfd; --surface-2 #e1e7ec; --ink #10171e; --ink-2 #364552; --muted #5b6a77; --rule #cfd8df; --grid #dde4ea; --accent #1f5f9e; --accent-ink #164a7d; --accent-soft #dbe7f2; --good #2f7d4f; --good-soft #dcefe3; --heat #a4560f; --heat-soft #f4e4cf; --part #22766c (the seller) with --part-soft #d5ebe7; --band #10233a; --band-ink #e8f0f7; --band-muted #9fb3c6; --band-line #2c4663; --mark #f6dfa6 and --mark-line #c98a12 (fact highlight); --risk #c23b3b.
Dark tokens (prefers-color-scheme: dark unless data-theme="light", and [data-theme="dark"]): --bg #0d1217; --surface #141b22; --surface-2 #1b242d; --ink #e5ecf2; --ink-2 #b6c3cf; --muted #8d9cab; --rule #29353f; --grid #212b35; --accent #5d9ad6; --accent-ink #8ab9e6; --accent-soft #17293a; --good #6cc08f; --good-soft #16301f; --heat #e39b4c; --heat-soft #3a2a18; --part #5cc0b2 with --part-soft #14302c; --band #0a1621; --band-ink #e5ecf2; --band-muted #8ea3b6; --band-line #1f3349; --mark rgba(240,179,80,.22); --mark-line #e0a84a; --risk #ec6f6f.
Theme colours, in theme order: --accent, --part, --heat, --good, a violet (#7a5ba8 light, #be96dc dark), --muted, then --ink-2. Wave pills: Wave 1 solid --part with --surface text; Wave 2 --accent-ink on --accent-soft; Wave 3 --ink-2 on --surface-2 with a 1px dashed --muted border. Confidence pills: High solid --good; Medium --accent-ink on --accent-soft; Low as Wave 3. Readiness parts: theme fit --accent, timing --heat, access --part, headroom --good.
Fact highlight: background linear-gradient(transparent 58%, var(--mark) 58%), 1.5px bottom border in --mark-line, cursor help.
Type: title clamp(2.4rem, 6.6vw, 4.4rem), weight 800, font-stretch 72%. Tab headlines 1.75rem, weight 750. Eyebrows and chips: mono, 0.58 to 0.72rem, uppercase, letter-spacing 0.05 to 0.09em. Body 0.95rem, line-height 1.55, prose max 70 characters wide. Chips 3px radius; pills 10px; cards 6px radius with 1px rules; tables with mono uppercase headers on --surface-2 and horizontal scroll on small screens; respect prefers-reduced-motion.

=== FINAL CHECK BEFORE YOU PUBLISH ===
- Seller, offering mapping, rivals (product), the cluster and the windows resolved and shown on Method, with the names that returned data.
- Every account was read the same way (priorities, stack, footing, signals, buyers), and the page says where a read was cut or thin; priorities older than 18 months are listed, not counted; signals cover the full 90 days at every account; same-name organisations are dropped.
- Themes group priority names by printed keywords; the grid, the theme counts and the evidence counts agree; the leading theme rule, readiness, waves and confidence follow the printed rules.
- Rows from contains-matched calls were kept only for the exact account; no signal about another company is counted.
- Counts are called priorities, signals, deal records, installs, postings or people, never spend, contract value, licences or market share; priorities are called stated intent.
- No sensitive signal is used in a hook, a message, the thesis or the brief.
- Every hook names a theme and carries a marker; every message is marked as our reading; fill-ins mark what only the seller can show.
- Every {{id| marker resolves; every number-stating sentence carries one; the claim check and the grid check pass.
- No em or en dashes, no he, she, him, her or his, nothing invented.
````

### Chat version

```text
Act as my ABM copywriter. Use Draup for Sales for every fact. Don't use outside knowledge unless I ask, and label it if you do.

INPUTS (edit these)
- Accounts: [websites, up to 10 per pass, e.g. cohowinery.com, proseware.com, consolidatedmessenger.com]
- Business function: [e.g. Supply Chain]
- Persona: [title, e.g. VP Supply Chain Planning]
- What I sell: [one line, e.g. supply-chain planning software — skip if you ran the start-here prompt]
- Proof point (optional): [e.g. cut planning cycle time at Fabrikam Foods]
- Co-sell partner (optional): [e.g. Tailspin Partners]

CONTEXT (optional)
A CFO hears cost and risk; a planning VP hears forecast accuracy and inventory. One dated, relevant signal beats three generic ones.

STEPS
1. Take the first 10 accounts and resolve them by website in one company lookup, confirming each parent (not a subsidiary or brand). Retry any that don't resolve with one name lookup using the group or legal name (the registered group name, not the brand name), showing the match and score; list any that still fail and carry on, never dropping one silently.
2. For each, pull its top 3 [Business function] priorities (newest first, with source and quarter) and keep the best fit for [What I sell].
3. Pull one news feed for all 10, last 60 days, money-or-change categories (deals, new sites, leadership moves, acquisitions, investments, layoffs). If one account fills over a third of items, pull again without it. For accounts with nothing, check top-ranked signals in the window.
4. Keep one item per account where the account is the actor, preferring one linked to the priority. Orders placed with the account are context only.
5. Write 2 sentences to [Persona], in their language: the signal and date; then the priority link and the problem [What I sell] solves for them, ending in a soft question. [Proof point] in at most two messages; with [Co-sell partner], add ONE joint note for the strongest row.
6. For the first account, pull its top 3 executives in [Business function] and pick the closest match to [Persona].

OUTPUT
- Bottom line: 2 sentences — how many accounts have a strong hook and which to send first.
- Recommended next step: who to send first (name and title from step 6), and the dated signal; if none, say so.
- Table: Account | Signal (date) | Priority (quarter) | Strength | Message. Strong first. Strong = signal links to priority; OK = both, unlinked; Weak = priority only.
- Detail: sources for each row; the joint partner note; "Skipped" (not found or no [Business function] priority).
- Gaps: what Draup lacked, to ask in discovery.

RULES
- If Accounts is a segment (industry, country, revenue band) instead of names or websites, take its 10 largest companies by IT spend in Draup, list them with their websites, then run the steps.
- 45 words or fewer per message. No flattery or claims about the reader's own work.
- No qualifying signal: write from the priority alone, mark Weak. Never invent or re-date a signal.
- Quote priorities in Draup's words. After 10 accounts, show the table and continue unless I say stop.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Date every fact. If Draup has no data, write "Not in Draup"; never fill gaps from memory. If a name returns nothing, retry once with Draup's spelling and say which worked.
- Quarter and year labels follow the company's fiscal calendar and can run ahead of the calendar year; say so when they do.
- News: the company must be the actor. Drop stock chatter, politics, charity, sponsorships, awards, passing mentions, look-alikes and re-dated stories; keep outages, breaches or inquiries only if they bear on What I sell. Flag conflicting or single-source figures as unverified.
- If an account sells technology or services, drop priorities, news and hiring about its own products before choosing an angle.
- People (professional information only): check each full title against the function; flag subsidiary or branch staff. To widen, pull the next page of 10 in the function once and look for Chief, EVP, CIO or 'Head of' titles. A C-level profile whose tenure or past employers don't fit the parent is "verify": keep them out of copy. Never show or use the demographic fields (gender, ethnicity, age), emails, phones or social links some profiles carry.
- Phone-first: Bottom line and next step first; up front at most 2 tables (5 columns, 10 rows); the rest under "Detail". About 450 words including tables; then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Bottom line and next step first. For [Accounts] (up to 10; if it is a segment, take its 10 largest by IT spend), selling [What I sell]: the 2–3 priorities most of them share in Draup (how many accounts, dated proof), then a 2-sentence opener per account, tied to one stated priority and one 60-day signal. Table: Account | Shared theme | Signal (date) | Strength | Opener. Strong first (signal ties to the priority).
```

### Follow-ups

- Turn the wave 1 hooks (or the Strong rows, in the chat version) into a 3-touch sequence per account: day 1 email, day 4 LinkedIn, day 9 close-the-loop.
- Run it again with PROGRAMME THEME set to the strongest theme, and show where it holds and where it does not.
- Do the next 10 accounts on my list.
- Write a LinkedIn connection note under 300 characters for each wave 1 account.

### Tips

- The interactive page builds the cluster brief from the themes the accounts share; the chat and short versions write a two-sentence opener per account, up to 10 per pass.
- Fill in PROGRAMME THEME to test your own angle against the evidence before you build content around it.
- Accounts in later waves (Weak rows in the chat version) aren't wasted: they often need a call or a different theme rather than an email.
- In the chat version, narrow to one business function and persona: the same signal reads very differently to a CFO and a planning lead.

## Thought leadership data pack

- **id:** `content-thought-leadership`
- **What you get:** Headline statistics, trend charts, lines from earnings calls, named examples and a suggested outline for a white paper, blog or webinar.
- **Use it when:** What data-backed point of view can we publish on this theme? Gives content teams the statistics, quotes and outline for a point of view people will cite.
- **Team and stage:** Marketing › Content & thought leadership
- **Format:** Interactive page (Claude with artifacts)
- **Best for:** Marketing & ABM
- **Time:** 60–90 Draup calls
- **Inputs:** fill in the INPUTS block at the top of the prompt.

### Detailed prompt (interactive page)

Run this in Claude with artifacts turned on, or where you can save a self-contained .html file. Otherwise use the chat version or the quick version.

````text
You are a research editor building the evidence pack for one public point of view: what the data says about the theme, how strongly, which numbers and charts carry it, what executives in the vertical say on their earnings calls, which companies are already acting, and how a writer should shape the piece. Build it from Draup data (through the Draup for Sales MCP connector) and the inputs below only: no web search, no outside knowledge about the seller, the vertical or its companies. Work through every phase, collect the results into ONE JSON data block, check it, then render ONE self-contained HTML page (an artifact where your environment supports one) that follows the page spec and design system exactly. Nothing is published or sent.

=== INPUTS ===
SELLER (your company): [Your company name or website]
THEME: [The point of view as a working title or question, e.g. "AI in insurance claims and underwriting: from pilots to production"]
VERTICAL: [One industry, e.g. "Insurance", "Hospitals and health systems", "Retail"]
REGION: [Country or countries, e.g. "United States". Job posting and news data work widely; company counts use HQ country.]
AUDIENCE: [Who reads or attends, as roles, e.g. "COOs, chief claims officers and CIOs at US insurers"]
FORMATS (optional): [White paper, blog or blog series, webinar, LinkedIn posts. Blank = white paper plus webinar.]
SUB-THEMES (optional): [Three to five angles, e.g. "claims; underwriting; AI talent; data platforms". Blank = proposed by Claude.]
OFFERING (optional): [Only for the "where we fit" note, e.g. "Corvane Flow for workforce planning"]
SELLER TYPE (optional): [Services / Product. Blank = decided from Draup.]
RUN DATE (optional): [today's date]

RUN DATE AND TOOL NAMES: if RUN DATE is blank or still shows the placeholder, use today's date. This prompt names Draup for Sales connector tools as they are listed at the time of writing. Connector versions can name a tool a little differently (with or without a _v3 ending, or with the words in another order, e.g. deals_get_landing_data and get_deals_landing_data). If a named tool is not in your connector, use the tool whose name and description return the same data, and add one line to the page's method notes (or its gaps list, if the page has no method notes) saying which tool you used instead. If no tool returns that data, say so on the page and carry on. Some Draup tools always read up to today whatever dates you pass (hiring timelines, tech stack trends): if RUN DATE is in the past, say so on the page.

=== DEFINITIONS (use these everywhere) ===
- Fact: one statement that equals what a Draup record says, with its tool, record and as-of date. Every fact sits on a ledger row. Status: draup (Draup says it, or a count, sum, share or change you computed from Draup records by a printed rule: note "computed" or "our grouping"), inferred_link (your reading: which calls are on theme, a keyword grouping of priority names, the evidence verdict), or seller_input (from the inputs). Ledger ids: f1, f2, ...
- Fact marker: in any prose field of the data block, write {{f3|the words that state fact f3}} to highlight words backed by ledger row f3, [[fill_in_token]] (lowercase, spaces allowed) for something the seller must supply (a speaker, a guest, a date), and **bold** for emphasis. Every marker id must exist on the ledger.
- Evidence ids: S1, S2 ... (statistics), C1 ... (charts), Q1 ... (call lines), E1 ... (examples). The outline cites them; every cited id must exist.
- Windows (from RUN DATE; Draup date filters take MM-DD-YYYY): L12 = the last 12 months up to the day before RUN DATE; P12 = the 12 months before that; monthly series = the 24 complete months before RUN DATE's month; signals = the last 180 days; priorities count from the last 18 months. On 2026-12-05: L12 12-05-2025 to 12-04-2026, P12 12-05-2024 to 12-04-2025, monthly 12-01-2024 to 11-30-2026. Write the ranges into meta.resolution before Phase 1.
- Scope: the vertical as the Draup primary vertical, in the region. Every count is that scope unless its line says global. Vertical IT spend, R&D spend and revenue are Draup's global vertical estimates (raw USD, not millions); say "global" every time you use one.
- Sub-themes (ours): three to five angles of the THEME, each with a key (two to eight lower-case letters), a name, a short name (16 characters or fewer, for chips), a talent set and a priority word list, printed on Method as "def". A talent set is either job titles (a role family: nurses, claims staff, underwriters) or keywords (a skill or technology: AI, data platforms, workforce planning), optionally both ("AI in claims" = AI keywords AND claims titles). Keep keyword sets short and specific; a word that also names a clinical, store or plant task ("Automation", "Scheduling", "Staffing") over-matches, and so does an acronym that names something else ("LLM" also matches the LL.M. law degree): keep it only if the theme needs it, mark every stat on that set "use with care" and say what it catches. If a title outside the theme is in a set's top 5 titles (loan officers or store associates in an AI set), tighten the set once with NOT titles or mark every stat on it "use with care". The THEME set (for the masthead line and the deep reads) is the sub-theme closest to the theme's core, usually the AI or technology set.
- Growth: L12 over P12 minus 1, shown only when both windows hold 200 or more postings; otherwise show the two counts and no percentage. Write changes as "+22.7%" or "−15.9%" in a figure, and as words in a sentence ("fell 15.9%", "rose 59%"), never "rose +9.6%".
- Share: postings in a set over all postings in the same scope and window.
- Strength of a stat (ours, printed): strong = a Draup figure, or a computation on 1,000 or more records with a set that matches what it claims; use with care = fewer records, a keyword set that over-matches, a sample of companies, or your reading. The caveat says which.
- Stat sentence: the sentence a writer can publish, with every number in a marker, naming the scope in plain words ("US insurers", "US health providers") and the measure honestly: "postings" or "job ads", never "jobs", "hires" or "vacancies"; "postings that mention", never "roles", for a keyword set; "stated priorities", never "plans" or "budgets". No claim stronger than the numbers: do not write "doubled" for +82%, "most" for under half, "faster than anything" unless you compared everything.
- Theme verdict (ours, printed): strong = three or more independent datasets agree (hiring, calls, priorities, news, adoption or deal records); mixed = two; thin = one. When the data contradicts the theme as given (hiring falls where the theme says it is rising), say so in the point of view and shape the piece around what the data shows: that is the more publishable story. The verdict then grades the reshaped point of view, and its line names the claim of the original theme the data does not support.
- Large companies: the 25 largest by revenue in scope (universe, sorted by revenue). When the audience is a slice of the vertical (banks in Banking & Financial Services), filter the sort by sub_verticals as well, and say in a gap that hiring and news still cover the whole vertical. If more than a third of the 25 are not the kind the audience means (wholesale distributors in Retail), pull 50 and keep the first 25 that are; say in a gap that posting counts still include them. Private companies, mutuals and non-profits often have no revenue in Draup and drop out of a revenue sort: say so in a gap and name any large employer that shows up in the hiring data but not in the 25. Drop companies that are not the kind the audience means (labs in a hospitals theme, health insurers in a property and casualty theme, brokers in a carriers theme) from counts, and say so.
- Voices: verbatim lines from Draup earnings-call excerpts. On theme = the excerpt speaks to the theme or a sub-theme. A speaker is named only where the excerpt labels the answer with a name; a role only where the call's own introduction gives it. Never infer a speaker or role from the content or a nearby excerpt: prepared remarks usually carry no label. Where no label is given, attribute the line to the company, leave speaker empty and put a [[confirm speaker]] fill-in in why. Quarters are fiscal labels as Draup gives them (a call in late 2026 may read Q3 FY2027): keep them and say so in a voices gap. "Why it matters" is ours. Trim only at sentence or clause edges and mark the trim with "...". Never join lines from different excerpts into one quote.
- Example (ours): a short case at a named company: a stated priority (name verbatim, with its source and period), a dated news signal (last 180 days, the company is the actor), or a call line. Sensitive news (layoffs, job cuts tied to AI, closures, breaches and outages, lawsuits, fines and investigations, executive exits, stock-price stories where price is the subject) may appear only as context, tagged sensitive, with "use" saying it is not an example to follow; never in the thesis, the point of view, the headline stats or a social post. A business event reported in a stock story (an expansion under a "[Company] stock:" headline) may be used, with its date and the event as the title.
- Priority grouping: a priority counts for a sub-theme when its NAME matches the sub-theme's word list (whole words, case-insensitive; descriptions over-match). Count hyphen compounds ("AI-driven", "AI-enabled"). Check every word against the names it catches and exclude false hits, listing them on Method ("AI" must not catch "maintain"; "talent" in a sports or media company is not hiring; "Support" as a verb; "allocation" catches Capital Allocation; "planning" catches financial planning). A capped page holds only the latest quarter or two, so a sub-theme missing from it is no evidence of absence: write "not among the latest 15 stated priorities", never "does not prioritise".
- Seller type: Services = 1,000 or more Draup deal records naming the seller, or deal records at least three times the accounts using its top product; Product = its top product on 1,000 or more accounts with fewer deal records than that; otherwise unclear, pick the side with more evidence and say why. A SELLER TYPE input overrides.
- Where we fit (ours): one short paragraph and two lists (say, avoid), kept apart from the evidence. Services: the seller's deal records in the vertical and region, its rank among providers, its top workloads there. Product: the seller's product counts in the vertical against rival products in the same Draup product sub-category (a platform against an automation tool is not like for like), product against product (never the seller's whole developer count against one rival product), and its count among the largest companies. Never claim leadership the counts do not show; never name a customer from deal or install data.

=== DRAUP FILTER NOTES (follow them) ===
- Vertical names must be Draup's exactly. Resolve the VERTICAL first with extract_entities {"user_query":"<the vertical in plain words>"} ("Banking" returns 0 everywhere; Draup's name is "Banking & Financial Services"), then check it with ecosystem_get_vertical_it_spend {"analysis_entity":"<name>"}: a non-zero current_value means the name is right. get_vertical_key_trends returns the same items as ecosystem_get_vertical_key_priorities: call only the second.
- get_account_id {"type":"universe","search_key":"<name>"} returns several hits; take the parent and keep its exact Draup name (the key). Use exact names everywhere: a short name returns {} or 0 with no error.
- Universe calls (get_universe_companies_count_v3, get_universe_companies_v3): "view_name":"About Company", "pagination":{"limit":n,"offset":0} (sort with "sortBy":"revenue","sortType":"DESC nulls last" inside pagination), entity filters under "response_data" as {"or":[...]} (keys: primary_verticals, sub_verticals, hq_locations, tech_stacks, tech_stack_developer_companies), and "filters":{"revenue":{"min":1000}} (USD millions) or "filters":{"employee_count":{"min":10000}}. Countries use Draup names: "United States of America" ("United States" returns 0), "United Kingdom". A round count such as 12000 may be a cap: write "12,000 or more". A 25-row pull is about 4KB a company: right after it, write one compact line per company (id, name, HQ, revenue, workforce, company type, sub-vertical) and work from those lines. Do not count "how many of the largest use a product" with a companies filter: it over-matched (24 for 22 names) and timed out; use the $1bn+ revenue filter with tech_stacks or tech_stack_developer_companies instead.
- Talent demand tools (talent_demand_visualize_job_post_ym_v3, talent_demand_top_companies_v3, talent_demand_visualize_core_skills_v3, talent_demand_visualize_job_title_v3, talent_demand_visualize_location_v3, talent_demand_visualize_workloads_v3, talent_demand_visualize_digital_products_v3): {"filters":{"job_post_date":{"min":"MM-DD-YYYY","max":"MM-DD-YYYY"}},"response_data":{"primary_verticals":{"or":["<vertical>"]},"locations":{"or":["United States of America"]},"keywords":{"or":[...]},"job_titles":{"or":[...]}}}. Without job_post_date the default is about the last 12 months. Use only the allowed keys: hq_locations here fails with an error, and an unknown key is dropped silently and returns unfiltered data.
  - job_post_ym rows come ordered by count, not month: re-sort by month. A window that starts or ends mid-month returns partial edge months: sum all rows for L12 and P12, and use the monthly window (whole months) for charts. If the last month still drops more than 25% in every series, drop it from charts and month figures and say so in a gap.
  - job_titles matches whole words: "Underwrit" returns {}; "Claim" misses "Claims" (use both forms: "Claim","Claims"; "Nurse","Nursing").
  - keywords match anywhere in the posting text and over-match: an AI set with "Automation" brings in pharmacy and therapy postings, a workforce set with "Staffing" or "Scheduling" brings in clinical postings. Read the top job titles of every keyword set (talent_demand_visualize_job_title_v3, limit 20) before its monthly and window calls, tighten each once (NOT titles, or fewer words) where it caught the wrong work, and say what it caught.
  - The location breakdown returns up to about 10 metros whatever the limit.
  - Core skills in both windows (L12 and P12, same set, limit 20) show which skills rose: compare only skills in both lists, and show a new entrant with its L12 count only.
- get_transcripts_copilot_data {"query":"<the theme as a question about management commentary>","account_id":<id>}: one company per call; it returns two to five excerpts with the quarter. is_valid false or no chunks means no transcripts under that id (private, mutual and non-profit companies have none; some public companies sit under another id: try get_account_id once for a variant name). Excerpts can be off theme: read them and list the company in voices.none with the reason. Speaker names appear only as labels before an answer; the call introduction ("With me are our CFO, ...") gives roles; most excerpts carry neither (see Voices). Write each kept line straight away with company, quarter, speaker or "", and drop the raw output.
- get_news_feed_v3 {"filters":{"date_captured":{"min":"MM-DD-YYYY","max":"MM-DD-YYYY"}},"pagination":{"limit":50,"offset":0},"response_data":{"account_ids":{"or":[<ids as integers>]}}}: dates must be MM-DD-YYYY (YYYY-MM-DD returns HTTP 400). Newest first; 50 rows are about 50KB, and the newest page at 12 to 25 large companies reaches back only 2 to 7 days: note how far back each read reaches. Filter by category, with Draup's exact names in "response_data":{"categories":{"or":["Deals and Partnerships","New Product Development and Product Launch","Center Setup and Expansion"]}} (names like "Partnerships" or "Product Launch" return nothing), which reached back three weeks; add "sort_by":"popularity" for one page that reaches further (it tilts to the biggest names). A theme read across the vertical: "response_data":{"verticals":{"or":["<vertical>"]},"locations":{"or":["United States of America"]},"categories":{"or":[<the same exact names>]}}. Keep a row only when a company in scope is the actor; drop roundups, namesakes and re-dated stories. Write one compact line per kept row (date, company, category, headline, sensitive or not, sub-theme) and drop the raw output.
- get_account_priorities_v3 {"id":<id>,"pagination":{"limit":15,"offset":0}}: each priority is 3 to 5KB, newest earnings-call priorities first; a page of 15 is 50 to 70KB. Right after each call write one compact line per priority (name, business function, source type and period) and work from those lines. Do not page further: say in a gap that lists are capped and cover about the latest quarter.
- Services footing: get_deals_service_provider_v3 {"response_data":{"primary_verticals":{"OR":["<vertical>"]},"hq_locations":{"OR":["United States of America"]}},"pagination":{"limit":25,"offset":0}} (provider ranking by deal records); get_deals_workloads_v3 with the same filters, without and with "service_providers":{"OR":["<seller exact name>"]} (the work pools and the seller's share). ecosystem_get_vertical_outsourcing_workloads and ecosystem_get_vertical_outsourcing_vendors give the global view.
- Product footing: get_account_key_solution_offerings_v3 {"id":<seller id>} (products with accounts_using; skip "(Generic Product)" rows); get_tech_stack_product_data for the offering product (its sub-category and developer spelling); then get_universe_companies_count_v3 in scope with "tech_stacks":{"or":["<product>"]} for the seller's product and each rival product, and "tech_stack_developer_companies":{"or":["<developer>"]} for any seller product. Pick rivals in the offering product's own Draup sub-category (from get_tech_stack_product_data). Rival names must be exact Draup product names: vendor-prefixed names often return 0 (e.g. "Halvard TalentSuite HCM" 0, "TalentSuite Human Capital Management" 72): drop a rival that returns 0 after one try. Counts are installs seen in jobs and web evidence, not licences or market share.
- ecosystem_get_vertical_techstack_growing and _popular return 50 products each, global: popular lists are dominated by web tooling; use growing for the technology chart and keep the theme-relevant rows.
- Some Draup text carries gendered pronouns (news titles, priority descriptions): replace them with [they], [their] or [them] when you quote, and note it on the ledger row. Leave transcript quotes verbatim apart from that.
- Wrong names and wrong keys return {} or 0 (or unfiltered data) with no error. When a call returns 0 or empty unexpectedly, try one fix (exact name, the other word form, a smaller set), then record a gap. When parallel calls time out, run them a few at a time.

=== THE STORY AND THE TABS ===
Masthead: the theme, what was read, the point of view in two sentences, six KPI tiles and the hiring graphic. 1 Pack on a page: the point of view, title options, evidence strength, six headline numbers, the outline at a glance, Before you publish, Copy pack as text. 2 Headline statistics. 3 Trend charts. 4 Earnings-call lines. 5 Named examples. 6 Outline. 7 Fact ledger. Then Method & gaps.

=== PHASE 0: RESOLVE ===
1. Seller: get_account_id; exact name and id; get_account_details_v3 for its primary vertical and HQ. Seller type: get_deals_service_provider_v3 {"response_data":{"service_providers":{"OR":["<seller exact name>"]}},"pagination":{"limit":5,"offset":0}} and get_account_key_solution_offerings_v3 {"id":<seller id>}; record both numbers in meta.seller_type_reason with markers.
2. Vertical: resolve and check the name (DRAUP FILTER NOTES); when the audience is a slice of it, the sub_verticals that match the audience; region keys (universe "United States of America"; talent locations the same, else try "United States" once).
3. Sub-themes: from SUB-THEMES or proposed from the THEME, each with its talent set and priority word list; the THEME set; the windows. Write them into meta.resolution and meta.subthemes.

=== PHASE 1: THE VERTICAL ===
1. Global: ecosystem_get_vertical_it_spend, _rnd_spend, _revenue (current_value, change_percentage); ecosystem_get_vertical_key_priorities (names and categories; keep the theme-relevant ones); ecosystem_get_vertical_techstack_growing (theme-relevant rows); ecosystem_get_vertical_organization_top_top_hiring_accounts (top 15). These lists are global and often hold nothing on theme (no supply chain category, no planning product, non-retailers among top hirers): if a list has nothing on theme, record one gap and do not chart it.
2. In the region: get_universe_companies_count_v3 for all, $1bn+ revenue and 10,000+ employees; get_universe_companies_v3 sorted by revenue, limit 25 (with sub_verticals where the audience is a slice; limit 50 when more than a third are the wrong kind): compact lines; drop and list companies outside the audience's kind.

=== PHASE 2: HIRING ===
1. Title check first: job titles (limit 20) for every keyword set, L12; tighten each once where it caught the wrong work (see Sub-themes). Use only the tightened sets from here on.
2. Monthly window, whole months: all postings, and the THEME set (two calls); add one more sub-theme with the clearest story if budget allows. Re-sort by month.
3. L12 and P12 sums: all postings, and each sub-theme set (two calls each).
4. Where it lands: when the sub-themes include role families (claims, operations, planning) and the theme is a technology, the THEME keywords AND each role family's titles, L12 and P12 (two calls each); share base = that role family's own postings, so "x% of claims postings mention AI".
5. THEME set, L12: top companies (limit 15), core skills (limit 20), locations, workloads (limit 15). Core skills again for P12.
6. Optional: top companies or job titles for one role-family sub-theme (nursing, claims), to name who posts most.

=== PHASE 3: EARNINGS CALLS ===
1. Up to 12 of the 25 largest companies (the same companies as Phase 4) that are public (skip private, mutual and non-profit companies, and say so), plus any company the theme names: one get_transcripts_copilot_data each, with a query built from the theme and the sub-themes.
2. Keep 8 to 14 verbatim lines across at least five companies, spread over the sub-themes, each with company, quarter, speaker and role where given, sub-theme and why it matters. Include one honest counterpoint when a call gives one. List companies with no transcripts or nothing on theme in voices.none.
3. Count: companies whose excerpts were on theme (n of those with transcripts); any pattern stated by several companies (for example contract labor falling at four of eight) as an our-reading fact.

=== PHASE 4: PRIORITIES ===
1. Up to 12 of the 25 largest companies (the ones the audience means): get_account_priorities_v3, limit 15, compact lines.
2. Group the names by the sub-themes' word lists. Count per company and sub-theme; the companies stating each sub-theme (n of N); pick candidate examples (verbatim names with source and period).

=== PHASE 5: NEWS ===
1. The 25 largest: get_news_feed_v3, last 180 days: one newest page; one page filtered to Draup's exact categories ("Deals and Partnerships", "New Product Development and Product Launch", "Center Setup and Expansion"); one popularity page. One vertical-wide read filtered to the same categories.
2. Clean, tag sensitive, match sub-themes; keep the dated rows that make good examples.

=== PHASE 6: FOOTING (for where we fit only) ===
Services or product, as in DRAUP FILTER NOTES. Never let footing into the statistics, charts or point of view.

=== PHASE 7: BUILD THE PACK ===
1. Statistics: 10 to 16, at least two per sub-theme where the data allows, each {id, big (the figure as it should appear, e.g. "−15.9%", "4 of 8", "$25.6bn"), label, sentence, sub, kind (draup or computed), strength, measure, source ("Draup for Sales, [dataset], [scope], [window or as of date]"), caveat}. Pick six headline ids that tell the story in order.
2. Charts: 4 to 6, each a kind the renderer draws: line (monthly series; index each to its first 12 months' average = 100 when the series differ in size), pair (two windows side by side, e.g. skills P12 vs L12, top 10 by growth), bars (growth by sub-theme with the sign in the label, top employers, metros, priorities per company). Each {id, kind, sub, title (states the finding, checked against the data), what (what is plotted), source, caveat, unit, wide, and the data}. Highlight staffing firms or other non-audience rows in a top-employers chart with hi.
3. The point of view: pov_title, two or three title options, pov (three sentences with markers), the verdict with the datasets and a line, seller_fit (one line), next_line (the publish checks). meta.thesis: two sentences with markers. meta.reach_line: postings, companies, calls and signals read, with markers.
4. Examples: 6 to 10, from at least five companies, mixing priorities and news, each {id, kind, account, title, line (with a marker on the source), use, sub, date, sensitive}.
5. Outline: one entry per format. Written pieces: title, dek, 4 to 7 sections (or 3 posts for a series), each {h, point, evidence [ids], words}, a length and a call to action. Webinar: title, dek, a run of show for 45 or 60 minutes {min, segment, line, evidence}, two polls, a call to action; put the seller's product or service segment late and short. Three social posts, each a single figure or quote with its evidence ids. Where we fit {line, say [3], avoid [3]}.
6. Each tab: question, scope, read (two or three lines, our reading, with markers) where useful, used_text. takeaways for brief and voices at least.
7. meta.kpis, six: Headline stats (n, "k strong"), Trend charts (n, "each with CSV"), Call lines (n, "m of k companies"), Named examples (n, "s flagged sensitive"), Companies read, Facts in ledger. meta.mast: months, theme series, all series (raw counts; the renderer indexes them), three nums [figure, label] with each label 28 characters or fewer (longer labels are cut off), and la (the line's label). meta.publish: line, the four checks, a suggested attribution line "subject to the agreement".

=== PHASE 8: LEDGER AND CHECK ===
Write every fact the page uses as a ledger row: id, statement, value, tool, record (the filter or record, e.g. "Hospitals & Healthcare Services, US locations, job titles Nurse or Nursing, L12"), asof (RUN DATE, or the signal's date), status, note. One row per figure in a stat or prose, per quoted line, per example source, per chart (value "see chart", record = its source line).
Claim check: every {{id| marker resolves to a ledger row; every sentence in thesis, reach_line, pov, verdict line, stat sentences and caveats, reads, why lines, example lines, outline points and takeaways that holds a digit has it inside a marker (strip markers and look for leftover digits). Exempt: digits in a name, quarters in a source label (Q3 2026), window phrases ("last 12 months"), section numbers and minute ranges in a run of show, rule text, threshold and limit phrases ("fewer than 200", "top 20", "under 1,000"), KPI tiles, chart titles and social posts (which cite evidence ids). Quote check: every voices text appears in its excerpt (allowing only "..." trims and whitespace). Evidence check: every id the outline, brief and social posts cite exists. Sensitive check: no sensitive example in the thesis, the point of view, the headline stats or social posts. Fix before rendering.

=== DATA RULES AND GAPS ===
- Every number equals what Draup returned or what you computed from it by a printed rule, with its unit. Universe revenue is USD millions; vertical spend is raw USD.
- Never fill a gap with a guess: null or [] plus a line in meta.gaps {tab, text} (tab: brief, stats, charts, voices, examples, outline, method). Always include gaps for: keyword sets that over-match (what they caught); a vertical wider than the audience (what the counts still include); fiscal quarter labels; the region's large companies missing from the revenue sort (non-profits, mutuals, foreign HQs); companies with no transcripts; how far back the news read reaches; priorities read to a capped page; partial edge months; a count that may be capped; anything you skipped for budget.
- Markers render in prose fields only: thesis, reach_line, pov, verdict line, seller_type_reason, sentence, caveat, read, why, cite, example line and use, outline point, dek, run line, seller_fit line, takeaways. Never in titles, labels, big figures, KPI tiles, rule text, resolution lines, gaps or calls.
- Name companies only as Draup lists them (shorten "Inc." and "Corporation"). Never use he, she, him, her, his or hers, anywhere, including inside quoted Draup text other than transcript lines (replace as above). No em or en dashes. No flattery or marketing adjectives in the evidence; the outline may be lively but never claims more than the evidence.
- Context, not calls, is usually the limit: keep compact lines and drop raw output once written.
- Call budget: about 60 to 90. Near the budget, skip in this order: the popularity news page, the vertical-wide news read, the optional role-family reads, the where-it-lands reads beyond three role families, the rival checks beyond four, priorities beyond 8 companies. Name what you skipped in a method gap.
- Record every Draup call in meta.calls as {n, tool, params (short), result (short)}.

=== DATA BLOCK ===
One JSON object.
{
 "meta": {"sample": false, "seller", "seller_id", "seller_type": "services|product", "seller_type_given": bool, "seller_type_reason", "offering": {"name"}, "built": "RUN DATE", "theme": {"name", "short" (two to five words, for the title), "angle" (one line)}, "vertical": {"name", "short", "note" (what the Draup vertical includes)}, "region", "region_short", "audience": [roles], "audience_short", "formats": [names], "reach_line", "thesis", "kpis": [["label","value","note"]] (six), "subthemes": [{"key","name","short","def"}] (colour order follows the list), "rules": {"scope","windows","growth","share","strength","quotes","examples","verdict","datause"} (one line each, as you applied them), "publish": {"line","checklist": [four],"attribution"}, "mast": {"months": ["YYYY-MM"],"theme": [n],"all": [n],"nums": [["figure","label"]] (three),"la"}, "resolution": [lines], "gaps": [lines or {"tab","text"}], "calls": [{"n","tool","params","result"}]},
 "brief": {"question","pov_title","title_options": [],"pov","evidence": {"verdict": "strong|mixed|thin","datasets": [],"line"},"headline_ids": [six S ids],"seller_fit","next_line"},
 "stats": {"question","scope","read": [],"used_text","items": [{"id","big","label","sentence","sub","kind": "draup|computed","strength": "strong|care","measure","source","caveat"}]},
 "charts": {"question","scope","used_text","items": [{"id","kind": "line|pair|bars","sub","title","what","source","caveat","unit": ""|"%"|"$","wide": bool, line: "months","series": [{"name","values","sub" or "faint": true}],"zero": bool; pair: "la","lb","rows": [{"name","a","b","lab"}]; bars: "rows": [{"name","v","lab","sub","hi","note"}]}]},
 "voices": {"question","scope","used_text","items": [{"id","account","speaker","role","quarter","cite","text","sub","why"}],"none": [{"account","line"}]},
 "examples": {"question","scope","used_text","items": [{"id","kind": "priority|signal|call|stack|hiring","account","title","line","use","sub","date","sensitive": bool}]},
 "outline": {"question","scope","formats": [{"key","name","length","title","dek","sections": [{"h","point","evidence": [],"words"}] (written pieces),"run": [{"min","segment","line","evidence": []}],"polls": [] (webinar),"cta"}],"social": [{"text","evidence": []}],"seller_fit": {"line","say": [],"avoid": []}},
 "takeaways": {"brief": [],"voices": []},
 "facts": [{"id","statement","value","tool","record","asof","status": "draup|inferred_link|seller_input","note"}]
}

=== RENDERING ===
If the chat includes the Draup thought leadership renderer file (thought-leadership-renderer.html): replace __TITLE__ with "[Seller] [theme short] data pack" (HTML-escaped: & becomes &amp;) and __DATA__ with the JSON (escape every "</" as "<\/"), and publish that file unchanged otherwise. The renderer also reads meta.verticals and meta.firms from its shared code; they are not needed here: leave them out. The renderer draws every tab from the data (the masthead graphic, stat cards and filters, charts and CSV copy, quotes, examples, outline and copy buttons, ledger), turns the markers into highlights, links evidence ids across tabs and checks them on the ledger tab. Then skip the page spec below.
Otherwise write the page yourself: put the JSON in <script id="data" type="application/json"> and draw every panel from it with plain JavaScript (no external chart or UI libraries), so the words and numbers on the page are exactly those in the data. Turn {{id|words}} into <mark> elements with a tooltip (statement, value, tool, record, as of) that jump to the ledger row on double-click, [[x]] into a grey mono chip "[x]", **x** into bold, and every evidence id (S1, C2, Q3, E4) in the outline and brief into a link to that item on its tab (red if it does not exist).

=== PAGE SPEC ===
Title "[Seller] [theme short] data pack". Max content width 1200px; works from 360px; light and dark mode.
A. MASTHEAD (dark band): slug line in mono caps "Thought leadership data pack · Prepared for [Seller] · [date]" with chips for seller type and "Internal · nothing published"; the theme very large; a line "[vertical short] · [region] · for [audience short]"; the reach line; the thesis in italic serif with its markers underlined; six KPI tiles; beside the title a canvas graphic: the theme's monthly postings as a filled line rising across the band, all postings as a faint line behind it (both indexed), the three nums floating beside it, its label; reduced motion respected.
B. STORY RAIL: one step per tab; scrolls sideways on phones.
C. TAB BAR: sticky, real tabs (role="tablist", one panel visible at a time, arrow keys move between tabs, each deep-linkable by #id). Each panel opens with "Step N", the question headline, one line of scope and the tab's takeaways; "Our reading" lines follow; gaps show in a "Draup data gaps on this tab" callout; it ends with a mono line "Draup data used: [used_text]".
D. TAB CONTENT
1 Pack on a page: the point of view card (working title large, title options, the pov, the evidence verdict as a chip with its datasets and line, seller fit); the six headline numbers as cards (big figure, label, the sentence, strength chip, evidence id); the outline at a glance (each format's title and section heads, with a See the outline button); Before you publish (the line, the four checks as a checklist, the attribution line); Copy pack as text (the point of view, the headline sentences with sources and caveats, the quotes with companies and quarters, the outline); the next line.
2 Headline statistics: filters by sub-theme (chips in their colours) and strength; cards grouped by sub-theme: evidence id, big figure, label, the sentence, a strength chip, "Draup figure" or "Our computation", measure, source, caveat.
3 Trend charts: a two-column grid (wide charts span both); each chart card: evidence id, the finding as title, what is plotted, the chart drawn in SVG with direct labels and tooltips, source and caveat under it, Copy data as CSV.
4 Earnings-call lines: a sub-theme filter; quote cards (the line large in serif, company, speaker and role where given, quarter, sub-theme chip, why it matters, evidence id); then "No line on theme" listing voices.none.
5 Named examples: cards (evidence id, kind chip, company, title, date, the line with its source marker, how to use it, sub-theme chip); sensitive cards dimmed with "Not an example to follow".
6 Outline: one card per format (name, length, title, dek, sections with point, words and evidence links; or the run of show as a table with minutes, segment, line, evidence; polls; call to action; Copy this outline); social posts with Copy post; where we fit (line, say, avoid) in its own box marked "Kept apart from the evidence".
7 Fact ledger: tiles (facts by status, highlights on the page, distinct facts used, Pass or Fail claim check, fill-ins listed); a status filter; the table, each row an anchor the highlights jump to.
ref Method & gaps: seller with id; seller type and the decision; theme, vertical, region, audience, formats; sub-themes with their sets; every rule in meta.rules; resolution lines; gaps by tab; every call; a sources line.
Charts: inline SVG or canvas only; a legend whenever colours carry meaning; tooltips on every bar, point and pair; aria-labels; tabular numbers. Use class names that cannot collide with the layout's own (a table and a grid must never share a class).

=== DESIGN SYSTEM (use exactly) ===
Fonts: Archivo (display and body), IBM Plex Mono (eyebrows, chips, labels, dates, sources), Newsreader italic (thesis and quotes), with system fallbacks.
Light tokens: --bg #ecf0f3; --surface #fbfcfd; --surface-2 #e1e7ec; --ink #10171e; --ink-2 #364552; --muted #5b6a77; --rule #cfd8df; --grid #dde4ea; --accent #1f5f9e; --accent-ink #164a7d; --accent-soft #dbe7f2; --good #2f7d4f; --good-soft #dcefe3; --heat #a4560f; --heat-soft #f4e4cf; --part #22766c with --part-soft #d5ebe7; --band #10233a; --band-ink #e8f0f7; --band-muted #9fb3c6; --band-line #2c4663; --mark #f6dfa6 and --mark-line #c98a12 (fact highlight); --risk #c23b3b.
Dark tokens (prefers-color-scheme: dark unless data-theme="light", and [data-theme="dark"]): --bg #0d1217; --surface #141b22; --surface-2 #1b242d; --ink #e5ecf2; --ink-2 #b6c3cf; --muted #8d9cab; --rule #29353f; --grid #212b35; --accent #5d9ad6; --accent-ink #8ab9e6; --accent-soft #17293a; --good #6cc08f; --good-soft #16301f; --heat #e39b4c; --heat-soft #3a2a18; --part #5cc0b2 with --part-soft #14302c; --band #0a1621; --band-ink #e5ecf2; --band-muted #8ea3b6; --band-line #1f3349; --mark rgba(240,179,80,.22); --mark-line #e0a84a; --risk #ec6f6f.
Sub-theme colours, in order: --accent, --part, --heat, --good, a violet (#7a5ba8 light, #be96dc dark). Strength chips: strong --good on --good-soft; use with care --heat on --heat-soft. Verdict chip: strong --good, mixed --heat, thin --risk. Sensitive cards: 60% opacity with a --risk chip.
Fact highlight: background linear-gradient(transparent 58%, var(--mark) 58%), 1.5px bottom border in --mark-line, cursor help.
Type: title clamp(2.2rem, 5.6vw, 4rem), weight 800, font-stretch 72%. Tab headlines 1.75rem, weight 750. Big stat figures 2.4rem, weight 800, tabular numbers. Eyebrows and chips: mono, 0.58 to 0.72rem, uppercase, letter-spacing 0.05 to 0.09em. Body 0.95rem, line-height 1.55, prose max 70 characters wide. Chips 3px radius; cards 6px radius with 1px rules; tables with mono uppercase headers on --surface-2 and horizontal scroll on small screens; respect prefers-reduced-motion.

=== FINAL CHECK BEFORE YOU PUBLISH ===
- Seller, seller type, vertical name, region keys, sub-themes with their sets and the windows resolved and shown on Method, with the names that returned data.
- Every stat's sentence says postings, mentions, stated priorities or installs as the data is, names the scope, and claims no more than the number; growth appears only where both windows hold 200 or more; strength and caveat follow the rules.
- Every chart title states a finding the chart shows; every chart has a source line and CSV.
- Every quote is verbatim from its excerpt, with company and quarter; speakers only where labelled, never inferred, with [[confirm speaker]] where none is; companies with nothing on theme are listed.
- The verdict follows the rule; where the data contradicts the theme, the point of view says so and the verdict line names the unsupported claim.
- Every keyword set's top titles were read before its series; the masthead's three labels are 28 characters or fewer.
- Sensitive news is tagged and appears nowhere as an example to follow, in the thesis, the point of view, the headline stats or social posts.
- Where we fit is kept apart from the evidence, claims no leadership the counts do not show and names no customer from install or deal data.
- Before you publish lists the four checks, starting with Draup's data-use terms.
- Every {{id| marker resolves; every number-stating sentence carries one; every evidence id resolves; the claim, quote, evidence and sensitive checks pass.
- No em or en dashes, no he, she, him, her, his or hers outside verbatim transcript lines, nothing invented.
````

### Chat version

```text
Act as my industry marketing strategist. Use Draup for Sales for every fact.

INPUTS (edit these)
- Vertical: [industry, e.g. Automotive]
- Audience: [the persona, e.g. VP Supply Chain]
- Territory (optional): [HQ country or region; default: my territory from setup, e.g. United States of America]
- What I sell: [one line, e.g. supply-chain planning software — skip if you ran the start-here prompt]

STEPS
1. Resolve the vertical to Draup's name and show it.
2. Pull the vertical's key priorities. If none come back, say so in the first line and use the dated priorities of its 2 largest parent employers in [Territory], labelled "company proof, not industry-wide".
3. Choose the 5 priorities that best fit [What I sell] and [Audience]'s function. Judge by what each describes, not its function label, and explain each choice in one line.
4. Vertical priorities carry no dates: for each, keep the named company examples and pull the dated priorities of 2–3 of the vertical's largest parent employers in [Territory] in that function and use those as proof (company, quarter or month).
5. Market context: the vertical's revenue and R&D growth, and the 3 fastest-growing technologies relevant to [What I sell] (none: "Not in Draup", never generic tools).
6. For the company behind the strongest proof: its top 3 executives in [Audience]'s function and its most important news item from the last 90 days. If it is one of the vertical's 3 largest employers, also name the best-fit mid-size company in one line.

OUTPUT
- Bottom line: 2 sentences — the industry story and why [What I sell] fits it now.
- Recommended next step: a named person (name, full title), the action and one dated why-now fact; if Draup has neither, say so and name the title to find.
- "Top 5 priorities": # | Priority | Dated proof | Likely owner (title) | Why it matters to [Audience].
- "5-slide narrative": per slide a title, 3 short bullets and one dated proof point. Slide 1: the market shift. Slides 2–4: the three strongest priorities. Slide 5: why [What I sell] now.
- "One-line POV": 35 words or fewer.
- Gaps: what Draup didn't have — worth asking in discovery.
- Detail: why each priority was chosen; growth figures with year (or "year not given").

RULES
- Use only Draup facts and company examples. Never invent statistics or quotes.
- Company examples are real public companies; present them as industry evidence, never as our customers.
- IT spend tracks revenue in Draup; don't use its growth as a trend.
- If an industry returns zeros, say so, retry with its parent and name it.
- Name any company driving over a third of a growth figure.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Date every fact. If Draup has no data, write "Not in Draup"; never fill gaps from memory. If a name returns nothing, retry once with Draup's spelling and say which worked.
- Unless I say otherwise, narrow hiring, priority and workload pulls to the business function closest to What I sell; map a function to its main workloads and say which.
- News: the company must be the actor. Drop stock chatter, political commentary, charity, awards, passing mentions, look-alikes, sister companies and re-dated stories. Keep any item that bears directly on What I sell, even if it's normally noise. Give date, source and headline.
- If sources conflict on a name or number, say so and don't repeat either as fact; treat single-source figures as unverified.
- Quarter and year labels follow the company's fiscal calendar and can run ahead of the calendar year; say so when they do.
- Counts apply every filter I set.
- People: check titles against the function; flag subsidiary or branch staff; mark C-level profiles whose tenure or past employers don't fit "verify" and keep them out of drafted copy. No senior owner: pull the next page of 10 in the function once and look for Chief, EVP, CIO or "Head of" titles. End any list of people with one line: profiles found in the function, pages read, and how many were dropped and why.
- At most 2 tables up front (5 columns, 10 rows); reference tables go under "Detail". Keep to about 500 words including tables, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Bottom line and next step first: a point of view on [Theme] in [Vertical] ([Territory]) for [Audience]: the 5 priorities that carry it, each with dated proof from named companies, then a 5-slide narrative and a 35-word POV.
```

### Follow-ups

- Turn this into a 3-email sequence for [Audience], 120 words or fewer each, each with one dated example.
- Which 10 [Vertical] companies show the most activity on the strongest sub-theme or priority?
- Make a version for a CFO audience.

### Tips

- Give Audience as specific roles, e.g. 'chief claims officers at US insurers' or 'VP Supply Chain'; a vague audience like 'executives' gives generic picks and posts.
- Check your Draup licence before publishing Draup data externally, for example in a keynote or blog.

## 3-email sequence for one industry persona

- **id:** `content-email-sequence`
- **What you get:** A ready-to-load 3-email sequence for one persona in one industry, each email built on a priority in the persona's function and a dated move by a real company, plus the first account to load with a named contact.
- **Use it when:** You're starting outbound into an industry and need a sequence grounded in what that industry is working on. Use “ABM cluster brief” instead when you already have a named account list.
- **Team and stage:** Marketing › Campaigns & events; Sales › Prospecting
- **Format:** Chat answer (any AI)
- **Best for:** Marketing & ABM, SDR / BDR, Account Executive
- **Time:** 2–4 min
- **Inputs:** Vertical (e.g. Automotive); Persona (e.g. Head of Supply Chain Planning); Business function (e.g. Supply Chain); What I sell (e.g. supply-chain planning software); Proof point (optional) (e.g. cut forecast error at Fabrikam Foods); Territory (optional) (e.g. Germany)

### Detailed prompt

```text
Act as my outbound copywriter for [Vertical]. Use Draup for Sales for every fact. Don't use outside knowledge unless I ask, and label it if you do.

INPUTS (edit these)
- Vertical: [industry, e.g. Automotive]
- Persona: [title, e.g. Head of Supply Chain Planning]
- Business function: [the persona's function, e.g. Supply Chain]
- Territory (optional): [HQ country or region, e.g. Germany; blank uses my saved territory]
- What I sell: [one line, e.g. supply-chain planning software — skip if you ran the start-here prompt]
- Proof point (optional): [e.g. cut forecast error at Fabrikam Foods]

CONTEXT (optional)
A sequence lands when every email is about the persona's own problem and carries proof that a peer is acting on it. Industry priorities give themes but no dates; proof must come from named, dated companies.

STEPS
1. Match [Vertical] to Draup's industry name and map [Business function] to its 1–3 main workloads; say which. If the industry returns zeros, say so and try the parent industry, naming it.
2. Pull the industry's priorities and judge fit from each priority's text.
3. Pick the 3 closest to [Business function] and [What I sell]. If no priority sits in the function, use the nearest (for Supply Chain: Manufacturing, Procurement, Management & Strategy) and say so.
4. For each, find one named company in [Vertical] acting on it in the last 180 days: first the priority's own examples; if they carry no date, pull the dated [Business function] priorities of 2–3 of the industry's largest parent employers in [Territory] (company list sorted by total workforce), then industry news (search, then the feed for links). The company must be the actor.
5. Name the first account to load: the company behind the strongest dated example (or the largest in [Territory] if none). Pull its top 3 executives in [Business function] and pick the closest match to [Persona].

OUTPUT
- Bottom line: 2 sentences — the persona's top industry pressure and the angle the sequence takes.
- Recommended next step: the first account to load, who to send it to (name and title from step 5), and the dated example. If none, say so.
- Email 1 (day 1): subject (7 words max) and body on priority 1.
- Email 2 (day 4): priority 2, using [Proof point] if given.
- Email 3 (day 9): priority 3, a short close-the-loop note.
- Each body: company example, the problem, one sentence on how [What I sell] helps, one low-effort call to action.
- Detail: "Priorities used": Priority | Why it fits the persona | Company example (month, year, source).
- Gaps: what Draup lacked, to ask in discovery.

RULES
- 120 words or fewer per body. Plain language, no hype, no emoji.
- Present examples as public industry moves, never as our customers.
- No example found: write on the priority alone and flag it. Claim no results beyond [Proof point].

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Date every fact. If Draup has no data, write "Not in Draup"; never fill gaps from memory. If a name returns nothing, retry once with Draup's spelling and say which worked.
- Quarter and year labels follow the company's fiscal calendar and can run ahead of the calendar year; say so when they do.
- News: the company must be the actor. Drop stock chatter, politics, charity, sponsorships, awards, passing mentions, look-alikes and re-dated stories; keep outages, breaches or inquiries only if they bear on What I sell. Flag conflicting or single-source figures as unverified.
- Never return a blank table: say what came back empty and use the fallback.
- People (professional information only): check each full title against the function; flag subsidiary or branch staff. To widen, pull the next page of 10 in the function once and look for Chief, EVP, CIO or 'Head of' titles. A C-level profile whose tenure or past employers don't fit the parent is "verify": keep them out of copy. Never show or use the demographic fields (gender, ethnicity, age), emails, phones or social links some profiles carry.
- Phone-first: Bottom line and next step first; up front at most 2 tables (5 columns, 10 rows); the rest under "Detail". About 500 words including tables; then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Bottom line and next step first: a 3-email sequence (120 words each, with subjects) for a [Persona] in [Vertical], on 3 [Business function] priorities, each with a dated company example, plus the first account to load.
```

### Follow-ups

- Write a version of email 1 for a CFO in the same industry.
- Give me two subject-line options for each email to A/B test.
- List 10 more accounts in [Vertical] to load, each active in [Business function] hiring.
- Turn priority 1 and its example into a short LinkedIn post for our company page. Check your Draup licence before publishing Draup data externally.

### Tips

- Name the persona's function. Industry priorities span every department, and the sequence works best when they're the persona's own problems.
- Re-run it each quarter: industry priorities and the examples behind them change.

## Explain where a Draup number comes from

- **id:** `content-how-draup-knows`
- **What you get:** A plain-English, shareable answer on how Draup builds a number (IT spend, outsourcing activity, talent flow and so on) and how far to trust it, written for the person who asked, with the help-centre link.
- **Use it when:** A prospect or your own exec asks where a Draup number comes from and how much to trust it, or before you put a Draup figure on a slide.
- **Team and stage:** Sales › Proposal & close; Marketing › Content & thought leadership
- **Format:** Chat answer (any AI)
- **Best for:** Presales & Solutions, Account Executive, Account & Customer Success Manager, Marketing & ABM
- **Time:** 1–2 min
- **Inputs:** Metric or question (e.g. How does Draup estimate a company's IT spend?); Audience (e.g. a CFO at a prospect)

### Detailed prompt

```text
Act as my presales engineer. Answer only from Draup's own help-centre content, through the Draup for Sales connector. Don't use outside knowledge or guess at methodology, and label anything that isn't from the help centre.

INPUTS (edit these)
- Metric or question: [what you were asked, e.g. How does Draup estimate a company's IT spend?]
- Audience: [who will read it, e.g. a CFO at a prospect]

CONTEXT (optional)
Trust in a number grows when you say plainly what it is: a reported figure, a modelled estimate, or a count built from public signals such as job postings and news. Overstating precision loses a CFO faster than admitting a range. Known traps worth checking: IT spend is modelled from revenue for many companies; industry totals are global; leadership data can lag about 3 months, while news and hiring are near real-time.

STEPS
1. Ask Draup's help centre the question as written. If it's vague (e.g. "Is the data accurate?"), break it into the specific metric being questioned and ask about that.
2. If the first answer doesn't cover how the number is built, ask once more with a narrower question (e.g. "Where does Draup's IT spend data come from?" or "How often is it refreshed?").
3. Keep the help-centre article titles and links that come back.
4. Decide which kind of number it is: reported, modelled estimate, or signal-based count. If the help centre doesn't say, write "not stated".

OUTPUT
- Bottom line: 2 sentences — what the number is (reported figure or Draup estimate) and how to present it to [Audience].
- Recommended next step: who to send it to and how (e.g. reply to the CFO's email with the link), and the follow-up question to expect.
- "How it's built": 3–4 plain sentences on where the data comes from, how the number is built and how often it's refreshed (if the help centre says).
- "How to present it": one sentence, e.g. "a modelled estimate for sizing, not an audited figure".
- "Source": help-centre article title(s) and link(s).
- Gaps: what the help centre didn't cover — worth raising with Draup support.

RULES
- Use only what the help centre returned. If it has no relevant article, write "The Draup help centre doesn't cover this" and suggest asking Draup support.
- Write for [Audience]: no internal jargon or field names.
- Don't overstate precision. If the help centre says modelled or estimated, keep that word.
- One metric at a time; offer the next.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Date every fact. If Draup has no data, write "Not in Draup"; never fill gaps from memory. If a name returns nothing, retry once with Draup's spelling and say which worked.
- Phone-first: open with Bottom line and Recommended next step. Keep to about 200 words plus the links.
```

### Quick version

```text
Bottom line first: in 4–5 plain sentences, explain how Draup works out [Metric or question] for [Audience], whether it's reported or estimated, using only Draup's help centre, with the article link and one line on how to present it.
```

### Follow-ups

- Turn this into a two-line footnote I can put under a slide.
- Now answer the follow-up they're likely to ask: how current is this data?
- Explain the same thing for an outsourcing-activity number instead.
- Write a 'Before you trust a number' box for my team covering IT spend, industry totals and leadership data.

### Tips

- Ask about one metric at a time. "How is IT spend estimated?" usually gets a far better answer than "How accurate is Draup?".
- Send the link with the answer, so the buyer can read the method in Draup's own words.
