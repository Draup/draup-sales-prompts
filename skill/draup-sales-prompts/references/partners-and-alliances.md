# Partners and alliances

Pick, plan and grow co-sell motions with the partners already embedded in your accounts.

## Partner ecosystem map

- **id:** `partners-partner-map`
- **What you get:** Partners ranked by engagements in the relevant workloads and tech, where each is strong, and a co-sell or displace call for each.
- **Use it when:** Which GSIs and technology partners are active in this account or segment, and which fit our play? Shows which partners already hold sway in an account, and whether to team up or compete.
- **Team and stage:** Alliances › Partner discovery
- **Format:** Interactive page (Claude with artifacts)
- **Best for:** Partnerships & Alliances
- **Time:** 35–75 Draup calls
- **Inputs:** fill in the INPUTS block at the top of the prompt.

### Detailed prompt (interactive page)

Run this in Claude with artifacts turned on, or where you can save a self-contained .html file. Otherwise use the chat version or the quick version.

````text
You are the alliance lead mapping the partners around one play for one seller: who implements or powers the play, who sits beside the seller, who is in the way, where each is strong, and what to do with each. Build it from Draup data (through the Draup for Sales MCP connector) and the inputs below only: no web search, no outside knowledge about the seller, the account, the partners or the rivals (a partner tier you "know" is not evidence: it belongs in KNOWN PARTNERS). Work through every phase, collect the results into ONE JSON data block, check it, then render ONE self-contained HTML page (an artifact where your environment supports one) that follows the page spec and design system exactly. The page is internal to the seller's company. Nothing is sent.

=== INPUTS ===
SELLER (your company): [Company name or website]
ACCOUNT OR SEGMENT: [Account mode: one client by name or website. Segment mode: a vertical and a country or region, e.g. "US property and casualty insurance" or "UK retail banking".]
PLAY (the work, in your team's words): [e.g. "cloud, data and AI engineering", "Corvane Flow cloud migration"]
SELLER TYPE (optional): [Services / Product. Blank = decided from Draup.]
KNOWN PARTNERS (optional): [One per line: partner, tier or programme, anything else the team knows (named contacts, past co-sell wins). Shown as given.]
RIVALS (optional): [Rival platforms (product seller) or providers (services seller) to include, one per line.]
EXCLUDE (optional): [Firms to leave out of both lists.]
RUN DATE (optional): [today's date]

RUN DATE AND TOOL NAMES: if RUN DATE is blank or still shows the placeholder, use today's date. This prompt names Draup for Sales connector tools as they are listed at the time of writing. Connector versions can name a tool a little differently (with or without a _v3 ending, or with the words in another order, e.g. deals_get_landing_data and get_deals_landing_data). If a named tool is not in your connector, use the tool whose name and description return the same data, and add one line to the page's method notes (or its gaps list, if the page has no method notes) saying which tool you used instead. If no tool returns that data, say so on the page and carry on. Some Draup tools always read up to today whatever dates you pass (hiring timelines, tech stack trends): if RUN DATE is in the past, say so on the page.

=== DEFINITIONS (use these everywhere) ===
- Fact: one statement that equals what a Draup record says (or what the team gave in the inputs), with its tool, record and as-of date. Every fact sits on a ledger row. Status: draup (Draup says it, or a count, share or change you computed from Draup records by a printed rule: note "computed" and the arithmetic), inferred_link (your reading: a play-to-workload mapping, a capability class, an alliance level read from news words, a selection you made, an estimate), or seller_input (from the inputs, as given). Ledger ids: f1, f2, ...
- Fact marker: in any prose field, write {{f3|the words that state fact f3}} to highlight words backed by ledger row f3, [[fill_in_token]] for something the team must supply (an unknown partner tier; write one fill-in per unknown as [[<Seller short> <Partner short> partner tier]] and reuse the same token in the alliance line and the ask), and **bold** for emphasis. Every marker id must exist on the ledger.
- Windows (write them into meta.windows before Phase 1, one entry per window, the key a short label and the value the dates; Draup date filters take MM-DD-YYYY):
  HIRE12 = the last 12 whole months of job postings (capability);
  NOW and PRIOR = the last three whole months before RUN DATE against the same three months a year earlier (bench and hiring trend);
  NEWS = the 24 months ending the day before RUN DATE, by Draup capture date (alliance evidence);
  RECENT = deal records dated, and products first evidenced, in the 18 months to RUN DATE (momentum; deal records are dated to the month and lag two to eight months: print the newest month you saw; when the newest deal month for the scope is more than nine months before RUN DATE, start the deal-record part of RECENT eighteen months before that newest month instead, and say so in a gap);
  CURRENT = a tech stack row counts only when its last evidence date is in the 24 months to RUN DATE.
  On RUN DATE 2026-12-05: HIRE12 12-01-2025 to 11-30-2026; NOW 09-01-2026 to 11-30-2026 against PRIOR 09-01-2025 to 11-30-2025; NEWS 12-05-2024 to 12-04-2026; RECENT 2025-06 or later; CURRENT last evidence 2024-12 or later. No forecasts.
- Mode: Account when ACCOUNT OR SEGMENT names one company; Segment when it names a vertical (with or without a place). Segment filters are Draup's: "primary_verticals" (an exact Draup vertical such as "Insurance" or "Banking & Financial Services": resolve it from get_account_details_v3 of one well-known company in the segment, never guess; a wrong value such as "Banking" returns {} with no error) and "hq_locations" (a Draup country name: "United States of America", not "United States"). When the input names a narrower business than the Draup vertical ("property and casualty insurance", "banking" inside Banking & Financial Services), take the top ten accounts whose business matches it (check sub_verticals in get_account_details_v3 when in doubt), name every account you skipped (payments firms, card networks, asset managers, life insurers) in a gap, and record the selection as an inferred_link fact. Write scope.hq short, as "US-headquartered".
- Read mode: full read when you can run code (save every Draup result to a file and work from scripts and compact summaries; small results come back inline: save them with code straight after each call, copying the returned text exactly; never retype a figure from memory; when you page a large read, dedupe rows by id). Light read otherwise: at most eight partners per list, one page per paged call, stack reads at five segment accounts, no bench trend; write one compact line per row you keep straight after each call. Say which mode on Method and in a gap.
- Items marked (services) apply only to services sellers; (product) only to product sellers; (account) and (segment) only to that mode.
- Seller type: Services = 1,000 or more Draup deal records naming the seller as a provider, or deal records at least three times the accounts using its top real product (skip Store, marketplace and "(Generic Product)" rows); Product = its top product on 1,000 or more accounts with fewer deal records than that; otherwise the side with more evidence, saying why. A SELLER TYPE input overrides. Record both numbers in meta.seller_type_reason (count accounts on a product with get_universe_companies_count_v3 {"response_data":{"tech_stacks":{"or":["<product>"]}}}). A product seller usually has no deal records as a provider: deal calls about its technology use the keywords filter with its product or brand name (meta.seller_key).
- Renamed providers: deal rows can carry a provider under both its old and new name in one scope ("Pellmore Consulting Limited" and its former name "Pellmore Partners Limited"). Query both names, show both counts, never add them together, and record a gap.
- Renamed sellers: when get_account_id returns the seller only as an ai_suggested match or with a score under 0.9, use the Draup name and print both names on Method. Search news and postings under former names and acquired brands too.
- The play map: find the exact workload names first with get_deals_workloads_v3 on the client or segment filters (limit 60) and pick only from that list; print rejected near-matches in meta.play_map. Services, two to eight Draup workloads that the play's words name, never generic workloads (Project/Programs Management, Account Management, Business Development, Marketing, Talent Acquisition, Customer Success); product, the technology keyword (the seller's brand or main product as Draup deal text writes it, e.g. "Corvane", "Tessaline") plus the Draup workloads tagged on the stack rows of the seller products the play names (two to five workloads, not every workload on every seller row). When the play names a product Draup has no row for (a new or renamed product), map its predecessor or nearest row and record a gap. The map is an inferred_link fact; print it in meta.play_map.
- Exclusions (always; when Draup cannot tell whether a firm is a staffing firm, keep it, call it Watch and add a gap): staffing firms, recruiters and job boards (names such as TEKsystems, Randstad, Adecco, ManpowerGroup, Kforce, Insight Global, Robert Half, Kelly, PageGroup, Pyramid Consulting, Net2Source, Jobs via Dice and any name with Staffing, Recruit, Talent, Jobs or Careers in it), the client or the segment's own companies (an insurer appearing in a bench list), open-source foundations and generic software (Apache Software Foundation, Python Software Foundation, Linux Foundation, Eclipse Foundation, "(Generic Product)" rows) on list 1, the seller itself on the partner lists, and every EXCLUDE name. Draup's talent tools ignore their exclusions filter: drop these by name and list every name dropped in meta.exclusions.
- Draup records, not value: usage index is evidence strength, not licences or spend; deal records and engagements are counts, not money; a blank means "not in the top rows Draup returned", never zero.

=== WHO GOES ON EACH LIST ===
List 1 (partners, fit out of 10), at most 12:
  Services: technology vendors behind the play. Account: developers with CURRENT products at the client in the play workloads (get_account_tech_stack_products_v3 with the workloads filter), ranked by weighted presence (below); keep the top 12 after merging one company's developer names (Draup splits some: "Skyvault Cloud, Inc." and "Skyvault.com"; a parent and the AI lab it owns; merge only names of one company and list each merge in a gap). Segment: developers with CURRENT products in the play workloads at the segment's top ten accounts, ranked by weighted presence summed across the ten accounts (each indexed product High 3, Medium 2, Low 1), then accounts seen. Large banks or insurers run nearly every big vendor, so accounts seen alone does not tell vendors apart.
  Product: GSIs, consultancies and SIs. Account: providers with deal records at the client naming the technology keyword (get_deals_service_provider_v3 customers + keywords); when fewer than four come back, add providers by active engagements in the play workloads at the client and say so. Segment: providers by deal records naming the keyword in the segment (keywords + primary_verticals + hq_locations). Cut ties at the twelfth place by bench (capability postings), then by the newest record month. Add up to two providers outside the cut when the seller's own news names them with programme words (partner, alliance, a tier); they are partners the team will ask about; say so in their line. Tag each provider's kind from its records and name: GSI (systems integrator or IT services), Consulting, CRO (clinical research), or Agency (marketing, media or communications); agencies and CROs can be partners, but an agency cannot be called Co-sell or Recruit (cap it at Develop and say why). A firm that also sells a product competing with the seller's (a CRO with its own CRM) stays on list 1 with a caution in its line and a gap.
List 2, at most 12 (rivals and specialists for services, technology partners and rival platforms for product):
  Services rivals: Account: providers with active engagements at the client in the play workloads (the engagement table with the workloads filter), the top eight after exclusions. Segment: providers by deal records in the play workloads in the segment, the top eight after exclusions (drop segment companies that appear as providers, such as a bank's own technology arm). Specialists: up to four providers with strength 0 to 2 that lead or hold a play workload where the seller has no records or fewer than a tenth of that workload leader's records (account: at the client; segment: in the segment). The seller's own row (role "us", kind "Us", rank 0, call "Us") sits on list 2 with its strength scores for comparison and is never ranked.
  Product technology partners: developers with a CURRENT product at High or Medium index in the play workloads at the client (account) or at three or more of the top ten accounts (segment); test overlap per product, so a developer stays when it has at least one such product outside every seller G2 sub-category; drop horizontal infrastructure and office tools (cloud hyperscalers, office suites, email, collaboration, conferencing), web content and site builders, ad servers and writing assistants unless a play workload is theirs; rank by usage-weighted products (High 3, Medium 2) and take the top eight. Up to two developers that the seller's news names with programme words join even outside the play workloads (a data platform partner), with a line saying so.
  Product rival platforms: developers with a High or Medium product in one of the seller's own G2 sub-categories (exactly as the seller's stack rows write them) or in a neighbouring sub-category named from the play's words (for a CRM play: CRM, sales force automation, customer data, marketing automation), at the client or the top ten accounts, plus every RIVALS name; drop catch-all sub-categories that hold any software for the vertical ("Pharma and Biotech Software", "Enterprise Content Management") unless the product does what the seller's product does, and drop horizontal suites; rank by usage-weighted products and keep at most four.
KNOWN PARTNERS not found by these rules are still added to the list they belong to, scored on what Draup holds, with a gap saying they came from the team.

=== THE SCORES (ours; print them in meta.fit_rules and meta.strength_rule) ===
Tercile rule: among the positive values on one list, rank 0 is the largest; with n positive values, the top third (rank under n/3) scores 3, the middle third (under 2n/3) 2, the rest 1; zero or missing scores 0; ties share the higher band. Small spreads: when the positive values hold five or fewer distinct numbers, band by distinct value instead (the largest 3, the next 2, the rest 1), so a list of one-record providers does not all score 2; where a factor prints fixed bands, use them; say which in meta.resolution. Product list 2 takes presence terciles among technology partners and among rival platforms separately. Services list 2 terciles run over rivals and specialists only; the seller's own row is scored against the same cut points, never ranked.
Fit (partners), 0 to 10 = Presence 0 to 3 + Momentum 0 to 2 + Capability 0 to 3 + Alliance 0 to 2.
  Services, technology vendors:
    Presence: account, CURRENT products in the play at the client weighted by usage index (High 3, Medium 2, Low 1, none 0.5), by tercile; segment, the weighted presence summed across the ten accounts (as in the list rule), by tercile.
    Momentum: products first evidenced in RECENT (at the client, or across the ten accounts): 2 for three or more, 1 for one or two, else 0. Draup's first evidence date can be implausibly old (a product "first seen" before it existed): it then simply does not count as recent.
    Capability: the seller's own job postings in HIRE12 naming the vendor's products (talent_demand_visualize_digital_products_v3 with the seller's company filter; take the vendor's single largest row, never a sum, because one posting names many products), by tercile; fixed bands for small lists: 3 for 300 or more postings, 2 for 100 to 299, 1 for 1 to 99. Posting rows carry no developer: map a row to a vendor when the stack rows give that developer for the same product, or the row name starts with the vendor's brand, and print the mapping as one inferred_link fact. Use the vendor's "(Generic Product)" row ("Skyvault (Generic Product)") only when it has no named row in the top 60.
  Product, GSIs:
    Presence: deal records naming the keyword at the client (account) or in the segment (segment), by tercile.
    Momentum: its records dated in RECENT: 2 for five or more, or for two or more that are a quarter or more of its records; 1 for any; 0 none. At account level the landing list often holds every record at the client (check its length against the record count): then compute each GSI's recent count, workload mix and grid row from it, with no per-GSI mix calls.
    Capability: its job postings in HIRE12 naming the keyword (talent_demand_top_companies_v3 with the keyword), by tercile. The keyword bench is often mostly the vertical's own employers: for list-1 providers outside the top 60 rows, run one more call with "companies":{"or":[<those providers>]}; a provider still with no rows scores 0 (say so in a gap). Name in the overview read and a gap any GSI in the bench's top ten with no records in the scope (a bench to recruit). Merge a provider's other names in the bench (a former name, a subsidiary, a name in another script), listing each merge in a gap.
  Product, technology partners:
    Presence: as for rival platforms (accounts seen, by tercile across list 2).
    Momentum: the seller's NEWS stories naming it: 2 for two or more, 1 for one, else 0.
    Capability (ours, inferred_link, from G2 sub-categories and Draup's tech_stack_category): 3 complement (a category next to the seller's work that no seller product covers), 2 adjacent (the same tech_stack_category as a seller product, or overlapping a seller module), 0 overlap (shares a sub-category: it is then a rival, not a partner).
  Alliance, every partner: 2 = a NEWS story from the seller or the partner names them together with programme words (partner, partnership, alliance, PartnerConnect, consulting or implementation partner, a named tier such as Global Strategic, Premier, Select), or KNOWN PARTNERS gives a tier (seller_input); 1 = named together without programme words, named by an analyst firm for the seller's technology, the seller acquired a firm the news calls the vendor's partner, or KNOWN PARTNERS names it without a tier; 0 = nothing on record. Read the words in the story highlight, not the tagged accounts (tags can be wrong entities). For list-1 partners with fit 6 or more before alliance, also read the partner's own side: one get_account_signals_v3 call on the partner's id over NEWS with the Deals and Partnerships category, scanned for the seller's names. Draup's partnerships tool (accounts_partnerships_investments_v3) returns funding rounds, not alliances: never use it as alliance proof.
Strength (rivals, specialists and rival platforms), 0 to 5 = Presence 0 to 3 + Momentum 0 to 2.
  Services providers: presence, active engagements at the client touching the play workloads (account) or deal records in the play in the segment (segment), by tercile; momentum, play deal records in RECENT: 2 for three or more, 1 for one or two.
  Product rival platforms: presence, top-ten accounts where Draup sees them (segment) or usage-weighted products in the seller's and neighbouring sub-categories (account), ranked among rival platforms only; momentum, products first evidenced in RECENT: 2 for two or more, 1 for one.
  Client choice (account mode, every rival and rival platform): momentum is 2 when the client's Deals and Partnerships news in the last 12 months says the client selected, signed, expanded or is rolling out that rival in the play; such a rival is Displace whatever its strength, its line opens "Defend:" with the month, and the headline's third clause names it.

=== THE CALLS (ours; print them in meta.call_rules) ===
Co-sell = fit 6 or more and alliance 1 or more: bring them into the next deal now.
Recruit = fit 6 or more and alliance 0: strong in the play, no partnership on record; start one.
Develop = fit 3 to 5: present but thin; build skills or proof before co-selling.
Team (services only) = a specialist with strength 0 to 2 that holds a play workload the seller does not: offer to bring them in or subcontract.
Displace = a rival or rival platform with strength 4 or 5 (ahead in the play and still winning), or one the client chose in the last 12 months (the client-choice rule).
Watch = fit 0 to 2, or a rival or rival platform with strength 0 to 3.
Every partner at Co-sell or Recruit has an ask (the concrete next step with them) and at least one evidence line.

=== DRAUP FILTER NOTES (follow them) ===
- get_account_id {"type":"universe","search_key":"<name or domain>"}: take the parent and keep its exact Draup name (the key for every companies, customers and service_providers filter) and id. Wrong names return {} or 0 with no error: try one fix (the exact name, then the name as get_account_details_v3 writes it), then record a gap. When parallel calls time out, run them a few at a time and retry once.
- get_account_details_v3 {"id":<id>}: vertical, sub-verticals, HQ (an MSA string such as "Cambridgeshire, United Kingdom"), workforce, description.
- Seller as a provider: get_deals_customer_v3 {"response_data":{"service_providers":{"OR":["<key>"]}},"pagination":{"limit":5,"offset":0}}; if {} try the short name once. Provider deal names differ from universe names ("Pellmore Consulting LLP" not Pellmore, a new name where the universe keeps the old one, "Halvard Group Ltd", "Orvex Systems Inc."): use the name the deal rows return.
- Deal filters take {"OR":[...]} lists; talent and stack filters take {"or":[...]}. Deal hq_locations takes "United States of America".
- Engagement table (services account, and product account fallback): get_outsourcing_engagement_details_v3 {"id":<client>,"response_data":{"workloads":{"OR":[<play workloads>]}},"pagination":{"limit":40,"offset":0,"sortArray":[{"sortBy":"active_workflows_count","sortType":"DESC"},{"sortBy":"vendor_account","sortType":"ASC"}]}}. With the workloads filter, active_workflows_count becomes play-only and the workload percentages re-base to the play; run it once without the filter (limit 500, read from the saved file) for total_count and the seller's overall rank. outsourcing_size is about ten times engagements: never use it as headcount. Never keep engagement descriptions.
- Deal records by provider: get_deals_service_provider_v3 {"response_data":{"customers":{"OR":["<client exact>"]},"workloads":{"OR":[<play workloads>]}},"pagination":{"limit":30,"offset":0}}; per workload leaders: the same with one workload, limit 6 (services account: up to six calls; for a provider not in a workload's top rows, estimate its cell as play engagements times its workload percentage from the filtered engagement table, mark "est." with the arithmetic). Segment: replace customers with "primary_verticals" and "hq_locations"; product: add "keywords":{"OR":["<keyword>"]}. At a client, deal records by provider equal active engagements: one set of records seen two ways, never added together.
- Workloads of the records: get_deals_workloads_v3 with the same filters (limit 25); per provider mix: add "service_providers":{"OR":["<provider>"]}, limit 8, for the top ten list-1 GSIs (product) or list-2 providers (services segment). One record carries several workloads: never add tags to a record total; print "a record with several workloads counts once each".
- Recent records: deals_get_landing_data with the same filters (lowercase "or" lists work here), limit 80, newest first; rows carry outsourcing_date as YYYY-MM-01 and digital_technology_evidence; page once more if all 80 are in RECENT. Count RECENT records per provider; print the newest and oldest month seen. In segment mode one segment-wide page rarely reaches back through RECENT: count each scored provider's RECENT records with its own call (the same filters plus "service_providers":{"or":["<provider>"]}, limit 80, newest first, one more page if all 80 are recent). If you use a segment-wide list instead, say in a gap which months it covers and score momentum only when it reaches the start of RECENT. The landing list and the ranked counts do not fully reconcile: say so in a gap.
- Segment accounts: get_deals_customer_v3 with the segment filters (plus the keyword for a product seller, or the play workloads for a services seller), limit 40: the top ten by records are the accounts read. For each, the lead provider (get_deals_service_provider_v3 customers + keyword or workloads, limit 5) and its stack (below).
- Stack rows: get_account_tech_stack_products_v3 {"id":<company>,"response_data":{...},"pagination":{"limit":400,"offset":0}} (a large limit is cheaper than paging; read the saved file). When exactly 400 rows come back the read is cut (rows sort by sub-category, so whole categories go missing): page with offset 400 until fewer return, and dedupe by id. Filters: "workloads":{"or":[...]} for the play; "tech_stack_developer_companies":{"or":[...]} for named developers (exact as rows write them: "Pellucid Networks", "Tessaline Inc.", or in capitals as "FERNWICK DATA"; a short name can match another company, as "Vane Inc" matched "Corvane Software, Inc.": check the developer of every row); "tech_stack_sub_categories":{"or":[...]} for rivals. A hyperscaler in a developer list floods the result: query it apart or leave it out and say so. Keep product, developer, G2 sub-category, tech_stack_category, index, first and last evidence, workloads. Rows with no index are products Draup no longer detects; skip "(Generic Product)" rows; count a product once when it appears twice.
- get_tech_stack_trend_v3 returns only about 50 recent rows with no paging: context only, never the basis for momentum.
- get_product_competitors {"id":<company>,"filters":{"workloads":[<play workloads>]}}: vendors ranked by products; without the workloads filter it returns horizontal vendors only; it returns about nine vendors and can miss large ones (a data platform filed under a hyperscaler): use it as a cross-check, not the list.
- Bench: talent_demand_top_companies_v3 {"response_data":{"keywords":{"or":["<keyword>"]}},"filters":{"job_post_date":{"min":"MM-DD-YYYY","max":"MM-DD-YYYY"}},"pagination":{"limit":60,"offset":0}} for HIRE12, NOW and PRIOR (product); add "locations":{"or":["United States of America"]} or {"or":["India"]} to see where a bench sits. Rows are {key,count}; job boards, staffing firms, the customers and the seller itself appear: drop them by name. A provider can appear under a former name in the older window (a former name, then the new one): add both and say so.
- The seller's own bench by product (services capability): talent_demand_visualize_digital_products_v3 {"response_data":{"companies":{"or":["<seller exact>"]}},"filters":{"job_post_date":HIRE12},"pagination":{"limit":60,"offset":0}}; generic rows ("Skyvault (Generic Product)") are skipped; a hyperscaler can appear twice under two names with the same count: count it once.
- Client hiring (account): talent_demand_visualize_workloads_v3 {"response_data":{"companies":{"or":["<client exact>"]}},"filters":{"job_post_date":NOW},"pagination":{"limit":40,"offset":0}} and PRIOR; a play workload missing from both top-40 lists is named in a gap. Client hiring by product: talent_demand_visualize_digital_products_v3 with the company filter, HIRE12, limit 40.
- Priorities (account): get_account_priorities_v3 {"id":<client>,"response_data":{"workloads":{"or":[<play workloads>]}},"pagination":{"limit":50,"offset":0}}, offset 50 when 50 come back (transcript rows sort first; signal rows come later). Keep title, first two sentences, workloads, source, date. A priority touches the play when a play workload is in its workloads and its title or description names the work. A priority listing the seller among top_service_providers is not the priority naming the seller.
- Signals: get_account_signals_v3 {"id":<id>,"response_data":{"categories":{"or":["Deals and Partnerships","Mergers and Acquisitions","New Product Development and Product Launch"]}},"filters":{"date_captured":{"min":"MM-DD-YYYY","max":"MM-DD-YYYY"}},"pagination":{"limit":50,"offset":0}} for the seller over NEWS (page while 50 come back, up to four pages) and, in account mode, the client's Deals and Partnerships over the last 12 months. The categories value is an object with an or-list. Keep date (first 10 characters), title, source name, the first 600 characters of the highlight; never keep links. Drop duplicate titles. Scan the highlight text for every listed partner's names (whole words, all the name forms) and for programme words. search_key matches titles only, so a provider's own news rarely shows a partner by search_key: use it only as a cross-check.
- GCC and delivery sites (account): accounts_location_insights_key_locations_map_v3 {"id":<client>,"response_data":{"location_types":{"or":["GCC Locations"]}},"pagination":{"limit":10,"offset":0}}.
- Financials (account): get_account_financials_v3 {"id":<client>} (revenue with currency, growth, IT spend, year). When IT spend growth equals revenue growth exactly, Draup models it: say so.
- The seller in the vertical (services): get_deals_workloads_v3 and get_deals_customer_v3 with "service_providers" = the seller and "primary_verticals" = the client's or segment's vertical (limit 25 and 12): the seller's proof in the vertical.
- Some Draup text carries gendered pronouns: write about people by name or as they, them, their.

=== THE STORY AND THE TABS ===
Masthead: "Partner ecosystem map", the seller at the account or in the segment, the headline, the read, six KPI tiles, the ring graphic. 1 Overview. 2 list 1 (product "GSIs and SIs"; services "Technology partners"). 3 list 2 (product "Tech partners and rivals"; services "Rivals and teaming"). 4 Where each is strong. 5 The account or The segment. 6 Plays. 7 Fact ledger. Then Method & gaps.

=== PHASE 0: RESOLVE ===
1. Seller: get_account_id, get_account_details_v3, the provider check, seller type by the rule (for a product seller, get_account_tech_stack_products_v3 filtered by the seller's developer at one large account, to learn its product names, G2 sub-categories and workloads). Account mode: the client by get_account_id (by domain when given) and get_account_details_v3. Segment mode: the vertical and country as Draup names them. One resolution line per company and filter.
2. The play map, the windows, the read mode. Each KNOWN PARTNERS line becomes a seller_input fact, as given.

=== PHASE 1: THE ACCOUNT OR THE SEGMENT ===
Account: financials; priorities; client hiring now and a year earlier; client hiring by product; GCC sites; the client's Deals and Partnerships news. Segment: the segment accounts (seller's technology or the play, and rival platforms); the top ten accounts, their lead provider and their stack. Keep a running count of calls.

=== PHASE 2: THE TWO LISTS ===
Product: the GSI ranking (account or segment), its workloads, per-GSI mixes, recent records, the bench (HIRE12, NOW, PRIOR, and where it sits), rival-platform records by provider (who implements the rivals: context for Displace plays); then technology partners and rival platforms from the stack rows. Services account: the engagement table (filtered and not), records by provider and per workload, recent records, the seller's own bench by product. Services segment: records by provider in the play, per-provider mixes, per-provider recent records, the bench now and a year earlier, the seller's own bench by product; then technology vendors from the stack rows (account) or the ten accounts (segment); the seller in the vertical. Then the seller's NEWS signals and the alliance scan. Score every partner and rival with code by the printed rules; set calls.

=== PHASE 3: GRID, CONTEXT AND PLAYS ===
1. The grid: product, list-1 GSIs (rows) by the six to eight largest play workloads of their records (columns), cells from the per-GSI mixes (a GSI with no mix fetched gets null cells and a gap); services, the seller's row first, then list-2 providers, by the play workloads; account, cells from per-workload leader counts (estimates marked est. in the note); segment, cells from per-provider mixes (get_deals_workloads_v3 with the segment filters and the provider, limit 8), no leader or estimate calls.
2. Context blocks (account): stats (revenue, IT spend, providers in the play, play products), priorities touching the play (six to eight), hiring by play workload now against a year earlier (pairbars), the client's partnership news (table: date, headline, who), GCC sites (bars). Segment, product seller: stats (accounts with the seller's technology, accounts on rival platforms, top accounts with the seller at High index, the newest deal record), the top ten accounts (table: account, records, lead partner with its records, rival platforms seen), what the work is (bars: workload tags), bench now against a year earlier by partner (pairbars), ecosystem news from the seller's NEWS (cards: kicker, title, line), where the rivals are (bars). Segment, services seller: stats (the seller's rank by play records, the ten accounts read, the newest deal month, play products seen at the ten accounts), the top ten accounts (table: account, play records, lead provider with its records, the seller's records there), what the work is (bars: workload tags), bench now against a year earlier by provider (pairbars from talent_demand_top_companies_v3 with the play's main technology keywords, NOW and PRIOR), the seller's partner news (cards), the vendors most present (bars: weighted presence).
3. Plays: four to six, ranked; each names a call, one to three partners by id (all on the lists), a target (accounts, a workload or a sub-segment), the move, why it works (facts with markers) and a first step. The first play goes to the top Co-sell partner (when none is at Co-sell, to the top Recruit partner, then the top Develop partner); include a Displace play when a rival scores Displace, a Recruit play when any partner is at Recruit, and (services) a Team play when a specialist is at Team.
4. The headline: "[Bring X in now / X is our partner of record] [with a marker], [the second move], and [the rival to displace or the caution]." The read: two sentences on the shape of the ecosystem (how concentrated, what the work is, where the opening is), with markers.

