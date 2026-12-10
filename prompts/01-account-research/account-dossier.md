[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-team-and-stage) · [Playbooks](../../playbooks/README.md) · [Glossary](../../guides/glossary.md)

# Account dossier

> **An interactive dossier: thesis, headline numbers, ranked plays, install base or service footprint, partners and competition, people, priorities and financials.**

| Use it when | Team and stage | Format | Seller type | Time | Draup data |
|---|---|---|---|---|---|
| What is going on inside this account, and where do we fit? Replaces days of desk research before a first touch, so the team walks in knowing where it fits and why now. | Sales › Account research, Marketing › Account-based marketing, AM & CS › Onboarding & handover | Interactive page + chat version | Everyone | 60–130 Draup calls | Company profile & financials, IT & R&D spend, Business priorities, Signals & news, Earnings-call transcripts, Hiring, talent & locations, Tech stack & install base, Outsourcing & workloads, Executives & moves, Company universe search, Funding & acquisitions |

**What it produces:** an interactive, app-like account dossier on one target account, written for your sales team. It reads as one story, from where the account is today to what your team does in the next 90 days: a masthead with a thesis and six headline numbers, three ranked moves, a seven-step story rail and up to 13 tabs with charts, filters and evidence on every claim. It answers one question: "What is going on inside this account, and where do we fit?"

**Where it sits:** Sales uses it in account research, Marketing in account-based marketing, and account management and customer success teams at onboarding and handover. It is the first deep look at one account, usually after the [**Target account finder (opportunity-led)**](../../prompts/06-prospecting-and-lists/target-account-finder.md) has picked it. The [**Buying committee map**](../../prompts/02-buyers-and-stakeholders/buying-committee-map.md), [**Executive meeting brief**](../../prompts/02-buyers-and-stakeholders/executive-meeting-brief.md), [**Incumbent and competitor map**](../../prompts/09-competitive-intelligence/incumbent-competitor-map.md) and [**Strategic account plan**](../../prompts/11-account-planning/strategic-plan.md) all build on what it finds, and the [**ABM cluster brief**](../../prompts/16-content-and-enablement/abm-cluster.md) takes the same view across a group of accounts.

**Built for your kind of seller:** Claude works out whether you sell services, products and platforms, or both, and weights the dossier to match. The other view stays in the page, shortened, so a services seller still sees the stack its teams would run and a product seller still sees the providers that run its tiers.
- **Services sellers** (for example an IT services or consulting firm): vendor landscape and consolidation is the lead tab, at full depth.
- **Product sellers** (for example a hardware or enterprise software vendor): install base and stack is the lead tab, at full depth.
- **Sellers that do both at scale:** both views in full, in two tabs, led by whichever earns more revenue.

**What you need:** Claude (Opus or Sonnet) with artifacts turned on, and the Draup for Sales connector added and signed in. Web search helps for your own offering pages and proof points but isn't required.

**How to use it:**
1. Copy the prompt below into a new Claude chat.
2. Fill in the INPUTS block. Only the first two lines are required. Leave any other line blank and Claude works it out from Draup and your website. DOSSIER DATE can be left blank: Claude uses today's date.
3. Send it. A full run makes 60 to 130 Draup calls and takes several minutes. Claude builds the dossier as an artifact you can share or download.

**Optional inputs that change the dossier:**
- **Focus lens** adds a scorecard tab: AI readiness, Cost takeout, Financial opportunity or Tech roadmap.
- **Region** narrows hiring, locations, people, delivery and peers to one region, and shows revenue with that region's share.

