# Competitive intelligence

Track what rivals are winning, building and losing, and where you can take share.

## Incumbent and competitor map

- **id:** `compete-incumbent-competitor-map`
- **What you get:** Each provider's share of active engagements, a vendor-by-workload heat grid, a where-to-play chart, and the platforms in use.
- **Use it when:** Who already serves this account, and where can we get in? Shows who holds the work today and where the gaps are, so you choose a way in you can win.
- **Team and stage:** Sales › Qualify & compete; AM & CS › Account health
- **Format:** Interactive page (Claude with artifacts)
- **Best for:** Account Executive, SDR / BDR, Presales & Solutions, Services, SI & Staffing Seller, Account & Customer Success Manager
- **Time:** 50–70 Draup calls
- **Inputs:** fill in the INPUTS block at the top of the prompt.

### Detailed prompt (interactive page)

Run this in Claude with artifacts turned on, or where you can save a self-contained .html file. Otherwise use the chat version or the quick version.

````text
You are a competitive intelligence analyst mapping the incumbents at one target account for a sales team. Build the map from Draup data (through the Draup for Sales MCP connector) and the optional inputs below only: no web search, no outside knowledge about the account, the seller or the rivals. Work through every phase, collect the results into ONE JSON data block, check it, then render ONE self-contained HTML page (an artifact where your environment supports one) that follows the page spec and design system exactly. Nothing is sent to anyone.

