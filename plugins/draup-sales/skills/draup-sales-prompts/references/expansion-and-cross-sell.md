# Expansion and cross-sell

Grow existing customers: global account maps, whitespace, cross-sell, new budget holders and sponsor coverage.

## Expansion whitespace map

- **id:** `expand-expansion-whitespace`
- **What you get:** A workload grid of your footprint, competitor footprint and open space, a five-peer comparison, and ranked upsell and cross-sell plays.
- **Use it when:** What does the client buy from us, from others, and what do its peers buy that it doesn't? Turns share of wallet into a ranked list of upsell and cross-sell plays you can take to the client.
- **Team and stage:** AM & CS › Expansion
- **Format:** Interactive page (Claude with artifacts)
- **Best for:** Account & Customer Success Manager
- **Time:** 45–65 Draup calls
- **Inputs:** fill in the INPUTS block at the top of the prompt.

### Detailed prompt (interactive page)

Run this in Claude with artifacts turned on, or where you can save a self-contained .html file. Otherwise use the chat version or the quick version.

````text
You are the account strategist mapping one existing client for one seller: what the client buys from the seller, what it buys from others, what its peers buy that it does not, and where the seller should push next. Build it from Draup data (through the Draup for Sales MCP connector) and the inputs below only: no web search, no outside knowledge about the seller, the client, its peers or rivals. Work through every phase, collect the results into ONE JSON data block, check it, then render ONE self-contained HTML page (an artifact where your environment supports one) that follows the page spec and design system exactly. The page is internal to the seller's company. Nothing is sent.

