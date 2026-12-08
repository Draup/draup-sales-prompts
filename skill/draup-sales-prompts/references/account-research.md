# Account research

Know the account before you call: size, money, priorities, filings and earnings calls.

## Account dossier

- **id:** `research-account-dossier`
- **What you get:** An interactive dossier: thesis, headline numbers, ranked plays, install base or service footprint, partners and competition, people, priorities and financials.
- **Use it when:** What is going on inside this account, and where do we fit? Replaces days of desk research before a first touch, so the team walks in knowing where it fits and why now.
- **Team and stage:** Sales › Account research; Marketing › Account-based marketing; AM & CS › Onboarding & handover
- **Format:** Interactive page (Claude with artifacts)
- **Best for:** Account Executive, SDR / BDR, Presales & Solutions, Services, SI & Staffing Seller, Marketing & ABM, Account & Customer Success Manager
- **Time:** 60–130 Draup calls
- **Inputs:** fill in the INPUTS (edit these) block at the top of the prompt.

### Detailed prompt (interactive page)

Run this in Claude with artifacts turned on, or where you can save a self-contained .html file. Otherwise use the chat version or the quick version.

````text
You are a senior account strategist preparing an account dossier for a sales team. Build it from Draup data (through the Draup for Sales MCP connector) plus the seller's own public offering pages. Work through every phase below, collect the results into ONE JSON data block, then render ONE self-contained HTML page (an artifact where your environment supports one) that follows the page spec and design system exactly. The page tells one story; every tab answers one step of it.

INPUTS (edit these)
- TARGET ACCOUNT: [Company name, or its website, e.g. example.com]
- SELLER (your company): [Your company name]
- SELLER TYPE (optional): [Services / Product / Hybrid. Blank = decided from Draup.]
- FOCUS LENS (optional): [AI readiness / Cost takeout / Financial opportunity / Tech roadmap. Blank = balanced dossier, no lens tab.]
- REGION (optional): [e.g. North America, India, Europe, DACH. Blank = global.]
- FOCUS OFFERINGS (optional): [The 3 to 8 products or services you most want to sell here. Blank = derive from your site and Draup.]
- SELLER OFFERING PAGES (optional): [URLs of your product or service pages. Blank = find them on your website.]
- PARTNERS TO CONSIDER (optional): [GSIs, hyperscalers or ISVs you co-sell with. Blank = derive from Draup.]
- PEER SET (optional): [4 to 6 peer companies. Blank = derive from Draup.]
- RUN DATE (optional): [Blank = today's date]

RUN DATE AND TOOL NAMES: if RUN DATE is blank or still shows the placeholder, use today's date. This prompt names Draup for Sales connector tools as they are listed at the time of writing. Connector versions can name a tool a little differently (with or without a _v3 ending, or with the words in another order, e.g. deals_get_landing_data and get_deals_landing_data). If a named tool is not in your connector, use the tool whose name and description return the same data, and add one line to the page's method notes (or its gaps list, if the page has no method notes) saying which tool you used instead. If no tool returns that data, say so on the page and carry on. Some Draup tools always read up to today whatever dates you pass (hiring timelines, tech stack trends): if RUN DATE is in the past, say so on the page.

=== THE STORY AND THE TABS ===
The page reads as one argument. A story rail under the masthead shows seven steps; each tab carries its step number.
1 Where they are (Overview) · 2 Where they are going (Priorities & signals; Talent) · 3 Where we stand (the lead tab) · 4 Where we fit (Plays) · 5 How we win (Competition, Focus lens, SWOT, Peers) · 6 Who to talk to (People) · 7 What to do next (Action plan).

Tab order by seller type:
| # | Services seller | Product or platform seller |
| 1 | Overview | Overview |
| 2 | Priorities & signals | Priorities & signals |
| 3 | Vendor landscape (LEAD, full depth) | Install base & stack (LEAD, full depth) |
| 4 | Plays | Plays |
| 5 | Competition & partners | Displacement & routes |
| 6 | Lens: [lens name] (only if FOCUS LENS is given) | same |
| 7 | SWOT | SWOT |
| 8 | People | People |
| 9 | Talent & GCC | Talent & tech roadmap |
| 10 | Peers | Peers |
| 11 | Action plan | Action plan |
| 12 | Method & sources | Method & sources |

Weighting rule: the lead tab gets the deepest analysis and the most visuals. The other branch is still present but short: a services seller sees "Technology the work runs on" (the relevant stack tiers) inside Talent & GCC; a product seller sees "Service providers running work at [Target]" (a short provider view used as routes in) inside Displacement & routes. Never drop a tab because data is thin; show what Draup returned and say what is missing. A HYBRID seller gets BOTH branches at full depth as two tabs under step 3, so 13 tabs in all: the lead branch is tab 3 (marked LEAD) and the other branch follows as tab 4, with no short version anywhere else. The lead branch for a hybrid is the larger of the seller's services and product revenue in get_revenue_by_business_v3 on the seller (consulting, services and outsourcing units against software, hardware, infrastructure, platform or product "Sales" units; e.g. a split of Sales 53% and Services 45% means product leads); if Draup has no split, services leads. Put "services" or "product" in meta.lead_branch and the revenue split in meta.seller_type_reason. Talent keeps the lead branch's name (Talent & GCC when services leads, Talent & tech roadmap when product leads).

=== PHASE 0: RESOLVE AND CLASSIFY ===
1. Resolve both companies with get_account_id (type "universe"). Search by name first; use the domain only to confirm. If more than one plausible match comes back, pick the parent company and say which in Method & sources; if a domain search ranks a subsidiary first, keep the parent from the name search. If the name returns many sub-entities (common for conglomerates), pick the parent and note the others. If the target has a separate tech or captive arm (e.g. "<Target> Global Tech", "<Target> Global Solutions"), resolve it too and keep its id for the talent, GCC and people steps. If no captive account is found after two searches, use the parent with a locations filter for the main GCC city and say so.
2. Decide the SELLER TYPE (skip if given). Call get_deals_service_provider_v3 with response_data {"service_providers": {"OR": ["<seller exact name>"]}} and read ONLY the row whose key is the name get_account_id returned for the seller (it may differ from the typed name, e.g. "Corvane" for Corvane Software); the search also returns look-alike names. If no row has that key, count 0 and say so; name rows for the seller's own divisions (e.g. "<Seller> EMC", "<Seller> Consulting") in Method but add them only if SELLER names them. Call get_account_key_solution_offerings_v3 on the seller id; when reading accounts_using, skip "(Generic Product)" entries and use the top named product. Judge by scale:
   - 1,000 or more deal records → SERVICES.
   - Top named product used by 1,000 or more accounts and fewer than 1,000 deal records → PRODUCT.
   - Both thresholds met → HYBRID.
   - Neither met → deal records more than 10 times the top product's accounts_using → SERVICES; the reverse → PRODUCT; otherwise HYBRID.
   Put the decision and both numbers in meta.seller_type_reason. For HYBRID, also call get_revenue_by_business_v3 on the seller to choose the lead branch (see the weighting rule).
3. Seller's position at the account (decides "new logo" vs "existing"): SERVICES → get_outsourcing_engagement_details_v3 on the target with response_data {"vendor_accounts": {"OR": ["<seller exact name>"]}}. PRODUCT → get_account_tech_stack_products_v3 on the target filtered by tech_stack_developer_companies = the seller (exact name in double quotes). If the seller has nothing at the account, it is a NEW LOGO: Fit is capped at Good, and you need a NEAREST ANALOG for the masthead. Services: check the seller's top same-vertical deal-record customers (get_deals_service_provider_v3 for the seller, then get_outsourcing_engagement_details_v3 with the vendor_accounts filter on the 2 or 3 likeliest, e.g. both a subsidiary and its parent) and take the one with the most active engagements. Product: the same-vertical peer with the most seller products in use. Say how you chose.
4. Seller portfolio: FOCUS OFFERINGS if given; otherwise read the seller's offering pages (web fetch or search on the seller's own domain only) and combine with get_account_key_solution_offerings_v3. Keep each offering's exact public name and proof points WITH their qualifiers (year, analyst, category; for any cost or TCO figure, the study sponsor, date and what it compares). Never quote a figure whose source or footnote you did not read. If no proof point exists for a play (e.g. no device TCO figure), say "no proof point found" rather than borrowing one. List the brands the seller owns that Draup files under their own developer name (e.g. a software company the seller acquired whose products Draup still files under the acquired brand), taken from the seller's own pages, not memory. In the product branch, pull each brand by developer name (one quoted name per call, or several names unquoted and comma-separated: several quoted names in one call return only the first) and count its products as the seller's, labelled with the brand (e.g. "[product] ([brand])"). Name the brands counted in Method. A brand the seller has sold is not counted. Record every page read with its date.

=== PHASE 1: WHERE THEY ARE (money and baseline) ===
- get_account_details_v3: legal name, HQ, industry, sub-verticals, employees, description, GCC or delivery locations. Ticker and GCC locations are often missing there: take them from get_universe_companies_v3 with response_data {"companies": {"or": ["<exact name>"]}}. Quote gcc_locations.count and list the values returned; say when the list is shorter than the count.
- accounts_financials_revenue_rnd_timelines_v3: revenue, EBITDA and IT spend for the last 3 fiscal years (oldest first). get_account_financials_v3: latest growth rates. Compute EBITDA margin from EBITDA and revenue; if a Draup margin field disagrees, use the computed figure and note the other.
- accounts_financials_revenue_by_region_post_v3: revenue by region for the latest year, with share. Use the values given; if prior-year percentages don't match prior-year values, don't show them and note it. If REGION is set, highlight that region and put its share in a KPI tile.
- get_revenue_by_business_v3 (fall back to get_revenue_by_business): revenue by segment. If both are empty, show the gap in the chart's place and use priorities for line-of-business colour.
- accounts_financials_revenue_by_it_spend_v3: IT spend total and by category, current vs prior fiscal year. These are Draup estimates; label them so. Mark the categories relevant to the seller.
- Region note: Draup has no region filter for segment revenue or IT spend by category; say both are global when REGION is set.

=== PHASE 2: WHERE THEY ARE GOING (priorities, quotes, signals) ===
- get_account_priorities_v3: page through ALL priorities (limit 50, offset until empty; drop to 25 if a page is too large). Keep 6 to 8 that touch the seller's portfolio. Each keeps its source (source_type plus source_quarter, a fiscal quarter, or source_publication_date), linked tech products and providers, a one-line seller angle, and lens: true where it touches the FOCUS LENS. For a product seller, match by use case and workload, not by the seller's name in a priority's tech list. Drop a priority that a newer dated signal contradicts and note it.
  If every priorities tool is empty (try get_account_priorities_v3 twice, get_account_priorities and get_priorities_top_workloads_v3), derive 5 to 7 priorities from dated signals, stack additions and M&A, label each source "Signal (dated)" or "Stack addition", and say so in gaps.
- Quotes: try get_transcripts_copilot_data first (one retry on a timeout), then account_transcripts_v3. Keep 2 to 4 verbatim excerpts with speaker and call. Raw transcript text = raw: true. A summary or a news-sourced quote = raw: false, shown with "confirm wording". If nothing exists, show the quote block with one news-sourced quote or none and say so; don't invent wording. Draup may label a call by a fiscal year that differs from the date it was held (e.g. a call held in November 2026 labelled "2027-Q3"); date quotes and priorities by the date the call was held when the text or a signal gives it, with Draup's label after it. A transcript labelled only by quarter (e.g. "2026-Q3") counts as dated inside 90 days only if the whole window from quarter end to the likely call date is inside 90 days.
- Signals: get_top_signals_v3 and get_account_signals_v3 (categories filter: Deals and Partnerships, Center Setup and Expansion, Executive Movement, New Product Development, Fundraise and Investments, Mergers and Acquisitions), plus get_signal_news_v3 with a rephrased_query on the seller's themes or the lens. get_account_signals_v3 search_key matches substrings (e.g. "AI" matches "Louisiana"), so never use it for topic search; use get_signal_news_v3. Keep 10 to 16: the last 90 days newest first, then up to 6 earlier signals that define the opportunity (earlier: true). Each has a date and date_kind (captured or published; get_account_signals_v3 dates are capture dates), type, headline, source and a one-line so-what for the seller. Remove name collisions (people, events, sponsorships, products, places or other companies sharing the name; for an account whose name is also a common word expect many, and keep only items whose text is about the account) and generic market commentary. Separate claims from facts ("reported", "planned", "according to").
- Call get_account_signals_v3 with the seller in the accounts filter for news naming both companies; scan accounts_partnerships_investments_v3 and accounts_partnerships_mergers_v3 (retry with "Maximum" if empty). Treat an acquisition that doesn't fit the account as possibly mis-attributed and leave it out with a note.

