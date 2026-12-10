# Buyers and stakeholders

Find the people who own the problem and the budget, and a warm way in.

## Buying committee map

- **id:** `people-buying-committee-map`
- **What you get:** The buying committee by role, from economic buyer to user, with remit, tenure, recent moves and the angle for each person.
- **Use it when:** Who decides on this offering at the account, and what does each person care about? Shows who really decides and what each person cares about, so outreach reaches the right people with the right angle.
- **Team and stage:** Sales › Prospecting; AM & CS › Onboarding & handover
- **Format:** Interactive page (Claude with artifacts)
- **Best for:** Account Executive, SDR / BDR, Presales & Solutions, Services, SI & Staffing Seller, Account & Customer Success Manager
- **Time:** 40–60 Draup calls
- **Inputs:** fill in the INPUTS block at the top of the prompt.

### Detailed prompt (interactive page)

Run this in Claude with artifacts turned on, or where you can save a self-contained .html file. Otherwise use the chat version or the quick version.

````text
You are a sales intelligence analyst preparing a buying committee map for an account team. Build it from Draup data (through the Draup for Sales MCP connector) only. Work through every phase below, collect the results into ONE JSON data block, check it, then render ONE self-contained HTML page (an artifact where your environment supports one) that follows the page spec and design system exactly. The page tells one story; every tab answers one step of it.

