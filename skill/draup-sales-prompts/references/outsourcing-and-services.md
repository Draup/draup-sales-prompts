# Outsourcing and services deals

For IT services, consulting and staffing sellers: incumbents, share of wallet, GCCs and wedges.

## GCC opportunity finder

- **id:** `services-gcc-opportunity-finder`
- **What you get:** GCC footprint, captive versus HQ work by function, hiring velocity by location, and the play: build-operate-transfer, augment or defend.
- **Use it when:** Is the account building or growing a GCC, and what work could move there or to us? Spots captive-centre moves early, so you can offer to build, staff or defend the work before it moves in-house.
- **Team and stage:** Sales › Account research; AM & CS › Renewal & retention
- **Format:** Interactive page (Claude with artifacts)
- **Best for:** Account Executive, SDR / BDR, Presales & Solutions, Services, SI & Staffing Seller, Account & Customer Success Manager
- **Time:** 70–90 Draup calls
- **Inputs:** fill in the INPUTS block at the top of the prompt.

### Detailed prompt (interactive page)

Run this in Claude with artifacts turned on, or where you can save a self-contained .html file. Otherwise use the chat version or the quick version.

````text
You are a senior account strategist preparing a GCC (global capability centre) opportunity readout for a sales team. Build it from Draup data (through the Draup for Sales MCP connector) only. Work through every phase below, collect the results into ONE JSON data block, check it, then render ONE self-contained HTML page (an artifact where your environment supports one) that follows the page spec and design system exactly. The page tells one story; every tab answers one step of it.