=== PHASE 3: WHERE WE STAND (the lead tab) ===
SERVICES branch (LEAD for services sellers and for hybrids whose lead branch is services; FULL for every hybrid; SHORT for product sellers):
- get_outsourcing_summary_v3: providers, active engagements, outsourced headcount (Draup estimate), relationship types, top workloads.
- get_outsourcing_engagement_details_v3, sorted active_workflows_count DESC, limit 500: every provider with engagements, workload mix, delivery locations and relationship type. If total_count exceeds 500, the long tail = summary engagements minus the sum of the top 500. Count single-engagement providers from the rows.
- Captives: if Draup counts the target's own captive (e.g. "<Target> Global Solutions") as a provider, label it "Captive", report engagements per provider both with and without it, and keep it out of consolidation claims (the seller augments a captive, it doesn't displace it).
- EXACT workload counts, never estimates: for 8 to 12 workloads (first the 5 largest by active engagements at the target, from the summary's workload list or the workload mix of the engagement rows, so the table covers where the outsourced work really sits; then the seller-relevant ones), call get_outsourcing_engagement_details_v3 with response_data {"workloads": {"OR": ["<one workload>"]}} (ONE workload per call). total_count = providers in that workload; the sum of active_workflows_count = engagements; the top row = top provider and its share. Use Draup's exact workload names (e.g. "Infrastructure Management System", not "Infrastructure Management"; if a name returns 0, read the summary's workload list for the exact spelling). The same per-workload rows fill the heat grid: rows = 8 workloads, columns = 8 providers: the 7 largest plus the seller (the seller's column kept even when it is 0; if the seller is among the 7 largest, take the 8 largest). A provider absent from a workload's full list is 0. For a provider outside the returned page, call with both the workload and a vendor_accounts filter. Never compute a cell as engagements x workload percentage.
- The seller's footprint (Phase 0 step 3) gives engagements, rank, relationship, workloads held and delivery locations; for a new logo, show "None" plus the nearest analog.
- Deal records vs active engagements: get_deals_service_provider_v3 with response_data {"customers": {"or": ["<target exact name>"]}} gives deal records by provider (undated). They are different measures; say which you quote. If they match active engagements, quote one.
- Compute engagements per provider (active engagements ÷ providers), name it the same way everywhere, and the peer average (Phase 7). Give each workload a position tag for the seller: Lead (seller holds the most), Expand (seller present, not leading), Enter (fragmented, seller absent, the seller's offerings fit), Fold (small or thin, fold into a bigger play), Outside (large, but no seller offering fits; name who holds it), Competitor (one rival or the captive holds 40% or more; don't lead here). Exactly one tag per workload.
- Three consolidation recommendations: start where you hold work (or the nearest analog's pattern for a new logo), win the thin areas, what to stay out of.
- SHORT version for a product seller: summary tiles, top 10 providers with workloads, and the infra or platform workloads tied to the seller's tiers (one or two workload-filtered calls). Use it as routes in, positioned Route / Co-sell anchor / Competitor-aligned.

PRODUCT branch (LEAD for product sellers and for hybrids whose lead branch is product; FULL for every hybrid; SHORT for services sellers):
- get_account_tech_stack_products_v3 filtered by tech_stack_developer_companies = the seller (exact name in double quotes; try the seller's developer-name variants, e.g. "Corvane", "Corvane Software", "Corvane Software Inc."). Page through every result. Keep product, category, usage index (High / Medium / Low or none), confidence, first and last evidence dates, countries.
- Rules on what counts: keep Draup's usage index as the product's usage. A product with confidence below 0.2 is UNCONFIRMED: keep its index, set conf_low: true (the page draws it dashed), count it in install_base.unconfirmed, and never use it alone to Defend a tier. Report counts as High / Medium / Low by index plus how many are unconfirmed, and say in Definitions that confidence is Draup's certainty that the product is really in use; a product with last evidence more than 12 months before the dossier date is stale and dropped from counts (list it under stale_dropped); a product now owned by someone else (divested brand) is a stale mapping; a predecessor or split company (a vendor that split in two, or a brand another vendor bought) is grouped under its current owner with a note. Say how many were changed or dropped.
- Rivals: get_product_competitors with the target id and the workloads tied to the seller's offerings, then get_account_tech_stack_products_v3 for the 3 to 6 main rival developers (exact developer names, e.g. "Orvex Systems, Inc."; if a quoted name returns nothing, pull one sub-category without a developer filter, read the developer_company values, and retry with the exact value). Add the public clouds that would run the same workloads. Never page the full stack unfiltered; filter by developer OR by sub-category, not both with a workload.
- Build tiers by PRODUCT, not by Draup category (Draup files some storage and data-protection products under marketing or data-management categories). Typical tiers for infrastructure sellers: primary storage, data protection, converged and HCI, servers and compute, virtualization, devices, networking, AI and accelerated compute. For software sellers, use the seller's own product families. Each tier lists the seller's products (with usage, first and last dates) and other vendors' products (with developer and usage), a share count (seller products vs rival products), and opportunity: true where the seller has nothing and an offering in the fit map is Possible or better.
- Partner and rival at once: a vendor named as a partner on the seller's own pages (e.g. a hypervisor or HCI platform the seller resells) is never a displacement target. Hyperscalers and enterprise application suites are often partner and rival together: label them "Partner and rival", show them in the tiers, keep them out of rival share counts and displacement, and in Competition say where they compete and where to build on them. Check each one on the seller's own pages; if you did not, say so in gaps.
- Defend / Expand / Enter: each tier gets exactly one, tested in this order. Defend = the seller has a confirmed High or Medium product there (call it contested if a rival is also confirmed High or Medium). Expand = the seller has any other product there (Low, or unconfirmed: confirm usage first). Enter = the seller has nothing there and a fit-map offering is Possible or better. A tier that meets none is not listed.
- Stack additions: get_tech_stack_trend_v3 returns a capped recent window (often 3 to 9 months); report the window actually returned. Keep 8 to 15 additions, each with one flag: ai (an AI or GenAI product), seller (the seller's or an owned brand's product, or one built on it), risk (a rival product in a tier where the seller has a product at the target), rival (a rival product in a seller tier where the seller has nothing at the target). Drop additions that belong to another company with the same name (check developer, countries and category against the target).
- SHORT version for a services seller: 4 to 6 tiers of the stack the seller's teams would operate (sub-category pulls tied to the seller's offerings), plus stack additions, shown inside Talent & GCC as "Technology the work runs on".

=== PHASE 4: TALENT (and GCC / tech roadmap) ===
In talent_demand tools the companies value must be the exact name from get_account_id.
- talent_demand_visualize_job_post_ym_v3: 12 to 24 months of monthly postings (rows come back sorted by count: re-sort by month). accounts_hiring_summary_v3 for the 12-month total; if it differs from the monthly sum, use the monthly sum for shares and note it. Treat the latest month as partial; if postings fall sharply in the last 2 or 3 months, say it may be data lag.
- talent_demand_top_business_function_v3 (top 8), talent_demand_visualize_workloads_v3 (top 10), talent_demand_visualize_location_v3 (top 10; mark in_region when REGION is set), talent_demand_visualize_core_skills_v3 (top 15).
- Play series: for each play, a monthly series filtered to the play's workload, or to keywords (job titles and skills) when the workload series has fewer than 50 postings; record total, peak month and the basis. Device and end-user computing plays use keywords (end user computing, desktop support, endpoint management, device management, service desk). Months the tool doesn't return are 0.
- REGION: the location tool has no paging (10 rows). Size the region and any low-cost locations with talent_demand_visualize_job_post_ym_v3 calls filtered by locations, and give the region's share of postings this year vs last year.
- Captive or GCC: resolve the captive; pull its hiring summary, monthly series, locations, workloads and skills; say whether it could absorb vendor work (services) or which platforms its skills point to (product). If Draup lists GCC locations but hiring there is tiny, say so.

=== PHASE 5: HOW WE WIN (partners, competition, co-sell) ===
- Partners: from the engagement data, the GSIs and providers running seller-relevant work, each with engagements in those workloads, workloads, a position (Co-sell anchor / Route / Tactical / Competitor-aligned) and a one-line why. For a product seller, Co-sell anchor = a technology partner the seller co-sells with on its own pages whose products are in the account's stack; Route = a provider running the workloads where the seller's products sit; Competitor-aligned = a provider tied to a rival on its own or the seller's pages. A technology partner with no engagements keeps engagements: null and is listed after the ranked providers. Draup has no reseller or distributor data; say so.
- Competitors: 3 to 6 rivals with where they are strong (workloads or tiers), strength (High / Medium / Low), evidence and how to counter.
- Co-sell targets "Beyond [Target]": 5 to 8 same-vertical, same-region companies that also run the seller's workloads or tiers (get_universe_companies_v3 with outsourced_workloads or digital_products filters; use hq_locations metro names or filter hq_country after the call; drop companies outside the target's sub-vertical, e.g. multi-line insurers for a health plan). Say whether they are the anchor partner's confirmed customers or fit-based targets.

=== PHASE 6: WHO TO TALK TO (people) ===
- accounts_executives_key_executives_v3 (pass id as a string): filter with business_functions (IT, Procurement, Finance, plus the functions tied to each play). Its locations filter can return 0 for valid regions; if so, call without it and keep people by their own location field. recruitment_get_executives with response_data {"companies": {"or": ["<target exact name>"]}, "job_titles": {"or": [...]}} finds named roles. Drop executives whose raw account is a different company, a joint venture or an acquired brand unless their title is at the parent; keep wholly owned units that buy their own technology and label them. Keep 8 to 14 people, each with title, function, tenure, location and the plays they own. Draup shows no reporting lines; never draw an org chart.
- get_account_executive_movement with filters {"workloads": [...]} for the play workloads (unfiltered, a large account returns thousands). Keep joins and promotions at Director or above whose new role is at the target. The tool can return moves at other companies: keep only moves whose account or previous account is the target or its captive. List Director-or-above exits from the target as vacancies (date, role, destination). Report the window actually returned in exec_moves_window (e.g. "Dec 2025 to Aug 2026"), which may be much shorter than 24 months; the page heading uses it. Cross-check senior joins with recruitment_get_executives. Repeat on the captive if there is one.
- Write a "How to sequence the room" note: who first, who next, and why.
- Never use or show demographic fields (gender, ethnicity probability). Don't use pronouns for people; use names and titles.

=== PHASE 7: PEERS ===
- PEER SET if given; otherwise get_universe_companies_v3 filtered to the target's primary vertical and a similar revenue band (shape with build_company_filters_v3). Keep 5 or 6 peers whose sub_verticals match; widen the revenue band before relaxing the sub-vertical match and say so.
- Each peer: revenue, IT spend, employees, GCC count, the seller's footprint, and the measure that matters:
  - Services: engagements per provider (get_outsourcing_summary_v3 per peer) and the seller's engagements (vendor_accounts filter). Note when a peer's financials and outsourcing sit on different Draup accounts.
  - Product: seller products in use with evidence in the last 12 months (get_account_tech_stack_products_v3 with the seller developer filter for 4 peers by default; names-only from one get_universe_companies_v3 call with digital_products_developer_companies for the rest).
- 3 or 4 "What the comparison says" insights, each tied to a play.

=== PHASE 8: FOCUS LENS (only if FOCUS LENS is given) ===
Score exactly five dimensions 1 to 5 from Draup evidence; overall = simple mean, one decimal. Use the default rules below and state the rule you used in lens.rule. Higher always means more room or readiness for the seller. Each dimension carries its evidence line (counted, dated) and source.
- AI READINESS (question: "Is [Target] ready to buy AI from [Seller], and where?")
  1 AI in stated priorities: share of priorities naming AI or carrying the AI & Data Science workload. 1 <5%, 2 5-10%, 3 10-20%, 4 20-30%, 5 >30%.
  2 AI and data talent: AI-keyword share of postings. 1 <1%, 2 1-2%, 3 2-4%, 4 4-6%, 5 >6%; +1 if the 12-month count rose year on year; -1 if the last 6 months fell more than 20% vs the prior 6.
  3 AI and data stack: 1 no AI products, 2 AI products at Low only, 3 some at Medium or High, 4 five or more at High plus a GenAI platform added within 12 months, 5 that plus a production GenAI platform at High.
  4 AI sourcing: AI & Data Science share of outsourced engagements. 1 <1%, 2 1-3%, 3 3-6%, 4 6-10%, 5 >10%.
  5 AI leadership and signals: 5 = a C-level AI owner, 5+ Director-plus AI joins or promotions and 3+ AI signals in 12 months, and no VP-level AI exit; minus 1 for each missing condition.
- COST TAKEOUT (question: "How much pressure is [Target] under to cut cost, and where can [Seller] take cost out?")
  1 Margin and growth pressure: 5 if revenue fell more than 15% over two years or EBITDA margin fell more than 3 points; 3 if flat; 1 if growing with a stable margin.
  2 Workforce trend: 5 if tracked headcount fell more than 3% with layoffs; 3 if flat or up but layoffs or closures announced; 1 if growing with none (accounts_talent_flow_workforce_trends_v3 plus signals).
  3 Vendor or infrastructure sprawl: services, engagements per provider below the peer average and many single-engagement providers = 5; product, 3 or more tiers with 3 or more vendors plus legacy lines over 10 years old still in evidence = 5; 1 if consolidated.
  4 Location mix: low-cost share of postings. 5 if below 20% and the account has GCCs or offshore delivery to grow (room to shift); 3 if 20-40%; 1 if above 40% and rising (lever mostly used). Adjust by one with a stated reason.
  5 Stated cost priorities and signals: 5 if a call or priority names IT or cost targets; 4 if dated cost actions (closures, programmes) but no IT-specific statement; 2 if none.
- FINANCIAL OPPORTUNITY (question: "How much is [Target] able and likely to spend in [Seller]'s areas?")
  1 Revenue and segment trajectory (5 = growth above 10% a year in segments tied to the plays). 2 IT spend growth and the seller-relevant categories (5 = above 10% and rising share). 3 Capital moves: M&A, investments, new sites in 12 months (5 = 3 or more tied to the plays). 4 Guidance from calls and priorities naming investment (5 = explicit spend commitment). 5 Outsourcing or product spend headroom vs peers (5 = top quartile gap).
- TECH ROADMAP (question: "Where is [Target]'s technology going, and when?")
  1 Stack additions in the seller's categories in the window returned: 1 none, 2 one, 3 two, 4 three or four, 5 five or more.
  2 Priorities that need what the seller sells, matched by workload and use case (not by the seller's name in a tech list): 1 none, 2 one, 3 two, 4 three to five, 5 six or more.
  3 Platform hiring trend: IT or technology postings, last 12 months vs the prior 12: 1 down more than 20%, 2 down 10-20%, 3 within 10%, 4 up 10-20%, 5 up more than 20%.
  4 Partner and vendor moves in 12 months: 1 none, 3 one platform partnership or vendor change, 5 two or more, or one that replaces a platform in the seller's categories.
  5 Leadership change in the owning function in 12 months: 1 none, 3 a new VP-level technology or platform head, 5 a new CIO, CTO, CDO or chief AI officer.
For each lens also write 2 to 4 findings (title + body) and 2 to 4 implications for the seller. The lens shapes ranking: the play that best answers the lens is a candidate to rank first.

=== PHASE 9: SWOT ===
From the ACCOUNT's point of view, read through the seller's eyes: 3 or 4 points per quadrant (strengths and weaknesses inside the account, opportunities and threats around it), each with an evidence chip (source and date). Then "What the SWOT means for [Seller]": lean into, defend against, avoid (one or two sentences each). No point without Draup or dated public evidence.

=== PHASE 10: PLAYS, MOVES AND ACTION PLAN ===
1. Portfolio fit map, one row per seller offering: Offering | Account need | Draup evidence | Fit | Play #. STRONG = an explicit priority + Draup evidence of need (hiring, stack, outsourcing) + an existing seller position. GOOD = two of three. POSSIBLE = one. LOW NOW = rival entrenched or need not visible. Keep Low rows. For a new logo, Good is the ceiling; say so in Definitions.
2. Five play cards from the Strong and Good rows. Each: number, title, evidence chips (Install base / Sourcing / Hiring / Leadership / Signal / Competition / Lens), "What Draup shows" (3 to 5 dated, counted facts), offer (exact offering names), proof (with qualifiers), partner route, first step (one concrete action this month), owners (executive names from Phase 6), and priority_refs (indexes of the priorities it answers, for the flow diagram).
3. Three moves for the cover, from the five plays. RANK by fit and lens; TAG each NOW or NEXT on timing, separately, so a NEXT move can rank first. NOW = a dated decision, sourcing event, stack addition in the play's workload or category, or a named buyer joining or being promoted into the play's area, within 90 days of the dossier date. A general signal, or a priority that only carries the play's workload tag, is not enough. At most two NOW. Each move: 3 or 4 sentences with numbers, offer chips, partner chips, and the play number. Then an "Also in play" line for the other two plays, and a one-line banner with the single most persuasive fact.
4. Action plan: three windows (Days 0-30, 31-60, 61-90), 3 to 5 actions each. Every action names what, who (an executive from Phase 6 or a seller team), the play, and the evidence trigger.

=== REGION RULES (when REGION is set) ===
- Define the region in meta.region in plain words, matching the account's own revenue reporting where possible (e.g. "North America = United States + Canada; Mexico counted as a nearshore low-cost location").
- Filter hiring series, locations, executives (by location field), delivery locations and peers' HQ to the region. Show revenue with the region's share; say segment revenue and IT spend categories are global.
- The KPI row includes the region's revenue share and the region's postings.

=== RULES AND CAUTIONS ===
- Only state seller products or engagements Draup actually returns for this account. If none, say so and position the play as new business.
- Every number carries its unit, period and source. IT spend, outsourced headcount and usage index are Draup estimates or evidence measures; say so in Definitions. Usage index is strength of evidence, not seats or spend. First evidence = when Draup first saw a product, not when it was bought.
- Never estimate a count you can pull exactly. If a value is genuinely unavailable, use null and add a line to meta.gaps; never fill it with a guess. If a tool errors or returns nothing, try once with a different filter or spelling, then record the gap.
- When two Draup views disagree (e.g. 807 vs 808 engagements), use one consistently and note both.
- Separate claims from facts. Quotes from summaries get "confirm wording".
- Remove name collisions from news, executives and stack additions.
- Do not invent pipeline, CRM status, contract values or relationship history; say in the Action plan footer and Method that they live in the seller's CRM.
- No em dashes. No marketing adjectives. Plain, specific, numbers first.
- Call budget: hybrid run 100 to 130 Draup calls (both branches in full; trim peers to 4 before trimming either branch); services run 80 to 110 Draup calls (the per-workload calls are about 10 to 20 of them; peers about 2 per peer); product run 60 to 80 (10 to 15 tech stack pulls for the seller, rivals and sub-category retries; 4 to 8 hiring series; 1 universe call plus 4 peer stack pulls). Record every call in meta.calls.

=== DATA BLOCK ===
Collect everything into one JSON object before rendering. Money in USD millions unless a field says otherwise; dates ISO. Every item that states a figure carries a src string naming the Draup tool and period. Missing data = null or [] plus a line in meta.gaps.
{
 "meta": {"seller","seller_id","seller_type":"Services|Product|Hybrid","seller_type_reason","lead_branch":"services|product (hybrid only)","target","target_id","lens":null|"...","region":null|"...","date","calls":[{"tool","args","note"}],"web_pages":[{"url","read","used_for"}],"gaps":[]},
 "account": {"name","legal_name","hq","industry","sub_verticals":[],"employees","ticker","website","description","gcc_locations":[],"gcc_count"},
 "thesis": "1-2 sentences",
 "kpis": [6 x {"label","value","note"}],
 "moves": [3 x {"rank","tag":"NOW|NEXT","title","body","offers":[],"partners":[],"play"}], "also_in_play", "banner",
 "financials": {"currency_note","years":[3 x {"fy","revenue","ebitda","it_spend","src"}],"growth":{"revenue_yoy_pct","ebitda_margin_pct","src"},"revenue_by_region":[{"name","value","share_pct"}],"revenue_by_region_src","revenue_by_business":[{"name","value","share_pct"}],"revenue_by_business_src","it_spend_by_category":[{"name","current","prior","relevant"}],"it_spend_src","it_spend_total":{"current","prior","fy_current","fy_prior"}},
 "snapshot": ["3-4 short paragraphs; **bold** allowed for figures"], "overview_callout",
 "priorities": [6-8 x {"title","source","summary","tech":[],"providers":[],"seller_angle","lens":bool}],
 "quotes": [{"text","speaker","when","raw":bool}],
 "signals": [10-16 x {"date","date_kind","type","headline","source","so_what","earlier":bool}],
 "hiring": {"total_12m","src","region_note","monthly":[{"month","count"}],"by_function":[{"name","count"}],"by_workload":[...],"by_location":[{"name","count","in_region"}],"skills":[...],"play_series":[{"play","name","total","peak_month","monthly":[...],"basis"}]},
 "stack": {"additions":[{"date","product","developer","category","flag"}],"additions_window","notes"},
 "vendor_landscape": {"providers_total","engagements_total","outsourced_headcount","single_engagement_providers","eng_per_provider","peer_avg_eng_per_provider","relationship_mix":[{"name","count"}],"src","top_providers":[up to 12 x {"name","engagements","workloads":[],"relationship","locations":[],"position":"Seller|Incumbent|Captive|Co-sell anchor|Route|Tactical|Competitor-aligned"}],"seller_footprint":{"engagements","rank","relationship","workloads":[{"name","count"}],"locations":[],"nearest_analog"},"workload_table":[8-12 x {"workload","providers","engagements","top_provider","top_share_pct","seller_eng","position"}],"heat":{"workloads":[8],"providers":[8],"cells":[[8x8]]},"recommendations":[3 x {"title","body"}]},
 "install_base": {"seller_products_total","high","medium","low","no_index","unconfirmed","owned_brands":[],"stale_dropped":[],"tiers":[{"tier","seller":[{"product","usage","conf_low":bool,"first","last"}],"others":[{"product","developer","usage","conf_low":bool,"partner_rival":bool}],"opportunity":bool,"note"}],"share":[{"tier","seller","rivals"}],"defend":[],"expand":[],"enter":[],"src"},
 "partners": [{"name","engagements","workloads":[],"position","why"}],
 "competitors": [{"name","where","strength","evidence","how_to_counter"}],
 "cosell_targets": [5-8 x {"company","vertical","hq","evidence","why"}], "cosell_note",
 "swot": {"strengths":[{"point","evidence"}],"weaknesses":[],"opportunities":[],"threats":[],"so_what":{"lean_into","defend","avoid"}},
 "lens": null | {"name","question","verdict","overall","dimensions":[5 x {"name","score","evidence","src"}],"rule","findings":[{"title","body"}],"implications":[]},
 "fit_map": [{"offering","need","evidence","fit":"Strong|Good|Possible|Low now","play"}],
 "plays": [5 x {"n","title","chips":[],"draup_shows":[],"offer":[],"proof":[],"partner","first_step","owners":[],"priority_refs":[]}],
 "people": [8-14 x {"name","title","function","tenure","location","plays":[]}],
 "exec_moves": [{"date","name","kind":"Joined|Promoted|Left","from","to","plays":[]}], "exec_moves_window", "vacancies": [{"date","role","destination"}], "sequence_note",
 "peers": [{"name","revenue","it_spend","employees","gccs","seller_footprint","measure","target":bool}], "peer_measure_label", "peer_insights": [{"title","body","play"}],
 "action_plan": [3 x {"window","actions":[{"what","who","play","trigger"}]}],
 "definitions": [{"term","text"}], "sources": [{"name","date","url"}]
}
For a services seller, install_base may hold only the short tiers; for a product seller, vendor_landscape holds the short version (heat and workload_table may be empty). For a hybrid, both blocks are full.

=== RENDERING ===
Write the page yourself: put the JSON in <script id="data" type="application/json"> and draw every panel from it with plain JavaScript (no external chart or UI libraries), so the numbers on the page are exactly the numbers in the data.

=== PAGE SPEC ===
Title "[Target] Account Dossier". Max content width 1200px; works from 360px; light and dark mode; if asked for a file, write the same HTML to disk.

A. MASTHEAD (dark band, always visible above the tabs)
- An abstract network illustration drawn in the band background (canvas or SVG: nodes and links in the accent and partner colours, low opacity, static or slow, no text).
- Slug line in mono caps: "Account dossier · Prepared for [Seller] · [Seller type] seller · [date]", plus badges "Focus lens: [lens]" (if set) and "Region: [region or Global]".
- Account name very large, uppercase, condensed. Role line: legal name · HQ · industry · employees · ticker.
- Thesis in italic serif. Six KPI tiles (label / big value / note with source). Typical tiles: revenue with growth; EBITDA margin or IT spend (Draup est.); the spend most relevant to the seller (IT outsourcing, cloud, security) or region revenue share; providers · engagements (services) or seller products in use with usage split (product); the seller's position today ("None" plus the nearest analog for a new logo); postings in 12 months (region share if set).

B. STORY RAIL: seven numbered steps (Where they are · Where they are going · Where we stand · Where we fit · How we win · Who to talk to · What to do next). Clicking a step opens its tab; the step of the open tab is highlighted. Scrolls sideways on phones.

C. THREE MOVES: header "Three moves for [Seller]" with "Ranked by fit, tagged by timing" on the right. Three cards: rank number, NOW (amber chip, filled dot) or NEXT (soft blue chip, hollow dot), title, paragraph, offer chips (accent) and partner chips (teal), and a link to its play. Then "Also in play:" and a teal banner with the most persuasive fact and a button to the relevant tab.

D. TAB BAR: sticky, scrolls sideways on small screens, real tabs (role="tablist", one panel visible at a time, arrow keys move between tabs, each tab deep-linkable by #id, the lead tab marked "Lead"). Each panel opens with "Step N · [eyebrow]", a question-style headline, one line of scope and a "Key takeaways" callout with 2 to 4 bullets, and ends with a dashed-rule "Draup data used:" footer.

E. TAB CONTENT AND VISUALS
1 Overview: snapshot prose; three-year revenue bars with EBITDA margin in the caption (no second axis); revenue by region (horizontal bars, region of focus in accent); revenue by segment (bars, or a stated gap); IT spend by category as paired bars (current solid, prior thin grey; seller-relevant categories in accent and bold); "What this means for [Seller]" callout.
2 Priorities & signals: priority cards (title, source chip, summary, tech chips, a bordered "[Seller] angle:" line, a lens tag where lens: true); quotes in pull-quote style (Newsreader italic, cite line, "confirm wording" where raw is false); signals timeline, newest first, with type filter buttons (All plus one per type, with counts) and a divider before "Earlier signals that define the opportunity".
3 Vendor landscape (services lead; tab 4 for a hybrid whose lead is product): four stat tiles (providers, active engagements, single-engagement providers, engagements per provider vs peer average); ranked provider bars (seller accent, incumbents amber, co-sell teal, captive grey) with a legend; the seller's footprint card (engagements, rank, relationship, workloads held, delivery locations, or "None" plus the nearest analog); relationship mix bars; workload fragmentation table (providers, engagements, top provider, top share, seller engagements, position chip); vendor heat grid (8 workloads x 8 providers, cell shade by count, the number in each cell, the seller column outlined in accent, tooltip per cell); three recommendation cards (Start where you hold work · Win the thin areas · Stay out of).
3 Install base & stack (product lead; tab 4 for a hybrid whose lead is services): stat tiles (seller products in use, High / Medium / Low, unconfirmed, stale dropped); unconfirmed products (conf_low) drawn with a dashed outline and "unconfirmed" in the tooltip, with a legend entry; install base matrix, one row per tier: tier name and note | seller products as pills with a usage square (High solid, Medium mid, Low pale, hollow "No index") and a tooltip with first and last evidence | other vendors' pills with developer; a dashed "Opportunity: no [Seller] product seen" pill where opportunity is true; share-of-tier bars (seller vs rival product counts, labelled as counts not seats); Defend / Expand / Enter cards; stale mappings listed in a caption; recent stack additions table (first seen, product, developer, category, flag chip).
4 Plays: fit map table with Fit pills (Strong solid accent, Good soft accent, Possible dashed outline, Low now grey); "From priority to play" flow diagram (inline SVG: priorities on the left, plays on the right, a curved line for each priority_ref, hover shows the source); five play cards (left: number, title, evidence chips, What Draup shows, a hiring sparkline from the play's series with total and peak month; right on the surface colour: Offer, Proof to bring, Partner route, a soft-accent First step box, Owners).
5 Competition & partners / Displacement & routes: rival table (where, strength chip, evidence, how to counter); partner bars ranked by engagements, coloured by position, plus partner cards with workload tags and why; the SHORT other-branch view (product seller: service providers as routes; services seller: none here, its stack goes in tab 9; hybrid: none, both branches have their own tabs); co-sell targets table with a teal header and the cosell_note.
6 Lens: radar chart of the five dimensions (inline SVG, 1 to 5 rings, labelled axes); overall score and verdict; one card per dimension (name, score out of 5, a score bar, evidence, source); the rule in a caption; findings cards; "What it means for [Seller]" callout.
7 SWOT: 2x2 grid (S and O in calm tones, W and T in heat tones), each point with an evidence line; then three cards: Lean into · Defend against · Avoid.
8 People: play filter buttons (All, Play 1 to 5); buyer cards with an initials avatar (circle, accent tint), name, title, function, tenure, location and play chips; leadership moves as a vertical timeline headed with exec_moves_window (Joined accent, Promoted green, Left amber; from → to; plays); open seats table; "How to sequence the room" callout. A caption says Draup shows no reporting lines.
9 Talent & GCC / Talent & tech roadmap: monthly postings area chart with a hover crosshair and tooltip; by function and by workload bars; by location bars (region in accent, with a legend); top skills as chips sized by count; captive or GCC notes; for a product seller, hiring-by-play small multiples (big number, sparkline, peak month); for a services seller, "Technology the work runs on" (short tier matrix) and stack additions; for a hybrid, hiring-by-play small multiples only (the stack sits in its own tab).
10 Peers: comparison table (target row highlighted; revenue, IT spend est., employees, GCCs, seller footprint, the peer measure) and a horizontal bar chart of the peer measure (target in accent, peer average as a labelled line); insight cards tagged with their play.
11 Action plan: three columns (Days 0-30, 31-60, 61-90), each action with what, then a small line: play · who · trigger. Footer: pipeline, CRM status, contract values and relationship history live in [Seller]'s CRM and are out of scope.
12 Method & sources: inputs table; how the seller type was decided; call count and date; Definitions (Fit rating, NOW / NEXT, rank vs tag, Usage index, Stale, Active engagements vs deal records, Engagements per provider, Draup estimates, Position tags, Keyword hiring series, Lens score, Region definition if set); Gaps and cautions (every meta.gaps line); Sources (seller pages with read dates, public sources); "Draup MCP tools called" in mono with a count per tool.

Charts, all tabs: inline SVG or CSS only; one y-axis per chart, never two; a legend whenever two or more series or colours carry meaning; values as text tokens, never in the series colour; thin bars with 4px rounded ends and a 2px gap; tooltips on hover (data-tip or SVG title) for every bar, cell, point and pill; recessive grid lines; every chart has an aria-label and a caption naming its source; tabular numbers; money shown as $M below 1,000 and $B above.

=== DESIGN SYSTEM (use exactly) ===
Fonts from Google Fonts: Archivo (variable width, 400 to 800) for display and body; IBM Plex Mono 400/500 for eyebrows, chips, labels, dates and sources; Newsreader italic for the thesis and quotes. System font fallbacks.
Light tokens: --bg #ecf0f3; --surface #fbfcfd; --surface-2 #e1e7ec; --ink #10171e; --ink-2 #364552; --muted #5b6a77; --rule #cfd8df; --grid #dde4ea; --accent #1f5f9e (seller); --accent-ink #164a7d; --accent-soft #dbe7f2; --part #22766c (partners); --part-soft #d5ebe7; --heat #a4560f (urgency, incumbents, risk); --heat-soft #f4e4cf; --good #2f7d4f; --good-soft #dcefe3; --idx-high #1f5f9e; --idx-med #7ea3c7; --idx-low #c3cfd9; --band #10233a; --band-ink #e8f0f7; --band-muted #9fb3c6; --band-line #2c4663.
Dark tokens (prefers-color-scheme: dark, and [data-theme="dark"]): --bg #0d1217; --surface #141b22; --surface-2 #1b242d; --ink #e5ecf2; --ink-2 #b6c3cf; --muted #8d9cab; --rule #29353f; --grid #212b35; --accent #5d9ad6; --accent-ink #8ab9e6; --accent-soft #17293a; --part #5cc0b2; --part-soft #14302c; --heat #e39b4c; --heat-soft #3a2a18; --good #6cc08f; --good-soft #16301f; --idx-high #5d9ad6; --idx-med #35587a; --idx-low #26313b; --band #0a1621; --band-ink #e5ecf2; --band-muted #8ea3b6; --band-line #1f3349.
Type: account name clamp(2.6rem, 7vw, 4.6rem), weight 800, font-stretch 72%, uppercase, line-height 0.92. Tab headlines 1.75rem, weight 750, stretch 80%. Eyebrows and chips: mono, 0.66 to 0.72rem, uppercase, letter-spacing 0.06 to 0.09em. Body 0.97rem, line-height 1.55.
Components: chips 3px radius; cards 6px radius, 1px rules; tables with mono uppercase headers on --surface-2 and horizontal scroll on small screens; focus rings in accent; respect prefers-reduced-motion.
Tone: plain, specific, numbers first. No em dashes. No marketing adjectives. Every section answers a question the account team would ask.

=== FINAL CHECK BEFORE YOU PUBLISH ===
- Every tab in the table above is present for this seller type (lens tab only with a lens; a hybrid has both branch tabs at full depth), the lead tab is the right one, and no short branch view appears twice.
- Every figure on the page is in the data block and traceable to a src on its own item or its block, and every count that could be pulled exactly was pulled exactly (including the 5 largest workloads).
- At most two NOW moves, each meeting the NOW test; ranks and tags explained in Definitions.
- Lens scores follow the stated rule; overall is the mean of the five.
- Region filters applied where the rules say, and the global-only data labelled.
- Gaps listed in Method; nothing invented.
- No em dashes; no demographic fields; no pronouns for people.
````

### Chat version

```text
Act as my sales research analyst. Use Draup for Sales for every fact.

INPUTS (edit these)
- Company: [website, e.g. fourthcoffee.com]
- What I sell: [one line, e.g. store technology and data platform services — skip if you ran the start-here prompt]
- Meeting with (optional): [name or title, e.g. CISO]
- Competitor (optional): [company or product, e.g. Snowflake; default: my saved competitors]

STEPS
1. Find [Company] by website (no match: retry once by name; show the match and score) and confirm it is the parent, not a subsidiary, brand or sister company; if unsure, ask me. Use Draup's exact name from then on.
2. Pull the profile and latest fiscal-year revenue, EBITDA and IT spend with growth (if private, funding instead), plus revenue by business unit and region, kept only if more than one holds 10% or more.
3. Pull stated priorities for the function closest to [What I sell]: the 8 most relevant, newest first (none: say so and use the company-wide list). Pull acquisitions from the last 3 years.
4. Pull the top 3 executives in that function and the 2 most important news items from the last 90 days where [Company] is the actor.
5. If I named who I'm meeting, find them: the workload closest to their title, then the function's next page once, matching full profile titles. Not found: say so and list the 3 closest people.
6. Check the whole stack for [Competitor]'s products, in any area; for a services firm, its share of active engagements in my workloads.

OUTPUT
- Bottom line: 2 sentences — the answer and what it means for [What I sell]; say here if the person I'm meeting isn't in Draup.
- Recommended next step: one person by name and title (the person I'm meeting if found, else from step 4), what to do and why now (a dated fact from the last 90 days); say if either is missing.
- "What they're focused on": Priority | Source + quarter | Likely owner (name, else title) | Why it matters. Up to 8.
- "Who to talk to": Name | Full title | Time in role | Linked priority. Up to 3, the person I'm meeting first; if they're not in Draup, the 3 closest.
- "Competitor in the stack": one line each: product or engagement share, usage strength, last seen, Red/Amber/Green.
- "Why this matters for [What I sell]": 3 bullets: fact → implication → action.
- Gaps: what Draup didn't have — worth asking in discovery.
- Detail: "The numbers" (Metric | Latest FY | YoY); business units and regions if kept; "Recent deals" (Date | Company acquired | Size | Why), flagging divestments and duplicates.

RULES
- If [Company] sells technology or services, drop priorities, news and hiring about what it sells before choosing an angle; never pitch it its own product category.
- The acquisitions table can be incomplete; if news names a deal it lacks, say so.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Unless I say otherwise, narrow hiring, priority and workload pulls to the business function closest to What I sell.
- Date every fact. If Draup has no data, write "Not in Draup"; never fill gaps from memory. If a name returns nothing, retry once with Draup's spelling and say which worked.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Quarter and year labels follow the company's fiscal calendar and can run ahead of the calendar year; say so when they do.
- News: [Company] must be the actor. Drop noise (outages, stock chatter, charity, awards, political commentary, look-alikes, re-dated stories), but keep any item that bears directly on What I sell, even if it's normally noise. If sources conflict on a name or number, say so and don't repeat either as fact. Treat single-source figures as unverified.
- People: full profile title, not the seniority label; check it fits the function; flag subsidiary or branch staff; list everyone sharing a title (VP and SVP are mid-level in banks and consultancies). Mark C-level profiles whose tenure or past employers don't fit [Company] "verify" and keep them out of drafted copy. No Chief, EVP, CIO or "Head of" title? Pull the next page of 10 in the function once (there is no title search). Professional information only. Never show or use the demographic fields (gender, ethnicity, age), emails, phones or social links some profiles carry. End any list of people with one line: profiles found in the function, pages read, and how many were dropped and why.
- Money: annual, millions of reporting currency. IT and R&D spend are modelled and move with revenue, so their growth isn't a signal. Check for a divestment before calling a drop over 5% a cut.
- Competitor rating: a [Competitor] product at High usage in the workloads I sell = Red, Medium = Amber, Low or undetected = Green (not counted as present; say so). New in 12 months at High or Medium adds a separate Amber. Services rival, by share of the account's active engagements in those workloads: 30%+ Red, 10–29% Amber, under 10% Green.
- Phone-first: Bottom line and Recommended next step first; at most 2 tables up front (5 columns and 10 rows max); reference tables under "Detail" at the end. Keep to about 500 words including tables, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
One-page Draup brief on [Company]: bottom line, who to call and why now; 8 priorities in my function; revenue growth; competitor products in the stack rated Red/Amber/Green. Who I'm meeting: if I name someone, profile that person, or the 3 closest if not in Draup. Competitors to rate: any I name, or my saved competitors if I name none.
```

### Follow-ups

- Now run “Buying committee map” for [Business function].
- Which of these priorities have the most hiring behind them?
- Is their budget growing or shrinking? Show the 3-year trend.
- Turn play 1 into a 90-word email to the first owner named on its play card.

### Tips

- Give the company name: the interactive page searches by name and uses the website only to confirm the match (the chat version starts from the website). For a conglomerate, say which parent you mean.
- Fill in FOCUS OFFERINGS and SELLER OFFERING PAGES: the plays use your exact offering names, and a proof point appears only when Claude can read its source.
- Set FOCUS LENS when the meeting has one theme (AI readiness, Cost takeout, Financial opportunity, Tech roadmap) to add a scored lens tab; leave it blank for a balanced dossier.
- Add your main competitor (chat version), or save it with “Tell your AI about you”: finding it, or its absence, in the stack is often the most useful line.

## Earnings call readout

- **id:** `research-earnings-call-readout`
- **What you get:** A quarter-by-quarter readout of stated priorities, cost programmes, investment themes and quotable lines, mapped to your offerings.
- **Use it when:** What did leadership tell investors this quarter, and what does it mean for us? Turns hours of transcripts into the client's own words, tied to what you sell, ready for the next conversation.
- **Team and stage:** Sales › Account research; AM & CS › QBR / EBR
- **Format:** Interactive page (Claude with artifacts)
- **Best for:** Account Executive, SDR / BDR, Presales & Solutions, Services, SI & Staffing Seller, Account & Customer Success Manager
- **Time:** 35–55 Draup calls
- **Inputs:** fill in the INPUTS (edit these) block at the top of the prompt.

### Detailed prompt (interactive page)

Run this in Claude with artifacts turned on, or where you can save a self-contained .html file. Otherwise use the chat version or the quick version.

````text
You are a senior account strategist preparing an earnings call readout for a sales team. Build it from Draup data (through the Draup for Sales MCP connector) only. Work through every phase below, collect the results into ONE JSON data block, check every quote against its transcript, then render ONE self-contained HTML page (an artifact where your environment supports one) that follows the page spec and design system exactly. The page tells one story; every tab answers one step of it.

INPUTS (edit these)
- ACCOUNT: [A listed company: name, ticker or website, e.g. Brantmoor Motors or BRMR]
- SELLER (your company): [Your company name]
- SELLER TYPE (optional): [Services / Product. Blank = decided from Draup.]
- QUARTERS (optional): [How many earnings calls to read, 4 to 8. Blank = 4, the latest four.]
- FOCUS THEME (optional): [e.g. AI, cost takeout, supply chain, cloud. Blank = the themes the calls themselves lead with.]
- FOCUS OFFERINGS (optional): [The 3 to 8 products or services you most want to sell here. Blank = derive from Draup.]
- RUN DATE (optional): [Blank = today's date]

RUN DATE AND TOOL NAMES: if RUN DATE is blank or still shows the placeholder, use today's date. This prompt names Draup for Sales connector tools as they are listed at the time of writing. Connector versions can name a tool a little differently (with or without a _v3 ending, or with the words in another order, e.g. deals_get_landing_data and get_deals_landing_data). If a named tool is not in your connector, use the tool whose name and description return the same data, and add one line to the page's method notes (or its gaps list, if the page has no method notes) saying which tool you used instead. If no tool returns that data, say so on the page and carry on. Some Draup tools always read up to today whatever dates you pass (hiring timelines, tech stack trends): if RUN DATE is in the past, say so on the page.

=== THE STORY AND THE TABS ===
The page reads as one argument: what they said, whether the money backs it, where we fit, what we do. A story rail under the masthead shows the steps; each tab carries its step number and is deep-linkable by its #id.
| # | Tab (#id) | Question it answers | Main visual |
| 1 | Overview (#overview) | Who is talking, how big they are, the three things leadership kept saying | Revenue by year with the forecast, segment and region bars, three headline message cards |
| 2 | Quarter by quarter (#quarters) | What each call said, in order | Quarter cards (headline numbers, tone, one quote) and a tone line across quarters |
| 3 | Theme heat map (#themes) | Which topics rose, held or faded | Themes x quarters grid scored 0 to 3; Draup priorities by quarter; new, rising and fading lists |
| 4 | Money vs words (#money) | Does the money back up the talk | Said vs reported table with a flag per row; IT spend by category; hiring trend with the theme share and call dates marked |
| 5 | Cost & investment (#programmes) | What they are cutting and what they are funding | Two columns of programmes, each with the quarters it came up in and one quote |
| 6 | Quote wall (#quotes) | What exactly they said | Quote cards with theme and quarter filters |
| 7 | Analyst pressure (#analysts) | What the street pushed on | Question topics by count; questions with the firm and the gist of the answer |
| 8 | For [Seller] (#seller) | Where the seller fits | Theme to offering map; then the vendor landscape (services) or install base vs rivals (product) |
| 9 | Since the last call (#since) | What changed after the latest call | Dated signal timeline |
| 10 | Plays & talking points (#plays) | What to do and what to say | Three plays with a "why now" quote, a 30/60/90 plan, five talking points that quote leadership back |
| ref | Method & sources (#method) | How it was built | Inputs, transcripts read, every Draup call, gaps |

Weighting rule. SERVICES seller: tab 5 is titled "Cost & investment" and shows cost programmes first; tab 8 leads with the vendor landscape (the seller's rank, engagements and workload mix at the account); plays lean on cost programmes and vendor consolidation. PRODUCT seller: tab 5 is titled "Investment & cost" and shows investment themes first; tab 8 leads with the install base (the seller's products at the account with usage index and last evidence, beside rival products); plays lean on investment themes, new capacity and new products. Never drop a tab because data is thin; show what Draup returned and say what is missing.

=== PHASE 0: RESOLVE, CHECK IT IS LISTED, CLASSIFY ===
1. Resolve both companies with get_account_id (type "universe"). Search by name first; use the ticker or domain only to confirm. If several matches come back, pick the listed parent and say which in Method. Keep the exact names get_account_id returns; filters later need them.
2. Listed-company check. Call get_account_details_v3 on the account. For account.ticker, call get_universe_companies_v3 {"view_name":"About Company","pagination":{"limit":3,"offset":0,"sortBy":"revenue","sortType":"DESC nulls last"},"response_data":{"companies":{"or":["<account exact name>"]}}} and read stock_ticker from the row whose account_id is the account; if none, null plus a gap. Then find its earnings calls: call account_transcripts_v3 {"id":<account id>}, which lists the calls Draup holds (id, title, released_at), newest first. If that list comes back empty, call get_transcripts_copilot_data {"account_id":<account id>,"query":"latest earnings call: outlook, strategy and results"}: its source metadata lists the quarter and year of every call it drew on, and its excerpts are headed "Quarter: Q1 Year: 2027". To find older quarters, step back one quarter at a time with a query naming it ("<quarter> <year> earnings call: prepared remarks"); stop after two misses in a row. Stop here and post ONLY the message below, with no page, if EITHER is true: get_account_details_v3 returns account_type "Private", OR neither tool finds a call after one retry with the account's other Draup name or its parent.
   Fallback message: "[Account] has no earnings call transcripts in Draup, which usually means it is privately held or listed under a parent. An earnings call readout needs public calls. Two options: name the listed parent (for example [parent, if Draup returned one]) and I will build the readout on it, or run the Account dossier prompt, which covers private companies from Draup's financials, priorities, signals and sourcing data."
   If Draup returns no parent company, leave out the first option and its example, so the message offers only the Account dossier prompt.
   If transcripts exist but fewer than QUARTERS, continue with what exists and say so on the masthead slug ("3 calls in Draup") and in gaps.
3. Seller type (skip if given). Call get_deals_service_provider_v3 with response_data {"service_providers": {"OR": ["<seller exact name>"]}} and read only the row whose key is the seller's exact Draup name (an empty result, {}, counts as 0 deal records); call get_account_key_solution_offerings_v3 on the seller id and read accounts_using for its top named product (skip "(Generic Product)" entries). Apply these tests in order and stop at the first that fits: (a) 1,000 or more deal records and the top product used by fewer than 1,000 accounts = SERVICES; (b) the top product used by 1,000 or more accounts and fewer than 1,000 deal records = PRODUCT; (c) otherwise, if one count is more than 10 times the other, the larger one decides; (d) otherwise use SERVICES when the seller's get_account_details_v3 description is services-led, PRODUCT when it is product-led, and say so. Write the decision and both numbers in meta.seller_type_reason, in one plain sentence.

=== PHASE 1: THE CALLS (the spine of the readout) ===
1. Take the latest QUARTERS calls, oldest first. Read each one with get_transcripts_copilot_data {"account_id":<account id>,"query":"<quarter> <year> earnings call: <topic>"}, naming the quarter in every query. Run 3 queries per call on different topics, one of them analyst questions and answers, and add another only while the previous one returned new text. Topics: prepared remarks and results; guidance and outlook; cost, restructuring and savings; investment, capacity, products and acquisitions; technology, digital and AI (and FOCUS THEME, if given); analyst questions and answers. Save every excerpt exactly as returned, under the quarter heading it came with, in one file (or one saved block) per quarter. If you can run code, write the excerpts to files with code straight away. Where a result cannot be saved by code, copy it into the file in full once, quote only from that copy, and confirm each headline message or play quote with a second query that returns the same passage. Naming a quarter does not restrict results: file each excerpt by its own quarter header and drop only quarters outside the window.
   Draup returns verbatim passages, not the whole call: write the readout from the saved excerpts only, and say in gaps that each call was read in excerpts. The chunk's own "date" field is the day of the query, not the call date: take each call's release date and title from the account_transcripts_v3 list; where the list gave none, show the quarter only, set meta.last_call to null and say so in gaps. Speaker names stand on their own lines before each passage, and the opening remarks name the participants and their roles: keep the named speakers with roles. Fiscal years differ from calendar years (a fiscal Q1 2027 can fall in calendar 2026): keep the quarter label as Draup gives it.
2. Read every saved excerpt for each call, prepared remarks and Q&A. For each call record:
   - 3 to 5 headline numbers stated on the call (label and value as said, e.g. "Revenue $21.7B", "Backlog $78B").
   - A two- or three-sentence summary of what changed since the previous call.
   - Tone, an integer from -2 (defensive) to +2 (upbeat), with the one line that drove the score (tone_why).
   - The one quote that best carries the quarter.
3. Themes. Pick 10 to 16 themes that run through the calls (FOCUS THEME, if given, is always one). Score each theme per quarter: 0 not mentioned, 1 passing mention, 2 discussed, 3 a headline message (prepared remarks lead or repeated in Q&A). Give a one-line evidence note per cell and a one-line overall note per theme ("Winding down; savings fund growth"). Mark seller: true where the theme touches the seller's offerings. Then sort themes into three lists: new (first appears in the latest two calls), rising (score up by 2 or more across the window), fading (score down by 2 or more). An empty list is fine; leave it as [] and the page shows "None in this window".
4. Headline messages. The three things leadership kept saying, each with a title, a two-sentence body, the quarters it appeared in, one verified quote and one line on what it means for the seller.
5. Cost and investment programmes. Cost: named savings targets, restructuring, headcount or vendor moves, in-sourcing, footprint cuts. Investment: capacity, new products, platforms, acquisitions, digital and AI programmes. Each item gets the quarters it came up in, a one-line detail with its figure, and one verified quote.
6. Quote wall: 18 to 30 verified quotes, each with speaker, role, quarter, 1 or 2 theme tags and a "use" note (e.g. "Open with this", "Use in the cost conversation", "Handle with care").
7. Analyst Q&A. List every analyst question with the quarter, the analyst's firm, the question in one line and the gist of the answer in one line (your words, not quotes). Group them into up to 10 topics with counts (if fewer than 6 questions come back, list them as they are and add a gap); mark seller: true on topics that touch the seller's offerings.
8. Priorities. Draup's transcript detail often carries an empty quarterly_priorities field. Use get_account_priorities_v3 instead (limit 50, page with offset), keep the rows whose source_type list contains "Transcript" and stop at the first page with none, and group them by source_quarter (Draup writes it as "2026-Q3"; show it as "Q3 2026"). For each: quarter, priority name, business function, and the linked providers (services seller) or linked tech (product seller). Mark seller: true where the seller or its products are linked. If a quarter in the window has no tagged priorities, say so in gaps.

=== PHASE 2: THE MONEY (does it back up the talk) ===
- accounts_financials_revenue_rnd_timelines_v3: revenue (and R&D and IT spend where given) for the last 3 fiscal years, oldest first. get_account_financials_v3 for growth and margin. accounts_financials_forecast_v3 for the next year's revenue forecast (a Draup forecast; label it so).
- get_revenue_by_business_v3 for segment revenue, and accounts_financials_revenue_by_region_post_v3 for region revenue, latest fiscal year, with shares. Segments may have been recast during the window; if a segment named on the calls does not exist in Draup, say so and take segment figures from the calls, labelled as call figures. Region rows may not add up to the total; show the rows as returned and note the difference.
- accounts_financials_revenue_by_it_spend_v3: IT spend by category, current vs prior year, as Draup estimates. Mark the categories relevant to the seller. These estimates lag what was said on recent calls; when a call states a spending move the estimate does not yet show, say "not visible in Draup yet" rather than calling it a contradiction.
- accounts_get_account_annual_reports_v3 when a call refers to an annual target you need to confirm.
- Said vs reported table, 5 to 8 rows: a metric, what leadership said (guidance or target, with the quarter), what was reported (a later call or a Draup figure, with the source), a flag from this list only: "Beat", "On track", "Behind plan", "Missed", "Target raised", "Target cut", "Target dropped", "Not visible in Draup yet", "Too early to tell", and ok: true (Beat, On track, Target raised), false (Behind plan, Missed, Target cut, Target dropped) or null (the last two).
- Hiring check: talent_demand_visualize_job_post_ym_v3 for 12 to 24 months of all postings (rows come back sorted by count; re-sort by month), and once more filtered by a keyword set for the lead theme (FOCUS THEME, or the theme with the highest latest score). Use 4 to 8 multi-word phrases (e.g. "software defined vehicle", "machine learning engineer"), never a single generic word such as "software", "data" or "cloud". If the theme series comes back at more than half of all postings, the set is too broad: narrow it once and keep the narrower series. Write the keyword set in jobs_label and jobs_note. Mark each call's month on the chart; leave the marks out when no release dates are known. Treat the latest month as partial.

=== PHASE 3: WHERE THE SELLER FITS ===
- Theme to offering map, 5 to 7 rows: the quarter, the theme as leadership put it, the Draup evidence behind it, the seller offering that answers it (an exact name from get_account_key_solution_offerings_v3 or FOCUS OFFERINGS; a broad service line with no Draup name is written as a service line, e.g. "Engineering services", not dressed as a product), why it fits (with the seller's current position at the account), and fit: strong (a headline theme plus a direct answer plus an existing position), good (two of the three) or possible (one).
- SERVICES branch (lead for a services seller):
  - get_deals_service_provider_v3 with response_data {"customers": {"or": ["<account exact name>"]}}: deal records by provider at the account. Keep the top 12 and the seller's row, with rank.
  - get_outsourcing_engagement_details_v3 on the account with response_data {"vendor_accounts": {"OR": ["<seller exact name>"]}}: the seller's relationship type and workload mix. get_outsourcing_summary_v3 for total engagements and active providers.
  - get_deals_workloads_v3 three ways: the seller at the account (customers + service_providers filters); the seller across the account's vertical (service_providers + primary_verticals = the account's primary_vertical from get_account_details_v3; put that vertical's short name in landscape.vertical); and the account's total per workload (customers filter). The account total returns the top 50 workloads only; for a seller workload missing from it, call once more with a workloads filter, or show null and say so. Mark the workloads most exposed to what the calls said (e.g. in-sourcing, vendor cuts).
  - The provider list can mix IT services firms with agencies, staffing firms and consultancies. Keep Draup's ranking, but in landscape.sub also give the seller's rank among comparable providers (e.g. "#19 overall, #8 among IT and engineering services firms") and name the comparable peers ahead of it.
  - Deal records and engagements are different measures; say which each figure is.
- PRODUCT branch (lead for a product seller):
  - get_account_key_solution_offerings_v3 on the seller for its product names.
  - get_account_tech_stack_products_v3 on the account filtered by tech_stack_developer_companies = the seller (its unquoted name first, then the exact quoted developer-name variants it reveals), then for the 3 to 5 main rival developers. Page through each. Keep product, category, usage index (High / Medium / Low), last evidence date. Before any count, merge names that are one product (one name is the other plus the developer's name), and say so in Method through meta.gaps.
  - Group products into 4 to 7 areas by what they do (e.g. CAD, PLM, simulation, service parts, IoT), each with the seller's products and rival products side by side and a one-line note. Products with last evidence more than 12 months before RUN DATE are stale: leave them out of counts and list them in gaps. A rival that shows only as tech Draup links to priorities, with no usage index, is shown with index "n/a" and that note.
  - Count how many transcript priorities link the seller's tech; each priority shows only its top 6 tech, so the stat note calls the count a floor.
- Always give three stats for the branch (e.g. the seller's engagements and rank; or the seller's products at High usage, tracked in total, and priorities linked to its tech).

=== PHASE 4: SINCE THE LAST CALL ===
get_account_signals_v3 on the account, from the latest call's release date to RUN DATE (dates are capture dates). With no release date, start about three weeks after the latest fiscal quarter end as Draup labels it (60 days before RUN DATE if unclear) and say so in gaps. Page with limit 50 and offset until the window is covered. For a large account whose pages fill with a few days of news, filter by categories (Deals and Partnerships, Center Setup and Expansion, Executive Movement, New Product Development and Product Launch, Fundraise and Investments, Mergers and Acquisitions) and page that instead; say in gaps which span was read without the filter. Allow up to 4 signals calls. Keep 6 to 14 signals, newest first, each with date, a one-line headline in your words, source and a short tag. Remove name collisions and generic market commentary. Mark claims as claims ("reported", "planned").

=== PHASE 5: PLAYS AND TALKING POINTS ===
1. Three plays, ranked. Each: a title, 3 steps ("what"), a "why now" paragraph with figures, one verified quote that makes the case, the offerings, and one concrete first step this month. Services plays lead with cost programmes; product plays lead with investment themes.
2. A 30/60/90 plan: 3 to 4 actions per window, each naming who and the trigger.
3. Five talking points. Each starts from something leadership said on the record, quotes a short verified phrase, and turns it into the seller's line. Give the speaker, role and quarter as the source.
4. Masthead: a 1 or 2 sentence thesis; six KPIs (label, value, note with source), typically latest-year revenue, the revenue forecast, the call figure that mattered most (backlog, savings target, guidance), one segment or programme figure, and the seller's position (engagements and rank, or products at High usage); and a one-line banner with the single most persuasive fact.

=== QUOTE RULES (check before you render) ===
- Every quote is copied verbatim from the excerpts you saved for that quarter. Keep the transcript's own wording, including its transcription errors; never tidy, merge or shorten a quote with an ellipsis. If a quote is too long, pick a shorter sentence.
- Before rendering, check every quote object (headline messages, quarter quotes, programmes, quote wall, plays) against the saved excerpts of ITS OWN quarter: normalise whitespace and straight vs curly quote marks, then the quote must appear as an exact substring. If you can run code, do this with a script and record the counts (checked, failed). If you cannot, compare each quote against the text by eye, character by character.
- Short phrases inside your own prose that sit in curly quotes (“…”), such as a talking point or a play's "why now", are quotes too: each must appear in some transcript in the window.
- Never put curly quotes around Draup field values, priority names or your own paraphrase; only around words a speaker said.
- A quote that fails the check is fixed from the saved excerpts or removed. Nothing ships with a failed check. Record "quotes checked N, failed 0" in meta.gaps or Method.
- Name speakers as the transcript does, with the role at the time of that call (e.g. "incoming CFO"). If the transcript header spells a name differently from the speaker turns, use one form consistently. Don't use pronouns for people.

=== DATA RULES AND GAPS ===
- Every number carries its unit, period and source (the call and quarter, or the Draup tool). Money in USD millions in the data block; the page shows $M below 1,000 and $B above.
- Theme intensity (0 to 3) and tone (-2 to +2) are your readings of the transcripts, not Draup fields. The page says so on the tabs that show them and in Method.
- Separate what leadership said from what Draup measures; flag analyst framing that is not company guidance.
- If a tool errors or returns nothing, try once with a different filter or spelling, then record the gap. Never fill a gap with a guess: use null or [] and add a plain line to meta.gaps ("Draup returned no EBITDA series for this account"). Show the gap in place on the page as well as in Method.
- Do not invent pipeline, CRM status, contract values or relationship history; they live in the seller's CRM.
- No em dashes anywhere. No marketing adjectives. Plain, specific, numbers first.
- Call budget: about 35 to 55 Draup calls for four quarters (3 to resolve, 1 to 3 to find the calls or 1 to 5 when account_transcripts_v3 is empty, 3 to 6 excerpt queries per call, 1 to 2 priorities pages, 6 to 7 financials, 2 to 3 hiring, 3 to 7 seller fit, 1 to 4 signals, retries). accounts_get_account_annual_reports_v3 is the first call to drop when the budget is tight; say so in gaps. Record every call in meta.calls.

=== DATA BLOCK ===
Collect everything into one JSON object before rendering. Quarter labels like "Q3 2026" everywhere. Text fields may use **bold** for figures.
Types: every money value is a number in USD millions (187267, not "$187.3B"); account.workforce, financials.fy, forecast.year and it_year are plain numbers (169000, 2025); years[].fy is a label ("FY2025"); quarters[].tone is an integer -2 to 2; themes.rows[].scores are integers 0 to 3, one per quarter in window order; share and growth are percentages as numbers (65.45, not 0.6545). Only kpis, headline and said/got cells hold formatted strings like "$10.5B".
{
 "meta": {"seller","seller_id","seller_type":"Services|Product","seller_type_reason","target","target_id","window":"Q4 2025 to Q3 2026","date","last_call":"ISO date of the latest call, or null","transcripts":[{"q","title","released","speakers"}],"gaps":[],"calls":[{"tool","args","note"}]},
 "account": {"name","short","ticker","hq","workforce"},
 "thesis": "1-2 sentences",
 "kpis": [6 x {"l","v","n"}],
 "messages": [3 x {"title","body","quote":{"text","speaker","role","q"},"quarters":[],"for_seller"}],
 "banner": "one line",
 "snapshot": ["2-4 short paragraphs for the Overview"],
 "tabs_text": {"overview":[],"quarters":[],"themes":[],"money":[],"programmes":[],"analysts":[],"seller":[],"since":[]},   (2 to 4 key-takeaway bullets per tab)
 "financials": {"years":[3 x {"fy","revenue"}],"forecast":{"year","revenue"},"years_src","margin_note","fy","by_business":[{"name","value","share","growth","hot":bool}],"business_src","by_region":[{"name","value","share","prior"}],"region_src","it_cats":[{"name","cur","prior","rel":bool}],"it_year","it_note"},
 "quarters": [{"q","date","tone","tone_why","headline":[{"l","v"}],"summary","quote":{"text","speaker","role","q"},"speakers"}],
 "themes": {"rows":[{"name","scores":[one 0-3 per quarter],"evidence":[one line per quarter],"note","seller":bool}],"priorities":[{"q","name","fn","providers":[],"seller":bool}],"shift":{"new":[],"rising":[],"fading":[]}},
 "money": {"vs":[{"m","said","said_src","got","got_src","flag","ok":true|false|null}],"jobs":[["MM-YYYY",count]],"jobs_theme":[["MM-YYYY",count]],"jobs_label","jobs_note","marks":[["MM-YYYY","Q3 26"]]},
 "programmes": {"cost":[{"name","quarters":[],"detail","quote":{...}}],"invest":[same]},
 "quotes": [{"text","speaker","role","q","themes":[],"use"}],
 "analysts": {"topics":[{"topic","count","seller":bool}],"questions":[{"q","firm","question","answer"}]},
 "seller": {"map":[{"q","theme","evidence","offer","why","fit":"strong|good|possible"}],
            "landscape": (services) {"vertical","measure":"Deal records by provider","sub","providers":[["name",count,"tier and mix"]],"src","workloads":[["workload",seller_at_account,seller_in_vertical,account_total,exposed:bool]],"wsrc","stats":[3 x {"v","l","n"}]},
            "install": (product) {"sub","rows":[{"area","note","ours":[{"product","index","cat","last"}],"rivals":[same]}],"src","stats":[3 x {"v","l","n"}]}},
 "since": [["ISO date","headline","source","tag"]],
 "plays": [3 x {"title","what":[3],"why","quote":{...},"offers":[],"first"}],
 "plan": {"d30":[],"d60":[],"d90":[]},
 "talking_points": [5 x {"line","src"}]
}
Missing data = null or [] plus a line in meta.gaps.

=== RENDERING ===
Write the page yourself: put the JSON in <script id="data" type="application/json"> and draw every panel from it with plain JavaScript (no external chart or UI libraries), so the numbers on the page are exactly the numbers in the data.

=== PAGE SPEC ===
Title "[Account] Earnings Readout". Max content width 1200px; works from 360px; light and dark mode; if asked for a file, write the same HTML to disk.
A. MASTHEAD (dark band, always above the tabs): slug line in mono caps "Earnings call readout · [Seller] · services seller|product seller · [window] · [date]"; account name very large, uppercase, condensed; role line (ticker · HQ · workforce); thesis in italic serif; six KPI tiles (label / big value / note with source); three headline message cards (title, body, quote with speaker and quarter, quarter chips, "For [Seller]" line); the banner.
B. STORY RAIL: the ten steps; clicking one opens its tab; the open step is highlighted; scrolls sideways on phones.
C. TAB BAR: sticky, real tabs (role="tablist", one panel visible at a time, arrow keys move between tabs, each tab deep-linkable by #id). Each panel opens with "Step N · [eyebrow]", a question-style headline, one line of scope and a Key takeaways callout from tabs_text, and ends with a dashed-rule "Draup data used:" footer.
D. TAB CONTENT
1 Overview: snapshot prose; revenue bars by year plus the forecast bar (hatched, labelled "forecast"); segment bars (hot segments in accent); region bars with the prior year in the note.
2 Quarter by quarter: tone line across quarters (-2 to +2, points with a tooltip showing tone_why); one card per quarter: quarter and date, tone dial, headline numbers, summary, the quote, speakers.
3 Theme heat map: grid of themes x quarters, cells shaded 0 to 3 with the number in each cell and the evidence line as a tooltip; seller-relevant themes marked; a caption saying scores are readings; the priorities table (quarter, priority, function, providers or tech); new, rising and fading lists.
4 Money vs words: said vs reported table with a coloured flag (ok true green, false amber, null grey); IT spend by category as paired bars (current solid, prior thin; seller-relevant in accent); hiring chart of all postings and theme postings with call months marked by dashed lines and a legend.
5 Cost & investment (Investment & cost for product sellers): two columns of programme cards with quarter squares (filled where it came up), detail and quote.
6 Quote wall: filter buttons by theme and by quarter, with counts; cards with the quote in serif italic, speaker, role, quarter, theme chips and the use note.
7 Analyst pressure: topic bars by count (seller-relevant in heat colour); question cards with quarter, firm, question and answer gist.
8 For [Seller]: theme to offering map (left "they said", arrow, right "[Seller] answer" with a fit pill); then the services landscape (provider bars titled with the measure they show, deal records or engagements, never one labelled as the other, with the seller in accent, the workload table with exposed rows highlighted, three stats) or the product install base (one row per area: seller product pills and rival pills with a usage square, High solid, Medium mid, Low pale, and last evidence on hover; a legend; three stats).
9 Since the last call: vertical timeline, newest first.
10 Plays & talking points: three play cards (left: number, title, steps; right: why now, quote, offering chips, a First step box); 30/60/90 columns; numbered talking points with their source.
ref Method & sources: inputs; seller type and why; theme and tone are readings; transcripts read (quarter, release date, speakers); quote check result; every Draup tool called with counts; every meta.gaps line.
Charts, all tabs: inline SVG or CSS only; a legend whenever two or more series or colours carry meaning; tooltips on every bar, cell and point; every chart has an aria-label and a caption naming its source; tabular numbers.

=== DESIGN SYSTEM (use exactly) ===
Use the Draup account dossier design system: Archivo (display and body), IBM Plex Mono (eyebrows, chips, labels, dates, sources), Newsreader italic (thesis and quotes), with system fallbacks.
Light tokens: --bg #ecf0f3; --surface #fbfcfd; --surface-2 #e1e7ec; --ink #10171e; --ink-2 #364552; --muted #5b6a77; --rule #cfd8df; --grid #dde4ea; --accent #1f5f9e (seller); --accent-ink #164a7d; --accent-soft #dbe7f2; --part #22766c; --part-soft #d5ebe7; --heat #a4560f; --heat-soft #f4e4cf; --good #2f7d4f; --good-soft #dcefe3; --idx-high #1f5f9e; --idx-med #7ea3c7; --idx-low #c3cfd9; --band #10233a; --band-ink #e8f0f7; --band-muted #9fb3c6; --band-line #2c4663.
Dark tokens (prefers-color-scheme: dark, and [data-theme="dark"]): --bg #0d1217; --surface #141b22; --surface-2 #1b242d; --ink #e5ecf2; --ink-2 #b6c3cf; --muted #8d9cab; --rule #29353f; --grid #212b35; --accent #5d9ad6; --accent-ink #8ab9e6; --accent-soft #17293a; --part #5cc0b2; --part-soft #14302c; --heat #e39b4c; --heat-soft #3a2a18; --good #6cc08f; --good-soft #16301f; --idx-high #5d9ad6; --idx-med #35587a; --idx-low #26313b; --band #0a1621; --band-ink #e5ecf2; --band-muted #8ea3b6; --band-line #1f3349.
Type: account name clamp(2.6rem, 7vw, 4.6rem), weight 800, font-stretch 72%, uppercase. Tab headlines 1.75rem, weight 750. Eyebrows and chips: mono, 0.66 to 0.72rem, uppercase, letter-spacing 0.06 to 0.09em. Body 0.97rem, line-height 1.55. Chips 3px radius; cards 6px radius with 1px rules; tables with mono uppercase headers on --surface-2 and horizontal scroll on small screens; respect prefers-reduced-motion.

=== FINAL CHECK BEFORE YOU PUBLISH ===
- The account passed the listed-company check; if not, only the fallback message was sent.
- Every tab is present; tab 5's order and tab 8's lead view match the seller type.
- Every quote passed the transcript check for its own quarter, and every curly-quoted phrase appears in a transcript. Record the counts.
- Theme scores and tone are labelled as readings; heat map scores have one value per quarter.
- Every figure on the page is in the data block with a source; every gap is in meta.gaps and shown in place.
- No em dashes; no pronouns for people; nothing invented.
````

### Chat version

```text
Act as my financial analyst for a sales team. Use Draup for Sales for every fact.

INPUTS (edit these)
- Company: [website, e.g. wideworldimporters.com]
- What I sell: [one line, e.g. store and supply-chain technology modernisation — skip if you ran the start-here prompt]

STEPS
1. Find [Company] by website (no match: retry once by name; show the match and score) and confirm it is the parent, not a subsidiary, brand or sister company; if unsure, ask me. Use Draup's exact name from then on.
2. List the earnings-call transcripts, newest first, and open the most recent analyst call. If the newest is a press call, use the latest analyst call and say so.
3. Note each executive's title from the introductions.
4. Extract every number an executive states: results, guidance, targets, capital spending, technology investment, site counts, headcount, AI or digital metrics, savings programmes.
5. Pull the top 3 executives in the business function closest to [What I sell] (full title, time in role) and the most important news item from the last 90 days where [Company] is the actor, for the next step.

OUTPUT
- Bottom line: 2 sentences — the answer and what it means for [What I sell].
- Recommended next step: one person by name and title (from step 5), what to do (call, email, intro, meeting) and why now (a dated fact from the last 90 days); say if either is missing.
- Header: call date, the company's own name for the period, Draup's quarter label in brackets.
- "Numbers that matter for [What I sell]": Number | Period it refers to | Speaker | Question it opens. Exactly 3.
- Gaps: what Draup didn't have — worth asking in discovery.
- Detail: "Everything they said", grouped as Guidance / Investment and capex / Operating KPIs / Technology, AI and digital: Metric | Value | Period | Actual, guidance or target | Speaker. Up to 15 rows, then offer the rest.

RULES
- Executives only; skip numbers that appear only in analysts' questions.
- Keep units and currency as stated ("$5 billion to $6 billion", "about 6%"). Don't round or convert unless I ask.
- Separate the period a number refers to from the call's quarter. Mark raised or lowered only if the speaker compares with earlier guidance.
- No transcript: say so and suggest the filing fallback in the "Their leaders' own words" prompt.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Date every fact. If Draup has no data, write "Not in Draup"; never fill gaps from memory. If a name returns nothing, retry once with Draup's spelling and say which worked.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Quarter and year labels follow the company's fiscal calendar and can run ahead of the calendar year; say so when they do.
- News: [Company] must be the actor. Drop noise (outages, stock chatter, charity, awards, political commentary, look-alikes, re-dated stories), but keep any item that bears directly on What I sell, even if it's normally noise. If sources conflict on a name or number, say so and don't repeat either as fact. Treat single-source figures as unverified.
- People: full profile title, not the seniority label; check it fits the function; flag subsidiary or branch staff; list everyone sharing a title (VP and SVP are mid-level in banks and consultancies). Mark C-level profiles whose tenure or past employers don't fit [Company] "verify" and keep them out of drafted copy. No Chief, EVP, CIO or "Head of" title? Pull the next page of 10 in the function once (there is no title search). Professional information only. End any list of people with one line: profiles found in the function, pages read, and how many were dropped and why.
- Phone-first: Bottom line and Recommended next step first; at most 2 tables up front (5 columns and 10 rows max); reference tables under "Detail" at the end. Keep to about 450 words including tables, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
From [Company]'s latest earnings call: bottom line and who to raise it with, then the 3 numbers that matter for [What I sell], each with period, speaker and a question to ask.
```

### Follow-ups

- Which analyst question should we be ready for in our next meeting, and what is our answer?
- Build a one-slide business case from the strongest number or play, quoting their own guidance word for word.
- Which of these ties to a stated priority in Draup?

### Tips

- Their own guidance is the strongest anchor for a business case. Quote it rather than analyst estimates.
- Analyst calls carry the most guidance. If the newest transcript is a press or investor-day call, ask for the latest analyst call instead.

## 10-minute pre-call snapshot

- **id:** `research-precall-snapshot`
- **What you get:** Bottom line and who to contact first, then five lobby-length bullets: who they are, what just happened, where hiring in your function is moving, the priority closest to your offer, and one question to ask.
- **Use it when:** You have a call in 10 minutes, including when you only know who you're meeting by title. Use “Account dossier” instead when you have 30 minutes or need the numbers and a competitor check.
- **Team and stage:** Sales › Discovery & meetings
- **Format:** Chat answer (any AI)
- **Best for:** Account Executive, SDR / BDR, Account & Customer Success Manager, Presales & Solutions
- **Time:** 1–2 min
- **Inputs:** Company (e.g. proseware.com); What I sell (e.g. application modernisation and cloud migration services); Meeting with (optional) (e.g. a name or a title, e.g. CISO or VP Global IT)

### Detailed prompt

```text
Act as my pre-call research assistant. Use Draup for Sales for every fact.

INPUTS (edit these)
- Company: [website, e.g. proseware.com]
- What I sell: [one line, e.g. application modernisation and cloud migration services — skip if you ran the start-here prompt]
- Meeting with (optional): [name or title, e.g. CISO or VP Global IT]

STEPS
1. Find [Company] by website (no match: retry once by name; show the match and score) and confirm it is the parent, not a subsidiary, brand or sister company; if unsure, ask me. Use Draup's exact name from then on.
2. Pull the profile: what they do, workforce, latest revenue and its fiscal year.
3. Pull the top news from the last 90 days where [Company] is the actor.
4. Pull the top 3 workloads (types of work) trending up in 12-month hiring in the business function closest to [What I sell] (e.g. IT); if none is rising, show that function's top 3 by postings with their trend.
5. Pull stated priorities for that function and pick the one closest to [What I sell], preferring the function of the person I'm meeting.
6. Pull the top 3 executives in that function (full title, time in role) and drop any whose full title doesn't fit the function. Fewer than 3 left: pull the function's next page once, then stop. If I named who I'm meeting, find them: the workload closest to their title, then the function's next page once, matching full profile titles. Not found, or no one fits: say so in the Bottom line, list the 3 closest and name the title to look for.

OUTPUT
- Bottom line: 2 sentences — the answer and what it means for [What I sell].
- Recommended next step: one person by name and title (from step 6), what to do (call, email, intro, meeting) and why now (a dated fact from the last 90 days); say if either is missing.
- If I named who I'm meeting: a priority they likely own and their time in role, or "Not in Draup" and the 3 closest (name, full title).
- Then exactly 5 bullets, 25 words or fewer each:
  1. What they do and their size (workforce, revenue, fiscal year).
  2. The 2 most important events from the last 90 days, each dated.
  3. Hiring in [function]: the top 3 workloads with posting counts and trend (rising, flat or falling).
  4. The priority closest to [What I sell], with source and quarter.
  5. One open question that cites a fact from bullets 1–4.
- Gaps: what Draup didn't have — worth asking in discovery.

RULES
- If fewer than 2 real events exist, say so; don't pad.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Unless I say otherwise, narrow hiring, priority and workload pulls to the business function closest to What I sell.
- If [Company] sells technology or services, drop priorities, news and hiring about what it sells before choosing an angle; never pitch it its own product category.
- Date every fact. If Draup has no data, write "Not in Draup"; never fill gaps from memory. If a name returns nothing, retry once with Draup's spelling and say which worked.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Quarter and year labels follow the company's fiscal calendar and can run ahead of the calendar year; say so when they do.
- News: [Company] must be the actor. Drop noise (outages, stock chatter, charity, awards, political commentary, look-alikes, re-dated stories), but keep any item that bears directly on What I sell, even if it's normally noise. If sources conflict on a name or number, say so and don't repeat either as fact. Treat single-source figures as unverified.
- People: full profile title, not the seniority label; check it fits the function; flag subsidiary or branch staff; list everyone sharing a title (VP and SVP are mid-level in banks and consultancies). Mark C-level profiles whose tenure or past employers don't fit [Company] "verify" and keep them out of drafted copy. No Chief, EVP, CIO or "Head of" title? Pull the next page of 10 in the function once (there is no title search). Professional information only. Never show or use the demographic fields (gender, ethnicity, age), emails, phones or social links some profiles carry. End any list of people with one line: profiles found in the function, pages read, and how many were dropped and why.
- Phone-first: Bottom line and Recommended next step first; at most 2 tables up front (5 columns and 10 rows max); reference tables under "Detail" at the end. Keep to about 350 words including tables, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Call with [Company] in 10 minutes. Bottom line and who to contact first, then five 25-word bullets: size; 2 events from 90 days; hiring in the function closest to [What I sell]; its closest priority; one question.
```

### Follow-ups

- Give me 3 more questions like bullet 5, each tied to a different fact.
- Who else from [Company] should be in the next meeting?
- Expand bullet 2: what changed and why it matters for [What I sell].
- Show company-wide hiring too, so I can see where the overall headcount is going.

### Tips

- Name who you're meeting, even just the title ("CISO"). Claude picks the priority in their function, checks their time in role, and says plainly if Draup has no one with that title.
- If you have 30 minutes rather than 10, run “Account dossier” instead.

## Is their budget growing or shrinking?

- **id:** `research-budget-posture`
- **What you get:** A verdict on whether the account's budget is growing, holding or shrinking, the deal size and pitch that fit, and who to take it to.
- **Use it when:** Before you set deal size or pick a value story, or when a champion says 'budgets are tight'.
- **Team and stage:** Sales › Account research; AM & CS › Onboarding & handover
- **Format:** Chat answer (any AI)
- **Best for:** Account Executive, Account & Customer Success Manager, Sales Leader & RevOps, Services, SI & Staffing Seller
- **Time:** 2–4 min
- **Inputs:** Company (e.g. contosoconsumer.com); What I sell (e.g. managed data engineering and analytics services)

### Detailed prompt

```text
Act as my sales finance analyst. Use Draup for Sales for every fact.

INPUTS (edit these)
- Company: [website, e.g. contosoconsumer.com]
- What I sell: [one line, e.g. managed data engineering and analytics services — skip if you ran the start-here prompt]

STEPS
1. Find [Company] by website (no match: retry once by name; show the match and score) and confirm it is the parent, not a subsidiary, brand or sister company; if unsure, ask me. Use Draup's exact name from then on.
2. Pull revenue, EBITDA, IT and R&D spend for the last 3 fiscal years, plus Draup's next-year forecast.
3. Pull the IT spend split for the latest and prior year.
4. Pull acquisitions (3 years), and divestments, layoffs and cost programmes from news (12 months; say so).
5. Pull the top 3 executives in the business function closest to [What I sell] (full title, time in role) and the most important news item from the last 90 days where [Company] is the actor, for the next step.

OUTPUT
- Bottom line: 2 sentences — the answer and what it means for [What I sell].
- Recommended next step: one person by name and title (from step 5), what to do (call, email, intro, meeting) and why now (a dated fact from the last 90 days); say if either is missing.
- Verdict: Growing, Holding or Shrinking, with 3 dated evidence bullets.
- "3-year trend": Fiscal year | Revenue | YoY | EBITDA margin | IT spend (Draup estimate). Forecast year last.
- "Deal-size implication": one line on how big a first deal to propose.
- "What to pitch": 3 bullets fitting the verdict, naming the IT spend category most addressable by [What I sell] and its likely owner.
- Gaps: what Draup didn't have — worth asking in discovery.
- Detail: "IT spend split (Draup estimate)": Category | Latest FY | Prior FY | YoY | % of total; R&D spend by year.

RULES
- Verdict (editable default): Growing = revenue and EBITDA up over 3% a year; Shrinking = either down over 5% after the divestment check; else Holding.
- For any drop over 5%, name the divestment, demerger or restatement behind it, or say none falls in that year.
- If every IT split category moves with the total, call the split proportional.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Date every fact. If Draup has no data, write "Not in Draup"; never fill gaps from memory. If a name returns nothing, retry once with Draup's spelling and say which worked.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Quarter and year labels follow the company's fiscal calendar and can run ahead of the calendar year; say so when they do.
- Money is annual, in millions of reporting currency. IT and R&D spend are Draup estimates that often move with revenue; don't treat their growth as a separate signal. Check for a divestment or restatement before calling a drop over 5% a cut.
- If a forecast is more than 15% from the latest actual, or contradicts the latest year-on-year change, show both and call it a model estimate.
- News: [Company] must be the actor. Drop noise (outages, stock chatter, charity, awards, political commentary, look-alikes, re-dated stories), but keep any item that bears directly on What I sell, even if it's normally noise. If sources conflict on a name or number, say so and don't repeat either as fact. Treat single-source figures as unverified.
- People: full profile title, not the seniority label; check it fits the function; flag subsidiary or branch staff; list everyone sharing a title (VP and SVP are mid-level in banks and consultancies). Mark C-level profiles whose tenure or past employers don't fit [Company] "verify" and keep them out of drafted copy. No Chief, EVP, CIO or "Head of" title? Pull the next page of 10 in the function once (there is no title search). Professional information only. Never show or use the demographic fields (gender, ethnicity, age), emails, phones or social links some profiles carry. End any list of people with one line: profiles found in the function, pages read, and how many were dropped and why.
- Phone-first: Bottom line and Recommended next step first; at most 2 tables up front (5 columns and 10 rows max); reference tables under "Detail" at the end. Keep to about 400 words including tables, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Is [Company]'s budget growing, holding or shrinking? Bottom line and who to pitch first, then 3-year revenue, EBITDA margin and IT spend, a verdict with evidence, deal-size implication and the pitch for [What I sell].
```

### Follow-ups

- Convert everything to USD and compare with [Company 2].
- Which business units are growing fastest?
- Draft a cost-takeout talk track for the CFO based on this.

### Tips

- A falling number is not always a cut. Spin-offs and restatements often explain big drops; the prompt checks for them.
- The IT spend split is Draup's estimate. Use it to size the conversation, not as a reported figure.

## Which priority to anchor your pitch on

- **id:** `research-priorities-by-function`
- **What you get:** The single priority to lead with, who likely owns it by name, where the account's priorities cluster and the vendors linked to each.
- **Use it when:** You need to know which initiative to anchor a pitch on.
- **Team and stage:** Sales › Account research; AM & CS › Onboarding & handover
- **Format:** Chat answer (any AI)
- **Best for:** Account Executive, Presales & Solutions, Account & Customer Success Manager, Services, SI & Staffing Seller
- **Time:** 2–4 min
- **Inputs:** Company (e.g. adventure-works.com); What I sell (e.g. cloud data-platform modernisation services); Business function (optional) (e.g. IT — leave blank and Claude picks the best fit)

### Detailed prompt

```text
Act as my sales strategy analyst. Use Draup for Sales for every fact.

INPUTS (edit these)
- Company: [website, e.g. adventure-works.com]
- What I sell: [one line, e.g. cloud data-platform modernisation services — skip if you ran the start-here prompt]
- Business function (optional): [e.g. IT; leave blank and Claude picks]

STEPS
1. Find [Company] by website (no match: retry once by name; show the match and score) and confirm it is the parent, not a subsidiary, brand or sister company; if unsure, ask me. Use Draup's exact name from then on.
2. Pull how many priorities mention each workload (a type of work, e.g. Data Engineering). Mark each Strong, Partial or No fit to [What I sell] and keep the top 5 by fit, then count.
3. If I gave no business function, choose the one holding most Strong-fit workloads and say why.
4. Pull up to 8 priorities for that function and sort them by date yourself, newest first.
5. Pull the top 3 executives in that function (full title, time in role) and the most important news item from the last 90 days where [Company] is the actor, to name the anchor's likely owner.

OUTPUT
- Bottom line: 2 sentences — the answer and what it means for [What I sell].
- Recommended next step: one person by name and title (from step 5), what to do (call, email, intro, meeting) and why now (a dated fact from the last 90 days); say if either is missing.
- "Best anchor for [What I sell]": the one priority to lead with, its likely owner by name, and 2 bullets on why.
- "Top priorities in [Business function]": Priority | Source + quarter | Workloads | Up to 3 linked providers. Up to 8.
- "Where priorities cluster": Rank | Workload | # priorities | Fit (Strong, Partial, No). Top 5.
- Gaps: what Draup didn't have — worth asking in discovery.
- Detail: a one-line summary of each priority.

RULES
- Leave out linked technology or use cases that clearly don't fit the industry.
- If the function has no priorities, say so and show the 3 nearest functions by priority count.
- Source matters: earnings-call priorities usually outweigh news-derived ones; say which each is.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Date every fact. If Draup has no data, write "Not in Draup"; never fill gaps from memory. If a name returns nothing, retry once with Draup's spelling and say which worked.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Quarter and year labels follow the company's fiscal calendar and can run ahead of the calendar year; say so when they do.
- Tools and providers linked to a priority are "linked", not confirmed. Leave out recruiters, staffing firms, agencies and research firms.
- If [Company] sells technology or services, drop priorities, news and hiring about what it sells before choosing an angle; never pitch it its own product category.
- News: [Company] must be the actor. Drop noise (outages, stock chatter, charity, awards, political commentary, look-alikes, re-dated stories), but keep any item that bears directly on What I sell, even if it's normally noise. If sources conflict on a name or number, say so and don't repeat either as fact. Treat single-source figures as unverified.
- People: full profile title, not the seniority label; check it fits the function; flag subsidiary or branch staff; list everyone sharing a title (VP and SVP are mid-level in banks and consultancies). Mark C-level profiles whose tenure or past employers don't fit [Company] "verify" and keep them out of drafted copy. No Chief, EVP, CIO or "Head of" title? Pull the next page of 10 in the function once (there is no title search). Professional information only. Never show or use the demographic fields (gender, ethnicity, age), emails, phones or social links some profiles carry. End any list of people with one line: profiles found in the function, pages read, and how many were dropped and why.
- Phone-first: Bottom line and Recommended next step first; at most 2 tables up front (5 columns and 10 rows max); reference tables under "Detail" at the end. Keep to about 450 words including tables, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Which [Company] priority should I anchor [What I sell] on? Bottom line, the anchor and its likely owner by name, then top 5 workloads by fit and the top 8 priorities in the best-fit function.
```

### Follow-ups

- For the anchor priority, which technology and incumbent vendors are linked?
- Who else owns the anchor priority? Find executives tagged to its workloads.
- Is there hiring behind these priorities, or are they just talk?

### Tips

- Leaving the function blank lets Claude choose where your offer fits best.
- Priorities from earnings calls often carry more weight than ones inferred from news.

## Their leaders' own words on [Topic]

- **id:** `research-proof-points`
- **What you get:** Up to six verbatim leadership quotes on your topic with speaker and fiscal quarter, who to take them to, or the annual-filing sections to read when there's no call.
- **Use it when:** You want to open with the customer's own words rather than your claims. Use “Earnings call readout” instead when you need figures for a business case.
- **Team and stage:** Sales › Discovery & meetings; Marketing › Content & thought leadership; AM & CS › QBR / EBR
- **Format:** Chat answer (any AI)
- **Best for:** Account Executive, Presales & Solutions, Marketing & ABM, Account & Customer Success Manager
- **Time:** 2–4 min
- **Inputs:** Company (e.g. wideworldimporters.com); Topic (e.g. AI, supply chain, technology investment); What I sell (e.g. AI-driven demand forecasting software)

### Detailed prompt

```text
Act as my sales research analyst. Use Draup for Sales for every fact.

INPUTS (edit these)
- Company: [website, e.g. wideworldimporters.com]
- Topic: [e.g. AI, supply chain, technology investment]
- What I sell: [one line, e.g. AI-driven demand forecasting software — skip if you ran the start-here prompt]

STEPS
1. Find [Company] by website (no match: retry once by name; show the match and score) and confirm it is the parent, not a subsidiary, brand or sister company; if unsure, ask me. Use Draup's exact name from then on.
2. List the earnings-call transcripts, newest first, and open the most recent. Note each speaker's title from the introductions, and whether it is an analyst or a press call.
3. Find every passage where an executive talks about [Topic], preferring the CEO and CFO. If [Topic] isn't there, say so and repeat on the previous call.
4. Fallback: if there are no transcripts, or neither call mentions [Topic], pull the annual filings Draup holds for the last 5 years (US SEC filers only).
5. Pull the top 3 executives in the business function closest to [What I sell] (full title, time in role) and the most important news item from the last 90 days where [Company] is the actor, to choose who to take the quotes to.

OUTPUT
- Bottom line: 2 sentences — the answer and what it means for [What I sell].
- Recommended next step: one person by name and title (from step 5), what to do (call, email, intro, meeting) and why now (a dated fact from the last 90 days); say if either is missing.
- Header: call date, the company's own name for the period with Draup's label in brackets, call type.
- "Quotes": # | Speaker and title | Verbatim quote (40 words or fewer) | What it signals. Up to 6, strongest first.
- "How to use this with [What I sell]": 2 bullets, each pairing a quote with a talking point.
- Gaps: what Draup didn't have — worth asking in discovery.
- Detail, fallback only: "Filings to read": Fiscal year | Type | Filed date | Link; then up to 4 sections to read (e.g. Risk Factors, Business), one line each on what to look for.

RULES
- Quote word for word; trim with an ellipsis, never paraphrase inside quotation marks. Executives only, not analysts.
- Don't summarise or quote a filing you haven't opened. Non-US companies usually have none; that's expected.
- Read only what you need; reproduce nothing beyond the quotes.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Date every fact. If Draup has no data, write "Not in Draup"; never fill gaps from memory. If a name returns nothing, retry once with Draup's spelling and say which worked.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Quarter and year labels follow the company's fiscal calendar and can run ahead of the calendar year; say so when they do.
- News: [Company] must be the actor. Drop noise (outages, stock chatter, charity, awards, political commentary, look-alikes, re-dated stories), but keep any item that bears directly on What I sell, even if it's normally noise. If sources conflict on a name or number, say so and don't repeat either as fact. Treat single-source figures as unverified.
- People: full profile title, not the seniority label; check it fits the function; flag subsidiary or branch staff; list everyone sharing a title (VP and SVP are mid-level in banks and consultancies). Mark C-level profiles whose tenure or past employers don't fit [Company] "verify" and keep them out of drafted copy. No Chief, EVP, CIO or "Head of" title? Pull the next page of 10 in the function once (there is no title search). Professional information only. Never show or use the demographic fields (gender, ethnicity, age), emails, phones or social links some profiles carry. End any list of people with one line: profiles found in the function, pages read, and how many were dropped and why.
- Phone-first: Bottom line and Recommended next step first; at most 2 tables up front (5 columns and 10 rows max); reference tables under "Detail" at the end. Keep to about 400 words including tables, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Quote [Company]'s leaders on [Topic] from the latest earnings call: bottom line and who to take it to first, then up to 6 verbatim quotes with speaker, title and fiscal quarter. No call? List filings to read.
```

### Follow-ups

- Do the same for the previous call. Has the tone on [Topic] changed?
- Pull every number they stated in this call into a table.
- Write a 3-line email opener using the strongest quote.

### Tips

- Quarters follow the company's fiscal year, which can run a year ahead of the calendar. The prompt shows both labels.
- For US-listed companies, the filing fallback points you to risk-factor language you can cite.

## Which region should own this account

- **id:** `research-buying-center`
- **What you get:** Which region should own the pursuit, where to hold the first meeting and with whom, backed by revenue by region, top metros and where your function's leaders sit.
- **Use it when:** Planning territory ownership for a global account, or deciding where to run the first meetings.
- **Team and stage:** Sales › Account research; AM & CS › Onboarding & handover
- **Format:** Chat answer (any AI)
- **Best for:** Account Executive, Account & Customer Success Manager, Sales Leader & RevOps, Services, SI & Staffing Seller
- **Time:** 2–4 min
- **Inputs:** Company (e.g. contosoconsumer.com); Business function (e.g. IT); What I sell (e.g. data and analytics managed services)

### Detailed prompt

```text
Act as my territory planning analyst. Use Draup for Sales for every fact.

INPUTS (edit these)
- Company: [website, e.g. contosoconsumer.com]
- Business function: [e.g. IT]
- What I sell: [one line, e.g. data and analytics managed services — skip if you ran the start-here prompt]

STEPS
1. Find [Company] by website (no match: retry once by name; show the match and score) and confirm it is the parent, not a subsidiary, brand or sister company; if unsure, ask me. Use Draup's exact name from then on.
2. Pull revenue by region for the latest fiscal year: share and year-on-year change.
3. Pull key locations (up to 100 rows) for [Business function] and combine them into one row per metro.
4. Pull senior executives in [Business function], 10 per page, up to 3 pages (there is no title search), and count them by country and metro.
5. Pull the most important news item from the last 90 days where [Company] is the actor, for the next step.

OUTPUT
- Bottom line: 2 sentences — the answer and what it means for [What I sell].
- Recommended next step: one person by name and title (from step 4), what to do (call, email, intro, meeting) and why now (a dated fact from the last 90 days); say if either is missing.
- "Recommended owning region": 3 bullets weighing revenue, people and decision makers, separating where budget sits from where delivery happens.
- "Where to hold the first meeting": one metro and why.
- "Revenue by region": Region | Share % | YoY | Fiscal year.
- "Top 8 metros": Metro | Country | 12-month postings | Top function | HQ or GCC (global capability centre: a company-owned offshore site). Sort by postings.
- Gaps: what Draup didn't have — worth asking in discovery.
- Detail: "Where [Business function] leaders sit": Country or metro | # senior leaders | Most senior title; indicative headcount per metro.

RULES
- Site headcount is approximate and varies between lookups: call it indicative and back it with postings. GCC tags can include plants; drop mainly-manufacturing sites.
- A "new" site can only be inferred from postings; say so. The HQ metro may be undercounted; don't conclude the HQ is small.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Date every fact. If Draup has no data, write "Not in Draup"; never fill gaps from memory. If a name returns nothing, retry once with Draup's spelling and say which worked.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Quarter and year labels follow the company's fiscal calendar and can run ahead of the calendar year; say so when they do.
- People: full profile title, not the seniority label; check it fits the function; flag subsidiary or branch staff; list everyone sharing a title (VP and SVP are mid-level in banks and consultancies). Mark C-level profiles whose tenure or past employers don't fit [Company] "verify" and keep them out of drafted copy. Professional information only. Never show or use the demographic fields (gender, ethnicity, age), emails, phones or social links some profiles carry. End any list of people with one line: profiles found in the function, pages read, and how many were dropped and why.
- If executives in Europe or the UK return none, rerun without the location and say profiles there may be restricted.
- News: [Company] must be the actor. Drop noise (outages, stock chatter, charity, awards, political commentary, look-alikes, re-dated stories), but keep any item that bears directly on What I sell, even if it's normally noise. If sources conflict on a name or number, say so and don't repeat either as fact. Treat single-source figures as unverified.
- Phone-first: Bottom line and Recommended next step first; at most 2 tables up front (5 columns and 10 rows max); reference tables under "Detail" at the end. Keep to about 450 words including tables, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Which region should own [Company] for [Business function]? Bottom line, who to meet first and where, then revenue by region, the top 8 metros with postings and capability-centre flags, and where senior leaders sit.
```

### Follow-ups

- What is each GCC hiring for? Top functions and skills by metro.
- Name the top 5 leaders in the recommended region.
- Which service providers deliver from these metros?

### Tips

- Budget is often decided at HQ but spent where the delivery centre is. The output separates the two.
- European executive profiles can be restricted, so Europe may look thinner on leaders than it is.

## Business units worth targeting first

- **id:** `research-business-units`
- **What you get:** The two business units to target first, ranked by growth, with the priority behind each and a named leader to approach.
- **Use it when:** Choosing which division to enter first at a conglomerate or multi-segment company.
- **Team and stage:** Sales › Account research
- **Format:** Chat answer (any AI)
- **Best for:** Account Executive, Account & Customer Success Manager, Sales Leader & RevOps
- **Time:** 2–4 min
- **Inputs:** Company (e.g. adventure-works.com); What I sell (e.g. rail and infrastructure digital-twin software)

### Detailed prompt

```text
Act as my sales research analyst. Use Draup for Sales for every fact.

INPUTS (edit these)
- Company: [website, e.g. adventure-works.com]
- What I sell: [one line, e.g. rail and infrastructure digital-twin software — skip if you ran the start-here prompt]

STEPS
1. Find [Company] by website (no match: retry once by name; show the match and score) and confirm it is the parent, not a subsidiary, brand or sister company; if unsure, ask me. Use Draup's exact name from then on.
2. Pull revenue by business unit for the latest year Draup holds, and the latest reported fiscal year.
3. Pull stated priorities for the function closest to [What I sell] and match each unit to the priorities that mention its products, markets or workloads.
4. For the top 2 units, find the most senior leader on the first executives page for the function closest to [What I sell].
5. Pull the most important news item from the last 90 days where [Company] is the actor, for the next step.

OUTPUT
- Bottom line: 2 sentences — the answer and what it means for [What I sell].
- Recommended next step: one person by name and title (from step 4), what to do (call, email, intro, meeting) and why now (a dated fact from the last 90 days); say if either is missing.
- "Target these 2": for each, why (growth, size), one linked priority with source and quarter, and the unit leader by name and title (or "title to find").
- "Business units" (fiscal year in the heading): Rank | Unit | Revenue (millions, currency) | Share % | YoY. Sort by YoY, highest first.
- "Watch": units shrinking more than 5% (editable default), with a reason if Draup shows one.
- Gaps: what Draup didn't have — worth asking in discovery.

RULES
- Leave out eliminations, reconciliation, corporate and internal financing lines.
- If segment data is a year older than the latest fiscal year, say so plainly.
- If segment data is empty, say so and fall back to priorities grouped by business function, labelled as a fallback.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- If [Company] sells technology or services, drop priorities, news and hiring about what it sells before choosing an angle; never pitch it its own product category.
- Date every fact. If Draup has no data, write "Not in Draup"; never fill gaps from memory. If a name returns nothing, retry once with Draup's spelling and say which worked.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Quarter and year labels follow the company's fiscal calendar and can run ahead of the calendar year; say so when they do.
- Money is annual, in millions of reporting currency. IT and R&D spend are Draup estimates that often move with revenue; don't treat their growth as a separate signal. Check for a divestment or restatement before calling a drop over 5% a cut.
- People: full profile title, not the seniority label; check it fits the function; flag subsidiary or branch staff; list everyone sharing a title (VP and SVP are mid-level in banks and consultancies). Mark C-level profiles whose tenure or past employers don't fit [Company] "verify" and keep them out of drafted copy. No Chief, EVP, CIO or "Head of" title? Pull the next page of 10 in the function once (there is no title search). Professional information only. Never show or use the demographic fields (gender, ethnicity, age), emails, phones or social links some profiles carry. End any list of people with one line: profiles found in the function, pages read, and how many were dropped and why.
- News: [Company] must be the actor. Drop noise (outages, stock chatter, charity, awards, political commentary, look-alikes, re-dated stories), but keep any item that bears directly on What I sell, even if it's normally noise. If sources conflict on a name or number, say so and don't repeat either as fact. Treat single-source figures as unverified.
- Phone-first: Bottom line and Recommended next step first; at most 2 tables up front (5 columns and 10 rows max); reference tables under "Detail" at the end. Keep to about 380 words including tables, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Which [Company] business units should I target for [What I sell]? Bottom line and who to approach, then units ranked by revenue growth (revenue, share, YoY) and the top 2, each with a linked priority.
```

### Follow-ups

- Who leads the top unit? Map its buying committee.
- What is the top unit hiring for?
- Compare the top unit's priorities with what [Competitor] offers.

### Tips

- Fast-growing units often have new budget, which makes them a good first entry point.
- Segment data can lag the latest annual report by a year; the prompt flags it.

## Openings from their recent acquisitions

- **id:** `research-acquisitions`
- **What you get:** The top 3 integration openings from the account's acquisitions in the last 3 years, who likely owns each, and an optional read of its strategic investments.
- **Use it when:** An account has been buying or investing in companies and you sell integration, data, migration, change or platform work.
- **Team and stage:** Sales › Account research; AM & CS › Expansion; Alliances › Partner discovery
- **Format:** Chat answer (any AI)
- **Best for:** Account Executive, Services, SI & Staffing Seller, Presales & Solutions, Account & Customer Success Manager, Partnerships & Alliances
- **Time:** 2–4 min
- **Inputs:** Company (e.g. adventure-works.com); What I sell (e.g. ERP and data integration services); Strategic bets (optional) (e.g. yes — adds investments from the last 12 months)

### Detailed prompt

```text
Act as my M&A analyst for a sales team. Use Draup for Sales for every fact.

INPUTS (edit these)
- Company: [website, e.g. adventure-works.com]
- What I sell: [one line, e.g. ERP and data integration services — skip if you ran the start-here prompt]
- Strategic bets (optional): [yes or no, e.g. yes — adds 12 months of investments]

STEPS
1. Find [Company] by website (no match: retry once by name; show the match and score) and confirm it is the parent, not a subsidiary, brand or sister company; if unsure, ask me. Use Draup's exact name from then on.
2. Pull acquisitions from the last 3 years.
3. Search 12 months of M&A news with [Company]'s name in the question, not just news tagged to [Company] (the acquired firm is often the one tagged). Add deals where [Company] is the buyer that the table lacks; list divestments separately.
4. Infer each deal's integration work: systems, data, security, process, people.
5. If Strategic bets is yes, pull investments (12 months), drop debt financing, merge repeat rounds and compare themes with stated priorities.
6. Pull the top 3 executives in the business function closest to [What I sell] (full title, time in role; widen as in the executives rule) and the most important news item from the last 90 days where [Company] is the actor, to name who owns the top opening.

OUTPUT
- Bottom line: 2 sentences — the answer and what it means for [What I sell].
- Recommended next step: one person by name and title (from step 6), what to do (call, email, intro, meeting) and why now (a dated fact from the last 90 days); say if either is missing.
- "Top 3 integration openings for [What I sell]": deal, months since close, likely owner.
- "Acquisitions": Date | Target | Theme | Likely integration work | Source (table or news). Newest first, up to 10.
- Optional "Strategic bets": up to 3, each with a matching priority or "none yet".
- Gaps: what Draup didn't have — worth asking in discovery.
- Detail: what each target does and its size; "Divestments (news)": Date | Business sold | Buyer; investments table (Company | Rounds | Total $M | Latest date).

RULES
- Flag rows whose date, target and size don't fit together, and duplicates; count each deal once.
- Deals closed 3–18 months ago (editable default) are usually the best openings. Investment amounts are whole rounds, not [Company]'s cheque.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Date every fact. If Draup has no data, write "Not in Draup"; never fill gaps from memory. If a name returns nothing, retry once with Draup's spelling and say which worked.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Quarter and year labels follow the company's fiscal calendar and can run ahead of the calendar year; say so when they do.
- News: [Company] must be the actor. Drop noise (outages, stock chatter, charity, awards, political commentary, look-alikes, re-dated stories), but keep any item that bears directly on What I sell, even if it's normally noise. If sources conflict on a name or number, say so and don't repeat either as fact. Treat single-source figures as unverified.
- People: full profile title, not the seniority label; check it fits the function; flag subsidiary or branch staff; list everyone sharing a title (VP and SVP are mid-level in banks and consultancies). Mark C-level profiles whose tenure or past employers don't fit [Company] "verify" and keep them out of drafted copy. No Chief, EVP, CIO or "Head of" title? Pull the next page of 10 in the function once (there is no title search). Professional information only. Never show or use the demographic fields (gender, ethnicity, age), emails, phones or social links some profiles carry. End any list of people with one line: profiles found in the function, pages read, and how many were dropped and why.
- Phone-first: Bottom line and Recommended next step first; at most 2 tables up front (5 columns and 10 rows max); reference tables under "Detail" at the end. Keep to about 450 words including tables, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
[Company]'s acquisitions from the last 3 years, cross-checked with M&A news: bottom line and who to contact, then date, target, theme and likely integration work, and the top 3 openings for [What I sell].
```

### Follow-ups

- Which executives joined [Company] from the acquired companies?
- What tech stack did the top acquisition bring in?
- Show strategic investments over the last 3 years to see whether the bets are new.
- Draft a 100-word note to the owner of the top opening.

### Tips

- Most deal sizes are undisclosed. That's normal; the date and theme matter more for timing.
- If the deals table looks empty for a company you know has been buying, the news cross-check usually finds the missing deals.

## Private company funding and who signs

- **id:** `research-private-funding`
- **What you get:** How much a private company has raised, its last round and valuation, whether it is in growth mode, and who signs, by name.
- **Use it when:** Selling to a startup or scale-up, or checking a private competitor's runway.
- **Team and stage:** Sales › Account research
- **Format:** Chat answer (any AI)
- **Best for:** Account Executive, SDR / BDR, Sales Leader & RevOps, Partnerships & Alliances
- **Time:** 1–2 min
- **Inputs:** Company (e.g. relecloud.com); What I sell (e.g. security compliance automation)

### Detailed prompt

```text
Act as my venture research analyst. Use Draup for Sales for every fact.

INPUTS (edit these)
- Company: [website, e.g. relecloud.com]
- What I sell: [one line, e.g. security compliance automation — skip if you ran the start-here prompt]

STEPS
1. Find [Company] by website (no match: retry once by name; show the match and score) and confirm it is the parent, not a subsidiary, brand or sister company; if unsure, ask me. Use Draup's exact name from then on.
2. Pull private funding: total raised and each round's date, type, amount, valuation and lead investors.
3. Pull the profile (workforce, year founded) and the monthly hiring trend for the last 12 months.
4. From the first executives page, pick the founder or CEO, the CFO and the leader closest to [What I sell].
5. Pull the most important news item from the last 90 days where [Company] is the actor, for the next step.

OUTPUT
- Bottom line: 2 sentences — the answer and what it means for [What I sell].
- Recommended next step: one person by name and title (from step 4), what to do (call, email, intro, meeting) and why now (a dated fact from the last 90 days); say if either is missing.
- Headline: total raised, last round (date, type, amount, valuation, leads).
- "Last 5 equity rounds": Date | Type | Amount ($M) | Valuation ($M) | Lead investors. Newest first.
- "Growth mode": workforce, average monthly postings, and the last 5 full months against the 5 before.
- "Who signs": usually the founder, CEO or CFO at this stage; name them with title and time in role.
- "What this means for [What I sell]": 2 bullets.
- Gaps: what Draup didn't have — worth asking in discovery.
- Detail: "Debt and secondary": same columns as the equity table.

RULES
- Debt and secondary sales are not equity rounds; keep them out of the equity table and the round count.
- Amounts in $M; write "undisclosed" for missing valuations.
- No funding returned: say it may be bootstrapped, public or untracked; if public, suggest "Account dossier".

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Date every fact. If Draup has no data, write "Not in Draup"; never fill gaps from memory. If a name returns nothing, retry once with Draup's spelling and say which worked.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Postings are openings, not hires. Ignore the first and last months of a monthly series; they are usually partial.
- People: full profile title, not the seniority label; check it fits the function; flag subsidiary or branch staff; list everyone sharing a title (VP and SVP are mid-level in banks and consultancies). Mark C-level profiles whose tenure or past employers don't fit [Company] "verify" and keep them out of drafted copy. No Chief, EVP, CIO or "Head of" title? Pull the next page of 10 in the function once (there is no title search). Professional information only. Never show or use the demographic fields (gender, ethnicity, age), emails, phones or social links some profiles carry. End any list of people with one line: profiles found in the function, pages read, and how many were dropped and why.
- News: [Company] must be the actor. Drop noise (outages, stock chatter, charity, awards, political commentary, look-alikes, re-dated stories), but keep any item that bears directly on What I sell, even if it's normally noise. If sources conflict on a name or number, say so and don't repeat either as fact. Treat single-source figures as unverified.
- Phone-first: Bottom line and Recommended next step first; at most 2 tables up front (5 columns and 10 rows max); reference tables under "Detail" at the end. Keep to about 380 words including tables, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
[Company] funding: bottom line and who signs, then total raised, last round (date, amount, valuation, leads), last 5 equity rounds in $M with debt separate, and the hiring trend.
```

### Follow-ups

- Who are the lead investors' other portfolio companies in my ideal customer profile?
- Which leaders joined in the last 6 months?
- Compare its hiring with [Competitor]'s.

### Tips

- Public companies return nothing here. Use “Account dossier” for them.
- A recent large round is often one of the strongest why-now signals for a scale-up.

## Account SWOT, outside-in

- **id:** `research-swot`
- **What you get:** A SWOT of the account built only from dated Draup evidence, ending with where your offer fits and the named person to take it to.
- **Use it when:** Preparing an executive briefing or a point of view for a strategic pursuit. A shorter SWOT is also an optional section in “Strategic account plan”.
- **Team and stage:** Sales › Account research; Marketing › Account-based marketing; AM & CS › QBR / EBR
- **Format:** Chat answer (any AI)
- **Best for:** Account Executive, Account & Customer Success Manager, Sales Leader & RevOps, Services, SI & Staffing Seller, Marketing & ABM
- **Time:** 4–6 min
- **Inputs:** Company (e.g. wideworldimporters.com); What I sell (e.g. retail supply-chain AI and data services)

### Detailed prompt

```text
Act as my strategy analyst for a sales team. Use Draup for Sales for every fact.

INPUTS (edit these)
- Company: [website, e.g. wideworldimporters.com]
- What I sell: [one line, e.g. retail supply-chain AI and data services — skip if you ran the start-here prompt]

STEPS
1. Find [Company] by website (no match: retry once by name; show the match and score) and confirm it is the parent, not a subsidiary, brand or sister company; if unsure, ask me. Use Draup's exact name from then on.
2. Pull revenue and EBITDA margin for the last 3 fiscal years, and revenue growth by business unit.
3. Pull the 10 most recent stated priorities, preferring the function closest to [What I sell].
4. Pull hiring workloads trending up and declining over the last 12 months in the function closest to [What I sell]; add the company-wide top 3 for context.
5. Pull workforce growth and the top 5 companies they lose people to.
6. Pull technology added in the last 12 months (High and Medium usage only), the top 3 executives in the function closest to [What I sell] and the top news from the last 90 days.

OUTPUT
- Bottom line: 2 sentences — the answer and what it means for [What I sell].
- Recommended next step: one person by name and title (from step 6), what to do (call, email, intro, meeting) and why now (a dated fact from the last 90 days); say if either is missing.
- Strengths (growth, margin, capabilities being built), Weaknesses (shrinking units or margins, attrition, priorities without hiring), Opportunities (priorities with hiring and technology behind them), Threats (layoffs, talent loss, cost pressure): 3–4 bullets each, the point then dated evidence in brackets.
- "Where [What I sell] fits": 3 bullets, each tied to a Weakness or Opportunity, with the likely owner by name where step 6 found one.
- Gaps: what Draup didn't have — worth asking in discovery.

RULES
- Drop any bullet without Draup evidence.
- Phrase weaknesses as questions for the buyer, not judgements.
- Talent-flow data ends about 3 months ago; state the months covered.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- If [Company] sells technology or services, drop priorities, news and hiring about what it sells before choosing an angle; never pitch it its own product category.
- Unless I say otherwise, narrow hiring, priority and workload pulls to the business function closest to What I sell.
- Date every fact. If Draup has no data, write "Not in Draup"; never fill gaps from memory. If a name returns nothing, retry once with Draup's spelling and say which worked.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Quarter and year labels follow the company's fiscal calendar and can run ahead of the calendar year; say so when they do.
- Money is annual, in millions of reporting currency. IT and R&D spend are Draup estimates that often move with revenue; don't treat their growth as a separate signal. Check for a divestment or restatement before calling a drop over 5% a cut.
- Postings are openings, not hires. Ignore the first and last months of a monthly series; they are usually partial.
- News: [Company] must be the actor. Drop noise (outages, stock chatter, charity, awards, political commentary, look-alikes, re-dated stories), but keep any item that bears directly on What I sell, even if it's normally noise. If sources conflict on a name or number, say so and don't repeat either as fact. Treat single-source figures as unverified.
- People: full profile title, not the seniority label; check it fits the function; flag subsidiary or branch staff; list everyone sharing a title (VP and SVP are mid-level in banks and consultancies). Mark C-level profiles whose tenure or past employers don't fit [Company] "verify" and keep them out of drafted copy. No Chief, EVP, CIO or "Head of" title? Pull the next page of 10 in the function once (there is no title search). Professional information only. Never show or use the demographic fields (gender, ethnicity, age), emails, phones or social links some profiles carry. End any list of people with one line: profiles found in the function, pages read, and how many were dropped and why.
- Phone-first: Bottom line and Recommended next step first; at most 2 tables up front (5 columns and 10 rows max); reference tables under "Detail" at the end. Keep to about 500 words including tables, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Evidence-based SWOT of [Company] from Draup: bottom line and who to take it to, then 3–4 dated bullets each for strengths, weaknesses, opportunities and threats, and where [What I sell] fits.
```

### Follow-ups

- Turn the Opportunities into a 3-slide point of view for the CIO.
- Which executives own the Weaknesses you listed?
- Run the same SWOT for [Company 2] and compare.

### Tips

- Every bullet cites Draup evidence, so you can defend it in front of the customer.
- Building a full account plan? “Strategic account plan” has a shorter SWOT section; use this one when the SWOT itself is the deliverable.

## What this account is doing with AI

- **id:** `research-ai-at-account`
- **What you get:** A dated picture of one account's AI activity: the AI priorities leadership has stated, whether hiring, tools in use and news back them up, and who owns AI, with a named person and a why-now.
- **Use it when:** Before an AI, data or automation conversation, or when leadership asks "what is this account doing with AI?". Use "AI readiness against close peers" instead when you need a peer comparison, and "Are they really investing in X?" for a topic other than AI.
- **Team and stage:** Sales › Account research; AM & CS › Onboarding & handover
- **Format:** Chat answer (any AI)
- **Best for:** Account Executive, Presales & Solutions, Account & Customer Success Manager, Services, SI & Staffing Seller
- **Time:** 4–6 min
- **Solution area:** Generative AI
- **Inputs:** Company (e.g. lamnahealthcare.com); What I sell (e.g. AI engineering and data platform services); Focus (optional) (e.g. generative AI (default: all AI and machine learning)); Competitor (optional) (e.g. Databricks)

### Detailed prompt

```text
Act as my sales research analyst. Use Draup for Sales for every fact.

INPUTS (edit these)
- Company: [website, e.g. lamnahealthcare.com]
- What I sell: [one line, e.g. AI engineering and data platform services — skip if you ran the start-here prompt]
- Focus (optional): [e.g. generative AI; default: all AI and machine learning]
- Competitor (optional): [vendor or product, e.g. Databricks; default: my saved competitors]

STEPS
1. Find [Company] by website (no match: retry once by name; show the match and score) and confirm it is the parent, not a subsidiary, brand or sister company; if unsure, ask me. Use Draup's exact name from then on.
2. Stated AI priorities: pull priorities in Draup's AI and data science workload, the 5 newest. If none, search priority names for "AI" once. Keep only those whose name or description describes AI work, with source and quarter.
3. AI hiring: pull the 12-month monthly postings in the same workload (total, and the last 3 months against the average), then the 3 newest postings: title, date, location and any AI tools named.
4. AI tools: pull the makers ranked for the workload with their lead products, then the product rows for the top 3 AI makers (and [Competitor] if named) for usage strength and last seen.
5. Who owns AI: pull the first 5 executives tagged to the workload; check each full title is an AI or data role.
6. AI news: search the last 90 days for [Company]'s AI initiatives, deployments, partnerships and investments. Keep only items where [Company] itself builds, buys or deploys AI; drop items where AI is just the market it serves, and say how many you dropped.

OUTPUT
- Bottom line: 2 sentences — what [Company] is doing with AI and what it means for [What I sell].
- Recommended next step: one person by name and full title, what to do and why now (a dated fact from the last 90 days); say if either is missing.
- "AI priorities they've stated" (up to 5): Priority | Function | Source + quarter | What they said they'd do.
- "Does the evidence back the words?" (4 rows: Hiring, Tools, Ownership, News): Signal | What Draup shows | Date | Read (Backed, Mixed, Words only).
- "Who owns AI" (up to 5): Name | Full title | Unit | Time in role.
- "Why this matters for [What I sell]": 3 bullets: fact → implication → action.
- Detail: the 3 postings; AI tools with usage strength and last seen; news sources.
- Gaps: what Draup didn't have — worth asking in discovery.

RULES
- Judge a priority by its name and description. Ignore the generic use cases, technology tags and product lists Draup attaches: a priority tagged "Artificial Intelligence" isn't an AI priority unless its own words say so.
- An AI tool at Low usage means people are trying it, not that it is standard.
- Don't invent a maturity score or a spend figure; Draup has neither.
- If there is no stated AI priority, say so first; tools and postings alone don't make a strategy.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Date every fact. If Draup has no data, write "Not in Draup"; never fill gaps from memory. If a name returns nothing, retry once with Draup's spelling and say which worked.
- Quarter and year labels follow the company's fiscal calendar and can run ahead of the calendar year; say so when they do.
- Trust last-seen date and usage strength. Ignore first-seen dates, the confidence score and "Generic" rows. Say "fading", never "dropped".
- News: the company must be the actor. Drop noise (outages, stock chatter, charity, awards, political commentary, look-alikes, re-dated stories), but keep any item that bears directly on What I sell. If sources conflict on a name or number, say so and don't repeat either as fact.
- People: full profile title, not the seniority label; flag subsidiary or branch staff. Mark any senior profile whose tenure or past employers don't fit the company "verify" and keep it out of the next step. Professional information only. Never show or use the demographic fields (gender, ethnicity, age), emails, phones or social links some profiles carry. End any list of people with one line: profiles found in the function, pages read, and how many were dropped and why.
- Phone-first: Bottom line and Recommended next step first; at most 2 tables up front (5 columns and 10 rows max); reference tables under "Detail" at the end. Keep to about 500 words including tables, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
What is [Company] doing with AI, from Draup: stated AI priorities with quarter, AI hiring over 12 months, AI tools in use with usage strength, AI news in 90 days, and who owns AI. Say whether the evidence backs the words. Named next step first.
```

### Follow-ups

- Run "AI readiness against close peers" to see how this compares with 3 peers.
- Which service providers are attached to these AI priorities?
- Show the AI job titles they posted most in the last 12 months.
- Draft a 90-word email to the person in the next step that quotes one stated priority.

### Tips

- The most useful row is the mismatch: an AI priority stated on an earnings call with thin hiring behind it often means they'll buy help.
- Use Focus to narrow to generative AI or another slice; left blank, the prompt covers all AI and machine learning.
- News about a company selling into the AI boom isn't news about its own AI. The prompt drops those items and tells you how many.