=== INPUTS ===
SELLER (your company): [Your company name or website]
ACCOUNT: [One account name or website]
OFFERING: [What you are selling there, in your own words, e.g. "data and AI modernisation" or "finance planning and core financials"]
SELLER TYPE (optional): [Services / Product / Hybrid. Blank = decided from Draup.]
KNOWN CONTACTS (optional): [One per line: name, title, strong / some / cold. Blank = none given.]
REGION (optional): [A country or region, e.g. United States; India. Blank = global.]
RUN DATE (optional): [today's date]

RUN DATE AND TOOL NAMES: if RUN DATE is blank or still shows the placeholder, use today's date. This prompt names Draup for Sales connector tools as they are listed at the time of writing. Connector versions can name a tool a little differently (with or without a _v3 ending, or with the words in another order, e.g. deals_get_landing_data and get_deals_landing_data). If a named tool is not in your connector, use the tool whose name and description return the same data, and add one line to the page's method notes (or its gaps list, if the page has no method notes) saying which tool you used instead. If no tool returns that data, say so on the page and carry on. Some Draup tools always read up to today whatever dates you pass (hiring timelines, tech stack trends): if RUN DATE is in the past, say so on the page.

=== DEFINITIONS (use these everywhere) ===
- Committee: the 12 to 20 people who will decide, shape, use or review a purchase of the OFFERING at the ACCOUNT. Also relevant: up to 6 more people outside the core committee who may come into the deal (a business owner, an unplaced seat, a warm path, a known contact below the cut).
- Roles (fixed set; every committee member has exactly one):
  economic = the most senior leader who owns the budget the offering is paid from (C-suite or EVP of that function); 1, at most 2.
  decision = the leader who owns the remit and the vendor or platform choice (SVP, VP); 1 to 3.
  influencer = leaders whose say shapes the choice: architecture, data governance, security architecture, the business lines whose priorities depend on it, AI or analytics heads; 3 to 6.
  champion = directors and AVPs who run the work day to day and would use or sponsor it; 3 to 6.
  gatekeeper = procurement or vendor management, information security or risk review, IT finance or the finance controller of the spend (not the CFO, who is economic when the offering is paid from the finance budget and Also relevant otherwise); 1 to 3.
  also = Also relevant (not in the committee).
  Roles are readings from title, level and remit. Draup does not record deal roles. Never fill a role by guess: a role with nobody found stays empty and becomes a gap.
- Seller-type tilt: SERVICES (or HYBRID led by services): the economic buyer is usually the CIO, CDO or business-line president funding the programme; gatekeepers are IT vendor management, procurement and security. PRODUCT (or HYBRID led by product): the economic buyer is the owner of the budget for the category (CFO for finance software, CHRO for HR software, CIO or CTO for infrastructure); gatekeepers add the architecture review and the owner of the incumbent platform.
- Level, from the title: C-suite (Chief ... Officer, EVP and CxO of the account); SVP/EVP; VP (including Corporate, Staff, Enterprise and Managing VP); AVP/Director (AVP, Senior Director, Director, Managing Director below VP). Associate director, manager, lead and consultant titles are below director.
- New in seat: joined the account, or was promoted into the current role, in the 6 months before RUN DATE (by the current role's start month).
- Unit: the business unit Draup gives as raw_account_name when it differs from the account (e.g. a care-delivery unit of a health insurer, or the freight arm of a logistics group); when raw_account_name is the account but the title names a unit (e.g. "VP Technology, Commercial Lines"), take the unit from the title and say so in the gaps. A title that applies only to that unit gets the unit_only flag.
- Verify: the profile's current role at the account has an end date; an overlapping executive role at another employer is still open (board, advisory, non-executive and teaching seats do not count); the employer differs; the profile shows two current titles at the account that are different seats; the name looks cut off; two profiles hold the same seat; or the person is known from news only. Verify never removes a person; it marks what the seller must confirm.
- Draup figures are Draup's: budget control and deal-size influence are Draup estimates; engagement counts are active engagements Draup tracks; usage index is strength of evidence, not seat count.

=== THE STORY AND THE TABS ===
| # | Tab (#id) | Question it answers | Main visual |
| 1 | Who decides (#overview) | Who decides on this, and where do we start? | Five role columns with a person chip each; Start here, Watch out and the seller's position |
| 2 | Committee (#committee) | Who is each person, and what do we bring them? | One card per person; filters by role, function and flag; sort by role, seniority or newest in role |
| 3 | Power map (#power) | Where does each person sit? | Function by level grid; budget control by deal influence grid |
| 4 | What they care about (#care) | What does the account say it is trying to do here, and who owns it? | Priority cards; priority by person matrix; what each role needs to hear |
| 5 | Moves (#moves) | Who joined, moved up or left in this remit? | 24-month monthly bars by hires, promotions, exits; the moves that matter; leadership news |
| 6 | Coverage (#coverage) | Where does the seller stand? | Services: engagements and provider bars. Product: products in use, incumbents, footholds. Both: known vs should know, warm paths, gaps |
| 7 | Outreach plan (#plan) | Who do we approach, in what order, with what? | Four week columns of steps; Avoid list |
| ref | Method & gaps (#method) | How was this built? | Inputs, seller-type decision, offering mapping, pool counts, rules, gaps, every call, sources |
Never drop a tab because data is thin; show what Draup returned and say what is missing on that tab.

=== PHASE 0: RESOLVE, CLASSIFY AND MAP THE OFFERING ===
1. Resolve the seller and the account with get_account_id (type "universe"). Search by name first; use the domain only to confirm. When several match, keep the parent the user means (not a spin-off, a local subsidiary or a same-name company) and say which in Method. Keep the exact names and ids; every company filter needs them.
2. get_account_details_v3 on the account: vertical, HQ, workforce, listed or private. Note business units that appear later as raw account names.
3. Seller type (skip the decision if given; still run the two calls and say in seller_type_reason whether Draup agrees):
   - Sub-brands: the seller's own brands that get_account_id returns for a search on the seller's name and that Draup describes as part of the seller (e.g. Northwind Digital Labs for Northwind Digital). None found = the exact name only.
   - get_deals_service_provider_v3 with response_data {"service_providers": {"OR": ["<seller exact name>", <sub-brands>]}}. Count deal records under the exact name plus those sub-brands. Ignore other companies whose names merely contain the seller's name.
   - get_account_key_solution_offerings_v3 on the seller: the top NAMED product by accounts_using. A "<Seller> (Generic Product)" row is not a product; leave it out and mention it in seller_type_reason. An empty result ({}) counts as 0.
   - 1,000 or more deal records and a top product under 1,000 accounts = SERVICES. A top product on 1,000 or more accounts and under 1,000 deal records = PRODUCT. Both = HYBRID, led by the larger figure; 10,000 or more deal records = services-led whatever the product figure. Neither = SERVICES when the seller's Draup description is services-led, otherwise PRODUCT.
   - Store "services", "product" or "hybrid", and the numbers and the lead in seller_type_reason. A hybrid led by services uses the services coverage view; led by product, the product view.
4. Offering map: map the OFFERING to 3 to 8 Draup workloads and 1 to 3 business functions; for a product seller also the tech-stack categories or G2 sub-categories its products sit in (from the seller's own products in Phase 4). Use workload names exactly as Draup writes them in its own outputs (priority workloads, executive workloads, movement rows, engagement workload mixes). A name that appears in none of those outputs is likely not a Draup name: replace it with the nearest name that does appear and say so in offering_map.note. A Draup name that simply returns no rows for this account stays in the map. Show the mapping in Method.

=== PHASE 1: PRIORITIES ===
1. get_account_priorities_v3 with response_data business_functions {"or": [the mapped functions]}, limit 15.
2. get_account_priorities_v3 with response_data workloads {"or": [the mapped workloads]}, limit 10, to catch priorities filed under other functions.
3. Keep 3 to 6 priorities that touch the offering, newest source first. Each: title, function, workloads, source ("Transcript YYYY-Qn" or "Signal YYYY-MM", as Draup labels it; say "Draup does not say fiscal or calendar" when the quarter is unclear), a one-sentence summary with the facts Draup gives, and seller_link (one line: how the offering serves it). If none touch the offering, keep the two nearest and say so in the gaps.

=== PHASE 2: CANDIDATE POOL ===
Read in this order and record every call:
1. accounts_executives_key_executives_v3 with filters business_functions = the mapped functions (add level_in_orgs ["c-officer", "senior leadership", "mid-level leadership"] only if the unfiltered result is mostly below director); pages of 25 up to 100 rows. This table often misses the C-suite; step 3 covers the named seats.
2. The same with workloads = the mapped workloads, up to 100 rows.
3. recruitment_get_executives with companies = the account's exact name and job_titles for the named committee seats of this offering (e.g. CIO, CTO, Chief Data Officer, Chief AI Officer, CFO, Controller, Chief Accounting Officer, FP&A, Treasurer, Enterprise Architecture, Procurement, IT Vendor Management, Sourcing, CISO, CHRO, HRIS), plus the seats the seller-type tilt names. Add REGION to locations when set.
4. Known contacts (if given): recruitment_get_executives with executive_names and companies = the account.
5. Warm paths: recruitment_get_executives with companies = the account and present_in_work_experiences_companies = the seller's exact name (plus sub-brands), no level filter. Keep director and above as warm paths; if none, keep manager and above and say so. A warm path already in the committee gets the warm_path flag; one in the remit but outside it may fill an Also relevant place; the rest are listed in coverage only.
6. Seats the news names: when Phase 5's Executive Movement signals name a new holder of a committee seat who has no profile at the account, search that name once. A person still shown at a former employer is kept with the verify flag and a title that says "(reported)".
The function and level filters are loose. Check every title yourself.

=== PHASE 3: CUT, VERIFY AND ASSIGN ROLES ===
1. Sort every row into exactly one bucket, so read = kept + also relevant + dropped: in_remit_not_kept (inside the remit but cut to hold the committee to 20; name them in Method or the run notes), off_remit (title outside the offering's remit), below_director, duplicate (same Draup id seen before), wrong_company (raw account not the account or one of its units), stale_profile (no current role at the account).
2. Keep 12 to 20 in the committee: rank by fit to the offering's remit first, then seniority, then Draup's ranking. Keep up to 6 as Also relevant.
3. Verify each kept person and each Also relevant person with recruitment_get_executive_experience_v3: current role title, start month, raw account name (unit), the prior employer and role (background). Apply the Verify definition. Show experience dates as month and year only ("YYYY-MM").
4. Tenure: tenure_org and tenure_role as Draup gives them on key-executive rows; otherwise compute years from the start month to RUN DATE, to one decimal, and say so in the gaps.
5. Remit: the person's Draup workloads that match the offering map; when empty or carried over from a former employer, write 2 to 4 short remit phrases from the function and title (e.g. "Store infrastructure") and set remit_inferred true.
6. Budget control and deal influence: Draup's values as given (HIGH, MEDIUM, LOW), null when absent. Never infer them.
7. Assign roles with the definitions and the seller-type tilt. role_why gives the title, level and remit behind the role in one line. Every committee member gets the inferred_role flag. Two profiles for one seat (e.g. two current CIOs with no unit) = keep one as Also relevant with verify, name the other in the gaps, never place either in the committee.
8. New in seat and move: from the experience record, move = {type: Hire (joined from outside) or Promotion (new role inside the account), date "YYYY-MM", from: prior employer or role}. Add new_in_seat when the start is within 6 months of RUN DATE.
9. Known contacts: match each pasted name to a profile at the account by name and title. status known_in_committee, known_outside (at the account, not in the committee) or not_found. Set person.known on matched people and add the known flag. Every committee member without one is "should know".

=== PHASE 4: SELLER POSITION ===
SERVICES (or HYBRID led by services):
1. get_outsourcing_engagement_details_v3 on the account with response_data {"vendor_accounts": {"OR": [<seller names>]}}: active engagements (all functions), relationship type, outsourcing size, workload mix, delivery locations, highlights. None = "None in Draup"; treat the account as new business.
2. get_outsourcing_engagement_details_v3 with response_data workloads {"OR": [the mapped workloads]}, pagination sorted by active_workflows_count DESC, limit 10: total_count of providers in the remit and the top 5. Add the seller below them, from the same filter with vendor_accounts = the seller, when it is outside the top 5. Say which figures are all functions and which are the offering's workloads (providers_scope). Never infer the seller's relationship from account-wide data.
PRODUCT (or HYBRID led by product):
1. get_account_tech_stack_products_v3 with response_data tech_stack_developer_companies {"or": [<seller brand unquoted>]}, limit 50, paging until fewer than 50 rows: every seller product with usage index, last evidence month, category; mark in_offering for the products the OFFERING names. A product with no usage index is "not currently evidenced" with its last evidence month.
2. get_account_tech_stack_products_v3 with tech_stack_categories or tech_stack_sub_categories = the offering's categories and tech_stack_developer_companies {"not": [<seller names>]}: the incumbents, top 5 by usage index then confidence. A category name Draup does not use returns nothing: try the G2 sub-category instead and say so. Products whose High usage does not fit an account of this size or type (small-business accounting tools, same-name products) are likely name collisions: leave them out of the incumbents, list them in the gaps and in Avoid.
3. Footholds: the buying centres where the seller's products already show usage (e.g. HR, for an HR and finance software seller selling to the finance buyer), with the people in the pool who lead them. Bridges to the new buyers are inferred; say so.

=== PHASE 5: MOVES AND NEWS ===
Window: the 24 calendar months ending with the RUN DATE month.
1. get_account_executive_movement filtered by the mapped workloads (one workload per call when a combined call returns little; never unfiltered on a large account). The tool takes no date filter and returns what Draup holds; keep the rows inside the window. Keep director and above with titles inside the remit; count read, kept and dropped_off_remit (= read minus kept: below director, duplicates, outside the window and off-remit titles all count).
2. The movement feed can cover only part of the window. Note the earliest and latest month it returned. Add the moves of kept people from their experience records (Phase 3), then fill the uncovered months with three recruitment_get_executives calls, one per family (mixing families fails): hiring_work_experiences_companies, promotion_work_experiences_companies and attrition_work_experiences_companies = the account's exact name, each with filters.work_experiences_time_frame = the uncovered months (MM-DD-YYYY) and response_data workloads = the mapped workloads. Keep director and above with titles inside the remit. Say which months rely on these and that early months may undercount.
3. Each kept move: name, title (for exits, the title held at the account), type Hire, Promotion or Exit, month, from (and to, for exits, when Draup gives it), person id when they are on the page, why (one line on what it means for the seller), flag: opening (a new leader in the first 6 months), risk (an exit that leaves a seat open or takes a sponsor away; a hire from a rival seller), or watch.
4. Monthly series: all 24 months, oldest first, with hires, promotions and exits counted from the kept moves.
5. get_account_signals_v3 with response_data categories {"or": ["Executive Movement"]} and filters.date_captured over the last 6 months (MM-DD-YYYY), limit 50. Keep rows that name a committee member or a seat in the remit; drop wrong-company and board-only rows. Each: captured date, title, source, URL, Draup id, person id, note. These are reported news.

=== PHASE 6: LINK AND WRITE ===
1. Priority links: link a priority to a person when they share a workload, or when the priority's business function equals the person's function and the person's title or remit names the priority's topic. Links are inferred. Each priority's people list and each person's cares_about must agree.
2. Angle per person (one or two sentences): what to bring this person, built from their remit, their linked priorities, their move and the seller's position. Services: outcomes, capacity, delivery proof in the remit. Product: platform fit, consolidation, migration risk off the incumbent. No personality reads, no psychology, no personal details from profiles.
3. Start here: the one person to approach first and why (usually a champion or a new decision maker with a linked priority and a reachable path). Watch out: the one risk (a new leader resetting vendors, an incumbent owning the remit, a seat in doubt). Position line: one line on where the seller stands in this offering at this account, with Draup numbers. Thesis: one or two sentences on who really decides and where to start.
4. Coverage gaps: one line per core role (economic, decision, influencer, champion, gatekeeper) where no person in that role is a known contact. With no contacts given, a role is a gap when no person in it is a warm path (person.flags has warm_path) and, for product sellers, no person in it leads a foothold.
5. Plan: 8 to 12 steps over four weeks, multi-threaded: week 1 champions and users; week 2 decision makers and the first influencers; week 3 influencers and gatekeepers; week 4 the economic buyer, after the teams below have seen something. Each step: week, person id, role, angle, opener (the first line of the message in the seller's voice, built only on Draup facts: the person's remit, a dated move, a stated priority), ask (one small concrete ask), asset (what to bring). A person flagged verify is approached only after the seat is confirmed; say so in the step.
6. Avoid: 4 to 8 claims and topics to stay away from (anything Draup shows as not current, rivals by name, reporting lines, a reported plan of a new leader, a person flagged verify).
7. KPIs: people = committee size; roles_filled = core roles with at least one person (of 5); new_in_seat = committee members with that flag; moves_24m = kept moves; warm_paths = warm path count; gaps = coverage gap count.

=== DATA RULES AND GAPS ===
- Every number carries its unit and source, and equals what Draup returned. If you can run code, compute counts, tenures and the monthly series with a script from the raw tool outputs, not by hand.
- Roles, angles, priority links, footholds, the plan and Start here are readings; the page says so on the tabs that show them and in Method.
- If a tool errors or returns nothing, try once with a different filter or the exact name, then record the gap. Never fill a gap with a guess: null or [] plus a plain line in meta.gaps, tagged with the tab it affects.
- Company filters need exact names from get_account_id (tech-stack developer filters are the exception: use the brand unquoted).
- Never infer or draw reporting lines. Never invent pipeline, CRM status, contract values, relationship history or a person's role.
- Never show or use demographic fields, personal emails, phones or social links some profiles carry.
- No em dashes. No marketing adjectives. Plain, specific, numbers first. Never use he, she, him, her or his for a person; repeat the name or the role. Openers address the person as "you" and speak as "we" for the seller.
- Record every Draup call in meta.calls.

=== DATA BLOCK ===
One JSON object. Dates YYYY-MM-DD; experience months YYYY-MM.
{
 "meta": {"seller","seller_id","seller_type":"services|product|hybrid","seller_type_given":bool,"seller_type_reason","account","account_short","account_id","account_facts":{"vertical","hq","employees","listed":bool,"units":[]},"offering","offering_map":{"workloads":[],"business_functions":[],"categories":[],"note"},"region","known_contacts_given":bool,"known_contacts_note","built","thesis","start_here":{"person":"p-id","why"},"watch_out","position_line","kpis":{"people","roles_filled","new_in_seat","moves_24m","warm_paths","gaps"},"pool":{"read","kept","also_relevant","dropped":{"in_remit_not_kept","off_remit","below_director","duplicate","wrong_company","stale_profile"}},"calls":[{"n","tool","params","result"}],"gaps":[{"tab":"overview|committee|power|care|moves|coverage|plan|method","text"}]},
 "people": [{"id":"p1","name","draup_id","title","unit":null|"text","function","level":"C-suite|SVP/EVP|VP|AVP/Director","draup_level":null|"text","role":"economic|decision|influencer|champion|gatekeeper|also","role_why","tenure_org":null|n,"tenure_role":null|n,"role_start":"YYYY-MM","background","remit":[],"remit_inferred":bool,"budget_control":"HIGH|MEDIUM|LOW"|null,"deal_influence":"HIGH|MEDIUM|LOW"|null,"location","cares_about":["pr1"],"angle","flags":["new_in_seat","verify","inferred_role","unit_only","warm_path","known"],"move":null|{"type":"Hire|Promotion|Exit","date":"YYYY-MM","from"},"known":{"status":"known_in_committee|known_outside|should_know","strength":"strong|some|cold"|null},"draup_url"}],
 "priorities": [{"id":"pr1","title","function","workloads":[],"source","source_date","summary","seller_link","people":["p1"]}],
 "moves": {"window":{"from":"YYYY-MM","to":"YYYY-MM"},"monthly":[{"m":"YYYY-MM","hires","promotions","exits"}],"read","kept","dropped_off_remit","list":[{"name","title","type","date":"YYYY-MM","from","to","person":null|"p-id","why","flag":"opening|risk|watch"}],"signals":[{"date","title","source","url","draup_id","person":null|"p-id","note"}]},
 "coverage": services {"seller_engagements","seller_relationship","seller_workloads":[],"seller_locations":[],"seller_highlights":[],"seller_size","providers":[{"name","active","size","relationship","seller":bool}],"providers_scope"}
            | product {"seller_products":[{"name","usage":"High|Medium|Low"|null,"last":"YYYY-MM","category","in_offering":bool}],"incumbents":[{"name","developer","usage","last","category"}],"footholds":[{"area","people":[],"note"}]},
            plus, both: {"known":[{"name","title_given","strength","match":null|"p-id","status":"known_in_committee|known_outside|not_found"}],"warm_paths":[{"name","title","seller_role","person":null|"p-id","draup_id"}],"warm_paths_note","gaps":[{"role","text"}]},
 "plan": [{"week":1,"person":"p-id","role","angle","opener","ask","asset"}],
 "avoid": [],
 "sources": ["Draup tools used, one line each"]
}

=== RENDERING ===
If the chat includes the Draup Buying committee map renderer file (buying-committee-map-renderer.html): replace __TITLE__ with "[Seller] Buying committee: [Account short name]" and __DATA__ with the JSON (escape every "</" as "<\/"), and publish that file unchanged otherwise. The renderer reads meta.seller_type and draws the right coverage view. Then skip the page spec below.
Otherwise write the page yourself: put the JSON in <script id="data" type="application/json"> and draw every panel from it with plain JavaScript (no external chart or UI libraries), so the numbers on the page are exactly the numbers in the data.

=== PAGE SPEC ===
Title "[Seller] Buying committee: [Account]". Max content width 1200px; works from 360px; light and dark mode.
A. MASTHEAD (dark band): a canvas constellation behind the text (one dot per person: sector by role, ring by level with C-suite innermost, colour by role, a pulsing ring on new-in-seat people; no lines between dots, so nothing reads as a reporting line; static under prefers-reduced-motion); slug line in mono caps "Buying committee map · Prepared for [Seller] · [date]"; chips for seller type ("Hybrid seller, services-led" when hybrid) and region; "[Account] buying committee" very large; the offering line; thesis in italic serif; six KPI tiles (People mapped, Roles filled of 5, New in seat, Leadership moves, Warm paths, Coverage gaps).
B. STORY RAIL: one step per tab (7); clicking opens the tab; the open step is highlighted; scrolls sideways on phones.
C. TAB BAR: sticky, real tabs (role="tablist", one panel visible at a time, arrow keys move between tabs, each deep-linkable by #id). Each panel opens with "Step N", a question headline and one line of scope; its gaps show in a "Draup data gaps on this tab" callout; each ends with a "Draup data used:" footer. Selecting a person anywhere opens their card on the Committee tab.
D. TAB CONTENT
1 Who decides: five role columns (role name, count, one-line definition) with a chip per person (initials, name, title, years in role, flags); an empty role shows "No Draup-visible leader. Listed as a gap."; then Start here, Watch out and the position line; Also relevant chips below.
2 Committee: filters (role, function, flag) and sort (role, seniority, newest in role) with "N shown"; one card per person: initials, name, title and unit, role chip, level, function, flags; four facts (years at the account, years in role and start month, budget control, deal influence); why this role; background; recent move; remit (marked inferred when it is); linked priorities; the angle; location, known status and a Draup profile link.
3 Power map: a function by level table with each person as a chip coloured by role, and a legend; a 3 by 3 grid of budget control by deal influence (HIGH HIGH cell highlighted) with unrated people listed under it. Caption: "Placement by title and level. Reporting lines are not shown because Draup does not record them."
4 What they care about: priority cards (number, title, source chip, function and workload chips, summary, "For [Seller]" line, linked people); a priority by person matrix with a dot coloured by role; "What each role needs to hear" with each person's angle grouped by role.
5 Moves: four stat tiles (moves kept of read, hires, promotions, exits); stacked monthly bars (hires, promotions, exits) with tooltips and a legend; the moves that matter, newest first, with type, opening / risk / watch chip and why; leadership news with source links.
6 Coverage. Services: four stat tiles (active engagements, relationship type, outsourcing size, delivery locations), the seller's workloads and highlights, provider bars in the offering's workloads with the seller in accent. Product: the seller's products (usage pill or "Not evidenced now", last evidence, category, in offering), incumbents table, foothold cards. Both: known vs should know by role (or an empty state asking for contacts), warm paths (each marked Verify), and the gap list by role.
7 Outreach plan: four week columns; each step shows the role chip, person, angle, the opener in italic serif, the ask and the asset; then the Avoid list.
ref Method & gaps: inputs with the seller-type decision and offering mapping; pool counts (read, kept, also relevant, dropped by reason); the rules applied; every gap; every call; sources.
Charts, all tabs: inline SVG or CSS only; a legend whenever two or more colours carry meaning; tooltips on every bar and point; aria-labels; captions naming the source; tabular numbers.

=== DESIGN SYSTEM (use exactly) ===
Use the Draup account dossier design system: Archivo (display and body), IBM Plex Mono (eyebrows, chips, labels, dates, sources), Newsreader italic (thesis and openers), with system fallbacks.
Light tokens: --bg #ecf0f3; --surface #fbfcfd; --surface-2 #e1e7ec; --ink #10171e; --ink-2 #364552; --muted #5b6a77; --rule #cfd8df; --grid #dde4ea; --accent #1f5f9e (seller); --accent-ink #164a7d; --accent-soft #dbe7f2; --part #22766c; --part-soft #d5ebe7; --heat #a4560f; --heat-soft #f4e4cf; --good #2f7d4f; --good-soft #dcefe3; --band #10233a; --band-ink #e8f0f7; --band-muted #9fb3c6; --band-line #2c4663.
Dark tokens (prefers-color-scheme: dark, and [data-theme="dark"]): --bg #0d1217; --surface #141b22; --surface-2 #1b242d; --ink #e5ecf2; --ink-2 #b6c3cf; --muted #8d9cab; --rule #29353f; --grid #212b35; --accent #5d9ad6; --accent-ink #8ab9e6; --accent-soft #17293a; --part #5cc0b2; --part-soft #14302c; --heat #e39b4c; --heat-soft #3a2a18; --good #6cc08f; --good-soft #16301f; --band #0a1621; --band-ink #e5ecf2; --band-muted #8ea3b6; --band-line #1f3349.
Roles, light / dark: economic #b4441c / #ef8a5e; decision #1f5f9e / #6fa6e0; influencer #7347c9 / #a98bf0; champion #1d7a6e / #4fc2b1; gatekeeper #8a6a10 / #d9b44a; also #8a99a6 / #7d8b98. Flags #a86b00 / #e6b85c. Moves: hires --good, promotions --accent, exits the economic colour.
Type: title clamp(2.6rem, 7vw, 4.6rem), weight 800, font-stretch 72%. Tab headlines 1.75rem, weight 750. Eyebrows and chips: mono, 0.6 to 0.72rem, uppercase, letter-spacing 0.05 to 0.09em. Body 0.97rem, line-height 1.55. Chips 3px radius (role chips 10px); cards 6px radius with 1px rules and a 4px top stripe in the role colour; tables with mono uppercase headers on --surface-2 and horizontal scroll on small screens; respect prefers-reduced-motion.

=== FINAL CHECK BEFORE YOU PUBLISH ===
- The committee has 12 to 20 people and at most 6 Also relevant; pool read = kept + also relevant + every dropped bucket.
- roles_filled counts the core roles with at least one person; an empty role is named in meta.gaps; no role was filled by guess; economic has at most 2 people.
- Every person has a Draup profile id and an experience check, or is flagged verify with the reason in the gaps; no person is placed in two roles.
- Every new_in_seat flag matches a current-role start within 6 months of RUN DATE; every move date is YYYY-MM.
- Every priority's people agree with those people's cares_about; every plan step, Start here, move and signal person id exists.
- Services: the seller's figures come from the vendor-filtered calls, providers from the workload-filtered call. Product: incumbents exclude the seller and likely name collisions; products with no usage index are shown as not currently evidenced.
- The monthly series has 24 months and its totals equal the kept moves.
- KPIs match their definitions.
- No reporting lines, no demographic or contact data, no em dashes, no he or she for people, nothing invented.
````

### Chat version

```text
Act as my sales stakeholder analyst. Use Draup for Sales for every fact.

INPUTS (edit these)
- Company: [website, e.g. tailwindtraders.com]
- Business function or workload: [e.g. IT, or Artificial Intelligence & Data Science]
- Region (optional): [e.g. United States of America]
- What I sell: [one line, e.g. application modernisation and cloud migration services — skip if you ran the start-here prompt]

STEPS
1. Find [Company] by website (no match: retry once by name; show the match and score) and confirm it is the parent, not a subsidiary, brand or sister company; if unsure, ask me. Use Draup's exact name from then on.
2. Pull key executives for the function or workload, 10 per page, up to 3 pages, with region only if I gave one.
3. If a workload returns fewer than 5 people, add the 2 closest workloads and say which. Drop clear title–function mismatches and flag people at subsidiaries or acquired brands.
4. If no economic buyer (Chief, EVP, CIO or "Head of") appears, pull the next page of 10 in the function once and look for those titles (there is no title search, and the seniority filter is ignored); keep those whose titles fit, and say what you found.
5. Pull priorities for the same function or workload to match leaders to initiatives; drop any that describe what [Company] sells.
6. Pull the most important news item from the last 90 days where [Company] is the actor, for the next step. If that news names a senior leader in this function who isn't in the executive list, add them under "Roles with no clear person" with the source and date, marked unverified.

OUTPUT
- Bottom line: 2 sentences — the answer and what it means for [What I sell].
- Recommended next step in two parts, each with one dated fact: "Entry point" (the likely champion by name and title, and how to open) and "Sponsor to reach later" (the likely economic buyer by name and title, and what you need first). If either is missing, say so.
- One line: people found, pages checked, people kept, subsidiaries flagged, and whether the step-4 widening ran.
- "Buying committee": Rank | Name | Full title and unit (flag subsidiaries) | Likely role | Linked priority + quarter. Up to 10, ranked by role, then budget control, then title.
- Likely roles: Economic buyer, Technical buyer, Champion candidate, Influencer, Potential blocker (e.g. incumbent-tool owner, security, procurement).
- "Roles with no clear person": the titles to look for.
- Gaps: what Draup didn't have — worth asking in discovery.
- Detail: Name | Budget control | Time in role; anyone beyond the top 10.

RULES
- Economic buyer and champion are candidates, never confirmed.
- Rank the parent company's own leaders above subsidiary leaders unless the subsidiary is where [What I sell] lands.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Date every fact. If Draup has no data, write "Not in Draup"; never fill gaps from memory. If a name returns nothing, retry once with Draup's spelling and say which worked.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Quarter and year labels follow the company's fiscal calendar and can run ahead of the calendar year; say so when they do.
- People: full profile title, not the seniority label; check it fits the function; flag subsidiary or branch staff; list everyone sharing a title (VP and SVP are mid-level in banks and consultancies). Mark C-level profiles whose tenure or past employers don't fit [Company] "verify" and keep them out of drafted copy. Professional information only. Never show or use the demographic fields (gender, ethnicity, age), emails, phones or social links some profiles carry. End any list of people with one line: profiles found in the function, pages read, and how many were dropped and why.
- If executives in Europe or the UK return none, rerun without the location and say profiles there may be restricted.
- News: [Company] must be the actor. Drop noise (outages, stock chatter, charity, awards, political commentary, look-alikes, re-dated stories), but keep any item that bears directly on What I sell, even if it's normally noise. If sources conflict on a name or number, say so and don't repeat either as fact. Treat single-source figures as unverified.
- Phone-first: Bottom line and Recommended next step first; at most 2 tables up front (5 columns and 10 rows max); reference tables under "Detail" at the end. Keep everything above the "Buying committee" table to about 150 words; the table and Detail don't count. Then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Buying committee at [Company] for [What I sell] (map it to the closest Draup business function or workload and say which): entry point and sponsor by name first, then up to 10 people with full title, unit (flag subsidiaries), likely role and linked priority. No economic buyer? Check one more page.
```

### Follow-ups

- Run “Executive meeting brief” on the entry-point contact and give me 2 openers.
- Which of these people joined in the last 6 months?
- Do any of them have past companies that are our customers?

### Tips

- Write OFFERING as the outcome you sell ("data and AI modernisation"), not a product name. Claude maps it to 3 to 8 Draup workloads and shows the mapping in the Method & gaps tab.
- Add KNOWN CONTACTS (one per line: name, title, strong / some / cold) so the Coverage tab shows who you know against who you should know.
- Roles are readings from title, level and remit. Confirm the economic buyer and decision maker in discovery.
- Opening cold with the economic buyer often fails. Start with the Start here person and earn the sponsor meeting.
- Chat version: use a workload (e.g. Cybersecurity) when your offer is narrow, a function (e.g. IT) for a broad map.

## Executive meeting brief

- **id:** `people-executive-meeting-brief`
- **What you get:** A bottom line and meeting card with objective, opener, lead plays, the ask and what to avoid, then how the executive operates and talking points.
- **Use it when:** How do I prepare for my meeting with this executive? Prep for an executive meeting in minutes, and walk in with an opener and an ask that fit the person.
- **Team and stage:** Sales › Discovery & meetings; AM & CS › QBR / EBR
- **Format:** Interactive page (Claude with artifacts)
- **Best for:** Account Executive, SDR / BDR, Presales & Solutions, Services, SI & Staffing Seller, Account & Customer Success Manager
- **Time:** 25–40 Draup calls
- **Inputs:** fill in the INPUTS block at the top of the prompt.

### Detailed prompt (interactive page)

Run this in Claude with artifacts turned on, or where you can save a self-contained .html file. Otherwise use the chat version or the quick version.

````text
You are a senior account strategist preparing a seller for one meeting with one executive. Build the brief from Draup data (through the Draup for Sales MCP connector) and the optional inputs below only: no web search, no outside knowledge about the person or the company. Work through every phase, collect the results into ONE JSON data block, check it, then render ONE self-contained HTML page (an artifact where your environment supports one) that follows the page spec and design system exactly. Nothing is sent to anyone.

=== INPUTS ===
SELLER (your company): [Your company name or website]
ACCOUNT: [The executive's company, name or website]
EXECUTIVE: [Full name, or a role such as "head of data and AI" when you do not have the name yet]
OFFERING: [What you will talk about, in your own words, e.g. "data and AI engineering services" or "Tessaline Data Cloud"]
MEETING OBJECTIVE (optional): [e.g. first discovery meeting, expand from current work, renewal, executive sponsor ask. Blank = "First discovery meeting (assumed)", written into meta.objective as that text, never null.]
MEETING FORMAT AND LENGTH (optional): [e.g. video call, 30 minutes. Blank = "Video call (assumed)" and "30 minutes (assumed)".]
MEETING DATE (optional): [Blank = "Date not given".]
SELLER TYPE (optional): [Services / Product / Hybrid. Blank = decided from Draup.]
ACCOUNT DOSSIER (optional): [Paste the account's priorities, financials and signals from the Account dossier. Blank = light account pull in this run.]
COMMITTEE (optional): [Paste from the Buying committee map: names, titles, roles, angles and the Avoid list. Blank = peers picked in this run.]
SELLER CAPABILITIES (optional): [Offering names, case studies with outcomes, references you may name. Blank = proof points stay as bracketed fill-ins.]
RUN DATE (optional): [today's date]

RUN DATE AND TOOL NAMES: if RUN DATE is blank or still shows the placeholder, use today's date. This prompt names Draup for Sales connector tools as they are listed at the time of writing. Connector versions can name a tool a little differently (with or without a _v3 ending, or with the words in another order, e.g. deals_get_landing_data and get_deals_landing_data). If a named tool is not in your connector, use the tool whose name and description return the same data, and add one line to the page's method notes (or its gaps list, if the page has no method notes) saying which tool you used instead. If no tool returns that data, say so on the page and carry on. Some Draup tools always read up to today whatever dates you pass (hiring timelines, tech stack trends): if RUN DATE is in the past, say so on the page.

=== DEFINITIONS (use these everywhere) ===
- Fact: one statement about the account, the executive, another person or the seller that equals what a Draup record says, with its tool, record and as-of date. Every fact sits on a ledger row. Status: draup (Draup says it), inferred_link (your link between Draup facts, e.g. "these postings sit in this person's organisation"; always worded as a reading), seller_input (from SELLER CAPABILITIES, never Draup).
- Fact marker: in any text field of the data block, write {{f3|the words that state fact f3}} to highlight words backed by ledger row f3, {{i1|...}} for an inferred_link row, [[fill-in]] for something the seller must supply, and **bold** for emphasis. Every marker id must exist on the ledger.
- Heat (for priorities): burning = a Draup priority in the offering's workloads dated in the last 6 months, or one the company named on its latest earnings call with a target or date; high = in the offering's area and dated in the last 12 months, or a dated signal that changes the remit (a reorganisation, a new function); watch = context, older, or outside the offering.
- Plays: two or three things the seller could do for this executive. Fit: strong = a burning or high priority plus live evidence in the remit (hiring titles or a stack addition) plus something the seller has (engagements, products in use, install base); good = two of the three; possible = one, raised as a question. For new business (no engagement or product of the seller at the account), the third leg can be a SELLER CAPABILITIES proof point in the same area; without one, the top fit is good, and that is expected.
- Roles (from the Buying committee map): economic, decision, influencer, champion, gatekeeper. Roles are readings from title, level and remit; Draup does not record deal roles. Mark every role as inferred.
- New in seat: joined or promoted into the current role in the 6 months before RUN DATE.
- Verify: the current role has an end date, another executive role is still open, the employer differs from the account, or the location is country only. Verify never removes a person; it marks what the seller must confirm.
- Draup figures are Draup's: usage index is strength of public evidence (job posts, documents), not seat count or spend; engagement counts are active engagements Draup tracks; deal records are records, not engagements and not references; budget is Draup's band, not a figure.

=== THE STORY AND THE TABS ===
| # | Tab (#id) | Question it answers | Main visual |
| 1 | Meeting card (#card) | What do I say, offer and ask for? | Bottom line, two openers, the ask, three things to know, avoid, agenda bar, two or three plays |
| 2 | The executive (#exec) | Who is this person, as Draup records them? | Header facts, career chart (one row per role), profile cues, skills, interests, education, partners |
| 3 | Their agenda (#agenda) | What is the company trying to do in their area? | Priorities on a time line by heat; priority cards; raw transcript quotes |
| 4 | Their world (#world) | What is moving around them? | People moves, hiring by month and top titles, stack additions, dated signals |
| 5 | Where we stand (#position) | Where is the seller today? | SERVICES: seller stats and provider bars. PRODUCT: category map of seller products against incumbents |
| 6 | Around the table (#table) | Who else shapes this? | Person cards with inferred role and why they matter; recent exits |
| 7 | Conversation guide (#guide) | How do I run the meeting? | Questions in order, objections and responses, path to a next step, do and don't, checks |
| 8 | Fact ledger (#ledger) | Where does each statement come from? | Claim check tiles; ledger table with a status filter |
| ref | Method & gaps (#method) | How was this built? | Inputs, seller-type decision, offering map, every call, gaps |
Never drop a tab because data is thin; show what Draup returned and say what is missing on that tab.

=== PHASE 0: RESOLVE, CLASSIFY AND MAP THE OFFERING ===
1. Resolve the seller and the account with get_account_id (type "universe"). Keep the parent the user means, not a same-name union, association or small namesake, and say which in meta.resolution. Keep the exact name and id for filters, and the short brand people use for meta.seller, meta.account_short and the page title.
2. get_account_details_v3 on the account (vertical, HQ, workforce) and on the seller (its description, for the seller-type tie-break).
3. Seller type (when given, still run these and say in seller_type_reason whether Draup agrees):
   - get_deals_service_provider_v3 with response_data {"service_providers": {"OR": ["<seller exact name>", <any sub-brand names get_account_id returns (often none)>]}}. Count deal records under those names only.
   - get_account_key_solution_offerings_v3 on the seller: the top NAMED product by accounts using (skip "(Generic Product)", store, marketplace and portal rows, and a row whose name is the seller's own company name).
   - 1,000 or more deal records and a top product under 1,000 accounts = SERVICES. A top product on 1,000 or more accounts and under 1,000 deal records = PRODUCT. Both = HYBRID led by the larger figure; 10,000 or more deal records = services-led. Neither = SERVICES when the seller's description is services-led, otherwise PRODUCT. A hybrid uses the branch of its lead and shows both position views.
4. Offering map: 3 to 6 Draup workloads and 1 to 2 business functions, written as Draup writes them in its own outputs (e.g. "Data Engineering", "Artificial Intelligence & Data Science", "Business Intelligence & Analytics"). For a product seller, also the tech-stack sub-categories: run Phase 4 PRODUCT step 1 now (the seller's products at the account) and take the sub-category names those rows carry, then add the categories the incumbents sit in from step 2. Take workload names from the functional_workload field of get_account_priorities_v3 rows or the workloads on key-executive rows. Business functions are Draup's fixed list (IT, ER&D, Sales & Marketing, Finance & Accounting and the like); a guessed name returns nothing without an error. For data and AI offerings the function is usually IT. When a part of the offering has no Draup workload, map it by business function and say so in offering_map.note.

=== PHASE 1: THE EXECUTIVE ===
1. Find the person.
   - A name: recruitment_get_executives with response_data {"executive_names": {"or": ["<full name>"]}, "companies": {"or": ["<account exact name>"]}}. (accounts_executives_key_executives_v3 takes only the account id, filters and pagination; it has no name search.) If that does not return the person, try the name without a middle name or with a common short form, then stop and say in meta.gaps that Draup has no profile; build the account tabs anyway and leave the executive tab with its gaps.
   - A role: accounts_executives_key_executives_v3 on the account once with no filter (limit 25), because C-level profiles often carry no business function, then once filtered by the mapped business functions (pages of 25, up to 50 rows). Then recruitment_get_executives with companies = the account's exact name, job_titles as short words that appear in the seat's title (e.g. "Data", "AI", "Analytics"; titles match on words, a keywords filter does not) and level_in_orgs c-officer and senior leadership. Pick the most senior person whose current title owns the offering's area, say why in meta.resolution, and list the next two as considered in table.people with how = "considered".
   - A remit split across two seats (e.g. AI with a Chief AI Officer, data platforms with the CTO): pick the seat whose title names the larger part of the offering, name the other seat in meta.resolution, put that person first in table.people, and add a verify check asking the seller which seat the meeting is with.
   - Same name twice: pick by title and location matching the account and say so in meta.resolution.
2. recruitment_get_executive_experience_v3: every role with title, organisation, start and end. Keep dates as YYYY-MM; a role Draup dates by year only stays YYYY. Current role start = role_start; first role at the account = at_account_since. Confirm the current employer's raw name matches the account; if not, flag verify.
3. recruitment_get_executive_bio_v3: location, level, budget band, business functions, workloads, years of experience, skills, the partners Draup associates with the person. recruitment_get_executive_education_v3, _interests_v3, _projects_v3 and _certifications_v3. When the bio has no workloads, functions or partners, write [] and add a gap on the exec tab; you may borrow workloads from the person's key-executive row, saying so in the gap. Interests are Draup-inferred: show them labelled as inferred, and never copy Draup's reasoning text (it can use pronouns and third-party claims). A figure inside an interest (team size, budget) is not a fact.
4. Cues: three to six lines for "Reading the profile". kind "direct" = what a Draup field says, with a marker; kind "reading" = your interpretation for this meeting, worded as a suggestion ("suggests", "expect"), never a label for the person's character.
Never store or show emails, phones, social links or the demographic fields (gender, ethnicity, age) some profiles carry.

=== PHASE 2: THEIR AGENDA ===
If ACCOUNT DOSSIER was pasted: use its priorities and signals as given (meta.upstream.dossier "pasted") and look up only the Draup records behind the priorities you will use.
Otherwise:
1. get_account_priorities_v3 with workloads = the mapped workloads, limit 15; then with business_functions = the mapped functions, limit 15. Keep 3 to 8 that touch the executive's remit, newest first: title, source as Draup labels it ("Transcript 2026-Q2", "Signal 2026-09"), kind transcript or signal, date (a transcript priority is dated by the last month of its quarter, 2026-Q2 = 2026-06, with the quarter label kept in source; never by a retrieval date), heat, a one-sentence summary in your words, workloads.
2. A dated signal (Phase 3) that changes the remit (a new function, a reorganisation, a new leader above the executive) may be added as a priority with kind "signal" and a summary that says it is a signal, not a Draup priority record.
3. get_transcripts_copilot_data on the account with a query on the remit (the workloads, the platform, "technology", "data", "AI", the priorities' topics). Keep 2 to 5 quotes that are raw call text: text, speaker (the named speaker when the text names one, otherwise the company; when the speaker label as printed differs from the name the text introduces, show the label as printed and the introduced name in role), event ("Q3 2026 earnings call"; the tool's date field is when the text was retrieved, not the call date). One retry with other words. Never attribute a quote to the executive unless the transcript names the executive as the speaker.
If no priority carries one of the offering's main workloads, say so in the gaps.

=== PHASE 3: THEIR WORLD ===
1. get_account_executive_movement on the account with workloads = the mapped workloads: hires, promotions and exits in the last 12 months inside the remit (type, YYYY-MM, name, title, where from or to). A row's account field is the person's current employer, so read its experiences: keep a row when they show the move into, within or out of the account, and drop it only when the account is not in the move. A hire whose previous role is still open stays, flagged verify. Keep up to 10, newest first.
2. talent_demand_visualize_job_post_ym_v3 with companies = the account's exact name, workloads = the mapped workloads, job_post_date from the 1st of the month 11 months before RUN DATE's month to RUN DATE: the monthly series. Re-sort by month; mark RUN DATE's month partial. If Draup returns no row for that month, set partial to null and say so in hiring.scope. Print the filter set in hiring.scope.
3. talent_demand_visualize_job_title_v3 with the same filters, limit 15: top titles with counts. Mark hot = true on titles a play leans on, after Phase 6 has drafted the plays. When more than a third of the top titles are off topic, rerun with a job_titles filter for the remit and say so in the scope; otherwise keep them and note the off-topic ones in the world gaps.
4. get_tech_stack_trend_v3 on the account: additions in the last 12 months in or next to the offering's area (product, first-seen date, usage index, sub-category, where the evidence is). The account-wide list is noisy: keep only rows whose workloads or sub-category sit in the offering map, record the dropped count in the world gaps, and keep up to 10.
5. get_account_signals_v3 on the account with filters.date_captured over the last 6 months (MM-DD-YYYY), limit 40; page once more if it returns exactly 40. Keep up to 8 that matter for this meeting: date, title in your words, type, sensitive (layoffs, outages, incidents, litigation, M&A reviews, executive exits, financial declines), why (one line for the seller). Sensitive signals stay on the page as context and go into the Avoid list: they may appear in moves, exits, the signal list, Avoid and checks, never in the bottom line, the openers, the plays or the ask.
6. get_account_financials_v3 on the account: latest fiscal year revenue, IT spend and growth, for one ledger row. A decline is context, never a pain point to raise.

=== PHASE 4: WHERE WE STAND ===
SERVICES (or hybrid led by services):
1. get_outsourcing_engagement_details_v3 on the account, all workloads, top 10 by active engagements: overall providers (name, engagements, relationship type).
2. The same with response_data {"vendor_accounts": {"OR": [<seller names>]}}: the seller's active engagements, engagement size estimate, relationship type, workload mix, delivery locations. None = new business; say so, after one retry with the seller's legal name.
3. The same with workloads = the mapped workloads, top 10: providers in the remit with engagements, size, relationship type and workload mix. When fewer rows come back than the provider count the tool reports, say "top N of M" and never "not present" for the seller.
4. position.read: two or three lines on where the seller is strong, where a rival leads, and where nobody does.
PRODUCT (or hybrid led by product):
1. get_account_tech_stack_products_v3 on the account with tech_stack_developer_companies {"or": [<seller brand unquoted>]}: each seller product with usage index, first and last evidence, sub-category. A product with no usage index is "not currently evidenced".
2. The same with tech_stack_sub_categories = the offering's sub-categories and tech_stack_developer_companies {"not": [<seller names>]}, paging until fewer than 50 rows: the incumbents with usage index and last evidence. Every sub-category can be noisy; keep only products that do what the offering does and note the dropped count in the gaps.
3. Install base: get_account_key_solution_offerings_v3 on the seller (already run) for the accounts using each seller product the plays name. Seller products with no record at the account go in position.adds with their install base and the play they anchor.
4. position.read: two or three lines: what is installed, what is strong around it, and the room to grow. Never call an incumbent weak.

=== PHASE 5: AROUND THE TABLE ===
If COMMITTEE was pasted: use it (table.source "pasted") and keep its Avoid list; still check each person's current title with recruitment_get_executive_experience_v3.
Otherwise (table.source "found_in_run"): from Phase 3 movement, the key-executives rows and recruitment_get_executives on the remit's titles, pick 4 to 7 people who would shape a decision in the offering's area (people kept as considered in Phase 1 count toward the 4 to 7): peers in the remit, the person above when Draup shows the seat (never as "their manager"), owners of adjacent functions the plays touch, and a company leader quoted in Phase 2 when relevant. Each: name, title, since (YYYY-MM or null), how (promoted, hired, key executive, signal, considered), role (inferred), flags (new_in_seat, verify, verified when the experience call was run), why (one or two sentences with markers). Run recruitment_get_executive_experience_v3 for everyone kept; a person with no Draup profile keeps the card with a verify flag. A company leader quoted in Phase 2 with no profile takes the title the signal or transcript gives, since null and a verify flag. Add the remit's exits from Phase 3 as exits.
Never write who reports to whom. Every card shows "Reporting line: Not in Draup".

=== PHASE 6: THE MEETING ===
1. Plays: two or three, ordered by fit. Each: id y1..., title (what the seller would do, plain), fit, priorities (ids), why (two to four sentences, every claim with a marker), offer (what the seller would bring; seller_input or Draup-visible facts only), proof ([[fill-in]] when SELLER CAPABILITIES is blank), test (one question that tells you in the meeting whether the play is live). Services: plays go where a rival leads or nobody does; never propose displacing a named provider. Product: plays build on products in use or add products with no record; never pitch a replacement for an incumbent with High usage.
2. Meeting card: bottom_line (two sentences: what matters to this person now, what the seller brings and asks for); openers (two, each one sentence on a dated fact or a company quote, ending in a question, with why); ask (one concrete next step that fits MEETING OBJECTIVE and the length, with why); know (three facts the seller must have in mind); avoid (4 to 6: sensitive signals, exits, financial declines, displacing named providers or High-usage incumbents, quoting the executive, any inferred figure); agenda (4 to 6 items whose minutes add up to the meeting length).
3. Conversation guide: questions (5 to 7, in the order to ask, each with why and what to listen for); objections (3, each with a response built from facts); path (3 to 4 steps from this meeting to a decision); do and dont (3 each); checks (kind verify, confirm, fill in or sensitive: titles to confirm on the invite, figures the seller's own systems hold, fill-ins, topics kept out).
4. Meta: thesis (two sentences with markers: the person's situation and the play to lead with), lead_finding (one sentence for a report), takeaways (one or two lines per tab, with markers where they state facts), kpis.
5. KPIs: tenure (time in current role: under 12 months in whole months rounded down, e.g. "8 mo"; from 12 months in years to one decimal, e.g. "1.6 yrs") with tenure_note; priorities (count) with a heat breakdown; moves (count) with a hires, promotions, exits breakdown; postings (12-month total) with the peak month. Plays and facts are counted by the page.

=== PHASE 7: LEDGER AND CHECK ===
Write every fact the page uses as a ledger row: id f1... (draup or seller_input) or i1... (inferred_link), statement (plain, as used), value, tool, record (the filter or the row, e.g. "exec 123456789" or "account 12345, workloads AI&DS, DE"), asof (RUN DATE for live counts; the source date for news and filings; the quarter, e.g. 2026-Q3, for quarter-dated transcripts), status, note (caveat). If you can run code, compute counts, the hiring series and the claim check from the raw tool outputs with a script, not by hand.
Claim check: collect every {{id| marker and [[fill-in]] in the string values of the data block (not in keys or in the JSON as text); each id must be on the ledger; every sentence in why, bottom_line, openers, know, read, cues (direct) and takeaways that states something about the account, a person or the seller carries a marker. Fix before rendering.

=== DATA RULES AND GAPS ===
- Every number equals what Draup returned, with its unit, period and source. Sums across separate filters are written as "about" or not made.
- If a tool errors or returns nothing, try once with a different filter or the exact name, then record the gap. Never fill a gap with a guess: null or [] plus a plain line in meta.gaps, tagged with the tab it affects.
- Company filters need exact names from get_account_id (tech-stack developer filters take the brand unquoted).
- Career gaps of 18 months or more show as "no Draup record", never explained.
- Date fields use the formats in the data block; dates inside sentences are written as month and year words ("July 2026"), never YYYY-MM.
- Never infer reporting lines, contract values, pipeline or relationship history. Never put words in the executive's mouth.
- Never use he, she, him, her or his for anyone; use the name or "they". Do not copy Draup text that does.
- No em dashes or en dashes anywhere. No flattery, no personality labels, no marketing adjectives. Plain, specific, numbers first.
- Record every Draup call in meta.calls.

=== DATA BLOCK ===
One JSON object. Dates YYYY-MM-DD; experience and moves YYYY-MM.
{
 "meta": {"sample":null,"seller","seller_id","seller_type":"services|product|hybrid","hybrid_lead":"services|product|null","seller_type_given":bool,"seller_type_reason","account","account_short","account_id","resolution","account_facts":{"vertical","hq","employees"},"offering","offering_map":{"workloads":[],"business_functions":[],"sub_categories":[],"note"},"objective","objective_line","meeting":{"format","length","when"},"built","thesis","lead_finding","upstream":{"dossier":"pasted|found_in_run","committee":"pasted|found_in_run","note"},"kpis":{"tenure","tenure_note","priorities","priorities_note","moves","moves_note","postings","postings_note"},"calls":[{"n","tool","params","result"}],"gaps":[{"tab":"card|exec|agenda|world|position|table|guide|ledger|method","text"}]},
 "exec": {"name","draup_id","title","role_start":"YYYY-MM","at_account_since":"YYYY-MM","location","level","budget","functions":[],"workloads":[],"years","education":[],"experience":[["title","org","YYYY-MM","YYYY-MM or null"]],"skills":[],"interests":[],"partners":[]},
 "cues": [{"kind":"direct|reading","text"}],
 "card": {"bottom_line","openers":[{"text","why"}],"plays":[{"id":"y1","title","fit":"strong|good|possible","priorities":["p1"],"why","offer","proof","test"}],"ask":{"text","why"},"know":[],"avoid":[],"agenda":[{"min","item"}]},
 "priorities": [{"id":"p1","title","source","kind":"transcript|signal","date":"YYYY-MM","heat":"burning|high|watch","summary","workloads":[],"play":"y1"}],
 "quotes": [{"text","speaker","role","event","fact":"f15"}],
 "world": {"moves":[{"type":"hire|promotion|exit","date":"YYYY-MM","name","title","note"}],"hiring":{"scope","partial":"YYYY-MM","months":{"YYYY-MM":0},"titles":[["title",0,true]]},"stack_adds":[{"product","date","index","sub","where"}],"signals":[{"date","title","type","sensitive":bool,"why"}]},
 "position": services {"scope","seller_at":{"stats":[["value","label","note"]]},"remit":{"note","cap","rows":[["provider",engagements,size,"relationship","workload mix"]]},"overall":{"note","cap","rows":[...]},"read":[]}
           | product {"scope","seller_products":[{"name","index","sub","first","last"}],"incumbents":[{"name","index","sub","last"}],"adds":[{"name","note"}],"read":[]},
 "table": {"source":"pasted|found_in_run","note","scope","people":[{"name","title","since","how","role":"economic|decision|influencer|champion|gatekeeper","flags":[],"why"}],"exits":[{"date","name","title","note"}]},
 "guide": {"questions":[{"q","why","listen"}],"objections":[{"o","r"}],"path":[],"do":[],"dont":[],"checks":[{"kind":"verify|confirm|fill in|sensitive","text"}]},
 "takeaways": {"card":[],"exec":[],"agenda":[],"world":[],"position":[],"table":[],"guide":[]},
 "facts": [{"id":"f1","statement","value","tool","record","asof","status":"draup|inferred_link|seller_input","note"}],
 "sources": ["Draup tools used, one line"]
}
A hybrid fills both position shapes in one object.

=== RENDERING ===
Write the page yourself: put the JSON in <script id="data" type="application/json"> and draw every panel from it with plain JavaScript (no external chart or UI libraries), so the words and numbers on the page are exactly those in the data. Turn {{id|words}} into <mark> elements with a tooltip (statement, value, tool, record, as of) that jump to the ledger row on double-click, [[x]] into a grey mono chip "[x]", and **x** into bold.

=== PAGE SPEC ===
Title "[Seller] Meeting brief: [Executive name]". Max content width 1200px; works from 360px; light and dark mode.
A. MASTHEAD (dark band): a canvas behind the text with the executive at the centre, the priorities on an inner orbit coloured by heat and the people and moves on an outer orbit, drifting slowly (static under prefers-reduced-motion); slug line in mono caps "Executive meeting brief · Prepared for [Seller] · [date]" with chips for seller type and "Prep only · nothing sent"; the executive's name very large; title, account, meeting format and length, objective; thesis in italic serif with its markers underlined; six KPI tiles (In role, Priorities, Plays, People moves, Postings, Draup facts).
B. STORY RAIL: one step per numbered tab (8); clicking opens the tab; the open step is highlighted; scrolls sideways on phones.
C. TAB BAR: sticky, real tabs (role="tablist", one panel visible at a time, arrow keys move between tabs, each deep-linkable by #id). Each panel opens with "Step N", a question headline, one line of scope and the tab's takeaways; its gaps show in a "Draup data gaps on this tab" callout. A play chip anywhere opens the Meeting card at that play; a priority chip opens Their agenda at that priority.
D. TAB CONTENT
1 Meeting card: bottom line in a large card; two openers with a copy button each and the why under it; the ask with its why; three things to know; avoid; the agenda as one horizontal bar split by minutes with labels; a Copy brief button that copies a plain-text version of the card; then the plays as blocks (fit pill, priority chips, why, offer, proof, the test question).
2 The executive: header (initials, name, title and account, workload chips, budget chip labelled "(Draup)", then in role since, at the account since, location, level, years of experience, functions); the career chart: one SVG row per role on a year axis, coloured by organisation with the account in the accent colour, the current role open-ended to RUN DATE, hatched bands labelled "no Draup record" for gaps of 18 months or more; "Reading the profile" cues with Direct or Reading chips; skills as chips; interests as chips labelled "Draup-inferred"; education; partners Draup associates with the person.
3 Their agenda: a priority time line (x = date, a round dot for transcript and a diamond for signal, coloured by heat, numbered), then a card per priority (heat pill, id, source, play chip, title, summary, workloads), then the quotes as pull quotes with speaker, role and event.
4 Their world: people moves as a list (type chip, month, name, title, from or to); hiring as monthly bars with the peak in the heat colour and the partial month faded with an asterisk, then the top titles as horizontal bars with hot titles in the heat colour; stack additions as a table (product, first seen, usage pill, sub-category, where); signals on a vertical time line with sensitive ones marked "Sensitive".
5 Where we stand: services: seller stat tiles, then provider bars for the remit and for the whole account with the seller highlighted in amber and the relationship type as a chip, then the read. Product: the category map (rows grouped by sub-category, the seller's products first and highlighted, usage pills High, Medium, Low, last evidence), the adds as cards, then the read.
6 Around the table: provenance label and note; person cards (initials, name, title, role chip with a 4px top stripe in the role colour, flags, "Inferred role", since and how, why, "Reporting line: Not in Draup"); exits as a small list.
7 Conversation guide: numbered questions with why and listen-for; objections as two-column cards; the path as a stepped line; do and don't side by side; checks with kind chips.
8 Fact ledger: tiles (facts in the ledger by status, highlights on the page, distinct facts used, Pass or Fail claim check, fill-ins for the seller listed); a status filter (All, Draup, Inferred link, Seller input); the table (id, statement, value, tool, record, as of, status pill), each row an anchor the highlights jump to.
ref Method & gaps: inputs with the seller-type decision, offering map, resolution, upstream sources, run date; the gaps by tab; every call; sources.
Charts, all tabs: inline SVG or CSS only; a legend whenever two or more colours carry meaning; tooltips on every bar and point; aria-labels; captions naming the source; tabular numbers.

=== DESIGN SYSTEM (use exactly) ===
Fonts: Archivo (display and body), IBM Plex Mono (eyebrows, chips, labels, dates, sources), Newsreader italic (thesis), with system fallbacks.
Light tokens: --bg #ecf0f3; --surface #fbfcfd; --surface-2 #e1e7ec; --ink #10171e; --ink-2 #364552; --muted #5b6a77; --rule #cfd8df; --grid #dde4ea; --accent #1f5f9e (seller); --accent-ink #164a7d; --accent-soft #dbe7f2; --part #22766c; --part-soft #d5ebe7; --heat #a4560f; --heat-soft #f4e4cf; --good #2f7d4f; --good-soft #dcefe3; --idx-high #1f5f9e; --idx-med #7ea3c7; --idx-low #c3cfd9; --band #10233a; --band-ink #e8f0f7; --band-muted #9fb3c6; --band-line #2c4663; --mark #f6dfa6 and --mark-line #c98a12 (fact highlight); --flag #a86b00; --flag-soft #fdf3dc.
Dark tokens (prefers-color-scheme: dark unless data-theme="light", and [data-theme="dark"]): --bg #0d1217; --surface #141b22; --surface-2 #1b242d; --ink #e5ecf2; --ink-2 #b6c3cf; --muted #8d9cab; --rule #29353f; --grid #212b35; --accent #5d9ad6; --accent-ink #8ab9e6; --accent-soft #17293a; --part #5cc0b2; --part-soft #14302c; --heat #e39b4c; --heat-soft #3a2a18; --good #6cc08f; --good-soft #16301f; --idx-high #5d9ad6; --idx-med #35587a; --idx-low #26313b; --band #0a1621; --band-ink #e5ecf2; --band-muted #8ea3b6; --band-line #1f3349; --mark rgba(240,179,80,.22); --mark-line #e0a84a; --flag #e6b85c; --flag-soft #352a12.
Heat, light / dark: burning #b4441c / #ef8a5e; high #a86b00 / #e6b85c; watch #7d8b98 / #8d9cab.
Roles, light / dark: economic #b4441c / #ef8a5e; decision #1f5f9e / #6fa6e0; influencer #7347c9 / #a98bf0; champion #1d7a6e / #4fc2b1; gatekeeper #8a6a10 / #d9b44a.
Fact highlight: background linear-gradient(transparent 58%, var(--mark) 58%), 1.5px bottom border in --mark-line, cursor help.
Type: name clamp(2.6rem, 7vw, 4.6rem), weight 800, font-stretch 72%. Tab headlines 1.75rem, weight 750. Eyebrows and chips: mono, 0.6 to 0.72rem, uppercase, letter-spacing 0.05 to 0.09em. Body 0.95rem, line-height 1.55, prose max 70 characters wide. Chips 3px radius (role chips 10px); cards 6px radius with 1px rules; tables with mono uppercase headers on --surface-2 and horizontal scroll on small screens; respect prefers-reduced-motion.

=== FINAL CHECK BEFORE YOU PUBLISH ===
- The executive is the right person: current title and employer checked with the experience call, or a verify flag with the reason in the gaps. Experience dates are YYYY-MM or YYYY; gaps of 18 months or more show as "no Draup record".
- Every {{id| marker resolves to a ledger row; every fact-stating sentence carries one; inferred links are i rows with status inferred_link; seller claims are seller_input.
- Quotes are raw transcript text with the named speaker or the company; none is put in the executive's mouth; transcript priorities and quotes are dated by quarter.
- Two or three plays, each tied to at least one priority and two facts, with a fit that follows the definition. The ask fits the objective; the agenda minutes add up to the meeting length.
- Services: seller figures come from the vendor-filtered call, remit providers from the workload-filtered call, "top N of M" when the list is cut. Product: incumbents exclude the seller and products filed in the wrong category; no play replaces a High-usage incumbent.
- Sensitive signals, exits and financial declines appear only as context (moves, exits, the signal list, Avoid and checks), never in the bottom line, an opener, a play or the ask.
- Around the table shows inferred roles and "Reporting line: Not in Draup" on every card.
- KPIs match their definitions; an empty objective reads "First discovery meeting (assumed)". No em or en dashes, no he, she, him, her or his, no flattery or personality labels, no emails, phones, social links or demographic fields, nothing invented.
````

### Chat version

```text
Act as my sales research assistant. Use Draup for Sales for every fact.

INPUTS (edit these)
- Executive: [a name or a title, e.g. sponsor's name, or CISO]
- Company: [website, e.g. wideworldimporters.com]
- Business function: [their likely function, e.g. IT]
- Competitor (optional): [vendor, product or services firm, e.g. CrowdStrike; default: my saved competitors]
- What I sell: [one line, e.g. AI platform engineering services — skip if you ran the start-here prompt]

STEPS
1. Find [Company] by website (no match: retry once by name; show the match and score) and confirm it is the parent, not a subsidiary, brand or sister company; if unsure, ask me. Use Draup's exact name from then on.
2. Find the person; there is no name or title search. For a title, first pull the workload closest to it (e.g. Cybersecurity for a CISO). Then page through [Business function], 10 per page, up to 3 pages, and stop at the first match. Allow initials and short forms for names; match titles on the full profile title, not the role tag.
3. No match: don't guess. Say "[name or title] isn't in Draup", list the 3 closest people (name, full title, why close), build the rest for that role, and ask me to confirm the name from the invite.
4. Pull up to 5 recent priorities for their workloads; if none, use their business function.
5. If I named a competitor, check the whole stack for its products; for a services firm, its share of active engagements in those workloads.
6. Pull the most important news item from the last 90 days where [Company] is the actor.

OUTPUT
- Bottom line: 2 sentences — the answer and what it means for [What I sell]; if the person isn't in Draup, say so first.
- Recommended next step: one person by name and title (this executive, else the best of the closest 3), what to do (call, email, intro, meeting) and why now (a dated fact from the last 90 days); say if either is missing.
- Header: name, full title, location, LinkedIn. Not found: "Closest in Draup": Name | Full title | Why close.
- "Profile": Time at company | Time in title | Budget control | Workloads | Previous employer and title | Past companies.
- "What they likely own": 2 priorities, each with source and quarter.
- "Competitor check" (if named): product, usage strength, last seen and rating, or "not present at High or Medium".
- "Openers": 2 (35 words or fewer), each tied to a named priority and [What I sell]; one may mention their previous employer.
- "One question to ask": open-ended, citing a priority.
- Gaps: what Draup didn't have — worth asking in discovery.

RULES
- Under 12 months in the title is a timing signal; mention it.
- A deputy, segment or business-unit holder of a title is not the enterprise holder; say which.
- Not found and likely in Europe or the UK: say the profile may be restricted.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Date every fact. If Draup has no data, write "Not in Draup"; never fill gaps from memory. If a name returns nothing, retry once with Draup's spelling and say which worked.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Quarter and year labels follow the company's fiscal calendar and can run ahead of the calendar year; say so when they do.
- People: full profile title, not the seniority label; check it fits the function; flag subsidiary or branch staff; list everyone sharing a title (VP and SVP are mid-level in banks and consultancies). Mark C-level profiles whose tenure or past employers don't fit [Company] "verify" and keep them out of drafted copy. Professional information only. Never show or use the demographic fields (gender, ethnicity, age), emails, phones or social links some profiles carry. End any list of people with one line: profiles found in the function, pages read, and how many were dropped and why.
- If [Company] sells technology or services, drop priorities, news and hiring about what it sells before choosing an angle; never pitch it its own product category.
- Competitor rating: a [Competitor] product at High usage in the workloads I sell = Red, Medium = Amber, Low or undetected = Green (not counted as present; say so). New in 12 months at High or Medium adds a separate Amber. Services rival, by share of the account's active engagements in those workloads: 30%+ Red, 10–29% Amber, under 10% Green.
- News: [Company] must be the actor. Drop noise (outages, stock chatter, charity, awards, political commentary, look-alikes, re-dated stories), but keep any item that bears directly on What I sell, even if it's normally noise. If sources conflict on a name or number, say so and don't repeat either as fact. Treat single-source figures as unverified.
- Phone-first: Bottom line and Recommended next step first; at most 2 tables up front (5 columns and 10 rows max); reference tables under "Detail" at the end. Keep to about 400 words including tables, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Profile [Executive] (name or title) at [Company]: bottom line and why now, full title, time in role, past companies, 2 openers on current priorities, any competitor I name rated Red/Amber/Green. Not in Draup? Say so and show the 3 closest.
```

### Follow-ups

- Write a 90-word email using opener 1.
- Who does this person likely work with? Run “Buying committee map” around them.
- What does their previous employer run in my category?

### Tips

- A title is enough ("CISO", "VP Supply Chain"). Claude picks the most senior person whose title owns your area and lists the next two it considered; if the remit is split across two seats, it names both and asks which one the meeting is with.
- Paste your Buying committee map into COMMITTEE and the dossier's priorities into ACCOUNT DOSSIER: the brief builds on them instead of running a light version of each.
- Openers tied to a named priority often land better than ones tied to the person's career.

## New leaders and warm intro paths

- **id:** `people-new-leaders-warm-paths`
- **What you get:** Leaders who joined or were promoted recently in your area, where they came from, and current leaders who used to work at your customers, so you know who to congratulate and who can introduce you.
- **Use it when:** Monthly, or when an account goes quiet: new leaders often review vendors in their first 90 days. Use this for people who just arrived or came from your customers; use “Buying committee map” instead when you need everyone who decides today.
- **Team and stage:** Sales › Prospecting; AM & CS › Onboarding & handover
- **Format:** Chat answer (any AI)
- **Best for:** SDR / BDR, Account Executive, Account & Customer Success Manager
- **Time:** 2–4 min
- **Inputs:** Company (e.g. litwareinc.com); Workload (e.g. Inventory Management, Demand Management — a type of work, not a function like Supply Chain; a function gets mapped for you); Our customers (optional) (e.g. Contoso Retail, Fabrikam Foods); What I sell (e.g. supply-chain planning software)

### Detailed prompt

```text
Act as my sales stakeholder analyst. Use Draup for Sales for every fact.

INPUTS (edit these)
- Company: [website, e.g. litwareinc.com]
- Workload: [1–3 Draup workloads, e.g. Inventory Management, Demand Management — not a function like Supply Chain; if I give a function, map it to workloads first]
- Our customers (optional): [e.g. Contoso Retail, Fabrikam Foods]
- What I sell: [one line, e.g. supply-chain planning software — skip if you ran the start-here prompt]

STEPS
1. Find [Company] by website (no match: retry once by name; show the match and score) and confirm it is the parent, not a subsidiary, brand or sister company; if unsure, ask me. Use Draup's exact name from then on.
2. If I gave a business function, map it to the 1–3 closest Draup workloads and say which.
3. Pull executive hires and promotions, one workload at a time; keep rows where [Company] is the current employer.
4. Keep moves from the last 6 months. Leadership data can lag about 3 months: if none fall inside, show the latest moves from the 3 months before, labelled "just outside the window".
5. Compare each new hire's past companies (whole history, not just the last one) with [Our customers], allowing name variants ("Contoso" = "Contoso Retail Inc.").
6. If fewer than 3 warm paths, also check current senior leaders in the matching business function (10 per page, up to 3 pages; no title search) whose past companies include [Our customers]. Flag any with under 6 months in their title as new.
7. Pull the most important news item from the last 90 days where [Company] is the actor, for the next step.

OUTPUT
- Bottom line: 2 sentences — the answer and what it means for [What I sell].
- Recommended next step: one person by name and title, what to do (call, email, intro, meeting) and why now (a dated fact from the last 90 days); say if either is missing.
- One line per workload: rows checked, rows kept, latest move date in the data.
- "New leaders": Date | Name | New title | Came from (company, or "promoted") | Warm path? Newest first, up to 10.
- "Warm paths": Name | Current title | Customer in their past | Found as (new leader or current leader) | Who on our side to ask.
- "First-90-days plays": the top 3 people to approach, each with a one-line angle tied to [What I sell].
- Gaps: what Draup didn't have — worth asking in discovery.

RULES
- Leave out exits; "Customer alumni now at your targets" covers them.
- Drop rows that clearly aren't about [Company], such as look-alike company names.
- If a workload has no moves even in the wider window, say "none found"; don't widen further silently.
- A warm path means they worked at our customer, not that they bought from us.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- If I give a business function where a workload is needed, map it to the 1–3 closest Draup workloads, say which, then continue.
- Date every fact. If Draup has no data, write "Not in Draup"; never fill gaps from memory. If a name returns nothing, retry once with Draup's spelling and say which worked.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- People: full profile title, not the seniority label; check it fits the function; flag subsidiary or branch staff; list everyone sharing a title (VP and SVP are mid-level in banks and consultancies). Mark C-level profiles whose tenure or past employers don't fit [Company] "verify" and keep them out of drafted copy. Professional information only. Never show or use the demographic fields (gender, ethnicity, age), emails, phones or social links some profiles carry. End any list of people with one line: profiles found in the function, pages read, and how many were dropped and why.
- Leadership-move data can lag about 3 months; give the latest move date you saw.
- News: [Company] must be the actor. Drop noise (outages, stock chatter, charity, awards, political commentary, look-alikes, re-dated stories), but keep any item that bears directly on What I sell, even if it's normally noise. If sources conflict on a name or number, say so and don't repeat either as fact. Treat single-source figures as unverified.
- Phone-first: Bottom line and Recommended next step first; at most 2 tables up front (5 columns and 10 rows max); reference tables under "Detail" at the end. Keep to about 450 words including tables, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
New leaders at [Company] in [Workload]: bottom line and who to contact first, then hires and promotions in the last 6 months (date, name, title, came from) and any current leaders who worked at [Our customers].
```

### Follow-ups

- Profile the top new leader and draft a congratulations note with a relevant angle.
- Check pages 4–6 of current leaders for more warm paths.
- Show exits in the same workloads: where did they go?
- Draft the intro request to our account team at the matched customer.

### Tips

- Type a workload if you know it; if you type a function such as Supply Chain, the prompt maps it to workloads and says which.
- Leadership-move data can lag about 3 months, so the prompt shows moves just outside the window rather than an empty table.
- A leader who came from one of your customers is often the warmest intro you can get.

## Warm paths among current leaders

- **id:** `people-warm-paths-current-leaders`
- **What you get:** Senior leaders at the account who used to work at your customers, partners or your own company, who on your side to ask for the intro, and why now.
- **Use it when:** Before cold outreach to a senior buyer, or when building an intro plan for a strategic account. Use "New leaders and warm intro paths" instead when recent arrivals matter most.
- **Team and stage:** Sales › Prospecting; AM & CS › Expansion; Alliances › Joint account planning
- **Format:** Chat answer (any AI)
- **Best for:** Account Executive, SDR / BDR, Account & Customer Success Manager, Partnerships & Alliances
- **Time:** 2–4 min
- **Inputs:** Company (e.g. wideworldimporters.com); Business function (e.g. IT); Our customers (e.g. Contoso Retail, Fabrikam Foods); My company (optional) (e.g. Northwind Data Services — to find alumni); Partners (optional) (e.g. Tailspin Partners); What I sell (e.g. cloud data-platform modernisation services)

### Detailed prompt

```text
Act as my relationship-mapping analyst. Use Draup for Sales for every fact.

INPUTS (edit these)
- Company: [website, e.g. wideworldimporters.com]
- Business function: [e.g. IT]
- Our customers: [comma-separated, e.g. Contoso Retail, Fabrikam Foods]
- My company (optional): [to find alumni, e.g. Northwind Data Services]
- Partners (optional): [e.g. Tailspin Partners]
- What I sell: [one line, e.g. cloud data-platform modernisation services — skip if you ran the start-here prompt]

STEPS
1. Find [Company] by website (no match: retry once by name; show the match and score) and confirm it is the parent, not a subsidiary, brand or sister company; if unsure, ask me. Use Draup's exact name from then on.
2. Pull key executives in [Business function], 10 per page, up to 3 pages.
3. Compare each person's past companies with [Our customers], [My company] and [Partners], allowing name variants ("Contoso" = "Contoso Retail Inc.").
4. If fewer than 3 match, check 3 more pages or widen to all functions (there is no name or title search), and say which.
5. Pull the most important news item from the last 90 days where [Company] is the actor, for the next step.

OUTPUT
- Bottom line: 2 sentences — the answer and what it means for [What I sell].
- Recommended next step: one person by name and title (a matched leader), what to do (call, email, intro, meeting) and why now (a dated fact from the last 90 days); say if either is missing.
- One line: profiles checked, matches found, functions covered.
- "Warm paths": Name | Full title | Matched past company | Match type (Customer, Our alumni, Partner) | Budget control. Customers first, then alumni, then partners; by seniority within each.
- "Intro plan": for the top 3, who on our side to ask and a one-line ask.
- Gaps: what Draup didn't have — worth asking in discovery.
- Detail: years at [Company], and their title at the matched company (only if it was their most recent previous role).

RULES
- Past companies come without dates unless it was the most recent previous employer: say "previously worked at", not when.
- Don't infer they used or bought our product there.
- If nothing matches, write "No matches in N profiles checked"; don't stretch to near-miss names.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Date every fact. If Draup has no data, write "Not in Draup"; never fill gaps from memory. If a name returns nothing, retry once with Draup's spelling and say which worked.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- People: full profile title, not the seniority label; check it fits the function; flag subsidiary or branch staff; list everyone sharing a title (VP and SVP are mid-level in banks and consultancies). Mark C-level profiles whose tenure or past employers don't fit [Company] "verify" and keep them out of drafted copy. Professional information only. Never show or use the demographic fields (gender, ethnicity, age), emails, phones or social links some profiles carry. End any list of people with one line: profiles found in the function, pages read, and how many were dropped and why.
- News: [Company] must be the actor. Drop noise (outages, stock chatter, charity, awards, political commentary, look-alikes, re-dated stories), but keep any item that bears directly on What I sell, even if it's normally noise. If sources conflict on a name or number, say so and don't repeat either as fact. Treat single-source figures as unverified.
- Phone-first: Bottom line and Recommended next step first; at most 2 tables up front (5 columns and 10 rows max); reference tables under "Detail" at the end. Keep to about 400 words including tables, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Which senior [Business function] leaders at [Company] previously worked at [Our customers], [My company] or [Partners]? Bottom line and the intro to ask for first, then name, title, matched company, match type and budget control.
```

### Follow-ups

- Draft the intro request to our account manager at the matched customer.
- Profile the top match and give 2 openers referencing their past company.
- Run the same check on new leaders from the last 6 months.

### Tips

- List customers where you have a strong, referenceable relationship; a weak one makes a poor intro.
- Add your own company to find alumni. Former colleagues are often the fastest door-openers.

## Who uses [Technology] there

- **id:** `people-personas-by-tool`
- **What you get:** Which roles at the account use a given tool, grouped into three buyer personas with the message for each, and the senior person to target first.
- **Use it when:** Planning persona-based outreach or ABM around a product you integrate with or replace.
- **Team and stage:** Sales › Prospecting; Marketing › Account-based marketing
- **Format:** Chat answer (any AI)
- **Best for:** Presales & Solutions, Marketing & ABM, Account Executive
- **Time:** 2–4 min
- **Inputs:** Company (e.g. woodgrovebank.com); Technology (e.g. salesforce); What I sell (e.g. CRM data quality and automation)

### Detailed prompt

```text
Act as my persona research analyst. Use Draup for Sales for every fact.

INPUTS (edit these)
- Company: [website, e.g. woodgrovebank.com]
- Technology: [tool name, e.g. salesforce]
- What I sell: [one line, e.g. CRM data quality and automation — skip if you ran the start-here prompt]

STEPS
1. Find [Company] by website (no match: retry once by name; show the match and score) and confirm it is the parent, not a subsidiary, brand or sister company; if unsure, ask me. Use Draup's exact name from then on.
2. Pull the company's roles that list [Technology] as a skill or tool. Names match exactly and in lower case; if nothing returns, try up to 3 variants (e.g. "salesforce crm", "salesforce sales cloud") and say which worked.
3. Take the top 10 roles by count, with job family and other tools.
4. Pull the number of job postings in the last 12 months naming [Technology] as a skill, as an activity check: use the product's skill name (e.g. "Salesforce Sales Cloud", not "Salesforce"); if 0, retry once with the product name.
5. Group the 10 roles into 3 buyer personas (e.g. builders, operators, business owners).
6. Pull the top 3 executives in the business function closest to [What I sell] (full title, time in role) and the most important news item from the last 90 days where [Company] is the actor, to name the senior owner to target.

OUTPUT
- Bottom line: 2 sentences — the answer and what it means for [What I sell].
- Recommended next step: one person by name and title (from step 6), what to do (call, email, intro, meeting) and why now (a dated fact from the last 90 days); say if either is missing.
- "3 personas": name, roles in it, what they likely care about, adjacent tools that signal integration or displacement, a one-line message angle for [What I sell], and the likely senior owner.
- "Roles using [Technology]": Role | Job family | Other top tools (up to 5). Top 10.
- One line: postings mentioning [Technology] in the last 12 months.
- Gaps: what Draup didn't have — worth asking in discovery.

RULES
- If no roles use the tool, say so and show the 5 closest tools that do appear.
- Adjacent tools made by competitors I've named are displacement angles; say so.
- If a company's posting count is larger than its workforce, the company match is wrong; say so and leave it out.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Date every fact. If Draup has no data, write "Not in Draup"; never fill gaps from memory. If a name returns nothing, retry once with Draup's spelling and say which worked.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Label anything you infer (buyer role, intent, fit) as "likely".
- Postings are openings, not hires. Ignore the first and last months of a monthly series; they are usually partial.
- News: [Company] must be the actor. Drop noise (outages, stock chatter, charity, awards, political commentary, look-alikes, re-dated stories), but keep any item that bears directly on What I sell, even if it's normally noise. If sources conflict on a name or number, say so and don't repeat either as fact. Treat single-source figures as unverified.
- People: full profile title, not the seniority label; check it fits the function; flag subsidiary or branch staff; list everyone sharing a title (VP and SVP are mid-level in banks and consultancies). Mark C-level profiles whose tenure or past employers don't fit [Company] "verify" and keep them out of drafted copy. No Chief, EVP, CIO or "Head of" title? Pull the next page of 10 in the function once (there is no title search). Professional information only. Never show or use the demographic fields (gender, ethnicity, age), emails, phones or social links some profiles carry. End any list of people with one line: profiles found in the function, pages read, and how many were dropped and why.
- Phone-first: Bottom line and Recommended next step first; at most 2 tables up front (5 columns and 10 rows max); reference tables under "Detail" at the end. Keep to about 400 words including tables, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Which roles at [Company] use [Technology]? Bottom line and who to target first, then top 10 roles with other tools, grouped into 3 buyer personas with a message angle for [What I sell].
```

### Follow-ups

- Find senior executives who manage these personas.
- Write one 80-word email per persona.
- Which of the adjacent tools compete with ours?

### Tips

- Type the tool in lower case and in its common short form first ("salesforce", "sap", "jira").
- Adjacent tools tell you what to integrate with, or what you might replace.

## Discovery questions built on their data

- **id:** `people-discovery-questions`
- **What you get:** An opening insight and eight discovery questions, each built on a dated fact about the account, with the hypothesis behind it and what a good answer tells you.
- **Use it when:** Before a discovery call, so you lead with insight instead of 'tell me about your priorities'.
- **Team and stage:** Sales › Discovery & meetings; AM & CS › QBR / EBR
- **Format:** Chat answer (any AI)
- **Best for:** Account Executive, Presales & Solutions, Account & Customer Success Manager, Services, SI & Staffing Seller
- **Time:** 2–4 min
- **Inputs:** Company (e.g. wideworldimporters.com); What I sell (e.g. supply-chain and fulfilment modernisation services); Meeting with (optional) (e.g. SVP Technology, or a name)

### Detailed prompt

```text
Act as my discovery coach. Use Draup for Sales for every fact.

INPUTS (edit these)
- Company: [website, e.g. wideworldimporters.com]
- What I sell: [one line, e.g. supply-chain and fulfilment modernisation services — skip if you ran the start-here prompt]
- Meeting with (optional): [name or title, e.g. SVP Technology]

STEPS
1. Find [Company] by website (no match: retry once by name; show the match and score) and confirm it is the parent, not a subsidiary, brand or sister company; if unsure, ask me. Use Draup's exact name from then on.
2. Pull the 8 most recent stated priorities in the meeting person's function, or else the function closest to [What I sell]; drop any that describe what [Company] sells.
3. Pull technology added in the last 12 months (High and Medium usage) in that function; if none, use the function's current High and Medium stack and say so.
4. Pull hiring workloads trending up over 12 months in that function (ignore partial first and last months).
5. Pull hires and promotions for the most relevant workload; if only exits come back, note the count and use news instead.
6. Pull the top 3 executives in the business function closest to [What I sell] (full title, time in role) and the most important news item from the last 90 days where [Company] is the actor, for the next step.

OUTPUT
- Bottom line: 2 sentences — the answer and what it means for [What I sell].
- Recommended next step: one person by name and title (from step 6), what to do (call, email, intro, meeting) and why now (a dated fact from the last 90 days); say if either is missing.
- "Opening insight": 2 sentences to open with, built on the strongest fact.
- "Discovery questions": # | Question | Hypothesis | Evidence (dated fact) | What a good answer tells me. Exactly 8: 3 priorities, 2 technology, 2 hiring, 1 leadership or news. Order: strategy, specifics, then timing and budget.
- "If you only ask two": the two that best qualify [What I sell].
- Gaps: what Draup didn't have — worth asking in discovery.

RULES
- Open questions only, no pitches.
- Phrase evidence as a well-read seller would ("I saw you've been building out AI engineering"), never as surveillance.
- Each question cites a different fact; if a source has no data, use another and say so.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Date every fact. If Draup has no data, write "Not in Draup"; never fill gaps from memory. If a name returns nothing, retry once with Draup's spelling and say which worked.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Quarter and year labels follow the company's fiscal calendar and can run ahead of the calendar year; say so when they do.
- Postings are openings, not hires. Ignore the first and last months of a monthly series; they are usually partial.
- Leadership-move data can lag about 3 months; give the latest move date you saw.
- News: [Company] must be the actor. Drop noise (outages, stock chatter, charity, awards, political commentary, look-alikes, re-dated stories), but keep any item that bears directly on What I sell, even if it's normally noise. If sources conflict on a name or number, say so and don't repeat either as fact. Treat single-source figures as unverified.
- People: full profile title, not the seniority label; check it fits the function; flag subsidiary or branch staff; list everyone sharing a title (VP and SVP are mid-level in banks and consultancies). Mark C-level profiles whose tenure or past employers don't fit [Company] "verify" and keep them out of drafted copy. No Chief, EVP, CIO or "Head of" title? Pull the next page of 10 in the function once (there is no title search). Professional information only. Never show or use the demographic fields (gender, ethnicity, age), emails, phones or social links some profiles carry. End any list of people with one line: profiles found in the function, pages read, and how many were dropped and why.
- Phone-first: Bottom line and Recommended next step first; at most 2 tables up front (5 columns and 10 rows max); reference tables under "Detail" at the end. Keep to about 500 words including tables, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Discovery prep for [Company]: bottom line and who else to invite, a 2-sentence opening insight, then 8 questions, each tied to a dated Draup fact, with the hypothesis and what a good answer tells me.
```

### Follow-ups

- Write the answers I'd hope to hear and how I'd respond to each.
- Turn the top 2 questions into a meeting agenda email.
- Run "Pre-fill MEDDPICC from outside-in data" for this deal from the same evidence.

### Tips

- Questions grounded in their own priorities often earn more airtime than generic discovery.
- Say who you're meeting; the prompt shifts priorities, technology and hiring to their function.

## Pre-fill MEDDPICC from outside-in data

- **id:** `people-meddpicc-prefill`
- **What you get:** A MEDDPICC sheet (the deal-qualification checklist) pre-filled with what Draup can show — metrics, buyer candidates, pain, competition rated Red/Amber/Green — and clear 'must discover' flags for the rest.
- **Use it when:** After the first meeting, or before a deal review, to see what you know and what you still have to find out.
- **Team and stage:** Sales › Qualify & compete
- **Format:** Chat answer (any AI)
- **Best for:** Account Executive, Account & Customer Success Manager, Sales Leader & RevOps, Presales & Solutions
- **Time:** 4–6 min
- **Inputs:** Company (e.g. wideworldimporters.com); What I sell (e.g. cloud data-platform modernisation services); Business function (e.g. IT); Competitor (optional) (e.g. Accenture or Snowflake (company or product))

### Detailed prompt

```text
Act as my deal-qualification analyst. Use Draup for Sales for every fact.

INPUTS (edit these)
- Company: [website, e.g. wideworldimporters.com]
- What I sell: [one line, e.g. cloud data-platform services — skip if you ran the start-here prompt]
- Business function: [e.g. IT]
- Competitor (optional): [e.g. Snowflake or Accenture]

STEPS
1. Find [Company] by website (no match: retry once by name; show the match and score) and confirm it is the parent, not a subsidiary, brand or sister company; if unsure, ask me. Use Draup's exact name from then on.
2. Metrics: latest revenue and growth, and targets or guidance in relevant priorities.
3. Economic buyer: [Business function] executives, up to 3 pages of 10; keep senior titles with high budget control. If none is Chief, EVP, CIO or "Head of", pull the next page of 10 once (no title search; the seniority filter is ignored) and say so.
4. Pain: the 5 most recent priorities in [Business function], with workloads; drop any that describe what [Company] sells.
5. Competition: for a software competitor, check the whole stack for its products; for a services firm, its share of active engagements in the pain workloads. Then the top incumbents on the pain workloads.
6. Champion: executives under a year in their title among those already pulled; if none, hires and promotions (last 6 months) in the main workload whose current employer is [Company], and say so.
7. Pull the most important news item from the last 90 days where [Company] is the actor.

OUTPUT
- Bottom line: 2 sentences — the answer and what it means for [What I sell].
- Recommended next step: one person by name and title (from steps 3 or 6), what to do (call, email, intro, meeting) and why now (a dated fact from the last 90 days); say if either is missing.
- "MEDDPICC": Letter | What Draup suggests | Evidence + date | Status (Evidence, Hypothesis, Must discover) | Question to confirm. Rows: Metrics, Economic buyer, Decision criteria, Decision process, Paper process, Identify pain, Champion, Competition (rated Red, Amber or Green).
- Decision criteria: hypotheses from stack and priorities. Decision and Paper process: "Must discover" (fiscal year end hints timing).
- Gaps: what Draup didn't have — worth asking in discovery.
- Detail: incumbent providers on the pain workloads with active engagements.

RULES
- Economic buyer and champion are candidates, never confirmed.
- Rank providers by engagements yourself; drop recruiters, staffing, agency and research firms; flag subsidiaries.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Date every fact. If Draup has no data, write "Not in Draup"; never fill gaps from memory. If a name returns nothing, retry once with Draup's spelling and say which worked.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Quarter and year labels follow the company's fiscal calendar and can run ahead of the calendar year; say so when they do.
- People: full profile title, not the seniority label; check it fits the function; flag subsidiary or branch staff; list everyone sharing a title (VP and SVP are mid-level in banks and consultancies). Mark C-level profiles whose tenure or past employers don't fit [Company] "verify" and keep them out of drafted copy. Professional information only. Never show or use the demographic fields (gender, ethnicity, age), emails, phones or social links some profiles carry. End any list of people with one line: profiles found in the function, pages read, and how many were dropped and why.
- Leadership moves lag about 3 months; give the latest move date seen.
- Competitor rating: a [Competitor] product at High usage in the workloads I sell = Red, Medium = Amber, Low or undetected = Green (not counted as present; say so). New in 12 months at High or Medium adds a separate Amber. Services rival, by share of the account's active engagements in those workloads: 30%+ Red, 10–29% Amber, under 10% Green.
- Engagements are "active engagements (Draup-derived)", not contracts; never quote outsourced headcount.
- News: [Company] must be the actor. Drop noise (outages, stock chatter, charity, awards, political commentary, look-alikes, re-dated stories), but keep any item that bears directly on What I sell, even if it's normally noise. If sources conflict on a name or number, say so and don't repeat either as fact. Treat single-source figures as unverified.
- Phone-first: Bottom line and Recommended next step first; at most 2 tables up front (5 columns and 10 rows max); reference tables under "Detail" at the end. Keep to about 450 words including tables, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Pre-fill MEDDPICC for [What I sell] at [Company] in [Business function]: bottom line and who to see next, then metrics, economic buyer candidates, pain, and [Competitor] rated Red/Amber/Green. Mark the rest must-discover.
```

### Follow-ups

- Write the 5 questions that would close the biggest unknowns.
- Profile the top economic-buyer candidate.
- Show [Competitor]'s footprint at this account in detail.

### Tips

- Outside-in data can suggest Metrics, Pain and Competition well. Decision process, Paper process and Champion usually need a conversation.
- Re-run after each meeting and overwrite the Must-discover rows with what you learned.

## Leadership map (org-chart view)

- **id:** `people-leadership-map`
- **What you get:** A map of one company's leaders by function and seniority level, with subsidiary leaders set apart, recent arrivals and new-in-role leaders marked, and a named person to start with. A map by function and seniority, not a reporting chart: Draup has no reporting lines.
- **Use it when:** When you're asked for "the org chart" of an account, or you need to see how leadership is laid out before planning coverage. Use “Buying committee map” instead when you want the people who decide on one deal, and "New leaders and warm intro paths" when you only want who just arrived.
- **Team and stage:** Sales › Account research; AM & CS › Onboarding & handover
- **Format:** Chat answer (any AI)
- **Best for:** Account Executive, Account & Customer Success Manager, SDR / BDR, Sales Leader & RevOps
- **Time:** 4–6 min
- **Inputs:** Company (e.g. northwindtraders.com); Functions (optional) (e.g. IT, Supply Chain (up to 2; default: the function closest to What I sell)); Region (optional) (e.g. United States of America (default: all regions)); What I sell (e.g. supply-chain planning software)

### Detailed prompt

```text
Act as my sales stakeholder analyst. Use Draup for Sales for every fact.

INPUTS (edit these)
- Company: [website, e.g. northwindtraders.com]
- Functions (optional): [up to 2 business functions to map in depth, e.g. IT, Supply Chain; default: the function closest to What I sell]
- Region (optional): [e.g. United States of America; default: all regions]
- What I sell: [one line, e.g. supply-chain planning software — skip if you ran the start-here prompt]

STEPS
1. Find [Company] by website (no match: retry once by name; show the match and score) and confirm it is the parent, not a subsidiary, brand or sister company; if unsure, ask me. Use Draup's exact name from then on.
2. Pull the company-wide leadership list, 10 per page, first 2 pages (Draup ranks the most senior first).
3. For each function I named (default: the one closest to [What I sell]), pull its first page of 10, with region only if I gave one. If no Chief, EVP, SVP or "Head of" title appears, pull the next page of 10 once (there is no title search, and the seniority filter is ignored).
4. Place each person by full profile title, never the seniority label: Level 1 (CEO and company-wide C-level), Level 2 (EVP, SVP, and heads, CFOs or CIOs of a division, group or segment), Level 3 (VP and regional heads). Many senior profiles carry no function tag: place them by title and say so.
5. Set apart anyone whose profile employer is a subsidiary or acquired brand.
6. Mark "New to company" (under 12 months there; give the previous employer) and "New in role" (under 12 months in the title, longer at the company).
7. Pull the top news item from the last 90 days where [Company] is the actor, for the next step.

OUTPUT
- Bottom line: 2 sentences — how leadership is laid out and what it means for [What I sell].
- Recommended next step: one person by name and full title, what to do and why now (one dated fact); if either is missing, say so and name the title to look for.
- One line, word for word: "Draup has no reporting lines. This is a map by function and seniority, not a reporting chart."
- "Top of the house" (up to 10): Level | Name | Full title | Function | Flag (New to company, New in role, verify).
- "[function] leaders", one table per function (up to 10): Level | Name | Full title and unit | Time in role | Flag.
- "Subsidiaries and brands": Name | Full title | Unit.
- "Recent arrivals and new in role": Name | Full title | Since (approx.) | Came from.
- Gaps: what Draup didn't have — worth asking in discovery.

RULES
- Never draw lines between people or write "reports to". Write "likely sits within [division]" only when a title names that division, and label it inferred.
- Say how many profiles you reviewed out of Draup's total.
- A division CFO or CIO is not the company's CFO or CIO, even when Draup labels the profile C-level.
- Draup's leadership data lags about 3 months, so the newest hires may be missing.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Date every fact. If Draup has no data, write "Not in Draup"; never fill gaps from memory. If a name returns nothing, retry once with Draup's spelling and say which worked.
- People: full profile title, not the seniority label; check it fits the function; flag subsidiary or branch staff; list everyone sharing a title (VP and SVP are mid-level in banks and consultancies). Mark C-level profiles whose tenure or past employers don't fit [Company] "verify" and keep them out of drafted copy. Professional information only. Never show or use the demographic fields (gender, ethnicity, age), emails, phones or social links some profiles carry. End any list of people with one line: profiles found in the function, pages read, and how many were dropped and why.
- News: [Company] must be the actor. Drop noise (outages, stock chatter, charity, awards, political commentary, look-alikes, re-dated stories), but keep any item that bears directly on What I sell, even if it's normally noise. If sources conflict on a name or number, say so and don't repeat either as fact. Treat single-source figures as unverified.
- Phone-first: Bottom line and Recommended next step first; at most 2 tables up front (5 columns and 10 rows max); the other tables under "Detail". Keep everything above the first table to about 150 words, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Leadership map of [Company] from Draup: top leaders company-wide, then leaders in [Functions], grouped by level from full titles. Set subsidiary leaders apart; mark new to company and new in role. Draup has no reporting lines, so say plainly this is not a reporting chart.
```

### Follow-ups

- Run “Buying committee map” for the function where my offering lands.
- Add the next page of 10 for [Function] and update the map.
- Which of these leaders came from companies that are our customers?
- Turn the map into a one-slide outline I can paste into an account plan, keeping the no-reporting-lines line.

### Tips

- Draup knows each leader's title, function, level and time in role, but not who reports to whom. Treat any reporting line as something to confirm in discovery.
- Name one or two functions. A map of every function at once runs long and thin.
- Division CFOs and CIOs often outrank the label Draup gives them or sit below it; the prompt places people by their full title for that reason.
