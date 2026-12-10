[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-team-and-stage) · [Playbooks](../../playbooks/README.md) · [Glossary](../../guides/glossary.md)

# Buying committee map

> **The buying committee by role, from economic buyer to user, with remit, tenure, recent moves and the angle for each person.**

| Use it when | Team and stage | Format | Seller type | Time | Draup data |
|---|---|---|---|---|---|
| Who decides on this offering at the account, and what does each person care about? Shows who really decides and what each person cares about, so outreach reaches the right people with the right angle. | Sales › Prospecting, AM & CS › Onboarding & handover | Interactive page + chat version | Everyone | 40–60 Draup calls | Business priorities, Signals & news, Executives & moves |

**What it produces:** an interactive buying committee map for one account and one offering, written for a seller or account team. It answers one question: "Who decides on this at the account, what does each person care about, and how do we get in?" The page opens with a constellation masthead, a thesis, six headline numbers, and "Start here" and "Watch out" cards. A story rail and tabs then walk through who decides, each person, where they sit, what they care about, who moved, where you stand and a four-week outreach plan. A Method & gaps tab sits at the end. Every person traces to a Draup profile. Roles, angles and the plan are readings, and the page labels them as readings. Every Draup gap is shown on the tab it affects and in Method.

**Where it sits:** Sales uses it in prospecting, and account management and customer success teams use it at onboarding and handover so the people who take over an account know who matters there. It is step 2 of prospecting: it follows [**Sales triggers**](../../prompts/04-signals-and-timing/sales-triggers.md) (why now) and feeds the [**Outreach email sequence**](../../prompts/05-outreach-and-messaging/outreach-email-sequence.md) (what to say). The [**Account dossier**](../../prompts/01-account-research/account-dossier.md) gives it the wider account picture, and the [**Executive meeting brief**](../../prompts/02-buyers-and-stakeholders/executive-meeting-brief.md) builds on its people once a meeting is booked.

**Built for your kind of seller:** Claude works out whether you sell services or products and platforms, and weights the page to match.
- **Services sellers** (for example an IT services firm): the Coverage tab leads with your engagements at the account against the providers in the offering's workloads. Angles talk about outcomes, capacity and delivery proof.
- **Product sellers** (for example an HR and finance software vendor): the Coverage tab leads with your products in use, the incumbent products in the offering's categories and your footholds in other buying centres. Angles talk about platform fit, consolidation and migration risk.

**What you need:** Claude (Opus or Sonnet) with artifacts turned on, and the Draup for Sales connector added and signed in. Web search is not needed.

**How to use it:**
1. Copy the prompt below into a new Claude chat.
2. Fill in the INPUTS block. Only SELLER, ACCOUNT and OFFERING are required. Leave any other line blank and Claude works it out from Draup. RUN DATE can be left blank: Claude uses today's date.
3. Send it. A run makes about 40 to 60 Draup calls. Claude builds the page as an artifact you can share or download.
4. Optional: fill in KNOWN CONTACTS with the people you already know at the account (name, title, strong / some / cold). Draup cannot see your CRM. With contacts, the Coverage tab shows who you know against who you should know.

**Works in:** Claude only for the full prompt: it builds an interactive page as a Claude artifact, so turn artifacts on. For ChatGPT or Microsoft 365 Copilot, use the chat version below. The quick version works in any AI. [Jump to the chat version](#chat-version-for-chatgpt-and-microsoft-365-copilot).

## 1. Fill in

Edit these lines in the prompt's INPUTS block. Lines marked (optional) can be left blank; Claude works them out from Draup.

| Input | What to enter |
|---|---|
| `SELLER (your company)` | Your company name or website |
| `ACCOUNT` | One account name or website |
| `OFFERING` | What you are selling there, in your own words, e.g. "data and AI modernisation" or "finance planning and core financials" |
| `SELLER TYPE (optional)` | Services / Product / Hybrid. Blank = decided from Draup. |
| `KNOWN CONTACTS (optional)` | One per line: name, title, strong / some / cold. Blank = none given. |
| `REGION (optional)` | A country or region, e.g. United States; India. Blank = global. |
| `RUN DATE (optional)` | Blank = today's date |

The chat version also asks for:

| Placeholder | What to enter |
|---|---|
| `[Business function or workload]` | IT, or Artificial Intelligence & Data Science |

## 2. Copy the prompt (Claude)

Copy it with the button in the box's top-right corner, fill in the INPUTS block, and paste into a new Claude chat with artifacts on and Draup for Sales connected.

```text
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
```

## Chat version for ChatGPT and Microsoft 365 Copilot

A structured answer in the chat instead of an interactive page. Replace the `[bracketed]` parts in its INPUTS block.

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

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Buying committee at [Company] for [What I sell] (map it to the closest Draup business function or workload and say which): entry point and sponsor by name first, then up to 10 people with full title, unit (flag subsidiaries), likely role and linked priority. No economic buyer? Check one more page.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer (page or chat version).

```text
Run “Executive meeting brief” on the entry-point contact and give me 2 openers.
```

```text
Which of these people joined in the last 6 months?
```

```text
Do any of them have past companies that are our customers?
```

## Tips for better results

- Write OFFERING as the outcome you sell ("data and AI modernisation"), not a product name. Claude maps it to 3 to 8 Draup workloads and shows the mapping in the Method & gaps tab.
- Add KNOWN CONTACTS (one per line: name, title, strong / some / cold) so the Coverage tab shows who you know against who you should know.
- Roles are readings from title, level and remit. Confirm the economic buyer and decision maker in discovery.
- Opening cold with the economic buyer often fails. Start with the Start here person and earn the sponsor meeting.
- Chat version: use a workload (e.g. Cybersecurity) when your offer is narrow, a function (e.g. IT) for a broad map.

## Related prompts

- [Outreach email sequence](../../prompts/05-outreach-and-messaging/outreach-email-sequence.md): Six emails in two threads over 14 days, to the person to start with and a second committee member, every fact traced in a fact ledger.
- [Executive meeting brief](../../prompts/02-buyers-and-stakeholders/executive-meeting-brief.md): A bottom line and meeting card with objective, opener, lead plays, the ask and what to avoid, then how the executive operates and talking points.
- [Warm paths among current leaders](../../prompts/02-buyers-and-stakeholders/warm-paths-current-leaders.md): Senior leaders at the account who used to work at your customers, partners or your own company, who on your side to ask for the intro, and why now.
- [Pre-fill MEDDPICC from outside-in data](../../prompts/02-buyers-and-stakeholders/meddpicc-prefill.md): A MEDDPICC sheet (the deal-qualification checklist) pre-filled with what Draup can show — metrics, buyer candidates, pain, competition rated Red/Amber/Green — and clear 'must discover' flags for the rest.

<details>
<summary>Under the hood: Draup tools this prompt typically uses</summary>

`accounts_executives_key_executives_v3`, `get_account_details_v3`, `get_account_executive_movement`, `get_account_id`, `get_account_key_solution_offerings_v3`, `get_account_priorities_v3`, `get_account_signals_v3`, `get_account_tech_stack_products_v3`, `get_deals_landing_data`, `get_deals_service_provider_v3`, `get_outsourcing_engagement_details_v3`, `recruitment_get_executive_experience_v3`, `recruitment_get_executives`

Status: **tested live**. Prompt id: `people-buying-committee-map`.

</details>

---

[Back to Buyers and stakeholders](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-team-and-stage) · [Playbooks](../../playbooks/README.md) · [Glossary](../../guides/glossary.md)