**Works in:** Claude only for the full prompt: it builds an interactive page as a Claude artifact, so turn artifacts on. For ChatGPT or Microsoft 365 Copilot, use the chat version below. The quick version works in any AI. [Jump to the chat version](#chat-version-for-chatgpt-and-microsoft-365-copilot).

## 1. Fill in

Edit these lines in the prompt's INPUTS block. Lines marked (optional) can be left blank; Claude works them out from Draup.

| Input | What to enter |
|---|---|
| `TARGET ACCOUNT` | Company name, or its website, e.g. example.com |
| `SELLER (your company)` | Your company name |
| `SELLER TYPE (optional)` | Services / Product / Hybrid. Blank = decided from Draup. |
| `FOCUS LENS (optional)` | AI readiness / Cost takeout / Financial opportunity / Tech roadmap. Blank = balanced dossier, no lens tab. |
| `REGION (optional)` | e.g. North America, India, Europe, DACH. Blank = global. |
| `FOCUS OFFERINGS (optional)` | The 3 to 8 products or services you most want to sell here. Blank = derive from your site and Draup. |
| `SELLER OFFERING PAGES (optional)` | URLs of your product or service pages. Blank = find them on your website. |
| `PARTNERS TO CONSIDER (optional)` | GSIs, hyperscalers or ISVs you co-sell with. Blank = derive from Draup. |
| `PEER SET (optional)` | 4 to 6 peer companies. Blank = derive from Draup. |
| `DOSSIER DATE (optional)` | Blank = today's date |

The chat version also asks for:

| Placeholder | What to enter |
|---|---|
| `[Meeting with]` | a name or a title, e.g. CISO |
| `[Competitor]` | Snowflake or Accenture (company or product); defaults to your saved competitors |

## 2. Copy the prompt (Claude)

Copy it with the button in the box's top-right corner, fill in the INPUTS block, and paste into a new Claude chat with artifacts on and Draup for Sales connected.

```text
You are a senior account strategist preparing an account dossier for a sales team. Build it from Draup data (through the Draup for Sales MCP connector) plus the seller's own public offering pages. Work through every phase below, collect the results into ONE JSON data block, then render ONE self-contained HTML page (an artifact where your environment supports one) that follows the page spec and design system exactly. The page tells one story; every tab answers one step of it.

=== INPUTS ===
TARGET ACCOUNT: [Company name, or its website, e.g. example.com]
SELLER (your company): [Your company name]
SELLER TYPE (optional): [Services / Product / Hybrid. Blank = decided from Draup.]
FOCUS LENS (optional): [AI readiness / Cost takeout / Financial opportunity / Tech roadmap. Blank = balanced dossier, no lens tab.]
REGION (optional): [e.g. North America, India, Europe, DACH. Blank = global.]
FOCUS OFFERINGS (optional): [The 3 to 8 products or services you most want to sell here. Blank = derive from your site and Draup.]
SELLER OFFERING PAGES (optional): [URLs of your product or service pages. Blank = find them on your website.]
PARTNERS TO CONSIDER (optional): [GSIs, hyperscalers or ISVs you co-sell with. Blank = derive from Draup.]
PEER SET (optional): [4 to 6 peer companies. Blank = derive from Draup.]
DOSSIER DATE (optional): [today's date]

DOSSIER DATE AND TOOL NAMES: if DOSSIER DATE is blank or still shows the placeholder, use today's date. This prompt names Draup for Sales connector tools as they are listed at the time of writing. Connector versions can name a tool a little differently (with or without a _v3 ending, or with the words in another order, e.g. deals_get_landing_data and get_deals_landing_data). If a named tool is not in your connector, use the tool whose name and description return the same data, and add one line to the page's method notes (or its gaps list, if the page has no method notes) saying which tool you used instead. If no tool returns that data, say so on the page and carry on. Some Draup tools always read up to today whatever dates you pass (hiring timelines, tech stack trends): if DOSSIER DATE is in the past, say so on the page.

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
- Rules on what counts: keep Draup's usage index as the product's usage. A product with confidence below 0.2 is UNCONFIRMED: keep its index, set conf_low: true (the page draws it dashed), count it in install_base.unconfirmed, and never use it alone to Defend a tier. Report counts as High / Medium / Low by index plus how many are unconfirmed, and say in Definitions that confidence is Draup's certainty that the product is really in use; a product with last evidence more than 12 months before the dossier date is stale and dropped from counts (list it under stale_dropped); a product now owned by someone else (divested brand) is a stale mapping; a predecessor or split company (HP and HPE, EMC and Dell, VMware and Broadcom) is grouped under its current owner with a note. Say how many were changed or dropped.
- Rivals: get_product_competitors with the target id and the workloads tied to the seller's offerings, then get_account_tech_stack_products_v3 for the 3 to 6 main rival developers (exact developer names, e.g. "NetApp, Inc."; if a quoted name returns nothing, pull one sub-category without a developer filter, read the developer_company values, and retry with the exact value). Add the public clouds that would run the same workloads. Never page the full stack unfiltered; filter by developer OR by sub-category, not both with a workload.
- Build tiers by PRODUCT, not by Draup category (Draup files some storage and data-protection products under marketing or data-management categories). Typical tiers for infrastructure sellers: primary storage, data protection, converged and HCI, servers and compute, virtualization, devices, networking, AI and accelerated compute. For software sellers, use the seller's own product families. Each tier lists the seller's products (with usage, first and last dates) and other vendors' products (with developer and usage), a share count (seller products vs rival products), and opportunity: true where the seller has nothing and an offering in the fit map is Possible or better.
- Partner and rival at once: a vendor named as a partner on the seller's own pages (e.g. a hypervisor or HCI platform the seller resells) is never a displacement target. Hyperscalers and suites (AWS, Microsoft, Google, SAP, Salesforce and the like) are often partner and rival together: label them "Partner and rival", show them in the tiers, keep them out of rival share counts and displacement, and in Competition say where they compete and where to build on them. Check each one on the seller's own pages; if you did not, say so in gaps.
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
If the chat includes the Draup dossier renderer file (account-dossier-renderer.html): replace __TITLE__ with "[Target] Account Dossier" and __DATA__ with the JSON (escape every "</" as "<\/"), and publish that file unchanged otherwise. Then skip the page spec below.
Otherwise write the page yourself: put the JSON in <script id="data" type="application/json"> and draw every panel from it with plain JavaScript (no external chart or UI libraries), so the numbers on the page are exactly the numbers in the data.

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
```

## Chat version for ChatGPT and Microsoft 365 Copilot

A structured answer in the chat instead of an interactive page. Replace the `[bracketed]` parts in its INPUTS block.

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

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
One-page Draup brief on [Company]: bottom line, who to call and why now; 8 priorities in my function; revenue growth; competitor products in the stack rated Red/Amber/Green. Who I'm meeting: if I name someone, profile that person, or the 3 closest if not in Draup. Competitors to rate: any I name, or my saved competitors if I name none.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer (page or chat version).

```text
Now run “Buying committee map” for [Business function].
```

```text
Which of these priorities have the most hiring behind them?
```

```text
Is their budget growing or shrinking? Show the 3-year trend.
```

```text
Turn play 1 into a 90-word email to the first owner named on its play card.
```

## Tips for better results

- Give the company name: the interactive page searches by name and uses the website only to confirm the match (the chat version starts from the website). For a conglomerate, say which parent you mean.
- Fill in FOCUS OFFERINGS and SELLER OFFERING PAGES: the plays use your exact offering names, and a proof point appears only when Claude can read its source.
- Set FOCUS LENS when the meeting has one theme (AI readiness, Cost takeout, Financial opportunity, Tech roadmap) to add a scored lens tab; leave it blank for a balanced dossier.
- Add your main competitor (chat version), or save it with “Tell your AI about you”: finding it, or its absence, in the stack is often the most useful line.

## Related prompts

- [Buying committee map](../../prompts/02-buyers-and-stakeholders/buying-committee-map.md): The buying committee by role, from economic buyer to user, with remit, tenure, recent moves and the angle for each person.
- [Executive meeting brief](../../prompts/02-buyers-and-stakeholders/executive-meeting-brief.md): A bottom line and meeting card with objective, opener, lead plays, the ask and what to avoid, then how the executive operates and talking points.
- [Incumbent and competitor map](../../prompts/09-competitive-intelligence/incumbent-competitor-map.md): Each provider's share of active engagements, a vendor-by-workload heat grid, a where-to-play chart, and the platforms in use.
- [Strategic account plan](../../prompts/11-account-planning/strategic-plan.md): Objectives, relationship map, whitespace targets, risks, competitor position and a quarter-by-quarter action plan.
- [10-minute pre-call snapshot](../../prompts/01-account-research/precall-snapshot.md): Bottom line and who to contact first, then five lobby-length bullets: who they are, what just happened, where hiring in your function is moving, the priority closest to your offer, and one question to ask.
- [Is their budget growing or shrinking?](../../prompts/01-account-research/budget-posture.md): A verdict on whether the account's budget is growing, holding or shrinking, the deal size and pitch that fit, and who to take it to.

<details>
<summary>Under the hood: Draup tools this prompt typically uses</summary>

`account_transcripts_v3`, `accounts_executives_key_executives_v3`, `accounts_financials_revenue_by_it_spend_v3`, `accounts_financials_revenue_by_region_post_v3`, `accounts_financials_revenue_rnd_timelines_v3`, `accounts_hiring_summary_v3`, `accounts_partnerships_investments_v3`, `accounts_partnerships_mergers_v3`, `accounts_talent_flow_workforce_trends_v3`, `build_company_filters_v3`, `get_account_details_v3`, `get_account_executive_movement`, `get_account_financials_v3`, `get_account_id`, `get_account_key_solution_offerings_v3`, `get_account_priorities`, `get_account_priorities_v3`, `get_account_signals_v3`, `get_account_tech_stack_products_v3`, `get_deals_landing_data`, `get_deals_service_provider_v3`, `get_outsourcing_engagement_details_v3`, `get_outsourcing_summary_v3`, `get_priorities_top_workloads_v3`, `get_product_competitors`, `get_revenue_by_business`, `get_revenue_by_business_v3`, `get_signal_news_v3`, `get_tech_stack_trend_v3`, `get_top_signals_v3`, `get_transcripts_copilot_data`, `get_universe_companies_v3`, `recruitment_get_executives`, `talent_demand_top_business_function_v3`, `talent_demand_visualize_core_skills_v3`, `talent_demand_visualize_job_post_ym_v3`, `talent_demand_visualize_location_v3`, `talent_demand_visualize_workloads_v3`

Status: **tested live**. Prompt id: `research-account-dossier`.

</details>

---

[Back to Account research](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-team-and-stage) · [Playbooks](../../playbooks/README.md) · [Glossary](../../guides/glossary.md)