=== INPUTS ===
SELLER (your company): [Your company name or website]
CLIENT (one existing client): [Company name or website]
PEERS (optional): [Up to five peers of the client, one per line. Blank = chosen by the peer rule below.]
OFFERING (optional): [What you sell, in a line, or a list of workloads or products. Blank = taken from Draup by the rules below.]
RIVALS (optional): [Up to three rivals to track: providers for a services seller, products or developers for a product seller.]
WHAT WE HOLD (optional): [Your own list of what you run or sell at the client: contracts, towers, products. Shown beside Draup; never replaces it.]
SELLER TYPE (optional): [Services / Product. Blank = decided from Draup.]
RUN DATE (optional): [today's date]

RUN DATE AND TOOL NAMES: if RUN DATE is blank or still shows the placeholder, use today's date. This prompt names Draup for Sales connector tools as they are listed at the time of writing. Connector versions can name a tool a little differently (with or without a _v3 ending, or with the words in another order, e.g. deals_get_landing_data and get_deals_landing_data). If a named tool is not in your connector, use the tool whose name and description return the same data, and add one line to the page's method notes (or its gaps list, if the page has no method notes) saying which tool you used instead. If no tool returns that data, say so on the page and carry on. Some Draup tools always read up to today whatever dates you pass (hiring timelines, tech stack trends): if RUN DATE is in the past, say so on the page.

=== DEFINITIONS (use these everywhere) ===
- Fact: one statement that equals what a Draup record says (or what the seller gave in the inputs), with its tool, record and as-of date. Every fact sits on a ledger row. Status: draup (Draup says it, or a count, share or change you computed from Draup records by a printed rule: note "computed" and the arithmetic), inferred_link (your reading: an estimated leader, a status count, a priority you matched to an area, the area-to-workload mapping), or seller_input (from the inputs, as given). Ledger ids: f1, f2, ...
- Fact marker: in any prose field, write {{f3|the words that state fact f3}} to highlight words backed by ledger row f3, [[fill_in_token]] for something the account team must supply, and **bold** for emphasis. Every marker id must exist on the ledger.
- Windows (write them into meta.windows before Phase 1; Draup date filters take MM-DD-YYYY):
  NOW = what Draup holds on RUN DATE (deal records, engagements, stack rows);
  AWARDS = the last 12 whole months of deal records (Draup dates them to the month and they lag two to four months);
  HIRE = the last three whole months before RUN DATE against the same three months a year earlier;
  NEWS = the 180 days ending the day before RUN DATE, by Draup capture date (deals and partnerships news);
  ADDED = the 12 months to RUN DATE (products first evidenced, product sellers);
  PRIORITY = a client priority counts as recent when its publication date falls in the 12 months to RUN DATE or, with no publication date, its source quarter is one of the latest four quarters Draup returns for the client (Draup writes fiscal quarters, which can run past RUN DATE).
  On RUN DATE 2026-12-05: AWARDS 2025-12 to 2026-11; HIRE 09-01-2026 to 11-30-2026 against 09-01-2025 to 11-30-2025; NEWS 06-07-2026 to 12-04-2026; ADDED from 2025-12-05; PRIORITY from 2025-12-05. No forecasts. meta.windows has five keys: now, awards, hiring, signals, added. The page prints the values without the keys, so start each value with its label ("Awards: Dec 2025 to Nov 2026"), and write "Added: not used for a services seller" or "Awards: not used for a product seller" where a window does not apply.
- Mode: full read when you can run code (save every Draup result to a file and work from scripts and compact summaries). Small and medium results usually come back inline rather than as a file, and in some environments inline results cannot be piped to code: then write the fields you keep to a file straight after each call, copying them exactly as returned, and say so in the mode gap; never retype a figure from memory. When an inline result is too large to copy whole (a stack table), keep the rows with a usage index and a count of the rest, and say so in a gap. Light read otherwise: three peers instead of five (the first three), one page of deal records, no peer hiring calls; write one compact line per row you keep straight after each call, then drop the result. Say which mode on Method and in a gap.
- Seller type: Services = 1,000 or more Draup deal records naming the seller, or deal records at least three times the accounts using its top product; Product = its top product on 1,000 or more accounts with fewer deal records than that; otherwise pick the side with more evidence and say why. The top product is the real product with the most accounts: skip Store, marketplace, app exchange and "(Generic Product)" rows. When both tests pass, Services wins when the deal records exceed the top product's accounts, otherwise Product; say so. A SELLER TYPE input overrides. Record both numbers in meta.seller_type_reason.
- Sister brands: a company Draup lists separately that the seller owns is counted with the seller (a brand or subsidiary the seller names as its own in its Draup description or offerings, or a get_account_id match whose name starts with the seller's name and whose description says it is part of the seller). Name it in meta.seller_type_reason and in each line that uses it. When unsure, do not merge and say so in a gap.
- Generic workloads: Project/Programs Management, Product Management, Account Management, the sales workloads (Inside Sales, Field & Channel Sales, Business Development), and marketing, advertising or staffing workloads. Agencies and staffing firms log these too, so a services seller never makes them grid rows.
- Rival providers (services): IT and business services firms other than the seller and its sister brands, including field and network services contractors, BPO and customer-experience firms, and a software vendor's own managed or professional services records. Advertising and media agencies, staffing firms, and software vendors' licence or product records are not rivals. Merge name variants of one firm (a brand, a regional unit, a renamed company) and list each merge in a gap. RIVALS adds named firms to watch; it never removes one.
- The seller's offering:
  Services: the seller's workloads with 10 or more of its deal records across the client's primary vertical, generic workloads left out, plus every workload named in OFFERING. Write the list and the vertical on Method.
  Product: the G2 sub-categories (exactly as Draup writes them) of the seller's products found with a usage index at the client or at any of the five peers, plus the sub-categories of the seller's top five real products by accounts using, plus any named in OFFERING. At most 25: the top five's sub-categories, OFFERING's, and those where a seller product runs at Medium or High at 2 or more peers always stay; fill the rest with those found at the most of the six companies, ties broken by presence at the client, then by the seller's best index there. Give each a plain short name ("CRM", "Marketing automation", "iPaaS"). Write the list on Method.
- Grid rows ("areas"):
  Services: every offering workload that appears in the client's deal records or in 3 or more peers' records, plus the client's ten biggest non-generic workloads by deal records where the seller has any deal record in the client's vertical. At most 18 rows; drop the smallest first, but never drop a row that a recent priority matches or that has 50 or more client postings in the HIRE months.
  Product: every offering sub-category where the client runs a product (any developer) or 2 or more peers do.
- The one count (services): deal records per workload at the client, all providers (get_deals_workloads_v3). Draup's provider counts at a client (get_deals_service_provider_v3 filtered by customer) equal the client's active engagements per provider, so engagements and deal records are one set of records seen two ways: use deal records as the single count, check the two against each other for the top three providers, and say what you found in a gap. Never add the two.
- Leader (services): for the client's ten biggest grid rows, the provider with the most records from get_deals_service_provider_v3 filtered by the client and that workload (exact). For other rows, estimate every provider's records, the seller's included, as active engagements times its workload share from the engagement table, summed, and mark the leader "est." (an inferred_link fact with the arithmetic in its note). On those rows the status compares the seller's estimate with the rivals' estimates. The seller's figure shown in the row is always its own deal records from the seller-filtered call.
- Products at the client (product): one row per product in the area with its developer and Draup's usage index (High, Medium, Low). Rows with no index are products Draup no longer detects: count them apart and leave them out of sizes. Rival products are rows whose developer is not the seller or a sister brand. RIVALS: named products or developers are always shown in the area's detail. Draup can carry odd rows: drop a row whose first evidence is before 2000, that has no developer, whose developer plainly does not make the product, or that is hardware filed under a software sub-category; count the dropped rows per company and name the rule and the counts in a gap. A "(Generic Product)" rival row counts like any other product.
- Usage rank: High 3, Medium 2, Low 1, none 0. The seller's best index in an area is its highest-ranked product there; a seller product with no index counts as none. The area's leader is the product with the highest index, ties broken by the latest last evidence date, then by name.
- Area workload (product): the Draup workload that the seller's rows in the sub-category are tagged with most often (from the workloads field of the stack rows; else the rival rows' most common tag). It is used for the area's postings and priority match. The mapping is an inferred_link fact; print it in meta.rules.lenses.
- Priority match: a client priority (get_account_priorities_v3) matches an area when its workloads include the area's workload, or (product) its title, description or linked tech names a product in the area. Recent per the PRIORITY window. A priority that matches more than three areas by workload alone keeps a match only in the areas whose name, workload or products its title or description names. Matches are inferred_link facts.
- Draup records, not value: usage index is Draup's evidence strength, not licences or spend. Deal records are counts, not money. Absence of a record is not proof of absence: a peer blank means "not in its top rows", say so.
- Sensitive (context only): layoffs, job cuts, restructuring, closures, divestitures, falling revenue, breaches, lawsuits, fines, investigations and personal matters may appear as context on the Grid or Peers tab, never in a play's title, move, why or first step, the outside_in lines or the Copy as email text.

=== STATUS, ROOM AND PLAYS (ours; print them on the page) ===
Status per area, first rule that matches:
  Services: Held = the seller has records and at least as many as any rival in the workload (on an estimated row, its estimate tops every rival's by more than 10%); Contested = the seller has records but a rival has more (or, on an estimated row, is within 10%); Open = rivals only; Peer gap = no records at the client and 3 or more of the five peers have records in the workload.
  Product (only products with a usage index count): Held = the seller's best product runs at least as high as any rival product, or only the seller's products have an index in the area; Contested = the seller has a product with an index but a rival runs higher; Open = rival products only (an undetected seller product counts as none); Peer gap = nothing at the client and 3 or more of the five peers run a product in the area.
Room: Held with room = services, the seller's records are under 40% of the workload's records; product, the seller's best index is below High.
Size: services, the workload's deal records at the client; product, the products in the area with a usage index. us_share: services, the seller's records over the workload's records (0 to 1); product, best usage rank over 3 (High 1, Medium 0.67, Low 0.33).
Candidates: every area that is not Held, plus Held areas with room. Kind: Upsell where the seller has a record (services) or a product with a usage index (product) in the area, Cross-sell where it does not.
Points (total out of 10, never below 0):
  Size at the client: 3 = top quarter of the live rows by size (rows with size above 0; the quarter rounded up, so at least one row), 2 = top half (rounded up), 1 = any other row, 0 = peer gap row.
  Peer proof: services, 3 = the seller has deal records in the workload at 3 or more of the five peers, 2 = at 2, 1 = at 1, or the workload is in the top quarter (rounded up) of the seller's offering by its deal records across the client's vertical; product, 3 = a seller product runs at Medium or High in the area at 3 or more peers, 2 = at 2, 1 = at 1; else 0.
  Priority fit: 2 = a recent client priority matches the area, 1 = an older one does, else 0.
  Momentum (relative to the client's overall change: the HIRE months' postings summed across the workloads in both years' top rows, against a year earlier): 2 = the client's postings in the workload (services) or the area workload (product) beat that overall change by 15 points or more, or the workload is new in the top rows with 10 or more postings; 1 = beat it by 0 to 15 points, or new in the top rows with fewer than 10, or (product) a product first evidenced in the area in ADDED; else 0. A workload under 10 postings in both years earns at most 1. Print the overall change in meta.rules.plays.
  Entrenchment: minus 1 when services, rivals won 3 or more deal records in the workload in AWARDS, more than the seller did; product, a rival product runs at High in the area.
Confidence: High 7 or more, Medium 5 or 6, Low 4 or under. Rank by points, then Upsell before Cross-sell (cheaper to win), then size. Pick up to eight plays: the top two of each kind where that many exist (when a kind has none, say so in a plays gap), then the best of the rest by rank, then re-rank. The top three go on the Map tab.
Moves (the play's move, by status):
  Services: Held "Extend the scope we run: propose taking over adjacent work in the workload, priced on outcomes."; Contested "Consolidate onto us: offer to absorb the leader's share of the workload alongside ours, with a transition plan."; Open "Enter through our footing: a proof of value in the workload, led by the team already on site."; Peer gap "Bring the peer pattern: show what peers outsource here and a starter scope."
  Product: Held "Deepen adoption: a usage review and an adoption programme to move use up a level."; Contested "Consolidate onto our platform: show the cost of running two, and a migration path from the rival."; Open "Land beside the rival: a pilot on one use case the rival does not serve well, with a path to replace."; Peer gap "Bring the peer pattern: show what peers run here and a starter package."
Titles: Held "Extend the [area] [Seller] already leads" (product "Deepen [area] use"); Contested "Take a bigger share of [area]" (product "Win [area] from [top rival product]"); Open "Enter [area] through the [Seller] team on site" (product "Land [area] beside [top rival product]"); Peer gap "Bring the peer pattern in [area]". Area names in lower case in prose except proper names and acronyms (AI, CRM, CPQ, DevOps, iPaaS).
who: "Client partner with the executive sponsor" for High confidence, else "Account owner". when: High "this quarter", Medium "next quarter", Low "watch".
why: the evidence chain in one sentence with markers: size and leader; the seller's footprint (upsell); the priority match; the postings trend. proof: the peers where the seller already does it, by name, with a marker, plus (services) its records across the vertical; when there is none, say "No [Seller] records in this workload at the five peers." (services) or "No [Seller] product at Medium or High in this area at the five peers." (product). first: one concrete first step in the seller's terms ending with a [[fill-in]] for what the team brings ("bring [[a costed scope extension]] to the client's infrastructure lead").

=== PEER RULE ===
PEERS given: use them in the order given (up to five). Blank: get_universe_companies_v3 {"view_name":"About Company","response_data":{"competitors":{"or":["<client exact>"]}},"pagination":{"limit":10,"offset":0}} gives the client's top competitors; keep companies with the client's primary vertical, a revenue figure and 100 or more active workflows, preferring those that share a sub-vertical with the client; drop the client's own subsidiaries, parents and sister units, and drop equipment, software or services vendors that sell to the client's industry rather than compete in it; take the five largest by revenue. When fewer than five are left, top up with get_universe_companies_v3 {"view_name":"About Company","response_data":{"primary_verticals":{"or":["<client primary vertical>"]},"hq_locations":{"or":["<client HQ>"]}},"pagination":{"limit":25,"offset":0}} (drop hq_locations if that returns fewer than five), the largest by revenue that are not the client or its units. Write the rule you used and what you dropped in meta.peers_rule.

=== DRAUP FILTER NOTES (follow them) ===
- get_account_id {"type":"universe","search_key":"<name or domain>"}: a domain returns exact matches with score 1; a name returns up to five. Take the parent company and keep its exact Draup name (the key field) and id: the exact name is the key for every companies, customers and service_providers filter. A domain can resolve to a subsidiary or a single brand: take the group. Wrong names return {} or 0 with no error. When a call returns 0 or empty unexpectedly, try one fix (the exact name, then the name as get_account_details_v3 writes it), then record a gap. When parallel calls time out or return Bad Gateway, run them a few at a time and retry once.
- get_account_details_v3 {"id":<id>}: primary vertical, sub-verticals, HQ, workforce, public or private, description.
- Financials: get_account_financials_v3 {"id":<client>} (revenue with currency, revenue_growth, itspend, concerned_year) and, for the client and all peers in one call, get_universe_companies_v3 {"view_name":"About Company","response_data":{"companies":{"or":[<client and peer exact names>]}},"pagination":{"limit":10,"offset":0}} (revenue and IT spend in USD millions with year, revenue_growth, workforce, active workflows). Write the client's own figures in the currency get_account_financials_v3 gives; the peer table uses the company view's USD for every row, the client's included, and a gap says so when the two currencies differ. Growth to one decimal with the year. When IT spend growth equals revenue growth exactly, Draup likely models it: say so in a gap.
- Group units: a client's units that Draup lists as separate companies (a telecom group's separately listed country operators, for example) are not in the client's deal records, engagements or stack. Name the ones you see in a gap; never add their records.
- Priorities: get_account_priorities_v3 {"id":<client>,"pagination":{"limit":50,"offset":0}}: keep id, title, the first two sentences of the description, workloads, business function, source type, publication date or source quarter, providers and tech named. One page is enough; say so if 50 came back.
- Hiring: talent_demand_visualize_workloads_v3 {"response_data":{"companies":{"or":["<client exact>"]}},"filters":{"job_post_date":{"min":"MM-DD-YYYY","max":"MM-DD-YYYY"}},"pagination":{"limit":100,"offset":0}} for the HIRE months and the same months a year earlier. One posting can carry several workloads, so rows do not add to a total: say so. Count each workload once (one figure per distinct workload name; never add rows). Peers (full read): the same for each peer, HIRE months only, limit 40. Digital products in postings: talent_demand_visualize_digital_products_v3 with the same company filter, HIRE months, limit 30. If a company filter returns {} try the name as get_account_details_v3 writes it once (an ampersand in a name has broken this filter: try the name without it), then record a gap.
- News: get_account_signals_v3 {"id":<client>,"response_data":{"categories":{"or":["Deals and Partnerships"]}},"filters":{"date_captured":{"min":"<NEWS start>","max":"<NEWS end>"}},"pagination":{"limit":50,"offset":0}}. The categories value is an object with an or-list: a plain list returns HTTP 400, and a key named signal_categories is ignored and returns the unfiltered feed. Keep id, date, title, source, the first 300 characters of the highlight; never keep links. Drop duplicate titles (count them) and rows whose headline and highlight never name the client. Mark seller true when the seller or a product of its is named in the headline or highlight (a photo credit or source name does not count). 50 rows back may be the cap: say so. News is context on the Grid detail and Method; it never sets a status or a point.
- Services footing: get_outsourcing_engagement_details_v3 {"id":<client>,"pagination":{"limit":500,"offset":0,"sortArray":[{"sortBy":"active_workflows_count","sortType":"DESC"},{"sortBy":"vendor_account","sortType":"ASC"}]}} (large: read it from the saved file) gives total_count (providers) and per vendor: active engagements, relationship type, workload mix as percentages. The seller's rank = 1 + the providers with more active engagements. When total_count is over 500, say in a gap how many providers the limit cut. Never keep engagement descriptions.
- Services deal records: get_deals_workloads_v3 {"response_data":{"customers":{"OR":["<client exact>"]}},"pagination":{"limit":50,"offset":0}} (all providers, by workload, all time); the same with "service_providers":{"OR":["<seller exact>"]} added, limit 30 (the seller's records by workload; add a sister brand in the same or-list); get_deals_service_provider_v3 {"response_data":{"customers":{"OR":["<client exact>"]}},"pagination":{"limit":25,"offset":0}} (records by provider: check it against the engagement table); for each of the ten biggest grid rows get_deals_service_provider_v3 with "workloads":{"OR":["<workload>"]} added, limit 5. A workload outside the client's top 50 has fewer records than the 50th: write "under [n]" and use the seller's own count as the size.
- Awards: deals_get_landing_data {"response_data":{"customers":{"OR":["<client exact>"]},"workloads":{"OR":[<the grid workloads>]}},"pagination":{"limit":80,"offset":0}} lists deal records newest first (without the workloads filter, pages fill with marketing and staffing records): keep records in AWARDS, per record month (YYYY-MM), provider, workloads, the first 200 characters of the description; page while 80 come back and the oldest is still in AWARDS, up to three pages. Give the newest month seen; the tool gives no total.
- Seller across the vertical (services): get_deals_workloads_v3 {"response_data":{"service_providers":{"OR":["<seller exact>"]},"primary_verticals":{"OR":["<client primary vertical>"]}},"pagination":{"limit":40,"offset":0}} (the offering) and get_deals_customer_v3 with the same filter, limit 25 (the seller's other clients in the vertical, named in proof). If primary_verticals returns {} try "verticals" once.
- Services peers, per peer: get_deals_workloads_v3 customers = the peer, limit 40 (what it outsources); the same plus the seller, limit 20 (what the seller does there); get_outsourcing_engagement_details_v3 {"id":<peer>,"response_data":{"vendor_accounts":{"OR":["<seller exact>"]}},"pagination":{"limit":5,"offset":0}} (the seller's engagements and relationship); and the unfiltered table with limit 3 (total_count and the top three providers). A filtered call can return total_count 1: take the provider count from the unfiltered call.
- Product footing: get_account_key_solution_offerings_v3 {"id":<seller>} (products with accounts using; skip "(Generic Product)", Store and marketplace rows); get_tech_stack_product_data for each of the top five products (sub-category, developer exactly as Draup spells it, such as "Corvane Software, Inc."). Seller rows at the client and each peer: get_account_tech_stack_products_v3 {"id":<company>,"response_data":{"tech_stack_developer_companies":{"or":["<developer as Draup spells it>"]}},"pagination":{"limit":500,"offset":0}} (one call; keep product, index, G2 sub-category, category, first and last evidence date, workloads). Rival rows: the same with "tech_stack_sub_categories":{"or":[<offering sub-categories>]} and "tech_stack_developer_companies":{"not":["<developer>"]}, limit 500 (client and each peer; keep product, developer, sub-category, index, first, last). Sub-category names must be spelled exactly as the stack rows write them (Draup writes "E-Commerce Platforms" and "Customer Data Platform (CDP) Software"): take them from rows you already hold, and when one returns nothing, check the spelling once. The first evidence dates decide what was added in ADDED; get_tech_stack_trend_v3 is not needed (it stops at 50 rows, about seven weeks). Draup refreshes evidence in batches, so many rows share one last-evidence date: never read a shared date as a product fading.
- A large client's stack and hiring can include a parent's or sister's countries: when rows name another group company or country unit, say so in a gap and keep them only when they are the client's.
- Some Draup text carries gendered pronouns: when you write about people, use their name or they, them, their.

=== THE STORY AND THE TABS ===
Masthead: "Expansion whitespace map", the seller at the client, the headline, the read, six KPI tiles, the grid graphic. 1 Map. 2 Grid. 3 Peers. 4 Plays. 5 Fact ledger. Then Method & gaps.

=== PHASE 0: RESOLVE ===
1. Seller: get_account_id; exact name and id; get_account_details_v3. Seller type: get_deals_service_provider_v3 {"response_data":{"service_providers":{"OR":["<seller exact>"]}},"pagination":{"limit":5,"offset":0}} (keep the row whose name equals the seller's; a product company usually returns {}: that is a zero, not a wrong name) and get_account_key_solution_offerings_v3 {"id":<seller id>}. Apply the rule. Note any sister brand.
2. Client: get_account_id (by domain when given) and get_account_details_v3; exact name, id, primary vertical, HQ.
3. Peers: by the peer rule; get_account_id for each named peer. One resolution line per company (exact name, id, how resolved).
4. The windows, the mode, and the seller inputs: OFFERING, RIVALS and each WHAT WE HOLD line become seller_input facts, as given.

=== PHASE 1: READ THE CLIENT ===
In this order, saving as you go: financials; priorities; hiring now and a year earlier; digital products; news. Then services: the engagement table; deal records by workload (all, then the seller's); records by provider; the seller across the vertical (workloads and customers); then fix the grid rows and run the leader calls for the ten biggest; awards. Or product: the seller's offerings and product data; the seller's rows at the client; the offering sub-categories (once the peers' seller rows are in, Phase 2); the rival rows. Keep a running count of calls.

=== PHASE 2: READ THE PEERS ===
The company view for the client and the peers in one call. Then per peer: services, the four calls in the notes; product, the seller rows and the rival rows. Full read: each peer's hiring, HIRE months only. Product: fix the offering sub-categories after the seller rows of all six companies are in, then read the client's and peers' rival rows.

=== PHASE 3: STATUS AND POINTS ===
Build the areas with code where you can: size, size_lab, us, us_share, leader, records, peers_buy (of the five, how many buy in the area: services, records in the peer's top 40 workloads; product, a product with an index), peers_us (services, the seller has records there; product, a seller product at Medium or High), hiring, status, room, and the detail. Then the candidates, their points by the printed table (with the value that set each), confidence, rank and the pick of up to eight. Check that every status follows its rule and every total equals the sum of its points (floored at 0).

=== PHASE 4: BUILD THE PAGE TEXT ===
1. areas (biggest first; ids a1, a2, ... in that order): {id, name (the workload or sub-category exactly as Draup writes it), short (at most 14 characters: the tiles cut longer names), size, size_lab ("{{f12|153 deal records}}" or "{{f82|11 products}}"), status, room, us ("{{f20|15 records of 153 (39%)}}" or "{{f30|Corvane Flow High +2}}" or "None"), us_share, leader ("{{f21|Orvex Systems 52}}", "{{f22|Halvard Group 6 est.}}", "{{f31|Pellucid Edge High}}" or "None"), records (services: "{{f39|153 all time}}; {{f40|12 since Dec 2025 (top provider Orvex Systems 5)}}"; product: "{{f41|2 first seen since Dec 2025}}" or "none first seen since Dec 2025"), peers_buy, peers_us, hiring ("Cloud {{f50|up 22% to 184}}", "{{f50|down 31% to 42}}", "{{f50|18, new in the top rows}}" or ""). Every figure in these fields sits inside its marker, including shares, "+2" and counts in brackets, detail {who [[name, value as a string, is_seller]] (up to six providers or products, the seller included when present), recent [up to three lines: an award with month and provider, or a product added with its date], proof [lines: where the seller does this at peers; its records across the vertical; how many peers buy it], priority [the newest matching priority, its title in quotes and date], note (one line, or "")}}.
2. meta.headline: "[Seller] holds [n] of [N] [workloads|areas] of its offering at [Client short][, qualifier]; the biggest open space is [area] ([size_lab], [leader] leads), and the top play is [kind in lower case] in [area]." The biggest open space is the Open area with the largest size; when there is none, the largest Contested area ("the biggest space it does not lead is ..."); when there is neither, leave that clause out. The qualifier is optional and states a fact from the grid ("each on 15 records or fewer", "with CRM and marketing automation at High use"). meta.read: two sentences on where the seller's weight sits, who holds the big estates and where the proof for a cross-sell comes from, with markers on every figure.
3. meta.kpis (six): services ["Providers at [Client short]", total_count, "with active engagements"], ["[Seller]", "[records] · #[rank]", "deal records, rank"], ["Held", n, "of [N] workloads"], ["Contested", n, "we are there, a rival leads"], ["Open + peer gap", n, "rivals only or nothing"], ["Top play", the area's short, "[kind], [pts]/10"]; product ["[Seller] products", n, "best index [index]"], ["Rival products", n, "in our areas, with an index"], then Held, Contested, Open + peer gap and Top play as above with "areas".
4. meta.footing: one line with markers: services "[Seller] has {{..|39 active engagements, rank 7 of 173}} at [Client], as [relationship type]. Its deal records sit in [the top workloads with counts], [and the awards in AWARDS]."; product "[Seller] runs {{..|[n] products}} at [Client], [m] at Medium or High; [the best ones with index]."
5. map: question "What does [Client short] buy from [Seller], what does it buy from others, and what do its peers buy that it doesn't?"; scope "[N] [workloads|areas] in [Seller]'s offering, by who holds them at [Client short] today. [Deal records|Stack data] from Draup; status and plays from our printed rules."; top_ids (the top three play ids); outside_line "Draup sees [Client short] from the outside, through [deal records, engagements|stack evidence], postings and priorities."; outside_in (three lines naming what the team adds: contract values and renewal dates for what the seller runs; delivery health and the sponsor's view; which rival contracts or licences come up and when); read (two or three lines: our reading, markers on figures); used_text.
6. grid: question "Who holds each [workload|area] at [Client short]"; scope (what the count is and what the peers columns count); read (two lines); used_text.
7. peers: question "What do [Client short]'s peers buy that it doesn't?"; scope; rows (the client first, then the peers: name, short, client true or false, revenue, growth, itspend, base (services: providers with active engagements; product: products in the seller's areas with an index), us ("Yes, 8 engagements" or "Yes, 5 products" or "No"), depth (services: the seller's top workloads there; product: the seller's best products and index), all with markers where they state Draup figures); matrix {cols: [client short, peer shorts], rows: [{area_id, cells: [{v (the short figure: a record count, or "H", "M", "L", or "" for nothing), buy, us}]}]}; gap_list (one line per Peer gap area: which peers buy it, with a marker; when there is none, one line saying no area is bought by three or more peers but not by the client); proof_list (one line per area where the seller does the work at 2 or more peers and is absent or lower at the client: "**[area]**: [Seller] at [peers] ...; none at [Client short]."); hiring {headers ["Workload", "[Client short] now", "[Client short] a year ago", peer shorts], rows (services: AI & data science, data engineering, cloud, cybersecurity, DevOps; product: the area workloads of the six largest areas), num (the numeric column indexes), note (the windows and, with a marker, the client's top digital products in postings)}; read; used_text.
8. plays: question "Where to push next, ranked"; scope "Candidates: every [workload|area] [Seller] does not hold, plus held ones with room. Up to eight plays, at least two of each kind."; items [{id (p1 ...), rank, kind, area_id, area, title, move, why, proof, first, who, when, conf, pts, points {size, peer, prio, mom, ent}}]; read (two lines: what the confidence spread says and upsell against cross-sell); used_text "all of the above, scored by the printed points table".
9. takeaways: two or three short lines each for map, grid, peers, plays (no markers; numbers only when they are counts of areas, peers or plays, or points).
10. meta.status_rules {Held, Contested, Open, Peer gap} (the rule for the seller type); meta.play_rules [[factor, 3, 2, 1, 0]] (the points table for the seller type, five rows: Size at the client, Peer proof, Priority fit, Momentum, Entrenchment, with "" where a level does not exist); meta.rules {status, plays, confidence, lenses (what one row counts, how leaders are found, and for product the area-to-workload mapping), records, peers, datause ("Internal only: the page is about the client and is written for the account team. Nothing on it is sent, and contract values, wallet share in money, renewal dates and delivery health are the team's.")}; meta.offering {name, given, source}; meta.peers_rule; meta.windows; meta.resolution; meta.gaps; meta.calls.

=== PHASE 5: LEDGER AND CHECK ===
Write every fact the page uses as a ledger row: id, statement (start with the area or company: "Cybersecurity: deal records at Larkfield Bank, all providers"), value, tool, record (the call and filter, e.g. "get_deals_workloads_v3, customers = Larkfield Bank plc, limit 50"), asof (RUN DATE, or the record's date), status, note. One row per figure, name or date in prose, per estimated leader (inferred_link), per status count, per priority match, per seller input.
Claim check: every {{id| marker resolves to a ledger row; every digit in these fields sits inside a marker. Run it as a leftover-digit scan with code: strip every {{id|...}} marker and [[fill-in]] from each field, list every digit left, then fix each hit or confirm it is exempt. The fields: area size_lab, us, leader, records, hiring and detail lines, meta.footing, meta.read, map, grid, peers and plays read lines, peer rows, gap and proof lists, and each play's why and proof. Exempt: the headline's counts of areas, KPI tiles, takeaways, titles, rule text and the rule constants a line quotes (40%, 15%, 3 or more peers, 10 records), points and confidence, status counts, area shorts, dates written as words ("since Dec 2025", "first seen Mar 2026"), years standing alone as labels, "top N", points written "N/10", quoted priority titles, and [[fill-ins]].
Status and points check: recompute every status, room, total, confidence, rank and the pick from the areas with code; check that us_share is between 0 and 1 and that sizes sort the areas.
Sensitive check: no play title, move, why or first step, no outside_in line and nothing in the Copy as email text names a layoff, job cut, restructuring, closure, divestiture, revenue fall, lawsuit, fine, breach or exit; meta.rules.datause says internal.
Structure check: the page's main script tag is closed (a browser never runs an unclosed script, though some test engines do).
Fix before rendering.

=== DATA RULES AND GAPS ===
- Every number equals what Draup returned, what the seller gave, or what you computed from Draup records by a printed rule. Write money in the currency Draup gives, as $21.4bn or GBP 18,050m with the year; growth to one decimal with its year.
- WHAT WE HOLD: when the team's list and Draup differ (a tower the team runs that Draup shows no record for, or the other way round), show both in the area's detail note and keep Draup's figure for the status; add a gap.
- Never fill a gap with a guess: null, "" or [] plus a line in meta.gaps {tab, text} (tab: map, grid, peers, plays, ledger, method). Always include gaps for: the mode; inline results trimmed; group units Draup lists separately; providers cut by the engagement limit; the client's overall hiring change used for momentum; a play kind with no candidates; the engagement and deal record check (services); leaders estimated (services); awards pages capped and the newest month; peer counts limited to top rows (a blank is not a proven zero); peers chosen by rule and what was dropped; odd stack rows left out and usage index as evidence (product); sub-category spellings fixed (product); a parent's or sister's evidence mixed in; companies with no hiring data; IT spend modelled; news that adds nothing; anything skipped for budget; no contract values, wallet share in money, renewal dates or delivery health in Draup.
- Markers render in prose fields only. Never in titles, labels, KPI tiles, the matrix cells, rule text, resolution lines, gaps or calls.
- Name companies as Draup lists them (shorten "Inc.", "plc", "Corporation", "S.A."); give the client and each peer a short form for prose. Never use he, she, him, her, his or hers anywhere; never use em or en dashes (use a minus sign for negative figures). No links. No hype.
- Call budget: about 45 to 65 calls in a full read (services: about 6 for the seller and client, 5 client reads, 7 to 9 footprint and vertical calls, 10 leader calls, 1 to 3 award pages, 1 company view, 4 per peer, 5 peer hiring; product: about 6 for the seller and client plus 5 product data calls, 5 client reads, 2 stack calls per company, 1 company view, 5 peer hiring). Near the budget, skip in this order: peer hiring, award pages beyond the first, leader calls beyond the top six (estimate the rest), digital products, news. Name what you skipped in a method gap.
- Record every Draup call in meta.calls as {n, tool, params (short), result (short)}.

=== DATA BLOCK ===
One JSON object. The renderer also reads optional fields that other maps use (scan, verticals, region, firms): leave them out.
{
 "meta": {"page_title" ("[Seller] at [Client]: expansion whitespace"), "sample": false (always false in a real run; the page then reads "Internal only · nothing sent"), "seller", "seller_id", "seller_key", "seller_type": "services|product", "seller_type_given": bool, "seller_type_reason", "client": {"name","short","id","key","vertical","hq"}, "offering": {"name","given","source"}, "built": "RUN DATE", "windows": {"now","awards","hiring","signals","added"} (each value starts with its label), "headline", "read", "kpis": [["label","value","note"]] (six), "footing", "status_rules": {"Held","Contested","Open","Peer gap"}, "play_rules": [["factor","3","2","1","0"]], "rules": {"status","plays","confidence","lenses","records","peers","datause"}, "peers_rule", "resolution": [lines], "gaps": [{"tab","text"}], "calls": [{"n","tool","params","result"}]},
 "areas": [{"id","name","short","size","size_lab","status": "Held|Contested|Open|Peer gap","room","us","us_share","leader","records","peers_buy","peers_us","hiring","detail": {"who": [["name","value",bool]],"recent": [],"proof": [],"priority": [],"note"}}],
 "map": {"question","scope","top_ids": [],"outside_line","outside_in": [],"read": [],"used_text"},
 "grid": {"question","scope","read": [],"used_text"},
 "peers": {"question","scope","rows": [{"name","short","client","revenue","growth","itspend","base","us","depth"}],"matrix": {"cols": [],"rows": [{"area_id","cells": [{"v","buy","us"}]}]},"gap_list": [],"proof_list": [],"hiring": {"headers": [],"rows": [[]],"num": [],"note"},"read": [],"used_text"},
 "plays": {"question","scope","items": [{"id","rank","kind": "Upsell|Cross-sell","area_id","area","title","move","why","proof","first","who","when","conf": "High|Medium|Low","pts","points": {"size","peer","prio","mom","ent"}}],"read": [],"used_text"},
 "takeaways": {"map": [],"grid": [],"peers": [],"plays": []},
 "facts": [{"id","statement","value","tool","record","asof","status": "draup|inferred_link|seller_input","note"}]
}

=== RENDERING ===
If the chat includes the Draup expansion whitespace renderer file (expansion-whitespace-renderer.html): replace __TITLE__ with meta.page_title (HTML-escaped: & becomes &amp;) and __DATA__ with the JSON (escape every "</" as "<\/"), and publish that file unchanged otherwise. The renderer draws every tab from the data (the grid graphic, the status strip, the grid table with filters and row detail, the peer table and matrix, the hiring table, the play cards with points, Copy as email, the ledger with its claim check) and turns the markers into highlights. Then skip the page spec below.
Otherwise write the page yourself: put the JSON in <script id="data" type="application/json"> and draw every panel from it with plain JavaScript (no external chart or UI libraries), so the words and numbers on the page are exactly those in the data. Close every script tag. Turn {{id|words}} into <mark> elements with a tooltip (statement, value, tool, record, as of) that jump to the ledger row on double-click (seller_input facts in a dotted underline instead of the highlight), [[x]] into a grey mono chip "[x]", and **x** into bold.

=== PAGE SPEC ===
Title meta.page_title. Max content width 1200px; works from 360px; light and dark mode.
A. MASTHEAD (dark band): slug line in mono caps "Expansion whitespace map · [Seller] at [Client short]" with chips for seller type and "Internal only · nothing sent"; "[Seller] at [meta.client.name]: expansion whitespace" very large; the headline in italic serif; the read; six KPI tiles; beside the title a canvas grid graphic: one tile per area, its area proportional to size (peer gap areas a small fixed tile with a dashed edge), coloured by status, with the seller's share drawn as a fill from the bottom (us_share), the short name inside when it fits, and the top three plays' areas pulsing softly (the status colours are named by the KPI tiles and the status strip, so the graphic carries no legend); reduced motion respected (no pulse).
B. STORY RAIL: one step per tab; clicking opens the tab; scrolls sideways on phones.
C. TAB BAR: sticky, real tabs (role="tablist", one panel visible at a time, arrow keys move between tabs, each deep-linkable by #id). Each panel opens with "Step N", the question, one line of scope and the tab's takeaways; blocks sit in a two-column grid stacking under 900px; "Our reading" lines follow; gaps tagged to the tab show in a "Draup data gaps on this tab" callout; it ends with a mono line "Draup data used: [used_text]".
D. TAB CONTENT
1 Map: the headline; the status strip (every area as a tile in status order Held, Contested, Open, Peer gap, each with its short name and size; clicking opens the area's detail); counts by status; the top three plays (rank, kind, title, points, confidence, when); our footing line; the outside-in box (outside_line and outside_in); Copy as email (plain text for the account team, internal: subject "Expansion whitespace map: [Seller] at [Client] (internal)"; the body is the built line, the headline, the footing, every area grouped by status (Held, Contested, Open, Peer gap) with its us and leader, and every play with its kind, area, points, move, why, proof and first step (who, when), ending with one line that it is internal and nothing was sent; markers stripped, fill-ins kept as [x]).
2 Grid: filter buttons by status; the table: area (name and short), size, [Seller] (us, with a share bar), leader, records, peers buy (of 5), peers with [Seller] (of 5), hiring, status pill (with "room" when Held with room); clicking a row opens its detail below it (who works or runs there as a list with the seller marked, recent, proof, priority, note).
3 Peers: the peer table (client row marked); the matrix (rows = areas, columns = the client then the peers; each cell shows v, filled when the company buys, with a ring when the seller is there; a legend); the two lists side by side ("Peers buy, [Client short] doesn't" and "We do it at peers, not here"); the AI and digital hiring table and its note.
4 Plays: filter buttons by kind; one card per play in rank order: rank, kind chip, title, confidence pill, points as five small bars (size 3, peer 3, priority 2, momentum 2, entrenchment minus 1) and the total out of 10, move, why, proof, first step, who and when; then the points table.
5 Fact ledger: tiles (facts by status, highlights on the page, Pass or Fail claim check); a status filter; the table, each row an anchor the highlights jump to.
ref Method & gaps: seller with id and Draup name; seller type and the decision; the client; the offering; the peer rule; the five windows; the status rules; the points table; the rules list; resolution lines; gaps by tab; every call; a sources line ("Draup for Sales connector, [n] calls; no web pages opened; nothing sent").
Charts: inline SVG or canvas only; a legend whenever colours carry meaning; tooltips on every tile, bar and cell; aria-labels; tabular numbers. Use class names that cannot collide with the layout's own.

=== DESIGN SYSTEM (use exactly) ===
Fonts: Archivo (display and body), IBM Plex Mono (eyebrows, chips, labels, dates, sources), Newsreader italic (headline), with system fallbacks.
Light tokens: --bg #ecf0f3; --surface #fbfcfd; --surface-2 #e1e7ec; --ink #10171e; --ink-2 #364552; --muted #5b6a77; --rule #cfd8df; --grid #dde4ea; --accent #1f5f9e; --accent-soft #dbe7f2; --part #22766c; --heat #a4560f; --good #2f7d4f; --band #10233a; --band-ink #e8f0f7; --band-muted #9fb3c6; --band-line #2c4663.
Dark tokens (prefers-color-scheme: dark unless data-theme="light", and [data-theme="dark"]): --bg #0d1217; --surface #141b22; --surface-2 #1b242d; --ink #e5ecf2; --ink-2 #b6c3cf; --muted #8d9cab; --rule #29353f; --grid #212b35; --accent #5d9ad6; --accent-soft #17293a; --part #5cc0b2; --heat #e39b4c; --good #6cc08f; --band #0a1621; --band-ink #e5ecf2; --band-muted #8ea3b6; --band-line #1f3349.
Statuses: Held green (rgb 108,192,143 on the band; --good on surfaces), Contested orange (rgb 238,138,82), Open blue (rgb 111,161,240), Peer gap violet (rgb 169,139,240). Confidence: High --good, Medium --heat, Low --muted. Usage index: High --accent, Medium a mid blue, Low a pale blue-grey.
Fact highlight: background linear-gradient(transparent 58%, a soft amber 58%), 1.5px bottom border in amber, cursor help; seller_input facts a dotted --part underline.
Type: title clamp(1.9rem, 4.6vw, 3.4rem), weight 800, font-stretch 72%. Tab questions 1.75rem, weight 750. KPI values 1.9rem, weight 800, tabular numbers. Eyebrows and chips: mono, 0.58 to 0.72rem, uppercase, letter-spacing 0.05 to 0.09em. Body 0.95rem, line-height 1.55, prose max 70 characters wide. Chips 3px radius; cards 6px radius with 1px rules; tables with mono uppercase headers on --surface-2 and horizontal scroll on small screens; respect prefers-reduced-motion.

=== FINAL CHECK BEFORE YOU PUBLISH ===
- Seller, seller type, sister brands, the client, the five peers (and the rule that chose them), the windows and the mode resolved and shown on Method, with the exact Draup names that returned data.
- Every area's status follows the printed rule; every play's points follow the table and carry the value that set them; totals, confidence, ranks and the pick recompute.
- Services: one count (deal records); the engagement check is reported; estimated leaders are marked est. and compared on estimates for every provider. Product: usage index is evidence, not licences; status and kind count only products with an index; undetected products are counted apart; odd rows dropped by the printed rule; sub-category spellings are exact.
- Momentum is relative to the client's overall hiring change, and a priority that matches more than three areas by workload alone counts only where its text names the work.
- Peer blanks are described as "not in the top rows", never as zero.
- Plays, outside-in lines and the email carry nothing sensitive; the page says internal only.
- Every {{id| marker resolves; the leftover-digit scan finds nothing outside the exemptions; the claim, status, sensitive and structure checks pass.
- No em or en dashes, no he, she, him, her, his or hers, no links, nothing invented.
````

### Chat version

```text
Act as my account-expansion strategist. Use Draup for Sales for every fact. Don't use outside knowledge unless I ask, and label it if you do.

INPUTS (edit these)
- Company: [website, e.g. adatum.com]
- Current footprint: [where we sell today, by function or workload, e.g. IT – data engineering and BI — or my saved account notes]
- What I sell: [one line, e.g. data and analytics services — skip if you ran the start-here prompt]

CONTEXT (why this matters)
Worth pursuing: leaders talk about it, hire for it and buy it outside.

STEPS
1. Find [Company] by website (no match: retry once by name, show match and score) and confirm the parent, not a subsidiary; if unsure, ask me.
2. Pull the grouped key priorities (up to 3 per function, with quarter), not the full list, which is too large.
3. Pull 12-month hiring by function (top 15), last 5 full months vs the 5 before.
4. Pull outsourced workloads (types of work, e.g. Data Engineering) by deal count (top 20), mapped to functions, plus active engagements per function; if a function returns zero, retry Draup's other name (R&D for ER&D).
5. Score each function 0–3 (editable default): +1 for an earnings-call priority in the last two fiscal quarters, +1 for Rising hiring or postings in the top third of functions, +1 for 20+ deals in its workloads. Mark Covered if it matches [Current footprint].
6. Keep uncovered functions that fit [What I sell]; for the top 2, pull leaders filtered by function and matching workloads (one page of 10 each).
7. Pull the most important 90-day news item touching a top function.

OUTPUT
- Bottom line: 2 sentences — the best uncovered function and what it means for [What I sell].
- Recommended next step: a named person (name, full title) who owns the top function, the action this week and the dated why-now (or say none).
- Table "Top 3 whitespace functions": Function | Score | Why now (dated priority or hiring fact) | Leader (name, title).
- Table "Function heat map" (up to 10): Function | Latest priority (quarter) | Postings and trend | Engagements | Score (Covered?).
- "Bridge": per top function, how [Current footprint] gets us in the room (shared data, leader or programme).
- Detail: who owns each top function (Name | Full title | Location | Years in title, up to 5) and incumbent providers.
- Gaps: what Draup lacked; ask in discovery.

RULES
- Catch-all workloads (Account Management, Project/Programs Management) never score a function.
- Don't recommend a function whose only signal is outsourcing to agencies or staffing firms.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Date and source every fact (headline for news); gaps are "Not in Draup", never filled from memory.
- Quarter and year labels follow the company's fiscal calendar and can run ahead of the calendar year; say so when they do.
- Active engagements (Draup-derived) are estimates, not contracts; rank providers by them and never quote outsourced headcount.
- If [Company] sells technology or services, drop priorities, news and hiring about its own offerings before choosing an angle; never pitch it its own category.
- News: a question search plus the company feed (deals, M&A, executive moves, layoffs), company as actor. Drop stock chatter, charity, awards, political commentary, passing mentions, look-alikes and re-dated stories unless they bear on What I sell. Conflicting names or numbers: say so, repeat neither; single-source figures are unverified.
- People: pick by full profile title, not rank; check it fits the function (Draup names: IT, Sales & Marketing); flag subsidiary or branch staff. No C-level, EVP or "Head of"? Pull the next page of 10 in the function once for Chief, EVP, CIO or "Head of" titles. Mark "verify" any C-level profile whose tenure or past employers don't fit the parent; keep it out of drafted copy. Several share a title? Ask. No personal contact details. End any list of people with one line: profiles found in the function, pages read, and how many were dropped and why.
- Phone-first: Bottom line and next step first; max 2 tables up front (5 columns, 10 rows); about 450 words above Detail, tables included.
```

### Quick version

```text
Score every business function at [Company] on priorities, 12-month hiring and outsourced work. Lead with the top 3 uncovered functions for [What I sell] and the named leader to approach, with a dated why-now.
```

### Follow-ups

- For [Function], map the full buying committee.
- Which providers already work in [Function] and how deep are they?
- Draft a 100-word email from our current sponsor introducing us to the [Function] leader.
- Run “Strategic account plan” on this client, using the top plays as growth goals.

### Tips

- Be specific about what you already hold at the client (What we hold on the page, Current footprint in the chat version): name contracts, towers, workloads or products.
- On the page version, name up to three rivals you meet at the client in Rivals. Each one is always shown in its area's detail, and Draup still finds the others.

## Map a customer's units, sites and leaders

- **id:** `expand-account-map`
- **What you get:** A one-page map of a customer: business units and regions with growth, key sites, the units and brands its leaders sit in and recent acquisitions, marked Ours, Adjacent or Open, with the top white space and who leads it.
- **Use it when:** At the start of an account plan, or when you inherit a large customer.
- **Team and stage:** AM & CS › Expansion; Sales › Account research; AM & CS › Onboarding & handover
- **Format:** Chat answer (any AI)
- **Best for:** Account & Customer Success Manager, Account Executive, Sales Leader & RevOps, Services, SI & Staffing Seller
- **Time:** 4–6 min
- **Inputs:** Company (e.g. litwareinc.com); What I sell (e.g. supply-chain analytics software); Where we are today (optional) (e.g. industrial products unit, North America (optional))

### Detailed prompt

```text
Act as my strategic account planner. Use Draup for Sales for every fact. Don't use outside knowledge unless I ask, and label it if you do.

INPUTS (edit these)
- Company: [website, e.g. litwareinc.com]
- What I sell: [one line, e.g. supply-chain analytics software — skip if you ran the start-here prompt]
- Where we are today (optional): [units or regions we serve, e.g. industrial products unit, North America]

CONTEXT (why this matters)
Large customers buy in pieces, each with its own budget.

STEPS
1. Find [Company] by website (no match: retry once by name, show match and score) and confirm the parent, not a subsidiary; if unsure, ask me.
2. Pull the profile (HQ, workforce, industries) and revenue by business unit (share, growth).
3. Pull revenue by region, latest year; compute growth from amounts.
4. Locations: key locations for the function closest to [What I sell] (one row per metro, 15 rows), plus all-function rows limited to HQ Location and to GCC Locations. Group by metro (functions, 12-month postings, tags); keep the HQ, top metros and every capability centre.
5. Pull one page of top leaders and one page of 10 in the function closest to [What I sell]; note each one's unit or brand from their profile employer.
6. Pull 3-year acquisitions and the most important 90-day news item where [Company] is the actor.
7. Mark each unit, region and site Ours ([Where we are today]), Adjacent (same unit or region) or Open.

OUTPUT
- Bottom line: 2 sentences — where the room to grow is and what it means for me.
- Recommended next step: a named person (name, full title) who leads the biggest open area, the action this week and the dated why-now (or say none).
- Table "White space" (top 3): Area | Fact behind it | Who leads it | Status.
- Table "Where to sell" (up to 10): Unit, region or site | Share or postings | Growth | Status.
- "Units and brands in the leadership": up to 5 bullets; flag subsidiaries and possibly sold or spun-off brands.
- Detail: account shape (HQ, workforce, revenue, industries), all units, regions and sites, acquisitions (Date | Company | Why bought).
- Gaps: what Draup lacked; ask in discovery.

RULES
- A unit seen only in leaders' profiles is "seen in leadership", not confirmed.
- Empty unit or region revenue: say so; don't infer from news. Two or fewer units: say so and use units and brands seen in leadership as the unit list.
- Flag acquisition rows whose fields look shifted.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Date and source every fact (headline for news); gaps are "Not in Draup", never filled from memory.
- Quarter and year labels follow the company's fiscal calendar and can run ahead of the calendar year; say so when they do.
- Check for divestments before calling a regional drop a cut.
- The acquisitions table can miss deals; check M&A news too.
- Site headcount is indicative; lean on postings.
- News: a question search plus the company feed (deals, M&A, executive moves, layoffs), company as actor. Drop stock chatter, charity, awards, political commentary, passing mentions, look-alikes and re-dated stories unless they bear on What I sell. Conflicting names or numbers: say so, repeat neither; single-source figures are unverified.
- People (professional information only): pick by full profile title, not rank; check it fits the function (Draup names: IT, Sales & Marketing); flag subsidiary or branch staff. No C-level, EVP or "Head of"? Pull the next page of 10 in the function once for Chief, EVP, CIO or "Head of" titles. Mark "verify" any C-level profile whose tenure or past employers don't fit the parent; keep it out of drafted copy. Several share a title? Ask. No personal contact details. End any list of people with one line: profiles found in the function, pages read, and how many were dropped and why. Never show or use the demographic fields (gender, ethnicity, age), emails, phones or social links some profiles carry.
- If [Company] sells technology or services, drop priorities, news and hiring about its own offerings before choosing an angle; never pitch it its own category.
- Phone-first: Bottom line and next step first; max 2 tables up front (5 columns, 10 rows); about 450 words above Detail, tables included.
```

### Quick version

```text
Map [Company] on one page. Lead with the 3 biggest open areas for [What I sell] and a named leader to approach. Show units, regions and top sites with growth, marked Ours, Adjacent or Open, and recent acquisitions.
```

### Follow-ups

- For the biggest Open unit, map the buying committee.
- Where are they hiring fastest in the function closest to what I sell?
- Turn the white space into 3 expansion plays with a first email each.

### Tips

- Fill in Where we are today (or save account notes in the start-here prompt); the Ours, Adjacent and Open labels are what make the map useful.
- Leaders' profile employers often reveal brands and units the revenue split hides.

## Cross-sell from their adjacent stack

- **id:** `expand-adjacent-tech`
- **What you get:** The tools a customer runs next to what you already sell them, graded Active, Thin or Fading and rated for incumbent strength, with the priorities and job ads that justify a cross-sell, up to 3 plays and the named owner to pitch.
- **Use it when:** You have a product installed and want to sell the next one, or attach a service to it.
- **Team and stage:** AM & CS › Expansion
- **Format:** Chat answer (any AI)
- **Best for:** Account & Customer Success Manager, Account Executive, Presales & Solutions
- **Time:** 4–6 min
- **Inputs:** Company (e.g. relecloud.com); What we already sell them (e.g. our data integration platform (or my saved account notes)); Adjacent areas (optional) (e.g. Data Governance Software, Data Quality Software (optional)); What I sell (e.g. data governance and quality platform)

### Detailed prompt

```text
Act as my cross-sell strategist for a software account team. Use Draup for Sales for every fact. Don't use outside knowledge unless I ask, and label it if you do.

INPUTS (edit these)
- Company: [website, e.g. relecloud.com]
- What we already sell them: [e.g. our data integration platform]
- Adjacent areas (optional): [1–3 software categories, e.g. Data Governance Software; blank = the 2–3 next to what we sell]
- What I sell: [one line, e.g. data governance and quality platform — skip if you ran the start-here prompt]

CONTEXT (why this matters)
Expand next door to a working install, where no strong incumbent locks the area.

STEPS
1. Find [Company] by website (no match: retry once by name, show match and score) and confirm the parent, not a subsidiary; if unsure, ask me.
2. Confirm our install: check the stack for that product or maker (strength, last seen); if not detected, say so.
3. Pull the stack in [Adjacent areas], up to 40 rows each; if one returns nothing, retry the closest Draup category and say which.
4. Rate each tool: Red (High) or Amber (Medium) if seen in 90 days; Green if Low, or "fading" (no strength, or last seen over 90 days ago). Drop obvious misfilings.
5. Pull up to 5 priorities in the adjacent workloads; keep those about the area.
6. Pull the top 15 job-ad skills for the matching workload (12 months).
7. Owner and trigger: from one page of 10 executives in the matching workload or function, the 3 best-fitting titles; and the most important 90-day news item.
8. Build up to 3 plays: Replace (Green incumbent), Consolidate (3+ overlapping tools) or Complement (Red incumbent).

OUTPUT
- Bottom line: 2 sentences — open or locked, and the best play for us.
- Recommended next step: a named person (name, full title) who owns the adjacent area, the action this week and the dated why-now (or say none).
- Table "Cross-sell plays" (up to 3): Play | Target tools | Evidence (dated) | Opening line (25 words max).
- Table "Adjacent landscape" (top 10): Product | Maker | Strength, last seen | Rating.
- One line on our install; "Incumbents to respect": coexist or compete.
- Detail: the full landscape and why-now evidence (priorities, skills).
- Gaps: what Draup lacked; ask in discovery.

RULES
- Red means locked: complement it. Low-only tools don't count as an incumbent; say so.
- A product first seen in 12 months and already Medium or High is a fresh choice: complement it.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Date and source every fact (headline for news); gaps are "Not in Draup", never filled from memory.
- Trust usage strength and last-seen date, not confidence scores or "Generic" rows; a date shared by many rows is a refresh. A rival counts only at High or Medium usage; say you ignored Low. Say "fading", never "dropped".
- Quarter and year labels follow the company's fiscal calendar and can run ahead of the calendar year; say so when they do.
- News: a question search plus the company feed (deals, M&A, executive moves, layoffs), company as actor. Drop stock chatter, charity, awards, political commentary, passing mentions, look-alikes and re-dated stories unless they bear on What I sell. Conflicting names or numbers: say so, repeat neither; single-source figures are unverified.
- People: pick by full profile title, not rank; check it fits the function (Draup names: IT, Sales & Marketing); flag subsidiary or branch staff. No C-level, EVP or "Head of"? Pull the next page of 10 in the function once for Chief, EVP, CIO or "Head of" titles. Mark "verify" any C-level profile whose tenure or past employers don't fit the parent; keep it out of drafted copy. Several share a title? Ask. Professional information only. Never show or use the demographic fields (gender, ethnicity, age), emails, phones or social links some profiles carry. End any list of people with one line: profiles found in the function, pages read, and how many were dropped and why.
- If [Company] sells technology or services, drop priorities, news and hiring about its own offerings before choosing an angle; never pitch it its own category.
- Phone-first: Bottom line and next step first; max 2 tables up front (5 columns, 10 rows); about 420 words above Detail, tables included.
```

### Quick version

```text
At [Company], confirm our installed product, then grade every tool in [Adjacent areas]. Lead with the best cross-sell play and the named owner to pitch, with a dated why-now. Show incumbent strength, matching priorities and job-ad skills.
```

### Follow-ups

- Map the buying committee for [Adjacent area].
- Draft a consolidation business case for the Consolidate play.
- Which peers of [Company] already run our adjacent product?

### Tips

- Name exact Draup categories in Adjacent areas; if unsure, leave it blank and Claude will pick the ones next to what you sell.
- Fragmented areas with several Low tools often signal no clear owner; find one.

## New budget holders outside our footprint

- **id:** `expand-new-budget-holders`
- **What you get:** Senior leaders new in role (about 18 months or less) in the functions you don't yet sell to, plus announced leadership changes, each with the priority they likely own, a first-90-days angle and the one to contact first.
- **Use it when:** Quarterly in your top accounts, or when you need a reason to reach a new part of a customer. Use this to widen into functions you don't cover; use "New leaders and warm intro paths" instead for warm intros in the function you already sell to.
- **Team and stage:** AM & CS › Expansion; Sales › Prospecting
- **Format:** Chat answer (any AI)
- **Best for:** Account & Customer Success Manager, Account Executive, SDR / BDR, Sales Leader & RevOps
- **Time:** 2–4 min
- **Inputs:** Company (e.g. contosoaero.com); Functions we don't cover (e.g. Finance & Accounting, Human Resources, Procurement); What I sell (e.g. finance and HR process automation)

### Detailed prompt

```text
Act as my account-expansion researcher. Use Draup for Sales for every fact. Don't use outside knowledge unless I ask, and label it if you do.

INPUTS (edit these)
- Company: [website, e.g. contosoaero.com]
- Functions we don't cover: [1–3 business functions, e.g. Finance & Accounting, Human Resources, Procurement]
- What I sell: [one line, e.g. finance and HR process automation — skip if you ran the start-here prompt]

CONTEXT (why this matters)
New leaders review vendors and set priorities in their first year; in a customer, one in an uncovered function is the cleanest way in.

STEPS
1. Find [Company] by website (no match: retry once by name, show match and score) and confirm the parent, not a subsidiary; if unsure, ask me.
2. Pull senior leaders in [Functions we don't cover], 10 per page, up to 3 pages. Keep Director and above by full title with 18 months or less in their current title (editable default).
3. Search Draup's news for executive appointments, departures and interim roles at [Company] in the last 6 months; keep only items where [Company] is the employer, and mark the most important from the last 90 days.
4. Pull up to 3 priorities per uncovered function (latest fiscal quarters first) and match each new leader to the closest by function and title.
5. Rank: C-level or "Head of" first, then budget control, then shortest time in title.

OUTPUT
- Bottom line: 2 sentences — the best new budget holder and what it means for [What I sell]. Add: people checked, pages, people kept.
- Recommended next step: a named person (name, full title), the top new leader, the action this week and the dated why-now (or say none).
- Table "New budget holders" (up to 10): Name | Full title | Function | Months in title | Linked priority (quarter).
- "First-90-days angles": top 3 leaders, 2 lines each, tied to [What I sell] and to proof from the part of [Company] we serve.
- "Announced changes" (6 months): Date | Change (appointment, exit, interim) | Role | Source.
- Detail: each leader's unit (flag subsidiaries), location and budget control; functions with no new leader.
- Gaps: what Draup lacked; ask in discovery.

RULES
- Interim leaders and announced searches mean decisions may wait; say so next to the person.
- If a function returns fewer than 3 people, say profiles may be thin rather than concluding there's no leader.
- Board appointments are not budget holders.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Date and source every fact (headline for news); gaps are "Not in Draup", never filled from memory.
- People (professional information only): pick by full profile title, not rank; check it fits the function (Draup names: IT, Sales & Marketing); flag subsidiary or branch staff. No C-level, EVP or "Head of"? Pull the next page of 10 in the function once for Chief, EVP, CIO or "Head of" titles. Mark "verify" any C-level profile whose tenure or past employers don't fit the parent; keep it out of drafted copy. Several share a title? Ask. No personal contact details. End any list of people with one line: profiles found in the function, pages read, and how many were dropped and why. Never show or use the demographic fields (gender, ethnicity, age), emails, phones or social links some profiles carry.
- Leadership data can lag about 3 months; give the latest move date seen.
- If European executives return none, say profiles there may be restricted.
- News: a question search plus the company feed (deals, M&A, executive moves, layoffs), company as actor. Drop stock chatter, charity, awards, political commentary, passing mentions, look-alikes and re-dated stories unless they bear on What I sell. Conflicting names or numbers: say so, repeat neither; single-source figures are unverified.
- Quarter and year labels follow the company's fiscal calendar and can run ahead of the calendar year; say so when they do.
- If [Company] sells technology or services, drop priorities, news and hiring about its own offerings before choosing an angle; never pitch it its own category.
- Phone-first: Bottom line and next step first; max 2 tables up front (5 columns, 10 rows); about 400 words above Detail, tables included.
```

### Quick version

```text
At [Company], find senior leaders in [Functions we don't cover] 18 months or less in title. Lead with the one to contact first and the dated why-now, then announced changes, linked priorities and first-90-days angles.
```

### Follow-ups

- Write a 90-word intro email from our current sponsor to [Leader].
- Where did [Leader] work before, and was it one of our customers?
- Map the rest of the buying committee under [Leader].

### Tips

- Months in title comes from the profile and can lag about 3 months; confirm before you open with "congratulations".
- Announced departures are as useful as hires: the successor will review vendors.

## Subsidiaries and acquisitions to expand into

- **id:** `expand-subsidiaries`
- **What you get:** A customer's acquired companies and subsidiaries, each checked for whether it still runs on its own (own hiring, size, people moving to the parent), ranked as expansion targets, with the named person to approach at the top one.
- **Use it when:** After a customer buys companies, or when the main account is saturated and you want the next logo inside the group.
- **Team and stage:** AM & CS › Expansion
- **Format:** Chat answer (any AI)
- **Best for:** Account & Customer Success Manager, Account Executive, Services, SI & Staffing Seller, Sales Leader & RevOps
- **Time:** 4–6 min
- **Inputs:** Company (e.g. proseware.com); What I sell (e.g. ERP integration and managed services); Window (optional) (e.g. last 3 years (optional))

### Detailed prompt

```text
Act as my account-expansion analyst for corporate groups. Use Draup for Sales for every fact. Don't use outside knowledge unless I ask, and label it if you do.

INPUTS (edit these)
- Company: [website, e.g. proseware.com]
- What I sell: [one line, e.g. ERP integration and managed services — skip if you ran the start-here prompt]
- Window (optional): [default last 3 years]

CONTEXT (why this matters)
An integrating acquisition is bought for centrally by the parent; a standalone subsidiary has its own leaders and budget and sells like a new logo.

STEPS
1. Find [Company] by website (no match: retry once by name, show match and score) and confirm the parent, not a subsidiary; if unsure, ask me.
2. Pull acquisitions in [Window]: date, company, intent, size, and whether Draup holds it as a company.
3. Search Draup's M&A news for [Company], last 12 months, for deals the table misses and any divestments; mark the most important item from the last 90 days.
4. Pull talent flow by company (20 rows, largest movement first). Rows marked as its own subsidiaries are subsidiaries; large one-way flows from an acquired company into [Company] suggest staff moving onto the parent.
5. For the 3 largest acquired companies or subsidiaries Draup holds: profile (workforce, parent shown) and 12-month hiring summary.
6. Rate each: Integrating (few or no own postings, or staff moving to parent), Standalone (own postings continuing), Unclear.
7. For the top target: if Standalone, pull its own top 3 executives; if Integrating, pull the parent's top 3 executives in the function closest to [What I sell] (one page of 10).

OUTPUT
- Bottom line: 2 sentences — the best target and what it means for [What I sell].
- Recommended next step: a named person (name, full title) at the target or the parent's integration lead, the action this week and the dated why-now (or say none).
- Table "Target check" (top 3): Company | Workforce | Own postings (12 mo) | Rating | Who to approach.
- Table "Acquisitions" (up to 10, newest first): Date | Company | Size or "undisclosed" | In Draup?
- "Expansion plays": per target, the angle for [What I sell] and the timing. "Leave alone": divested or spun-off units, dated.
- Detail: deals from news missing from the table; subsidiaries in talent flow (Company | Moving to parent | Moving back | Read).
- Gaps: what Draup lacked; ask in discovery.

RULES
- A subsidiary with zero own postings is likely folded into the parent's hiring; don't call it inactive.
- Don't treat internal division names (e.g. "[Company] MedTech") as separate companies unless Draup holds them as one.
- Keep deal sizes as reported; if table and news disagree, show both.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Date and source every fact (headline for news); gaps are "Not in Draup", never filled from memory.
- The acquisitions table can miss deals; check 12 months of M&A news too. Divestments come from news only.
- Talent flow ends about 3 months ago and the last month undercounts exits; state the months.
- News: a question search plus the company feed (deals, M&A, executive moves, layoffs), company as actor. Drop stock chatter, charity, awards, political commentary, passing mentions, look-alikes and re-dated stories unless they bear on What I sell. Conflicting names or numbers: say so, repeat neither; single-source figures are unverified.
- People: pick by full profile title, not rank; check it fits the function (Draup names: IT, Sales & Marketing); flag subsidiary or branch staff. No C-level, EVP or "Head of"? Pull the next page of 10 in the function once for Chief, EVP, CIO or "Head of" titles. Mark "verify" any C-level profile whose tenure or past employers don't fit the parent; keep it out of drafted copy. Several share a title? Ask. Professional information only. Never show or use the demographic fields (gender, ethnicity, age), emails, phones or social links some profiles carry. End any list of people with one line: profiles found in the function, pages read, and how many were dropped and why.
- Label anything you infer as "likely".
- Phone-first: Bottom line and next step first; max 2 tables up front (5 columns, 10 rows); about 450 words above Detail, tables included.
```

### Quick version

```text
List [Company]'s acquisitions in [Window] and subsidiaries. Lead with the best target and a named person to approach. For the top 3, check size, own hiring and staff moving to the parent; rate Integrating or Standalone.
```

### Follow-ups

- For [Target], who are the senior leaders and which came from the parent?
- What does [Target] run in its tech stack compared with the parent?
- Draft an email to the parent's integration lead offering help with [Target].

### Tips

- Deals closed 6–18 months ago are often mid-integration: the busiest window for systems work.
- The acquisitions table can miss big deals; the news step is not optional.

## Land at one site, expand to others

- **id:** `expand-site-to-site`
- **What you get:** From the site or capability centre you already serve, the sister sites doing the same work, ranked by workload overlap and growth, with each one's local leader and the next site to approach.
- **Use it when:** You've landed at one site or global capability centre and want to replicate it across the group.
- **Team and stage:** AM & CS › Expansion
- **Format:** Chat answer (any AI)
- **Best for:** Account & Customer Success Manager, Services, SI & Staffing Seller, Account Executive, Sales Leader & RevOps
- **Time:** 4–6 min
- **Inputs:** Company (e.g. litwareinc.com); Site we serve (e.g. Bengaluru, India); Business function (optional) (e.g. IT (optional)); What I sell (e.g. infrastructure managed services)

### Detailed prompt

```text
Act as my land-and-expand strategist. Use Draup for Sales for every fact. Don't use outside knowledge unless I ask, and label it if you do.

INPUTS (edit these)
- Company: [website, e.g. litwareinc.com]
- Site we serve: [metro, e.g. Bengaluru, India]
- Business function (optional): [e.g. IT, ER&D, Finance & Accounting; default is the one closest to What I sell]
- What I sell: [one line, e.g. infrastructure managed services — skip if you ran the start-here prompt]

CONTEXT (why this matters)
The best next site does similar work, is growing and has a reachable leader.

STEPS
1. Find [Company] by website (no match: retry once by name, show match and score) and confirm the parent, not a subsidiary; if unsure, ask me.
2. Use [Business function], or the one closest to [What I sell]; say which.
3. Pull key locations for the function limited to capability-centre sites, 15 rows: metro, indicative workforce, 12-month postings, growth index.
4. Pull key locations for the function across all site types, 15 rows, to add the HQ and other large sites. Merge by metro.
5. Pull the top workloads in job ads for the function at [Site we serve] and the 2 most promising other sites (one lookup per site, 8 rows).
6. For the top 3 candidate sites, pull senior leaders in the function based there (one page of 5 each). Drop anyone whose headline names another employer.
7. Score each: workload overlap with [Site we serve] (High, Medium, Low), growth index vs the median of listed sites, and whether a named local leader exists.
8. Pull the most important news item from the last 90 days where [Company] is the actor (site openings and expansions first).

OUTPUT
- Bottom line: 2 sentences — the next site and what it means for [What I sell].
- Recommended next step: a named person (name, full title) at the next site, the action this week and the dated why-now (or say none).
- Table "Next 3 sites": Metro | Overlap | Growth vs median | Local leader (name, title) | Why now (dated).
- Table "Sites with the function" (up to 10): Metro | Tag | Workforce (indicative) | Postings (12 mo) | Growth index. Highlight [Site we serve].
- "Reference story": 2 lines on what we deliver at [Site we serve] that maps to the next site's hiring. "Intro path": who at our site could introduce us, and to whom.
- Detail: what each site is hiring for (Workload | our site | Site 2 | Site 3).
- Gaps: what Draup lacked; ask in discovery.

RULES
- If rows come back for every function, say the limit didn't apply and keep only that function's rows.
- A site with zero postings in 12 months is stable, not growing; don't rank it first.
- The growth index is postings divided by workforce, so it runs high for small sites; say so when one tops the list.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Date and source every fact (headline for news); gaps are "Not in Draup", never filled from memory.
- Site headcount is indicative only; lean on postings.
- People (professional information only): pick by full profile title, not rank; check it fits the function (Draup names: IT, Sales & Marketing); flag subsidiary or branch staff. No C-level, EVP or "Head of"? Pull the next page of 10 in the function once for Chief, EVP, CIO or "Head of" titles. Mark "verify" any C-level profile whose tenure or past employers don't fit the parent; keep it out of drafted copy. Several share a title? Ask. No personal contact details. End any list of people with one line: profiles found in the function, pages read, and how many were dropped and why. Never show or use the demographic fields (gender, ethnicity, age), emails, phones or social links some profiles carry.
- News: a question search plus the company feed (deals, M&A, executive moves, layoffs), company as actor. Drop stock chatter, charity, awards, political commentary, passing mentions, look-alikes and re-dated stories unless they bear on What I sell. Conflicting names or numbers: say so, repeat neither; single-source figures are unverified.
- Phone-first: Bottom line and next step first; max 2 tables up front (5 columns, 10 rows); about 420 words above Detail, tables included.
```

### Quick version

```text
Starting from [Site we serve] at [Company], rank the sister sites for [Business function]. Lead with the next site to approach and its named local leader with a dated why-now. Compare size, postings and what each site is hiring for.
```

### Follow-ups

- What are they hiring for at [Next site]? Show 5 recent postings.
- Draft an intro request from our sponsor at [Site we serve] to the leader at [Next site].
- Which providers already deliver at [Next site]?

### Tips

- Workload overlap matters more than size: the same work means your reference lands.
- Capability-centre tags can include plants; check the functions before you plan the pitch.

## Check sponsor risk and relationship gaps

- **id:** `expand-sponsor-coverage`
- **What you get:** A risk read on your executive sponsor (tenure, new bosses, announced changes), a coverage grid of who you know versus who matters, likely successors and the 3 named relationships to build next.
- **Use it when:** Before a renewal or expansion, after a reorganisation, or when one sponsor carries the account. Use this for relationship coverage; use “Renewal risk radar” for the whole account's risk, including competitors.
- **Team and stage:** AM & CS › Account health; AM & CS › Renewal & retention
- **Format:** Chat answer (any AI)
- **Best for:** Account & Customer Success Manager, Sales Leader & RevOps, Account Executive, Services, SI & Staffing Seller
- **Time:** 4–6 min
- **Inputs:** Company (e.g. contosopay.com); Our sponsor (e.g. sponsor's name, SVP Data Platforms (or my saved account notes)); Who we know (optional) (e.g. Director Data Engineering; Head of IT Procurement (optional)); Business function (optional) (e.g. IT (optional)); What I sell (e.g. data platform services)

### Detailed prompt

```text
Act as my account relationship strategist. Use Draup for Sales for every fact. Don't use outside knowledge unless I ask, and label it if you do.

INPUTS (edit these)
- Company: [website, e.g. contosopay.com]
- Our sponsor: [name and title, e.g. sponsor's name, SVP Data Platforms — a title alone may match several people]
- Who we know (optional): [titles of other contacts, names optional]
- Business function (optional): [default is the one closest to What I sell, e.g. IT]
- What I sell: [one line, e.g. data platform services — skip if you ran the start-here prompt]

CONTEXT (why this matters)
Accounts are lost when one sponsor leaves or is overruled. Good coverage spans three levels in more than one unit; never guess at people's plans.

STEPS
1. Find [Company] by website (no match: retry once by name, show match and score) and confirm the parent, not a subsidiary; if unsure, ask me.
2. Use [Business function], or the one closest to [What I sell]; say which.
3. Pull senior leaders in the function, 10 per page, up to 3 pages. If fewer than 15 come back, add the top 20 leaders across the company (2 pages) to cover the C-suite.
4. Match [Our sponsor] and [Who we know] to profiles by name and title; unmatched contacts are "not found in Draup".
5. Search Draup's news for executive appointments, departures, interim roles and reorganisations at [Company] in the last 6 months; mark the most important from the last 90 days.
6. Rate sponsor risk: High (new leader above them in 12 months, unit reorganised, or under 6 months in title), Medium (over 6 years in title, or their function lead is interim), Low otherwise. Editable defaults.
7. Build the coverage grid: three levels by unit or region, each Known or Gap.

OUTPUT
- Bottom line: 2 sentences — sponsor risk and the biggest coverage gap. Add: people checked, pages, contacts matched.
- Recommended next step: a named person (name, full title) to build a relationship with next, the action this week and the dated why-now (or say none).
- "Sponsor read": one line: title, months in title, risk (High, Medium, Low) and the dated signals behind it.
- Table "Coverage grid": Level | up to 4 units or regions, each cell Known (who) or Gap (most senior person there).
- Table "Build next" (3): Person (name, title) | Why (dated fact) | Intro path through someone we know.
- Detail: likely successors or backups (up to 3, months in title) and leadership changes (Date | Change | Source).
- Gaps: what Draup lacked; ask in discovery.

RULES
- Sponsor risk is internal planning; never put it in customer-facing copy.
- Function tags can be loose (legal or scientific leaders under IT); drop clear mismatches and say how many.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Date and source every fact (headline for news); gaps are "Not in Draup", never filled from memory.
- People (professional information only): pick by full profile title, not rank; check it fits the function (Draup names: IT, Sales & Marketing); flag subsidiary or branch staff. No C-level, EVP or "Head of"? Pull the next page of 10 in the function once for Chief, EVP, CIO or "Head of" titles. Mark "verify" any C-level profile whose tenure or past employers don't fit the parent; keep it out of drafted copy. Several share a title? Ask. No personal contact details. End any list of people with one line: profiles found in the function, pages read, and how many were dropped and why. Never show or use the demographic fields (gender, ethnicity, age), emails, phones or social links some profiles carry.
- Leadership data can lag about 3 months; give the latest move date seen.
- If European executives return none, say profiles there may be restricted.
- News: a question search plus the company feed (deals, M&A, executive moves, layoffs), company as actor. Drop stock chatter, charity, awards, political commentary, passing mentions, look-alikes and re-dated stories unless they bear on What I sell. Conflicting names or numbers: say so, repeat neither; single-source figures are unverified.
- Phone-first: Bottom line and next step first; max 2 tables up front (5 columns, 10 rows); about 420 words above Detail, tables included.
```

### Quick version

```text
Rate [Our sponsor]'s risk at [Company] (tenure, new leaders above, announced changes). Lead with the risk and the named person to build a relationship with next, then a coverage grid and likely successors.
```

### Follow-ups

- Draft a note from [Our sponsor] introducing us to [Gap leader].
- Prepare a 1-page executive-sponsor brief for our CEO to meet [Economic buyer].
- Run this again after the next earnings call and compare.

### Tips

- Give your sponsor's name and title; several people often share a title.
- A brand-new CFO or CPO above your sponsor often triggers a vendor review within two quarters.

## Expansion business case from growth units

- **id:** `expand-business-case`
- **What you get:** A short, evidence-led case for expanding into a customer's fastest-growing unit or region: where growth is, the priorities funding it, a Draup-estimated spend pool, a 150-word executive summary and the named owner to send it to.
- **Use it when:** Before proposing an expansion to an existing customer's sponsor or your own deal desk. Use this to grow an existing customer; use "Business-case inputs from their numbers" instead for a new deal's value model.
- **Team and stage:** AM & CS › Expansion
- **Format:** Chat answer (any AI)
- **Best for:** Account & Customer Success Manager, Account Executive, Sales Leader & RevOps, Services, SI & Staffing Seller
- **Time:** 4–6 min
- **Inputs:** Company (e.g. contosoaero.com); Current footprint (e.g. commercial aircraft unit, North America; $400K a year (or my saved account notes)); Expansion idea (e.g. extend predictive maintenance analytics to the aftermarket services unit); What I sell (e.g. industrial IoT analytics software and services)

### Detailed prompt

```text
Act as my value consultant writing an expansion business case. Use Draup for Sales for every fact. Don't use outside knowledge unless I ask, and label it if you do.

INPUTS (edit these)
- Company: [website, e.g. contosoaero.com]
- Current footprint: [where we are and roughly what it's worth, e.g. commercial aircraft unit, North America; $400K a year]
- Expansion idea: [one line, e.g. extend predictive maintenance analytics to the aftermarket services unit]
- What I sell: [one line, e.g. industrial IoT analytics software and services — skip if you ran the start-here prompt]

CONTEXT (why this matters)
Expansion cases ride the customer's own growth story.

STEPS
1. Find [Company] by website (no match: retry once by name, show match and score) and confirm the parent, not a subsidiary; if unsure, ask me.
2. Pull latest revenue, EBITDA, R&D and IT spend with growth, and forecasts.
3. Pull revenue by business unit and by region; name the fastest-growing unit and region (or say Draup has no unit split).
4. Pull key priorities grouped by function; keep those supporting [Expansion idea] or the growth unit, with quarter and stated targets.
5. Pull the Draup-estimated IT spend split (software, internal staffing, IT outsourcing, hardware) for the latest two years.
6. Pull workloads (types of work) trending up in hiring (12 months) linked to [Expansion idea].
7. Owner and trigger: the top 3 executives in the function closest to [Expansion idea] (one page of 10) and the most important news item from the last 90 days.
8. Size a range: the relevant IT-spend category scaled by the growth unit's revenue share, vs [Current footprint].

OUTPUT
- Bottom line: 2 sentences — the size of the opportunity and what it means for [What I sell].
- Recommended next step: a named person (name, full title) who owns the expansion area, the action this week and the dated why-now (or say none).
- Table "Growth story" (up to 8): Unit, region or metric | Share or value | Growth | Year.
- Table "Spend pool": Category | Latest | Prior year | Note; then the sized range with the maths shown.
- "What leadership committed to" (priority, quarter, fit), "Why us" (3 bullets) and "Risks" (up to 3, dated).
- "Executive summary": 150 words max, for our sponsor to forward.
- Detail: hiring behind it and full financials.
- Gaps: what Draup lacked; ask in discovery.

RULES
- The sized range is not their budget; show the formula.
- Thin hiring for its size? Say so; lean on priorities.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Date and source every fact (headline for news); gaps are "Not in Draup", never filled from memory.
- IT spend is Draup-estimated (often modelled from revenue); its growth isn't a signal. A forecast over 15% off the latest actual is a model estimate.
- Compute regional growth from amounts; check for divestments before calling a drop a cut.
- Quarter and year labels follow the company's fiscal calendar and can run ahead of the calendar year; say so when they do.
- News: a question search plus the company feed (deals, M&A, executive moves, layoffs), company as actor. Drop stock chatter, charity, awards, political commentary, passing mentions, look-alikes and re-dated stories unless they bear on What I sell. Conflicting names or numbers: say so, repeat neither; single-source figures are unverified.
- People: pick by full profile title, not rank; check it fits the function (Draup names: IT, Sales & Marketing); flag subsidiary or branch staff. No C-level, EVP or "Head of"? Pull the next page of 10 in the function once for Chief, EVP, CIO or "Head of" titles. Mark "verify" any C-level profile whose tenure or past employers don't fit the parent; keep it out of drafted copy. Several share a title? Ask. Professional information only. Never show or use the demographic fields (gender, ethnicity, age), emails, phones or social links some profiles carry. End any list of people with one line: profiles found in the function, pages read, and how many were dropped and why.
- If [Company] sells technology or services, drop priorities, news and hiring about its own offerings before choosing an angle; never pitch it its own category.
- Phone-first: Bottom line and next step first; max 2 tables up front (5 columns, 10 rows); about 500 words above Detail, tables included.
```

### Quick version

```text
Build an expansion case for [Expansion idea] at [Company]. Lead with the size of the opportunity and the named owner to send it to. Show growth units, supporting priorities, a Draup-estimated spend pool and a 150-word summary.
```

### Follow-ups

- Turn the executive summary into a 5-slide outline.
- Which leaders own the priorities in the case?
- Stress-test the case: what would make the sponsor say no?

### Tips

- Quote management's own words from the priorities; sponsors reuse them in budget requests.
- Fill in what the current footprint is worth; the comparison makes the ask feel proportionate.