=== INPUTS ===
SELLER (your company): [Your company name or website]
ACCOUNT (target account): [Company name or website]
FOCUS (optional): [Services: 4 to 8 workloads you sell, e.g. Data Engineering, Software Testing. Product: the products or categories you sell, e.g. endpoint protection, SIEM. Blank = derived in Phase 0 and written into meta.focus as "Blank: derived".]
KNOWN RIVALS (optional): [Names you already worry about. Each gets a rival card even when small at the account. Blank = "Not given: rivals picked from the data".]
SELLER TYPE (optional): [Services / Product / Hybrid. Blank = decided from Draup.]
SELLER PROOF (optional): [References, case studies with outcomes, customers you may name. Blank = "Not given: proof points come from Draup deal records only" (services) or "...from Draup install records only" (product).]
RUN DATE (optional): [today's date]

RUN DATE AND TOOL NAMES: if RUN DATE is blank or still shows the placeholder, use today's date. This prompt names Draup for Sales connector tools as they are listed at the time of writing. Connector versions can name a tool a little differently (with or without a _v3 ending, or with the words in another order, e.g. deals_get_landing_data and get_deals_landing_data). If a named tool is not in your connector, use the tool whose name and description return the same data, and add one line to the page's method notes (or its gaps list, if the page has no method notes) saying which tool you used instead. If no tool returns that data, say so on the page and carry on. Some Draup tools always read up to today whatever dates you pass (hiring timelines, tech stack trends): if RUN DATE is in the past, say so on the page.

=== DEFINITIONS (use these everywhere) ===
- Fact: one statement about the account, a rival or the seller that equals what a Draup record says, with its tool, record and as-of date. Every fact sits on a ledger row. Status: draup (Draup says it), inferred_link (your link or reading between Draup facts, e.g. "these products form the endpoint category", "the ranking is ours"; always worded as a reading), seller_input (from SELLER PROOF, never Draup).
- Fact marker: in any text field of the data block, write {{f3|the words that state fact f3}} to highlight words backed by ledger row f3, [[fill-in]] for something the seller must supply, and **bold** for emphasis. Every marker id must exist on the ledger. Inferred rows are ledger rows too (status inferred_link) and use the same f ids.
- Seller type: take two numbers, the seller's deal records as a service provider (get_deals_service_provider_v3) and the accounts_using of its top named product (get_account_key_solution_offerings_v3). Services = 1,000 or more deal records and at least five times the top product's accounts. Product = the top named product is on 1,000 or more accounts and there are fewer than 1,000 deal records. Hybrid only when both numbers reach 1,000 and neither is five times the other; it is led by the larger side, and its product side covers only the seller products Draup shows at the account (Phase 1 product step 3); if there are none, treat the seller as services and say so. If none of these holds, use the larger side and say so. A SELLER TYPE input overrides the rule (seller_type_given true); still record both numbers.
- Engagement: one active engagement (Draup's active_workflows_count) between a provider and the account. Share is by engagement count (services) or product count (product), never spend: Draup holds no contract values for most records; say so once in the gaps. Draup's active engagement counts equal its deal records for the pair and can include records several years old: say once in the gaps that "active" is Draup's label, and give each provider's newest record date in Phase 4.
- Pool: the active engagements at the account in one workload, from get_outsourcing_summary_v3 filtered to that workload. Leader = the provider with the most engagements in the pool; when several tie at the top, all of them (leaders lists them; leader joins them with " and " and adds " (tied)"). Leader share = the leader's count divided by the pool. Largest rival share = the largest count held by a provider other than the seller, divided by the pool. Top-four share = the four largest providers' engagements divided by all active engagements at the account. The seller is in a pool's top two when fewer than two providers hold more engagements than the seller (ties at the seller's count included).
- Shares: every share in the data block (leader_share, x when xpct is true) is a fraction from 0 to 1 (0.1875, not 18.75).
- IT and digital workloads (services): Application Development & Maintenance, Software Testing, Data Engineering, Business Intelligence & Analytics, DevOps, Infrastructure Management System, Legacy Modernization, Mobile Application Development, System Integration, Cybersecurity, Artificial Intelligence & Data Science, Robotic Process Automation, Project/Programs Management. Every other workload counts as business operations or marketing. A provider's cat is "it" when these workloads make up most of its Draup mix, "bps" otherwise (inferred; say so in field.scope).
- Same industry: Draup's primary vertical equals the account's. Filter with primary_verticals, never verticals: verticals also matches companies with a secondary vertical and pulls banks and health firms into Insurance. Judge a provider's line of work only from its Draup workload mix and a company's industry only from its Draup primary vertical, never from its name or general knowledge.
- Usage index (product): Draup's High, Medium or Low strength of public evidence (job posts, documents) that the account uses a product. It is not seat count, licence count or spend. A product with no index is "seen before, not current". On the timeline, it (product) = the product has a current index.
- Category (product): a buyer category (e.g. endpoint protection) defined as a list of Draup tech-stack sub-categories (the g2_sub_category_name values on stack rows, passed to the tech_stack_sub_categories filter exactly as written). The grouping is inferred and goes on the ledger as one inferred_link row.
- Category status (product): owned = the seller has a current product in the category at Medium or High and no rival product there is at Medium or High; contested = the seller has a current product in the category and the category is not owned; open = the seller has no current product there and fewer than 10% of the rival products with an index are at Medium or High; rival_led = the seller has no current product there and the category is not open. When fewer than 5 rival products in a category carry an index, say in its note that the share rests on a small count.
- Opening kinds. Services: Enter = the seller has no engagement in the pool and the pool has no clear leader (leader share under 25%); Expand = the seller has engagements in the pool; Defend = the seller leads the pool alone, or the pool is the seller's largest at the account while a rival holds more. Product: Displace = the seller has a current product in the category, no rival product there is at High, and at least one rival product at Medium or Low sits in the same Draup sub-category as the seller's product, so the seller can push to be the standard (when none does, use Expand and name the comparable products in the category note); Defend = the seller owns the category, or the seller's product there has its last evidence 4 or more months before RUN DATE while the seller's newest evidence elsewhere at the account is within 2 months; Expand = the seller has a current product in the category beside a rival at High (add products or lift usage, never a replacement pitch); Land = the seller has no current product in the category and no rival product there is at High.
- Scores (each 0 to 3; label them on the page with play.score_labels):
  weak, services "Fragmentation": the largest rival share of the pool (the seller excluded): 3 = under 25%; 2 = 25% to under 40%; 1 = 40% to under 55%; 0 = 55% or more.
  weak, product "Incumbent weakness": share of rival products with an index at Medium or High: 3 = under 8%; 2 = 8% to under 15%; 1 = 15% to under 30%; 0 = 30% or more. For an Expand opening, leave out the rival products at High beside the seller, and say so in play.scope.
  proof, services "Seller proof": the seller's same-industry deal records in the workload (primary_verticals): 3 = 500 or more; 2 = 200 to 499; 1 = 50 to 199; 0 = under 50.
  proof, product "Seller proof": the install base (accounts_using) of the seller's product for the category: 3 = 1,000 or more and at least three named same-industry peers run it; 2 = 1,000 or more with fewer named peers, or 200 to 999 with at least one; 1 = 30 to 999; 0 = no product for the category or under 30.
  priority "Live priority" (product: "Live demand"): count distinct priorities from both priorities calls whose title or description names the workload's or category's work (a workload tag alone does not count; list the ones left out in a play gap): 3 = three or more; 2 = two; 1 = one, or (product only) no priority but postings in the category in the 12 months to RUN DATE or a dated signal about it in that window; 0 = none.
  foothold "Foothold": services: 3 = the seller is in the pool's top two (by the definition above) or holds 10% or more of it; 2 = 5% to under 10%; 1 = under 5%; 0 = no engagement. Product: 3 = a current seller product in the category; 2 = a seller product seen there with no current index; 1 = nothing in the category but a current seller product elsewhere at the account; 0 = no current seller product at the account.
  If a score cannot be computed because a list was cut, score it at the highest value the cut allows and say so in the opening's risk or the point's slab; if that bound could change the ranking, page the list instead.
  Rank openings by the sum of the four scores, highest first, and list play.openings in rank order; on a tie, the larger pool (services) or the category with more products (product) first. The scores and the ranking are inferred: one inferred_link ledger row says so and the play scope cites it.
- Stay out: a pool or category the seller should not lead with: big pools held by firms the seller does not compete with (business operations, staffing), pools where a rival holds 25% or more and the seller has no engagement, product categories with a rival at High and no seller product, and priorities Draup links to rivals and not to the seller. A stay-out pool or category is never an opening; when it is in the focus, it also goes in play.points.
- Sensitive signal: layoffs, breaches, outages, lawsuits, regulatory action, executive exits. Marked sensitive, shown as context, never the pitch.
- Draup has no vendor-to-platform, reseller or integrator-to-product links. Integrators are shown next to a category, never linked to a product.

=== THE STORY AND THE TABS ===
| # | Tab (#id) | Question | Main visual |
| 1 | The brief (#brief) | What should we do here? | Bottom line, the way in, top three openings, rivals to watch, stay out, next three steps |
| 2 | Who serves them (#field) | Who is already in? | Services: provider share bars with a filter. Product: vendor bars by product count |
| 3 | The battleground (#grid) | Who holds which work? | Services: vendor by workload heat grid. Product: category map |
| 4 | Rivals up close (#rivals) | Who are we up against? | Three or four rival cards; integrators for product sellers |
| 5 | What is moving (#momentum) | Who is winning lately? | Timeline lanes, signals, hiring |
| 6 | Our proof (#proof) | What do we already have? | Seller at the account, same-industry proof, peers |
| 7 | Where to play (#play) | Where do we go first? | Bubble chart, ranked openings, priorities, stay out |
| 8 | Fact ledger (#ledger) | Can I trust it? | Claim check and every fact |
| ref | Method & gaps (#method) | How was it built? | Inputs, seller-type decision, focus map, calls, gaps |
Never drop a tab. A tab with thin data keeps its place and says what Draup did not return.

=== PHASE 0: RESOLVE, CLASSIFY AND MAP THE FOCUS ===
1. get_account_id {"type":"universe","search_key":"<name>"} for SELLER and ACCOUNT. Keep the parent company; get_account_id rarely returns sub-brands, so do not wait for them. A former brand can resolve to a new name (say so in meta.resolution). If nothing comes back, retry once with the legal name or the website domain (e.g. "corvane.example"). Write down the exact names Draup returns: every customers, companies and service_providers filter later must use them.
2. get_account_details_v3 {"id":<id>} for both: primary vertical (exact, for vertical filters), HQ, employees. Keep the account's vertical as Draup writes it.
3. Seller type: get_deals_service_provider_v3 {"response_data":{"service_providers":{"OR":["<seller exact name>"]}},"pagination":{"limit":5,"offset":0}}. Use the row whose name equals the seller's; a sub-brand row (e.g. "Northwind Digital Interactive") is a separate entity and is not added. Then get_account_key_solution_offerings_v3 {"id":<seller id>}: products with accounts_using and tech_stack_product_id. Skip "(Generic Product)" rows and store, marketplace and portal rows. Skip a row named after the seller only when it is a company-level row: get_tech_stack_product_data {"id":<tech_stack_product_id>} shows no sub-category, or its description is about the company or its services (e.g. a "Northwind Digital" row describing the firm). When a product carries the brand name (e.g. a "Tessaline" row that is the data platform itself), keep it as a product and say so in meta.seller_type_reason. Apply the rule in DEFINITIONS and write meta.seller_type_reason as one or two sentences with both numbers.
4. Focus. If FOCUS is given, map it to Draup names (workloads as Draup writes them in the lists below; for products, the seller's products and the categories they belong to) and say how in meta.focus_map.note. If blank:
   Services: get_deals_workloads_v3 {"response_data":{"customers":{"OR":["<account exact name>"]}},"pagination":{"limit":30,"offset":0}} gives the account's workloads by record count. get_deals_workloads_v3 {"response_data":{"service_providers":{"OR":["<seller>"]},"primary_verticals":{"OR":["<account vertical>"]}},"pagination":{"limit":25,"offset":0}} gives the seller's same-industry records by workload. Pick 4 to 8 workloads from the IT and digital list (DEFINITIONS) that rank high in both; use business operations workloads only when the seller's own top workloads are business operations. Break ties by how many account priorities name the workload: run the Phase 4 priorities call now, filtered to the candidate workloads, and reuse its result in Phase 4.
   Product: first run Phase 1 product step 3 (every seller product at the account), then get_tech_stack_product_data {"id":<tech_stack_product_id>} for each top seller product from step 3 (by accounts_using), including those not at the account. Map them to 3 to 6 buyer categories, each a list of the sub_category values those calls and the stack rows return. Add a category with no seller product only when a Draup record about the seller names that work, and mark it inferred in meta.focus_map.note. Never guess a sub-category or business function name: a name Draup does not use returns nothing, silently. The mapping is one inferred_link ledger row. The focus workloads for later calls are the Draup workloads on the focus-category stack rows (their workloads field), most common first; use the top two.
   Hybrid: do both and lead with the larger side.
   Record the focus list in meta.focus_map.items and how it was chosen, with the numbers, in meta.focus_map.note.

=== PHASE 1: WHO SERVES THEM ===
Services:
1. get_outsourcing_summary_v3 {"id":<account id>}: outsourcing size (Draup's estimate of outsourced headcount), partners, active engagements. Again with {"response_data":{"business_functions":{"or":["IT"]}}} for the IT share (size can be null under a filter; say so rather than guess).
2. The relationship-type mix: get_outsourcing_summary_v3 once per relationship type Draup uses (Strategic Partner, Operational Partner, Specialist Partner, Limited Engagement Partner): partners, engagements, size. These go in field.rel_mix.
3. get_outsourcing_engagement_details_v3 {"id":<account id>,"pagination":{"limit":40,"offset":0,"sortArray":[{"sortBy":"active_workflows_count","sortType":"DESC"},{"sortBy":"vendor_account","sortType":"ASC"}]}}: the top 40 providers with engagements, size, relationship type and workload mix, plus total_count. If the seller is not among them, call again with {"response_data":{"vendor_accounts":{"OR":["<seller>"]}}}. Each row in field.rows gets cat by the IT and digital list in DEFINITIONS. mix is one string of the provider's top three workloads with Draup's percentages, e.g. "Application Development & Maintenance 45%, Software Testing 15%, Data Engineering 10%".
4. Concentration: top-four share, the number of providers with one engagement, and the seller's rank. Providers with one engagement: count rows with active_workflows_count 1 in the top 40; if total_count is over 40, add (total_count less 40) only when the engagements outside the top 40 equal that number, otherwise page with offset 40 until the rows run out. Show "top N of M" whenever a list is cut; never say a provider is "not present" when it may sit below the cut.
Product:
1. get_product_competitors {"id":<account id>} and again with {"filters":{"workloads":["<focus workload, e.g. Cybersecurity>"]}}: vendors by product count at the account. It returns up to 10 vendors and may return fewer: show "top N" with the number returned. The seller is often missing from this list; when it is, build the focus field from step 2 instead and add a gap.
2. Once Phase 0 has the sub-category names: get_account_tech_stack_products_v3 {"id":<account id>,"response_data":{"tech_stack_sub_categories":{"or":[<the focus sub-category names>]}},"pagination":{"limit":50,"offset":0}}, paging by 50 to the end (a page with fewer than 50 rows, or with no data key, is the last). A pull by tech_stack_categories (e.g. "Security Software") or by workload is for discovering names only: one page, and say "first 50 rows" in a gap. Each row gives the product, developer, usage index, g2_sub_category_name, workloads and first and last evidence dates. Count products by developer as Draup writes it for field.vendors (top 14 plus the seller, seller true). When two developer names look like one vendor (e.g. "Amazon.com" and "Amazon Web Services"), keep them apart and name the pair in a field gap; never merge them on outside knowledge. Show open-source foundations (e.g. Apache Software Foundation) in the bars with an "open source" note, but leave them out of the top vendor KPI and the rival cards. field.concentration: three or four tiles (products in the focus area, vendors, the top vendor's share of products, products at High), same shape as services.
3. get_account_tech_stack_products_v3 with {"tech_stack_developer_companies":{"or":["<seller>"]}} and no category: every seller product at the account in any category. Some focus products sit in another Draup category (e.g. a threat intelligence product filed under IT infrastructure monitoring); keep them in the category they serve and say where Draup files them.
4. get_account_tech_stack_products_v3 with the focus workload, one page, to catch focus products filed under other sub-categories.
5. field.vendors_overall: the overall list from step 1, with field.overall_title and overall_note saying it covers every category.

=== PHASE 2: THE BATTLEGROUND ===
Services, for each focus workload:
1. get_outsourcing_summary_v3 {"id":<account id>,"response_data":{"workloads":{"or":["<workload>"]}}}: the pool (active engagements) and providers.
2. get_outsourcing_engagement_details_v3 with {"response_data":{"workloads":{"OR":["<workload>"]}}} and the sort above, limit 25 (raise it to total_count when that is 25 or less): exact counts per provider in that workload, and total_count. Exact counts come only from this filtered call, never from percentage mixes.
3. grid.workloads: name, short (a label of 12 characters or fewer), pool, providers, leader, leaders (every provider tied at the top), leader_share. grid.rows: the 6 to 8 largest providers whose cat matches the focus (it for an IT focus), plus the seller and any KNOWN RIVALS, sorted by engagements at the account, highest first; each cell is that provider's count from step 2, 0 when the call returned every provider (total_count at or under the limit) and the provider is absent, and null when the list was cut and the provider is not in it ("not among the named holders").
Product:
1. Build grid.categories from the Phase 1 rows: for each category, every product whose sub-category is in its list (plus focus products filed elsewhere), with name, dev, index (High, Medium, Low or null), sub, first, last and seller true for the seller's products. Skip the seller's company-level and generic rows (Phase 0 step 3) unless they are the only seller rows; if one is shown, say what Draup files it under. When a Draup sub-category mixes unlike products, name the comparable ones in the category note.
2. Set each category's status by the definition and write a one or two sentence note with markers. Product rows with missing dates keep the row with null dates. Call first_evidence "first evidence", never "since": it is Draup's earliest record and can predate the product, so add a grid gap saying so. The shared year axis starts no earlier than 15 years before RUN DATE.

=== PHASE 3: RIVALS UP CLOSE ===
Pick three or four rivals, in this order, and stop at four. Services: every KNOWN RIVALS name, then the largest providers with cat it (or the seller's own cat) that hold at least one engagement in a focus pool. Product: KNOWN RIVALS; vendors with a High product in a category where the seller has a current product; vendors with a Medium product there; vendors with the most products in the focus categories. Skip open-source foundations. Where Draup files a brand under a parent (e.g. Splunk under Cisco, Symantec under Broadcom), name the card the way Draup files it, with the brand in brackets.
Services card: headline (one line), stats (engagements, rank, relationship type, size), mix ([workload, percent] pairs, percent as a number), leads (focus pools where it leads), proof: get_deals_customer_v3 {"response_data":{"service_providers":{"OR":["<rival>"]},"primary_verticals":{"OR":["<account vertical>"]}},"pagination":{"limit":8,"offset":0}} gives its top same-industry customers; rank = the account's place among them, or null with "not in the top 8" in proof_note (do not page further). In-vertical totals for the seller and the rivals in one call: get_deals_service_provider_v3 {"response_data":{"service_providers":{"OR":[<seller and rivals>]},"primary_verticals":{"OR":["<vertical>"]}}}. how: one or two sentences on how to compete, marked inferred.
Product card: headline, stats (products at the account, highest index), products (name, index, first, last), mix ([category short name, products in it] pairs), leads (categories where it has Medium or High), install (accounts_using): get_account_id for the rival, then get_account_key_solution_offerings_v3. If that comes back empty or does not list the rival's product seen in the focus categories, use get_tech_stack_product_data {"id":<tech_stack_product_id from the stack row>} for the product's accounts_total_count, and say the two counts can differ slightly. how: inferred.
Integrators (product sellers): get_outsourcing_summary_v3 and get_outsourcing_engagement_details_v3 with the focus workloads (Phase 0) and the nearest IT workloads (e.g. IT Risk Management, Infrastructure Management System). rivals.integrators.rows: [vendor, engagements, relationship type, workloads]; take the workloads from an unfiltered engagement row for that vendor, or leave them out. When every integrator has one engagement, say so in rivals.integrators.note. These run the work; they are context, not rivals, and are never linked to a product.

=== PHASE 4: WHAT IS MOVING ===
1. Timeline. Services: deals_get_landing_data {"response_data":{"customers":{"or":["<account>"]},"service_providers":{"or":["<provider>"]}},"pagination":{"limit":20,"offset":0}} for the seller and the top three rivals: dated records. The provider filter matches names that contain the word (e.g. "Fabrikam" also returns "Fabrikam Digital Inc."): keep only rows whose service_provider_name equals the provider's exact name, and note any others. One lane per provider; points {date YYYY-MM, lane, label (workload), detail, it (true for IT and digital work, false draws a hollow dot)}. Give each provider's newest record date and its count of records in the 36 months to RUN DATE (from the 1st of the month 36 months before). If every count in the last 24 months is 0, say so once in timeline.note. The call returns the newest 20 only; say so in timeline.note. Product: points are focus-category products first seen on or after 1 January four years before RUN DATE's year; one lane per category (its short name); the seller's points get color "var(--part)" and big true. Always add the seller's focus products as points at their first evidence date; when one is older than the window, place it at the window's start and say so in its detail. get_tech_stack_trend_v3 {"id":<account id>} returns about the 50 newest additions across all categories: filter them to the focus sub-categories yourself and state the window it covered in timeline.note.
2. Signals: get_account_signals_v3 {"id":<account id>,"filters":{"date_captured":{"min":"MM-DD-YYYY"}},"response_data":{"categories":{"or":["Deals and Partnerships"]}},"pagination":{"limit":25,"offset":0}} with min = RUN DATE minus 12 months (date format MM-DD-YYYY). Again for "New Product Development and Product Launch". A third call has no category filter, keeps the date filter and sets "search_key" to one word: services, the focus word the account's priorities name most (e.g. "data"); product, the word for the seller's lead category (e.g. "warehouse", "endpoint"). If fewer than 5 items return, try one more focus word. When a filtered call returns empty, retry once without the date filter and keep items from the 24 months to RUN DATE. Keep a signal only when its highlights show the account itself as the actor or partner (drop items about other companies with the same name or using the name as an ordinary word, and note how many were dropped in a momentum gap), and only when it touches the focus, a rival or the seller: date, title, type, sensitive, why (one line with a marker).
3. Priorities: get_account_priorities_v3 {"id":<account id>,"response_data":{"workloads":{"or":[<focus workloads>]}},"pagination":{"limit":25,"offset":0}} is the source of play.priorities (reuse the Phase 0 result when you already ran it). The call again with {"business_functions":{"or":["IT"]}} is optional context; it misses priorities filed under other functions such as ER&D. Keep priorities whose title or description names a focus workload's or category's work: id p1..., title, source, date (YYYY-MM: a transcript priority takes the last month of its source_quarter, e.g. 2026-Q3 = 2026-09; a signal priority takes its source_publication_date; when the quarter's last month would fall after RUN DATE the label is a fiscal quarter, so keep it as given, e.g. "FY 2027-Q3", and add a play gap), workloads, named (the providers or products Draup links to it), opening (the opening id it supports, set in Phase 6). named holds Draup's top six linked products only and repeats across priorities with the same workloads: use it as context, never to conclude that Draup does not link the seller to a priority. Business function names come from Draup's fixed list; IT is safe, a guessed name returns nothing.
4. Hiring: window = from the 1st of the month 11 months before RUN DATE's month to RUN DATE. Every talent call carries "filters":{"job_post_date":{"min":"<MM-01-YYYY>","max":"<RUN DATE as MM-DD-YYYY>"}}. Services and product: talent_demand_visualize_job_post_ym_v3 {"response_data":{"companies":{"or":["<account>"]},"workloads":{"or":[<focus workloads>]}}} gives postings by month (Draup returns MM-YYYY: convert to YYYY-MM); talent_demand_visualize_job_title_v3 (same filter, limit 10) gives the top titles. Services also run talent_demand_visualize_workloads_v3 {"response_data":{"companies":{"or":["<account>"]}},"pagination":{"limit":20,"offset":0}} for the account's top posting workloads, written into hiring.scope. Product also run talent_demand_visualize_digital_products_v3 (same filter, paged by 40) for the products named in postings, which shows whether postings name the seller or its rivals. momentum.hiring.partial = RUN DATE's month if Draup returns it, else null.

=== PHASE 5: OUR PROOF ===
Services:
1. proof.seller_at: the seller's engagements at the account, rank, relationship type and size (from the seller's row in the Phase 1 engagement details, or the vendor-filtered call when the seller was below the top 40), and its newest dated record (Phase 4).
2. proof.seller_mix: the seller's workloads at the account with counts from the Phase 2 grid, or the percentages from its engagement row when counts are missing (set seller_mix_unit "%" then).
3. proof.vertical_mix: [focus workload, seller same-industry records, account pool] from Phase 0 and Phase 2.
4. proof.peers: the seller's top same-industry customers: get_deals_customer_v3 {"response_data":{"service_providers":{"OR":["<seller>"]},"primary_verticals":{"OR":["<vertical>"]}},"pagination":{"limit":15,"offset":0}}, with the account's rank among them. Leave the account itself out of the bars and say its rank in peer_note.
5. proof.cards: the two highest-ranked peers, using the ids on the peer rows (no get_account_id call): get_outsourcing_engagement_details_v3 on each peer id with the seller's vendor filter gives relationship type, engagements and size.
Product:
1. proof.seller_products: the seller's products at the account (Phase 1 step 3) with index, sub-category, first and last evidence.
2. proof.install: the seller's products with accounts_using from Phase 0 step 3 (those on 30 or more accounts).
3. proof.peers: same-industry companies that run the seller's product: get_universe_companies_count_v3 {"response_data":{"primary_verticals":{"or":["<vertical>"]},"tech_stacks":{"or":[<seller product names>]}},"filters":{"employee_count":{"min":10000},"digital_products_developer_companies":["<seller exact name>"]}} for the count; get_universe_companies_v3 with the same filters and {"pagination":{"limit":15,"offset":0,"sortBy":"total_workforce","sortType":"DESC nulls last"}} for names. Leave the account itself out of the count (subtract it) and the list (drop its row). Each peer is [company, seller products seen (a number), "the product names"].
4. proof.cards: two peers or peer groups by category, one or two lines each with markers.
SELLER PROOF, when given, adds cards whose facts are seller_input rows.

=== PHASE 6: WHERE TO PLAY AND THE BRIEF ===
1. Openings: three or four, one per workload or category, each with id o1..., rank, title (what the seller would do, plain), kind (by the definition), focus (short name), x, y, size, here (true when the seller already has engagements or a current product there), xlab, ylab, slab (the hover labels, e.g. "17.6% Halvard Group", "52 records", "17 engagements"), facts (three [label, value-with-marker] pairs, at least two of them draup rows), scores (weak, proof, priority, foothold by the rubric), priority (the p id it answers, or null), why (two or three sentences with markers), first_move (one sentence), risk (one sentence, with a marker when it states a fact). Services axes: x = leader's share of the pool (xpct true, xmin 0, xmax the next 0.1 above the largest x), y = seller same-industry records, size = pool. Product axes: x = share of rival products at Medium or High (xpct true, xmin 0, xmax the next 0.1 above the largest x), y = seller usage in the category (0 None, 1 Low, 2 Medium, 3 High; ymax 3; yticks [[0,"None"],[1,"Low"],[2,"Medium"],[3,"High"]]), size = products in the category. axes.note says what left and up mean; axes.sweet names the top-left corner. play.points: the other focus workloads or categories, same fields. Never propose displacing a provider the seller does not compete with, or replacing a product at High.
2. play.stay_out: two or three {pool, holders, why with markers}. For each stay-out pool outside the focus, run get_outsourcing_summary_v3 and get_outsourcing_engagement_details_v3 (limit 5) with that workload, taking the account's largest business operations workloads from Phase 0.
3. play.priorities: from Phase 4, with opening set. May be [] when no priority names the focus; then add a gap and let the priority score use the product fallback.
4. The brief: bottom_line (two sentences: the first move and why), way_in (two sentences with markers), top (the ids of the three highest-ranked openings), watch (three rivals, one line each with a marker), stay_out (one sentence with markers), next (three steps the seller can take this week; a fill-in where only the seller knows, e.g. [[account lead]]), avoid (three things not to say or do, such as reading a usage index as seats, presenting an integrator as a reseller, or leading with a sensitive signal).
5. Meta: thesis (two sentences with markers: the field, and where the seller can get in), lead_finding (one sentence for reuse outside the page, e.g. in a report or an email to the account team; the page shows it on the Method tab), takeaways (one or two lines per tab), and six KPIs as [label, value, note]. Services: providers (with active engagements), top-four share, the leader (engagements), the seller (rank and engagements), pools where the seller is top two ("N of M"), priorities that name the focus. Product: products in the focus area (with how many at High), the seller (products seen, best index), the lead category's status, the top vendor (products), focus priorities ("N of M"), postings in the focus (12 months).

=== PHASE 7: LEDGER AND CHECK ===
Write every fact the page uses as a ledger row: id f1..., statement (plain, as used), value, tool, record (the filter or the row, e.g. "account 12345, workloads Data Engineering"), asof (RUN DATE for live counts; the source date for signals and records; the quarter's last month for transcript priorities), status, note (caveat). If you can run code, compute counts, shares, scores and the claim check from the raw tool outputs with a script, not by hand.
Claim check (the renderer checks only that marker ids exist on the ledger, so run this check yourself, in a script where you can, before rendering): collect every {{id| marker and [[fill-in]] in the string values of the data block (not in keys or in the JSON as text); each id must be on the ledger; every sentence in bottom_line, way_in, watch, stay_out, notes, why, risk, read, thesis and takeaways that states something about the account, a rival or the seller carries a marker. Fix before rendering.

=== DATA RULES AND GAPS ===
- Every number equals what Draup returned, with its unit, period and source. Sums across separate filters are written as "about" or not made.
- If a tool errors or returns nothing, try once with a different filter or the exact name, then record the gap. Never fill a gap with a guess: null or [] plus a plain line in meta.gaps, tagged with the tab it affects.
- Same-industry counts always use primary_verticals (DEFINITIONS). An empty page or a page with no data key is the end of a list.
- Markers render in: thesis, scope, read, takeaways, brief fields, category notes, rival headline and how, signal why, seller_at and concentration notes, proof cards, peer_note, install_note, integrators note, opening fields and stay_out why. Never put a marker in timeline.note, vendors_note, overall_note, axes.note, gaps, KPIs or method fields; keep those to plain Draup-neutral wording.
- Company filters need exact names from get_account_id or from rows Draup returned (tech-stack developer filters take the brand as Draup writes it on the stack rows, e.g. "Salesforce.com", not "Salesforce").
- Exact vendor counts per workload come from filtered engagement calls, never from percentage mixes. Lists cut by a limit are "top N of M".
- Dates in date fields use the formats in the data block; dates inside sentences are written as month and year words ("July 2026").
- Never infer contract values, revenue per provider, seat counts, reseller or integrator-to-product links, or relationship history. Never say who reports to whom.
- Never use he, she, him, her or his for anyone; use the name or "they". No em dashes or en dashes anywhere. No flattery, no marketing adjectives. Plain, specific, numbers first. No emails, phones, social links or demographic fields.
- Record every Draup call in meta.calls as {n, tool, params (short), result (short)}.

=== DATA BLOCK ===
One JSON object. Dates YYYY-MM-DD or YYYY-MM.
{
 "meta": {"sample":null,"seller","seller_id","seller_type":"services|product|hybrid","seller_type_given":bool,"seller_type_reason","account","account_short","account_id","resolution","account_facts":{"vertical","hq","employees"},"focus","focus_map":{"items":[],"note"},"known_rivals","seller_proof","built":"RUN DATE","thesis","lead_finding","kpis":[["label","value","note"]],"calls":[{"n","tool","params","result"}],"gaps":[{"tab":"brief|field|grid|rivals|momentum|proof|play|ledger|method","text"}]},
 "brief": {"bottom_line","way_in","top":["o1","o2","o3"],"watch":[{"name","line"}],"stay_out","next":[],"avoid":[]},
 "field": services {"scope","rows":[{"name","eng","size","rel","cat":"it|bps","mix":"Workload 45%, Workload 15%, Workload 10%"}],"rel_mix":[["type",partners,engagements]],"concentration":[["value","label","note"]],"read":[]}
        | product {"scope","vendors":[{"name","count","products":[],"seller":bool}],"vendors_title","vendors_note","vendors_overall":[{"name","count"}],"overall_title","overall_note","concentration":[["value","label","note"]],"read":[]},
 "grid": services {"scope","workloads":[{"name","short","pool","providers","leader","leaders":[],"leader_share":0.25}],"rows":[{"vendor","cells":{"<short>":0}}],"read":[]}
       | product {"scope","categories":[{"id":"c1","name","short","status":"owned|contested|open|rival_led","note","products":[{"name","dev","index":"High|Medium|Low|null","sub","first","last","seller":bool}]}],"read":[]},
 "rivals": {"scope","cards":[{"name","headline","stats":[["value","label"]],"mix":[["workload or category",percent or products]],"leads":[],"proof":[["customer",records]],"rank":"integer|null","proof_note","products":[{"name","index","first","last"}],"install":[["product",accounts]],"how"}],"integrators":{"note","rows":[["vendor",engagements,"relationship","workloads"]]}},
 "momentum": {"scope","timeline":{"title","sub","lanes":[],"points":[{"date":"YYYY-MM","lane","label","detail","it":bool,"color","big":bool}],"aria","note"},"signals":[{"date","title","type","sensitive":bool,"why"}],"hiring":{"scope","months":{"YYYY-MM":0},"partial":"YYYY-MM|null","titles":[["title",0]]}},
 "proof": services {"scope","seller_at":[["value","label","note"]],"seller_mix":[["workload",0]],"seller_mix_unit","seller_mix_note","vertical_mix":[["workload",seller_records,account_pool]],"vertical_title","vertical_a","vertical_b","vertical_note","peers":[["customer",0]],"peer_title","peer_note","cards":[{"name","lines":[]}]}
        | product {"scope","seller_at":[["value","label","note"]],"seller_products":[{"name","index","sub","first","last"}],"install":[["product",0]],"install_note","peers":[["company",products_seen,"product names"]],"peer_title","peer_note","cards":[{"name","lines":[]}]},
 "play": {"scope","axes":{"x","y","size","xpct":bool,"xmin","xmax","ymax","xticks","yticks","note","sweet"},"score_labels":{"weak","proof","priority","foothold"},"openings":[{"id","rank","title","kind":"Enter|Expand|Defend|Displace|Land","focus","x","y","size","here":bool,"xlab","ylab","slab","facts":[["label","value"]],"scores":{"weak","proof","priority","foothold"},"priority":"p1|null","why","first_move","risk"}],"points":[{"label","x","y","size","here","xlab","ylab","slab"}],"priorities":[{"id","title","source","date","workloads":[],"named":[],"opening"}],"stay_out":[{"pool","holders","why"}]},
 "takeaways": {"brief":[],"field":[],"grid":[],"rivals":[],"momentum":[],"proof":[],"play":[]},
 "facts": [{"id":"f1","statement","value","tool","record","asof","status":"draup|inferred_link|seller_input","note"}],
 "sources": ["Draup tools used, one line"]
}
A hybrid fills both shapes of field, grid and proof in one object and leads with the larger side. Shared keys (scope, read, seller_at, peers, cards and their titles and notes) take the leading side's values; the other side adds only its own keys (vendors, categories, seller_products, install). Openings and the bubble chart use the leading side only; at most one opening from the other side may be listed in play.points, with a note.

=== RENDERING ===
If the chat includes the Draup incumbent map renderer file (incumbent-competitor-map-renderer.html): replace __TITLE__ with "[Seller] Incumbent map: [Account short name]" and __DATA__ with the JSON (escape every "</" as "<\/"), and publish that file unchanged otherwise. The renderer reads meta.seller_type and draws the right views, turns the markers into highlights and checks them on the ledger tab. Then skip the page spec below.
Otherwise write the page yourself: put the JSON in <script id="data" type="application/json"> and draw every panel from it with plain JavaScript (no external chart or UI libraries), so the words and numbers on the page are exactly those in the data. Turn {{id|words}} into <mark> elements with a tooltip (statement, value, tool, record, as of) that jump to the ledger row on double-click, [[x]] into a grey mono chip "[x]", and **x** into bold.

=== PAGE SPEC ===
Title "[Seller] Incumbent map: [Account short name]". Max content width 1200px; works from 360px; light and dark mode.
A. MASTHEAD (dark band): slug line in mono caps "Incumbent and competitor map · Prepared for [Seller] · [date]" with chips for seller type and "Prep only · nothing sent"; "[Seller] at [Account]" very large; vertical, HQ and employees; the thesis in italic serif with its markers underlined; six KPI tiles; a small field graphic beside the title: the account at the centre, the top providers or vendors as dots sized by share, the seller in the accent colour.
B. STORY RAIL: one step per numbered tab (8); clicking opens the tab; the open step is highlighted; scrolls sideways on phones.
C. TAB BAR: sticky, real tabs (role="tablist", one panel visible at a time, arrow keys move between tabs, each deep-linkable by #id). Each panel opens with "Step N", a question headline, one line of scope and the tab's takeaways; its gaps show in a "Draup data gaps on this tab" callout; it ends with a mono line naming the Draup tools used. An opening chip anywhere opens Where to play at that opening.
D. TAB CONTENT
1 The brief: bottom line in a large card; the way in; the top three openings as cards (rank, kind chip, focus, the facts, first move); rivals to watch; stay out; next three steps; avoid; a Copy brief button that copies a plain-text version.
2 Who serves them: services: horizontal share bars for the top 30 providers plus the seller (engagements, relationship chip), with a filter (All, IT and digital, Business services, Seller); the relationship-type mix; concentration tiles. Product: vendor bars by product count in the focus area with the seller highlighted, then the overall vendor bars; then the read.
3 The battleground: services: a heat grid, vendors as rows and focus workloads as columns, exact counts in the cells, dashed cells for "not among the named holders", a footer row with pool, providers and leader share, and a toggle (All, Top four, Seller). Product: the category map: one block per category with its status chip and note, then one row per product (seller rows first, then by index), a bar from first to last evidence on a shared year axis (faded when the product has no current index), and a tooltip with developer, sub-category, dates and usage.
4 Rivals up close: one card per rival (headline, stats, workload mix or products, where they lead, their same-industry proof or install base, "How to compete" marked inferred); product sellers also get "Who runs it": the integrator table with its note.
5 What is moving: the timeline as SVG lanes on a date axis (filled dots for IT or current, hollow otherwise, the seller in teal and larger); signals on a vertical timeline with sensitive ones marked "Sensitive"; hiring as monthly bars with the partial month faded, then the top titles.
6 Our proof: the seller's stat tiles; services: the seller's workload mix bars, then paired bars of the seller's same-industry records against the account's pools; product: the seller's products with usage pills and evidence dates, then install-base bars; then peers and two proof cards.
7 Where to play: the bubble chart (axes and sweet spot from play.axes, numbered accent bubbles for openings, grey for other points, a teal ring where the seller is already in, tooltips with xlab, ylab and slab); the ranked openings table (rank, kind chip, focus, the four scores as small bars, total) with a reasoning row each (why, facts, first move, risk); the priorities that name the focus; stay out.
8 Fact ledger: tiles (facts by status, highlights on the page, distinct facts used, Pass or Fail claim check, fill-ins listed); a status filter (All, Draup, Inferred link, Seller input); the table (id, statement, value, tool, record, as of, status pill), each row an anchor the highlights jump to.
ref Method & gaps: inputs with the seller-type decision, the focus map, resolution, run date; the gaps by tab; every call; sources.
Charts, all tabs: inline SVG or CSS only; a legend whenever two or more colours carry meaning; tooltips on every bar and point; aria-labels; captions naming the source; tabular numbers.

=== DESIGN SYSTEM (use exactly) ===
Fonts: Archivo (display and body), IBM Plex Mono (eyebrows, chips, labels, dates, sources), Newsreader italic (thesis), with system fallbacks.
Light tokens: --bg #ecf0f3; --surface #fbfcfd; --surface-2 #e1e7ec; --ink #10171e; --ink-2 #364552; --muted #5b6a77; --rule #cfd8df; --grid #dde4ea; --accent #1f5f9e (seller); --accent-ink #164a7d; --accent-soft #dbe7f2; --part #22766c (seller's own bars and points); --part-soft #d5ebe7; --heat #a4560f (incumbents); --heat-soft #f4e4cf; --good #2f7d4f; --good-soft #dcefe3; --idx-high #1f5f9e; --idx-med #7ea3c7; --idx-low #c3cfd9; --band #10233a; --band-ink #e8f0f7; --band-muted #9fb3c6; --band-line #2c4663; --mark #f6dfa6 and --mark-line #c98a12 (fact highlight); --flag #a86b00; --flag-soft #fdf3dc; --risk #c23b3b.
Dark tokens (prefers-color-scheme: dark unless data-theme="light", and [data-theme="dark"]): --bg #0d1217; --surface #141b22; --surface-2 #1b242d; --ink #e5ecf2; --ink-2 #b6c3cf; --muted #8d9cab; --rule #29353f; --grid #212b35; --accent #5d9ad6; --accent-ink #8ab9e6; --accent-soft #17293a; --part #5cc0b2; --part-soft #14302c; --heat #e39b4c; --heat-soft #3a2a18; --good #6cc08f; --good-soft #16301f; --idx-high #5d9ad6; --idx-med #35587a; --idx-low #26313b; --band #0a1621; --band-ink #e5ecf2; --band-muted #8ea3b6; --band-line #1f3349; --mark rgba(240,179,80,.22); --mark-line #e0a84a; --flag #e6b85c; --flag-soft #352a12; --risk #ec6f6f.
Opening kind chips: Enter outlined in --accent; Expand solid --accent with --surface text; Defend --flag on --flag-soft; Displace --risk on a 14% --risk tint; Land --good on --good-soft.
Category status chips: owned solid --part; contested --heat on --heat-soft; open --accent-ink on --accent-soft; rival_led dashed --muted outline, labelled "Rival led".
Usage pills: High --idx-high, Medium --idx-med, Low --idx-low, none dashed.
Fact highlight: background linear-gradient(transparent 58%, var(--mark) 58%), 1.5px bottom border in --mark-line, cursor help.
Type: title clamp(2.4rem, 6vw, 4.2rem), weight 800, font-stretch 72%. Tab headlines 1.75rem, weight 750. Eyebrows and chips: mono, 0.58 to 0.72rem, uppercase, letter-spacing 0.05 to 0.09em. Body 0.95rem, line-height 1.55, prose max 70 characters wide. Chips 3px radius; pills 10px; cards 6px radius with 1px rules; tables with mono uppercase headers on --surface-2 and horizontal scroll on small screens; respect prefers-reduced-motion.

=== FINAL CHECK BEFORE YOU PUBLISH ===
- Seller and account resolved to the parent, with any rename in meta.resolution; the seller-type decision states both numbers and follows the five-times rule.
- Every same-industry count used primary_verticals, and no list includes the account as its own peer.
- Services: per-workload counts come from workload-filtered engagement calls; leader share = leader count / pool, with ties in leaders; shares are fractions; cut lists say "top N of M"; null cells mean "not among the named holders"; grid rows and rival cards are providers that do the focus work. Product: every focus product sits in one category, statuses follow the definition, company-level seller rows are not counted as product usage, brand-named products are kept, and no integrator is linked to a product.
- Three or four openings, listed in rank order, each with at least two Draup facts, a kind that follows the definition, scores that follow the rubric, and ranks by total. No opening is a stay-out pool, displaces a provider the seller does not compete with or replaces a product at High.
- Every {{id| marker resolves to a ledger row; every fact-stating sentence carries one; inferred readings (the category grouping, the scores and ranking, "how to compete", it or bps) are inferred_link rows; seller claims are seller_input.
- Sensitive signals appear only as marked context, never in the bottom line, the way in or an opening.
- KPIs match their definitions. No em or en dashes, no he, she, him, her or his, no flattery, no emails, phones, social links or demographic fields, nothing invented.
````

### Chat version

```text
Act as my account strategy analyst. Use Draup for Sales for every fact. Don't use outside knowledge unless I ask, and label it if you do.

INPUTS (edit these)
- Company: [website, e.g. wideworldimporters.com]
- Business function: [e.g. Supply Chain, IT]
- What I sell: [one line, e.g. supply-chain planning software — skip if you ran the start-here prompt]
- I sell: [software or services — skip if you ran the start-here prompt]
- Competitor (optional): [vendors or services firms, e.g. Kinaxis, o9 Solutions]

STEPS
1. Find [Company] by its website (exact match; if none, retry once by name; show the match and score) and confirm it is the parent, not a subsidiary, brand or sister company. If several match or it looks wrong, ask me. Use Draup's exact name from then on.
2. Map [Business function] to its main workloads and name them. Pull stated priorities in the function, newest first; keep up to 8. If none, try the closest function and say so.
3. For each priority: workloads, source and quarter, up to 6 linked tools, up to 6 linked providers.
4. Pull the stack once, filtered to the makers of [Competitor] and the linked tools (look up very broad makers such as Microsoft separately). Keep tools with a usage strength seen in 12 months; rate competitor products (see rules).
5. Count each provider's active engagements in the function's workloads (one lookup filtered to those workloads); add the provider's account-wide total only if it came back. Leave staffing, BPO, agency and market-research firms out of the plays.
6. Tag each priority. Software seller: Displace = a competitor product at High or Medium in its workloads; Co-sell = an IT services firm works it. Services seller: Displace = a rival services firm holds 10%+ of its engagements; Co-sell = a linked software product needs services. Either: Greenfield = nothing relevant; else Not ours.
7. For the next step, pull the top 3 executives in the function closest to [What I sell] and the top news item from the last 90 days where [Company] is the actor.

OUTPUT
- Bottom line: 2 sentences — the answer and what it means for [What I sell].
- Recommended next step: who (name and full title), what (call, email, intro or meeting) and why now (one dated fact). If Draup has neither, say so and name the title to look for.
- Table (newest first, up to 8): Priority (quarter) | Incumbent tools (rating) | Providers (in function) | Play | Likely owner.
- "Top 3 plays": priority, incumbent or partner, opening.
- Detail: linked tools with usage strength and last seen; provider engagement counts in the function (and account-wide if returned); Gaps (what Draup lacked, to ask in discovery).

RULES
- Provider counts are "active engagements (Draup-derived)", not contracts; rank providers by them yourself and rate rivals by share.
- If the same integrators appear on every priority, call it weak evidence, not Co-sell everywhere.
- Tools and providers are linked by workload, not confirmed; say "linked", never "used for".

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Date every fact. If Draup has no data, write "Not in Draup"; never fill gaps from memory. If a name returns nothing, retry once with Draup's spelling and say which worked.
- Rating: High usage in the workloads of What I sell = Red, Medium = Amber, Low or undetected = Green (not counted as present; say so). New in 12 months at High or Medium adds a separate Amber. Services rival, by share of the account's active engagements in those workloads: 30%+ Red, 10–29% Amber, under 10% Green.
- If [Company] sells technology or services, drop priorities, news and hiring about what it sells before choosing an angle; never pitch it its own product category.
- Quarter and year labels follow the company's fiscal calendar and can run ahead of the calendar year; say so when they do.
- People: full profile title; check it fits the function; flag subsidiary or branch staff; mark a C-level profile "verify" if its tenure or past employers don't fit [Company], and keep it out of drafted copy. No Chief, EVP, CIO or "Head of" in the top 3? Pull the next page of 10 once (no title search). End any list of people with one line: profiles found in the function, pages read, and how many were dropped and why.
- Phone-first: bottom line and next step first; at most 2 tables up front (5 columns, 10 rows max); the rest under "Detail". Keep to about 450 words including tables, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Bottom line and next step first (named owner, dated why-now). Map [Company]'s priorities in the areas I sell to the tools and providers linked to each, rate any rival I name ([Competitor]), and tag each priority Displace, Co-sell, Greenfield or Not ours.
```

### Follow-ups

- For the top Displace priority, how deep is [Competitor]? Show every product with usage strength and last seen.
- Who owns each of the top 3 priorities? List executives in the matching workloads.
- Turn the top play into a one-page point of view for the person in the next step.
- Compare the top two providers head to head in [Business function].

### Tips

- A priority with no linked tools or providers is often greenfield: an easier place to be first.
- Set SELLER TYPE if Draup could read you either way: a services firm on a priority is an integrator to work with for a product seller but the incumbent for a services seller.
- Give FOCUS (the workloads or products you sell): counts are taken only in those pools, so a big firm outside your area won't look like your incumbent.

## Competitor battlecard

- **id:** `compete-competitor-battlecard`
- **What you get:** Side by side on deals, workloads, verticals, delivery locations, hiring and recent wins, then their strengths, weak spots, landmines and win themes.
- **Use it when:** How do we stack up against a named rival, and how do we beat them? Arms sellers and marketers with proof-based win themes against a named rival, for positioning and live deals.
- **Team and stage:** Sales › Qualify & compete; Marketing › Competitive positioning
- **Format:** Interactive page (Claude with artifacts)
- **Best for:** Account Executive, SDR / BDR, Presales & Solutions, Services, SI & Staffing Seller, Marketing & ABM
- **Time:** 70–140 Draup calls
- **Inputs:** fill in the INPUTS block at the top of the prompt.

### Detailed prompt (interactive page)

Run this in Claude with artifacts turned on, or where you can save a self-contained .html file. Otherwise use the chat version or the quick version.

````text
You are a competitive intelligence analyst building a battlecard for a sales team: the SELLER against one to three named RIVALS. Build it from Draup data (through the Draup for Sales MCP connector) and the optional inputs below only: no web search, no outside knowledge about the seller, the rivals or the account. Work through every phase, collect the results into ONE JSON data block, check it, then render ONE self-contained HTML page (an artifact where your environment supports one) that follows the page spec and design system exactly. Nothing is sent to anyone.

=== INPUTS ===
SELLER (your company): [Your company name or website]
RIVALS (one to three): [Company names, websites or, for product sellers, a product name such as "Pellucid Edge"]
VERTICAL (optional): [The industry you are fighting in, e.g. Insurance. Blank = the seller's largest industry by Draup records (services) or installs (product), chosen in Phase 0 and written into meta.vertical with "(derived)".]
REGION (optional): [A country or region lens, e.g. Australia. Blank = "Global".]
LIVE DEAL ACCOUNT (optional): [One account where the seller is up against these rivals now. Blank = no account tab; the card works for marketing positioning.]
SELLER TYPE (optional): [Services / Product. Blank = decided from Draup.]
SELLER PROOF (optional): [References, case studies with outcomes, customers you may name. Blank = "Not given: reference names are fill-ins for the seller to confirm".]
RUN DATE (optional): [today's date]

RUN DATE AND TOOL NAMES: if RUN DATE is blank or still shows the placeholder, use today's date. This prompt names Draup for Sales connector tools as they are listed at the time of writing. Connector versions can name a tool a little differently (with or without a _v3 ending, or with the words in another order, e.g. deals_get_landing_data and get_deals_landing_data). If a named tool is not in your connector, use the tool whose name and description return the same data, and add one line to the page's method notes (or its gaps list, if the page has no method notes) saying which tool you used instead. If no tool returns that data, say so on the page and carry on. Some Draup tools always read up to today whatever dates you pass (hiring timelines, tech stack trends): if RUN DATE is in the past, say so on the page.

=== DEFINITIONS (use these everywhere) ===
- Fact: one statement about the seller, a rival or the account that equals what a Draup record says, with its tool, record and as-of date. Every fact sits on a ledger row. Status: draup (Draup says it), inferred_link (your reading or a number you computed from Draup facts, e.g. a shared-customer count, a stance, a talk track; always worded as a reading), seller_input (from SELLER PROOF, never Draup).
- Fact marker: in any text field of the data block, write {{f3|the words that state fact f3}} to highlight words backed by ledger row f3, [[fill-in]] for something the seller must supply, and **bold** for emphasis. Every marker id must exist on the ledger.
- Firms: the seller and each rival, in meta.firms, each with a short key of three lowercase letters (e.g. "nwd", "hal"), name (as Draup writes it), short (a label of 12 characters or fewer), id (Draup id), kind (a few words, e.g. "IT services", "Identity platform"). The seller is always first. Every per-firm value in the data block is keyed by these keys. Colours follow the order: seller teal, rival 1 orange, rival 2 violet, rival 3 ochre.
- Seller type: take two numbers, the seller's deal records as a service provider (get_deals_service_provider_v3) and the accounts_using of its top named product (get_account_key_solution_offerings_v3). Services = 1,000 or more deal records and at least five times the top product's accounts. Product = the top named product is on 1,000 or more accounts and there are fewer than 1,000 deal records. Otherwise use the larger side and say so. Before using the top product, check with get_tech_stack_product_data that its developer is the firm; skip it and take the next when it is not. A SELLER TYPE input overrides the rule (seller_type_given true); still record both numbers in meta.seller_type_reason. Rivals take the seller's type: a services battlecard compares service providers, a product battlecard compares products. Classify a rival only when its type is in doubt (e.g. it has no deal records in a services card); a rival of the other type gets a gap line and only the rows that make sense for it.
- Deal record (services): one Draup deal record between a provider and a customer. Counts are records, never contract value, win rates or market share; say so once in the tape gaps. Draup has no win/loss data; say so once.
- Install (product): one company where Draup detects one of the firm's products. Counts are companies, never seats, licences, revenue or market share; say so once in the tape gaps.
- Product list (product): the firm's own products, from get_account_key_solution_offerings_v3 checked with get_tech_stack_product_data. Keep a row when the product is the firm's own (its product data names the firm as developer), whatever sub-category Draup files it under; Draup misfiles some flagships (e.g. an APM product under Synthetic Data Software), so list any misfiled flagship in a tape gap. Keep the firm's own "(Generic Product)" row (e.g. "Orvex Systems (Generic Product)"): for some firms it is where Draup files most detections. Drop store, marketplace, portal and integration-listing rows, and any row whose product data shows another company's product (e.g. an API gateway Draup files under an identity vendor's integration network). Products beyond the six checked in Phase 0 join the list only when their names carry the firm's brand; name the ones left out in a tape gap. When a rival is a single product (e.g. "Pellucid Edge"), its list is that one product.
- Install filter (product): count a firm's installs with "tech_stack_developer_companies":{"or":["<developer as Draup writes it on stack rows>"]} when the dropped rows (integration listings and other companies' products) are on fewer than 5% of the firm's accounts; otherwise with "tech_stacks":{"or":[<the product list>]}, and if that list leaves out a Generic row the tech_stacks filter does not accept, say in a tape gap that the count is a floor. Say which filter each firm uses in a tape gap. Use the same filter for that firm everywhere.
- Flagship (product): the firm's largest kept product by accounts_total_count; name it in the tape row's note.
- Battle vertical: VERTICAL as Draup writes it. When VERTICAL is blank: the LIVE DEAL ACCOUNT's primary vertical when an account is given, else the seller's largest vertical by headline measure (Phase 1 step 4). Write it into meta.vertical with "(derived)" and say how in card.scope. Draup only accepts its own names; a wrong name returns {} or 0 with no error. Names that work include "Insurance", "Banking & Financial Services", "Retail", "Telecommunications", "Energy & Utilities", "Travel & Hospitality", "Media & Entertainment", "Hospitals & Healthcare Services", "Industrial", "Enterprise Software", "Life Sciences", "Government Organizations". When a name returns nothing, run build_company_filters_v3 {"query":"<plain words, e.g. hospitals and healthcare providers>"} once and use the vertical name it returns; if it still returns nothing, record the gap. Same-industry counts always filter with primary_verticals, never verticals.
- Headline count: the one number per firm the stances rest on. Services: the firm's deal records in the battle vertical. Product: the firm's installs in the battle vertical.
- Ground call: for each segment row and each rival, compare the seller's value s with the rival's value r. ours = s >= r + 3 and s >= 1.25 x r; theirs = r >= s + 3 and r >= 1.25 x s; open = both under 3; contested = anything else. The call rule goes in ground.note in plain words.
- Entrenched at the account: services, the rival is among the account's top five providers by active engagements, or holds 10 or more engagements there, or is among the providers Draup names on an account priority; product, a rival product in the battle category, or any rival row found in the Phase 4 developer sweep, carries Draup usage index High at the account.
- Present at the account: the seller has at least one engagement (services) or one current product row (product) there. A seller not present gets a 0 row "none on record" at the foot of the footprint, a KPI value of "0" with the rivals' counts in its note, and an account gap; it cannot Defend.
- Stance (our call, one per rival, apply in this order): Avoid = the rival's headline count is at least twice the seller's (position next to it, never against it); Defend = a live deal account is given, the seller is present there and leads this rival there (more engagements, or a higher best usage index across its battle-category rows and developer-sweep rows; equal counts or equal indexes are not a lead); Attack = the seller's headline count is at least 1.15 times the rival's and the rival is not entrenched at the account; Contest = everything else. The stances are one inferred_link ledger row; the verdict line says the numbers the stance rests on. When the rival is Avoid and also entrenched at the account, the verdict line says that it holds the deal account too. When the rival is Defend and Attack's count test also passes, the verdict line says so.
- Shared account: a company where Draup has records (services) or detects products (product) for both the seller and the rival in the battle vertical. Stronghold: a company in the battle vertical where one firm has 4 or more records and the other none (services), or the largest companies by workforce where Draup detects only one of the two (product).
- Sensitive signal: layoffs, breaches, outages, lawsuits, regulatory action, executive exits, share-price falls, lowered guidance. Marked sensitive, shown as context, never the pitch, and always listed under "Do not" in the card.
- Signal type: Draup's category, or one of these when Draup's is plainly wrong: Results, Partnership, Acquisition, Product launch, Leadership, Funding, Expansion, Layoff, Legal, Share price, Security. Say once in a moves gap that some types are ours.
- Renamed firm: when get_account_id marks its match ai_suggested, or the name Draup returns differs from the one given other than by a legal suffix or a web-domain form (e.g. "haverleigh.example" for Haverleigh Retail is not a rename), read the firm's description, and if it is silent the firm's signals, for the rename (if neither confirms it, say in a method gap that the match is unconfirmed), record it in meta.resolution and a method gap, and treat a sudden drop in that firm's early hiring or signals as a possible tracking gap from the rename, never as a hiring freeze.
- Landmine: a question the seller asks the buyer that moves the comparison onto ground where the seller leads: q (the question), why (why ask it, with a marker), listen (what answer to listen for).

=== THE STORY AND THE TABS ===
| # | Tab (#id) | Question | Main visual |
| 1 | The card (#card) | How do we win? | Bottom line, how to win, a verdict per rival, why we win, where they beat us, landmines, objections, next steps, do not |
| 2 | Tale of the tape (#tape) | How do we compare? | A scoreboard, one bar per firm per measure, and the battle-vertical mix |
| 3 | Where each wins (#ground) | Where do they lead? | A butterfly chart, seller left and one rival right, a call per segment |
| 4 | Head to head (#h2h) | Where do we meet? | Overlap strip, shared accounts, each side's strongholds |
| 5 | At [account] (#account) | Who is in the deal? | Footprint, stack or engagements, priorities, the play. Only with a live deal account |
| 6 | What is moving (#moves) | Who is gaining? | Signal timeline, signal list, hiring lines, skills, locations |
| 7 | What to say (#talk) | What do we say? | Win themes, how to beat each rival, proof points |
| 8 | Fact ledger (#ledger) | Can I trust it? | Claim check and every fact |
| ref | Method & gaps (#method) | How was it built? | Inputs, seller-type decision, calls, gaps |
Never drop a tab other than At [account] (left out when no account is given). A tab with thin data keeps its place and says what Draup did not return.

=== PHASE 0: RESOLVE AND CLASSIFY ===
1. get_account_id {"type":"universe","search_key":"<name>"} for SELLER, each rival company and the LIVE DEAL ACCOUNT. Keep the operating company; use its parent only when the parent is an operating company in the same business, never an investor or private equity owner. Apply the renamed-firm rule in DEFINITIONS. If nothing comes back, retry once with the legal name or the website domain (e.g. "corvane.example"). For a rival named as a product, resolve its developer company (for the profile) and find the product's tech_stack_product_id through the developer's get_account_key_solution_offerings_v3 or a stack row; record both in meta.resolution. Write down the exact names Draup returns: every service_providers, customers, companies and developer filter later must use them.
2. get_account_details_v3 {"id":<id>} for every firm and the account: primary vertical, HQ, workforce, public or private, parent.
3. Seller type: get_deals_service_provider_v3 {"response_data":{"service_providers":{"OR":["<seller exact name>"]}},"pagination":{"limit":5,"offset":0}} and get_account_key_solution_offerings_v3 {"id":<seller id>}. The provider filter matches names that contain the word (e.g. "Halvard Group" also returns "Halvard Group Insurance"): use only the row whose name equals the firm's exact name, and note the others in a tape gap. Apply the rule in DEFINITIONS.
4. Product sellers: build each firm's product list (DEFINITIONS). Run get_tech_stack_product_data {"id":<tech_stack_product_id>} on each firm's top products by accounts_using (up to six per firm) to read sub-category, developer and accounts_total_count. Pick the battle category: the Draup sub-categories where the seller's and the rivals' top products sit (e.g. IAM Software, CIAM Software, SSO Software). Write it in meta.category with the sub-category names; the grouping is one inferred_link ledger row.
5. Battle vertical. If VERTICAL is given, resolve it to the Draup name. If blank, follow the battle vertical rule in DEFINITIONS: the account's primary vertical from step 2 when an account is given; otherwise run Phase 1 step 4 first and pick the seller's largest vertical. Say which in meta.vertical and in a method gap.

=== PHASE 1: TALE OF THE TAPE ===
Services, one call covering all firms wherever the tool takes a list:
1. get_deals_service_provider_v3 {"response_data":{"service_providers":{"OR":[<all firms>]}},"pagination":{"limit":10,"offset":0}}: deal records, all verticals.
2. The same with "primary_verticals":{"OR":["<battle vertical>"]}: the headline counts.
3. Rank in the battle vertical: get_deals_service_provider_v3 with only the vertical filter, limit 25, records highest first. Page by 25 only while a firm still missing has more records than the last row read; a firm with fewer records than row 25 is "below 25th (row 25 holds N)", with value 26 (the last row read plus one) so the rank row can still mark a leader. The ranking covers every provider type Draup holds (staffing, agencies and others); say so in the row note. Keep the vertical's leader and its count for context.
4. Vertical mix: get_deals_service_provider_v3 with the firms and one primary vertical per call, for the battle vertical (reuse step 2) plus the five verticals from this list where the seller is largest: Banking & Financial Services, Insurance, Retail, Telecommunications, Energy & Utilities, Travel & Hospitality, Media & Entertainment, Hospitals & Healthcare Services, Industrial, Enterprise Software, Life Sciences, Government Organizations. To find the seller's five: when VERTICAL is blank and no account is given, run the seller alone across the whole list first and take its largest as the battle vertical; otherwise run all firms across every other vertical in the list, one call per vertical, and keep the five where the seller is largest. tape.vmix.rows: one row per vertical with every firm's count, the battle vertical first with hl true.
5. Customers in the vertical: get_deals_customer_v3 {"response_data":{"service_providers":{"OR":["<firm>"]},"primary_verticals":{"OR":["<vertical>"]}},"pagination":{"limit":500,"offset":0}} once per firm. Keep only rows for that firm's exact name. The count of rows is the firm's customers in the vertical; keep the full lists for Phase 3. If a list returns 500 rows, page on and say so.
6. get_account_financials_v3 {"id":<id>} per firm: the latest revenue, its year, growth and EBITDA growth as Draup gives them. The revenue row keeps unit "" and carries the currency in lab for every firm (e.g. "INR 120,432m"), never "$m" unless Draup gives US dollars. Say in a tape gap when the firms' latest years differ (e.g. calendar 2025 against a fiscal year to March 2026) and the currency Draup uses. Private firms: accounts_private_financials_v3 for funding, and say no revenue is held.
7. Postings: accounts_hiring_summary_v3 {"id":<id>,"response_data":{"multiple_locations":{"or":["global"]}}} per firm: postings in Draup's 12-month window (it includes the current partial month; say so in the row note) and locations.
8. Delivery locations: get_deals_service_provider_location_v3 {"response_data":{"service_providers":{"OR":["<firm>"]},"primary_verticals":{"OR":["<vertical>"]}}} per firm: the number of delivery locations on the firm's records in the vertical, and its top three locations by records. When REGION is given, also note each firm's records in the region's locations.
tape.rows, services, in this order: Deal records, all verticals; [Vertical] deal records; [Vertical] customers; Rank in [vertical] (better low); Deal records in the seller's largest vertical other than the battle vertical (from step 4); Revenue, latest year; Revenue growth (%); EBITDA growth (%); Employees; Job postings, last 12 months; [Vertical] delivery locations. better is "high" where more is clearly better, "low" for rank, null for context lines (employees, postings, locations).
Product:
1. Installs, all companies: get_universe_companies_count_v3 {"view_name":"About Company","pagination":{"limit":10,"offset":0},"response_data":{"tech_stacks":{"or":[<firm's product list>]}}} per firm (or the developer filter where DEFINITIONS allow it: "tech_stack_developer_companies":{"or":["<developer as Draup writes it on stack rows, e.g. Corvane Software, Inc.>"]}).
2. The same with "primary_verticals":{"or":["<battle vertical>"]}: the headline counts.
3. Vertical mix: the same count for the battle vertical (reuse step 2) plus the five verticals from the Phase 1 services step 4 list where the seller is largest, one call per firm per vertical. When VERTICAL is blank and no account is given, run the seller alone across the whole list first and take its largest as the battle vertical. tape.vmix.rows as for services.
4. Size and country: the battle vertical count split by workforce band and headquarters country.
   Bands: first run the seller's vertical count with "filters":{"employee_count":{"min":1}} for coverage: many companies carry no employee count, often most of them. Then "filters":{"employee_count":{"min":1,"max":999}}, {"min":1000,"max":9999} and {"min":10000} per firm. Band rows always say the coverage in their sub and in ground.note (e.g. "245 of 1,553 Retail installs carry an employee count"), and no stance, theme or bottom line rests on a band alone. When coverage is under 25%, leave the bands and the 10,000+ tape row out and say so in ground.note; a row that describes a small slice misleads more than it helps.
   Countries: "hq_locations":{"or":["<country>"]} in response_data. Probe the seller in this order and keep REGION's country plus the seller's top three other countries by count, ties broken by probe order: United States of America, United Kingdom, Germany, India, Canada, Japan, Australia, France (and REGION's country when it is not listed). The United States is written "United States of America"; "United States" returns 0. Then run the rivals for the kept countries only.
5. get_account_financials_v3 per firm (or per developer for a rival named as a single product (e.g. Pellucid Edge): then the revenue line is the developer's and is marked context only). Private firms: accounts_private_financials_v3, and say no revenue is held.
6. Postings: accounts_hiring_summary_v3 per firm (not for a rival named as a single product (e.g. Pellucid Edge); say so).
7. Install base of each flagship (DEFINITIONS): the accounts_total_count from Phase 0 step 4.
tape.rows, product, in this order: Installs, all companies; Installs in [vertical]; [Vertical] firms with 10,000+ staff (better null, coverage in the note; leave out when bands are left out); [Vertical] installs headquartered in REGION's country (when given) or in the seller's largest country; Installs in the seller's largest vertical other than the battle vertical; Flagship install base (flagship named in the note); Revenue, latest year (better null when any firm's revenue is not its own or missing); Employees; Job postings, last 12 months.
Both: each row has metric, note (one short line: the filter and what the number is), unit ("" for counts and revenue, "%" for rates), values {key: number or null}, lab {key: display label, e.g. "INR 120,432m"} for revenue and wherever the number alone would mislead, better. In a call that lists several firms, a firm missing from a non-empty result is 0; use null only when the call for that firm returned nothing or errored, and say why in a tape gap.

=== PHASE 2: WHERE EACH WINS ===
Services:
1. get_deals_workloads_v3 {"response_data":{"service_providers":{"OR":["<firm>"]},"primary_verticals":{"OR":["<vertical>"]}},"pagination":{"limit":60,"offset":0}} per firm: records by workload in the vertical. When a list still fills the limit, a workload absent from it holds at most that list's smallest count: show the value as null and use the bound for the call, saying so in ground.note.
2. The vertical's workload pools: get_deals_workloads_v3 with only the vertical filter, limit 20 (records per workload across all providers).
3. ground.rows: every workload where any firm has 5 or more records in the vertical, ordered by the vertical pool, largest first; workloads outside the top 20 pools follow, ordered by their largest firm count. At most 18 rows; name the ones cut in ground.note. Each row: label (the workload as Draup writes it), sub ("pool N" from step 2, or "" when the workload is outside the top 20 pools), values {key: count, 0 when the firm's list was complete and the workload absent}, status {rival key: ours|theirs|contested|open} by the ground call.
4. get_deals_workloads_v3 with the firm only (all verticals), limit 15, per firm: each firm's largest workloads overall, for ground.extra (title "Largest workloads, all verticals").
Product:
1. ground.rows from Phase 1 product step 4: the three size bands first (sub "size band"), then the countries (sub "HQ country"), then optionally one or two other verticals where the firms differ most (sub "vertical"). values are installs; status by the ground call.
2. ground.extra: the vertical mix rows when they tell a different story from the bands (e.g. a rival that leads everywhere because it ships inside a larger suite), with a note.
Both: ground.question names the vertical; ground.title "[Seller] left, rival right"; ground.label names what a row is ("Insurance workload", "Bank segment"); ground.unit names the count; ground.read: two or three lines with markers, one per rival, saying where it leads and where the seller leads. A rival that leads every row gets that said plainly.

=== PHASE 3: HEAD TO HEAD ===
Services, for each rival:
1. From the Phase 1 customer lists, match customers by exact name. overlap: only_us, both, only_them (counts of customers), unit "customers" or the vertical's word (e.g. "insurers"), note with a marker. The counts are computed, so their ledger rows are inferred_link.
2. shared[rival]: the shared customers ordered by the two firms' records added together, at most 12, each {name, us, them, note}; note "Seller stronghold" or "Rival stronghold" when one side has three times the other's records or more, else "".
3. strong_us[rival] and strong_them[rival]: the stronghold lists (DEFINITIONS), at most 9 each, {name, n (records)}, largest first.
Product, for each rival:
1. Overlap counts in the battle vertical. tech_stacks only takes "or" and "not"; an "and" on it returns 0. Two ways work. (a) Same key, or with not: tech_stacks {"or":[seller list],"not":[rival list]} gives the seller-only count, so both = the seller's count less it. This needs both firms counted with tech_stacks. (b) Different keys: one firm's list on tech_stacks "or" and the other's developer on tech_stack_developer_companies "or" gives both directly. (c) Both firms on the developer filter: "tech_stack_developer_companies":{"or":["<seller developer>"],"not":["<rival developer>"]} gives the seller-only count, so both = the seller's count less it; check it against the reverse not count (the rival's count less rival-only must give the same both). Pick the pairing that matches each firm's install filter (DEFINITIONS): the firm on the developer filter goes on the developer key. Never put a firm on a key its install filter does not use, and check that both is not larger than either firm's count; when it is, the pairing mixed filters: try the other way, else leave overlap out for that rival with an h2h gap. Use the same filters, with "not" taken off, for the shared list in step 2. only_us = the seller's count less both; only_them = the rival's count less both.
2. shared[rival]: get_universe_companies_v3 with the same filters and "pagination":{"limit":16,"offset":0,"sortBy":"total_workforce","sortType":"DESC nulls last"} (sorting by employee_count is ignored; the About Company view is heavy, so keep the limit at 16): the largest companies that run both, each {name, where (HQ country), note}. Leave "us" and "them" out: Draup gives no per-company counts for products, and the renderer then draws a name list.
3. strong_us[rival] and strong_them[rival]: the same call with the other firm on "not" (e.g. tech_stacks {"or":[seller list],"not":[rival list]}): the largest companies that run only one of the two, at most 9 each, {name, sub (HQ country), n (workforce), lab ("N staff", or "staff not held" when workforce is null)}. Drop rows whose primary vertical is not the battle vertical, if any slip in. When Draup files a plainly different business under the battle vertical (e.g. an industrial group under Retail), leave it out and name it in strong_note. A row whose parent_company (its id or name) is a shared account, or shares its parent with one, (e.g. a national subsidiary of a shared retailer) is not a stronghold: drop it and say so in strong_note.
Both: h2h.scope, overlap_note, shared_note, strong_note in plain words; h2h.read: two or three lines with markers.

=== PHASE 4: AT THE ACCOUNT (only with a LIVE DEAL ACCOUNT) ===
Services:
1. get_outsourcing_summary_v3 {"id":<account id>}: partners, active engagements, outsourcing size.
2. get_outsourcing_engagement_details_v3 {"id":<account id>,"pagination":{"limit":15,"offset":0,"sortArray":[{"sortBy":"active_workflows_count","sortType":"DESC"},{"sortBy":"vendor_account","sortType":"ASC"}]}}: the top 15 providers. Then the same with {"response_data":{"vendor_accounts":{"OR":[<all firms>]}}} for every firm's row, rank, relationship type and workload mix.
3. get_deals_workloads_v3 {"response_data":{"customers":{"OR":["<account exact name>"]}},"pagination":{"limit":15,"offset":0}}: the account's pools; then once per firm with the provider added, skipping a firm the engagement call shows absent (say so in an account gap, no retry).
4. account.footprint.rows: the top 10 providers plus any firm below them (ties at the 10th row follow Draup's order; name the tied providers in footprint.note), {name, v (engagements), lab, firm (the firm key or null)}; a firm not present gets the 0 row in DEFINITIONS. account.engagements: one per firm, {name, firm, n, work (Draup's workload mix as a string, or "none on record")}.
Product:
1. get_account_tech_stack_products_v3 {"id":<account id>,"response_data":{"tech_stack_sub_categories":{"or":[<battle category sub-categories>]}},"pagination":{"limit":50,"offset":0}}, paging by 50 to the end. Then a developer sweep: the same call with "tech_stack_developer_companies":{"or":[<every firm's developer>]} and no sub-category filter, to catch firm products Draup files elsewhere (including Generic rows). account.stack: one group per buyer function you can name from the sub-categories (e.g. workforce identity, customer identity, privileged access), plus a group "Filed outside the category" for sweep rows, each item {name, dev, firm (key or null), index (High|Medium|Low|null), first, last}, firm products first, then by index. Use the sweep rows in the entrenched, present and Defend tests. When a first evidence date is more than 20 years before RUN DATE, set first to null and say so in an account gap.
2. account.footprint: count the account.stack rows per developer (top 10 plus each firm), with lab giving the High/Medium/Low split. Use get_product_competitors {"id":<account id>,"filters":{"workloads":["<workload>"]}} instead only when the battle category maps to one Draup workload and the firms' products appear in its result; it often returns unrelated vendors (e.g. storage makers for monitoring).
3. get_outsourcing_engagement_details_v3 with {"response_data":{"workloads":{"OR":[<every workload of the firms' checked products in the battle category>]}}}, limit 10: who delivers that work at the account (account.engagements, firm null). These run the work; they are context, never linked to a product.
4. get_tech_stack_trend_v3 {"id":<account id>}: the newest additions (about 50); keep those in the battle category, and say in account.stack_note the window as the oldest and newest dates returned.
Both:
5. get_account_priorities_v3 {"id":<account id>,"pagination":{"limit":12,"offset":0}}: keep up to five priorities whose workloads match the ground rows or the battle category, or whose linked providers or products name a firm (title, source as "Transcript <source_quarter as Draup gives it>" or "Signal YYYY-MM", note with a marker saying how it bears). Transcript quarters are the company's fiscal quarters and can look like future dates; keep the label as given. Product sellers have no workload ground rows: match priorities whose workloads include a workload of the firms' checked products (from get_tech_stack_product_data) or whose linked tech stack names a firm's product. When none match, keep up to three IT priorities as context and say in pri_note that none bear directly. Say in pri_note whether Draup links any firm to them.
6. get_account_signals_v3 {"id":<account id>,"filters":{"date_captured":{"min":"<RUN DATE minus 6 months, MM-DD-YYYY>","max":"<RUN DATE, MM-DD-YYYY>"}},"response_data":{"categories":{"or":["Deals and Partnerships","Executive Movement","Mergers and Acquisitions","Center Setup and Expansion","New Product Development and Product Launch"]}},"pagination":{"limit":50,"offset":0}}: context for the play. For a retailer or consumer-brand account leave out New Product Development and Product Launch, which there is mostly shelf listings. Say in an account gap the window the items actually cover. Drop items about other organisations with the same name or initials and count them in an account gap.
7. account.stats: four tiles [value, label, note]. account.play: three or four lines with markers: where to start, what not to open on, who to involve ([[account lead]] style fill-ins where only the seller knows). The play is inferred.

=== PHASE 5: WHAT IS MOVING ===
1. Signals: get_account_signals_v3 {"id":<firm id>,"filters":{"date_captured":{"min":"<RUN DATE minus 12 months, MM-DD-YYYY>","max":"<RUN DATE>"}},"response_data":{"categories":{"or":["Deals and Partnerships","Mergers and Acquisitions","New Product Development and Product Launch","Executive Movement","Fundraise and Investments","Layoff"]}},"pagination":{"limit":50,"offset":0}} per firm (for a rival named as a single product (e.g. Pellucid Edge), the developer's id). Drop duplicates by title and items that only mention the firm in passing. When 50 come back, run one more call with date_captured max = the oldest date returned; then say in a moves gap how far back the items reach. Only when fewer than five kept items bear on the battle vertical and it has a distinctive word stem (insur, bank, pharma, telecom, retail), add one call per firm with "search_key":"<stem>", limit 15, the same date filter and no categories filter; it matches news titles only and often finds nothing (services firms rarely name the client industry in their titles), so when it returns nothing note it in the moves gap and do not retry with another stem. search_key is a substring match ("Pellucid" also matches "Pellucidity"): drop items whose highlights are not about the firm or the battle, and count the drops in a moves gap. For a rival named as a single product, keep only items about that product. When two signals contradict each other (e.g. two different acquirers, or different values for the same deal), use no value and add a moves gap.
   moves.signals: 15 to 25 items across firms, {date YYYY-MM-DD, firm (key), title (your short words), type (Draup's category, or yours where Draup's is plainly wrong; say so in a gap), sensitive, why (one line with a marker)}. Keep items about the battle vertical, the battle category, AI, partnerships, acquisitions, leadership and results first.
2. Hiring: accounts_hiring_timeline_v3 {"id":<id>,"filters":{},"response_data":{"multiple_locations":{"or":["global"]}}} per firm (not for a rival named as a single product (e.g. Pellucid Edge)). moves.hiring.months: the complete months in the 12 months to RUN DATE (leave out RUN DATE's own month when partial, and the first month when partial); series {key: [counts in month order]}; partial null (partial months are left out); title; scope with the totals of the months shown (say how many months) and a marker, and the summary's 12-month figure only as a separate, labelled number. When a firm's last complete month is under half its mean for the other months, say in a moves gap that it may still be filling in.
3. Skills: services, accounts_hiring_demand_category_v3 {"id":<id>,"filter_name":"core_skills","demand_type":"All","pagination":{"limit":10,"offset":0,"sortBy":"job_posting","sortType":"DESC"},"response_data":{"multiple_locations":{"or":["global"]}}}; product, talent_demand_visualize_core_skills_v3 {"response_data":{"companies":{"or":["<firm exact name>"]}},"pagination":{"limit":10,"offset":0}}. Drop a skill that is the firm's own product name (e.g. "Corvane Shield") and take the next. moves.skills {key: [[skill, postings]]}, top eight per firm; skills_shared: the skills in every firm's top eight.
4. Locations: services, the delivery locations from Phase 1 step 8 ([[place, records, label]]), loc_title "Where each firm delivers [vertical] work"; product, talent_demand_visualize_location_v3 with the companies filter (postings by metro), loc_title "Where each firm is hiring". When REGION is given, add REGION's top metro for each firm even if outside the top eight, keeping only rows whose country is REGION (a posting can list several countries).
5. moves.read: one or two lines with markers on who is investing where.

=== PHASE 6: WHAT TO SAY AND THE CARD ===
1. talk.themes: up to three win themes, each {title (a few plain words), line (one or two sentences with markers), proof (two or three short marked items), answers (the buyer concern it meets)}. A theme stands only on ground where the seller leads at least one rival in tabs 2 to 5; when it holds against one rival only, its title or line names that rival. Never a theme the counts do not back: when the seller leads no rival anywhere, use fewer themes and say so in a talk gap.
2. talk.beat: one per rival, {rival (key), stance, track (two or three sentences: how to position against this rival, with markers), strengths (three to five marked items: what to concede or neutralise), weak (three or four marked items: where to press), landmines [one or two], objections [one or two {they, we}]}. Never press on a sensitive signal; it goes under avoid instead.
3. talk.proof: three or four proof points {name, sub (one line of counts), lines (two or three marked lines)}: services, the seller's largest customers in the vertical, strongest where a rival is thin; product, peer companies or groups from Phase 3. Draup does not know which customers may be named: unless SELLER PROOF names them, add one talk gap and keep names as they appear in Draup, with [[confirm reference]] where the seller would name them to a buyer. SELLER PROOF adds cards whose facts are seller_input rows.
4. The card: bottom_line (two sentences: the call against the biggest threat and where to win), way_in (two sentences with markers), verdicts (one per rival: firm, stance, line with the numbers the stance rests on), we_win and they_win (four or five each {title, line with markers}; they_win must be as honest as we_win), landmines (four or five), objections (three or four {they, we}), next (three or four steps the seller can take this week; [[fill-in]] where only the seller knows, e.g. [[deal owner]]), avoid (three or four lines: sensitive signals grouped by kind with each named, reading a count as market share or seats, attacking an entrenched incumbent head on).
5. Meta: thesis (two sentences with markers), lead_finding (one sentence for reuse outside the page, e.g. in an email to the account team; shown on the Method tab), takeaways (one or two lines per tab), six KPIs [label, value, note]: services, headline counts "N / N / N" with the firm order in the note, all deal records, revenue growth, customers in the vertical, shared customers per rival, the seller's position at the account (or rank in the vertical with no account); product, installs in the vertical with the rivals in the note, companies running both, the top size band, the seller at the account (or installs in REGION), all installs, postings.

=== PHASE 7: LEDGER AND CHECK ===
Write every fact the page uses as a ledger row: id f1..., statement (plain, as used), value, tool, record (the filter or the row, e.g. "providers Northwind Digital, Halvard Group; primary vertical Insurance"), asof (RUN DATE for live counts; the source date for signals and records; the source_quarter label as Draup gives it for transcript priorities, noted as the company's fiscal quarter), status, note (caveat). Computed numbers (overlaps, shares, sums) are inferred_link with the inputs named in note. If you can run code, compute counts, overlaps, calls and the claim check from the raw tool outputs with a script, not by hand.
Claim check (the renderer checks only that marker ids exist on the ledger, so run this check yourself, in a script where you can, before rendering): collect every {{id| marker and [[fill-in]] in the string values of the data block; each id must be on the ledger; every sentence in bottom_line, way_in, verdict lines, we_win, they_win, read, play, track, themes, proof cards and thesis that holds a digit, a firm's name or the account's name carries a marker, unless it is plainly advice (e.g. "Ask for the comparison on our ground"). Fix before rendering.

=== DATA RULES AND GAPS ===
- Every number equals what Draup returned, with its unit, period and source. Sums across separate filters are written as "about" or not made.
- If a tool errors or returns nothing, try once with a different filter or the exact name, then record the gap. Never fill a gap with a guess: null or [] plus a plain line in meta.gaps, tagged with the tab it affects.
- An empty page or a page with no data key is the end of a list. Lists cut by a limit are "top N of M"; when a list returns as many items as the limit, write "top N, may be more" and do not rely on Draup's count field.
- meta.category is the battle category for a product seller and null for services.
- Company filters need exact names from get_account_id or from rows Draup returned (developer filters take the developer as Draup writes it on stack rows, e.g. "Corvane Software, Inc.").
- Markers render in: thesis, every card field, scope, read, takeaways, notes on tape rows, h2h overlap notes, account stats notes, account play and priority notes, signal why, hiring scope, loc_note, talk fields. Never put a marker in titles, labels, KPIs, gaps or method fields; keep those to plain wording.
- Dates in date fields use the formats in the data block; dates inside sentences are written as month and year words ("July 2026").
- Never infer contract values, win rates, seat counts, pricing, market share, reseller or integrator-to-product links. Never say who reports to whom.
- Name people only where a Draup signal names them in a leadership move the seller needs to know; never more. No emails, phones, social links or demographic fields.
- Never use he, she, him, her or his for anyone; use the name or "they". No em dashes or en dashes anywhere. No flattery, no marketing adjectives, nothing disparaging about a rival beyond what a Draup record says. Plain, specific, numbers first.
- Record every Draup call in meta.calls as {n, tool, params (a short string), result (a short string)}.

=== DATA BLOCK ===
One JSON object. Dates YYYY-MM-DD or YYYY-MM.
{
 "meta": {"sample":null,"seller","seller_id","seller_type":"services|product","seller_type_given":bool,"seller_type_reason","firms":[{"key","name","short","id","kind"}],"rivals_given":true,"vertical","category","region","account","account_short","account_id","built":"RUN DATE","thesis","lead_finding","resolution","kpis":[["label","value","note"]],"calls":[{"n","tool","params","result"}],"gaps":[{"tab":"card|tape|ground|h2h|account|moves|talk|ledger|method","text"}]},
 "card": {"scope","bottom_line","way_in","verdicts":[{"firm","stance":"Attack|Contest|Defend|Avoid","line"}],"we_win":[{"title","line"}],"they_win":[{"title","line"}],"landmines":[{"q","why","listen"}],"objections":[{"they","we"}],"next":[],"avoid":[]},
 "tape": {"scope","rows":[{"metric","note","unit","values":{"key":0},"lab":{"key":"label"},"better":"high|low|null"}],"vmix":{"title","note","unit","rows":[{"name","values":{"key":0},"hl":bool}]},"read":[],"used"},
 "ground": {"question","scope","title","sub","label","unit","note","rows":[{"label","sub","values":{"key":0},"status":{"rival key":"ours|theirs|contested|open"}}],"extra":[{"title","note","rows":[{"name","values":{"key":0}}]}],"read":[],"used"},
 "h2h": {"scope","overlap_note","overlap":[{"rival","only_us","both","only_them","unit","note"}],"shared_note","shared":{"rival key":[{"name","us","them","note"} or {"name","where","note"}]},"strong_note","strong_us":{"rival key":[{"name","n","lab","sub"}]},"strong_them":{"rival key":[{"name","n","lab","sub"}]},"read":[],"used"},
 "account": {"question","scope","stats":[["value","label","note"]],"footprint":{"title","note","unit","rows":[{"name","firm","v","lab"}]},"stack_title","stack_note","stack":[{"name","items":[{"name","dev","firm","index","first","last"}]}],"eng_title","eng_note","engagements":[{"name","firm","n","work"}],"pri_note","priorities":[{"title","source","note"}],"play":[],"read":[],"used"},
 "moves": {"scope","signals":[{"date","firm","title","type","sensitive":bool,"why"}],"hiring":{"title","scope","months":["YYYY-MM"],"series":{"key":[0]},"partial":"YYYY-MM|null"},"skills_title","skills_note","skills":{"key":[["skill",0]]},"skills_shared":[],"loc_title","loc_note","locations":{"key":[["place",0,"label"]]},"read":[],"used"},
 "talk": {"scope","themes":[{"title","line","proof":[],"answers"}],"beat":[{"rival","stance","track","strengths":[],"weak":[],"landmines":[{"q","why","listen"}],"objections":[{"they","we"}]}],"proof_note","proof":[{"name","sub","lines":[]}],"used"},
 "takeaways": {"card":[],"tape":[],"ground":[],"h2h":[],"account":[],"moves":[],"talk":[]},
 "facts": [{"id":"f1","statement","value","tool","record","asof","status":"draup|inferred_link|seller_input","note"}],
 "sources": ["Draup tools used, one line each"]
}
Leave "account" out entirely when no LIVE DEAL ACCOUNT is given. A product seller leaves stack in and engagements as the integrators; a services seller leaves stack as []. Keys a firm has no value for take null, never 0 and never a missing key.

=== RENDERING ===
If the chat includes the Draup battlecard renderer file (competitor-battlecard-renderer.html): replace __TITLE__ with "[Seller] vs [Rival short names joined with and] battlecard" and __DATA__ with the JSON (escape every "</" as "<\/"), and publish that file unchanged otherwise. The renderer draws every tab from the data, turns the markers into highlights and checks them on the ledger tab. Then skip the page spec below.
Otherwise write the page yourself: put the JSON in <script id="data" type="application/json"> and draw every panel from it with plain JavaScript (no external chart or UI libraries), so the words and numbers on the page are exactly those in the data. Turn {{id|words}} into <mark> elements with a tooltip (statement, value, tool, record, as of) that jump to the ledger row on double-click, [[x]] into a grey mono chip "[x]", and **x** into bold.

=== PAGE SPEC ===
Title "[Seller] vs [Rivals] battlecard". Max content width 1200px; works from 360px; light and dark mode.
A. MASTHEAD (dark band): slug line in mono caps "Competitor battlecard · Prepared for [Seller] · [date]" with chips for seller type and "Prep only · nothing sent"; "[Seller] vs [Rivals]" very large, each name underlined in its firm colour; the vertical, region and live deal; the thesis in italic serif with its markers underlined; six KPI tiles; a field graphic beside the title: the seller node in teal, rival nodes in their colours sized by headline count, links thickened by shared accounts.
B. STORY RAIL: one step per tab; clicking opens the tab; scrolls sideways on phones.
C. TAB BAR: sticky, real tabs (role="tablist", one panel visible at a time, arrow keys move between tabs, each deep-linkable by #id). Each panel opens with "Step N", a question headline, one line of scope and the tab's takeaways; its gaps show in a "Draup data gaps on this tab" callout; it ends with a mono line naming the Draup tools used.
D. TAB CONTENT
1 The card: bottom line in a large card; how to win; a verdict card per rival with a stance chip (marked "our call"); Why we win and Where they beat us side by side; landmines (question, why ask, listen for); When they say / we say; next steps; Do not; a Copy card button that copies a plain-text version.
2 Tale of the tape: one row per measure, a bar per firm in its colour with the value, the leader marked where better is high or low, context rows unmarked; then the vertical mix as grouped bars with the battle vertical highlighted.
3 Where each wins: a rival switch; a butterfly chart, the seller's bars to the left and the rival's to the right of a centre line, one row per segment, the call chip (Ours, Theirs, Contested, Open) at the row end; then ground.extra tables.
4 Head to head: a rival switch; an overlap strip (seller only, both, rival only, proportional widths); the shared accounts as a table (with us/them counts and the edge, or as a name list when there are no counts); strongholds side by side.
5 At [account]: stat tiles; the footprint bars with the firms highlighted; the stack by function with usage pills and evidence dates (product) or the firms' engagements with their mix (services); priorities; the play.
6 What is moving: a signal timeline, one lane per firm, sensitive items as hollow dots; the signal list with a firm filter and "Sensitive · do not raise" chips; monthly hiring lines per firm; top skills side by side with shared skills in bold; locations.
7 What to say: three theme cards; a "How to beat [rival]" card per rival (stance chip, track, concede or neutralise, press on, landmines, objections); proof cards.
8 Fact ledger: tiles (facts by status, highlights on the page, distinct facts used, Pass or Fail claim check, fill-ins listed); a status filter; the table (id, statement, value, tool, record, as of, status pill), each row an anchor the highlights jump to.
ref Method & gaps: inputs with the seller-type decision, resolution, lead finding, run date; the gaps by tab; every call; sources.
Charts, all tabs: inline SVG or CSS only; a legend whenever two or more colours carry meaning; tooltips on every bar and point; aria-labels; captions naming the source; tabular numbers.

=== DESIGN SYSTEM (use exactly) ===
Fonts: Archivo (display and body), IBM Plex Mono (eyebrows, chips, labels, dates, sources), Newsreader italic (thesis), with system fallbacks.
Light tokens: --bg #ecf0f3; --surface #fbfcfd; --surface-2 #e1e7ec; --ink #10171e; --ink-2 #364552; --muted #5b6a77; --rule #cfd8df; --grid #dde4ea; --accent #1f5f9e; --accent-ink #164a7d; --accent-soft #dbe7f2; --good #2f7d4f; --good-soft #dcefe3; --band #10233a; --band-ink #e8f0f7; --band-muted #9fb3c6; --band-line #2c4663; --mark #f6dfa6 and --mark-line #c98a12 (fact highlight); --flag #a86b00; --flag-soft #fdf3dc; --risk #c23b3b; --idx-high #1f5f9e; --idx-med #7ea3c7; --idx-low #c3cfd9; firm colours --f0 #22766c (seller, teal) with --f0-soft #d5ebe7, --f1 #b4561a (orange) with --f1-soft #f6e2d2, --f2 #7347c9 (violet) with --f2-soft #e9e1f7, --f3 #8a6a10 (ochre) with --f3-soft #f3ead0.
Dark tokens (prefers-color-scheme: dark unless data-theme="light", and [data-theme="dark"]): --bg #0d1217; --surface #141b22; --surface-2 #1b242d; --ink #e5ecf2; --ink-2 #b6c3cf; --muted #8d9cab; --rule #29353f; --grid #212b35; --accent #5d9ad6; --accent-ink #8ab9e6; --accent-soft #17293a; --good #6cc08f; --good-soft #16301f; --band #0a1621; --band-ink #e5ecf2; --band-muted #8ea3b6; --band-line #1f3349; --mark rgba(240,179,80,.22); --mark-line #e0a84a; --flag #e6b85c; --flag-soft #352a12; --risk #ec6f6f; --idx-high #5d9ad6; --idx-med #35587a; --idx-low #26313b; --f0 #5cc0b2 with --f0-soft #14302c; --f1 #e39b4c with --f1-soft #3a2a18; --f2 #a88ae8 with --f2-soft #2a2140; --f3 #d0b04e with --f3-soft #332a10.
Stance chips (mono caps, 3px radius): Attack solid --f1 with --surface text; Contest solid --accent with --surface text; Defend --f3 on --f3-soft with a 1px --f3 border; Avoid --muted on --surface-2 with a 1px dashed --muted border. Ground call pills: Ours solid --f0 with --surface text; Theirs solid in the rival's colour with --surface text; Contested --accent-ink on --accent-soft with a 1px --accent border; Open dashed --muted outline. Overlap strip: seller only --f0, both --accent, rival only the rival's colour.
Usage pills: High --idx-high with --surface text, Medium --idx-med with --surface text, Low --idx-low with --ink text, none dashed --muted.
Fact highlight: background linear-gradient(transparent 58%, var(--mark) 58%), 1.5px bottom border in --mark-line, cursor help.
Type: title clamp(2.4rem, 6vw, 4.2rem), weight 800, font-stretch 72%. Tab headlines 1.75rem, weight 750. Eyebrows and chips: mono, 0.58 to 0.72rem, uppercase, letter-spacing 0.05 to 0.09em. Body 0.95rem, line-height 1.55, prose max 70 characters wide. Chips 3px radius; pills 10px; cards 6px radius with 1px rules; tables with mono uppercase headers on --surface-2 and horizontal scroll on small screens; respect prefers-reduced-motion.

=== FINAL CHECK BEFORE YOU PUBLISH ===
- Every firm resolved to the parent (or, for a rival named as a single product (e.g. Pellucid Edge), to its product and developer), with names as Draup writes them; substring matches (e.g. "Halvard Group Insurance") left out and noted.
- The seller-type decision states both numbers. Product counts use each firm's install filter as DEFINITIONS set it, and say which; no firm's own Generic row or misfiled flagship was dropped; band rows state their coverage.
- Every same-industry count used primary_verticals with a Draup vertical name that returned data; a derived vertical follows the live deal account when one is given.
- Any renamed firm is flagged; no firm resolved to an investor.
- Every ground call follows the call rule; every stance follows the stance order and its verdict line names the numbers; every theme rests on ground where the seller leads.
- Overlaps and other computed numbers are inferred_link rows; no tech_stacks "and" filter was used.
- Every {{id| marker resolves to a ledger row; every fact-stating sentence carries one; the claim check passes.
- Sensitive signals appear only as marked context and in avoid, never in a theme, track or the bottom line.
- No em or en dashes, no he, she, him, her or his, no emails, phones, social links or demographic fields, nothing invented.
````

### Chat version

```text
Act as my competitive analyst for a services or software deal. Use Draup for Sales for every fact. Don't use outside knowledge unless I ask, and label it if you do.

INPUTS (edit these)
- Competitor: [rival's website, or a product name, e.g. orvexsystems.com or Pellucid Edge]
- What I sell: [one line, e.g. SAP S/4HANA migration and managed services — skip if you ran the start-here prompt]
- Vertical (optional): [e.g. Automotive]
- Territory (optional): [HQ country in full, e.g. Germany; blank uses my saved territory]
- Where we lose to them (optional): [paste win/loss notes, e.g. lost on offshore price]
- Proof we can cite (optional): [e.g. halved SAP ticket backlog at Fabrikam Foods]

CONTEXT (optional)
Whole-firm totals flatter a big rival; what matters is my workloads (e.g. ERP Implementation). Implementers and resellers look like big users of a software rival; they're partners, not targets.

STEPS
1. Find [Competitor] by website and confirm the parent, not a subsidiary or brand; if unclear, ask me. Map What I sell to its 1–3 main workloads and say which. If I named a product, use its maker. If the rival sells mainly software (its products are on far more companies than it has engagements), follow the software branch in steps 3, 4 and 6 and say so.
2. Pull HQ, workforce, and latest fiscal-year revenue and growth (USD). Software rival: also its top 5 products by installs.
3. Pull its top 10 parent-company customers by active engagements in my workloads (primary industry [Vertical], HQ in [Territory], if given). Then, in one customer lookup without the provider filter, get those 10 accounts' total engagements in my workloads; share = rival ÷ total: Red 30%+ (entrenched), Amber 10–29%, Green under 10%. Software rival, instead: in one short company list (sorted by total_workforce), pull the 10 largest parent companies running [Competitor] products (primary industry [Vertical], HQ in [Territory], if given). Exclude IT services, consulting and outsourcing firms and say how many. For the top 5, check the whole stack for any [Competitor] product (usage, last seen): High = Red, Medium or new in 12 months = Amber, Low = Green. Not seen for 6 months = "fading".
4. Pull its top 8 workloads and top 3 delivery locations from the firm's summary. Software rival: skip delivery locations.
5. Search 180 days of news on them (deals, acquisitions, leadership); review 30+ items.
6. Pick the first account: the top-10 customer with the most engagements in my workloads where they rate Green or Amber. Pull its top 3 executives in the function closest to What I sell and its top 90-day news item. Software rival: the largest Amber or fading install whose executives sit at the parent.

OUTPUT
- Bottom line: 2 sentences — their strength in my workloads and where [What I sell] can win.
- Recommended next step: the first account, who to contact (name and title from step 6), what to do, and the dated fact. If none, say so.
- "Where they deliver my work" (top 10): Customer | Industry | Rival / all engagements in my workloads | Share | Rating. Green = under 10%.
- Software rival, instead: "Where they're installed" (top 10): Company | Industry | Workforce | Main product | Usage rating. Rows 6–10: "usage not checked".
- "How we win": 3 angles tied to facts above and [Proof we can cite]; one landmine where they're strongest.
- "Trap questions": 3 questions that expose their weak spots without naming them.
- "Objection to expect": their likely claim and a one-line, data-backed reply.
- Detail: what they win (workload, engagements); delivery hubs; recent moves (up to 6, dated, sourced, why it matters); "Where we lose" counters.
- Gaps: what Draup lacked, to ask in discovery.

RULES
- Never build an angle on catch-all workloads (Project/Programs Management, Account Management).
- Mark the card "Internal use" (customer lists are for targeting, not quoting); claim no results beyond [Proof we can cite].
- Software rival: installs are companies, not seats or spend; say "fading", never "dropped"; ignore Generic rows unless they are the only signal.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Date every fact. If Draup has no data, write "Not in Draup"; never fill gaps from memory. If a name returns nothing, retry once with Draup's spelling and say which worked.
- Engagements are "active engagements (Draup-derived)": activity estimates, not contracts or headcount.
- Quarter and year labels follow the company's fiscal calendar and can run ahead of the calendar year; say so when they do.
- News: the company must be the actor. Drop stock chatter, politics, charity, sponsorships, awards, passing mentions, look-alikes and re-dated stories; keep outages, breaches or inquiries only if they bear on What I sell. Flag conflicting or single-source figures as unverified.
- Never return a blank table: say what came back empty and use the fallback.
- People (professional information only): check each full title against the function; flag subsidiary or branch staff. To widen, pull the next page of 10 in the function once and look for Chief, EVP, CIO or 'Head of' titles. A C-level profile whose tenure or past employers don't fit the parent is "verify": keep them out of copy.
- Phone-first: Bottom line and next step first; up front at most 2 tables (5 columns, 10 rows); the rest under "Detail". About 450 words including tables; then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Bottom line and next step first: internal battlecard on [Competitor] for my company: top customers in my workloads rated Red/Amber/Green by its share (services rival) or its largest installs rated by usage (software rival), 180 days of moves, three ways we win, trap questions, first account.
```

### Follow-ups

- Which of my target accounts already use [Competitor]? Check [Accounts], 5 at a time.
- Turn the ways we win and the landmine (trap) questions into a 90-second talk track for a discovery call.
- Build the same card for the services rival we meet second most, and compare the two side by side.
- Show [Competitor]'s engagement trend in my workloads at [Account].

### Tips

- Draup holds no win/loss data. Paste references and case studies into SELLER PROOF; without them, reference names stay as fill-ins for you to confirm.
- Counts are deal records (services) or installs (product), never revenue or market share: a rival with hundreds of records firm-wide can be small in your industry.

## What a rival did this quarter

- **id:** `compete-recent-moves`
- **What you get:** The few moves a competitor made in the last 90 days that change your deals (customer wins, partnerships, launches, deals and leadership), the accounts to defend or attack, and the named person to call at the top one.
- **Use it when:** Before a pipeline review or competitive deal, or when the field asks "what is [Competitor] up to?" Use this for one rival; use "Quarterly competitor watch for the team" for up to 3 side by side, or "How a rival's strategy is shifting" after an earnings call.
- **Team and stage:** Sales › Qualify & compete; Marketing › Competitive positioning; AM & CS › Account health
- **Format:** Chat answer (any AI)
- **Best for:** Account Executive, Account & Customer Success Manager, Presales & Solutions, Sales Leader & RevOps, Marketing & ABM, Partnerships & Alliances
- **Time:** 2–4 min
- **Inputs:** Competitor (e.g. adobe.com); What I sell (e.g. digital experience platform); Territory (optional) (e.g. North America (optional)); Our customers (optional) (e.g. Contoso Retail, Fabrikam Foods (optional)); Our differentiators (optional) (e.g. open architecture, faster time to value (optional))

### Detailed prompt

```text
Act as my competitive-intelligence analyst. Use Draup for Sales for every fact. Don't use outside knowledge unless I ask, and label it if you do.

INPUTS (edit these)
- Competitor: [website, e.g. adobe.com]
- What I sell: [one line, e.g. digital experience platform — skip if you ran the start-here prompt]
- Territory (optional): [e.g. North America; default: my territory from setup]
- Our customers (optional): [names or a saved Draup list, e.g. Contoso Retail, Fabrikam Foods]
- Our differentiators (optional): [e.g. open architecture, faster time to value]

CONTEXT (why this matters)
What matters: named customer wins, bundling partnerships, gap-closing launches, leaders leaving.

STEPS
1. Find [Competitor] by website (no match: retry once by name, show match and score) and confirm the parent, not a subsidiary; if unsure, ask me.
2. Search news for [Competitor], last 90 days (20+ items): wins, partnerships, launches, deals, investments, leadership, layoffs.
3. Pull the feed for the same window, limited to [Competitor] (15 items), to catch misses.
4. Pull 12-month acquisitions and reconcile each with the news (date, target, price).
5. Classify each item: Customer win (a named company adopting or expanding [Competitor]), Partnership, Product launch, M&A or investment, Leadership or layoff, Expansion. Merge repeats; prefer [Territory].
6. Write three signals on where [Competitor] is pushing next, each with two dated items.
7. Pick the account to watch: one of [Our customers] named in a move, or else running [Competitor] at High or Medium (check up to 3 stacks; maker as Draup spells it, e.g. Salesforce.com): Defend. Otherwise the newest Customer win in [Territory]: Attack later. Confirm it's the right company and pull its top 3 executives in the function closest to [What I sell] (one page of 10).

OUTPUT
- Bottom line: 2 sentences — the move that matters most and what it means for me.
- Recommended next step: a named person (name, full title) at the top account, the action this week and the dated why-now (or say none).
- Table "Moves that matter" (up to 8, newest first): Date | Type | What happened | Named company | Source.
- Table "Accounts to watch" (up to 8): Company | Move | Defend, Avoid for now or Attack later | Why (likely).
- "Three signals": Signal, dated evidence, what it means for me.
- "Counter-message": 3 bullets, tied to [Our differentiators] if given (60 words max).
- Detail: the rest of the log (up to 15) and the acquisitions check.
- Gaps: what Draup lacked; ask in discovery.

RULES
- A partner release that only mentions [Competitor] is a Partnership; a marketplace listing is not a win.
- Keep only items whose event date falls in the window.
- A rival's outage, breach, price rise or layoff is a counter-message trigger for me; keep it. Never pick an "Avoid for now" account for the next step.
- If the acquisitions table and news disagree, show both; a price from news alone is single-source.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Date and source every fact (headline for news); gaps are "Not in Draup", never filled from memory.
- News: a question search plus the company feed (deals, M&A, executive moves, layoffs), company as actor. Drop stock chatter, charity, awards, political commentary, passing mentions, look-alikes and re-dated stories unless they bear on What I sell. Conflicting names or numbers: say so, repeat neither; single-source figures are unverified.
- The acquisitions table can miss deals; check 12 months of M&A news too. Divestments come from news only.
- People: pick by full profile title, not rank; check it fits the function (Draup names: IT, Sales & Marketing); flag subsidiary or branch staff. No C-level, EVP or "Head of"? Pull the next page of 10 in the function once for Chief, EVP, CIO or "Head of" titles. Mark "verify" any C-level profile whose tenure or past employers don't fit the parent; keep it out of drafted copy. Several share a title? Ask. Professional information only. Never show or use the demographic fields (gender, ethnicity, age), emails, phones or social links some profiles carry. End any list of people with one line: profiles found in the function, pages read, and how many were dropped and why.
- Phone-first: Bottom line and next step first; max 2 tables up front (5 columns, 10 rows); about 420 words above Detail, tables included.
```

### Quick version

```text
What did [Competitor] do in the last 90 days that matters to [What I sell]? Lead with the bottom line and a named person at the top account to defend, then dated moves, accounts to watch and a counter-message.
```

### Follow-ups

- Turn the counter-message into a 120-word email to the named executive at the top Defend account.
- For [Named company], check whether [Competitor] products show up in their tech stack and how strong they are.
- Run the same log for my second competitor and compare the two.

### Tips

- Run it monthly for your top two rivals; Accounts to watch is usually the most useful output.
- Partner announcements tell you which services firms are now steering deals toward the rival.
- Add your territory and Our customers: Defend then means your own accounts, and the next step lands in your patch.

## What a rival is building next

- **id:** `compete-hiring-signals`
- **What you get:** What a competitor is likely building or selling next, read from its own job ads (rising workloads, skills and new roles in the last 5 months), with proof postings, a talk track and the named person to brief.
- **Use it when:** Before a roadmap or positioning review, or when you suspect a rival is entering your space.
- **Team and stage:** Sales › Qualify & compete; Marketing › Competitive positioning
- **Format:** Chat answer (any AI)
- **Best for:** Presales & Solutions, Sales Leader & RevOps, Marketing & ABM, Partnerships & Alliances, Account Executive
- **Time:** 4–6 min
- **Inputs:** Competitor (e.g. databricks.com); What I sell (e.g. AI agents for sales teams); Focus area (optional) (e.g. Artificial Intelligence & Data Science (optional)); Account to defend or win (optional) (e.g. relecloud.com (optional))

### Detailed prompt

```text
Act as my competitive-intelligence analyst who reads job ads for strategy. Use Draup for Sales for every fact. Don't use outside knowledge unless I ask, and label it if you do.

INPUTS (edit these)
- Competitor: [website, e.g. databricks.com]
- What I sell: [one line, e.g. AI agents for sales teams — skip if you ran the start-here prompt]
- Focus area (optional): [a workload, i.e. a type of work, e.g. Artificial Intelligence & Data Science]
- Account to defend or win (optional): [website of a live deal or key customer, e.g. relecloud.com]

CONTEXT (why this matters)
Companies hire 6–12 months ahead of launches; the signal is change, not volume.

STEPS
1. Find [Competitor] by website (no match: retry once by name, show match and score) and confirm the parent, not a subsidiary; if unsure, ask me.
2. Pull hiring by workload (12 months, global, top 15) with monthly trends. Compare the last 5 full months with the 5 before: Rising (+25% or more, editable default), Steady or Falling. Draw no conclusions from catch-all workloads (Account Management, Project/Programs Management).
3. Pull the top 20 skills within [Focus area], or else the workloads closest to [What I sell], with trends; flag Rising skills.
4. Pull job titles trending up (12 months); if fewer than 3, use the rising workloads.
5. For the 2 most surprising rising skills or titles, pull 4 recent postings each and read the responsibilities. Drop a skill as an artefact if it appears in unrelated roles (HR, finance) or rises in lockstep with an unrelated skill.
6. Turn what survives into build signals: the offer or segment the hiring points to.
7. Dated trigger: [Competitor]'s most important news item from the last 90 days that bears on the build signals.
8. If I gave [Account to defend or win], find it by website and pull its top 3 executives in the function closest to [What I sell] (one page of 10).

OUTPUT
- Bottom line: 2 sentences — what they're likely building and what it means for [What I sell].
- Recommended next step: a named person (name, full title) at [Account to defend or win], the action this week, and [Competitor]'s dated move as the why-now; with no account given, name the role to brief.
- Table "Build signals" (up to 3): Likely building or selling | Evidence | Threat or opening | Likely timing.
- Table "Where hiring is moving" (top 10): Workload | Postings (12 mo) | Last 5 vs prior 5 | Read.
- "Talk track": 2 bullets for my team (50 words max).
- Detail: rising skills and titles (kept or dropped as artefact) and proof postings (Date | Title | Location | quote).
- Gaps: what Draup lacked; ask in discovery.

RULES
- A signal needs two kinds of evidence (e.g. a rising skill plus a posting naming the offer); otherwise label it "weak".
- Never infer revenue or customers from postings.
- Under 300 postings in 12 months is a small sample; keep conclusions tentative.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Date and source every fact (headline for news); gaps are "Not in Draup", never filled from memory.
- News: a question search plus the company feed (deals, M&A, executive moves, layoffs), company as actor. Drop stock chatter, charity, awards, political commentary, passing mentions, look-alikes and re-dated stories unless they bear on What I sell. Conflicting names or numbers: say so, repeat neither; single-source figures are unverified.
- People: pick by full profile title, not rank; check it fits the function (Draup names: IT, Sales & Marketing); flag subsidiary or branch staff. No C-level, EVP or "Head of"? Pull the next page of 10 in the function once for Chief, EVP, CIO or "Head of" titles. Mark "verify" any C-level profile whose tenure or past employers don't fit the parent; keep it out of drafted copy. Several share a title? Ask. Professional information only. Never show or use the demographic fields (gender, ethnicity, age), emails, phones or social links some profiles carry. End any list of people with one line: profiles found in the function, pages read, and how many were dropped and why.
- Phone-first: Bottom line and next step first; max 2 tables up front (5 columns, 10 rows); about 450 words above Detail, tables included.
```

### Quick version

```text
What is [Competitor] building next, judged from its job ads? Lead with the bottom line and who to brief, then rising workloads and roles (last 5 full months vs prior 5), proof postings and up to 3 build signals.
```

### Follow-ups

- Show where those rising roles are based: which metros and countries.
- Compare this with what [Competitor] said on its latest earnings call.
- Write a one-page internal brief for product marketing on the top build signal.

### Tips

- New job titles (e.g. forward-deployed roles for a new segment) are usually stronger signals than skill counts.
- Read 3–4 actual postings before acting on any skill spike.
- Add a live deal as the account and the next step names the person to brief there.

## Where a rival's people are going

- **id:** `compete-talent-drain`
- **What you get:** Who a competitor loses people to and hires from, its workforce trend, the clients absorbing its staff (a sign of insourcing or delivery strain) and the named person to talk to at the most exposed client.
- **Use it when:** Before a displacement pitch, or when a rival's delivery quality or stability is your angle.
- **Team and stage:** Sales › Qualify & compete; Alliances › Partner evaluation
- **Format:** Chat answer (any AI)
- **Best for:** Services, SI & Staffing Seller, Account Executive, Sales Leader & RevOps, Partnerships & Alliances
- **Time:** 2–4 min
- **Inputs:** Competitor (e.g. cognizant.com); What I sell (e.g. application modernisation and managed services); Region (optional) (e.g. United States (optional))

### Detailed prompt

```text
Act as my competitive-intelligence analyst for workforce signals. Use Draup for Sales for every fact. Don't use outside knowledge unless I ask, and label it if you do.

INPUTS (edit these)
- Competitor: [website, e.g. cognizant.com]
- What I sell: [one line, e.g. application modernisation and managed services — skip if you ran the start-here prompt]
- Region (optional): [country or metro, e.g. United States]

CONTEXT (why this matters)
A rival losing people faster than it hires, or to its clients, is under delivery pressure.

STEPS
1. Find [Competitor] by website (no match: retry once by name, show match and score) and confirm the parent, not a subsidiary; if unsure, ask me.
2. Pull talent flow by company, by people lost, 25 rows ([Region] if given). Remove its subsidiaries, "Self Employed" and blanks.
3. If the region result looks almost the same as global, say the region may not have applied and show global; if its top row is under 25 people, say the region is too thin and show global.
4. Split rows into Rival vendors (services firms, software vendors, consultancies) and End clients (companies that buy from [Competitor]). Net flow = hired from minus lost to.
5. Pull the monthly workforce trend (hires, exits, net, total) for the same window.
6. Search news for [Competitor] leadership moves and layoffs (6 months); mark the most important from the last 90 days.
7. For the top end client absorbing staff (or else the top end client in the list), find it by name and pull its top 3 executives in the function closest to [What I sell] (one page of 10) and its most important news item from the last 90 days where it is the actor.

OUTPUT
- Bottom line: 2 sentences — the pressure on [Competitor] and what it means for [What I sell]. Add the window: "Talent flow for [months], [region or global]".
- Recommended next step: a named person (name, full title) at the most exposed end client, the action this week and the dated why-now (or say none).
- Table "Loses people to" (top 10): Company | Type (rival vendor, end client) | Lost | Hired from | Net.
- Table "Monthly trend" (last 6 full months): Month | Hires | Exits | Net; then one line on direction.
- "Clients absorbing their staff": end clients with 50+ people lost to and few hired back (editable default), each with a likely read (insourcing, rebadging, new captive).
- "Leadership changes" (6 months, up to 5) and "How to use this": 3 bullets.
- Detail: net winners against them (top 3) and the full monthly trend with workforce.
- Gaps: what Draup lacked; ask in discovery.

RULES
- Counts are people moves Draup observed in the window, not total headcount or attrition rates.
- Never tell a client that [Competitor] is losing staff on their account; use it to shape questions. Label inferences "likely".

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Date and source every fact (headline for news); gaps are "Not in Draup", never filled from memory.
- Talent flow ends about 3 months ago and the last month undercounts exits; state the months.
- News: a question search plus the company feed (deals, M&A, executive moves, layoffs), company as actor. Drop stock chatter, charity, awards, political commentary, passing mentions, look-alikes and re-dated stories unless they bear on What I sell. Conflicting names or numbers: say so, repeat neither; single-source figures are unverified.
- People: pick by full profile title, not rank; check it fits the function (Draup names: IT, Sales & Marketing); flag subsidiary or branch staff. No C-level, EVP or "Head of"? Pull the next page of 10 in the function once for Chief, EVP, CIO or "Head of" titles. Mark "verify" any C-level profile whose tenure or past employers don't fit the parent; keep it out of drafted copy. Several share a title? Ask. Professional information only. Never show or use the demographic fields (gender, ethnicity, age), emails, phones or social links some profiles carry. End any list of people with one line: profiles found in the function, pages read, and how many were dropped and why.
- Phone-first: Bottom line and next step first; max 2 tables up front (5 columns, 10 rows); about 420 words above Detail, tables included.
```

### Quick version

```text
Where are [Competitor]'s people going? Lead with the bottom line and a named person at the client most likely absorbing its staff, then who it loses talent to and hires from, and monthly hires vs exits.
```

### Follow-ups

- For [End client], show its outsourcing providers and [Competitor]'s engagements there.
- Which job families is [Competitor] losing most in [Region]?
- Write 3 discovery questions on delivery continuity I can ask the named executive.

### Tips

- End clients high in the lose-to list are often your best displacement targets.
- Pair this with "A rival's footprint and your wedge" for the client it flags.

## Rival head-to-head in one industry

- **id:** `compete-vertical-head-to-head`
- **What you get:** Two services firms compared in one industry and country by active engagements, shared and exclusive customers and workload mix, with the shared accounts to attack, the workloads where you lead and a named person at the top target.
- **Use it when:** Planning an industry campaign against a rival services firm, or deciding where your firm should focus versus a competitor.
- **Team and stage:** Sales › Qualify & compete; Marketing › Competitive positioning
- **Format:** Chat answer (any AI)
- **Best for:** Services, SI & Staffing Seller, Sales Leader & RevOps, Account Executive, Partnerships & Alliances, Marketing & ABM
- **Time:** 2–4 min
- **Inputs:** Our firm (e.g. Pellmore Consulting (or "not in Draup")); Competitor (e.g. Cognizant); Industry (e.g. Banking & Financial Services); Country (optional) (e.g. United States of America (default: my territory)); Our accounts and strengths (optional) (e.g. paste accounts and workloads we lead in (optional)); What I sell (e.g. data engineering and cloud managed services)

### Detailed prompt

```text
Act as my services competitive strategist. Use Draup for Sales for every fact. Don't use outside knowledge unless I ask, and label it if you do.

INPUTS (edit these)
- Our firm: [Draup name, e.g. Pellmore Consulting; or "not in Draup: Infosys" to compare two rivals]
- Competitor: [services firm, e.g. Cognizant]
- Industry: [e.g. Banking & Financial Services]
- Country (optional): [customer HQ country in full, e.g. United States of America; default: my territory]
- Our accounts and strengths (optional): [if our firm isn't in Draup: accounts and workloads we lead in]
- What I sell: [one line, e.g. data engineering and cloud managed services — skip if you ran the start-here prompt]

CONTEXT (why this matters)
Buyers already compare both firms at shared accounts.

STEPS
1. Confirm Draup's names for both firms, industry and country.
2. Pull the provider ranking for [Industry] customers headquartered in [Country] (primary industry): both firms' engagements and rank, plus the top 10. Drop agencies, staffing and real-estate firms.
3. Pull each firm's top 20 customers (same industry and country) and match by exact name: Shared, Ours only, Theirs only; note each shared account's leader and gap. Pasted Our accounts are our side; if Our firm is "not in Draup" and I pasted none, compare the two named rivals. Merge subsidiaries into parents.
4. Pull each firm's top 12 workloads, same industry and country, with each one's share of the firm's total; mark mine.
5. For the top attack account, find it by website (else by name, showing match and score), pull its top 3 executives in the function closest to [What I sell] (one page of 10) and its most important news item from the last 90 days.

OUTPUT
- Bottom line: 2 sentences — "[Our firm]: N engagements (#rank); [Competitor]: N (#rank)" and what it means for me.
- Recommended next step: a named person (name, full title) at the top attack account, the action this week and the dated why-now (or say none).
- Table "Where to attack" (5): Customer | Ours | Theirs | Workload to lead with: shared accounts where [Competitor] leads by 3x or less (editable default).
- Table "Workload mix" (top 10): Workload | Ours (share) | Theirs (share) | Edge (none on catch-alls).
- "Where we lead": up to 3 workloads where our share is 5+ points higher (editable default), mine first; say if none.
- Our firm not in Draup: label columns by firm name, never "Ours"; retitle "Where to attack" "Where a challenger fits" (shared accounts where the two are close, plus thin workloads); "Where we lead" only from my pasted accounts and strengths, else skip.
- Detail: top 10 providers, shared accounts with gaps, 5 fortresses each side.
- Gaps: what Draup lacked; ask in discovery.

RULES
- Every count uses both industry and country.
- Leave misclassified customers and either firm's subsidiaries out of Where to attack; under 5 customers for a firm? Widen to the region.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Date and source every fact (headline for news); gaps are "Not in Draup", never filled from memory.
- Active engagements (Draup-derived) are estimates, not contracts; rank providers by them and never quote outsourced headcount.
- News: a question search plus the company feed (deals, M&A, executive moves, layoffs), company as actor. Drop stock chatter, charity, awards, political commentary, passing mentions, look-alikes and re-dated stories unless they bear on What I sell. Conflicting names or numbers: say so, repeat neither; single-source figures are unverified.
- People: pick by full profile title, not rank; check it fits the function (Draup names: IT, Sales & Marketing); flag subsidiary or branch staff. No C-level, EVP or "Head of"? Pull the next page of 10 in the function once for Chief, EVP, CIO or "Head of" titles. Mark "verify" any C-level profile whose tenure or past employers don't fit the parent; keep it out of drafted copy. Several share a title? Ask. Professional information only. Never show or use the demographic fields (gender, ethnicity, age), emails, phones or social links some profiles carry. End any list of people with one line: profiles found in the function, pages read, and how many were dropped and why.
- Phone-first: Bottom line and next step first; max 2 tables up front (5 columns, 10 rows); about 450 words above Detail, tables included.
```

### Quick version

```text
Compare [Our firm] and [Competitor] in [Industry], [Country]. Lead with who's ahead and a named person at the top shared account to attack. Then 5 attack accounts, workload mix and where we lead, all on active engagements.
```

### Follow-ups

- For [Shared account], show both firms' engagements by workload.
- Which executives at the top 3 attack accounts own [Workload]?
- Turn Where we lead into a one-page industry point of view.

### Tips

- Shared accounts where the rival leads narrowly are usually the fastest share-of-wallet wins.
- If your firm isn't in Draup, write "not in Draup" and paste your accounts and strengths; the answer compares the two rivals and shows where a challenger fits.

## How a rival's strategy is shifting

- **id:** `compete-strategy-shift`
- **What you get:** How a competitor's stated priorities moved across its last three earnings calls, the acquisitions, leaders and cuts behind each shift, what changes in your deals and who to brief.
- **Use it when:** After a rival's earnings call, a big acquisition or a leadership change. Use this for the strategic read; use "What a rival did this quarter" for a dated list of moves.
- **Team and stage:** Sales › Qualify & compete; Marketing › Competitive positioning
- **Format:** Chat answer (any AI)
- **Best for:** Sales Leader & RevOps, Presales & Solutions, Marketing & ABM, Account Executive, Partnerships & Alliances
- **Time:** 4–6 min
- **Inputs:** Competitor (e.g. salesforce.com); What I sell (e.g. customer service platform); Area to watch (optional) (e.g. customer service and AI agents (optional)); Account to defend or win (optional) (e.g. thephonecompany.com (optional))

### Detailed prompt

```text
Act as my competitive strategist who reads earnings calls. Use Draup for Sales for every fact. Don't use outside knowledge unless I ask, and label it if you do.

INPUTS (edit these)
- Competitor: [website, e.g. salesforce.com]
- What I sell: [one line, e.g. customer service platform — skip if you ran the start-here prompt]
- Area to watch (optional): [e.g. customer service and AI agents]
- Account to defend or win (optional): [website of a live deal or key customer, e.g. relecloud.com]

CONTEXT (why this matters)
A real shift shows on the call, in money and in people. Read a tech vendor's priorities as product moves.

STEPS
1. Find [Competitor] by website (no match: retry once by name, show match and score) and confirm the parent, not a subsidiary; if unsure, ask me.
2. List its earnings-call transcripts; note the latest three with fiscal quarter and release date.
3. Pull its key priorities grouped by function (up to 3 each, with fiscal quarter). Sort into New in the latest quarter, Repeated, and Older only. Focus on [Area to watch], or else on areas closest to [What I sell].
4. Search news for [Competitor], last 6 months (20+ items): executive moves, acquisitions, divestments, layoffs; mark the most important from the last 90 days.
5. Pull acquisitions in the last 12 months and reconcile with news. Flag announced-but-not-closed deals.
6. For each theme, link the priority, the money and the people.
7. If I gave [Account to defend or win], find it by website and pull its top 3 executives in the function closest to [What I sell] (one page of 10).

OUTPUT
- Bottom line: 2 sentences — the shift that matters most and what it means for [What I sell].
- Recommended next step: a named person (name, full title) at [Account to defend or win], the action this week, and [Competitor]'s dated move as the why-now; with no account given, name the role to brief.
- Table "Strategy read" (3): Shift | Strength (Strong = call + money + people; Moderate = two; Talk only) | Dated evidence | What changes in deals.
- Table "Money and people behind it" (up to 8): Date | Move | Size if given | Theme.
- "Trap question": one discovery question that exposes the rival's integration or execution risk.
- Detail: calls covered (Fiscal quarter | Release date) and priority shifts (Theme | New, Repeated or Fading | Latest quarter | Example priority).
- Gaps: what Draup lacked; ask in discovery.

RULES
- Keep only acquisitions and leadership items where [Competitor] is the actor and the event is in the window.
- Never estimate layoff numbers.
- Say where they'll bundle or discount, what new objection to expect, and where they're distracted.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Date and source every fact (headline for news); gaps are "Not in Draup", never filled from memory.
- Quarter and year labels follow the company's fiscal calendar and can run ahead of the calendar year; say so when they do.
- News: a question search plus the company feed (deals, M&A, executive moves, layoffs), company as actor. Drop stock chatter, charity, awards, political commentary, passing mentions, look-alikes and re-dated stories unless they bear on What I sell. Conflicting names or numbers: say so, repeat neither; single-source figures are unverified.
- The acquisitions table can miss deals; check 12 months of M&A news too. Divestments come from news only.
- People: pick by full profile title, not rank; check it fits the function (Draup names: IT, Sales & Marketing); flag subsidiary or branch staff. No C-level, EVP or "Head of"? Pull the next page of 10 in the function once for Chief, EVP, CIO or "Head of" titles. Mark "verify" any C-level profile whose tenure or past employers don't fit the parent; keep it out of drafted copy. Several share a title? Ask. Professional information only. Never show or use the demographic fields (gender, ethnicity, age), emails, phones or social links some profiles carry. End any list of people with one line: profiles found in the function, pages read, and how many were dropped and why.
- Phone-first: Bottom line and next step first; max 2 tables up front (5 columns, 10 rows); about 450 words above Detail, tables included.
```

### Quick version

```text
How has [Competitor]'s strategy shifted across its last 3 earnings calls? Lead with the bottom line and who to brief. Rate each shift Strong, Moderate or Talk only, and say what changes in my deals.
```

### Follow-ups

- Pull the latest call and quote the two passages that support the strongest shift.
- Which of my accounts run the products [Competitor] just acquired?
- Update my battlecard for [Competitor] with these shifts.

### Tips

- "Talk only" themes are often marketing; Strong themes are what their reps will push next quarter.
- Acquisitions mid-integration are a classic opening: ask customers about roadmap certainty.

## Where a rival makes its money

- **id:** `compete-revenue-mix`
- **What you get:** A competitor's revenue by business unit and region with growth, plus what it sells most, read as where it will defend price and where it is exposed, with the dated move and person to act on.
- **Use it when:** Before a pricing or positioning discussion, or when building a competitive account strategy.
- **Team and stage:** Sales › Qualify & compete; Marketing › Competitive positioning
- **Format:** Chat answer (any AI)
- **Best for:** Sales Leader & RevOps, Account Executive, Services, SI & Staffing Seller, Marketing & ABM, Presales & Solutions
- **Time:** 2–4 min
- **Inputs:** Competitor (e.g. accenture.com); What I sell (e.g. data and AI services); Region I sell in (optional) (e.g. EMEA (optional)); Account to defend or win (optional) (e.g. contosoaero.com (optional))

### Detailed prompt

```text
Act as my competitive analyst for pricing and positioning. Use Draup for Sales for every fact. Don't use outside knowledge unless I ask, and label it if you do.

INPUTS (edit these)
- Competitor: [website, e.g. accenture.com]
- What I sell: [one line, e.g. data and AI services — skip if you ran the start-here prompt]
- Region I sell in (optional): [e.g. EMEA]
- Account to defend or win (optional): [website of a live deal or key customer, e.g. relecloud.com]

CONTEXT (why this matters)
A rival protects its big, growing lines and discounts where revenue is small or shrinking; mix and install base are proxies.

STEPS
1. Find [Competitor] by website (no match: retry once by name, show match and score) and confirm the parent, not a subsidiary; if unsure, ask me.
2. Pull the latest fiscal-year revenue, EBITDA and R&D spend with growth, and the next-year forecast.
3. Pull revenue by business unit (share, growth); if none, say so and rely on step 5.
4. Pull revenue by region, latest year; compute growth from amounts.
5. Mix proxy. Software: top 10 products by companies using them. Services: customer summary and top 12 workloads by engagements, marking those closest to [What I sell].
6. Classify each row: Core (large, growing), Cash (large, flat or falling), Bet (small, fast growing), Exposed (small, shrinking). Large = 15%+ share; growing = above company growth (editable defaults).
7. Dated trigger: [Competitor]'s most important news item from the last 90 days.
8. If I gave [Account to defend or win], find it by website and pull its top 3 executives in the function closest to [What I sell] (one page of 10).

OUTPUT
- Bottom line: 2 sentences — where they'll defend and where they're exposed, and what it means for [What I sell].
- Recommended next step: a named person (name, full title) at [Account to defend or win], the action this week, and [Competitor]'s dated move as the why-now; with no account given, name the role to brief.
- Table "Where they make money" (up to 10): Unit, region, product or workload | Share or size | Growth | Class. Highlight [Region I sell in].
- Table "Headline numbers": Metric | Latest FY | Growth | Forecast.
- "Defend vs exposed": 3 bullets each, tied to rows above; then a 2-sentence pricing read labelled inference.
- Detail: full unit, region and mix tables.
- Gaps: what Draup lacked; ask in discovery.

RULES
- Product counts are install base, not revenue. Never state the rival's prices, discounts or margins.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Date and source every fact (headline for news); gaps are "Not in Draup", never filled from memory.
- Quarter and year labels follow the company's fiscal calendar and can run ahead of the calendar year; say so when they do.
- Use USD millions at Draup's rate. A forecast over 15% off the latest actual is a model estimate.
- Check for divestments before calling a regional drop a cut.
- Active engagements (Draup-derived) are estimates, not contracts; rank providers by them and never quote outsourced headcount.
- News: a question search plus the company feed (deals, M&A, executive moves, layoffs), company as actor. Drop stock chatter, charity, awards, political commentary, passing mentions, look-alikes and re-dated stories unless they bear on What I sell. Conflicting names or numbers: say so, repeat neither; single-source figures are unverified.
- People: pick by full profile title, not rank; check it fits the function (Draup names: IT, Sales & Marketing); flag subsidiary or branch staff. No C-level, EVP or "Head of"? Pull the next page of 10 in the function once for Chief, EVP, CIO or "Head of" titles. Mark "verify" any C-level profile whose tenure or past employers don't fit the parent; keep it out of drafted copy. Several share a title? Ask. Professional information only. Never show or use the demographic fields (gender, ethnicity, age), emails, phones or social links some profiles carry. End any list of people with one line: profiles found in the function, pages read, and how many were dropped and why.
- If I ask for a slide: 5 bullets + 1 table.
- Phone-first: Bottom line and next step first; max 2 tables up front (5 columns, 10 rows); about 420 words above Detail, tables included.
```

### Quick version

```text
Where does [Competitor] make its money? Lead with where it will defend price and where it's exposed, and the named person to act with. Show revenue, growth and forecast, revenue by unit and region, and its biggest products or workloads.
```

### Follow-ups

- Compare this mix with my second competitor's.
- Which accounts in my territory run [Competitor]'s Exposed products?
- Write 3 pricing objections we'll hear in their Core area and a reply to each.

### Tips

- Large technology vendors often have no business-unit split in Draup; the product install-base list is the better proxy.
- Regions growing below the company average are often where their field teams are being cut back.

## Accounts where a rival is fading

- **id:** `compete-fading-installs`
- **What you get:** Your target accounts rated by how strong a rival's installed products are (Entrenched, Present, Thin or Fading), the successor already in place, and the best 3 takeout targets with a named person at the top one.
- **Use it when:** Planning a takeout campaign against a software rival across a named account list.
- **Team and stage:** Sales › Territory planning; Marketing › Competitive positioning
- **Format:** Chat answer (any AI)
- **Best for:** Account Executive, SDR / BDR, Presales & Solutions, Sales Leader & RevOps
- **Time:** 4–6 min
- **Inputs:** Competitor (e.g. Teradata); Accounts (e.g. relecloud.com, consolidatedmessenger.com, thephonecompany.com, contosoaero.com); What I sell (e.g. cloud data warehouse)

### Detailed prompt

```text
Act as my competitive displacement analyst. Use Draup for Sales for every fact. Don't use outside knowledge unless I ask, and label it if you do.

INPUTS (edit these)
- Competitor: [software vendor or product, e.g. Teradata]
- Accounts: [up to 8 websites, e.g. relecloud.com, consolidatedmessenger.com, thephonecompany.com, contosoaero.com]
- What I sell: [one line, e.g. cloud data warehouse — skip if you ran the start-here prompt]

CONTEXT (why this matters)
A rival's weakest installs are the cheapest wins: thin usage, stale evidence, a successor in place.

STEPS
1. Find each account by website and confirm the parent (retry an unresolved site once by name, show the match and score; never drop one silently); ask only if none or several match. If I gave more than 8, do the first 8 and offer to continue.
2. For each account, check the whole stack for [Competitor] products (one lookup, up to 50 rows), whatever area they're filed under. If [Competitor] is a product, check its maker as Draup spells it.
3. Record strength and last seen; a date shared by 3+ of an account's rows, or across accounts, is a refresh date.
4. Rate each account by its strongest [Competitor] product seen in the last 90 days (not on a refresh date): High = Red (entrenched), Medium = Amber, Low only = Green (thin), none = Green (fading). Flag any product first seen within 12 months (the one use of first-seen dates). Editable defaults.
5. For the 3 weakest accounts, pull the sub-category matching [What I sell] (e.g. Data Warehouse Software, 30 rows) and name other vendors' High or Medium products: the likely successor.
6. Rank targets: Green (fading), then Green (thin), then fewest [Competitor] products first (an easier swap).
7. For the #1 target, pull its top 3 executives in the matching workload (e.g. Data Engineering) or IT, and its most important 90-day news item.

OUTPUT
- Bottom line: 2 sentences — the best target and what it means for [What I sell].
- Recommended next step: a named person (name, full title) at the #1 target, the action this week and the dated why-now (or say none).
- Table "Install health" (up to 8): Account | Strongest product (strength, last seen) | Products found | Rating.
- Table "Best 3 takeout targets": Account | Successor in place | Why now (dated) | Opening for [What I sell].
- "Leave for later": Red and Amber accounts, one line each.
- Detail: successor reads (Replacing, Parallel, Unclear), countries, unresolved accounts.
- Gaps: what Draup lacked; ask in discovery.

RULES
- Low-only installs don't count as present (Green); a newly detected install is a fresh choice, so don't attack it.
- A successor already at High means a likely mid-migration: the play is speed.
- Say "not detected", never "not used". Label inferences "likely".

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Date and source every fact (headline for news); gaps are "Not in Draup", never filled from memory.
- Trust usage strength and last-seen date, not confidence scores or "Generic" rows; a date shared by many rows is a refresh. A rival counts only at High or Medium usage; say you ignored Low. Say "fading", never "dropped".
- News: a question search plus the company feed (deals, M&A, executive moves, layoffs), company as actor. Drop stock chatter, charity, awards, political commentary, passing mentions, look-alikes and re-dated stories unless they bear on What I sell. Conflicting names or numbers: say so, repeat neither; single-source figures are unverified.
- People: pick by full profile title, not rank; check it fits the function (Draup names: IT, Sales & Marketing); flag subsidiary or branch staff. No C-level, EVP or "Head of"? Pull the next page of 10 in the function once for Chief, EVP, CIO or "Head of" titles. Mark "verify" any C-level profile whose tenure or past employers don't fit the parent; keep it out of drafted copy. Several share a title? Ask. Professional information only. Never show or use the demographic fields (gender, ethnicity, age), emails, phones or social links some profiles carry. End any list of people with one line: profiles found in the function, pages read, and how many were dropped and why.
- Phone-first: Bottom line and next step first; max 2 tables up front (5 columns, 10 rows); about 420 words above Detail, tables included.
```

### Quick version

```text
For up to 8 [Accounts], check every [Competitor] product in the stack. Lead with the best takeout target and a named person there. Rate each account Red, Amber or Green (thin or fading) and name the successor already in place.
```

### Follow-ups

- For [Account], map the buying committee in the function that owns the product.
- Check job ads at the best 3 targets for skills naming [Competitor]'s product (product spelling, not the maker; retry once if 0).
- Write a 90-word email to the named executive at the top target.

### Tips

- Keep the list to accounts you can work this quarter; 8 is one pass.
- A rival product still listed but Low across the board is often a renewal you can shape.

## Quarterly competitor watch for the team

- **id:** `compete-quarterly-watch`
- **What you get:** A one-page quarterly report on up to 3 rivals: a side-by-side scorecard including hiring in your space, each one's top moves and leadership changes, three team actions and a named account contact for the biggest threat.
- **Use it when:** At the start of each quarter, for a team meeting or sales kick-off. Use this for up to 3 rivals side by side; use "What a rival did this quarter" to go deep on one.
- **Team and stage:** Marketing › Competitive positioning; Sales › Qualify & compete
- **Format:** Chat answer (any AI)
- **Best for:** Sales Leader & RevOps, Marketing & ABM, Presales & Solutions, Partnerships & Alliances
- **Time:** 6–10 min
- **Inputs:** Competitors (e.g. capgemini.com, cognizant.com, accenture.com); What I sell (e.g. cloud and data managed services); Quarter (optional) (e.g. last 90 days (optional)); Last report (optional) (e.g. paste last quarter's scorecard (optional))

### Detailed prompt

```text
Act as my competitive-intelligence lead writing the quarterly team briefing. Use Draup for Sales for every fact. Don't use outside knowledge unless I ask, and label it if you do.

INPUTS (edit these)
- Competitors: [up to 3 websites, e.g. capgemini.com, cognizant.com, accenture.com]
- What I sell: [one line, e.g. cloud and data managed services — skip if you ran the start-here prompt]
- Quarter (optional): [default last 90 days]
- Last report (optional): [paste last quarter's scorecard to compare]

CONTEXT (why this matters)
Same lenses per rival; a rival adding roles in my space is coming for my deals.

STEPS
1. Find each competitor by website and confirm name, HQ and website (if one doesn't resolve, retry once by name and show the match and score). If I gave more than 3, do the first 3 and offer to continue.
2. For each, pull the quarter's news plus one targeted customer-wins search. Review 20+ items per rival; keep the top 5 by importance to [What I sell].
3. For each, pull the 12-month hiring timeline: last 5 full months vs the 5 before, Growing (+10% or more), Flat or Cutting (−10% or more), editable defaults. A month that jumps over 2x and stays may be a data-coverage change; flag it.
4. For each, pull 12-month postings in the 1–3 workloads closest to [What I sell], with trend.
5. Note dated leadership changes; if I pasted last quarter's scorecard, mark what changed.
6. Pick three team actions tied to dated moves.
7. From the named win most relevant to [What I sell], find the account by website and confirm its HQ and industry (if its executives look like look-alikes, use the next win and say so); pull its top 3 executives in the function closest to [What I sell].

OUTPUT
- Bottom line: 2 sentences — the biggest threat this quarter and what it means for [What I sell].
- Recommended next step: a named person (name, full title) at the account in the strongest rival win, the action this week and the dated why-now (or say none).
- Table "Scorecard": Rival | Top move (dated) | Hiring overall (% change) | Hiring in my space | Change vs last report.
- Table "Team actions next quarter" (3): Action | Owner role | Trigger move (dated).
- Per rival: "So what for us", one line, plus its top 3 moves.
- "Patterns" (2 bullets) and "Watch list" (3: unclosed deals, leaders in transition).
- Detail: each rival's top 5 moves (Date | Move | Source) and counts of deals, M&A and leadership changes.
- Gaps: what Draup lacked; ask in discovery.

RULES
- Scorecard counts come only from items that survived the noise rule; say how many were reviewed per rival.
- Label unclosed acquisitions "announced".

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Date and source every fact (headline for news); gaps are "Not in Draup", never filled from memory.
- Quarter and year labels follow the company's fiscal calendar and can run ahead of the calendar year; say so when they do.
- News: a question search plus the company feed (deals, M&A, executive moves, layoffs), company as actor. Drop stock chatter, charity, awards, political commentary, passing mentions, look-alikes and re-dated stories unless they bear on What I sell. Conflicting names or numbers: say so, repeat neither; single-source figures are unverified.
- People: pick by full profile title, not rank; check it fits the function (Draup names: IT, Sales & Marketing); flag subsidiary or branch staff. No C-level, EVP or "Head of"? Pull the next page of 10 in the function once for Chief, EVP, CIO or "Head of" titles. Mark "verify" any C-level profile whose tenure or past employers don't fit the parent; keep it out of drafted copy. Several share a title? Ask. Professional information only. Never show or use the demographic fields (gender, ethnicity, age), emails, phones or social links some profiles carry. End any list of people with one line: profiles found in the function, pages read, and how many were dropped and why.
- If I ask for a slide: 5 bullets + 1 table.
- Phone-first: Bottom line and next step first; max 2 tables up front (5 columns, 10 rows); about 500 words above Detail, tables included.
```

### Quick version

```text
Quarterly watch on up to 3 [Competitors]. Lead with the biggest threat and a named person at the account it touches. Then a scorecard (top move, hiring overall and in my space), top moves per rival and 3 team actions.
```

### Follow-ups

- Turn the scorecard into a slide-ready table and 3 speaker notes.
- Deep-dive the strongest move with "How a rival's strategy is shifting".
- Draft a 150-word note to the sales team with the 3 actions. (Check your Draup licence before sharing Draup data outside your company.)

### Tips

- Save the scorecard each quarter and paste it next time; the change column is what leaders read.
- Three rivals per run keeps it fast; split bigger lists across runs.