=== PHASE 4: LEDGER AND CHECK ===
Write every fact the page uses as a ledger row: id, statement (start with the company: "Pellmore Consulting: deal records naming Corvane at US insurance accounts"), value, tool, record (the call and filter), asof, status, note. One row per figure, name or date in prose, per alliance level read from news, per capability class, per selection you made (the partners scored), per seller input.
Claim check: every {{id| marker resolves to a ledger row.
Leftover-digit scan with code: strip every {{id|...}} marker and [[fill-in]] from each prose field (meta headline and read; every partner's line, evidence, alliance and ask; every tab's scope, note and read; every play's target, move, why and first step; takeaways; context block lines, prose and notes), list every digit left, then fix each hit or confirm it is exempt. Exempt: month-year dates ("since Jun 2025", "Mar 2026"), "top ten", points written "N/10" or "N/5", quoted product names that hold digits, KPI tiles, titles, labels, chips and fill-ins. Write rule constants in words in prose ("the last 18 months" becomes "the last year and a half", "out of five"), product names with digits inside a marker or not at all.
Rules check (with code): every fit equals the sum of its four scores and every strength the sum of its two; every call follows the call rules; Team only for a services seller; every Co-sell and Recruit partner has an ask and evidence; every play's partners exist; no excluded name on either list.
Language check: no em or en dashes; no he, she, him, her, his or hers anywhere in the data (Draup text you quote included: reword it); no links or "www." anywhere in the data, the calls included (a source is a name, "MarketScreener", never an address).
Structure check: the page's main script tag is closed.
Fix before rendering.

=== DATA RULES AND GAPS ===
- Every number equals what Draup returned, what the team gave, or what you computed from Draup records by a printed rule. Money in the currency Draup gives, as $58.7bn with the year; changes as percentages with both counts in the fact ("213 vs 189").
- KNOWN PARTNERS lines are shown as the team gave them and never checked against Draup; where Draup news disagrees, show both and add a gap. A partner tier Draup news does not show and the team did not give is a fill-in ([[X partner tier]]), never a guess.
- Never fill a gap with a guess: null, "" or [] plus a line in meta.gaps {tab, text}, tab one of overview, list1, list2, grid, context, plays, ledger, method. Always include gaps for: the read mode; the play map; exclusions dropped by name; renamed providers; deal-record lag (newest month seen); the landing list against the ranked counts; alliances Draup news does not show; partners outside the bench top rows; developer names merged or mis-matched; stack queries left out (a hyperscaler, a developer with no rows); tech additions capped; play workloads missing from hiring top rows; signals pages capped and the date reached; capability classes that are our judgment; anything skipped for budget.
- Markers render in prose fields only. Never in titles, labels, KPI tiles, chips, table cells, rule text, resolution lines, gaps or calls.
- Name companies as Draup lists them in name (shorten "Inc.", "plc", "Ltd" in short); give each partner a short form for prose. No hype.
- Call budget: about 35 to 75 calls in a full read, by path (product account: about 5 to resolve, 6 account reads, 3 ranking, workload and landing calls, 3 bench calls, 2 to 3 stack calls, 1 rival call, 2 to 4 signal pages, 2 partner-side signal calls, about 35 to 45 in all; services account: about 5 to resolve, 6 account reads, 3 engagement and record calls, 6 leader calls, 1 or 2 award pages, 1 to 2 stack calls, 1 competitor cross-check, 2 bench calls, 2 to 4 signal pages, 2 vertical calls; services segment: about 5 to resolve, 2 segment calls, 10 lead-provider calls, 10 to 20 stack calls (paging cut reads), 8 per-provider mixes, 8 per-provider recent-record calls, 3 bench calls, 2 to 4 signal pages, 2 partner-side signal calls, about 60 to 70 in all; product segment: about 5 to resolve, 2 segment calls, 10 lead-partner calls, 10 stack calls, 3 ranking and workload calls, 10 per-GSI mixes, 1 or 2 award pages, 5 bench calls, 1 rival-implementer call, 2 to 4 signal pages). Near the budget, skip in this order: where-the-bench-sits calls, per-GSI mixes beyond six, leader calls beyond four (estimate the rest), segment stack reads beyond six. Name what you skipped in a method gap.
- Record every Draup call in meta.calls as {n, tool, params (short), result (short)}.

=== DATA BLOCK ===
One JSON object.
{
 "meta": {"page_title" ("[Seller short] at [Client short] partner map" or "[Seller short] [scope short] partner map"), "sample": false (always false in a real run: the masthead then reads "Internal only · nothing sent"), "seller", "seller_short", "seller_type": "services|product", "seller_type_given": bool, "seller_type_reason", "seller_id", "seller_key" (exact Draup account name, or the keyword for a product seller), "seller_deal_key" (services: the provider name the deal rows use; product: null), "mode": "account|segment", "scope": {"name","short","kind": "Account|Segment","id" (client id or null),"key" (client exact name, or "<vertical> + <country>"),"vertical","hq" (account: HQ country; segment: "<country>-headquartered"),"filter" (the Draup filter, in words)}, "play" (as given), "play_map": [lines], "built": "RUN DATE", "headline", "read", "kpis": [["label","value","note"]] (six; product: ["[Keyword] accounts" or "GSIs at [Client short]", value, note], ["GSIs scored", n, "staffing firms left out"], ["Co-sell now", n, names], ["Top GSI", name (the highest fit), "fit [n]/10, [records] records"], ["Rival to displace", name or "none", note], one more from the context (e.g. the top work type's share); services: ["[Seller short] in the play", "#[rank]", "[engagements] engagements of [n] vendors"], ["Technology partners scored", n, "from [k] play products"], ["Co-sell now", n, names], ["Recruit", n, names], ["Rivals to displace", n, "strength 3 or more of 5"], one more from the context (e.g. play hiring change)), "fit_rules": [[factor, "0 to 3", rule text for this seller type]], "strength_rule", "call_rules": {"Co-sell","Recruit","Develop","Team","Displace","Watch"}, "windows": {label: dates}, "resolution": [lines], "rules": {"outside","records","bench","alliance","index","scores","datause" ("Internal only: written for the partner, alliance or account team. Nothing is sent to a partner or the client.")}, "exclusions": [names dropped], "gaps": [{"tab","text"}], "calls": [{"n","tool","params","result"}]},
 "partners": [{"id" (list 1 "g1"..., list 2 "k1"..., the seller's own row "u0"), "name" (Draup name), "short", "list": 1|2, "kind": "GSI|Consulting|CRO|Agency|Tech|Platform|Specialist|Us", "role": "partner|rival|specialist|us", "rank" (within its list; the seller's row 0), "scores": {"presence","momentum","capability","alliance"} (rivals, specialists and the seller's row: presence and momentum only), "fit" (0 to 10, or null), "strength" (0 to 5, or null), "call", "client_choice" (true only for a rival the client chose in the last 12 months), "metric" (the ranking count), "metric_lab" ("95 records", "8 of 10 accounts"), "strong": [up to four workloads, accounts or products where it is strong, plain labels], "line" (one sentence with markers), "evidence": [lines with markers], "alliance" (what is on record, with markers, or "Nothing on record in Draup news: [[X partner tier]]"), "ask" (the next step with them; "" for the seller's row)}],
 "overview": {"question" ("Which GSIs and technology partners matter for [Seller short] in [scope short], and what do we do with each?"), "scope" (how many were scored, with markers), "read": [two or three lines]},
 "list1": {"key": "gsis|tech", "label", "question", "scope", "metric_head" (the ranking column's head, e.g. "US records", "Play products"), "note", "read": []},
 "list2": {"key": "tech|rivals", "label", "question", "scope", "metric_head", "note", "read": []},
 "grid": {"question","scope","title","sub","unit","cols": [short workload labels],"rows": [{"pid" (a partners id, or null),"name","us": bool,"cells": [number or null]}],"note","read": []},
 "context": {"label" ("The account" or "The segment"), "question", "scope", "blocks": [blocks], "read": []},
   blocks, each {"type","title","sub", ...}: "stats" {"items": [["value","label","note with markers"]]} (four); "priorities" {"items": [{"fit": "Direct|Adjacent|Context","category","title","line"}]}; "pairbars" {"a_label","b_label","rows": [{"name","a","b","delta" ("+13%")}]}; "table" {"headers","rows": [[]],"num": [numeric column indexes]}; "bars" {"unit","rows": [{"name","v"}],"note"}; "cards" {"items": [{"kicker","title","line"}]}; "prose" {"text"}.
 "plays": {"question" ("Which partner plays should [Seller short] run first?"), "scope", "items": [{"id" ("y1"),"rank","title","call","partners": [partner ids],"target","move","why","first_step"}], "read": []},
 "takeaways": {"overview": [],"list1": [],"list2": [],"grid": [],"context": [],"plays": []} (one or two short lines each; counts in words, any other figure with a marker),
 "facts": [{"id","statement","value","tool","record","asof","status": "draup|inferred_link|seller_input","note"}]
}

=== RENDERING ===
If the chat includes the Draup partner map renderer file (partner-map-renderer.html): replace __TITLE__ with meta.page_title (HTML-escaped: & becomes &amp;) and __DATA__ with the JSON (escape every "</" as "<\/"), and publish that file unchanged otherwise. The renderer draws every tab from the data (the ring graphic, the call list and quadrant, the two ranked lists and partner cards, the heat grid, the context blocks, the plays, Copy partner brief, the ledger with its claim check) and turns the markers into highlights. Then skip the page spec below.
Otherwise write the page yourself: put the JSON in <script id="data" type="application/json"> and draw every panel from it with plain JavaScript (no external chart or UI libraries), so the words and numbers on the page are exactly those in the data. Close every script tag. Turn {{id|words}} into <mark> elements with a tooltip (statement, value, tool, record, as of) that jump to the ledger row on double-click (seller_input facts in a dotted underline instead of the highlight), [[x]] into a grey mono chip "[x]", and **x** into bold.

=== PAGE SPEC ===
Title meta.page_title. Max content width 1200px; works from 360px; light and dark mode.
A. MASTHEAD (dark band): slug line in mono caps "Partner ecosystem map · [Seller short] · [scope short]" with chips for seller type, mode and "Internal only · nothing sent"; "[Seller] at|in [scope name]: partner ecosystem" very large; a line "Built [date] · Play: [play] · [vertical] · [hq]"; the headline in italic serif; the read; six KPI tiles; behind the right of the title a decorative canvas ring graphic (aria-hidden: the call board carries the same information for screen readers): the seller at the centre, list-1 partners on the inner ring and list-2 on the outer, each a node sized by fit (out of 10) or strength (out of 5) and coloured by call, labels on the larger nodes, nodes easing in once (still under reduced motion); under the KPI tiles a legend row naming the seller's colour, each call in use, and which list sits on which ring.
B. STORY RAIL: one step per tab ("Who to bring in", "Who implements us" or "Whose technology we sell", "Who sits beside us, who to replace" or "Who we compete or team with", "Where each is strong", "What the account is doing" or "Who serves the segment", "Plays to run"); clicking opens the tab; scrolls sideways on phones.
C. TAB BAR: sticky, real tabs (role="tablist", one panel visible at a time, arrow keys move between tabs, each deep-linkable by #id). Each panel opens with "Step N", the question, one line of scope and the tab's takeaways; blocks sit in a two-column grid stacking under 900px; "Our reading" lines follow; gaps tagged to the tab show in a "Draup data gaps on this tab" callout.
D. TAB CONTENT
1 Overview: the call board (one column per call in use, each partner a button with its short name and score; clicking opens its card); the ecosystem quadrant (SVG: x = presence 0 to 3, y = capability plus alliance 0 to 5 for partners; rivals plotted on presence and momentum; dot size = momentum, colour = call, labels, a shaded "co-sell zone" where fit is 6 or more); the overview read; Copy partner brief (plain text, internal: title line, play and built line, the headline, one line per call group with names, each play with its first step, the gaps that change a call, ending with a line that it is internal and nothing was sent; markers stripped, fill-ins kept as [x]).
2 List 1: the ranked table (rank, partner, kind, metric, the four factor scores as a stacked bar with a tooltip, fit, call pill, where strong); then one card per partner (rank, name, call pill, score bar and label, line, evidence list, alliance, the ask in a tinted box); the fit rule table under the cards (the list-2 tab shows the call table and the fit and strength rules under its cards).
3 List 2: the same table and cards (strength out of 5 for rivals and rival platforms; the seller's row marked "Us" at the top for a services seller); the strength rule and call rule tables.
4 Where each is strong: the heat grid (rows partners, the seller's row bold, columns workloads; cell shade by count; null cells shown as a dash; clicking a row opens the partner's card), its note.
5 The account or the segment: the context blocks in order, each a card titled with its title and sub.
6 Plays: one card per play (rank, title, call pill, partners as buttons that open their cards, target, move, why, the first step in a tinted box).
7 Fact ledger: tiles (facts by status, highlights on the page, Pass or Fail claim check, fill-ins for the seller listed); a status filter; the table, each row an anchor the highlights jump to.
ref Method & gaps: seller with id, Draup name and deal name; seller type and the decision; the mode and scope filter; the play map; the windows; the fit, strength and call tables; the rules list; exclusions; resolution lines; gaps by tab; every call; a sources line ("Draup for Sales connector, [n] calls; no web pages opened; nothing sent").
Charts: inline SVG or canvas only; a legend whenever colours carry meaning; tooltips on every dot, bar and cell; aria-labels; tabular numbers. Use class names that cannot collide with the layout's own.

=== DESIGN SYSTEM (use exactly) ===
Fonts: Archivo (display and body), IBM Plex Mono (eyebrows, chips, labels, dates, sources), Newsreader italic (headline), with system fallbacks.
Light tokens: --bg #ecf0f3; --surface #fbfcfd; --surface-2 #e1e7ec; --ink #10171e; --ink-2 #364552; --muted #5b6a77; --rule #cfd8df; --grid #dde4ea; --accent #1f5f9e; --accent-soft #dbe7f2; --part #22766c; --heat #a4560f; --good #2f7d4f; --good-soft #dcefe3; --band #10233a; --band-ink #e8f0f7; --band-muted #9fb3c6; --band-line #2c4663.
Dark tokens (prefers-color-scheme: dark unless data-theme="light", and [data-theme="dark"]): --bg #0d1217; --surface #141b22; --surface-2 #1b242d; --ink #e5ecf2; --ink-2 #b6c3cf; --muted #8d9cab; --rule #29353f; --grid #212b35; --accent #5d9ad6; --accent-soft #17293a; --part #5cc0b2; --heat #e39b4c; --good #6cc08f; --good-soft #16301f; --band #0a1621; --band-ink #e5ecf2; --band-muted #8ea3b6; --band-line #1f3349.
Calls: Co-sell --good; Recruit blue (light #2f6fd6, dark #6fa1f0); Develop orange (light #d9601f, dark #ee8a52); Team violet (light #7b52d6, dark #a98bf0); Displace red (light #c23b3b, dark #ec6f6f); Watch --muted; Us --accent. Factor colours in score bars: Presence --accent, Momentum orange, Capability blue, Alliance --good.
Fact highlight: background linear-gradient(transparent 58%, a soft amber 58%), 1.5px bottom border in amber, cursor help; seller_input facts a dotted --part underline.
Type: title clamp(1.9rem, 4.6vw, 3.4rem), weight 800, font-stretch 72%. Tab questions 1.75rem, weight 750. KPI values 1.9rem, weight 800, tabular numbers. Eyebrows and chips: mono, 0.58 to 0.72rem, uppercase, letter-spacing 0.05 to 0.09em. Body 0.95rem, line-height 1.55, prose max 70 characters wide. Call pills: mono caps with a coloured dot, rounded; cards 6 to 8px radius with 1px rules and a 4px left border in the call colour; tables with mono uppercase headers on --surface-2 and horizontal scroll on small screens; respect prefers-reduced-motion.

=== FINAL CHECK BEFORE YOU PUBLISH ===
- Seller, seller type, mode, scope filter, play map, windows and read mode are resolved and shown on Method, with the exact Draup names that returned data.
- Both lists follow the list rules; staffing firms, job boards, the client or segment's own companies and EXCLUDE names are left out and named.
- Every fit and strength recomputes from its scores, every score follows the printed rule, every call follows the call table; Team appears only for a services seller.
- Every alliance level of 1 or 2 rests on a NEWS story or a KNOWN PARTNERS line on the ledger; every unknown tier is a fill-in.
- Every Co-sell and Recruit partner has an ask and evidence; every play names partners on the lists and a first step.
- Every {{id| marker resolves; the leftover-digit scan finds nothing outside the exemptions; the claim, rules, language and structure checks pass.
- No em or en dashes, no he, she, him, her, his or hers, no links, nothing invented, and the page says internal only.
````

### Chat version

```text
Act as my alliances and pursuit strategist. Use Draup for Sales for every fact. Don't use outside knowledge unless I ask, and label it if you do.

INPUTS (edit these)
- Company: [Website, e.g. lamnahealthcare.com. One account only; for a whole segment, use the interactive page in Claude]
- Business function: [e.g. IT or Supply Chain]
- I sell: [software, services or both — skip if you ran the start-here prompt]
- What I sell: [One line, e.g. AI and automation platform — skip if you ran the start-here prompt]
- Partners to evaluate (optional): [e.g. Tailspin Partners, Pellmore Consulting]

STEPS
1. If Company names a segment (a vertical and a region) rather than one company, say this version maps one account at a time and ask me which account to start with. Find the company by its website (no match: retry once by name, show match and score) and confirm it's the parent, not a subsidiary or sister company. If several match, ask me. Use Draup's exact name from then on.
2. Pull priorities in [Business function]; keep up to 8 most relevant to [What I sell], newest first, with source and quarter.
3. For each priority, list up to 4 linked providers and 4 linked products, skipping subsidiaries, agencies and staffing firms.
4. Pull the provider ranking limited to [Business function] (or its main workloads) and for the whole account: "in function / total".
5. Tag each Partner (complements what I sell), Displace (does what I sell) or Neutral; for software sellers, services firms and our platforms are never Displace.
6. Compare any partners I named: engagements in [Business function] at the account, in total there, and in [Business function] across its industry.
7. People and timing: the top 3 leaders in [Business function] and the most important 90-day news item where [Company] is the actor.

OUTPUT
- Bottom line: 2 sentences — who to team with and who you'd replace.
- Recommended next step: a person from step 7 (name and title), what to do (often via the best partner's account lead), and the dated why-now (or say none).
- "Priority map": Priority (source, quarter) | Linked providers (in function / total) | Linked tech | Play | Likely owner.
- Play: Partner-led, Displacement, or Open (nothing linked, or only providers with 2 or fewer in-function engagements; editable default).
- "Best partners to call": up to 3, named partners first, with in-function engagements and why.
- Gaps: what Draup lacked; ask in discovery.
- Detail: "Who we'd displace" (up to 3, with engagements and rating) and the head-to-head table from step 6.

RULES
- Links are by workload, not confirmed: say "linked", never "used for".

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Date every fact. If Draup has no data, write "Not in Draup"; never fill gaps from memory. If a name returns nothing, retry once with Draup's spelling and say which worked.
- Quarter and year labels follow the company's fiscal calendar and can run ahead of the calendar year; say so when they do.
- Engagement counts are "active engagements (Draup-derived)", not signed contracts; never quote outsourced headcount.
- Rank providers by engagements yourself.
- News: the named company must be the actor. Drop stock chatter, charity, sponsorships, awards, political commentary, passing mentions, look-alikes and re-dated stories unless they bear on What I sell. Conflicting names or numbers: say so, repeat neither; single-source figures are unverified.
- People: full profile titles and professional information only, checked against the function; flag subsidiary or branch staff. No C-level, EVP or "Head of"? Pull the next page of 10 in the function once for Chief, EVP, CIO or "Head of" titles. Mark "verify" any C-level profile whose tenure or past employers don't fit the parent; keep it out of drafted copy. Several share a title? List them and ask. Leadership data lags about 3 months. End any list of people with one line: profiles found in the function, pages read, and how many were dropped and why.
- If [Company] sells technology or services, drop priorities, news and hiring about its own offerings before choosing an angle; never pitch it its own category.
- Rate a services rival by its share of the account's active engagements in the relevant workloads: Red 30%+ (entrenched), Amber 10–29%, Green under 10% (light; room to wedge in).
- Phone-first: bottom line and next step first; at most 2 tables up front (5 columns, 10 rows each), reference tables under "Detail"; about 450 words including tables.
```

### Quick version

```text
Bottom line and next step (named person, dated why-now) first. For [Company]'s top priorities, which providers and tech vendors are linked to each, with their engagements in those areas? Tag Partner, Displace or Open for [What I sell].
```

### Follow-ups

- Pick the best co-sell partner for the top Open priority.
- Show the buying committee for [Business function].
- Draft a note to the best partner's account lead proposing a joint session with the person in the next step.

### Tips

- A provider linked to a priority works in the same workloads; it hasn't necessarily won that initiative. Check its in-function engagements before pitching a partnership.
- Name the partners you're weighing in KNOWN PARTNERS. The head-to-head comparison is often the most useful part of the answer.
- Open priorities with no strong incumbent are often the quickest entry.

## Partner profile

- **id:** `partners-partner-profile`
- **What you get:** The partner's clients by vertical and region, its practices and workloads, its skills and hiring in your technology, its alliances and leaders.
- **Use it when:** What does this partner do, where is it strong, and where do we overlap? Gives a full picture of one partner's strengths and overlap before you commit to working together.
- **Team and stage:** Alliances › Partner evaluation
- **Format:** Interactive page (Claude with artifacts)
- **Best for:** Partnerships & Alliances
- **Time:** 90–130 Draup calls
- **Inputs:** fill in the INPUTS block at the top of the prompt.

### Detailed prompt (interactive page)

Run this in Claude with artifacts turned on, or where you can save a self-contained .html file. Otherwise use the chat version or the quick version.

````text
You are the alliance lead profiling ONE partner for one seller: what the partner does, who it serves, where it is strong, how deep its bench is in the technology you share, who else it is allied with, where its accounts and yours overlap, and which of its leaders to call. Build it from Draup data (through the Draup for Sales MCP connector) and the inputs below only: no web search, no outside knowledge about the partner, the seller or their alliance (a partner tier you "know" is not evidence: it belongs in KNOWN). Work through every phase, collect the results into ONE JSON data block, check it, then render ONE self-contained HTML page (an artifact where your environment supports one) that follows the page spec and design system exactly. The page is internal to the seller's company. Nothing is sent.

=== INPUTS ===
PARTNER: [Company name or website]
SELLER (your company): [Company name or website]
FOCUS (our technology or play with this partner, in the team's words): [e.g. "Corvane Flow supply chain planning", "Fernwick Data warehouse modernisation". Blank: product seller = its main product family; services seller = the partner's top three product families.]
REGION (optional): [A country, a list of countries or a region name, e.g. "United States", "North America", "MEA". Blank = global.]
SELLER TYPE (optional): [Services / Product. Blank = decided from Draup.]
PARTNER KIND (optional): [GSI / Technology. Blank = decided from Draup.]
KNOWN (optional): [What the alliance team knows, one per line: tier or programme, named contacts, joint wins, certifications, MDF. Shown as given.]
RIVALS (optional): [Rival platforms (product seller) or rival suites (services seller) to check for competing ties, one per line.]
RUN DATE (optional): [today's date]

RUN DATE AND TOOL NAMES: if RUN DATE is blank or still shows the placeholder, use today's date. This prompt names Draup for Sales connector tools as they are listed at the time of writing. Connector versions can name a tool a little differently (with or without a _v3 ending, or with the words in another order, e.g. deals_get_landing_data and get_deals_landing_data). If a named tool is not in your connector, use the tool whose name and description return the same data, and add one line to the page's method notes (or its gaps list, if the page has no method notes) saying which tool you used instead. If no tool returns that data, say so on the page and carry on. Some Draup tools always read up to today whatever dates you pass (hiring timelines, tech stack trends): if RUN DATE is in the past, say so on the page.

=== DEFINITIONS (use these everywhere) ===
- Fact: one statement that equals what a Draup record says (or what the team gave in the inputs), with its tool, record and as-of date. Every fact sits on a ledger row. Status: draup (Draup says it, or a count, share, rank or change you computed from Draup records by a printed rule: note "computed" and the arithmetic), inferred_link (your reading: a focus-to-product mapping, a product family grouping, an alliance level read from news words, a selection you made, a leader's relevance), or seller_input (from the inputs, as given). Ledger ids: f1, f2, ...
- Fact marker: in any prose field, write {{f3|the words that state fact f3}} to highlight words backed by ledger row f3, [[fill_in_token]] for something the team must supply (an unknown tier: [[Pellmore partner tier]]; one fill-in per unknown, worded the same each time, and only in prose fields such as a read or a play's first step, never in meta.gaps, titles, labels or table cells), and **bold** for emphasis. Every marker id must exist on the ledger.
- Windows (write them into meta.windows before Phase 1, one entry per window, the key a short label and the value the dates; Draup date filters take MM-DD-YYYY):
  HIRE12 = the last 12 whole months of job postings (bench);
  NOW and PRIOR = the last three whole months before RUN DATE against the same three months a year earlier (bench trend);
  NEWS = the 24 months ending the day before RUN DATE, by Draup capture date (alliance evidence; meta.window_start_24 is its first day as YYYY-MM-DD);
  RECENT = deal records dated in the 18 months to RUN DATE (deal records are dated to the month and lag two to four months: print the newest month you saw);
  MOVES = the last 12 months of leader moves.
  On RUN DATE 2026-12-05: HIRE12 12-01-2025 to 11-30-2026; NOW 09-01-2026 to 11-30-2026 against PRIOR 09-01-2025 to 11-30-2025; NEWS 12-05-2024 to 12-04-2026; RECENT 2025-06 or later; MOVES 12-01-2025 to 12-04-2026. No forecasts.
- Region: map the input to Draup country names for hq_locations ("United States of America", never "United States"; "United Kingdom"; "United Arab Emirates"; "Saudi Arabia"; ...); a region name becomes its list of countries (print the list in meta.region.countries). Customer HQ is what Draup filters on, not where the work is delivered.
- Seller type: Services = 1,000 or more Draup deal records naming the seller as a provider, or deal records at least three times the accounts using its top real product (skip Store, marketplace and "(Generic Product)" rows); Product = its top product on 1,000 or more accounts with fewer deal records than that; otherwise the side with more evidence, saying why. SELLER TYPE overrides. Record both numbers.
- Partner kind: the same rule applied to the partner: a services firm is a GSI partner (kind "gsi"); a product company is a technology partner (kind "tech"). PARTNER KIND overrides. A services seller profiling a GSI, or a product seller profiling a technology vendor, is allowed: use the GSI or tech rules by the partner's kind and say in a gap that the overlap lens is the less usual one.
- The focus map: product seller, its brand or main product as Draup deal text and postings write it (the keyword, e.g. "Corvane", "Tessaline") and its developer name as stack rows write it ("Corvane Software", "Tessaline Inc."); services seller profiling a vendor, the vendor's exact product names for stack filters (check them on the vendor's own solution offerings and on a few stack rows: "Fernwick Lakehouse Platform", "Fernwick Classic Warehouse") and two to six keywords for deals and postings ("Fernwick Lakehouse", "Fernwick Classic"). Stack rows, deal records and postings name products differently (a renamed product can sit under its new name in stack rows while its old name returns 0 there): keep three tested lists, one for the stack filter (tech_stacks), one for the deal filter (digital_products) and one of keywords for postings and news, test each name once and keep only names that return rows. The map is an inferred_link fact; print all three lists in meta.focus_map.
- Exclusions (always): staffing firms, recruiters and job boards (TEKsystems, Randstad, Adecco, ManpowerGroup, Kforce, Insight Global, Robert Half, Kelly, Apex Systems, Collabera, Net2Source, Pivot Group, Lensa, Biospace, StaffWorxs, Jobs via Dice and any name with Staffing, Recruit, Talent, Jobs or Careers in it), end customers that show up in bench rankings (a retailer hiring for its own Corvane team: decide by the company's Draup vertical, IT Services and consulting firms stay), and the technology vendor itself in a ranking of implementers. Draup's talent tools ignore their exclusions filter: drop these by name and list every name dropped in meta.exclusions.
- Draup records, not value: deal records are counts, not money; install counts are companies whose Draup stack shows the product, not licences; postings are adverts, not headcount; a blank means "not in the top rows Draup returned", never zero.
- Read mode: full read when you can run code (save every Draup result to a file and work from scripts and compact summaries; write the fields you keep straight after each call, exactly as returned; when a reply comes back inline rather than as a file, write it to its file in the same step; never retype a figure from memory). Light read otherwise: six verticals and four countries, one page per paged call, two leader calls; say which mode on Method and in a gap.

=== THE PARTNER FIT (ours; print it in meta.fit_rules, with a fourth column saying what this page found, with markers; write points there as "N of 3", never a bare digit) ===
Fit, 0 to 10 = Reach 0 to 3 + Depth 0 to 3 + Bench 0 to 2 + Alliance 0 to 2.
  GSI partner (product seller):
    Reach: accounts running our product where the partner is a provider (universe count with our developer + service_provider_partners = the partner + the region), as a share of our installs in the region: 20% or more 3; 10 to 19% 2; any 1; none 0.
    Depth: the partner's rank among providers by deal records naming our product in the region (digital_products filter with our exact product names; rank = 1 + providers with more records, so ties share a rank; drop the vendor itself, its customers and staffing firms from the ranking first): top 3 scores 3; top 10 2; any 1; none 0. When the partner's records naming our product are all older than RECENT, add a gap.
    Bench: its rank among providers by job postings naming our keyword in HIRE12 (exclusions dropped first): top 3 scores 2; top 15 1; else 0.
  Technology partner (services seller):
    Reach: accounts running the partner's focus products where we are a provider (universe count with the focus products + service_provider_partners = the seller + the region), as a share of all accounts where we are a provider in the region: 25% or more 3; 10 to 24% 2; any 1; none 0.
    Depth: our deal records naming the focus products (exact digital_products names; keyword counts are shown as context, never scored) in the region as a share of all our deal records in the region: 10% or more 3; 3 to 9% 2; any 1; none 0.
    Bench: our postings naming the focus in the region in HIRE12: top 15 among providers in the focus ranking 2; 25 or more postings 1; else 0.
  Alliance, both: 2 = a NEWS story names both together with partner words (partner, partnership, alliance, implementation partner, programme, award, a named tier), or KNOWN gives a tier (seller_input); 1 = named together without partner words, or KNOWN names the partnership without a tier; 0 = nothing on record. Read the words in the story highlight, not the tagged accounts. Draup's partnerships tool (accounts_partnerships_investments_v3) returns funding rounds, not alliances: never use it as alliance proof.
Verdict: Lead partner 7 to 10; Build 4 to 6; Selective 2 to 3; Not yet 0 to 1 (meta.fit.base_verdict).
Competing ties (High, Medium, Low): when RIVALS is blank, pick two to four rivals to the focus in the same product category (an inferred_link fact, printed in meta.rivals): for a product seller, the rival platforms that appear most in the partner's postings and skills on our focus words; rival suites in the same category for a services seller (Microsoft Dynamics 365 against Salesforce CRM, SAP against Oracle ERP). Compare like with like: vendor-level "(Generic Product)" rows against vendor-level rows, or named product rows against named product rows, never a mix, and never add two rows that can name the same posting. Count each rival with its own call (GSI partner: the partner's postings naming that rival, company filter + keyword, HIRE12; technology partner: our postings naming that rival suite) and print every count, but never add rivals together (one posting can name several). The ties share uses the LARGEST single rival: largest / (largest + ours), where ours is the partner's postings naming our keyword (GSI) or our postings naming the focus (tech). Share at half or more: High; a quarter to a half: Medium; under a quarter: Low. High drops the verdict one step (meta.fit.verdict); nothing else moves it. Print the rule in meta.ties_rule and the counts in meta.ties_line.

=== THE STORY AND THE TABS ===
Masthead: "Partner profile", "[Partner] for [Seller]", the headline, the read, six KPI tiles, the two-fields graphic. 1 Overview. 2 Clients. 3 Practices. 4 Skills & hiring. 5 Alliances. 6 Overlap. 7 Leaders. 8 Plays. 9 Fact ledger. Then Method & gaps.

=== PHASE 0: RESOLVE ===
Partner and seller: get_account_id, get_account_details_v3, get_account_financials_v3 (partner), get_account_key_solution_offerings_v3 (both), the provider check, seller type and partner kind by the rule. The region's country list. The focus map. The windows and the read mode. Each KNOWN line becomes a seller_input fact, as given. One resolution line per company, name form and filter.

=== PHASE 1: CLIENTS (who the partner serves) ===
GSI partner: its deal records by customer in the region (limit 60) and globally (limit 10); its records by customer vertical (one provider-ranking call per vertical with the partner as provider, limit 1: the row is its true total for that vertical; never sum a customer list); by customer HQ country for six to eight countries (a region of fewer than six countries: every country in it, then the partner's largest countries outside it, marked as outside the region); the verticals and HQs of its top 40 regional clients (universe calls with ten exact names each; larger batches can time out).
Technology partner: its install base (universe counts with the focus products in the region and globally; try the developer count once, it times out for large vendors); focus installs by vertical (one count per vertical) and by country (six to eight); the 40 largest focus accounts in the region (universe list sorted by total_workforce).
For both: mark each top client that runs our product (GSI kind) or where we are a provider (tech kind), and each that runs a rival. If every top client carries the rival mark, the mark tells nothing: set rival_label null, drop the marks and add a gap.

=== PHASE 2: PRACTICES (what it does) ===
GSI partner: its workloads in the region; its workloads in the focus business function; its delivery locations for regional deals and for deals naming our keyword; its hiring by workload and by location in HIRE12; its recent awards in the focus business function (landing list, newest first; count RECENT).
Technology partner: its product lines (solution offerings grouped into families: an inferred_link fact); who implements the focus in the region (provider ranking on the focus products by exact digital_products names; keywords as a fallback); the workloads of those records; its hiring by workload in HIRE12; its product competitors (context).

=== PHASE 3: SKILLS & HIRING (the bench in our shared technology) ===
GSI partner: the bench ranking on our keyword (HIRE12, global and in the region; India where offshore benches sit), the partner's rank and count; NOW against PRIOR; the partner's postings naming each rival (company filter + keyword, one call each) against its postings naming ours; its skills, titles and locations in postings naming our keyword.
Technology partner: the bench ranking on each focus keyword in the region, the seller's rank and count (and its count for the whole keyword set, one call with an OR list, in the region and globally); the seller's postings by product (to see its bench in rival suites); NOW against PRIOR for the main keyword (the seller's count in the region, or worldwide when under 20 with a gap, and the top two providers in the region, as pairbars); the seller's hiring by location; the seller's count and rank in its main delivery country (India for most services sellers), shown on the Skills tab and in the Bench line of the fit's fourth column as context (Bench still scores the region).

=== PHASE 4: ALLIANCES ===
The seller's NEWS stories (Deals and Partnerships, New Product Development and Product Launch, Mergers and Acquisitions; page while 50 come back, up to three pages) scanned for the partner's names and other GSIs and vendors; the partner's NEWS stories naming the seller (search_key the seller's name); the partner's Deals and Partnerships stories in the focus (search_key a focus word) scanned for rival platforms and other firms. Keep date, title, source, the first 600 characters of the highlight, never links. Drop duplicate titles. Build the network: the partner at the centre; every firm named with it in two or more stories, plus every services firm named at least once, every rival named at least once and the seller (n 0 when no story names it); when no firm is named twice, add the firms named once, so the network never stands at one node; each node's n = stories naming it. Tag stories: joint (names both partner and seller), rival (names a rival platform or suite), partner (other alliances).
GSI partner, also: its deal records naming each rival platform in the region (one call each) against those naming ours.

=== PHASE 5: OVERLAP ===
GSI partner: both = accounts running our product where the partner is a provider (count and list of 40, region); ours = our installs in the region; theirs = accounts in the region where the partner is a provider (universe count with service_provider_partners = the partner + the region: accounts, not deal records); by vertical, our installs and the overlap per vertical; whitespace = its top regional clients not running us (from Phase 1 marks) and our largest installs where it is not a provider.
Technology partner: both = accounts running the focus products where we are a provider (count, and the list read by paging); ours = all accounts where we are a provider in the region (count, and the full list by paging, so ours only is a set of named accounts, not a guess); theirs = its focus installs in the region; by vertical, the same; whitespace = its largest focus accounts where we are not a provider, and our clients not running its focus.
The overlap numbers in the venn and on the Overlap tab are the same numbers. The three sets are exclusive: both; theirs only (theirs minus both); ours only (ours minus both). Order the both list: services seller, the accounts where the seller has deal records naming the focus first; product seller, largest by workforce first.

=== PHASE 6: LEADERS ===
recruitment_get_executives at the partner (companies = the partner's exact key, locations = the region) for three or four title sets: alliance and partner ecosystem; the practice for our technology (the focus words, or the business function); industry and region leads in the overlap's top verticals; search each set without level_in_orgs first (the level tags are sparse and cut real people out) and add senior leadership or c-officer only when a set returns more than 40; drop legal, HR, recruiting, assistant and administrative titles. Then new arrivals in MOVES (hiring_work_experiences_companies + hiring_work_experiences_job_titles + hiring_work_experiences_locations for the region): keep as New in role only people whose start month falls inside MOVES; a promotion inside MOVES counts. Keep name, title, location, months in role, level; never emails or phone numbers. Four groups: Alliance and channel; Practice for [our technology]; Industry and region; New in role. Every person gets why (one sentence: what in Draup makes them relevant) and angle (one sentence: what to open with, tied to a fact on the page). Six to fourteen people in all.

=== PHASE 7: PLAYS, HEADLINE AND READ ===
Plays: three to five, ranked; kinds Co-sell (go after overlap accounts together), Bring them in (bring the partner into our accounts where it is absent), Bring us in (get into the partner's clients that run neither us nor a rival, or that run our technology without us), Enable (close a bench or skills gap), Defend (where the partner's rival ties threaten us). Each has a target (accounts, a vertical or a workload, with markers), the move, why it works (facts with markers), a first step, and one to three leaders by name from the Leaders tab. The first play is the strongest overlap move; include a Defend play when competing ties are High or Medium and an Enable play when Bench is 0 or 1.
Headline: "[Partner] is [where it is strong] [marker]; we meet it at [overlap, marker]; [the move]." The read: two sentences on the shape (how concentrated its clients are, how deep the bench, where the opening is), with markers.

=== PHASE 8: LEDGER AND CHECK ===
Write every fact the page uses as a ledger row: id, statement (start with the company: "Pellmore Consulting: deal records naming Corvane in North America"), value, tool, record (the call and filter), asof, status, note. One row per figure, name or date in prose, per alliance level, per product-family grouping, per selection you made.
Claim check: every {{id| marker resolves to a ledger row.
Leftover-digit scan with code: strip every {{id|...}} marker and [[fill-in]] from each prose field (meta headline, read, ties_line, partner_kind_reason, seller_type_reason, the fourth column of fit_rules, resolution; every tab's scope, read and block subs, notes and lines; overview what, glance values and the venn note; top-clients note; ranking note; story lines; overlap set notes; leader why and angle; every play's target, move, why and first step; takeaways), list every digit left, then fix each hit or confirm it is exempt. Exempt: month-year dates, "top N", "N months", "N of 10", quoted product names, KPI tiles, titles, labels, table cells, chips and news titles.
Rules check (with code): the fit total equals its four factors and each factor follows its rule; the verdict follows the bands and the ties step; the venn's both is not larger than either set; the Overlap tab's three totals equal the venn's; the bench ranking holds the partner (GSI) or the seller (tech) when Bench is 1 or more, and no excluded name; every story names a node, has a source and a date in NEWS; every node's n equals the stories naming it; every leader has why and angle and no contact detail; three to five plays, each with target, move and first step, naming only leaders on the Leaders tab.
Language check: no em or en dashes; no he, she, him, her, his or hers anywhere in the data (Draup text you quote included: reword it); no links or "www." anywhere in the data; no email addresses.
Structure check: the page's main script tag is closed.
Fix before rendering.

=== DATA RULES AND GAPS ===
- Every number equals what Draup returned, what the team gave, or what you computed from Draup records by a printed rule. Money in the currency Draup gives with the year; changes as percentages with both counts in the fact ("213 vs 189").
- KNOWN lines are shown as given and never checked against Draup; where Draup news disagrees, show both and add a gap. A tier Draup news does not show and the team did not give is a fill-in, never a guess.
- Never fill a gap with a guess: null, "" or [] plus a line in meta.gaps {tab, text}, tab one of overview, clients, practices, skills, alliances, overlap, leaders, plays, ledger, method. Always include gaps for: the read mode; the focus map; exclusions dropped by name; deal-record lag (newest month seen); vertical names Draup does not use; counts that are top rows only; alliances Draup news does not show (tiers, programmes, certifications, joint revenue); rival ties counted by keyword (a posting can name several platforms); leader searches that came back thin; anything skipped for budget.
- Markers render in prose fields only. Never in titles, labels, KPI tiles, chips, table cells, rule text in the first three fit_rules columns, gaps or calls.
- Name companies as Draup lists them in name; short forms in prose. No hype. Write about people by name or as they, them, their.
- Call budget: about 90 to 130 calls in a full read (5 to resolve; 20 to 35 for clients by vertical and country; 6 to 12 for practices; 8 to 15 for the bench; 4 to 8 for alliances; 15 to 30 for overlap, with paging and counts per vertical; 4 to 8 for leaders). Timeouts count: retry a timed-out call once, then use the fallback in the filter notes. Near the budget, skip in this order: countries beyond five, verticals beyond eight, the India bench, the trend, the fourth leader set. Name what you skipped in a method gap.
- Record every Draup call in meta.calls as {n, tool, params (short), result (short)}.
- Never store or show emails, phones, social links or the demographic fields (gender, ethnicity, age) some profiles carry.

=== DRAUP FILTER NOTES (follow them) ===
- get_account_id {"type":"universe","search_key":"<name or domain>"}: take the parent; keep its exact Draup name (the key for companies, customers, service_providers and service_provider_partners filters) and id. Wrong names return {} or 0 with no error: try one fix (the exact name, then the name as get_account_details_v3 writes it), then record a gap. A domain search is the most reliable. When parallel calls time out, run them a few at a time and retry once.
- get_account_details_v3 {"id":<id>}: vertical, HQ, workforce, description, ownership. Some product companies come back with no employee count: say so in a gap, never guess.
- get_account_key_solution_offerings_v3 {"id":<id>}: the company's products with install counts. A services firm returns {} or its own "(Generic Product)" row: that is evidence for the seller type, not a failure.
- Lists and filters: deal and universe filters take {"OR":[...]} or {"or":[...]}; talent filters take {"or":[...]}. Country names are Draup's: "United States of America" (never "United States"), "Canada", "United Kingdom". North America = United States of America + Canada.
- Draup vertical names (primary_verticals) that return rows: Retail; Food, Beverages & Consumer Goods (never "Consumer Goods", which returns nothing); Industrial; Automotive; Life Sciences; Hospitals & Healthcare Services (deal and universe tools; "Healthcare" and "Healthcare Providers" return 0); Banking & Financial Services; Insurance; Energy & Utilities; Telecommunications; Transportation & Logistics; Professional Services; Medical Devices; Travel & Hospitality; Media & Entertainment; Aerospace & Defense; Construction & Heavy Machinery; Chemicals & Materials; Government Organizations; Non-Profit Organizations (the last two in deal tools; "Government" and "Government & Non profit organisation" return 0). Test a vertical name once before a loop of calls; a name that returns 0 everywhere is dropped with a gap. "Hi-Tech" returns nothing: build a tech group from Enterprise Software, Consumer Software, Consumer Electronics and Semiconductor (one OR list) and say so in a gap. "Government" and "Government & Non profit organisation" can return 0 in universe counts.
- Partner (GSI) deal totals: get_deals_service_provider_v3 {"service_providers":{"OR":["<partner deal key>"]},"hq_locations":{"OR":[...]},"limit":1} returns the partner's own row: its true record total for that filter. Add "primary_verticals" for one vertical, or one hq_locations country at a time for the country chart. Never sum a customer list to get a total, and never add the country totals together.
- Partner (GSI) clients: get_deals_customer_v3 with the same filters (limit 60 in the region, limit 10 globally, limit 5 per vertical for the top names). Look up the verticals and HQs of the top 40 regional clients with get_universe_companies_v3 {"companies":{"or":[<exact names>]}} in two calls of 20 (40 names at once can time out). Short names match more than one company: keep only exact names.
- Product deal records: filter by "digital_products":{"OR":[<exact product names>]} (the most reliable), or by "keywords":{"OR":[...]} (slower: keyword deal calls with four or more words, or a region, often time out or return 504; fall back to digital_products and say so). The provider ranking on the product in the region is get_deals_service_provider_v3 with that filter, limit 15 to 30; the vendor itself and its customers can appear in it: drop them.
- Deal workloads: get_deals_workloads_v3 with the same filters (limit 20 to 30). One record carries several workloads: never add workload tags to a record total. The business_functions filter can return nothing: fall back to a keyword ("supply chain") and say so.
- Delivery sites: get_deals_service_provider_location_v3 {"service_providers":{"OR":["<partner>"]},"hq_locations":{...}} (add "keywords" for our product): MSAs where the partner delivers work, not where clients sit.
- Recent records: deals_get_landing_data with the same filters (lowercase "or" lists), limit 40 to 80, newest first; rows carry outsourcing_date as a date (often YYYY-MM-01); use the month. Print the newest and oldest month seen; deal records lag two to four months. A seller's records on the partner's products can be old: say so on the Overlap tab.
- Install base (technology partner): a universe count by developer ("tech_stack_developer_companies") for a large vendor can time out; count the focus products instead with "tech_stacks":{"or":[<exact product names>]}. Check product names one by one first: some plausible names return 0 (a full marketing name such as "Fernwick Unified Cloud HCM") while others work (the shorter name Draup uses, such as "Fernwick HCM Cloud"). Keep only names that return a count and print the list in meta.focus_map.
- Install base (product seller): get_universe_companies_count_v3 {"tech_stack_developer_companies":{"or":["<our developer name>"]},"hq_locations":{...}} works for a mid-size vendor.
- Universe lists: get_universe_companies_v3 with "pagination":{"limit":40 or 50,"offset":0,"sortBy":"total_workforce","sortType":"DESC nulls last"} (without sortType the list can come back smallest first; sortBy employee_count leaves rows in Draup's own order); add "filters":{"digital_products_developer_companies":{"or":["<developer>"]}} so each row lists that developer's products it runs. Where a view returns a stack column, it shows only the first ten products alphabetically: never read a missing product from it (the About Company view has no stack column). A short company name can match related firms ("Pellmore" also matches Pellmore Digital): check the names in every list. Page with offset to read a full set (for example all the accounts where the seller is a provider).
- Overlap counts: get_universe_companies_count_v3 with "service_provider_partners":{"or":["<provider exact name>"]} plus the region and the product filter. A NOT list (accounts where the seller is a provider that do not run the focus) can time out: when it does, compute it from the full list instead (page the seller's accounts, then the same with the product filter, and subtract by account id). The overlap sets are exclusive: theirs only = theirs - both; ours only = ours - both; by_vertical rows the same.
- Stack detection is broad: products seen on a company's stack include old and weak signals (a bank showing only "Corvane Order Management", nearly all of a services seller's US clients showing some Fernwick product). Say so in a gap at any Reach (IT firms and banks show up as installs of planning products), and point the plays at the verticals where the product is credible.
- Bench: talent_demand_top_companies_v3 {"response_data":{"keywords":{"or":["<keyword>"]},"locations":{"or":["<country>"]}},"filters":{"job_post_date":{"min":"MM-DD-YYYY","max":"MM-DD-YYYY"}},"pagination":{"limit":40,"offset":0}} for the ranking; rows are {key,count}. The exclusions filter has no effect: drop staffing firms, job boards, the vendor and end customers by name before ranking. For one company's count add "companies":{"or":["<exact>"]} (limit 5). When the company is outside the top 40, say "outside the top 40 (the fortieth has N)" and use the global ranking as context. Postings are never summed across keywords or windows: one call with an OR list of keywords gives the count for the set.
- The seller's postings by product: talent_demand_visualize_digital_products_v3 {"response_data":{"companies":{"or":["<seller exact>"]}},"filters":{"job_post_date":HIRE12},"pagination":{"limit":60,"offset":0}}. For a services seller the vendor-level rows ("Fernwick (Generic Product)", "Skyvault (Generic Product)") are the fairest suite-to-suite comparison for competing ties; say that is what was compared.
- Partner hiring: talent_demand_visualize_workloads_v3, talent_demand_visualize_location_v3 (top ten metros only), talent_demand_visualize_core_skills_v3 and talent_demand_visualize_job_title_v3 with "companies" and, for our technology, "keywords". Some job titles carry text like "global corvane tms technology delivery lead": use them as given in a table.
- News: get_account_signals_v3 {"id":<id>,"response_data":{"categories":{"or":["Deals and Partnerships","New Product Development and Product Launch","Mergers and Acquisitions"]}},"filters":{"date_captured":{"min":"MM-DD-YYYY","max":"MM-DD-YYYY"}},"pagination":{"limit":50,"offset":0}}; page while 50 come back. Read the highlight text for the other company's names. search_key matches titles only and an "accounts" filter returned nothing: a story naming both companies is found by scanning highlights, not by search. A large vendor's stories may reach back only about 18 months even on a 24-month window: print the oldest date seen. Keep date (first 10 characters), title, source name and up to 600 characters of the highlight; never keep links, and write source names without "www." or a domain ending ("Daily Ledger", not "www.dailyledger.example"). A story from the seller's own news that never names the partner may be shown, tagged "ours".
- accounts_partnerships_investments_v3 returns funding rounds, not alliances: never use it as alliance proof. get_product_competitors {"id":<vendor>} lists vendors inside that company's own stack, not its competitors: do not use it for a technology partner.
- Leaders: recruitment_get_executives {"companies":["<partner exact>"],"locations":[...],"job_titles":[...],"level_in_orgs":[...],"limit":10}. Alliance titles can return nobody at a GSI while working at a vendor; seniority tagging is sparse, so try "job_titles":{"and":["supply chain","managing director"]} style pairs before giving up. New in role: "hiring_work_experiences_companies" + "hiring_work_experiences_job_titles" + "work_experiences_time_frame" MOVES. Keep name, title, location, level and the month they started (since as "YYYY-MM"); write only what the record shows (no tenure claims you did not see); never emails, phone numbers, links or photos.

=== DATA BLOCK ===
One JSON object.
{
 "meta": {"page_title" ("[Partner short] for [Seller short]"), "sample": false (always false in a real run: the masthead then reads "Internal only · nothing sent"), "partner", "partner_short", "partner_kind": "gsi|tech", "partner_kind_reason" (both numbers, with markers), "partner_id", "partner_key" (exact Draup account name), "partner_deal_key" (GSI: the provider name deal rows use; tech: null), "seller", "seller_short", "seller_type": "services|product", "seller_type_given": bool, "seller_type_reason", "seller_id", "seller_key", "seller_deal_key", "region": {"name","short","countries": [Draup country names]}, "focus" (as given), "focus_map": [lines], "rivals": [names checked], "built": "RUN DATE", "window_start_24": "YYYY-MM-DD", "headline", "read",
   "kpis": [["label","value","note"]] (six; GSI partner: ["[Partner short] records in [region]", n, "[n] clients"], ["Records naming [our keyword]", n, "#[rank] of providers"], ["Bench in [keyword]", n postings, "#[rank], [change] on a year ago"], ["Overlap accounts", n, "[share] of our [region] installs"], ["Competing ties", "High|Medium|Low", "[rival postings] vs [ours]"], ["Fit", "[total] of 10", verdict]; technology partner: ["[Partner short] [focus] installs in [region]", n, "[k] verticals"], ["Who implements it", "#[our rank]" (or "Outside top N"), "[n] providers with records"], ["Our bench in [focus]", n postings, "#[rank] in [region]" (or "Outside top N")], ["Overlap accounts", n, "[share] of our clients"], ["Our bench in rival suites", n, ties level], ["Fit", "[total] of 10", verdict]),
   "fit": {"reach","depth","bench","alliance","total","base_verdict","ties": "High|Medium|Low","verdict"},
   "fit_rules": [["Reach","0 to 3","rule text for this partner kind","what this page found, with markers"], Depth, Bench, Alliance],
   "verdict_rules": {"Lead partner","Build","Selective","Not yet"}, "ties_rule", "ties_line" (prose with markers),
   "windows": {label: dates}, "resolution": [lines], "rules": {"outside","records","bench","alliance","scores","datause" ("Internal only: written for the alliance, partner or account team. Nothing is sent to the partner or any client.")}, "exclusions": [names dropped], "gaps": [{"tab","text"}], "calls": [{"n","tool","params","result"}]},
 "overview": {"question" ("Is [Partner short] the partner to lead with for [focus short] in [region short]?"), "scope", "glance": [["label","value with a marker","note"]] (four to six: what it is, size, HQ, revenue ("Not in Draup" for a private firm without it, with a gap), the vertical it leads, the focus line), "what": [three to five lines with markers], "venn": {"theirs","ours","both" (numbers), "theirs_label","ours_label","both_label","unit" ("accounts"),"sub" (one plain line under the diagram, no markers),"note" (what each set counts, with markers)}, "read": [two or three lines]},
 "clients": {"question","scope","blocks": [blocks],"top": {"title","sub","metric_head","overlap_label" ("Runs [Seller short]" or "[Seller short] client"),"rival_label" ("Runs a rival" or "Rival provider"),"rows": [{"name","vertical","hq","metric","overlap": bool,"rival": bool}],"note"},"read": []},
 "practices": {"question","scope","blocks": [blocks],"read": []},
 "skills": {"question","scope","ranking": {"title","sub","unit","rows": [{"name","v","lab","who": "partner|seller|null","kind"}],"note"},"blocks": [blocks],"read": []},
 "alliances": {"question","scope","nodes": [{"id" ("n0" for the partner),"name","kind": "Partner|Us|GSI|Tech|Rival|Other","n"}],"stories": [{"id" ("s1"),"date": "YYYY-MM-DD","title" (as Draup gives it, reworded only to drop a gendered pronoun),"firms": [node ids],"source","tag": "joint|partner|rival|ours" (ours: the seller's own story that does not name the partner),"line" (one sentence with markers)}],"read": []},
 "overlap": {"question","scope","sets": {"both","theirs","ours": {"label","total","note","items": [{"name","vertical","hq","note"}]}} (up to 25 items each),"by_vertical": {"title","sub","rows": [{"name","both","theirs","ours"}]} ("theirs" and "ours" here are the accounts outside the overlap),"read": []},
 "leaders": {"question","scope","groups": [{"key","label","people": [{"name","title","location","since": "YYYY-MM" or null,"new": bool,"why","angle"}]}],"read": []},
 "plays": {"question" ("Which plays should [Seller short] run with [Partner short] first?"),"scope","items": [{"id" ("y1"),"rank","title","kind": "Co-sell|Bring them in|Bring us in|Enable|Defend","target","move","why","first_step","leaders": [names]}],"read": []},
 "takeaways": {"overview","clients","practices","skills","alliances","overlap","leaders","plays": [one or two short lines each; counts in words, any other figure with a marker]},
 "facts": [{"id","statement","value","tool","record","asof","status": "draup|inferred_link|seller_input","note"}]
}
blocks, each {"type","title","sub", "span": 1 for half width, ...}: "stats" {"items": [["value","label","note"]]}; "bars" {"unit","rows": [{"name","v","lab","me": bool (highlight)}],"note"}; "pairbars" {"a_label","b_label","rows": [{"name","a","b","a_lab","b_lab","delta"}]}; "table" {"headers","rows": [[]],"num": [numeric column indexes]}; "chips" {"items": [str]}; "cards" {"items": [{"kicker","title","line"}]}; "prose" {"text"}.

=== RENDERING ===
If the chat includes the Draup partner profile renderer file (partner-profile-renderer.html): replace __TITLE__ with meta.page_title (HTML-escaped: & becomes &amp;) and __DATA__ with the JSON (escape every "</" as "<\/"), and publish that file unchanged otherwise. The renderer draws every tab from the data (the two-fields graphic, the scorecard and overlap diagram, the chassis blocks, the bench ranking, the alliance network and stories, the overlap sets, the leader cards, the plays, Copy partner brief, the ledger with its claim check) and turns the markers into highlights. Then skip the page spec below.
Otherwise write the page yourself: put the JSON in <script id="data" type="application/json"> and draw every panel from it with plain JavaScript (no external chart or UI libraries), so the words and numbers on the page are exactly those in the data. Close every script tag. Turn {{id|words}} into <mark> elements with a tooltip (statement, value, tool, record, as of) that jump to the ledger row on double-click (seller_input facts in a dotted underline instead of the highlight), [[x]] into a grey mono chip "[x]", and **x** into bold.

=== PAGE SPEC ===
Title meta.page_title. Max content width 1200px; works from 360px; light and dark mode.
A. MASTHEAD (dark band): slug line in mono caps "Partner profile · [Partner short] · for [Seller short]" with chips for the partner kind ("GSI partner" or "Technology partner"), the region and "Internal only · nothing sent"; "[Partner] for [Seller]" very large; a line "Built [date] · [seller type] · Focus: [focus] · [verdict pill] [total] of 10 fit"; the headline in italic serif; the read; six KPI tiles; beside the title a canvas graphic: two fields of small dots, the partner's accounts and ours, drawn in circles sized by the two set counts, easing together once so the overlap dots (in proportion to the overlap count) gather and glow where the fields meet; still under reduced motion.
B. STORY RAIL: one step per tab ("Is this the partner", "Who it serves", "What it does", "Its bench in our technology" or "Our bench in its technology", "Who it allies with", "Where we overlap", "Who to call", "Plays to run"); clicking opens the tab; scrolls sideways on phones.
C. TAB BAR: sticky, real tabs (role="tablist", one panel visible at a time, arrow keys move between tabs, each deep-linkable by #id). Each panel opens with "Step N", the question, one line of scope and the tab's takeaways; blocks sit in a two-column grid stacking under 900px; "What it means" lines follow; gaps tagged to the tab show in a "Draup data gaps on this tab" callout.
D. TAB CONTENT
1 Overview: the fit scorecard (a ring showing the total out of 10 with the verdict pill and a Competing ties line; beside it one row per factor: name, points, a segmented track filled to the score in the factor colour, and the fourth fit_rules column as the evidence line; a last row for competing ties); the overlap diagram (SVG: two circles with areas in proportion to theirs and ours, placed so the lens area is in proportion to both; counts and labels in each; the overlap count under the lens; tooltips; clicking opens Overlap; a minimum radius keeps a tiny set readable and the caption says so); the partner at a glance (four to six label, value, note cells); what the partner does (three to five lines); the read; Copy partner brief (plain text, internal: title line, focus and built line, the headline, the fit line, the overlap line, up to eight overlap accounts, the leaders with their angle, each play with its target and first step, ending with a line that it is internal and nothing was sent; markers stripped, fill-ins kept as [x]).
2 Clients: the chassis blocks (bars by vertical with the overlap verticals marked, bars by country with the region marked, stats), then the top-clients table (rank, client, vertical, HQ, records or size, marks: a green "[overlap label]" pill and a red "[rival label]" pill).
3 Practices: the chassis blocks (workloads as pairbars all against focus or region, delivery locations or product lines as bars, recent awards or implementers as a table or bars).
4 Skills & hiring: the bench ranking (rank, name with "partner" or "us" tag, a bar, the count; the partner's or seller's row in its colour, the rest muted; tooltips with the kind); then the chassis blocks (now against a year ago as pairbars, competing ties as bars, skills as chips or bars, titles and locations as bars).
5 Alliances: the network (SVG: the partner at the centre, every node on a ring around it, circle area by stories, colour by kind (Us, GSI, Tech, Rival, Other), line width by stories; labels; clicking a node filters the story list to stories naming it, clicking the centre clears; keyboard Enter does the same); the story list (date, tag pill: With us, Partner alliance, Rival tie; source; title; one line; firm chips that also filter).
6 Overlap: stacked bars by vertical (both, theirs only, ours only, absolute widths, the overlap count at the right); a vertical filter; three columns (in both, theirs not ours, ours not theirs), each with its total, note and the account list (name, vertical, HQ, note).
7 Leaders: a group filter; one card per person (name, "New in role" pill, title, location and since, Why, Angle in a tinted box).
8 Plays: one card per play (rank, title, kind pill coloured by kind, target, move, why, the first step in a tinted box, leader chips that open the leader's card).
9 Fact ledger: tiles (facts by status, highlights on the page, Pass or Fail claim check, fill-ins listed); a status filter; the table, each row an anchor the highlights jump to.
ref Method & gaps: partner and seller with id, Draup name and deal name; partner kind and seller type with the decision; region and its countries; focus and its map; rivals checked; exclusions; windows; resolution lines; the fit table (factor, points scored of the maximum, the rule, what this page found); the verdict and ties rules; the rules list; gaps; every call; a sources line ("Draup for Sales connector, [n] calls; no web pages opened; nothing sent").
Charts: inline SVG or canvas only; a legend whenever colours carry meaning; tooltips on every dot, bar and node; aria-labels; tabular numbers. Use class names that cannot collide with the layout's own.

=== DESIGN SYSTEM (use exactly) ===
Fonts: Archivo (display and body), IBM Plex Mono (eyebrows, chips, labels, dates, sources), Newsreader italic (headline), with system fallbacks.
Light tokens: --bg #ecf0f3; --surface #fbfcfd; --surface-2 #e1e7ec; --ink #10171e; --ink-2 #364552; --muted #5b6a77; --rule #cfd8df; --grid #dde4ea; --accent #1f5f9e; --accent-soft #dbe7f2; --part #22766c; --heat #a4560f; --good #2f7d4f; --good-soft #dcefe3; --band #10233a; --band-ink #e8f0f7; --band-muted #9fb3c6; --band-line #2c4663.
Dark tokens (prefers-color-scheme: dark unless data-theme="light", and [data-theme="dark"]): --bg #0d1217; --surface #141b22; --surface-2 #1b242d; --ink #e5ecf2; --ink-2 #b6c3cf; --muted #8d9cab; --rule #29353f; --grid #212b35; --accent #5d9ad6; --accent-soft #17293a; --part #5cc0b2; --heat #e39b4c; --good #6cc08f; --good-soft #16301f; --band #0a1621; --band-ink #e5ecf2; --band-muted #8ea3b6; --band-line #1f3349.
Verdicts: Lead partner --good; Build blue (light #2f6fd6, dark #6fa1f0); Selective orange (light #d9601f, dark #ee8a52); Not yet --muted. Competing ties: High red (light #c23b3b, dark #ec6f6f), Medium orange, Low --good. Play kinds: Co-sell --good; Bring them in blue; Bring us in --accent; Enable violet (light #7b52d6, dark #a98bf0); Defend red. Factor colours: Reach --accent, Depth blue, Bench orange, Alliance --good. The partner's circle, node and bench bar use --band-ink on the band and a slate blue on the page; ours use --accent.
Fact highlight: background linear-gradient(transparent 58%, a soft amber 58%), 1.5px bottom border in amber, cursor help; seller_input facts a dotted --part underline.
Type: title clamp(1.9rem, 4.6vw, 3.4rem), weight 800, font-stretch 72%. Tab questions 1.75rem, weight 750. KPI values 1.9rem, weight 800, tabular numbers. Eyebrows and chips: mono, 0.58 to 0.72rem, uppercase, letter-spacing 0.05 to 0.09em. Body 0.95rem, line-height 1.55, prose max 70 characters wide. Pills: mono caps with a coloured dot, rounded; cards 6 to 8px radius with 1px rules and a 4px left border in the kind colour; tables with mono uppercase headers on --surface-2 and horizontal scroll on small screens; respect prefers-reduced-motion.

=== FINAL CHECK BEFORE YOU PUBLISH ===
- Partner, seller, partner kind, seller type, region and its countries, focus map, windows and read mode are resolved and shown on Method, with the exact Draup names that returned data.
- The bench ranking leaves out staffing firms, job boards, end customers and the vendor itself, and names them.
- The fit recomputes from its four factors, every factor follows its printed rule with the evidence on the page, the verdict follows the bands and the ties step.
- The venn and the Overlap tab use the same three numbers, and both is never larger than either set.
- Every alliance level of 1 or 2 rests on a NEWS story or a KNOWN line on the ledger; every unknown tier is a fill-in.
- Every leader has why and angle and no contact detail; every play has a target, a move, a first step and leaders from the Leaders tab.
- Every {{id| marker resolves; the leftover-digit scan finds nothing outside the exemptions; the claim, rules, language and structure checks pass.
- No em or en dashes, no he, she, him, her, his or hers, no links, no email addresses, nothing invented, and the page says internal only.

````

### Chat version

```text
Act as my partner due-diligence analyst. Use Draup for Sales for every fact. No outside knowledge unless I ask, labelled.

INPUTS (edit these)
- Partner: [Website of the services firm, e.g. tailspinpartners.com]
- Vertical: [Draup industry where we'd work together, e.g. Automotive]
- Country: [Customer HQ country in full, e.g. Germany]
- What I sell: [One line, e.g. software-defined vehicle testing platform; skip if saved in setup]

STEPS
1. Find the partner by website and confirm the parent, not a regional unit.
2. Pull its customer summary: active customers, engagements and top 3 customers overall.
3. Pull 12 months of monthly postings. A month that more than doubles and stays there is a "step change" (possibly wider data coverage, not demand).
4. Pull headcount growth over Draup's latest 12-month workforce window (it ends about 3 months ago; say the dates).
5. Search 12 months of deals, partnerships and M&A news where [Partner] is the actor (review 15+ items, keep up to 8), and pull 12 months of acquisitions; say if the acquisitions list looks incomplete.
6. For customers with primary industry [Vertical] and HQ in [Country]: pull [Partner]'s top 10 customers by engagements, and its delivery locations (top 8, with the share delivered in [Country]).
7. People and timing: page through [Partner]'s Sales & Marketing executives (10 a page, up to 3; no vertical filter, as services firms are tagged IT Services) and keep 3 whose titles name [Vertical], a sector, alliances or partnerships; if none, say so and give the closest title. Then pull its most important news item from the last 90 days (client wins, acquisitions, alliances; rankings and awards aren't a why-now).

OUTPUT
- Bottom line: 2 sentences — the verdict and what it means for [What I sell].
- Recommended next step: a person from step 7 (name and title), what to do, and the dated why-now; if none, say so.
- "Scorecard": Signal | Evidence (dated) | Score from −1 to +1. Defaults (editable): Hiring +1 above +10%, −1 below −10%, else 0 (a step change scores 0 with a note); Headcount +1 above +3%, −1 below 0%; New client wins in 12 months +1 for 3 or more, −1 for none; Acquisitions +1 if any adds a capability close to [What I sell]; Segment footprint +1 if 5+ customers in the segment have 10+ engagements, −1 if fewer than 2.
- Verdict: Rising (+2 or more), Steady (−1 to +1), Slowing (−2 or less).
- "Wins and moves": Date | Event | Counterparty | Why it matters for us.
- Gaps: what Draup didn't have — worth asking the partner.
- Detail: footprint in [Vertical], [Country] (Customer | Engagements); delivery hubs with onshore share; 3 "what this means for us" bullets tied to numbers.

RULES
- Engagement data lags announcements: if news shows a big new win where engagements are low, say so.
- Sports, sponsorship and stadium "partnerships" are not client wins.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Date every fact. If Draup has no data, write "Not in Draup"; never fill gaps from memory. If a name returns nothing, retry once with Draup's spelling and say which worked.
- Engagements are "active engagements (Draup-derived)", not contracts; never quote outsourced headcount.
- Postings are openings, not hires; skip the partial first and last months and compare the last 5 full months with the 5 before.
- News: the company must be the actor; drop stock chatter, politics, charity, awards, passing mentions, look-alikes, sister companies and re-dated stories; keep anything bearing on What I sell. Conflicting sources: say so; single-source figures are unverified.
- People: full profile titles that fit the function; flag subsidiary or branch staff and mark C-level profiles that don't fit the parent (tenure, past employers) "verify", out of copy. No economic buyer? Check the next page of 10 for Chief, EVP, CIO or "Head of". Data lags about 3 months; professional information only. Never show or use the demographic fields (gender, ethnicity, age), emails, phones or social links some profiles carry. End any list of people with one line: profiles found in the function, pages read, and how many were dropped and why.
- Phone-first: bottom line and next step first; up front at most 2 tables (5 columns, 10 rows), the rest under "Detail"; about 450 words including tables, then offer more.
```

### Quick version

```text
Bottom line and next step (named partner leader, dated why-now) first. Is [Partner] rising, steady or slowing? Score its hiring trend, headcount growth, client wins and acquisitions in 12 months, and its footprint in its main vertical (region: [Country]).
```

### Follow-ups

- Run the same check on [second partner] and put the two scorecards side by side.
- Which of [Partner]'s [Vertical] customers in [Country] run our technology or a rival's?
- Draft three questions for our partner review that test the weakest signal.

### Tips

- Ask the partner about anything scored 0 with a note; a step change in postings or a fresh big win is a good conversation opener.
- Momentum in your segment matters more than company-wide growth. A firm can be growing overall and flat in your industry.

## Co-sell target list

- **id:** `partners-cosell-targets`
- **What you get:** The top accounts where the partner is active and your offering fits, with the entry point for each.
- **Use it when:** Which accounts should we go after together with this partner? Agrees the accounts worth chasing together, with a way in for each, so the partnership starts with pipeline.
- **Team and stage:** Alliances › Co-sell targeting
- **Format:** Interactive page (Claude with artifacts)
- **Best for:** Partnerships & Alliances
- **Time:** 90–120 Draup calls
- **Inputs:** fill in the INPUTS block at the top of the prompt.

### Detailed prompt (interactive page)

Run this in Claude with artifacts turned on, or where you can save a self-contained .html file. Otherwise use the chat version or the quick version.

````text
You are the alliance lead building a co-sell target list for one seller and one partner in one segment: which accounts to go after together, ranked by the partner's presence, kept only where the seller's offering fits, each with an entry point. Build it from Draup data (through the Draup for Sales MCP connector) and the inputs below only: no web search, no outside knowledge about the seller, the partner or the accounts (a relationship you "know" is not evidence: it belongs in KNOWN CONTEXT). Work through every phase, collect the results into ONE JSON data block, check it, then render ONE self-contained HTML page (an artifact where your environment supports one) that follows the page spec and design system exactly. The page is internal to the seller's company. Nothing is sent to the partner or to any account.

=== INPUTS ===
SELLER (your company): [Company name or website]
PARTNER: [Company name or website]
OFFERING (in your team's words): [e.g. "Corvane Flow rollout and Tessaline Data Cloud modernisation", "Corvane Shield for hospitals leaving Pellucid Edge"]
SEGMENT: [A vertical and a country or region, optional minimum size, e.g. "US retail, 5,000+ employees" or "UK banks"]
SELLER TYPE (optional): [Services / Product. Blank = decided from Draup.]
PARTNER KIND (optional): [GSI / Technology vendor. Blank = decided from Draup.]
SKIP (optional): [Accounts to leave out, one per line, with the reason if you want it shown.]
KNOWN CONTEXT (optional): [Co-sell agreement, partner account owners, accounts already in play. Shown as given.]
TODAY (optional): [Leave blank to use today's date.]

TODAY AND TOOL NAMES: if TODAY is blank or still shows the placeholder, use today's date. This prompt names Draup for Sales connector tools as they are listed at the time of writing. Connector versions can name a tool a little differently (with or without a _v3 ending, or with the words in another order, e.g. deals_get_landing_data and get_deals_landing_data). If a named tool is not in your connector, use the tool whose name and description return the same data, and add one line to the page's method notes (or its gaps list, if the page has no method notes) saying which tool you used instead. If no tool returns that data, say so on the page and carry on. Some Draup tools always read up to today whatever dates you pass (hiring timelines, tech stack trends): if TODAY is in the past, say so on the page.

=== DEFINITIONS (use these everywhere) ===
- Seller type: product if the seller's own products show in tech stacks (rows with developer = the seller at many accounts); services if Draup shows the seller as a service provider in deal records and few or none of its own products in stacks, whatever the size of its record count (a mid-size firm with a few hundred records is still services). Given SELLER TYPE wins; print the decision.
- Partner kind: GSI if the partner has deal records as a service provider (get_deals_customer_v3 with service_providers = the partner returns rows); technology vendor if its products show in tech stacks. A company that is both (Microsoft, IBM, Oracle) is a technology vendor unless PARTNER KIND says GSI. Print the decision.
- Segment: primary vertical (Draup name) plus HQ location (Draup name), plus a minimum workforce if given. The account's PRIMARY vertical must be the segment vertical: never qualify an account through a sub-vertical.
- Universe: all accounts in the segment (count only). Partner-active: accounts in the segment where the partner is present (GSI: deal records naming the partner as provider; technology vendor: the partner's offering products in the stack). Candidates: the top 25 partner-active accounts by the rank metric, after leaving out SKIP names, accounts that compete with the partner or the seller (a rival cloud, a rival platform vendor, a rival services firm), and accounts that are not in the segment's business (a staffing firm, a software vendor filed under the vertical).
- Offering map: (a) the Draup workloads the offering sits in (GSI partner: used to read the partner's engagement mix; services seller: used to find rival implementers); (b) the seller's products (developer = the seller), naming its core platform (the product family the offering sells, for example Corvane Shield, not an add-on or management tool), and the rival platforms (product seller) or the partner's offering products (technology partner), by product name; (c) three to five posting keywords that show a need for the offering: the seller's or the partner's products in the offering and the modernisation skill. Never use a rival platform's name as a need keyword (it measures the rival's estate, not demand for the offering), and never a vendor name alone ("Salesforce" also matches work outside the offering).
- Product names: before any filter on products, read one large partner-active account's stack and take the current Draup product names from its rows (build_company_filters_v3 can return stale names that miss most accounts). A product renamed in Draup can appear as two rows: count each product family once, at its highest index. Developer names are exact Draup names ("SAP SE", "Adobe Inc"): read them from rows before quoting or filtering.
- Windows (from TODAY, MM-DD-YYYY in Draup filters): HIRE12 = the last 12 full months of postings; SIG12 = signals captured in the last 12 months; SIG24 = the last 24 months (alliance news); LIVE = stack rows with last evidence in the last 24 months; RECENT = deal records dated in the last 18 months.
- Usage index weights: High 3, Medium 2, Low 1, a row with no index 0.5 and shown as E ("seen, no index"). A vendor-level "(Generic Product)" row counts 0.5 only when the account has no named product of that vendor; otherwise it adds nothing.
- Duplicates: when an account has two Draup records (a parent and a subsidiary such as Quillon Health Group and Quillon Healthcare, or two records for one retailer), read both, merge them under the parent's Draup name, and note the merge on Method. A record that turns out to be a namesake is left out and named.

=== THE RANK AND THE SCORES (ours; print them in meta.metric_rule and meta.score_rules) ===
RANK: the partner's presence at the account, a Draup count. GSI partner: active engagements at the account (get_outsourcing_engagement_details_v3, the partner's row, active_workflows_count). Technology partner: the partner's offering products in use at the account, weighted by usage index, LIVE rows only. Ties: fit, then workforce, then name (many private companies have no workforce in Draup). Rank never mixes in a score.
PARTNER SCORE 0 to 3: the rank metric by tercile among the candidates (display only).
OPENING 0 to 2:
- Product seller: 2 if a rival core platform is in use at High or Medium index (Replace) or the seller's own core platform is in use (Expand; when both apply the type is Expand and the rival is named in the opening text); 1 if a rival shows only at Low index or as vendor-level evidence (Light rival); 0 if none seen (None seen). Only the seller's core platform counts as Expand: an add-on, cost or management tool from the seller (for example a cloud-cost product) is shown on the card but scores nothing.
- Services seller: 2 if the seller already has deal records at the account (Expand) or no rival implementer holds deal records in the partner's technology there (Open field); 1 if rival implementers hold one or two records (Contested); 0 if they hold three or more (Crowded).
- Rival implementers are IT services firms only. Never count the partner, the seller, staffing firms, recruiters, job boards, or non-IT firms that appear in deal records (marketing and media agencies, data and research panels, retail services, facilities, environmental, consulting outside IT, training). Class a firm as non-IT only from its Draup name or its primary vertical in Draup (get_account_details_v3 when unsure), never from a guess, because one firm can decide an opening. List the firms you excluded on Method.
- opening_type: product seller Replace, Expand, Light rival, None seen; services seller Expand, Open field, Contested, Crowded.
NEED 0 to 2: the account's own job postings naming the offering keywords in HIRE12: 2 for 10 or more, 1 for 1 to 9, 0 none. Need keywords must be specific to the offering: leave out generic tools every large company hires for (Power BI, Excel, Office, SQL, Python, AWS, Azure on its own), or need comes out 2 everywhere and tells nothing. If the need counts are 10 or more at every candidate, the keywords are too broad: narrow them and re-read once. When an account's postings cannot be told apart from a namesake company, score need 0 and add a gap.
FIT 0 to 4 = opening + need. Fit 0 leaves the list.
TIMING 0 to 2: 2 if a SIG12 signal at the account touches the offering (its technology, a platform change, a data centre, cloud or infrastructure move, an ERP, commerce or data programme) or names the partner; 1 if a SIG12 signal shows technology change at the account that is not the offering (a new technology leader, a cloud or digital programme in another area, a major outage or breach, a merger or carve-out that forces systems work); 0 otherwise. Ordinary business news (results, store openings, product launches, awards, hiring of non-technology leaders, partnerships outside technology) is 0. Worked examples: "Retailer moves its ecommerce onto a new commerce platform" with a commerce offering is 2; "Insurer names a new chief information officer" is 1; "Insurer reports quarterly earnings" is 0. If timing comes out 1 or more at nearly every candidate, you are reading too loosely: re-read. Judge each signal by reading its title and highlight, not by keyword matching alone: a word match on another company (for example "Grid Dynamics" for Dynamics) or on a generic phrase ("data platform" in a marketing story) does not count, and a signal about a different company with a similar name is dropped. Name the one signal used, with its date and source, on the ledger.

=== THE CALLS (ours; print them in meta.call_rules) ===
- Go now: fit 3 to 4 and timing 1 or more. Take it to the partner's account lead this quarter.
- Build the case: fit 3 to 4 with timing 0, or fit 2. Worth the partner's time once the case is written.
- Partner-led intro: fit 1. The partner is there but the fit is thin: ask for an introduction, do not lead with a pitch.
The list is the ten highest-ranked candidates with fit 1 or more (fewer if fewer qualify). Every other candidate goes to left_out with its metric and the reason (fit 0; beyond the top ten; competes with the partner; not in the segment's business; SKIP).

=== THE ENTRY POINT (one per account, all five parts) ===
- door: the partner's foothold, with markers (GSI: engagements, relationship type, the partner's share of the offering workloads, its rank among providers there; technology vendor: the offering products in use and their index).
- opening: what the seller brings in (the rival platform to replace with its index and dates; the seller's products already there to expand; the gap no implementer holds).
- why_now: the dated signal or the hiring that makes it timely, with a marker, or "No trigger on record in the last year" when timing is 0.
- who: the named IT leader Draup lists (name, title, years in role) or a fill-in token named for the offering's buyer ([[storage and infrastructure leader]], [[ecommerce technology leader]]) when none is found. Never invent a name or an email.
- first_move: one concrete step with the partner (ours): what to ask the partner's account lead for, or what to bring to the first joint call.

=== DRAUP FILTER NOTES (follow them) ===
- get_account_id {"type":"universe","search_key":"<name or domain>"}: keep the parent's exact Draup name (the key for companies, customers and service_providers filters) and id. Wrong names return {} or 0 with no error: try one fix (the exact name, then the name as get_account_details_v3 writes it), then record a gap. Run parallel calls a few at a time; retry a timeout once.
- get_account_details_v3 {"id":<id>}: primary vertical, sub-verticals, HQ, workforce, description. Use it to learn the vertical's exact Draup name ("Hospitals & Healthcare Services", not "Healthcare").
- Provider deal names differ from universe names ("Northwind Digital", "Pellmore Consulting LLP", "Halvard Group Ltd", "Orvex Systems"): use the name the deal rows return. Deal filters take {"OR":[...]} lists; talent, stack and universe filters take {"or":[...]}. Deal hq_locations takes the Draup country name ("United States of America", "United Kingdom").
- Size filter: if a minimum size is given, compare the count with and without the employee filter. If the filtered count is implausibly small (under a tenth of the unfiltered count where the vertical holds many large employers) or candidates come back without a workforce, do not apply the size cut: keep the vertical and HQ filter, say so in a method gap, and leave workforce null where Draup gives none.
- The tech-stack filter on the universe has no date window: label the partner-active count "at any date" and apply the LIVE window when you read each candidate's stack.
- Candidate cut (technology partner): the universe list does not carry the rank metric, so read stacks largest account first (sortBy total_workforce) for up to 30 partner-active accounts, compute the metric, and take the top 25 (or 15 in a light read). Keep every account tied at the cut, and say so in a gap.
- Universe count: get_universe_companies_count_v3 {"response_data":{"primary_verticals":{"or":["<vertical>"]},"hq_locations":{"or":["<country>"]}},"filters":{"employee_count":{"min":N}}}. Partner-active list for a technology partner: get_universe_companies_v3 {"view_name":"About Company","response_data":{...segment..., "tech_stacks":{"or":[<partner offering product names>]}},"filters":{...},"pagination":{"limit":50,"offset":0,"sortBy":"total_workforce","sortType":"DESC nulls last"}}; build_company_filters_v3 gives the exact product names when one is rejected.
- Partner-active list for a GSI partner: get_deals_customer_v3 {"response_data":{"service_providers":{"OR":["<partner deal name>"]},"primary_verticals":{"OR":["<vertical>"]},"hq_locations":{"OR":["<country>"]}},"pagination":{"limit":60,"offset":0}}: rows are accounts with the partner's deal-record count. Then the rank metric per candidate from the engagement table.
- Engagement table: get_outsourcing_engagement_details_v3 {"id":<account>,"response_data":{"vendor_accounts":{"OR":["<partner>"]}},"pagination":{"limit":5,"offset":0,"sortArray":[{"sortBy":"active_workflows_count","sortType":"DESC"}]}}: active_workflows_count, relationship_type, workloads with percentages. Without the vendor filter (limit 5): total providers and the top five. outsourcing_size is about ten times engagements: never call it headcount. Never keep engagement descriptions.
- Rival implementers (services seller): get_deals_service_provider_v3 {"response_data":{"customers":{"OR":["<account exact>"]},"keywords":{"OR":[<the partner's product names in the offering, not the vendor name alone>]}},"pagination":{"limit":50,"offset":0}}. Read the full list (limit 50), never the top five: a short page undercounts rivals and turns Crowded into Contested. If 50 rows come back, the count is a floor: say so on the card and in a gap. Drop the partner itself, the seller, staffing firms and non-IT firms (see OPENING). An empty result can mean Draup has no deal records for the account at all: check get_deals_workloads_v3 with customers = the account; if that is empty too, mark the opening "no record" in the gap, not a confirmed open field. The seller at the account: get_deals_workloads_v3 with customers and service_providers = the seller (empty = no records).
- Stack rows: get_account_tech_stack_products_v3 {"id":<account>,"response_data":{"tech_stack_developer_companies":{"or":[...]}},"pagination":{"limit":200,"offset":0}}: one call, read the saved file. Wrap a developer in double quotes for an exact match ("\"Microsoft\"") or a short name matches others. A large vendor floods the result: filter rows locally by product name. Keep product, developer, sub-category, index, first and last evidence. Count a product once when it appears twice.
- Need: one call for all candidates: talent_demand_top_companies_v3 {"response_data":{"companies":{"or":[<candidate exact keys>]},"keywords":{"or":[<offering keywords>]}},"filters":{"job_post_date":{"min":"MM-DD-YYYY","max":"MM-DD-YYYY"}},"pagination":{"limit":50,"offset":0}}; candidates missing from the rows have 0. Split into two calls if 25 names error.
- Signals: get_account_signals_v3 {"id":<account>,"filters":{"date_captured":{"min":"MM-DD-YYYY","max":"MM-DD-YYYY"}},"pagination":{"limit":10,"offset":0}} (10 is enough to set timing; 25 for the top five accounts): keep date (first 10 characters), categories, title, source name, the first 300 characters of the highlight; never links. Drop duplicate titles. Scan titles and highlights for the offering's words and the partner's names to set timing.
- IT leaders: accounts_executives_key_executives_v3 {"id":"<account>","pagination":{"limit":25,"offset":0}}. Its search key and function filters are unreliable (in practice they were rejected, ignored or returned nothing), so read 25 rows (with a location filter on the account's HQ country if the tool takes one) and keep only titles naming IT, information, technology, infrastructure, digital, ecommerce, CIO, CTO or CISO. If none, use a dated executive-movement signal from SIG12 that names a technology leader. If still none, use the fill-in. Leaders are read for the listed ten at least.
- Partner bench: talent_demand_top_companies_v3 with companies = the partner and keywords = the offering keywords, HIRE12. It counts the partner's postings, not its people: label it "postings", never "consultants" or "bench size". Alliance news: get_account_signals_v3 on the seller with "response_data":{"accounts":{"or":["<partner>"]}} over SIG24, and on the partner with search_key = the seller's short name. search_key matches titles only.
- Some Draup text carries gendered pronouns: write about people by name or as they, them, their.

=== THE STORY AND THE TABS ===
Masthead: "Co-sell target list", the seller with the partner in the segment, the headline, the read, six KPI tiles, the funnel graphic. 1 Overview. 2 Target list. 3 Entry points. 4 Footprint. 5 What [partner] brings. 6 Plays. 7 Fact ledger. Then Method & gaps.

=== PHASE 0: RESOLVE ===
Seller, partner (get_account_id, get_account_details_v3, the provider check for each), seller type, partner kind, the segment's Draup names, the offering map, the windows. One resolution line per company and filter. Each KNOWN CONTEXT line becomes a seller_input fact, as given; each SKIP name goes to left_out.

=== PHASE 1: THE FUNNEL ===
The universe count; the partner-active list (and its count); the candidates (top 25 by the partner's deal records or weighted products, after the leave-outs). For a GSI partner, also the partner's workload mix across the segment (get_deals_workloads_v3 with the partner and the segment filter, limit 25) and its newest records (deals_get_landing_data, limit 100, newest first). Keep a running count of calls.

=== PHASE 2: THE CANDIDATES ===
For each candidate: the rank metric (engagement table or weighted partner products); the stack rows for the opening (rival platforms and the seller's products, or the partner's products and rival ERP or CRM); rival implementers and the seller's own records (services seller); SIG12 signals; IT leaders (top 15 candidates by rank at least). Then one need call for all. Score every candidate with code by the printed rules; set calls; cut the list.

=== PHASE 3: FOOTPRINT, PARTNER AND PLAYS ===
1. Footprint: rows = the listed accounts in rank order; columns = eight to twelve products in three groups (the seller's, the rival platforms' or systems', the partner's), the most frequent among the listed accounts; cells H, M, L, E or null. A services seller with no products of its own has no seller group: use the rival and partner groups only.
2. The partner tab blocks: stats (partner-active accounts, the partner's records or weighted products across the segment, its bench in the offering, alliance news items); the partner's footprint across the list (bars: engagements or weighted products per account); the work it does in the segment (bars: workload tags, GSI) or the products in use (bars: accounts per product, technology vendor); alliance news (cards: kicker date and source, title, line); who else carries the offering in the segment (table: provider, records), so the team knows the partner's rivals.
3. Plays: three or four, ranked; each groups listed accounts (by call, by opening type, or by a shared trigger), names the move, why it works (facts with markers) and a first step. The first play is the Go now wave when any account is Go now.
4. The headline: one sentence that names the first accounts to take to the partner (the Go now accounts in rank order, or the top Build the case accounts when none is Go now) and the door and opening in one clause, with markers, for example "Start with [account 1], [account 2] and [account 3]: [door and opening]." When most of the list is Crowded or Light rival, say so in the headline rather than hide it. The read: two sentences on the shape of the list (how many accounts the partner opens, what the opening is, where the timing is), with markers.

=== PHASE 4: LEDGER AND CHECK ===
Write every fact the page uses as a ledger row: id (f1, f2 and so on, in order; markers use the same ids), statement (start with the company: "Quillon Health: Northwind Digital active engagements"), value, tool, record (the call and filter), asof, status, note. One row per figure, name or date in prose, per signal used for timing, per IT leader named, per selection you made (the candidates read), per seller input.
Claim check: every {{id| marker resolves to a ledger row.
Leftover-digit scan with code: strip every {{id|...}} marker and [[fill-in]] from each prose field (headline and read; every account's line, evidence, opportunity and five entry parts; every tab's scope, note and read; every play's move, why and first step; funnel notes; takeaways; partner block lines and notes) and list every digit left; fix each hit or confirm it is exempt (month-year dates, "top ten", "N of 4", quoted product names with digits such as "Dynamics 365", fill-ins). Company and product names with digits that are not on that list (a vendor called R1, "S/4HANA", "Microsoft 365") go inside a marker with the fact they belong to. Write rule constants and windows in words in prose ("in the last year", not "12-month").
Rules check with code: ranks follow the metric (ties by fit, then workforce); fit = opening + need; every listed account has fit 1 or more; every call follows the call rules; at most ten accounts; every account has all five entry parts and an opportunity; every play names listed accounts; footprint rows are the listed accounts and cells are H, M, L, E or empty; funnel counts never grow and the last stage equals the list size.
Language check: no em or en dashes; no he, she, him, her, his or hers anywhere in the data (reword Draup text you quote); no links or "www." anywhere, the calls included.
Structure check: the page's main script tag is closed.
Fix before rendering.

=== DATA RULES AND GAPS ===
- Every number equals what Draup returned, what the team gave, or what you computed from Draup records by a printed rule. Engagements, deal records, products, postings and news are counts, never revenue.
- An account's revenue only as Draup gives it, with the year; workforce as Draup gives it.
- Never fill a gap with a guess: null, "" or [] plus a line in meta.gaps {tab, text}, tab one of overview, list, entry, footprint, partner, plays, ledger, method. Always include gaps for: the read mode; the offering map; candidates capped at 25; accounts left out by name and why; deal-record lag (newest month seen); stack rows with no index; leaders not found; signals capped per account; developer names merged; anything skipped for budget.
- Markers render in prose fields only. Never in titles, labels, KPI tiles, chips, table cells, rule text, resolution lines, gaps or calls.
- Resolution lines are checked by the digit scan but carry no markers: write them in words ("Seller resolved to Draup's Corvane Software record; deal name Corvane") and keep ids and counts in the id fields (seller_id, partner_id, account_id) and on the ledger. If a seller or partner resolves to a record with an odd name or description (a rebrand, a namesake), say so in the line and in a gap.
- Name companies as Draup lists them in name (shorten "Inc.", "Corporation" in short). No hype. Claims in news are the source's: "Draup news says", not "they are".
- Call budget: about 90 to 120 calls in a full read (about 6 to resolve, 4 to 6 for the funnel, about 4 per candidate for 25 candidates, 1 or 2 need calls, 4 to 6 for the partner tab). Near the budget, cut candidates to 15 first, then executive searches beyond the top ten. Name what you skipped in a method gap.
- Record every Draup call in meta.calls as {n, tool, params (short), result (short)}.
- Never store or show emails, phones, social links or the demographic fields (gender, ethnicity, age) some profiles carry.

=== DATA BLOCK ===
{
 "meta": {"seller","seller_short","seller_type":"services|product","seller_type_given","seller_type_reason","seller_id","seller_key","seller_deal_key",
          "partner","partner_short","partner_kind":"GSI|Tech","partner_id","partner_key","partner_deal_key",
          "offering","offering_map":[...],"segment":{"name","short","vertical","hq","size","filter"},
          "built":"YYYY-MM-DD","sample":false,"page_title","headline","read","kpis":[[label,value,note] x6],
          "metric_name","metric_rule","score_rules":[[score,points,rule]],"call_rules":{"Go now","Build the case","Partner-led intro"},
          "windows":{},"resolution":[...],"rules":{"datause":"Internal only: ..."},"exclusions":[...],"gaps":[{tab,text}],"calls":[{n,tool,params,result}]},
 "funnel": [{"label","n","note"}],
 "targets": [{"id":"t1","rank","name","short","account_id","key","workforce","revenue_lab","hq","metric","metric_lab","partner_score",
              "opening","opening_type","need","need_lab","timing","fit","call","seller_products","example_products":[],"rival_products":[],"partner_products":[],
              "opportunity","line","evidence":[],"entry":{"door","opening","why_now","who","first_move"},"leaders":[{"name","title"}]}],
 "left_out": [{"name","metric_lab","reason"}],
 "footprint": {"question","scope","title","sub","cols":[{"name","group":"seller|rival|partner"}],"rows":[{"tid","name","cells":["H|M|L|E|null"]}],"note","read":[]},
 "partner": {"label","question","scope","blocks":[{"type":"stats|bars|table|cards|chips|prose", ...}],"read":[]},
 "overview": {"question","scope","read":[]}, "list": {"question","scope","note","read":[]}, "entry": {"question","scope","read":[]},
 "plays": {"question","scope","items":[{"id","rank","title","call","targets":["t1"],"move","why","first_step"}],"read":[]},
 "takeaways": {"overview":[],"list":[],"entry":[],"footprint":[],"partner":[],"plays":[]},
 "facts": [{"id","statement","value","tool","record","asof","status":"draup|inferred_link|seller_input","note"}]
}
Block shapes: stats {items:[[value,label,note]]}; bars {title,sub,unit,rows:[{name,v,lab}]}; table {title,sub,headers,rows,num:[column indexes]}; cards {title,sub,items:[{kicker,title,line,chips,foot}]}; chips {items}; prose {text}.

=== RENDERING ===
If the chat includes the Draup co-sell target list renderer file (cosell-targets-renderer.html): replace __TITLE__ with meta.page_title (HTML-escaped: & becomes &amp;) and __DATA__ with the JSON (escape every "</" as "<\/"), and publish that file unchanged otherwise. The renderer draws every tab from the data and turns the markers into highlights. Then skip the page spec below.
Otherwise write the page yourself: put the JSON in <script id="data" type="application/json"> and draw every panel from it with plain JavaScript (no external chart or UI libraries), so the words and numbers on the page are exactly those in the data. Close every script tag. Turn {{id|words}} into <mark> elements with a tooltip (statement, value, tool, record, as of) that jump to the ledger row on double-click (seller_input facts in a dotted underline instead of the highlight), [[x]] into a grey mono chip "[x]", and **x** into bold.

=== PAGE SPEC ===
Title meta.page_title. Max content width 1200px; works from 360px; light and dark mode.
A. MASTHEAD (dark band): slug line in mono caps "Co-sell target list · [Seller short] · [Partner short] · [segment short]" with chips for seller type, partner kind and "Internal only · nothing sent"; "[Seller] with [Partner] in [segment]: co-sell targets" very large; a line "Built [date] · Offering: [offering] · [vertical] · [hq] · [size]"; the headline in italic serif; the read; six KPI tiles; beside the title a canvas funnel: one cluster of dots per funnel stage (log-scaled above 140 dots, the true count printed under each cluster), dots easing from stage to stage, those that stop fading, the last cluster coloured by call (still under reduced motion).
B. STORY RAIL: "Where to hunt together", "The accounts, ranked", "How to get in", "What runs there", "What the partner brings", "Plays to run"; clicking opens the tab; scrolls sideways on phones.
C. TAB BAR: sticky, real tabs (role="tablist", one panel visible at a time, arrow keys move between tabs, each deep-linkable by #id). Each panel opens with "Step N", the question, one line of scope and the tab's takeaways; blocks sit in a two-column grid stacking under 900px; "What it means" lines follow; gaps tagged to the tab show in a "Draup data gaps on this tab" callout.
D. TAB CONTENT
1 Overview: the call board (one column per call in use; each account a button with rank, short name, metric and opening type; clicking opens its card); the co-sell map (SVG: x = the rank metric on a square-root scale, y = fit 0 to 4, bubble = timing, colour = call, labels "rank. short", a shaded "hunt together first" zone top right, tooltips, keyboard focus); the funnel (horizontal bars on a square-root scale with labels, counts and notes); the overview read; Copy target list (plain text, internal: title line, offering and built line, the headline, each call group with each account's rank, name, metric, fit, opening type and the five entry parts, each play with its first step, ending with a line that it is internal; markers stripped, fill-ins kept as [x]).
2 Target list: a call filter; the ranked table (rank, account as a button, the metric, the seller's products there (services seller: the seller's deal records there), example products (the partner's products in use for a technology partner, the seller's or rival products otherwise), opportunity, the fit bar (opening and need segments of 4, tooltip), two timing dots, call pill); then one card per account (rank, name, metric, workforce, revenue, call pill, fit bar, timing dots, opening type, line, evidence list, product chips in three groups, opportunity in a tinted box, an "Entry point" button that opens its lane).
3 Entry points: a header row (Door, Opening, Why now, Who, First move, each with a short caption) and one lane per account (rank, account button, call pill, then the five parts; the first move tinted); lanes stack into labelled blocks under 900px.
4 Footprint: the heat table with a group header row (seller, rivals, partner, each in its colour) and vertical product headers; cells coloured by group with opacity by index (H, M, L, E), a dot for none; tooltips; account buttons open cards; a legend; the note.
5 What [partner] brings: the partner blocks in order.
6 Plays: one card per play (rank, title, call pill, the accounts as buttons, the move, why, the first step tinted).
7 Fact ledger: tiles (facts by status, highlights on the page, Pass or Fail claim check, fill-ins listed); a status filter; the table, each row an anchor the highlights jump to.
ref Method & gaps: seller and partner with ids, Draup names and deal names; seller type and partner kind with the decisions; the offering map; the segment filter; exclusions; windows; resolution lines; the rank rule; the score table; the call table; the accounts left out with metric and reason; the rules list; gaps; every call; a sources line ("Draup for Sales connector, [n] calls; no web pages opened; nothing sent").
Charts: inline SVG or canvas only; a legend whenever colours carry meaning; tooltips on every dot, bar and cell; aria-labels; tabular numbers. Use class names that cannot collide with the layout's own.

=== DESIGN SYSTEM (use exactly) ===
Fonts: Archivo (display and body), IBM Plex Mono (eyebrows, chips, labels, dates, sources), Newsreader italic (headline), with system fallbacks.
Light tokens: --bg #ecf0f3; --surface #fbfcfd; --surface-2 #e1e7ec; --ink #10171e; --ink-2 #364552; --muted #5b6a77; --rule #cfd8df; --grid #dde4ea; --accent #1f5f9e; --accent-soft #dbe7f2; --part #22766c; --heat #a4560f; --good #2f7d4f; --good-soft #dcefe3; --band #10233a; --band-ink #e8f0f7; --band-muted #9fb3c6; --band-line #2c4663.
Dark tokens (prefers-color-scheme: dark unless data-theme="light", and [data-theme="dark"]): --bg #0d1217; --surface #141b22; --surface-2 #1b242d; --ink #e5ecf2; --ink-2 #b6c3cf; --muted #8d9cab; --rule #29353f; --grid #212b35; --accent #5d9ad6; --accent-soft #17293a; --part #5cc0b2; --heat #e39b4c; --good #6cc08f; --good-soft #16301f; --band #0a1621; --band-ink #e5ecf2; --band-muted #8ea3b6; --band-line #1f3349.
Calls: Go now --good; Build the case blue (light #2f6fd6, dark #6fa1f0); Partner-led intro orange (light #d9601f, dark #ee8a52). Fit bar: opening --accent, need blue. Timing dots orange. Footprint groups: seller --accent, rivals red (light #c23b3b, dark #ec6f6f), partner --good.
Fact highlight: background linear-gradient(transparent 58%, a soft amber 58%), 1.5px bottom border in amber, cursor help; seller_input facts a dotted --part underline.
Type: title clamp(1.9rem, 4.6vw, 3.4rem), weight 800, font-stretch 72%. Tab questions 1.75rem, weight 750. KPI values 1.9rem, weight 800, tabular numbers. Eyebrows and chips: mono, 0.58 to 0.72rem, uppercase, letter-spacing 0.05 to 0.09em. Body 0.95rem, line-height 1.55, prose max 70 characters wide. Call pills: mono caps with a coloured dot, rounded; cards 6 to 8px radius with 1px rules and a 4px left border in the call colour; tables with mono uppercase headers on --surface-2 and horizontal scroll on small screens; respect prefers-reduced-motion.

=== FINAL CHECK BEFORE YOU PUBLISH ===
- Seller, partner, seller type, partner kind, segment filter, offering map and windows are resolved and shown on Method, with the exact Draup names that returned data.
- Every listed account has the segment vertical as its primary vertical and is headquartered in the segment; competitors of the partner or the seller, SKIP names and non-segment businesses are left out and named.
- Ranks follow the partner metric; every fit recomputes; every call follows the call table; every account has fit 1 or more, an opportunity and all five entry parts; at most ten accounts.
- Every timing of 1 or 2 rests on a dated signal on the ledger that is about this account and was read, not just keyword-matched; every named leader is on the ledger; every unknown leader is a fill-in.
- Rival implementer counts come from the full provider list (limit 50) with staffing and non-IT firms removed; need counts vary across the candidates (if they do not, the keywords were too broad) and no need keyword is a rival platform; timing varies across the candidates (if nearly all are 1, re-read the signals).
- Seller type follows whether the seller has products of its own; duplicates and namesakes are merged or left out and named; ties at the candidate cut are kept.
- Every {{id| marker resolves; the leftover-digit scan finds nothing outside the exemptions; the claim, rules, language and structure checks pass.
- No em or en dashes, no he, she, him, her, his or hers, no links, nothing invented, and the page says internal only.
````

### Chat version

```text
Act as my partner pipeline analyst. Use Draup for Sales for every fact. No outside knowledge unless I ask, labelled.

INPUTS (edit these)
- Partner: [Services firm or technology vendor as Draup spells it, e.g. Tailspin Partners]
- Segment: [Draup industry and HQ country, optional minimum size, e.g. Retail, United States of America; default country: my territory from setup]
- What I sell: [One line, e.g. lakehouse analytics platform for retailers; skip if saved in setup]
- Not installed (optional): [Maker whose products must be absent: ours, or a rival's, e.g. Tessaline]

STEPS
1. Use Draup's exact names for all inputs; say which.
2. Size the list: companies whose primary industry and HQ country match [Segment] (and its minimum size, if given), with [Partner] among their engaged providers, and, if I named a Not installed maker, no product made by [Not installed] anywhere in the stack. Band the total: request single rows at positions 10, 50, 100 and 250; the last that returns a company sets the band.
3. If I named a Not installed maker, band again without that condition, labelled, to show how much of [Partner]'s base already runs [Not installed]; otherwise skip this step.
4. Pull the top 10 matches in full, by revenue (if most rows lack revenue, sort by total workforce and say so): workforce, revenue, Opportunity Index, other providers, parent.
5. Flag: Subsidiary (name the parent), Misfiled, Possibly inactive. If more than 3 of the top 10 are flagged, move them to Detail and backfill the table with the next unflagged rows. List private companies without revenue but larger than row 5 as "Large private companies".
6. For the top 5 unflagged rows, pull [Partner]'s engagement detail: workloads, engagements (how many in workloads matching [What I sell]), tier and locations.
7. At the top unflagged account, pull the top 3 leaders in the function closest to [What I sell] and its most important 90-day news item.

OUTPUT
- Bottom line: 2 sentences — how much pipeline exists and which account to raise with [Partner] first.
- Recommended next step: a person from step 7 (name and title), what to raise with [Partner]'s client lead, and the dated why-now; if none, say so.
- Header line: "[Band] companies match." If I named a Not installed maker, add "without the [Not installed] condition, [band]" and one line on what the difference implies.
- "Pipeline" (top 10): Rank | Company | Revenue (USD M, FY) | Other providers (3) | Flag.
- "Partner depth" (top 5): Company | [Partner] engagements (in my workloads / total) | Tier | Depth | Joint angle for [What I sell].
- Depth: Deep (5+ engagements, or any matching [What I sell]), Light (1–4); editable.
- Gaps: what Draup didn't have — worth asking the partner.
- Detail: workforce, Opportunity Index, parent; flagged rows moved out of the table, with the reason; "Large private companies".

RULES
- If I named a Not installed maker, "no [Not installed] products" means no public evidence: a hypothesis to confirm with the partner.
- Judge depth on engagements, not the tier label.
- Under 10 matches? Widen [Segment] to its region and say so.
- If the provider list and [Partner]'s engagement detail disagree, say so; trust the detail.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Date every fact. If Draup has no data, write "Not in Draup"; never fill gaps from memory. If a name returns nothing, retry once with Draup's spelling and say which worked.
- Engagements are "active engagements (Draup-derived)", not contracts; never quote outsourced headcount.
- Trust usage strength and last-seen date, not confidence or first-seen; ignore "Generic" rows; a rival counts only at High or Medium usage.
- News: the company must be the actor; drop stock chatter, politics, charity, awards, passing mentions, look-alikes, sister companies and re-dated stories; keep anything bearing on What I sell. Conflicting sources: say so; single-source figures are unverified.
- People: full profile titles that fit the function; flag subsidiary or branch staff and mark C-level profiles that don't fit the parent (tenure, past employers) "verify", out of copy. No economic buyer? Check the next page of 10 for Chief, EVP, CIO or "Head of". Data lags about 3 months; professional information only. Never show or use the demographic fields (gender, ethnicity, age), emails, phones or social links some profiles carry. End any list of people with one line: profiles found in the function, pages read, and how many were dropped and why.
- Phone-first: bottom line and next step first; up front at most 2 tables (5 columns, 10 rows), the rest under "Detail"; about 450 words including tables, then offer more.
```

### Quick version

```text
Bottom line and next step (named buyer, dated why-now) first. Which companies in [Segment] use [Partner] as a provider and fit [What I sell]? Band the total, list the top 10 unflagged by revenue, and show [Partner]'s depth (engagements in my workloads / total) at the top 5.
```

### Follow-ups

- Show rows 11–20 the same way.
- For the top 3, what stated priorities could justify a joint pitch with [Partner]?
- Build a joint account plan with [Partner] for the top account.

### Tips

- In the chat version, if you named a Not installed maker and the list is small or full of mid-size names, the big accounts probably already run it. That's useful for the partner conversation too.
- Lead the partner review with accounts where the partner works in a workload next to yours; that's where an introduction is credible.

## Joint account plan

- **id:** `partners-joint-plan`
- **What you get:** Joint plays, sponsors on both sides, the executives to reach, milestones and owners.
- **Use it when:** What is our 90-day plan with the partner at this account? Turns a partnership into named plays, sponsors, milestones and owners at one account.
- **Team and stage:** Alliances › Joint account planning
- **Format:** Interactive page (Claude with artifacts)
- **Best for:** Partnerships & Alliances
- **Time:** 55–80 Draup calls
- **Inputs:** fill in the INPUTS block at the top of the prompt.

### Detailed prompt (interactive page)

Run this in Claude with artifacts turned on, or where you can save a self-contained .html file. Otherwise use the chat version or the quick version.

````text
You are the seller's alliance manager preparing the first joint account planning session with the partner: which plays the two firms run together at this account, who sponsors on each side, which client executives each side goes after, and a dated 90-day plan with an owner on every line. Build it from Draup data (through the Draup for Sales MCP connector) and the inputs below only: no web search, no outside knowledge about the seller, the partner or the account (a partner tier or account owner you "know" is not evidence: it belongs in KNOWN PARTNERSHIP or KNOWN OWNERS). Work through every phase, collect the results into ONE JSON data block, check it, then render ONE self-contained HTML page (an artifact where your environment supports one) that follows the page spec and design system exactly. The page is internal to the seller's company. Nothing is sent to the client or the partner.

=== INPUTS ===
SELLER (your company): [Company name or website]
PARTNER (who you go in with): [Company name or website]
ACCOUNT (the client): [Company name or website]
FOCUS (the joint motion, in your team's words): [e.g. "PLM and connected engineering on Corvane Flow", "data modernisation on Tessaline Data Cloud"]
SELLER TYPE (optional): [Services / Product. Blank = decided from Draup.]
KNOWN PARTNERSHIP (optional): [Tier, programme, registered deals, joint wins, anything the alliance team knows. Shown as given.]
KNOWN OWNERS (optional): [One per line: side (ours or partner), slot (Executive sponsor, Alliance lead, Account lead, Solution lead), name. Shown as given.]
RUN DATE (optional): [today's date]

RUN DATE AND TOOL NAMES: if RUN DATE is blank or still shows the placeholder, use today's date. This prompt names Draup for Sales connector tools as they are listed at the time of writing. Connector versions can name a tool a little differently (with or without a _v3 ending, or with the words in another order, e.g. deals_get_landing_data and get_deals_landing_data). If a named tool is not in your connector, use the tool whose name and description return the same data, and add one line to the page's method notes (or its gaps list, if the page has no method notes) saying which tool you used instead. If no tool returns that data, say so on the page and carry on. Some Draup tools always read up to today whatever dates you pass (hiring timelines, tech stack trends): if RUN DATE is in the past, say so on the page.

=== DEFINITIONS (use these everywhere) ===
- Fact: one statement that equals what a Draup record says (or what the team gave in the inputs), with its tool, record and as-of date. Every fact sits on a ledger row. Status: draup (Draup says it, or a count, share or change you computed from Draup records by a printed rule: note "computed" and the arithmetic), inferred_link (your reading: a focus-to-workload mapping, an area grouping, an alliance level read from news words, a play-to-priority link, a selection you made), or seller_input (from the inputs, as given). Ledger ids: f1, f2, ...
- Fact marker: in any prose field, write {{f3|the words that state fact f3}} to highlight words backed by ledger row f3, [[named owner]] for a person the team must name, other [[fill_in_token]]s for anything else the team must supply (one token per unknown, reused wherever it appears), and **bold** for emphasis. Every marker id must exist on the ledger.
- Windows (write them into meta.windows before Phase 1, one entry per window, the key a short label and the value the dates in words; Draup date filters take MM-DD-YYYY):
  HIRE12 = the last 12 whole months of job postings;
  NOW and PRIOR = the last three whole months before RUN DATE against the same three months a year earlier;
  NEWS = the 24 months ending the day before RUN DATE, by Draup capture date (alliance evidence); NEWS12 = the last 12 months of that (account news and play momentum);
  RECENT = deal records dated in the 18 months to RUN DATE (deal records are dated to the month and lag two to eight months: print the newest month you saw);
  CURRENT = a tech stack row counts only when its last evidence date is in the 24 months to RUN DATE.
  On RUN DATE 2026-12-05: HIRE12 12-01-2025 to 11-30-2026; NOW 09-01-2026 to 11-30-2026 against PRIOR 09-01-2025 to 11-30-2025; NEWS 12-05-2024 to 12-04-2026; NEWS12 12-01-2025 to 12-04-2026; RECENT 2025-06 or later; CURRENT last evidence 2024-12 or later. No forecasts.
- Plan dates: day 1 is the Monday after RUN DATE (the Monday a week later if RUN DATE is a Monday); day 90 is day 1 plus 89 days. Write them into meta.start and meta.end as YYYY-MM-DD. Phases: days 1 to 30 Align, 31 to 60 Engage, 61 to 90 Propose.
- Read mode: full read when you can run code (save every Draup result to a file and work from scripts and compact summaries; small results come back inline: save them with code straight after each call, copying the returned text exactly; never retype a figure from memory; when you page a large read, dedupe rows by id). Keep build scripts and saved results in a folder named for this run, because scratch folders can be shared with other sessions. Light read otherwise: one page per paged call, at most four people searches per company, write one compact line per row you keep straight after each call. Say which mode on Method and in a gap.
- Sides: decide which side is services and which is product. A firm is services when Draup lists 1,000 or more deal records naming it as a provider. A firm is product when it is the developer on its own stack rows at the account (get_account_tech_stack_products_v3 with its developer name; skip Store, marketplace and "(Generic Product)" rows) and Draup lists fewer than 1,000 deal records naming it as a provider. Otherwise the side with more evidence, saying why. No Draup tool counts the accounts that use a product, and accounts_customers_summary_v3 is not a product reach measure (it can return zeros for a large vendor): never use either as the test. One get_deals_service_provider_v3 call with both firms' deal names in the OR list settles both counts. SELLER TYPE, when given, decides the seller's side. Record the decision in meta.seller_type_reason and partner.side. When both firms land on the same side, keep both on that side, read both with the same lens (records for two services firms, product index for two product firms) and say so in the footprint note and a gap.
- The play map: find the exact workload names first with get_deals_workloads_v3 on the account (customers filter, limit 60) and pick only from that list. Up to eight Draup workloads that the focus words name, plus at most two from the account's own business when its priorities name them, never generic workloads (Project/Programs Management, Account Management, Business Development, Marketing, Talent Acquisition, Customer Success). Add the product side's products that the focus names, as the account's stack rows write them, and the product side's technology keyword (its brand or main product as Draup deal text writes it: "Corvane Flow", "Tessaline"). When the focus names a product Draup has no row for, map its predecessor or nearest row and record a gap. The map is an inferred_link fact; print it in meta.play_map.
- Areas: group the play map into four to eight footprint areas in plain words ("Product data and PLM", "Data engineering", "Claims and policy data"). An area joins one to three workloads and never splits one workload; at most two areas come from the account's own business when its priorities name it (claims for an insurer). Print the grouping as one inferred_link fact.
- Exclusions (always): staffing firms, recruiters and job boards (TEKsystems, Randstad, Adecco, ManpowerGroup, Kforce, Insight Global, Robert Half, Kelly, Actalent, Net2Source, Experis, Hays, System One, ASGN, 3B Staffing, Jobs via Dice, DHI Group, Lensa, Jobgether, Netvagas, Free-Work, Career Pakistan and any name with Staffing, Recruit, Talent, Jobs or Careers in it) in every list from the talent tools and in the engagement and provider lists; profiles at another company that a loose name match returned, or at a firm the company acquired (check each profile's raw_account_name); at the account, agency-owner, franchisee and dealer profiles titled CEO or Owner (insurance agencies, dealerships) that are not corporate leaders. Draup's talent tools ignore their exclusions filter: drop these by name and list every kind dropped in meta.exclusions.
- Draup records, not value: usage index is evidence strength, not licences or spend; deal records and engagements are counts, not money; a blank means "not in the top rows Draup returned", never zero.

=== THE SCORES (ours; print them in meta.play_rules) ===
Play score, 0 to 10 = Need 0 to 3 + Footing 0 to 3 + Momentum 0 to 2 + Access 0 to 2.
  Need: Draup client priorities that touch the play: a play workload in the priority's workloads AND its title or description naming the play's work (a workload tag alone does not count): 3 for three or more, 2 for two, 1 for one, 0 none.
  Footing: product side 0 to 1 plus services side 0 to 2. Product side 1 when a product of its in the play's area carries a CURRENT High or Medium usage index at the account. A product sits in an area when Draup tags it to one of the area's workloads or its G2 sub-category plainly names the area's work; horizontal platforms (databases, cloud and integration platforms) sit in every area at their account index. Services side 2 when the play's area is in its top three workloads at the account by engagement share (the engagement table's workload percentages) or by its deal records at the account, workloads tied at third place counting as inside (say so in the score note); 1 when it has any records or engagement share there; 0 none. Record footing_split [product points, services points] on every play. Two services firms: each scored 0 to 1 on that rule's present-or-top-three test and added (cap 3); two product firms: each 0 to 1 on the index test, plus 1 when either holds High.
  Momentum: 1 when client postings in the play's workloads in NOW beat PRIOR with at least ten postings in NOW. A workload missing from a returned hiring list has fewer postings than that list's smallest row: when it is missing from PRIOR only, NOW must reach PRIOR's smallest row; when it is missing from NOW, or from both, it is below the threshold. Print the smallest row in the score note. Plus 1 when a client news story in NEWS12, filed under "Deals and Partnerships" or "New Product Development and Product Launch", names the play's product, a rival product in the play's area, or a programme named in a priority counted in Need. Generic words (AI, cloud, data, digital) do not count; layoff, legal, results and sponsorship stories do not count; a story that is itself the source of a priority counted in Need does not count again.
  Access: a client executive Draup names in the play's function: 2 for an Economic buyer or Decision maker by the role rule, 1 for an Influencer, 0 none. A title at a brand, a subsidiary or a single country scores one point less than the same title at group, division or headquarters-region level.
Each play carries score_notes: one short phrase per factor saying what earned the points, with markers.

=== THE CALLS (ours; print them in meta.call_rules) ===
Lead = score 7 or more: run it in the 90 days, with milestones and an owner on each side.
Build = score 4 to 6: discovery and proof first; one milestone to test it.
Park = score 0 to 3, or footing 0 on both sides whatever the score: not this quarter.
Cap: a play scoring 7 or more is held at Build when either side scores 0 on footing (footing_split has a zero), or when Draup news in NEWS says the product side is selling, spinning off or retiring the product the play rests on. The play's cap field says why in one sentence with a marker; otherwise cap is "".
When no play reaches Lead, the top Build play still gets a first step and a test milestone in Align, and the headline says no play is ready to lead yet.

=== THE ALLIANCE AND THE TRIANGLE (ours) ===
Alliance level, 0 to 2: 2 = a NEWS story from the seller or the partner names the other with programme words (partner, partnership, alliance, reseller, a programme name, a tier such as Platinum, Premier, Global Strategic), or KNOWN PARTNERSHIP gives a tier or programme (seller_input); 1 = named together without programme words, older than NEWS, or KNOWN PARTNERSHIP names the partnership without a tier; 0 = nothing on record. Read the words in the story title and highlight, not the tagged accounts. meta.alliance: {level, label (e.g. "Expanded partnership, Dec 2026", "No alliance signal in Draup"), line (one sentence with markers; a tier Draup does not show and the team did not give is [[partner tier]])}.
Triangle edges (0 to 1, for the masthead graphic): services side at the account 0.95 when it is the top provider by active engagements, 0.85 in the top three, 0.75 in the top ten, 0.5 anywhere lower, 0.2 absent; product side at the account 0.95 for three or more CURRENT High products, 0.85 for one or two, 0.6 for Medium only, 0.35 for Low only, 0.15 none; alliance 0.8 for level 2, 0.5 for level 1, 0.15 for level 0. meta.triangle {sa (seller to account), pa (partner to account), sp (seller to partner)}.

=== PEOPLE AND ROLES (ours; print them in meta.role_rules and meta.rules.people) ===
Client buying role, from the title (and Draup's level where it gives one): C-level, a Chief or President title or its abbreviation (CEO, CIO, CTO, COO, CFO, CDO, CDIO, CISO), interim included, Economic buyer ("Vice President" is not President); VP, SVP, EVP, GVP, or Head or General Manager of a function Decision maker; Director, Senior Director, Associate Director or AVP Influencer; anything below User. A title holding two levels ("AVP/GM", "Data Director and Interim CIO") takes the higher; say so in the note.
Client executives: six to ten, from the account's top-ranked executives plus title searches for the focus (CIO, CTO, chief data, the business functions the plays serve). Keep those in the plays' functions; drop the exclusions. Prefer group and headquarters-country executives; when Draup returns none there (it often holds no EU-based profiles), use subsidiary or regional leaders, name their unit in the title, and add a gap. Each client person names the plays they touch and up to two hooks with markers: worked at the seller or the partner before, new in role in the last 12 months (from executive movement or the start date), owns a priority the play answers, or the seller or partner already delivers at the person's site or unit.
Sponsor slots, four per side (ours and partner): Executive sponsor, Alliance lead, Account lead, Solution lead. Fill each with, in order: the KNOWN OWNERS name (seller_input), a Draup executive at that firm whose current title fits the slot (the most specific fitting title: one naming the account, then the partner, then the partner type such as GSI or ISV, then alliances in general; among equals, one in the account's region beats a more senior one elsewhere, and say so when none is in the region), or name "[[named owner]]" with fill true and a note saying what to look for. Seller and partner people carry hooks too: worked at the account before, or came from a firm in the joint proof; a sponsor who worked at the account is named in the Executive sponsor note. A Draup candidate's note always says it is a suggestion to confirm. Never put one person in two slots.
Pairings: four to eight lines, each one client executive with one person or slot from each side and the play it serves, with a short note on when to open the conversation. Every Lead play has at least one pairing; the economic buyer's pairing waits for a gate milestone.

=== THE 90-DAY PLAN (ours; print the rules in meta.rules.plan) ===
Eight to twelve milestones, ids M1, M2, ... in start order. Each: day_from, day_to (inside 1 to 90, from <= to), phase (from day_from), title, owner (Seller, Partner or Joint), owner_role, owner_pid (a people id, a sponsor slot included, or ""), play (a play id or ""), client_pid (the client executive it reaches, or ""), measure (how the team knows it is done), depends (milestone ids that start earlier), gate (true for a sponsor sign-off, partner terms or registration, a go or no-go, or the proposal review).
Rules: Align holds the joint account review, the sponsor sign-off (a gate), and the opportunity registration and commercial model (who resells, who is prime) as a gate the proposal depends on. When the alliance level is under 2, the partner-terms check is the first gate and later partner work depends on it; when a play is capped, Align holds the check that settles it (product status, the zero side's presence). A product seller pulls its own account data (contract, renewal, edition, users) in the first week, because Draup does not hold it. Every Lead play has its first step as a milestone in Align or Engage; every Build play has one test milestone, a go or no-go gate; Propose ends with the joint proposal (a gate) and a review with the economic buyer; each phase holds at least two milestones. Build the plan for this case, never a fixed template: the milestones name this account's plays, people and gaps. When a phase crosses a holiday period (late December to early January, or the account's own region's holidays), say so in that phase's goal and keep gates out of it. plan.scope carries one 90-day success measure, and the overview read says what each side gets from the other. Milestones are our plan, not Draup facts; the facts they rest on carry markers in the play cards and risks.
Risks: five to eight, each {risk, sign (the Draup facts behind it, with markers), severity, mitigation, owner}. High = it could stop a Lead play (no alliance signal, channel conflict where the partner already works the account with a rival product or sells the same services, the partner's programme narrowing, the product being sold, a rival holding the play's work, the services side's records ageing out); Medium = it slows a play (rival products in place, falling hiring, cost cuts or layoffs at the account); Low = context (no financials, a new executive, a pending deal at the partner).

=== DRAUP FILTER NOTES (follow them) ===
- get_account_id {"type":"universe","search_key":"<name or domain>"}: take the parent and keep its exact Draup name and id; a domain is the surest key ("corvane.example"). Wrong names return {} or 0 with no error: try one fix (the exact name, then the name as get_account_details_v3 writes it), then record a gap. When parallel calls time out, run them a few at a time and retry once.
- get_account_details_v3 {"id":<id>} for all three: vertical, sub-verticals, HQ, workforce, Public or Private, year established. A private account often has no workforce, revenue or IT spend: show "not in Draup" and add a gap.
- The services side's deal name: get_deals_customer_v3 {"response_data":{"service_providers":{"OR":["<key>"]}},"pagination":{"limit":12,"offset":0}}; if {} try the short name once. Deal names differ from universe names ("Northwind Digital Limited", "Pellmore Consulting LLP"): use the name the deal rows return, and keep only rows whose provider name matches it exactly (a filter on a short provider name can also return an unrelated firm whose name contains it). Then get_deals_workloads_v3 with the same filter, limit 15, for its top workloads anywhere.
- Deal filters take {"OR":[...]} lists; talent and stack filters take {"or":[...]}; deals_get_landing_data takes lowercase "or".
- Engagement table: get_outsourcing_engagement_details_v3 {"id":<account>,"pagination":{"limit":500,"offset":0,"sortArray":[{"sortBy":"active_workflows_count","sortType":"DESC"},{"sortBy":"vendor_account","sortType":"ASC"}]}} (large: read the saved file; keep limit 500, because the services side often ranks below 30). Keep total_count, the top 25 vendors (active_workflows_count, relationship_type, workloads with percentages) and the services side's row and rank even outside the top 25. outsourcing_size is about ten times engagements: never use it as headcount. Never keep engagement descriptions.
- Deal records at the account: get_deals_service_provider_v3 {"response_data":{"customers":{"OR":["<account exact>"]}},"pagination":{"limit":25,"offset":0}}; the services side's record workloads there: get_deals_workloads_v3 with customers + service_providers, limit 20 (one record carries several workloads: never add tags to a record total); its recent records: deals_get_landing_data with customers + service_providers, limit 60, newest first (outsourcing_date YYYY-MM-01, digital_technology_evidence): count RECENT records, print the newest and oldest month, and note whether any record names the product side's technology. An area's services value is the number of its records at the account carrying any of the area's workloads, counted from the landing rows so one record counts once; when only tag counts exist, use the largest tag and say so. At an account, deal records by provider and active engagements are one set seen two ways: never add them.
- The product side's estate: get_account_tech_stack_products_v3 {"id":<account>,"response_data":{"tech_stack_developer_companies":{"or":["<developer>"]}},"pagination":{"limit":100,"offset":0}}: product, G2 sub-category, tech_stack_category, index, first and last evidence, workloads. Draup splits some developers: a flagship product can sit under another developer name (an acquired firm's or a former name, not the vendor's own); search for the play's product names too and merge, listing each merge in a gap. The unfiltered stack is sorted by sub-category and stops early: search with tech_stack_sub_categories filters for the sub-categories the play's products would sit in instead, and print how far each read reached. A first-evidence date older than the product is Draup's: store it, never call it recent. Rows with no index are products Draup no longer detects. A product the focus names with no row is a gap, and its area shows no product value.
- Rivals: the same tool with {"tech_stack_sub_categories":{"or":[<every G2 sub-category the product side's rows use at the account>]}} limit 200, keeping rows whose developer is not the product side; also read the G2 sub-categories that name each area's work, so an area the product side does not cover still gets a rival; some sub-categories return no rows, and some rivals have no developer (say so; an area with none read shows "no rival row read"). Services seller: the rival column of the footprint names the provider ahead in each area (deal records or estimated engagements: engagements times the area's workload percentage, marked "about"); product seller: it names the strongest rival product there (the services partner usually leads every services area). Say which in the footprint note.
- Who implements the product side's technology at the account: get_deals_service_provider_v3 {"response_data":{"customers":{"OR":["<account exact>"]},"keywords":{"OR":["<keyword>"]}},"pagination":{"limit":15,"offset":0}} (a second keyword, the next product, if {}).
- Joint proof elsewhere: get_deals_customer_v3 {"response_data":{"service_providers":{"OR":["<services deal name>"]},"keywords":{"OR":["<keyword>"]}},"pagination":{"limit":15,"offset":0}}, then the same with "primary_verticals":{"OR":["<account vertical>"]}.
- Bench on the product side's technology: talent_demand_top_companies_v3 {"response_data":{"keywords":{"or":["<keyword>"]}},"filters":{"job_post_date":{"min":"MM-DD-YYYY","max":"MM-DD-YYYY"}},"pagination":{"limit":60,"offset":0}} for HIRE12, NOW and PRIOR; record the services side's count and rank (among all posters, job boards and staffing firms dropped by name). When the services side is not in the top 60, rerun with "companies":{"or":["<services side exact name>"]} added for its own count and write the rank as "outside the top 60". The services side's own postings by product: talent_demand_visualize_digital_products_v3 {"response_data":{"companies":{"or":["<services side exact name>"]}},"filters":{"job_post_date":HIRE12},"pagination":{"limit":80,"offset":0}}; mark the product side's rows.
- Account priorities: get_account_priorities_v3 {"id":<account>,"pagination":{"limit":50,"offset":0}}, offset 50 when 50 come back (stop at two pages and say so). Keep id, title, first two sentences, business function, workloads, source, date (priorities from transcripts carry source_quarter; priorities from signals carry source_publication_date). A priority listing a firm among top_service_providers is not the priority naming that firm.
- Account hiring: talent_demand_visualize_workloads_v3 {"response_data":{"companies":{"or":["<account exact>"]}},"filters":{"job_post_date":NOW},"pagination":{"limit":80,"offset":0}} and PRIOR (print each list's smallest row: Momentum reads missing workloads against it); by product, talent_demand_visualize_digital_products_v3 with the company filter, HIRE12, limit 50.
- GCC sites: accounts_location_insights_key_locations_map_v3 {"id":<account>,"response_data":{"location_types":{"or":["GCC Locations"]}},"pagination":{"limit":10,"offset":0}}.
- Financials: get_account_financials_v3 {"id":<account>}. When IT spend growth equals revenue growth exactly, Draup models it: say so.
- Signals: get_account_signals_v3 {"id":<id>,"response_data":{"categories":{"or":[...]}},"filters":{"date_captured":{"min":"MM-DD-YYYY","max":"MM-DD-YYYY"}},"pagination":{"limit":50,"offset":0}}. Account over NEWS12 with "Deals and Partnerships","New Product Development and Product Launch","Center Setup and Expansion","Mergers and Acquisitions","Layoff", paging while 50 come back, at most three pages (print the date the last page reached). Seller and partner over NEWS with "Deals and Partnerships","New Product Development and Product Launch","Mergers and Acquisitions", paging while 50 come back, at most three pages each (print the date the last page reached). Scan title and highlight for the other firm's names (all forms: former names, acquired brands, product brands such as "Corvane Flow" or "Tessaline Data Cloud") and for programme words; also run the seller's signals with "accounts":{"or":["<partner exact>"]} over NEWS (stories tagging both) and each firm's with "accounts":{"or":["<account exact>"]}. Before the pages, run get_account_signals_v3 {"id":<seller>,"search_key":"<partner short name>","pagination":{"limit":20,"offset":0}} with no date or category filter, and the reverse on the partner (one call per name form): this is the only call that finds an alliance story older than NEWS or filed under another category ("Center Setup and Expansion"), and it sets level 1 when nothing newer exists. For a firm with more than 150 stories in NEWS, use these search_key calls instead of pages two and three, because three pages of a large vendor can cover only part of the 24 months. Keep date (first 10 characters), title, source name and the first 600 characters of the highlight; never keep links; drop duplicate titles. A story that the product side is selling or spinning off a product feeds the cap.
- Executive movement: get_account_executive_movement on the account (it has no date filter and returns about ten rows per type): keep joins, exits and moves dated in the last 12 months; drop rows that are not at the account.
- People at the three firms: accounts_executives_key_executives_v3 {"id":"<id>","pagination":{"limit":25,"offset":0}} gives the top-ranked executives with level and function. It has no search_key (a top-level one fails validation; one inside filters or pagination is silently ignored and returns the same list). It does filter on filters.business_functions and filters.workloads (plain lists of Draup names), but a location or function value that matches nothing returns total_count 0 with no error: read 0 as a missed filter, not as nobody, and fall back to title searches. Its top list can be misleading: field CTOs filed as C-Officer, and chiefs of acquired firms or subsidiaries (check raw_account_name). It and the title search return no EU-based profiles at some accounts: say so in a gap. For titles, use recruitment_get_executives {"response_data":{"companies":{"or":["<exact name>"]},"job_titles":{"or":["<term>"]}},"pagination":{"limit":10,"offset":0}}, adding "level_in_orgs" for broad terms; it returns no level, function or core skills, so take the level from the title by the role rule and compute years from experience start dates to RUN DATE. Its company match is loose ("Ashcombe Insurance Group" can also match an unrelated insurer in another country): check each profile's current company and drop the rest. Ids can come back as strings: compare them as strings. Seller and partner searches: alliance, partner, channel, the account's vertical and region, the account's name, the other firm's name, account or client partner. Some titles that contain "Partner" are HR roles: drop them.
- accounts_customers_summary_v3 is not a product reach measure: do not use it for the sides test.
- Some Draup text carries gendered pronouns: write about people by name or as they, them, their.

=== THE STORY AND THE TABS ===
Masthead: "Joint account plan", the seller and the partner at the account, the headline, the read, six KPI tiles, the triangle graphic. 1 Overview "The plan on a page". 2 Joint footprint "Where we stand together". 3 Joint plays "What to sell together". 4 People "Who to reach on each side". 5 90-day plan "The 90 days". 6 The account and risks "What could get in the way". 7 Fact ledger. Then Method & gaps.

=== PHASE 0: RESOLVE ===
1. The three companies: get_account_id and get_account_details_v3 each; the services side's deal name and top workloads; the sides decision; the product side's product names at the account. One resolution line per company and filter.
2. The play map, the areas, the windows, the plan dates, the read mode. Each KNOWN PARTNERSHIP and KNOWN OWNERS line becomes a seller_input fact, as given.

=== PHASE 1: THE ACCOUNT ===
Financials; priorities; hiring now and a year earlier; hiring by product; GCC sites; the account's news; executive movement. Keep a running count of calls.

=== PHASE 2: THE JOINT FOOTPRINT ===
The engagement table; records by provider; the services side's record workloads and recent records; the product side's estate and the split-developer check; rivals; who implements the product side's technology at the account; joint proof elsewhere and in the vertical; the bench (HIRE12, NOW, PRIOR); the services side's postings by product. Build footprint.rows, one per area: seller and partner values (services side: its deal records at the account carrying any of the area's workloads, each record once, shown as "N records"; product side: its best CURRENT index there as points, High 3, Medium 2, Low 1, shown as "<product> High"; 0 with "none" or "no index here"), the rival and its label, hire_now and hire_prior (each the sum of the area's workloads found in that list, or null when none of them is in that list), and the label: Joint when both values are above zero, Seller only, Partner only, or Open.

=== PHASE 3: THE ALLIANCE AND THE PEOPLE ===
The seller's and the partner's news scans, the both-tag call and the account-tag calls; set the alliance level. Then the people at the three firms; client roles; sponsor slots; hooks.

=== PHASE 4: PLAYS, PLAN AND RISKS ===
1. Plays: three to five, each built around one or two areas and the priorities that touch them: id q1..., rank by score, title in plain words, areas, scores and score_notes, score, call, cap, target (what the client gets, with markers), seller_role and partner_role (what each side brings, with markers), why (why now, with markers), first_step (one concrete action with a named person or slot), execs (client people ids), priorities (the titles of the priorities it answers). Score with code by the printed rules; record footing_split; set calls and caps.
2. Pairings, the 90-day plan and the risks, by the rules above.
3. The headline: "[Lead with play X / No play is ready to lead yet] [with a marker], [why the two firms fit there, with markers], [the first thing to settle: the partner terms, a capped play, a rival]." The read: two sentences on the shape of the account (who holds it, where the two firms meet, what the first month does), with markers.
4. KPIs (six): ["[Services side short] at [Account short]", "#[rank]", "[engagements] engagements, [relationship type]"]; ["[Product side short] estate" or "[Product side short] at [Account short]", "[n High]" or the best index, product names or "in use since [year]"]; ["Joint areas", "[n] of [m]", the joint areas named]; ["Plays", "[n] Lead", the rest]; ["Alliance", short label, note]; one hiring change ("+160%", the workloads and the window).
5. Context blocks for the account tab: stats (ownership and year, providers at the account, the services side's rank, one more), priorities the plays answer (six to eight: fit Direct, Adjacent or Context), where the account is hiring (pairbars, NOW against PRIOR, the play workloads first), news that bears on the plan (cards: kicker the month and category, title, line). Footprint blocks: the product side's estate (table: product, sub-category, index, first evidence, last evidence), the services side by workload at the account (bars) or who implements the product side's technology there (bars), the joint proof elsewhere (bars), and the product side's postings now against a year earlier for the services side and the leaders (pairbars).

=== PHASE 5: LEDGER AND CHECK ===
Write every fact the page uses as a ledger row: id, statement (start with the company: "Northwind Digital: active engagements at Ashcombe Insurance Group"), value, tool, record (the call and filter), asof, status, note. One row per figure, name or date in prose, per alliance level, per mapping and selection you made, per input line.
Claim check: every {{id| marker resolves to a ledger row.
Leftover-digit scan with code: strip every {{id|...}} marker and [[fill-in]] from each prose field (meta headline, read and alliance line; overview scope and read; every tab's scope, note and read; every play's target, seller_role, partner_role, why, first_step, cap and score notes; every person's hooks and note; every pairing note; every milestone's title and measure; every risk's sign and mitigation; context block lines; takeaways), list every digit left, then fix each hit or confirm it is exempt. Exempt: month-year dates ("since Jun 2025", "Dec 2026"), quarters ("Q3"), "top three", points written "N/10", "90 days" and "90-day", quoted product names that hold digits, KPI tiles, titles, labels, table cells, chips and fill-ins. Write milestone references and rule constants in words in prose ("an early milestone", "the last year and a half"); a year on its own becomes "for about two years" or goes inside a marker.
Rules check (with code): every score equals the sum of its four factors, each inside its range; footing_split sums to footing; every call follows the call rules and the cap (a 7+ play with a zero in footing_split carries a cap; footing 0 on both sides is Park); every footprint label follows its two values; every client role follows the role rule; every Lead play has a first step, a pairing and a milestone; every milestone sits in days 1 to 90 with from <= to and its phase from day_from; every depends id exists and starts earlier; every owner_pid, client_pid, pairing and execs id exists in people; no person holds two slots; every alliance level of 1 or 2 rests on a story or an input line on the ledger; Align holds the sponsor sign-off and the registration and commercial model gate; when the alliance level is under 2 the terms check is the first gate; no gate falls in a holiday period the plan names.
Language check: no em or en dashes; no he, she, him, her, his or hers anywhere in the data (Draup text you quote included: reword it); no links or "www." anywhere in the data, the calls included.
Structure check: the page's main script tag is closed.
Fix before rendering.

=== DATA RULES AND GAPS ===
- Every number equals what Draup returned, what the team gave, or what you computed from Draup records by a printed rule. Money in the currency Draup gives, as $34.1bn with the year; changes as percentages with both counts in the fact ("63 vs 15").
- KNOWN PARTNERSHIP and KNOWN OWNERS lines are shown as the team gave them and never checked against Draup; where Draup disagrees, show both and add a gap.
- Never fill a gap with a guess: null, "" or [] plus a line in meta.gaps {tab, text}, tab one of overview, footprint, plays, people, plan, account, ledger, method. Always include gaps for: the read mode; the play map and areas; exclusions dropped; split developer names; deal-record lag (newest month seen) and whether the services side's records name the product side; play workloads missing from the hiring lists and each list's smallest row; signals pages capped and the date reached (account news included); the sides decision when it fell back to "more evidence"; the bench rank when the services side is outside the top 60; client executives taken from subsidiaries because Draup held none at headquarters; alliances Draup news does not show; people searches that returned nothing or other companies; sponsor slots left to fill; account fields Draup does not hold; anything skipped for budget.
- Markers render in prose fields only. Never in titles, labels, KPI tiles, chips, table cells, rule text, resolution lines, gaps or calls.
- Name companies as Draup lists them in name (shorten "Inc.", "plc", "Ltd" in short); give each a short form for prose. No hype.
- Call budget: about 55 to 80 calls in a full read (about 6 to resolve, 8 to 10 account reads, 10 to 12 footprint calls, 6 to 7 bench and postings calls, 8 to 12 signal calls, 15 to 25 people calls). Near the budget, skip in this order: the vertical joint-proof call, the PRIOR bench, people searches beyond four per company, the third signal page. Name what you skipped in a method gap.
- Record every Draup call in meta.calls as {n, tool, params (short), result (short)}.
- Never store or show emails, phones, social links or the demographic fields (gender, ethnicity, age) some profiles carry.

=== DATA BLOCK ===
One JSON object.
{
 "meta": {"page_title" ("[Seller short] and [Partner short] at [Account short] joint plan"), "sample": false (always false in a real run: the masthead then reads "Internal only · nothing sent"), "seller", "seller_short", "seller_id", "seller_key" (exact Draup name), "seller_deal_key" (the deal provider name when the seller is the services side, else null), "seller_type": "services|product", "seller_type_given": bool, "seller_type_reason", "partner": {"name","short","id","key","kind" (e.g. "Technology vendor", "GSI"),"deal_key" (when the partner is the services side, else null),"keyword" (the product side's technology keyword),"side": "services|product"}, "account": {"name","short","id","key","vertical","hq","workforce" (or "not in Draup"),"revenue" (with currency and year, or "not in Draup")}, "focus" (as given), "play_map": [lines], "built" (RUN DATE), "start", "end", "headline", "read", "kpis": [["label","value","note"]] (six), "triangle": {"sa","pa","sp"}, "alliance": {"level","label","line"}, "play_rules": [["Need","0 to 3",rule],["Footing","0 to 3",rule],["Momentum","0 to 2",rule],["Access","0 to 2",rule]], "call_rules": {"Lead","Build","Park","Cap"}, "role_rules": [[level, role]], "windows": {label: dates}, "resolution": [lines], "rules": {"outside","records","index","people","plan","scores","datause" ("Internal only: written for the seller's alliance and account team to take into a joint planning session. Nothing is sent to the client; share with the partner only what the alliance agreement allows.")}, "exclusions": [kinds or names dropped], "gaps": [{"tab","text"}], "calls": [{"n","tool","params","result"}]},
 "overview": {"question" ("What do [Seller short] and [Partner short] sell together at [Account short] in the next 90 days, to whom, and who owns each step?"), "scope" (with markers), "read": [two or three lines]},
 "footprint": {"question","scope","seller_head" (what the seller's bar counts, e.g. "Northwind records at Brantmoor"),"partner_head","hire_head","now_lab" (e.g. "Sep to Nov 2026"),"prior_lab","rows": [{"area","seller","seller_lab","partner","partner_lab","rival","rival_lab","hire_now","hire_prior","label"}],"blocks": [blocks],"note","read": []},
 "plays": {"question" ("Which plays do we run together first?"),"scope","read": [],"items": [{"id","rank","title","areas": [],"scores": {"need","footing","momentum","access"},"footing_split": [product points, services points],"score","call","cap","target","seller_role","partner_role","why","first_step","execs": [ids],"priorities": [titles],"score_notes": {"need","footing","momentum","access"}}]},
 "people": {"question","scope","read": [],"ours": [person],"partner": [person],"client": [person],"pairings": [{"client","ours","partner","play","note"}]},
   person: {"id" (ours "o_...", partner "p_...", client "c_..."),"side": "ours|partner|client","name" (or "[[named owner]]"),"title","func","level","role" (a sponsor slot for ours and partner; the buying role for client),"years" (e.g. "2 years in role, 9 at the company", or "under a year in role"),"plays": [ids],"hooks": [prose],"fill": bool,"note","draup_id" (or null)}
 "plan": {"question" ("What happens in the 90 days, and who owns each step?"),"scope","read": [],"start","phases": [{"name","from","to","goal"}],"milestones": [{"id","day_from","day_to","phase","title","owner","owner_role","owner_pid","play","client_pid","measure","depends": [],"gate"}]},
 "account": {"question","scope","blocks": [blocks],"risks": [{"risk","sign","severity": "High|Medium|Low","mitigation","owner": "Seller|Partner|Joint"}],"read": []},
   blocks, each {"type","title","sub", ...}, "span": 1 for a half-width block: "stats" {"items": [["value","label","note with markers"]]} (four); "priorities" {"items": [{"fit": "Direct|Adjacent|Context","category","title","line"}]}; "pairbars" {"a_label","b_label","rows": [{"name","a","b","delta" ("+13%")}]}; "table" {"headers","rows": [[]]}; "bars" {"unit","rows": [{"name","v","lab","me" (true for the services side's own row)}]}; "cards" {"items": [{"kicker","title","line"}]}.
 "takeaways": {"overview": [],"footprint": [],"plays": [],"people": [],"plan": [],"account": []} (one or two short lines each; counts in words, any other figure with a marker),
 "facts": [{"id","statement","value","tool","record","asof","status": "draup|inferred_link|seller_input","note"}]
}

=== RENDERING ===
If the chat includes the Draup joint account plan renderer file (joint-plan-renderer.html): replace __TITLE__ with meta.page_title (HTML-escaped: & becomes &amp;) and __DATA__ with the JSON (escape every "</" as "<\/"), and publish that file unchanged otherwise. The renderer draws every tab from the data (the triangle, the play board and 90-day strip, the butterfly footprint, the play scatter and cards, the three-lane sponsor map, the Gantt, the risk table, Copy joint plan brief, the ledger with its claim check) and turns the markers into highlights. Then skip the page spec below.
Otherwise write the page yourself: put the JSON in <script id="data" type="application/json"> and draw every panel from it with plain JavaScript (no external chart or UI libraries), so the words and numbers on the page are exactly those in the data. Close every script tag. Turn {{id|words}} into <mark> elements with a tooltip (statement, value, tool, record, as of) that jump to the ledger row on double-click (seller_input facts in a dotted underline instead of the highlight), [[x]] into a grey mono chip "[x]", and **x** into bold.

=== PAGE SPEC ===
Title meta.page_title. Max content width 1200px; works from 360px; light and dark mode.
A. MASTHEAD (dark band): slug line in mono caps "Joint account plan · [Seller short] + [Partner short] · [Account short]" with chips for the seller's side ("Services seller" or "Product seller"), the partner's kind and "Internal only · nothing sent"; "[Seller short] and [Partner short] at [Account name]" very large; a line "Built [date] · 90 days from [start] to [end] · Focus: [focus] · [vertical] · [HQ]"; the headline in italic serif; the read; six KPI tiles; behind the right of the title a decorative canvas triangle (aria-hidden): the seller, the partner and the account as labelled nodes, edges whose width and opacity follow meta.triangle, small pulses running along the two edges toward the account, drawn still under reduced motion and stopped after 60 seconds; under the KPI tiles a legend naming the owner colours (Seller, Partner, Joint).
B. STORY RAIL: one step per tab ("The plan on a page", "Where we stand together", "What to sell together", "Who to reach on each side", "The 90 days", "What could get in the way"); clicking opens the tab; scrolls sideways on phones.
C. TAB BAR: sticky, real tabs (role="tablist", one panel visible at a time, arrow keys move between tabs, each deep-linkable by #id). Each panel opens with "Step N", the question, one line of scope and the tab's takeaways; blocks sit in a two-column grid stacking under 900px; "Our reading" lines follow; gaps tagged to the tab show in a "Draup data gaps on this tab" callout.
D. TAB CONTENT
1 Overview: the play board (columns Lead, Build, Park; each play a button with its title and score that opens its card); a compact 90-day strip (the three phases as bands with each milestone as a tick coloured by owner, gates as diamonds, today's day 1 marked); the sponsor pairing table (slot, our person, partner person, with fill-ins as chips); the overview read; Copy joint plan brief (plain text, internal: title line, focus and dates, the headline, each play with its call and first step, the sponsors on each side, the milestones by phase with owners, the gaps that change a call, ending with a line that it is internal and nothing was sent; markers stripped, fill-ins kept as [x]).
2 Joint footprint: the butterfly chart (SVG: one row per area; the seller's bar to the left of a centre column and the partner's to the right, each scaled to its own maximum and labelled with its lab; the centre holds the area and its label pill; a far-right mini pair of bars for hire_now against hire_prior; the rival under the area in small mono; a legend; tooltips); the note; the footprint blocks.
3 Joint plays: the scatter (SVG: x footing 0 to 3, y need 0 to 3, bubble size momentum plus access, colour by call, labels, jitter for ties, a shaded Lead corner); then one card per play (rank, title, call pill, a score bar split into the four factors with a tooltip of score notes, the cap line in a tinted strip when set, target, what each side brings, why now, the first step in a tinted box, the client executives as buttons that open their person cards, the milestones it drives, the priorities it answers); the play rule and call rule tables under the cards.
4 People: the three-lane sponsor map (SVG: lanes "Our side", "Client", "Partner side"; client executives in the middle sorted by buying role, our and the partner's people either side; one line per pairing coloured by play; fill-ins drawn dashed; clicking a node opens its card); person cards per lane (name, title, slot or buying role pill, years, plays, hooks, the note); the role rule table.
5 90-day plan: the Gantt (SVG: one row per milestone; bars coloured by owner; phase bands with names; date ticks every two weeks from meta.start; gate diamonds; short dependency ticks from each depends bar end to the dependent bar start; tooltips with owner, measure and dates); an owner filter (All, Seller, Partner, Joint) that dims the other rows; the milestone table (id, days and dates, phase, milestone, owner and owner role, play, client executive, measure, depends, gate).
6 The account and risks: the context blocks in order; the risk table (risk, sign in Draup, severity pill, mitigation, owner).
7 Fact ledger: tiles (facts by status, highlights on the page, Pass or Fail claim check, fill-ins listed); a status filter; the table, each row an anchor the highlights jump to.
ref Method & gaps: the three companies with ids, Draup names and deal names; the sides decision; the focus, play map and areas; the windows and plan dates; the play, call and role tables; the rules list; exclusions; resolution lines; gaps by tab; every call; a sources line ("Draup for Sales connector, [n] calls; no web pages opened; nothing sent").
Charts: inline SVG or canvas only; a legend whenever colours carry meaning; tooltips on every dot, bar and node; aria-labels; tabular numbers. Use class names that cannot collide with the layout's own.

=== DESIGN SYSTEM (use exactly) ===
Fonts: Archivo (display and body), IBM Plex Mono (eyebrows, chips, labels, dates, sources), Newsreader italic (headline), with system fallbacks.
Light tokens: --bg #ecf0f3; --surface #fbfcfd; --surface-2 #e1e7ec; --ink #10171e; --ink-2 #364552; --muted #5b6a77; --rule #cfd8df; --grid #dde4ea; --accent #1f5f9e; --accent-soft #dbe7f2; --part #22766c; --heat #a4560f; --good #2f7d4f; --good-soft #dcefe3; --band #10233a; --band-ink #e8f0f7; --band-muted #9fb3c6; --band-line #2c4663.
Dark tokens (prefers-color-scheme: dark unless data-theme="light", and [data-theme="dark"]): --bg #0d1217; --surface #141b22; --surface-2 #1b242d; --ink #e5ecf2; --ink-2 #b6c3cf; --muted #8d9cab; --rule #29353f; --grid #212b35; --accent #5d9ad6; --accent-soft #17293a; --part #5cc0b2; --heat #e39b4c; --good #6cc08f; --good-soft #16301f; --band #0a1621; --band-ink #e5ecf2; --band-muted #8ea3b6; --band-line #1f3349.
Owners: Seller --accent, Partner --part, Joint --good. Calls: Lead --good; Build orange (light #d9601f, dark #ee8a52); Park --muted. Severity: High red (light #c23b3b, dark #ec6f6f), Medium --heat, Low --muted. Footprint labels: Joint --good, Seller only --accent, Partner only --part, Open --muted. Factor colours in score bars: Need --accent, Footing --part, Momentum orange (light #d9601f, dark #ee8a52), Access blue (light #2f6fd6, dark #6fa1f0).
Fact highlight: background linear-gradient(transparent 58%, a soft amber 58%), 1.5px bottom border in amber, cursor help; seller_input facts a dotted --part underline.
Type: title clamp(1.9rem, 4.6vw, 3.4rem), weight 800, font-stretch 72%. Tab questions 1.75rem, weight 750. KPI values 1.9rem, weight 800, tabular numbers. Eyebrows and chips: mono, 0.58 to 0.72rem, uppercase, letter-spacing 0.05 to 0.09em. Body 0.95rem, line-height 1.55, prose max 70 characters wide. Pills: mono caps with a coloured dot, rounded; cards 6 to 8px radius with 1px rules and a 4px left border in the call or owner colour; tables with mono uppercase headers on --surface-2 and horizontal scroll on small screens; respect prefers-reduced-motion.

=== FINAL CHECK BEFORE YOU PUBLISH ===
- The three companies, the sides, the play map, the areas, the windows, the plan dates and the read mode are resolved and shown on Method, with the exact Draup names that returned data.
- Every play score recomputes from its factors, every factor follows the printed rule, every call follows the call table and the cap; every footprint label and client role follows its rule.
- The alliance level rests on a NEWS story or an input line on the ledger; every unknown tier is a fill-in; every empty sponsor slot is [[named owner]] with a note, and every Draup candidate's note says to confirm.
- Every Lead play has a first step, a pairing and a milestone; the plan has eight to twelve milestones inside days 1 to 90 with gates and dependencies that start earlier, is built for this case, keeps gates out of holiday periods, and plan.scope states the success measure.
- Every {{id| marker resolves; the leftover-digit scan finds nothing outside the exemptions; the claim, rules, language and structure checks pass.
- No em or en dashes, no he, she, him, her, his or hers, no links, nothing invented, and the page says internal only.
````

### Chat version

```text
Act as my alliance manager. Use Draup for Sales for every fact. No outside knowledge unless I ask, labelled.

INPUTS (edit these)
- Company: [Website, e.g. humongousinsurance.com]
- Partner: [Services firm as Draup spells it, e.g. Tailspin Partners]
- Our technology: [Our product or its maker as Draup names it, e.g. Tessaline Data Cloud]
- Competitor (optional): [Rival maker, e.g. Databricks]
- Business function: [Where the buyers sit, e.g. IT]
- What I sell: [One line, e.g. data quality and observability software; skip if saved in setup]

STEPS
1. Find the company by its website and confirm it's the parent, not a subsidiary. No result: try its name once and show the match score. Use Draup's exact name from then on.
2. Pull the account's top 10 providers, once limited to [Business function] and once for the whole account; note [Partner]'s rank and engagements in each.
3. Pull [Partner]'s engagement detail at the account (workloads, tier, locations) and its engagements per workload. Pick up to 3 joint workloads closest to [What I sell], skipping catch-alls.
4. Pull priorities in the joint workloads, newest first; keep the 5 most relevant (source, quarter, whether [Partner] or our tools are linked).
5. Check the whole tech stack for products made by [Our technology] and [Competitor], whatever area they're filed under: usage strength and last seen. Count only High or Medium usage. Rate [Competitor]: Red for High usage in my workloads; Amber for Medium there or newly detected in 12 months; otherwise Green, still listed.
6. Pull 10 leaders in [Business function]; keep up to 4, group-level first, with each one's unit.
7. Timing: up to 2 reasons to act from the last 90 days of news.

OUTPUT
- Bottom line: 2 sentences — the joint play and why it beats either firm alone.
- Recommended next step: one person from step 6 (name and title), who opens (us or [Partner]), and why now (a step-7 item). If none turned up, say so.
- "Joint workloads": Workload | [Partner] engagements | Linked priorities | [Our technology] status | [Competitor] rating.
- "90-day plan": Days | Action | Our owner | [Partner] owner | Done when, for days 1–30 (access), 31–60 (discovery, proof), 61–90 (joint proposal).
- Gaps: what Draup didn't have — worth asking the partner.
- Detail: partner position (rank and engagements in function and total, tier, locations); priorities to pitch together (Priority | Quarter | [Partner] linked? | Likely owner); people (Name | Full title | Unit | Who opens).

RULES
- Under 3 [Partner] engagements in the joint workloads (editable)? Call the plan partner-light and name the best-placed provider.
- A strategic-tier partner protects its scope: position [What I sell] as speeding its delivery.
- [Competitor] Red? Plan a bake-off or coexist position; say which.
- Priority links to tools or providers are by workload: say "linked".

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Date every fact. If Draup has no data, write "Not in Draup"; never fill gaps from memory. If a name returns nothing, retry once with Draup's spelling and say which worked.
- Quarter and year labels follow the company's fiscal calendar and can run ahead of the calendar year; say so when they do.
- Engagements are "active engagements (Draup-derived)", not contracts; never quote outsourced headcount.
- News: the company must be the actor; drop stock chatter, politics, charity, awards, passing mentions, look-alikes, sister companies and re-dated stories; keep anything bearing on What I sell. Conflicting sources: say so; single-source figures are unverified.
- People: full profile titles that fit the function; flag subsidiary or branch staff and mark C-level profiles that don't fit the parent (tenure, past employers) "verify", out of copy. No economic buyer? Check the next page of 10 for Chief, EVP, CIO or "Head of". Data lags about 3 months; professional information only. Never show or use the demographic fields (gender, ethnicity, age), emails, phones or social links some profiles carry. End any list of people with one line: profiles found in the function, pages read, and how many were dropped and why.
- If an account sells technology or services, drop priorities, news and hiring about what it sells; never pitch it its own category.
- Phone-first: bottom line and next step first; up front at most 2 tables (5 columns, 10 rows), the rest under "Detail"; about 480 words including tables, then offer more.
```

### Quick version

```text
Bottom line and next step (named leader, dated why-now) first. Joint plan for [Company] with [Partner]: [Partner]'s engagements at [Company] in the workloads closest to [Our technology] vs its total there, joint workloads and priorities, our products and rivals' in the stack, and a 90-day plan with an owner on each side.
```

### Follow-ups

- Turn the plan into a one-slide summary for the joint kickoff call.
- Draft the email from me to [Partner]'s client lead proposing the kickoff, under 120 words.
- Show the next 10 leaders in [Business function], with full titles.

### Tips

- If your Draup and alliance agreements allow it, send the partner the joint-workloads table before the kickoff; it shows you've done homework on their account, not just yours.
- A partner that is big at the account can still be light in your function. The plan checks both counts and says when the partner is light.

## Which SIs to recruit in an industry

- **id:** `partners-recruit-si-shortlist`
- **What you get:** A ranked shortlist of systems integrators that deliver your workload in one industry and already work with your technology, with anchor customers, delivery hubs, the one to recruit first and who to call there.
- **Use it when:** You're building or refreshing a partner programme for an industry and need to know which SIs actually have the practice. Use "Compare candidate partners head to head" instead when you already have 2–3 names.
- **Team and stage:** Alliances › Partner discovery
- **Format:** Chat answer (any AI)
- **Best for:** Partnerships & Alliances, Sales Leader & RevOps, Marketing & ABM
- **Time:** 4–6 min
- **Inputs:** Vertical (e.g. Insurance); Workload (e.g. Data Engineering); Technology (e.g. Snowflake); Territory (optional) (e.g. United States of America); Our current partners (optional) (e.g. Tailspin Partners); What I sell (e.g. data observability software for insurers)

### Detailed prompt

```text
Act as my partner-programme strategist recruiting systems integrators (SIs). Use Draup for Sales for every fact. No outside knowledge unless I ask, labelled.

INPUTS (edit these)
- Vertical: [Draup industry, e.g. Insurance]
- Workload: [The type of work my product serves, e.g. Data Engineering; a business function is fine, I'll map it]
- Technology: [Our platform or a rival's, as Draup names it, e.g. Snowflake]
- Territory (optional): [Customer HQ country in full, e.g. United States of America; default: my territory from setup; say "worldwide" for all]
- Our current partners (optional): [e.g. Tailspin Partners]
- What I sell: [One line, e.g. data observability software for insurers; skip if saved in setup]

STEPS
1. Use Draup's exact names; map a business function to its 1–2 main workloads. Say which you used.
2. Rank providers by [Workload] engagements for customers in [Vertical] (HQ in [Territory]); keep the top 15, removing and listing agencies, staffing firms and captives.
3. Rank providers again for the same industry and territory by engagements that mention [Technology], top 15. Then count all industry engagements mentioning [Technology], for each provider's share.
4. Pick 3 candidates high in both lists, current partners first. Pull each one's top 5 customers for [Technology] work in the industry.
5. For the same 3, pull delivery locations for [Workload] in the industry. Keep the top 5 metros, grouped onshore (customers' country), nearshore or offshore; onshore share = onshore engagements ÷ all 5.
6. People and timing: page through the recruit-first SI's Sales & Marketing executives (10 a page, up to 3; no vertical filter, as services firms are tagged IT Services) and keep 3 whose titles name [Vertical], a sector, alliances, partnerships or [Technology]; if none, say so and give the closest title. Then pull its most important news item from the last 90 days (client wins, acquisitions, alliances; rankings and awards aren't a why-now).

OUTPUT
- Bottom line: 2 sentences — the SI to recruit first and why.
- Recommended next step: a person from step 6 (name and title), what to do, and the dated why-now; if none, say so.
- "Shortlist" (top 10): Rank | Provider (current partners marked) | [Workload] engagements | [Technology]-related engagements (share of industry total) | Verdict.
- Verdict: Recruit first (top 10 in both lists and 3+ [Technology]-related engagements), Practice partner (strong in the workload, little [Technology]), Technology specialist (strong in [Technology], thin in the workload) or Watch.
- "Top 3 profiles": Provider | Top customers for [Technology] | Single-account depth? | Top delivery hubs | Onshore share.
- Gaps: what Draup didn't have — ask in the first partner call.
- Detail: "Shared customers" (customers that appear for 2+ of the top 3) and "Removed" (Provider | Reason).

RULES
- Flag "single-account depth" when one customer holds over half a provider's [Technology]-related engagements; never "Recruit first" on that alone.
- Say "[Technology]-related", never "certified".
- Under 20 [Technology] engagements (editable)? Retry with the vendor's name, then drop the country; say which worked.
- Mark delivery metros that don't fit the provider "check location".

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Date every fact. If Draup has no data, write "Not in Draup"; never fill gaps from memory. If a name returns nothing, retry once with Draup's spelling and say which worked.
- Engagements are "active engagements (Draup-derived)", not contracts; never quote outsourced headcount.
- Rank providers by engagements yourself.
- News: the company must be the actor; drop stock chatter, politics, charity, awards, passing mentions, look-alikes, sister companies and re-dated stories; keep anything bearing on What I sell. Conflicting sources: say so; single-source figures are unverified.
- People: full profile titles that fit the function; flag subsidiary or branch staff and mark C-level profiles that don't fit the parent (tenure, past employers) "verify", out of copy. No economic buyer? Check the next page of 10 for Chief, EVP, CIO or "Head of". Data lags about 3 months; professional information only. Never show or use the demographic fields (gender, ethnicity, age), emails, phones or social links some profiles carry. End any list of people with one line: profiles found in the function, pages read, and how many were dropped and why.
- Phone-first: bottom line and next step first; up front at most 2 tables (5 columns, 10 rows), the rest under "Detail"; about 450 words including tables, then offer more.
```

### Quick version

```text
Bottom line and next step (named SI leader, dated why-now) first. Which providers lead [Workload] in [Vertical] in [Territory], and which have [Technology]-related work? Top 10; Recruit first needs both lists and 3+ [Technology] engagements.
```

### Follow-ups

- Draft a recruitment email to the person in the next step, citing two facts from the shortlist.
- Run the same shortlist for [second Technology] so I can see who works with both.
- For [Provider], which of its [Vertical] customers don't run [Technology] yet? That's our joint pipeline.

### Tips

- Rank on the technology list as well as the workload list: a firm that is huge in the workload but rarely touches your technology needs heavy enablement.
- Mid-size specialists often show up high in the technology list. They can be easier to win as partners than the largest firms.
- SI executives are tagged IT Services, not by industry, so the answer finds industry and alliance leaders by their titles; if none show up, ask the SI for its industry lead.

## Attach targets on a partner platform

- **id:** `partners-platform-attach`
- **What you get:** A sized, ranked list of companies in your industry and country that run a platform you integrate with and show no sign of your rival add-on, with the platform confirmed, a dated why-now and a named owner for the top 3.
- **Use it when:** You sell an add-on or integration for a platform (SAP, Salesforce, ServiceNow, Snowflake) and want a co-marketing or marketplace list to work with the platform vendor's field team.
- **Team and stage:** Alliances › Co-sell targeting
- **Format:** Chat answer (any AI)
- **Best for:** Partnerships & Alliances, Marketing & ABM, SDR / BDR, Account Executive
- **Time:** 4–6 min
- **Inputs:** Platform (e.g. SAP S/4HANA); Competitor (e.g. Celonis); Vertical (e.g. Automotive); Country (e.g. Germany); What I sell (e.g. process-mining add-on for SAP)

### Detailed prompt

```text
Act as my platform-alliances and marketplace analyst. Use Draup for Sales for every fact. No outside knowledge unless I ask, labelled.

INPUTS (edit these)
- Platform: [Product we integrate with, as Draup names it, e.g. SAP S/4HANA]
- Competitor: [Maker of the rival add-on whose products must be absent, e.g. Celonis]
- Vertical: [Draup industry, e.g. Automotive]
- Country: [HQ country in full, e.g. Germany; default: my territory from setup]
- What I sell: [One line, e.g. process-mining add-on for SAP; skip if saved in setup]

STEPS
1. Turn the inputs into Draup's exact names; say which you used.
2. Size the list: companies with primary industry [Vertical], HQ in [Country], [Platform] in their tech stack and no product made by [Competitor] anywhere in the stack. Band the total: request single rows at positions 10, 50, 100 and 250; the last that returns a company sets the band.
3. Band again without the [Competitor] condition, labelled, to show what share of [Platform] users show no rival.
4. Pull the top 10 with full detail, by revenue: workforce, revenue, Opportunity Index, parent, main providers.
5. Flag: Subsidiary (name the parent; the add-on may be bought centrally), Misfiled, Possibly inactive.
6. For the top 3 unflagged, confirm the platform: pull the platform maker's products in the platform's exact category only (e.g. "Enterprise Resource Planning Software (ERP)" for S/4HANA), with usage strength and last seen. A maker-only pull can cut the platform off.
7. People and timing: for the same 3, pull the top leader in the function closest to [What I sell] (full profile title) and the most important news item from the last 90 days where the company is the actor.

OUTPUT
- Bottom line: 2 sentences — list size and the account to take to the platform vendor first.
- Recommended next step: a person from step 7 (name and title), what to do (often with the platform vendor's partner manager), and the dated why-now; if none, say so.
- Header line: "[Band] run [Platform] with no [Competitor] products; [band] run [Platform] in total."
- "Attach list" (top 10): Rank | Company | Revenue (USD M, FY) | Parent | Flag.
- "Top 3 confirmed": Company | [Platform] strength and last seen | Why now (dated) | Likely owner (name, title) | Opener angle.
- Gaps: what Draup didn't have — worth asking the platform vendor.
- Detail: workforce and Opportunity Index per row; "Likely missing big names" (up to 3, labelled "probably runs [Competitor]; not checked").

RULES
- "No [Competitor] products" means Draup sees no public evidence of them; say "no sign of", never "doesn't use".
- If [Platform] isn't confirmed or was last seen over 12 months ago (editable default), drop the company from the top 3 and say why.
- Shareholding notices and recalls are not a why-now.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Date every fact. If Draup has no data, write "Not in Draup"; never fill gaps from memory. If a name returns nothing, retry once with Draup's spelling and say which worked.
- Trust usage strength and last-seen date, not confidence or first-seen; ignore "Generic" rows; a rival counts only at High or Medium usage.
- News: the company must be the actor; drop stock chatter, politics, charity, awards, passing mentions, look-alikes, sister companies and re-dated stories; keep anything bearing on What I sell. Conflicting sources: say so; single-source figures are unverified.
- People: full profile titles that fit the function; flag subsidiary or branch staff and mark C-level profiles that don't fit the parent (tenure, past employers) "verify", out of copy. No economic buyer? Check the next page of 10 for Chief, EVP, CIO or "Head of". Data lags about 3 months; professional information only. Never show or use the demographic fields (gender, ethnicity, age), emails, phones or social links some profiles carry. End any list of people with one line: profiles found in the function, pages read, and how many were dropped and why.
- Parent companies only; merge subsidiaries and alternate names of one company.
- Phone-first: bottom line and next step first; up front at most 2 tables (5 columns, 10 rows), the rest under "Detail"; about 430 words including tables, then offer more.
```

### Quick version

```text
Bottom line and next step (named owner, dated why-now) first. Which [Vertical] companies in [Country] run [Platform] with no [Competitor] products? Band the total vs all [Platform] users, show the top 10 by revenue, confirm the top 3.
```

### Follow-ups

- Show rows 11–20 the same way.
- Draft a short note to the platform vendor's partner manager proposing a joint campaign on the top 10 (check our Draup licence before sharing the list).
- For the top 3, who else owns [Platform] there? Show leaders with full titles.

### Tips

- Platform vendors respond to lists that help them sell their own platform. Lead with accounts where the platform is current and something just changed.
- If the list is mostly mid-size companies, that's often where rival add-ons haven't landed yet. Size your campaign for that segment.

## Enablement brief for a partner's sellers

- **id:** `partners-enablement-brief`
- **What you get:** A brief you hand to a partner's sales team: where your product fits their practice in your industry, which of their customers run your platform or a rival's, a joint value proposition, 5 qualification questions and 3 objection handlers.
- **Use it when:** After a partner agreement is signed, before a joint enablement session or a partner sales kickoff.
- **Team and stage:** Alliances › Joint account planning
- **Format:** Chat answer (any AI)
- **Best for:** Partnerships & Alliances, Marketing & ABM, Presales & Solutions
- **Time:** 4–6 min
- **Inputs:** Partner (e.g. Tailspin Partners); Vertical (e.g. Banking & Financial Services); Platform (e.g. Snowflake); Competitor (e.g. Databricks); What I sell (e.g. data observability for Snowflake); Proof point (optional) (e.g. cut data-incident time 40% at a mid-size retailer)

### Detailed prompt

```text
Act as my partner enablement lead. Use Draup for Sales for every fact. No outside knowledge unless I ask, labelled.

INPUTS (edit these)
- Partner: [Services firm as Draup spells it, e.g. Tailspin Partners]
- Vertical: [Draup industry, e.g. Banking & Financial Services]
- Platform: [The technology our product runs on or with, as Draup names its maker, e.g. Snowflake]
- Competitor: [Rival maker, e.g. Databricks]
- What I sell: [One line, e.g. data observability for Snowflake; skip if saved in setup]
- Proof point (optional): [e.g. cut data-incident time 40% at a mid-size retailer]

STEPS
1. Confirm Draup's spelling of each input; say which you used.
2. Pull the partner's customer summary: active customers, engagements and top customers overall.
3. Pull the partner's top 10 workloads and top 10 customers in primary industry [Vertical].
4. Pull the partner's [Vertical] customers ranked by engagements that mention [Platform] (top 10): its practice evidence.
5. List the partner's [Vertical] customers whose stack includes [Platform] products (10, by revenue), then those of them with no [Competitor] products (10).
6. A customer in step 3 or 4 that also appears in step 5 is a warm start.
7. People and timing: page through [Partner]'s Sales & Marketing executives (10 a page, up to 3; no vertical filter, as services firms are tagged IT Services) and keep 3 whose titles name [Vertical], a sector, alliances, partnerships or [Platform]; if none, say so and give the closest title. Then pull its most important news item from the last 90 days (client wins, acquisitions, alliances; rankings and awards aren't a why-now).

OUTPUT
(Written to the partner's sellers, as "you".)
- Bottom line: 2 sentences — where [What I sell] fits their [Vertical] practice and the first 3 customers to raise it with.
- Recommended next step: a person from step 7 (name and title), what I (the partner manager) do, and the dated why-now; if none, say so.
- "Where to start" (up to 10): Customer | Your engagements in [Vertical] | Your [Platform]-related engagements | Stack: [Platform] only, both, or not seen | Play.
- Play: Expand (you already do [Platform] work there), Land ([Platform] present, no [Competitor], little [Platform] work by you), Coexist (both makers present: position alongside).
- "5 qualification questions": Question | What a good answer sounds like.
- Gaps: what Draup didn't have — worth confirming with the partner.
- Detail: why this fits your practice (3 bullets on their workload numbers); joint value proposition (60 words, [Proof point] once); 3 objection handlers (Objection | Response under 40 words | Proof); how to bring us in (routing line).

RULES
- Platform presence is public evidence; confirm before quoting.
- These are outside-in facts; never imply a customer told us.
- Leave catch-all workloads out of "Why this fits".
- Under 10 [Platform]-related engagements (editable)? Call the practice early and lead with Land plays.
- Check our Draup licence before sharing Draup data outside the company.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Date every fact. If Draup has no data, write "Not in Draup"; never fill gaps from memory. If a name returns nothing, retry once with Draup's spelling and say which worked.
- Engagements are "active engagements (Draup-derived)", not contracts; never quote outsourced headcount.
- Trust usage strength and last-seen date, not confidence or first-seen; ignore "Generic" rows; a rival counts only at High or Medium usage.
- News: the company must be the actor; drop stock chatter, politics, charity, awards, passing mentions, look-alikes, sister companies and re-dated stories; keep anything bearing on What I sell. Conflicting sources: say so; single-source figures are unverified.
- People: full profile titles that fit the function; flag subsidiary or branch staff and mark C-level profiles that don't fit the parent (tenure, past employers) "verify", out of copy. No economic buyer? Check the next page of 10 for Chief, EVP, CIO or "Head of". Data lags about 3 months; professional information only. Never show or use the demographic fields (gender, ethnicity, age), emails, phones or social links some profiles carry. End any list of people with one line: profiles found in the function, pages read, and how many were dropped and why.
- Phone-first: bottom line and next step first; up front at most 2 tables (5 columns, 10 rows), the rest under "Detail"; about 500 words including tables, then offer more.
```

### Quick version

```text
Bottom line and first 3 customers first. Enablement brief for [Partner]'s sellers in [Vertical]: their workloads and customers, who runs [Platform] (with or without [Competitor]), a joint pitch, 5 qualification questions, 3 objection handlers.
```

### Follow-ups

- Turn the brief into a 5-slide outline for the enablement session.
- Write a 90-second talk track a partner seller can use on a customer call.
- Build a joint account plan for the top warm-start customer with [Partner].

### Tips

- Lead with the partner's own customers and workloads. Partner sellers skim past vendor-centric decks.
- Keep the brief to what a seller can use on the next call; save the deep data for the partner manager.

## Compare candidate partners head to head

- **id:** `partners-compare-candidates`
- **What you get:** A weighted scorecard comparing 2–3 candidate partners in one industry and country on workload depth, technology experience, customer breadth, onshore delivery and momentum, with a pick, each candidate's main risk and who to call at the pick.
- **Use it when:** You have budget or capacity for one new partner in a segment and need to choose, or justify the choice to your leadership. Use "Which SIs to recruit in an industry" instead when you don't have names yet.
- **Team and stage:** Alliances › Partner evaluation
- **Format:** Chat answer (any AI)
- **Best for:** Partnerships & Alliances, Sales Leader & RevOps
- **Time:** 4–6 min
- **Inputs:** Candidates (e.g. Tailspin Partners, Pellmore Consulting, Halvard Group); Vertical (e.g. Life Sciences); Country (optional) (e.g. United States of America); Workload (e.g. Data Engineering); Technology (e.g. Databricks); Weights (optional) (e.g. workload 30, technology 25, breadth 20, onshore 10, momentum 15); What I sell (e.g. clinical data platform)

### Detailed prompt

```text
Act as my partner-selection analyst. Use Draup for Sales for every fact. No outside knowledge unless I ask, labelled.

INPUTS (edit these)
- Candidates: [2–3 services firms as Draup spells them, e.g. Tailspin Partners, Pellmore Consulting, Halvard Group]
- Vertical: [Draup industry, e.g. Life Sciences]
- Country (optional): [Customer HQ country in full, e.g. United States of America; default: my territory]
- Workload: [e.g. Data Engineering; a business function is fine, I'll map it]
- Technology: [Our platform or a rival's, e.g. Databricks]
- Weights (optional): [Editable default: workload depth 30, technology 25, customer breadth 20, onshore delivery 10, momentum 15]
- What I sell: [One line, e.g. clinical data platform; skip if saved in setup]

STEPS
1. Confirm Draup's spelling of each candidate; list any sister brand separately, unmerged. If I gave a business function, map it to its 1–2 main workloads.
2. In one lookup, pull engagements for all candidates among customers with primary industry [Vertical] and HQ in [Country]. Repeat once for [Workload] only, and once for engagements that mention [Technology].
3. For each candidate, pull its top 5 customers in the segment; compute its top-2 customers' share of its segment engagements.
4. For each candidate, pull delivery locations for the segment; compute the share delivered in [Country] (onshore).
5. For each candidate, pull headcount growth over Draup's latest 12-month workforce window.
6. Score each criterion 0–100 relative to the best candidate (best = 100, others = value ÷ best × 100). For customer breadth, use 100 minus the top-2 share before scaling. Apply the weights and total.
7. People and timing: page through the pick's Sales & Marketing executives (10 a page, up to 3; no vertical filter, as services firms are tagged IT Services) and keep 3 whose titles name [Vertical], a sector, alliances, partnerships or [Technology]; if none, say so and give the closest title. Then pull its most important news item from the last 90 days (client wins, acquisitions, alliances; rankings and awards aren't a why-now).

OUTPUT
- Bottom line: 2 sentences — the pick and what it means for [What I sell].
- Recommended next step: a person from step 7 (name and title), what to do, and the dated why-now; if none, say so.
- "Scorecard": Criterion | Weight | one column per candidate, raw value (score) | Total row. Criteria: Workload depth ([Workload] engagements in segment), Technology ([Technology]-related engagements), Customer breadth (top-2 share), Onshore delivery (% in [Country]), Momentum (headcount growth %).
- "Pick": one candidate, 3 reasons tied to numbers.
- "Risk per candidate": one line each (e.g. concentration, offshore-heavy, thin technology work).
- Gaps: what Draup didn't have — worth asking each candidate.
- Detail: "Sensitivity" (does the pick change if the technology weight doubles? who wins then) and "If you can sign two" (the most complementary pair and why).

RULES
- Under 10 segment engagements (editable)? Mark its share-based scores "insufficient data" and score them 0.
- Say plainly when the pick is driven mainly by scale, and show the runner-up's strongest criterion.
- The scorecard is my weighted read of Draup data, not Draup's rating.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Date every fact. If Draup has no data, write "Not in Draup"; never fill gaps from memory. If a name returns nothing, retry once with Draup's spelling and say which worked.
- Engagements are "active engagements (Draup-derived)", not contracts; never quote outsourced headcount.
- Rank providers by engagements yourself.
- News: the company must be the actor; drop stock chatter, politics, charity, awards, passing mentions, look-alikes, sister companies and re-dated stories; keep anything bearing on What I sell. Conflicting sources: say so; single-source figures are unverified.
- People: full profile titles that fit the function; flag subsidiary or branch staff and mark C-level profiles that don't fit the parent (tenure, past employers) "verify", out of copy. No economic buyer? Check the next page of 10 for Chief, EVP, CIO or "Head of". Data lags about 3 months; professional information only. Never show or use the demographic fields (gender, ethnicity, age), emails, phones or social links some profiles carry. End any list of people with one line: profiles found in the function, pages read, and how many were dropped and why.
- Phone-first: bottom line and next step first; up front at most 2 tables (5 columns, 10 rows), the rest under "Detail"; about 450 words including tables, then offer more.
```

### Quick version

```text
Bottom line and next step (named leader at the pick, dated why-now) first. Compare [Candidates] in [Vertical], [Country]: engagements in [Workload] and mentioning [Technology], top-2 customer share, onshore share, headcount growth. Weighted scorecard, pick, sensitivity check, each one's risk.
```

### Follow-ups

- Rerun the scorecard with technology weighted 40 and workload 20.
- Run the momentum check on the pick before we sign.
- Draft a one-paragraph recommendation for my VP with the scorecard attached.

### Tips

- Change the weights before you look at the result, not after. It keeps the choice honest.
- A firm with most of its segment work at one or two customers can still be the right partner, but only if those customers are on your target list.