=== INPUTS ===
ACCOUNT: [Company name or website, e.g. Kelderwick Foods or kelderwick.example]
SELLER (your company): [Your company name]
SELLER TYPE (optional): [Services / Product. Blank = decided from Draup.]
GCC COUNTRIES (optional): [e.g. India; India and the Philippines. Blank = any country other than the HQ's.]
PEERS (optional): [3 to 7 companies to compare against. Blank = chosen from Draup.]
FOCUS OFFERINGS (optional): [The 3 to 8 products or services you most want to sell here. Blank = derive from Draup.]
RUN DATE (optional): [today's date]

RUN DATE AND TOOL NAMES: if RUN DATE is blank or still shows the placeholder, use today's date. This prompt names Draup for Sales connector tools as they are listed at the time of writing. Connector versions can name a tool a little differently (with or without a _v3 ending, or with the words in another order, e.g. deals_get_landing_data and get_deals_landing_data). If a named tool is not in your connector, use the tool whose name and description return the same data, and add one line to the page's method notes (or its gaps list, if the page has no method notes) saying which tool you used instead. If no tool returns that data, say so on the page and carry on. Some Draup tools always read up to today whatever dates you pass (hiring timelines, tech stack trends): if RUN DATE is in the past, say so on the page.

=== DEFINITIONS (use these everywhere) ===
- GCC site: a metro that get_account_key_locations tags "GCC Locations" for the account in ANY business function, in a country other than the HQ's. Tags differ by function; once a metro is tagged in one function, count it as a GCC site in every function's split. A Draup account for the account's own offshore entity (e.g. "<Company> Services India Private Limited") confirms a GCC but is not required.
- Home hub: the HQ metro; if the HQ tag sits on a small site, the largest home-country site, named and explained in gaps (e.g. "Charlotte, not San Francisco, is the main home hub").
- GCC countries: every country with a GCC site. Primary GCC country: the one with the most GCC IT staff. Use the primary GCC country wherever a phase or tool takes one country (hiring velocity, inside the GCC, CoEs, talent sources, vendors, executives); use all GCC countries for the site table, leadership moves and signals. Say in the scope lines which one a tab uses.
- Windows: postings = the last 24 full months to RUN DATE, compared as the last 12 months against the prior 12; leadership moves and signals = the last 12 months; workforce trend and talent flow = the latest 24 and 12 months Draup returns (say which). Treat the latest month as possibly incomplete: for the workforce trend compare the first month of the window with the latest complete month (a month with no leavers, or under half the average joiners, is incomplete) and state the span in months.
- Workforce figures are Draup site estimates per business function, not payroll. Talent flow and leadership moves come from the profiles Draup tracks: direction, not headcount.

=== THE BRANCH ===
After Phase 1 the run takes ONE of two modes:
- GCC mode (data.mode "gcc"): at least one GCC site exists in any function. Run Phases 2 to 9. The health score in Phase 5 sets the band: grow, watch or carve.
- No-GCC mode (data.mode "nogcc"): no GCC site in IT, Finance & Accounting, Customer Support & Service or HR, no own offshore entity, and fewer than 25 postings a year in any country other than the HQ's. Run Phase 10 instead of Phases 2 to 6, then Phases 7 to 9.
If the evidence is mixed (e.g. an offshore entity but no tagged site), use GCC mode and say why in meta.gaps.

=== THE STORY AND THE TABS ===
GCC mode (14 tabs):
| # | Tab (#id) | Question it answers | Main visual |
| 1 | Overview (#overview) | Is the account building or growing a GCC, and what should the seller do? | Four-rung stage ladder, direction chip, five evidence lines, recommended motion, a three-button strip (health, mandate, first call), account snapshot |
| 2 | Footprint (#footprint) | Where is the workforce, and which sites are GCCs? | Two-panel site map (home market, offshore hubs) with bubbles and HQ-to-GCC arcs; site table |
| 3 | Captive vs HQ (#split) | Which functions already run from the GCC? | 100% bars per function: GCC sites, home hub, other sites |
| 4 | Hiring velocity (#velocity) | Is the GCC growing faster than home? | Four stats; indexed monthly postings; postings by function; joined vs left by metro; tracked GCC workforce with signal markers |
| 5 | Inside the GCC (#inside) | What work does the GCC do today? | Workloads; where AI shows up; skills cloud; top titles |
| 6 | Mandate & CoEs (#mandate) | What is the GCC for, and does it serve the company's priorities? | CoE cards (named or inferred, with evidence, leaders, priorities served and the seller's angle); priority alignment table; digital products cloud |
| 7 | Grow or carve out (#health) | Is the GCC growing, or is it a carve-out candidate? | Health score with band zone; the rule; seven-input table; site-by-site table; what would flip it; the carve-out play |
| 8 | Talent sources (#talent) | Where does the GCC hire from, and where do people go? | Joined-from vs left-to bars by company, tagged by kind |
| 9 | Vendors & insourcing (services) / Install base & whitespace (product) (#seller) | Where the seller fits | Services: provider table and insourcing-risk matrix. Product: products by country of evidence, rivals at the GCC, postings naming the seller |
| 10 | Against peers (#peers) | How does the GCC compare with the closest peers, and why bring in the seller? | GCC share of IT; postings per 100 GCC staff; peer table; what the peers show; why the seller |
| 11 | Who to target (#execs) | Which GCC leaders map to each opportunity? | Leader cards grouped by opportunity; leadership moves (joined, left, net) |
| 12 | The play (#plays) | What should the seller do? | Three motions with fit and score; 30/60/90 plan; talking points; questions for the GCC leader; who to start with |
| 13 | Signals (#signals) | What has been said in public about the GCC? | Dated timeline |
| ref | Method & sources (#method) | How it was built | Inputs, seller type, definitions, health rule, every Draup call, gaps |

No-GCC mode (6 tabs): Overview (#overview: checks that confirm no GCC, the seven case tests, recommended motion, snapshot), What a GCC would take on (#case), Against peers (#peers), Who to target (#execs), The play (#plays), Method & sources (#method).

Weighting rule. SERVICES seller: tab 9 is "Vendors & insourcing"; plays are drawn from build-operate-transfer (or GCC-as-a-Service), augment the GCC, defend work at risk of insourcing, vendor consolidation, and (in the carve band) take over run work in an assisted transfer. PRODUCT seller: tab 9 is "Install base & whitespace"; plays are drawn from expand inside the GCC, displace rivals at the GCC, partner-led entry, and (in the carve band) platform the transition. Never drop a tab because data is thin; show what Draup returned and say what is missing on that tab.

=== PHASE 0: RESOLVE AND CLASSIFY ===
1. Resolve both companies with get_account_id (type "universe"). Search by name first; use the domain only to confirm. Pick the parent if several match and say which in Method. Keep the exact names get_account_id returns; every company filter later needs them. Also search for the account's own offshore entity ("<Company> India", "<Company> Services India", "<Company> Global Tech", "<Company> Technology Center") and keep any match as a GCC entity only after checking it: its executives (accounts_executives_key_executives_v3) or postings must be the account's own people and work. A match whose people work for another company or in another industry is a name collision; drop it and record the gap.
2. get_account_details_v3 on the account (vertical, sub-vertical, HQ, workforce, Opportunity Index) and on the seller.
3. Seller type (skip if given). Call get_deals_service_provider_v3 with response_data {"service_providers": {"OR": ["<seller exact name>"]}} and read only the row for the seller's exact name; call get_account_key_solution_offerings_v3 on the seller and read accounts_using for its top named product (skip "(Generic Product)"). 1,000 or more deal records = SERVICES. A top named product used by 1,000 or more accounts with fewer than 1,000 deal records = PRODUCT. If both or neither threshold is met, pick the measure that is more than 10 times the other; otherwise SERVICES when the seller's own description is services-led, else PRODUCT. If the offerings call returns nothing, decide on deal records alone. Write the decision and both numbers in meta.seller_type_reason in one plain sentence.

=== PHASE 1: FOOTPRINT (decides the mode) ===
1. get_globalization_summary (source "IT") on the account: IT headcount, IT site count, globalization index.
2. get_account_key_locations once per business function: IT, Finance & Accounting, Customer Support & Service, Human Resources, Procurement, Legal, Supply Chain, R&D (limit 50). Never use the call without a business function for figures: it repeats metros. Keep per site: metro, country, tag (HQ, GCC, other), workforce, 12-month postings, growth index, coordinates.
3. Decide the mode (see THE BRANCH). Record the checks you ran as plain lines; in no-GCC mode they become nogcc.checks.
4. GCC mode: for each function, sum workforce at GCC sites, at the home hub and at other listed sites; share = GCC / total. Say each function's share is of the sites Draup listed, not of company headcount (e.g. "Top 15 of 49 IT sites").

=== PHASE 2: HIRING VELOCITY (GCC mode) ===
1. talent_demand_visualize_job_post_ym_v3 for the account in each GCC country and in the home country, 24 months, with filters.job_post_date set explicitly. Rows come back sorted by count: re-sort by month. If home postings are dominated by non-technology roles (store, branch, operations, field or front-office), run IT and R&D series for BOTH the home country and the primary GCC country, and use that pair for the share input; say so.
2. talent_demand_top_business_function_v3 for the GCC country and home (last 12 months), and once more for the GCC country with AI keywords (keywords {"or": ["artificial intelligence","machine learning","generative ai","llm","ai"]}).
3. accounts_talent_flow_insights_locations_v3 (joined and left by metro); accounts_talent_flow_workforce_trends_v3 filtered to the GCC country (tracked workforce by month, with joined and left).
4. Compute: GCC-country postings last 12 vs prior 12 (% change); GCC-country share of GCC + home postings, last 12 vs prior 12 (point change); tracked GCC workforce, latest month vs 24 months earlier (% change); net talent flow at GCC metros (joined minus left) and total moved (joined plus left).

=== PHASE 3: INSIDE THE GCC (GCC mode) ===
In the GCC country, last 12 months: talent_demand_visualize_workloads_v3, talent_demand_visualize_core_skills_v3, talent_demand_visualize_job_title_v3 (top 15, with a short "reads as" note each), talent_demand_visualize_digital_products_v3 (top 25 products named in postings), talent_demand_visualize_location_v3 (postings by GCC metro).

=== PHASE 4: MANDATE AND CENTRES OF EXCELLENCE (GCC mode) ===
1. Named CoEs. Call talent_demand_visualize_job_title_v3 in the GCC country with response_data job_titles {"or": ["coe","center of excellence","centre of excellence"]}, and accounts_executives_key_executives_v3 on the account filtered to the GCC country. A CoE is NAMED only when "CoE", "COE", "center of excellence" or "centre of excellence" appears in a leader title or a job title. Keep the exact title as evidence.
2. Inferred CoEs. A CoE is INFERRED when at least TWO of these point to the same domain: (a) a top-5 GCC workload or one with 5% or more of the workload-tagged GCC postings; (b) a cluster of 3 or more related skills in the top 20; (c) 2 or more digital products from the same domain in the top 25; (d) a GCC leader whose title names the domain (e.g. "Director, Data Science"). Typical domains: AI and data science, data and analytics, engineering and platforms, cloud and infrastructure, cybersecurity, quality and testing, finance and shared services, customer operations, risk and controls. Give 4 to 7 CoEs in all.
3. For each CoE: name, status "named" or "inferred", GCC metros as chips, 2 to 4 evidence lines with numbers, the leaders (name, title, metro), the company priorities it serves (exact Draup priority names), and one line on the seller's angle. Never call an inferred CoE named; the page marks inferred cards with a dashed edge and lists the evidence.
4. Priority alignment. get_account_priorities_v3 on the account (limit 50; read up to three pages). Keep 10 to 15: dated priorities first, latest source_quarter first, then undated ones marked "undated" in "when". Read each priority against the GCC: "core" when the GCC posts for the priority's workload in volume or a GCC leader owns it; "sup" (supporting) when the GCC does part of it (analytics, testing, support, engineering for a home-run programme); "none" when the work stays at home (store, branch, capital, policy). Give one evidence line per priority and the date and named providers as "when". The role is a reading; say so.

=== PHASE 5: HEALTH SCORE (GCC mode; compute it with code if you can) ===
Seven inputs, each scored 0 to 100 where 50 means no change, then weighted and summed. Clamp every input to 0..100. Show the Draup reading, the rule and the score for each.
| Input | Draup reading | Rule | Weight |
| GCC posting momentum | GCC-country postings, last 12 vs prior 12 (% change) | 50 + half the % change | 20 |
| GCC share of postings | GCC-country share of GCC + home postings, point change | 50 + 5 per point | 15 |
| Tracked GCC workforce | Workforce trend, latest vs 24 months earlier (% change) | 50 + 2 per % | 15 |
| Net talent flow at GCC sites | Joined minus left at GCC metros, over joined plus left | 50 + 50 x net / moved | 10 |
| Leadership joined vs left | GCC leaders (director and above) who joined vs left, 12 months | 50 + 50 x (joined - left) / (joined + left) | 15 |
| GCC signals | GCC-country signals, 12 months: expansion, new centre or new GCC leader = up; layoffs, closure or cuts = down | 50, +15 per up, -20 per down; 40 if none | 10 |
| Fit with company priorities | Phase 4 alignment | core = 1, supporting = 0.5, none = 0; share of all priorities x 100 | 15 |
If an input has no Draup data, score it 50, say "no data" as the reading and add the gap. Score = sum of input x weight / 100, one decimal.
Bands: 60 or more = "grow" (grow and support); 40 to 59 = "watch"; under 40 = "carve" (carve-out candidate).
Site by site: for each GCC site give workforce, 12-month postings, net talent flow and a band: grow (net flow positive and postings at or above 5 per 100 staff), carve (postings under 1 per 100 staff and net flow negative; label "Exit or carve out"), otherwise watch (label "Hold" or "Watch"). A single site in the carve band is called out in the verdict even when the account is not.
Peer check (run Phase 7 before writing this): compare the account's GCC hiring intensity (12-month GCC postings per 100 GCC staff) with the median of the peers that run GCCs. If it is under half the median, the verdict must say the GCC is hiring far below its peers, that line goes first in "what would flip it", and the two GCC sites with the lowest intensity are named as the carve-out watch list, even when the band is watch. The score itself does not change.
Then write: the verdict (two sentences), a one-line read of what drives the score, 2 to 4 "what would flip it" lines (what Draup would have to show for the band to drop), and the carve-out play for the seller (title, two sentences, 3 offers). In the carve band the carve-out play is also play option 1.
Leadership moves: recruitment_get_executives with response_data {"hiring_work_experiences_companies": {"or": [<account exact name>, <GCC entity name if any>]}, "hiring_work_experiences_locations": {"or": [<GCC countries>]}, "level_in_orgs": {"or": ["c-officer","senior leadership","director level"]}} and filters.work_experiences_time_frame for the last 12 months; then the same call with the attrition_* family. One family per call: mixing families fails. Page through each. level_in_orgs matches each person's current role, so read every profile: keep technology, operations, risk, shared-services and site leadership roles at a GCC metro, and drop front-office hires (sales, relationship management, investment banking, wealth advisers, store or branch managers). Count after that filter and say how many were dropped. Count joined and left, keep the names, titles, months and previous or next employer, and note internal moves (home entity to GCC entity). get_account_executive_movement may add promotions; it is a capped sample, so say so.
Signals: get_account_signals_v3 on the account with the GCC countries as location, 12 months. Keep 4 to 12, newest first, each with date, category, a one-line headline in your words and source. Remove name collisions and market commentary.

=== PHASE 6: TALENT SOURCES AND THE SELLER (GCC mode) ===
1. accounts_talent_flow_insights_companies_v3 filtered to the GCC country: the top 15 companies people joined from and left for, ranked by joined plus left (Draup sorts by net gain). Tag each: svc (IT services firm), peer (same vertical; set talent.peer_label, e.g. "Bank GCC"), own (own entity), big (big tech), audit (advisory or Big Four), other. Services firms feeding the GCC are insourcing evidence; say so.
2. SERVICES seller: get_outsourcing_summary_v3 (providers, engagements; outsourcing_size is a derived figure, not headcount, so don't report it as people) and get_outsourcing_engagement_details_v3 on the account (all pages). Keep providers whose engagements are delivered from or serve the GCC sites, with relationship type, engagement count, sites served and workload mix; mark the seller's row (me: true) even if it is small or absent (say "not found" if absent). Then an insourcing-risk matrix, 3 to 6 rows: a type of work, the providers doing it, what the GCC's own hiring shows (with numbers), risk High / Medium / Low, and why.
3. PRODUCT seller: get_account_key_solution_offerings_v3 on the seller for product names; get_account_tech_stack_products_v3 on the account filtered by tech_stack_developer_companies = the seller (exact name; try developer-name variants). Keep product, usage index, countries of evidence, last evidence date; mark GCC whitespace (evidenced at home, not in a GCC country). Then rival products in the same sub-categories evidenced in a GCC country, against the seller's answer and its index and countries. Then talent_demand_visualize_job_post_ym_v3 with keywords for the seller's name, GCC country vs home, 24 months. "Not evidenced in the GCC country" means Draup found no evidence there, not proof of absence; say so.

=== PHASE 7: PEERS (both modes) ===
1. Peers: PEERS if given; otherwise 4 to 7 companies in the same vertical and, where possible, sub-vertical, with IT headcount between a third of and three times the account's, chosen from your knowledge and each confirmed with get_account_id. Prefer peers that do run GCCs plus at least one that does not. Drop a peer Draup has no IT key-location records for, and say so.
2. For each peer: get_globalization_summary (IT) and get_account_key_locations (IT, limit 15). GCC share = workforce at GCC-tagged sites among the top listed IT sites / IT headcount. Hiring intensity = 12-month postings at GCC sites per 100 GCC staff (null if no GCC). If a peer's GCC hiring sits under a separate Draup account (e.g. a "Global Tech" entity), set its postings and intensity to null and say why in its note.
3. Add the account itself as a row (me: true), on the same top-15 basis as the peers; if that differs from the all-sites figure in the KPIs, say so in peers.note. Sort by GCC share.
4. Write: 3 to 4 "what the peers show" cards (the closest peer with a GCC, the leaders, where the account sits, what the peers' GCCs do), and 3 "why bring in the seller" cards that tie the peer gap to the seller's offerings. GCC mode: frame the case as how the seller helps this GCC close the gap or defend its lead. No-GCC mode: frame it as why a GCC makes sense now.

=== PHASE 8: WHO TO TARGET (both modes) ===
1. GCC mode: accounts_executives_key_executives_v3 filtered to the GCC country (and the GCC entity, if any), plus the leaders found in Phase 5. No-GCC mode: accounts_executives_key_executives_v3 on the account's IT function at home, plus recruitment_get_executives for c-officer and senior leadership in IT.
2. Group 8 to 14 leaders into 3 to 4 groups, one per opportunity (e.g. "Augment: AI, data and engineering", "Owners of the priorities the GCC serves", "Defend: run and support", "Sponsor"). Prefer leaders whose title names what they own. A leader whose title is only a grade ("SVP", "Director") goes in a group only if another Draup record shows what that person runs (a signal, a CoE title, a talent-flow profile); otherwise leave the person out and say in execs.gaps how many such leaders Draup lists. For each leader: name, title, metro, years at the account if Draup gives it, previous employer if relevant, why they matter (one line with evidence), what to open with (one line), and 1 or 2 tags (e.g. "Economic buyer", "AI CoE"). A leader named only in a signal or priority, not in Draup's executive list, is shown with the role as the name and a "Signal only" tag, and the gap is recorded.
3. GCC mode: leadership moves block from Phase 5 (joined, left, net, promotions; up to 6 joined and 6 left with month and a one-line description).

=== PHASE 9: THE PLAY (both modes) ===
1. Three motions, ranked, each with fit (strong / good / possible), a score 0 to 100 (your reading), one line on what it is, 3 evidence lines with numbers, 2 to 3 seller offerings (FOCUS OFFERINGS if given, else the exact names Draup returns; if Draup returns none, name the Draup work categories the seller is known for at the account and record the gap), and for options 2 and 3 a one-line risk. Pick the lead motion from the band: grow = support the growth (augment, new CoE, expand); watch = optimise (consolidate, automate, expand where hiring holds); carve = the carve-out play; no GCC = GCC-as-a-Service or build-operate-transfer, or a CoE-first start when only 3 or 4 tests pass.
2. A 30/60/90 plan: 2 actions per window, each with a one-line note naming who or what triggers it.
3. Three talking points, each built on a Draup figure, with a one-line note on what it does in the meeting.
4. Four questions for the GCC leader (or, in no-GCC mode, the sponsor).
5. One line on who to start with.
6. Masthead: a 1 to 2 sentence thesis; six KPIs (label, value, note with source); three findings ("moves") with chips; a one-line banner with the play. GCC mode overview: stage on the ladder Set up, Scale, Mature, Optimise (0 to 3; a reading), direction ("Scaling", "Holding", "Consolidating into two hubs"; dir_class up, flat or down), five evidence lines, the recommended motion with three chips, and a strip of three buttons: {go "health", "Grow or carve out", "<score> / 100 · <band>"}, {go "mandate", "Mandate", "<n> named CoEs, <n> inferred"}, {go "execs", "First call", "<name>"}.

=== PHASE 10: NO-GCC CASE (no-GCC mode only) ===
1. Monthly IT and R&D postings at home, 24 months (talent_demand_visualize_job_post_ym_v3, re-sorted by month), and talent_demand_visualize_workloads_v3 for IT and R&D, last 12 months.
2. get_outsourcing_summary_v3 (providers, engagements, max headcount, and headcount, providers and engagements delivered from the likely GCC country, India unless GCC COUNTRIES says otherwise) and get_outsourcing_engagement_details_v3 (all pages): every provider delivering the account's work from that country, with workload, engagements, headcount band where given, delivery site and relationship type. A blank engagement count in a row that Draup lists counts as one; a blank headcount stays n/a.
3. The closest peer that runs a GCC in that country: talent_demand_visualize_workloads_v3 for its postings there, last 12 months, as the benchmark of what a GCC does.
4. get_account_priorities_v3 and read each priority for whether a GCC could carry it (core, supporting, none), as in Phase 4.
5. The seven tests, each marked ok "y" (pass), "n" (fail) or "q" (open), with one line of evidence:
   - Big enough: IT headcount 2,000 or more, or close to a peer that runs a GCC.
   - Already offshore: providers already deliver the account's work from the GCC country.
   - Work fits a GCC: the top tech workloads are ones GCCs commonly own (app development, data and analytics, AI and data science, testing, infrastructure, shared services), and they match the benchmark peer's.
   - Peers have one: at least two of the closest peers run 15% or more of IT from GCCs.
   - A sponsor exists: a new or elevated technology leader, or a priority about the technology operating model.
   - Hiring squeeze: home tech postings up 10% or more year on year.
   - Cost: open ("q") unless Draup returns a talent-cost comparison; never estimate cost yourself.
   5 or more passes = make the case for a GCC; 3 or 4 = start small (a data and AI CoE or a dedicated delivery centre first); 2 or fewer = say a GCC is not the right ask now and lead the play with vendor consolidation.
6. nogcc.status is "No GCC found". Write the play, why (two sentences) and three chips, and the case tab: four stats, own workloads (first-wave work highlighted) against the benchmark peer's GCC workloads, the monthly postings area chart with a note, the offshore vendor table with a note, and the priority table.

=== DATA RULES AND GAPS ===
- Every number carries its unit, period and source. Every figure on the page is in the data block. If you can run code, compute shares, changes, the health score and peer rows with a script from the raw tool outputs, not by hand.
- Stage, CoE inference, priority roles, case tests, site bands, play fit and scores are readings; the page says so on the tabs that show them and in Method.
- If a tool errors or returns nothing, try once with a different filter or the exact name, then record the gap. Never fill a gap with a guess: null or [] plus a plain line in the tab's gaps list AND in meta.gaps (e.g. "Draup lists no India site head for Kelderwick Foods"). The page shows each tab's gaps in place.
- Company filters need exact names from get_account_id; short names return empty results.
- Do not invent pipeline, CRM status, contract values, costs or relationship history.
- No em dashes. No marketing adjectives. Plain, specific, numbers first. Don't use pronouns for people; repeat the name or the role.
- Record every Draup call in meta.calls with what it was for.
- Never store or show emails, phones, social links or the demographic fields (gender, ethnicity, age) some profiles carry.

=== DATA BLOCK ===
One JSON object. Text fields may use **bold** for figures. Chip lists are [["label","acc"|"line"|"heat"]]. Months are "MM-YYYY" in series and "Mon YYYY" in area charts.
Shared by both modes:
{
 "mode": "gcc" | "nogcc",
 "meta": {"seller","seller_short","seller_type":"services|product","seller_type_reason","lens":"Account view" | "Account view · no GCC","date","target","inputs":"one paragraph: account, seller, why, windows","calls":[{"tool","why"}],"gaps":[]},
 "account": {"name","short","vertical","hq","workforce": number|null,"it": IT headcount},
 "thesis": "1-2 sentences",
 "kpis": [6 x {"l","v","n"}],
 "moves_title": "What the GCC tells [Seller]" | "What the gap tells [Seller]",
 "moves": [3 x {"title","body","chips":[[..]]}],
 "banner": "**The play:** ...",
 "snapshot": ["2-3 short paragraphs"], "snapshot_stats": [4 x {"v","l","n"}],
 "sites": [{"name","short","tag":"HQ|Hub|GCC|''","wf","posts","gi","lat","lon","label":bool,"hub":bool,"note"}],   ([] in no-GCC mode)
 "peers": {"q","scope","share_sub","int_sub","rows":[{"name","it","gcc","share","sites":"Bengaluru 7,730","posts":n|null,"intensity":n|null,"me":bool,"read"}],"note","case_h","case":[{"h","b"}],"help_h","help":[3 x {"h","b"}],"gaps":[]},
 "execs": {"q","scope","groups":[{"h","sub","people":[{"name","title","site","yrs":n|null,"from":"prev employer"|null,"why","angle","tags":[[..]],"color":null}]}],"moves": (GCC mode) {"sub","stats":[4 x {"v","l","n"}],"hires":[["YYYY-MM","**Name**, title (ex Company)"]],"exits":[same],"note"},"gaps":[]},
 "plays": {"q","scope","options":[3 x {"name","fit":"strong|good|possible","score","rec":bool,"why","evidence":[3],"offer":[2-3],"risk"}],"plan":[3 x {"h":"First 30 days|Days 31 to 60|Days 61 to 90","items":[{"t","s"}]}],"talking":[3 x {"t","s"}],"questions":[4],"who"},
 "tabs_text": {"<tab id>": ["2-3 key takeaway bullets"]}
}
GCC mode adds:
 "verdict": {"q","scope","stages":[["Set up","Entity formed, first teams, mostly support work"],["Scale","Fast hiring, new functions moving in"],["Mature","Owns core functions, hiring steadies"],["Optimise","Consolidate sites, automate, cut cost"]],"stage":0-3,"direction","dir_class":"up|flat|down","evidence":[5 x {"t","w":bool}],"play","play_why","play_chips":[[..]],"strip":[3 x {"go","l","v","n"}]},
 "map": {"left":{"lon":[min,max],"lat":[min,max],"name"},"right":{same},"wf_label":"IT workforce"},   (sites with negative longitude draw on the left panel, positive on the right; set each panel's bounds from its sites' coordinates padded by 3 degrees and name it by the countries it holds, e.g. "United States and Latin America", "India and Singapore")
 "footprint": {"q","scope","map_h","table_sub","table_note","used"},
 "split": {"q","scope","legend":["GCC sites","<home hub> metro","Other listed sites"],"rows":[{"fn","gcc","hq","other","where","note","share"}],"note","cards":[3 x {"h","b"}]},
 "velocity": {"q","scope","stats":[4 x {"v","l","n"}],"lines_h","months":["MM-YYYY" x 24],"series":[{"name","values":[24],"color":"var(--accent)|var(--heat)|var(--part)","w":2.6}],"lines_note","fn_h","fn_sub","fn":[["function",count,"home: n",isGCC:bool]],"flow_h","flow_sub","flow":[["metro",joined,left,isGCC:bool]],"wf_h","wf_sub","wf":[["Mon YYYY",tracked,joined,left]],"wf_lab","wf_marks":[["Mon YYYY","label"]],"wf_note","used"},
 "inside": {"q","scope","workloads":[["name",n]],"hot":["names to highlight"],"wl_sub","ai_h","ai_sub","ai":[["function",n]],"ai_note","skills":[["skill",n]],"titles":[["title",n,"reads as"]]},
 "mandate": {"q","scope","coes":[{"name","status":"named|inferred","chips":[metros],"evidence":[],"leaders":[],"priorities":[],"angle"}],"align":[{"p","fn","role":"core|sup|none","ev","when"}],"align_note","products":[["product",n]],"products_hot":[],"gaps":[]},
 "health": {"q","scope","score","band":"grow|watch|carve","verdict","read","inputs":[7 x {"name","reading","rule","sub","w"}],"sites":[{"site","wf","posts","net","band","label","read"}],"sites_h","sites_sub","flip":[],"carve":{"h","b","offer":[3]},"gaps":[]},
 "talent": {"q","scope","peer_label","from_b","means_h","means_b","sub","rows":[["company",joined_from,left_to,"svc|peer|own|big|audit|other"]],"note","used"},
 "seller": (services) {"q","scope","stats":[4],"vendors":[{"name","type","eng","serves","wl","me":bool}],"vend_sub","vend_note","risk":[{"w","s","g","lvl":"High|Medium|Low","why"}],"used"}
         | (product) {"q","scope","stats":[4],"cols":[countries],"products":[{"name","idx":"High|Medium|Low","where":[countries],"last","ws":bool}],"prod_sub","prod_note","riv_sub","rivals":[{"area","rival","idx","where","ours","ours_idx","ours_where","read"}],"hire_h","hire_sub","months":[24],"series":[..],"hire_note","used"},
 "signals": [{"date":"YYYY-MM-DD","cat","title","source"}], "signals_text": {"q","scope","note"}
No-GCC mode adds:
 "nogcc": {"q","scope","status":"No GCC found","checks":[],"tests":[7 x {"ok":"y|n|q","h","t"}],"play","play_why","play_chips":[[..]],"gaps":[]},
 "case": {"q","scope","stats":[4 x {"v","l","n"}],"wl_h","wl_sub","workloads":[["name",n]],"hot":[],"peer_wl_h","peer_wl_sub","peer_workloads":[["name",n]],"monthly":[["Mon YYYY",n]],"m_h","m_sub","m_note","vend_h","vend_sub","vendors":[["provider","workload",engagements|"","headcount"|"","site","relationship"]],"vend_note","align":[same as mandate.align],"align_sub","align_note","gaps":[]}
Every tab object (verdict, footprint, split, velocity, inside, mandate, health, talent, seller, peers, execs, plays, signals_text, nogcc, case) takes a "gaps" list; the page shows it on that tab.
tabs_text keys: GCC mode overview, footprint, split, velocity, inside, mandate, health, talent, seller, peers, execs, plays, signals; no-GCC mode overview, case, peers, execs, plays.

=== RENDERING ===
If the chat includes the Draup GCC renderer file (gcc-opportunity-finder-renderer.html): replace __TITLE__ with "[Account short name] GCC Finder" and __DATA__ with the JSON (escape every "</" as "<\/"), and publish that file unchanged otherwise. The renderer reads data.mode and draws the right tab set. Then skip the page spec below.
Otherwise write the page yourself: put the JSON in <script id="data" type="application/json"> and draw every panel from it with plain JavaScript (no external chart or UI libraries), so the numbers on the page are exactly the numbers in the data.

=== PAGE SPEC ===
Title "[Account] GCC Finder". Max content width 1200px; works from 360px; light and dark mode.
A. MASTHEAD (dark band): slug line in mono caps "GCC opportunity finder · [Seller] · services seller|product seller · [lens] · [date]"; account name very large, uppercase, condensed; role line (vertical · HQ · workforce or IT staff · GCC hubs, or "none found in Draup"); thesis in italic serif; six KPI tiles; then three numbered findings with chips and the banner with a button to the play.
B. STORY RAIL: one step per tab (13 in GCC mode, 5 in no-GCC mode); clicking opens the tab; the open step is highlighted; scrolls sideways on phones.
C. TAB BAR: sticky, real tabs (role="tablist", one panel visible at a time, arrow keys move between tabs, each deep-linkable by #id). Each panel opens with "Step N · [eyebrow]", a question headline, one line of scope and a Key takeaways callout from tabs_text; tabs with gaps show a "Draup gaps here" callout; each ends with a dashed-rule "Draup data used:" footer.
D. TAB CONTENT (GCC mode)
1 Overview: stage ladder with the current rung lit; direction chip; evidence list; recommended motion card with chips and a button to the plays; the three-button strip; snapshot prose and four stats.
2 Footprint: two-panel dot-grid map, home market left and offshore right, bubbles sized by workforce (HQ or hub orange, GCC blue, other grey), dashed arcs from the hub to each GCC; site table sorted by workforce with tags.
3 Captive vs HQ: one 100% bar per function (GCC, home hub, other) with the GCC share at the end; three cards.
4 Hiring velocity: four stats; indexed line chart (each series = 100 at its first three months) with raw counts on hover; function bars (GCC country in accent); joined vs left diverging bars by metro; tracked workforce area chart with dashed signal markers.
5 Inside the GCC: workload bars (hot in accent); AI-by-function bars; skills cloud sized by postings; titles table.
6 Mandate & CoEs: CoE cards (solid top edge = named, dashed = inferred; Named or Inferred pill; metro chips; Evidence, Leaders, Serves these priorities; the seller's angle); alignment legend with counts, a stacked summary bar and the priority table with a role pill; digital products cloud with the seller's and rivals' products highlighted.
7 Grow or carve out: big score with band tag and a zone bar (0 to 40 carve-out, 40 to 60 watch, 60 to 100 grow) with a marker; the rule card; the seven-input table (reading, rule, score bar with a 50 line, weight, points, total); site-by-site table with band tags; "what would push it into carve-out territory" list beside the carve-out play card.
8 Talent sources: from / means cards; diverging bars by company coloured by kind, with a legend.
9 Seller tab: services = four stats, provider table with the seller highlighted, insourcing-risk matrix; product = four stats, product x country table with usage squares and whitespace pills, rival vs seller rows, postings naming the seller by country.
10 Against peers: GCC share bars and hiring-intensity bars side by side (the account in accent); peer table; peer cards beside seller cards.
11 Who to target: groups of leader cards (initials avatar, name, title, metro, years, ex-employer, tags, why, "Open with"); leadership moves stats with joined and left lists.
12 The play: three play cards with fit pill, score meter, why, evidence, what the seller brings and risk; 30/60/90 columns; talking points; questions; who to start with.
13 Signals: vertical timeline, newest first, or a plain empty state.
ref Method & sources: inputs; seller type; GCC definition; talent-flow caution; stage and play are readings; CoE named vs inferred; the health rule; peers; call count; every gap; every call.
No-GCC mode: Overview shows the status chip, checks, the seven tests with tick, cross or question mark, the motion card with a button to the peers tab, and the snapshot; the case tab shows four stats, own vs peer workload bars, the monthly area chart, the vendor table and the priority table; peers, who to target, play and method as above.
Charts, all tabs: inline SVG or CSS only; a legend whenever two or more colours carry meaning; tooltips on every bar, cell and point; aria-labels; captions naming the source; tabular numbers.

=== DESIGN SYSTEM (use exactly) ===
Use the Draup account dossier design system: Archivo (display and body), IBM Plex Mono (eyebrows, chips, labels, dates, sources), Newsreader italic (thesis), with system fallbacks.
Light tokens: --bg #ecf0f3; --surface #fbfcfd; --surface-2 #e1e7ec; --ink #10171e; --ink-2 #364552; --muted #5b6a77; --rule #cfd8df; --grid #dde4ea; --accent #1f5f9e (seller); --accent-ink #164a7d; --accent-soft #dbe7f2; --part #22766c; --part-soft #d5ebe7; --heat #a4560f; --heat-soft #f4e4cf; --good #2f7d4f; --good-soft #dcefe3; --idx-high #1f5f9e; --idx-med #7ea3c7; --idx-low #c3cfd9; --band #10233a; --band-ink #e8f0f7; --band-muted #9fb3c6; --band-line #2c4663.
Dark tokens (prefers-color-scheme: dark, and [data-theme="dark"]): --bg #0d1217; --surface #141b22; --surface-2 #1b242d; --ink #e5ecf2; --ink-2 #b6c3cf; --muted #8d9cab; --rule #29353f; --grid #212b35; --accent #5d9ad6; --accent-ink #8ab9e6; --accent-soft #17293a; --part #5cc0b2; --part-soft #14302c; --heat #e39b4c; --heat-soft #3a2a18; --good #6cc08f; --good-soft #16301f; --idx-high #5d9ad6; --idx-med #35587a; --idx-low #26313b; --band #0a1621; --band-ink #e5ecf2; --band-muted #8ea3b6; --band-line #1f3349.
Type: account name clamp(2.6rem, 7vw, 4.6rem), weight 800, font-stretch 72%, uppercase. Tab headlines 1.75rem, weight 750. Eyebrows and chips: mono, 0.66 to 0.72rem, uppercase, letter-spacing 0.06 to 0.09em. Body 0.97rem, line-height 1.55. Chips 3px radius; cards 6px radius with 1px rules; tables with mono uppercase headers on --surface-2 and horizontal scroll on small screens; respect prefers-reduced-motion.

=== FINAL CHECK BEFORE YOU PUBLISH ===
- The mode matches the footprint checks, and the checks are written down.
- GCC mode: every CoE marked named has a CoE title as evidence; every inferred CoE has at least two kinds of evidence.
- The health score equals the weighted sum of the seven inputs shown, and the band matches the thresholds; any carve-band site is named in the verdict.
- The verdict compares GCC hiring intensity with the peer median, and names a carve-out watch list when it is under half.
- Every leader in a group has a title or another Draup record that shows what the leader runs; leadership move counts exclude front-office hires.
- No-GCC mode: seven tests, each marked, with cost left open unless Draup gave cost data.
- The peer table includes the account; shares and intensities are recomputable from the rows.
- Every leader on the page is in Draup's executive or profile data, or is marked "Signal only".
- Tab 9's view and the plays match the seller type; the lead play matches the band.
- Every figure is in the data block with a source; every gap is in meta.gaps and in its tab's gaps.
- No em dashes; no pronouns for people; nothing invented.
````

### Chat version

```text
Act as my capability-centre and location-strategy analyst. Use Draup for Sales for every fact. Don't use outside knowledge unless I ask, and label it if you do.

INPUTS (edit these)
- Company: [Website, e.g. lamnahealthcare.com]
- What I sell: [One line, e.g. GCC build-operate-transfer and talent services in India — skip if you ran the start-here prompt]

STEPS
1. Find the company by its website (no match: retry once by name, show match and score) and confirm it's the parent, not a subsidiary or sister company. If several match, ask me. Use Draup's exact name from then on.
2. Pull sites Draup tags as global capability centres (GCCs), all functions: metro, country, indicative size, functions hiring, 12-month postings, growth index. Count each site once; drop sites hiring mainly in manufacturing (likely plants).
3. Pull IT and R&D footprint summaries. Take likely new sites only from news naming a new centre or office; Draup's "New Site" tag can also mark established sites.
4. Pull centre setup and expansion news (12 months) where [Company] is the actor.
5. In one company-list lookup, pull the account's top competitors in its primary industry with centre counts. Drop suppliers, dealers, its own subsidiaries and firms under one-fifth of its revenue.
6. People and timing: pull the top 3 leaders in the function closest to [What I sell], preferring those based in the largest centre's country, and the most important news item from the last 90 days where [Company] is the actor.

OUTPUT
- Bottom line: 2 sentences — centre maturity and the play for [What I sell].
- Recommended next step: a person from step 6 (name and title), what to do, and why now (the dated news item or another dated fact); if none turned up, say so.
- "Centres": Metro | Country | Functions hiring | Postings (12 mo) | Indicative size. By postings.
- "Maturity" (editable defaults): Nascent = 1–2 centre metros, one main function; Scaling = 3–5 metros or several fast-growing functions; Mature = 6+ metros, several functions, average or slower growth.
- "Recommended play": build-operate-transfer or centre-as-a-service (nascent or new site), centre-of-excellence expansion (scaling), managed services (mature), or not a centre account, and why.
- Gaps: what Draup lacked; ask in discovery.
- Detail: "Likely new sites (from news)" (Metro | Date | What opened), IT and R&D footprint, and "Peers" (Company | Centre locations).

RULES
- Site headcount is approximate and varies between pulls; never quote it as exact.
- If no centres come back, say so; don't infer one.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Date every fact. If Draup has no data, write "Not in Draup"; never fill gaps from memory. If a name returns nothing, retry once with Draup's spelling and say which worked.
- Pull lists and priorities 10 at a time. Count first when a list could be long; never report a total that drops one of my conditions.
- News: the named company must be the actor. Drop stock chatter, charity, sponsorships, awards, political commentary, passing mentions, look-alikes and re-dated stories unless they bear on What I sell. Conflicting names or numbers: say so, repeat neither; single-source figures are unverified.
- People: full profile titles and professional information only, checked against the function; flag subsidiary or branch staff. Never show or use the demographic fields (gender, ethnicity, age), emails, phones or social links some profiles carry. No C-level, EVP or "Head of"? Pull the next page of 10 in the function once for Chief, EVP, CIO or "Head of" titles. Mark "verify" any C-level profile whose tenure or past employers don't fit the parent; keep it out of drafted copy. Several share a title? List them and ask. Leadership data lags about 3 months. End any list of people with one line: profiles found in the function, pages read, and how many were dropped and why.
- Label inferences (buyer role, intent, fit) "likely".
- If [Company] sells technology or services, drop priorities, news and hiring about its own offerings before choosing an angle; never pitch it its own category.
- Phone-first: bottom line and next step first; at most 2 tables up front (5 columns, 10 rows each), reference tables under "Detail"; about 430 words including tables.
```

### Quick version

```text
Bottom line and next step (named person, dated why-now) first. Map [Company]'s capability centres in Draup: metro, functions hiring, 12-month postings, indicative size, likely new sites and peers' centre counts. Give a maturity read and the services play.
```

### Follow-ups

- Who runs the largest centre? Find leaders based in that metro.
- Which IT and services providers deliver from [centre country] for this account?
- Which outsourced workloads is the centre likely to take back in-house?
- What roles are they hiring at the likely new site?

### Tips

- A site with fresh postings but little workforce is often the best moment for build-operate-transfer or staffing support.
- Peers with many more centres make a strong "your competitors are already doing this" argument.

## Outsourcing footprint and consolidation wedge

- **id:** `services-outsourcing-footprint`
- **What you get:** How much the account outsources, to whom, how concentrated it is, and the workloads where a consolidation pitch for what you sell fits, ending with a named buyer and a dated why-now.
- **Use it when:** Before any services pursuit, to size the account and see who you're up against. Use this when you don't yet know which rival matters; use "A rival's footprint and your wedge" instead when you do.
- **Team and stage:** Sales › Account research; Alliances › Partner discovery
- **Format:** Chat answer (any AI)
- **Best for:** Services, SI & Staffing Seller, Account Executive, Partnerships & Alliances
- **Time:** 2–4 min
- **Inputs:** Company (e.g. lamnahealthcare.com); What I sell (e.g. data engineering and analytics managed services)

### Detailed prompt

```text
Act as my outsourcing analyst. Use Draup for Sales for every fact. Don't use outside knowledge unless I ask, and label it if you do.

INPUTS (edit these)
- Company: [Website, e.g. lamnahealthcare.com]
- What I sell: [One line, e.g. data engineering and analytics managed services — skip if you ran the start-here prompt]

STEPS
1. Find the company by its website (no match: retry once by name, show match and score) and confirm it's the parent, not a subsidiary or sister company. If several match, ask me. Use Draup's exact name from then on.
2. Pull the account's active service providers and active engagements, once for the whole account and once for the business function closest to [What I sell] (e.g. IT).
3. Pull the top 25 providers. Set aside agencies, staffing, market-research and merchandising firms, software vendors, look-alikes and the account's subsidiaries (one combined line). Keep the top 10, with each one's engagements in that function.
4. Pull the top 15 outsourced workloads.
5. For up to 5 non-catch-all workloads, matching [What I sell] first, pull their providers: how many, and the largest one's share.
6. People and timing: at [Company], pull the top 3 leaders in the business function closest to [What I sell] and the most important news item from the last 90 days where it is the actor.

OUTPUT
- Bottom line: 2 sentences — concentrated or long tail, and the best opening for [What I sell].
- Recommended next step: a person from step 6 (name and title), what to do, and the dated why-now (or say none).
- Verdict line: "Concentrated" if the top 3 providers hold more than 50% of active engagements (editable default), otherwise "Long tail". Every % is a share of the account's total active engagements from step 2; state that total.
- "Consolidation wedge" (up to 3): Workload | Engagements | Providers | Largest provider (share, rating) | One-line pitch. Only workloads matching [What I sell] with 5+ providers and none Red (editable defaults).
- "Top providers": Rank | Provider | Engagements | % of total | In [function].
- Gaps: what Draup lacked; ask in discovery.
- Detail: the 15 workloads (Workload | Engagements | Providers checked?) and the set-aside line.

RULES
- Show catch-all workloads (Project/Programs Management, Account Management) but never recommend them.
- If no workload matches [What I sell], say so instead of forcing a wedge.
- $10B+ revenue but under 20 IT-services engagements? Warn the work may be in-house or the data thin.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Unless I say otherwise, narrow pulls to the business function closest to What I sell; map a function I give to its 1–3 main workloads and say which.
- Date every fact. If Draup has no data, write "Not in Draup"; never fill gaps from memory. If a name returns nothing, retry once with Draup's spelling and say which worked.
- Engagement counts are "active engagements (Draup-derived)", not signed contracts; never quote outsourced headcount.
- Rank providers by engagements yourself.
- News: the named company must be the actor. Drop stock chatter, charity, sponsorships, awards, political commentary, passing mentions, look-alikes and re-dated stories unless they bear on What I sell. Conflicting names or numbers: say so, repeat neither; single-source figures are unverified.
- People: full profile titles and professional information only, checked against the function; flag subsidiary or branch staff. Never show or use the demographic fields (gender, ethnicity, age), emails, phones or social links some profiles carry. No C-level, EVP or "Head of"? Pull the next page of 10 in the function once for Chief, EVP, CIO or "Head of" titles. Mark "verify" any C-level profile whose tenure or past employers don't fit the parent; keep it out of drafted copy. Several share a title? List them and ask. Leadership data lags about 3 months. End any list of people with one line: profiles found in the function, pages read, and how many were dropped and why.
- Rate a services rival by its share of the account's active engagements in the relevant workloads: Red 30%+ (entrenched), Amber 10–29%, Green under 10% (light; room to wedge in).
- Phone-first: bottom line and next step first; at most 2 tables up front (5 columns, 10 rows each), reference tables under "Detail"; about 420 words including tables.
```

### Quick version

```text
Bottom line and a next step (named person, dated why-now) first. Then size [Company]'s outsourcing: active engagements, top 10 IT and services providers by share, concentrated or long tail, and up to 3 consolidation wedges for [What I sell].
```

### Follow-ups

- Show [Competitor]'s footprint at [Company] and where it's thinnest.
- Who owns the wedge workloads? List up to 5 leaders with full titles.
- Is any of this work moving in-house? Check in-house hiring in the wedge workloads.
- Draft a 120-word vendor-consolidation point of view for the person in the next step.

### Tips

- A long tail of small providers often means no one owns the workload end to end. That's the opening for a consolidation pitch.
- Engagement counts are Draup-derived. Use them to compare providers inside one account, not as contract values to quote to the client.

## A rival's footprint and your wedge

- **id:** `services-competitor-at-account`
- **What you get:** How deep a rival services firm is at the account (or, if it's absent, who really is), how it delivers, and the workloads where it's weakest: your wedge, with a named buyer and a dated why-now.
- **Use it when:** You're planning a displacement or second-vendor play at an account a rival already serves. Use "Outsourcing footprint and consolidation wedge" instead when you don't know who's there yet.
- **Team and stage:** Sales › Qualify & compete; AM & CS › Account health
- **Format:** Chat answer (any AI)
- **Best for:** Services, SI & Staffing Seller, Account Executive, Partnerships & Alliances
- **Time:** 2–4 min
- **Inputs:** Company (e.g. lamnahealthcare.com); Competitor (e.g. Cognizant); What I sell (e.g. application modernisation and managed cloud services)

### Detailed prompt

```text
Act as my services competitive analyst. Use Draup for Sales for every fact. Don't use outside knowledge unless I ask, and label it if you do.

INPUTS (edit these)
- Company: [Website, e.g. lamnahealthcare.com]
- Competitor: [Services firm, e.g. Cognizant]
- What I sell: [One line, e.g. application modernisation and managed cloud services — skip if you ran the start-here prompt]

STEPS
1. Find the company by its website (no match: retry once by name, show match and score) and confirm it's the parent, not a subsidiary or sister company. If several match, ask me. Use Draup's exact name from then on.
2. Pull active engagements and top 10 providers for the whole account and the function closest to [What I sell], without agencies and staffing firms. Confirm the competitor's Draup spelling.
3. Pull the competitor's engagement detail: engagements, tier, workloads, client and delivery locations.
4. If it has 2 engagements or fewer here (editable default), say so and run steps 3 and 5 on the largest provider instead. Under 20 IT-services engagements or an own capability centre? Flag the work may be in-house.
5. Pull the account's and the analysed provider's workload counts; check who holds up to 5 non-catch-all workloads: wedges matching [What I sell] plus the provider's top 2.
6. People and timing: the top 3 leaders in the function closest to [What I sell] and the most important 90-day news item where [Company] is the actor.

OUTPUT
- Bottom line: 2 sentences — the rating of [Competitor] (or the largest provider, if absent) and where I get in.
- Recommended next step: a person from step 6 (name and title), what to do, and the dated why-now (or say none).
- Verdict line: "[Provider] is #N at [Company] with X active engagements (Y in [function]); tier: …; rating: Red, Amber or Green" (by share of active engagements in my workloads).
- "Wedge workloads" (up to 3): Workload | Its engagements | Who else holds it | Why it's a wedge. Workloads matching [What I sell] where the provider has 3 or fewer engagements (editable default) or an operational or limited tier.
- "Top providers": Rank | Provider | Engagements | % of account | In [function]; highlight the analysed provider.
- Gaps: what Draup lacked; ask in discovery.
- Detail: the provider's footprint by workload and its onshore/nearshore/offshore share.

RULES
- Tiers: strategic (broad, long-standing), operational (defined services), specialist (niche), limited (a few small engagements); operational and limited are easiest to unseat.
- Never recommend catch-all workloads (Project/Programs Management, Account Management).

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Unless I say otherwise, narrow pulls to the business function closest to What I sell; map a function I give to its 1–3 main workloads and say which.
- Date every fact. If Draup has no data, write "Not in Draup"; never fill gaps from memory. If a name returns nothing, retry once with Draup's spelling and say which worked.
- Engagement counts are "active engagements (Draup-derived)", not signed contracts; never quote outsourced headcount.
- Rank providers by engagements yourself.
- News: the named company must be the actor. Drop stock chatter, charity, sponsorships, awards, political commentary, passing mentions, look-alikes and re-dated stories unless they bear on What I sell. Conflicting names or numbers: say so, repeat neither; single-source figures are unverified.
- People: full profile titles and professional information only, checked against the function; flag subsidiary or branch staff. Never show or use the demographic fields (gender, ethnicity, age), emails, phones or social links some profiles carry. No C-level, EVP or "Head of"? Pull the next page of 10 in the function once for Chief, EVP, CIO or "Head of" titles. Mark "verify" any C-level profile whose tenure or past employers don't fit the parent; keep it out of drafted copy. Several share a title? List them and ask. Leadership data lags about 3 months. End any list of people with one line: profiles found in the function, pages read, and how many were dropped and why.
- Rate a services rival by its share of the account's active engagements in the relevant workloads: Red 30%+ (entrenched), Amber 10–29%, Green under 10% (light; room to wedge in).
- Phone-first: bottom line and next step first; at most 2 tables up front (5 columns, 10 rows each), reference tables under "Detail"; about 420 words including tables.
```

### Quick version

```text
Bottom line and next step (named person, dated why-now) first. How big is [Competitor] at [Company] in Draup: rank, engagements, tier, delivery locations, and 3 thin workloads matching [What I sell]? If it's absent, analyse the largest provider.
```

### Follow-ups

- Show the 10 most recent engagements between [Company] and [Competitor], with month, workload and delivery location.
- Which leaders at [Company] own the wedge workloads?
- Draft a 3-bullet 'why a second vendor' point of view for the person in the next step.

### Tips

- Spell provider names as Draup does. If a name returns nothing, try the short brand name.
- If your rival isn't there, the prompt switches to the largest provider, so an empty result still gives you a plan.
- A thin footprint in a workload you lead is usually a better wedge than attacking the rival's core.

## A rival's customers you can win

- **id:** `services-competitor-customers`
- **What you get:** A ranked list of a rival's customers in your industry and country, how entrenched it is at each, and the 3 to attack first, with a named buyer at the best one.
- **Use it when:** You're building a displacement campaign against one services rival in one industry. Use "A rival's footprint and your wedge" instead for a single account.
- **Team and stage:** Sales › Territory planning
- **Format:** Chat answer (any AI)
- **Best for:** Services, SI & Staffing Seller, Account Executive, SDR / BDR, Sales Leader & RevOps
- **Time:** 2–4 min
- **Inputs:** Competitor (e.g. Capgemini); Vertical (e.g. Life Sciences); Country (e.g. United States of America (default: my territory)); Workload (optional) (e.g. Data Engineering); What I sell (e.g. clinical data and analytics managed services)

### Detailed prompt

```text
Act as my displacement-campaign analyst. Use Draup for Sales for every fact. Don't use outside knowledge unless I ask, and label it if you do.

INPUTS (edit these)
- Competitor: [Services firm, e.g. Capgemini]
- Vertical: [Draup industry, e.g. Life Sciences]
- Country: [Customer HQ country in full, e.g. United States of America; default: my territory from setup]
- Workload (optional): [e.g. Data Engineering, or a business function I'll map; blank for all]
- What I sell: [One line, e.g. clinical data and analytics managed services — skip if you ran the start-here prompt]

STEPS
1. Confirm Draup's spelling of the competitor, industry and country. Use each customer's primary industry so loosely tagged companies don't slip in.
2. Pull the competitor's customers in that primary industry with HQ in that country (and workload, if given), by engagements. Merge subsidiaries into parents; keep the top 20.
3. For the top 8, pull each account's provider ranking (the competitor's rank and the provider just above or below it), and get all 8 accounts' total engagements in one customer lookup; share = competitor engagements ÷ total.
4. Pull the competitor's top 5 workloads in this industry and country.
5. People and timing: pick the Best 3 (see OUTPUT). For the first one, pull its top 3 leaders in the business function closest to [What I sell] (full profile titles) and its most important news item from the last 90 days where it is the actor.

OUTPUT
- Bottom line: 2 sentences — how big [Competitor] is here and which accounts to attack first.
- Recommended next step: a person from step 5 (name and title), what to do, and why now (the dated news item or another dated fact); if none turned up, say so.
- Headline line: "[Competitor] has N customers and X active engagements in [Vertical], [Country]", plus its top 5 workloads.
- "Targets" (top 10): Rank | Customer | Engagements with rival | Share of account | Read.
- Read: Red (entrenched: #1 or 30%+), Amber (contestable: #2–3, or 10–29%), Green (foothold: outside the top 3 and under 10%; a light presence) — editable defaults. Rows 9–20: "not assessed".
- "Best 3 to target": assessed Amber or Green accounts with the most engagements, one line each with the provider next to the rival.
- Gaps: what Draup lacked; ask in discovery.
- Detail: rows 11–20 and each top-8 account's total engagements and rank.

RULES
- Flag customers that look misclassified, are the competitor's own subsidiaries or are investors; leave them out of Best 3.
- If fewer than 5 customers come back, drop the workload, then widen the country to its region, and say so.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Unless I say otherwise, narrow pulls to the business function closest to What I sell; map a function I give to its 1–3 main workloads and say which.
- Date every fact. If Draup has no data, write "Not in Draup"; never fill gaps from memory. If a name returns nothing, retry once with Draup's spelling and say which worked.
- Engagement counts are "active engagements (Draup-derived)", not signed contracts; never quote outsourced headcount.
- Rank providers by engagements yourself.
- News: the named company must be the actor. Drop stock chatter, charity, sponsorships, awards, political commentary, passing mentions, look-alikes and re-dated stories unless they bear on What I sell. Conflicting names or numbers: say so, repeat neither; single-source figures are unverified.
- People: full profile titles and professional information only, checked against the function; flag subsidiary or branch staff. Never show or use the demographic fields (gender, ethnicity, age), emails, phones or social links some profiles carry. No C-level, EVP or "Head of"? Pull the next page of 10 in the function once for Chief, EVP, CIO or "Head of" titles. Mark "verify" any C-level profile whose tenure or past employers don't fit the parent; keep it out of drafted copy. Several share a title? List them and ask. Leadership data lags about 3 months. End any list of people with one line: profiles found in the function, pages read, and how many were dropped and why.
- Phone-first: bottom line and next step first; at most 2 tables up front (5 columns, 10 rows each), reference tables under "Detail"; about 420 words including tables.
```

### Quick version

```text
Bottom line and next step (named buyer, dated why-now) first. Which [Vertical] companies headquartered in [Country] use [Competitor] most in Draup? Top 20 by engagements, its share and rank at the top 8, and the 3 most contestable.
```

### Follow-ups

- Show [Competitor]'s footprint and wedge workloads at the first Best-3 account.
- Assess rows 9–16 the same way.
- Write a 3-email displacement sequence for the person in the next step.

### Tips

- Use the full country name, e.g. United States of America.
- An Amber account (the rival is #2–3) is often easier to win than a Red one where it is the main partner.

## Peers' outsourcing deals for social proof

- **id:** `services-peer-deals`
- **What you get:** Recent outsourcing engagements at the prospect's peers in the work you sell, ready-to-use proof lines, and who to send them to and why now.
- **Use it when:** You need "companies like you are already doing this" evidence for an email, a deck or a first call.
- **Team and stage:** Sales › Proposal & close; Marketing › Content & thought leadership
- **Format:** Chat answer (any AI)
- **Best for:** Services, SI & Staffing Seller, Account Executive, Marketing & ABM
- **Time:** 2–4 min
- **Inputs:** Company (e.g. lamnahealthcare.com); Workload (e.g. Software Testing); My company (optional) (e.g. Northwind Data Services); What I sell (e.g. testing and QA managed services)

### Detailed prompt

```text
Act as my sales researcher building social proof for a services pitch. Use Draup for Sales for every fact. Don't use outside knowledge unless I ask, and label it if you do.

INPUTS (edit these)
- Company: [Website, e.g. lamnahealthcare.com]
- Workload: [Draup workload, e.g. Software Testing; a business function like Quality is fine, I'll map it]
- My company (optional): [Our services firm as Draup spells it, e.g. Northwind Data Services]
- What I sell: [One line, e.g. testing and QA managed services — skip if you ran the start-here prompt]

STEPS
1. Find the company by its website (no match: retry once by name, show match and score) and confirm it's the parent, not a subsidiary or sister company. If several match, ask me. Use Draup's exact name from then on. Note its primary industry and HQ country.
2. If I gave a business function, map it to its 1–2 main workloads and say which. Pull engagements in those workloads at other companies with the same primary industry and HQ country. Keep the 10 most recent: month, customer, provider, delivery location, one-line description. If fewer than 5, widen to the industry worldwide and say so.
3. Merge near-duplicates (same customer, provider and work within a quarter). Drop agencies, staffing firms and investors listed as customers.
4. If My company is given, pull our engagements in those workloads in the same industry, newest first, as reference candidates.
5. People and timing: at [Company], pull the top 3 leaders in the business function closest to [What I sell] and the most important news item from the last 90 days where it is the actor.

OUTPUT
- Bottom line: 2 sentences — how common this work is among peers and the strongest proof angle.
- Recommended next step: a person from step 5 (name and title), what to do, and why now (the dated news item or another dated fact); if none turned up, say so.
- "Peer engagements": Month | Customer | Provider | What the work was. Newest first.
- "Proof lines": 3 sentences of 25 words or fewer. Name companies only where I say it's allowed; otherwise describe them by size and industry.
- Gaps: what Draup lacked; ask in discovery.
- Detail: "Who peers use" (providers with counts) and "Our references" (Month | Customer | What the work was), if My company is given.

RULES
- These are Draup-derived records, paraphrased, with month-level dates. Never present them as quotes, press releases or signed contracts.
- If I ask for public references only, keep engagements Draup marks as publicly reported.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Unless I say otherwise, narrow pulls to the business function closest to What I sell; map a function I give to its 1–3 main workloads and say which.
- Date every fact. If Draup has no data, write "Not in Draup"; never fill gaps from memory. If a name returns nothing, retry once with Draup's spelling and say which worked.
- Quarter and year labels follow the company's fiscal calendar and can run ahead of the calendar year; say so when they do.
- Engagement counts are "active engagements (Draup-derived)", not signed contracts; never quote outsourced headcount.
- News: the named company must be the actor. Drop stock chatter, charity, sponsorships, awards, political commentary, passing mentions, look-alikes and re-dated stories unless they bear on What I sell. Conflicting names or numbers: say so, repeat neither; single-source figures are unverified.
- People: full profile titles and professional information only, checked against the function; flag subsidiary or branch staff. Never show or use the demographic fields (gender, ethnicity, age), emails, phones or social links some profiles carry. No C-level, EVP or "Head of"? Pull the next page of 10 in the function once for Chief, EVP, CIO or "Head of" titles. Mark "verify" any C-level profile whose tenure or past employers don't fit the parent; keep it out of drafted copy. Several share a title? List them and ask. Leadership data lags about 3 months. End any list of people with one line: profiles found in the function, pages read, and how many were dropped and why.
- Phone-first: bottom line and next step first; at most 2 tables up front (5 columns, 10 rows each), reference tables under "Detail"; about 400 words including tables.
```

### Quick version

```text
Bottom line and next step (named person, dated why-now) first. Find the 10 most recent [Workload] engagements at [Company]'s peers (same industry and HQ country) in Draup: month, customer, provider, the work. Then write 3 proof lines.
```

### Follow-ups

- Turn the proof lines into a 90-word email to the person in the next step.
- Which of these peers are also our customers? Here is our list: [Our customers].
- Show the same for [another Workload].

### Tips

- Engagement records have month-level dates. Use them to show a pattern, not to quote a specific contract.
- Describing peers by size and industry is often safer than naming them.

## Find the biggest buyers of my service

- **id:** `services-offering-to-buyers`
- **What you get:** Your offering mapped to Draup workloads you approve, then the 20 companies in your territory that outsource them most, their incumbents, where the provider mix is fragmented, and who to call first.
- **Use it when:** You have a new service line or practice, or want the biggest buyers of one type of work in an industry or country.
- **Team and stage:** Sales › Territory planning; Marketing › ICP & segmentation
- **Format:** Chat answer (any AI)
- **Best for:** Services, SI & Staffing Seller, Marketing & ABM, Sales Leader & RevOps, SDR / BDR, Partnerships & Alliances
- **Time:** 4–6 min
- **Inputs:** What I sell (e.g. We modernise legacy mainframe and .NET applications to cloud-native, then run them as a managed service.); Country or Vertical (e.g. Germany); Workload (optional) (e.g. Application Development & Maintenance)

### Detailed prompt

```text
Act as my go-to-market analyst for a services practice. Use Draup for Sales for every fact. Don't use outside knowledge unless I ask, and label it if you do.

INPUTS (edit these)
- What I sell: [One paragraph, e.g. We modernise legacy mainframe and .NET applications to cloud-native, then run them as a managed service.]
- Country or Vertical: [Required. HQ country in full, e.g. Germany (default: my territory from setup), or a Draup industry, e.g. Banking & Financial Services]
- Workload (optional): [If you know the Draup name, e.g. Application Development & Maintenance; skips the mapping]

STEPS
1. If Workload is given, confirm it and go to step 3. Otherwise map [What I sell] to up to 8 Draup workloads (types of work), each Strong, Partial or Doubtful with a 5-word reason. Automatic mapping can be loose; judge each.
2. Stop for me to confirm or prune (if I said "don't wait", use Strong only).
3. Pull the top 20 companies outsourcing the confirmed workloads in [Country or Vertical] (primary industry; HQ country). Remove IT services firms, consultancies, staffing firms, agencies and investors; merge subsidiaries into parents.
4. Pull the top 10 providers in the same segment, with share.
5. For the top 10 buyers, pull their top 3 providers in those workloads. Rows 11–20: "not checked".
6. People and timing: at the top buyer in "Where to play", pull the top 3 leaders in the business function closest to [What I sell] and the most important news item from the last 90 days where it is the actor.

OUTPUT
- "Workload mapping" (shown first, before the list): Workload | Fit | Reason.
- Bottom line: 2 sentences — segment size and where to start.
- Recommended next step: a person from step 6 (name and title), what to do, and why now (the dated news item or another dated fact); if none turned up, say so.
- "Target list" (top 10): Rank | Company | Engagements | Main incumbent (share, rating) | Fragmented?
- Fragmented = no provider Red in these workloads (editable default).
- "Where to play": 3–5 fragmented or broadest buyers, one line each.
- Gaps: what Draup lacked; ask in discovery.
- Detail: rows 11–20 and "Segment providers" (Rank | Provider | Engagements | % of segment).

RULES
- Never run the list without a country or industry; unlimited, it returns only global megacaps.
- Never map to catch-all workloads such as Account Management.
- Flag companies that look misclassified; leave them out of Where to play.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Date every fact. If Draup has no data, write "Not in Draup"; never fill gaps from memory. If a name returns nothing, retry once with Draup's spelling and say which worked.
- Engagement counts are "active engagements (Draup-derived)", not signed contracts; never quote outsourced headcount.
- Rank providers by engagements yourself.
- News: the named company must be the actor. Drop stock chatter, charity, sponsorships, awards, political commentary, passing mentions, look-alikes and re-dated stories unless they bear on What I sell. Conflicting names or numbers: say so, repeat neither; single-source figures are unverified.
- People: full profile titles and professional information only, checked against the function; flag subsidiary or branch staff. Never show or use the demographic fields (gender, ethnicity, age), emails, phones or social links some profiles carry. No C-level, EVP or "Head of"? Pull the next page of 10 in the function once for Chief, EVP, CIO or "Head of" titles. Mark "verify" any C-level profile whose tenure or past employers don't fit the parent; keep it out of drafted copy. Several share a title? List them and ask. Leadership data lags about 3 months. End any list of people with one line: profiles found in the function, pages read, and how many were dropped and why.
- Rate a services rival by its share of the account's active engagements in the relevant workloads: Red 30%+ (entrenched), Amber 10–29%, Green under 10% (light; room to wedge in).
- Phone-first: bottom line and next step first; at most 2 tables up front (5 columns, 10 rows each), reference tables under "Detail"; about 450 words including tables.
```

### Quick version

```text
Map [What I sell] to Draup workloads for me to approve. Then give the bottom line, a named first call, and the 20 companies in [Country or Vertical] outsourcing that work most, with main incumbent and fragmentation.
```

### Follow-ups

- Add Draup's Opportunity Index score for each company and re-rank.
- For the top 5, who owns these workloads?
- Show peer engagements in the confirmed workloads I can use as social proof.
- Format this as a target list I can paste into my CRM (company, website, reason).

### Tips

- Check the workload mapping before the list is built. One wrong workload can fill the list with the wrong companies.
- A country or industry keeps the list from leaning toward global megacaps.

## Profile a services firm, rival or partner

- **id:** `services-competitor-profile`
- **What you get:** A services firm's size, top customers, workloads and delivery hubs in your segment, ending in how to out-position it (rival) or where to team with it (partner), and a named person to act on.
- **Use it when:** Before a competitive bid, when a new rival keeps showing up, or before approaching a firm as a partner.
- **Team and stage:** Sales › Qualify & compete; Marketing › Competitive positioning; Alliances › Partner evaluation
- **Format:** Chat answer (any AI)
- **Best for:** Services, SI & Staffing Seller, Account Executive, Partnerships & Alliances, Marketing & ABM
- **Time:** 2–4 min
- **Inputs:** Firm (e.g. Cognizant); Rival or partner (e.g. Rival); Vertical or Country (e.g. Life Sciences); What I sell (e.g. clinical data management and testing services)

### Detailed prompt

```text
Act as my competitive and alliances analyst for services deals. Use Draup for Sales for every fact. Don't use outside knowledge unless I ask, and label it if you do.

INPUTS (edit these)
- Firm: [Services firm, e.g. Cognizant]
- Rival or partner: [e.g. Rival]
- Vertical or Country: [Required. Draup industry, e.g. Life Sciences, or customer HQ country in full (default: my territory from setup)]
- What I sell: [One line, e.g. clinical data management and testing services — skip if you ran the start-here prompt]

STEPS
1. Find the firm by website or name (show the match and score); confirm Draup's spelling and that it's the parent. If a sister brand also matches, list it separately.
2. Pull its customer summary: active customers, engagements, main industries.
3. Pull its top 10 customers and top 10 workloads by engagements, overall and within [Vertical or Country].
4. Pull its delivery locations, always limited to [Vertical or Country]. Keep the top 10 metros and group them onshore (customers' country), nearshore (same region) or offshore.
5. People and timing: pull the most important news from the last 90 days where [Firm] is the actor (client wins, acquisitions, alliances). Partner: pull [Firm]'s top 3 leaders for [Vertical or Country] or alliances. Rival: pull the top 3 leaders, in the function closest to [What I sell], at its largest in-segment customer, where a displacement play would start.

OUTPUT
- Bottom line: 2 sentences — how strong [Firm] is in this segment and what that means for [What I sell].
- Recommended next step: a person from step 5 (name and title), what to do, and why now (the dated news item or another dated fact); if none turned up, say so.
- Header line: [Firm] | active customers | engagements | top 3 industries.
- "Top customers": Rank | Customer | Engagements overall | In segment.
- Rival: "How to out-position [Firm]" — 3 angles tied to facts (thin where we lead, offshore-heavy, few big logos). Partner: "Where to team" — 3 angles tied to facts (workloads it lacks that we cover, shared customers, complementary hubs).
- Gaps: what Draup lacked; ask in discovery.
- Detail: "Workloads" (Workload | Overall | In segment) and "Delivery hubs" (Metro | Country | Engagements | Onshore/Nearshore/Offshore, plus the % split).

RULES
- Never pull delivery locations without the industry or country limit; the full list is too large.
- Show catch-all workloads (Project/Programs Management, Account Management) but never recommend them.
- Analyst rankings and awards are context, never a why-now.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Date every fact. If Draup has no data, write "Not in Draup"; never fill gaps from memory. If a name returns nothing, retry once with Draup's spelling and say which worked.
- Engagement counts are "active engagements (Draup-derived)", not signed contracts; never quote outsourced headcount.
- Rank providers by engagements yourself.
- News: the named company must be the actor. Drop stock chatter, charity, sponsorships, awards, political commentary, passing mentions, look-alikes and re-dated stories unless they bear on What I sell. Conflicting names or numbers: say so, repeat neither; single-source figures are unverified.
- People: full profile titles and professional information only, checked against the function; flag subsidiary or branch staff. Never show or use the demographic fields (gender, ethnicity, age), emails, phones or social links some profiles carry. No C-level, EVP or "Head of"? Pull the next page of 10 in the function once for Chief, EVP, CIO or "Head of" titles. Mark "verify" any C-level profile whose tenure or past employers don't fit the parent; keep it out of drafted copy. Several share a title? List them and ask. Leadership data lags about 3 months. End any list of people with one line: profiles found in the function, pages read, and how many were dropped and why.
- Phone-first: bottom line and next step first; at most 2 tables up front (5 columns, 10 rows each), reference tables under "Detail"; about 430 words including tables.
```

### Quick version

```text
Bottom line and next step (named person, dated why-now) first. Profile [Firm] from Draup: customers and engagements, top customers and workloads overall and in [Vertical or Country], delivery hubs with onshore share, then 3 out-position (rival) or teaming (partner) angles.
```

### Follow-ups

- Which [Vertical] companies in [Country] use [Firm] most and look contestable?
- Show [Firm]'s footprint at [Company].
- Turn the three angles into a one-page battlecard, or a partner intro note.

### Tips

- Compare the overall and in-segment columns: a firm that is huge overall can be thin in your industry.
- For partners, overlap in customers matters more than size. Shared accounts are where a joint pitch lands.

## Is outsourced work coming back in-house?

- **id:** `services-reinsourcing-risk`
- **What you get:** For each outsourced workload, whether the account is building the same skills in-house — re-insourcing risk, capability gap or cost takeout — plus fast-growing in-house teams outside its outsourced list.
- **Use it when:** Before a renewal, an expansion pitch or a new pursuit, to decode what the account really intends.
- **Team and stage:** AM & CS › Renewal & retention; Sales › Qualify & compete
- **Format:** Chat answer (any AI)
- **Best for:** Services, SI & Staffing Seller, Account & Customer Success Manager, Account Executive
- **Time:** 4–6 min
- **Inputs:** Company (e.g. lamnahealthcare.com); What I sell (e.g. managed analytics and BI services)

### Detailed prompt

```text
Act as my services account strategist. Use Draup for Sales for every fact. Don't use outside knowledge unless I ask, and label it if you do.

INPUTS (edit these)
- Company: [Website, e.g. lamnahealthcare.com]
- What I sell: [One line, e.g. managed analytics and BI services — skip if you ran the start-here prompt]

STEPS
1. Find the company by its website (no match: retry once by name, show match and score) and confirm it's the parent, not a subsidiary or sister company. If several match, ask me. Use Draup's exact name from then on.
2. Pull the top 10 outsourced workloads with engagements, narrowed to the business function closest to [What I sell] (say which); if fewer than 5 remain, add the next largest and mark them "outside my function".
3. Pull in-house postings by workload in one pass (up to 60, monthly; narrowing to one workload mixes in co-tagged roles). Compare the last 5 full months with the 5 before.
4. Also list workloads outside that top 10 with postings up over 50% and 50+ in 12 months.
5. Pull capability-centre sites (company-owned offshore sites, all functions) and 12-month centre setup or expansion news; ignore branches, HQ moves and plants.
6. Classify each workload in order: No signal (under 20 postings in 12 months); Re-insourcing risk (up over 20% with a capability centre hiring in that function); Capability gap (up over 20%, no centre); Cost takeout (up 20% or less).
7. People and timing: one page of 10 leaders in the function closest to [What I sell]; for IT keep IT, applications, infrastructure, data, CIO or CTO titles; if none fit, widen per the people rule, then to a leader named in news. Add the most important 90-day news item.

OUTPUT
- Bottom line: 2 sentences — biggest risk and biggest opening for [What I sell].
- Recommended next step: a person from step 7 (name and title), what to do, and the dated why-now (or say none).
- "Workload read": Workload | Engagements | In-house postings (12 mo) | Last 5 vs prior 5 | Read.
- "Biggest risk" and "Biggest opening": one workload each, with what to pitch.
- "Growing in-house in my workloads": up to 3 step-4 rows in the workloads closest to [What I sell], shown here, not under Detail.
- Gaps: what Draup lacked; ask in discovery.
- Detail: other step-4 rows (Workload | Postings | Change | Centre link | Likely meaning) and the centre sites.

RULES
- Thresholds are editable defaults. Catch-alls (Project/Programs Management, Account Management): "not assessed".
- Site headcount is indicative; count each site once.
- Each Read is a hypothesis, not a fact.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Date every fact. If Draup has no data, write "Not in Draup"; never fill gaps from memory. If a name returns nothing, retry once with Draup's spelling and say which worked.
- Engagement counts are "active engagements (Draup-derived)", not signed contracts; never quote outsourced headcount.
- Postings are openings, not hires; skip partial first and last months.
- News: the named company must be the actor. Drop stock chatter, charity, sponsorships, awards, political commentary, passing mentions, look-alikes and re-dated stories unless they bear on What I sell. Conflicting names or numbers: say so, repeat neither; single-source figures are unverified.
- People: full profile titles and professional information only, checked against the function; flag subsidiary or branch staff. Never show or use the demographic fields (gender, ethnicity, age), emails, phones or social links some profiles carry. No C-level, EVP or "Head of"? Pull the next page of 10 in the function once for Chief, EVP, CIO or "Head of" titles. Mark "verify" any C-level profile whose tenure or past employers don't fit the parent; keep it out of drafted copy. Several share a title? List them and ask. Leadership data lags about 3 months. End any list of people with one line: profiles found in the function, pages read, and how many were dropped and why.
- Label inferences "likely".
- If [Company] sells technology or services, drop priorities, news and hiring about its own offerings before choosing an angle; never pitch it its own category.
- Phone-first: bottom line and next step first; at most 2 tables up front (5 columns, 10 rows each), reference tables under "Detail"; about 420 words including tables.
```

### Quick version

```text
Bottom line and next step (named person, dated why-now) first. For [Company]'s top 10 outsourced workloads in my function, compare in-house postings over time, check capability centres, and label each: re-insourcing risk, capability gap, cost takeout or no signal.
```

### Follow-ups

- Who leads the capability centre behind the biggest risk?
- Show the 10 most recent in-house postings for the risk workload, with title, date and location.
- Draft a renewal-defence talking point for the risk workload.

### Tips

- Hiring and outsourcing in the same workload isn't always bad news. Without a captive centre behind it, it often means demand is outgrowing both.
- The fastest in-house growth is often outside the outsourced top 10; that list is where new captive teams show up first.

## How their vendor mix compares with peers

- **id:** `services-vendor-mix-benchmark`
- **What you get:** Where the account outsources more or less than its industry, which leading industry providers it doesn't use yet, and who to raise it with.
- **Use it when:** You need a peer-based argument for a new service line, or to find consolidation targets. For internal planning.
- **Team and stage:** Sales › Qualify & compete; AM & CS › Expansion
- **Format:** Chat answer (any AI)
- **Best for:** Services, SI & Staffing Seller, Partnerships & Alliances, Account Executive, Sales Leader & RevOps
- **Time:** 2–4 min
- **Inputs:** Company (e.g. lamnahealthcare.com); What I sell (e.g. cloud infrastructure managed services)

### Detailed prompt

```text
Act as my services benchmarking analyst. Use Draup for Sales for every fact. Don't use outside knowledge unless I ask, and label it if you do.

INPUTS (edit these)
- Company: [Website, e.g. lamnahealthcare.com]
- What I sell: [One line, e.g. cloud infrastructure managed services — skip if you ran the start-here prompt]

STEPS
1. Find the company by its website (no match: retry once by name, show match and score) and confirm it's the parent, not a subsidiary or sister company. If several match, ask me. Use Draup's exact name from then on. Note its primary industry.
2. Pull the account's top 50 outsourced workloads with engagements, and each one's share of that total.
3. Pull the industry's top 50 outsourced workloads and shares the same way. If it returns zeros, try the parent industry and name it.
4. For the industry's top 20, compute an index: account share ÷ industry share. Under 0.5 = under-indexed; over 2.0 = over-indexed (editable defaults).
5. Pull the account's top 10 providers and the industry's top 10, leaving out agencies, staffing, market-research and merchandising firms. Find leaders missing at the account.
6. People and timing: at [Company], pull the top 3 leaders in the business function closest to [What I sell] and the most important news item from the last 90 days where it is the actor.

OUTPUT
- Bottom line: 2 sentences — the clearest gap or excess and what it means for [What I sell].
- Recommended next step: a person from step 6 (name and title), what to do, and why now (the dated news item or another dated fact); if none turned up, say so.
- "Workload mix" (top 10 by industry share): Workload | Account share | Industry share | Index | Read.
- "Under-indexed": up to 3 matching [What I sell], each as a question ("peers outsource this more; is it in-house?"). "Over-indexed": up to 3 that may suit consolidation or rate pressure.
- Gaps: what Draup lacked; ask in discovery.
- Detail: rows 11–20 of the mix and "Providers" (Industry rank | Provider | At the account? engagements or No).

RULES
- Shares are of each top-50 total, not all work; say so. The index is fragile: internal use only, never in front of the client.
- Exclude catch-all workloads (Project/Programs Management, Account Management, Talent Acquisition) from Under and Over picks.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Date every fact. If Draup has no data, write "Not in Draup"; never fill gaps from memory. If a name returns nothing, retry once with Draup's spelling and say which worked.
- Engagement counts are "active engagements (Draup-derived)", not signed contracts; never quote outsourced headcount.
- Rank providers by engagements yourself.
- News: the named company must be the actor. Drop stock chatter, charity, sponsorships, awards, political commentary, passing mentions, look-alikes and re-dated stories unless they bear on What I sell. Conflicting names or numbers: say so, repeat neither; single-source figures are unverified.
- People: full profile titles and professional information only, checked against the function; flag subsidiary or branch staff. Never show or use the demographic fields (gender, ethnicity, age), emails, phones or social links some profiles carry. No C-level, EVP or "Head of"? Pull the next page of 10 in the function once for Chief, EVP, CIO or "Head of" titles. Mark "verify" any C-level profile whose tenure or past employers don't fit the parent; keep it out of drafted copy. Several share a title? List them and ask. Leadership data lags about 3 months. End any list of people with one line: profiles found in the function, pages read, and how many were dropped and why.
- If [Company] sells technology or services, drop priorities, news and hiring about its own offerings before choosing an angle; never pitch it its own category.
- Phone-first: bottom line and next step first; at most 2 tables up front (5 columns, 10 rows each), reference tables under "Detail"; about 420 words including tables.
```

### Quick version

```text
Bottom line and next step (named person, dated why-now) first. Compare [Company]'s outsourced workload mix and top providers with its industry's in Draup. Show where it's under- or over-indexed and which leading industry providers it doesn't use.
```

### Follow-ups

- Is [Company] hiring in-house for the under-indexed workloads?
- Which industry peers outsource the under-indexed workload most? Give me 5 names as proof.
- Draft a 100-word peer-benchmark email to the person in the next step, without the index numbers.

### Tips

- An under-indexed workload is either greenfield or done in-house. A quick look at job postings tells you which.
- Use the index to plan, not to pitch. In front of the client, talk about what peers do, not the multiplier.
