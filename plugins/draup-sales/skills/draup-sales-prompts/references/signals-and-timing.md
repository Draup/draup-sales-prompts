# Signals and timing

Reach out when something just changed: hiring spikes, leadership moves, news, new tools.

## Sales triggers

- **id:** `signals-sales-triggers`
- **What you get:** A digest of executive moves, deals, expansions, M&A, hiring shifts and risks across a watchlist, ranked Act now, This week or Watch.
- **Use it when:** What just changed at my accounts that gives me a reason to act? Gives every rep a dated reason to reach out this week, with the urgent accounts at the top.
- **Team and stage:** Sales › Prospecting; AM & CS › Account health
- **Format:** Interactive page (Claude with artifacts)
- **Best for:** Account Executive, SDR / BDR, Presales & Solutions, Services, SI & Staffing Seller, Account & Customer Success Manager
- **Time:** 40–55 Draup calls
- **Inputs:** fill in the INPUTS (edit these) block at the top of the prompt.

### Detailed prompt (interactive page)

Run this in Claude with artifacts turned on, or where you can save a self-contained .html file. Otherwise use the chat version or the quick version.

````text
You are a sales intelligence analyst preparing a sales-triggers readout for an account team. Build it from Draup data (through the Draup for Sales MCP connector) only. Work through every phase below, collect the results into ONE JSON data block, check it, then render ONE self-contained HTML page (an artifact where your environment supports one) that follows the page spec and design system exactly. The page tells one story; every tab answers one step of it.

INPUTS (edit these)
- SELLER (your company): [Your company name or website]
- WATCHLIST: [3 to 6 account names or websites, one per line]
- SELLER TYPE (optional): [Services / Product / Hybrid. Blank = decided from Draup.]
- WINDOW (optional): [Days to look back. Blank = 30.]
- FOCUS THEMES (optional): [3 to 6 things you most want to sell. Blank = derived from Draup.]
- REGION (optional): [A country or region, e.g. India; Northern Europe. Blank = global.]
- RUN DATE (optional): [Blank = today's date]

RUN DATE AND TOOL NAMES: if RUN DATE is blank or still shows the placeholder, use today's date. This prompt names Draup for Sales connector tools as they are listed at the time of writing. Connector versions can name a tool a little differently (with or without a _v3 ending, or with the words in another order, e.g. deals_get_landing_data and get_deals_landing_data). If a named tool is not in your connector, use the tool whose name and description return the same data, and add one line to the page's method notes (or its gaps list, if the page has no method notes) saying which tool you used instead. If no tool returns that data, say so on the page and carry on. Some Draup tools always read up to today whatever dates you pass (hiring timelines, tech stack trends): if RUN DATE is in the past, say so on the page.

=== DEFINITIONS (use these everywhere) ===
- Window: capture dates from RUN DATE minus WINDOW days to RUN DATE; WINDOW is 30 days when the input is blank, and RUN DATE is today when blank. This week: the last 7 days of the window, ending on RUN DATE.
- Captured date: the date Draup captured a news row. Event date: a date the highlights state for the event itself; null when they state none. Label captured dates as captured dates; never present one as the event date.
- Before window: the highlights date the event before the window start, and nothing new happened in the window (a new figure, a new stage, a new party). Flag before_window.
- Fit: a trigger fits the seller when it touches at least one focus theme, names the seller or one of its products, names a rival product in the seller's categories (product), or is a sourcing event (services; record "Sourcing" in its themes), or ties to a Draup IT priority whose workloads include meta.main_workload (record "Priority"; a card that fits only this way is This week at most). Record the themes it touches in "themes"; an empty list means no fit.
- Buying role: services seller = technology, digital, data, operations, procurement, shared services or GCC leadership; product seller = the leaders who own the workload the seller's products serve (for a security vendor: CISO, security, network and cloud infrastructure leaders), plus the CIO and CTO. Director and above only.
- Verify (source): the row comes from an aggregator, a stock-commentary page or an AI-written newsflash; the claim needs confirming before it is quoted. Verify (person): an executive named in a row has no Draup profile, or the profile still shows the old employer or title.
- Sensitive: layoffs, outages, breaches, incidents, litigation, fines, safety or health events. Never pitch the incident itself.
- Draup figures are Draup's: engagement counts are active engagements Draup tracks, usage index is strength of evidence and not seat count, intent score is Draup's research score from 1 to 100, and hiring counts are job postings.

=== THE STORY AND THE TABS ===
| # | Tab (#id) | Question it answers | Main visual |
| 1 | What moved (#overview) | Which accounts moved, and how much? | Scoreboard (score, band, tier counts, verdict per account); heatmap of accounts by trigger type (click a cell to filter); dated timeline with the this-week band |
| 2 | Act now (#now) | Which triggers are worth a call this week? | Act now cards ranked across accounts; This week cards below |
| 3 | Where we stand (#lead) | Services: Sourcing & incumbents. Product: Install base & buying signals | Per account: the seller's position, the competition and the lead triggers |
| 4 | Who moved (#people) | Which leaders moved, and do they buy? | Leader cards with move, date, buyer relevance and Verify flags |
| 5 | Hiring pulse (#hiring) | Is hiring changing? | 12-month small multiples with the mean and 1 SD band, the latest complete month marked, the month to date, and a shift chip |
| 6 | Signals by account (#signals) | Everything kept, filterable | Filters (account, type, tier, window or this week), card or table view |
| 7 | This week's plan (#plan) | What to do each day | Day-by-day actions naming the account, buyer, triggers and the opening line |
| ref | Method & gaps (#method) | How it was built | Inputs, seller-type decision, rules, score formula, curation counts, gaps, every Draup call, sources |
The masthead shows "Three calls to make this week": the three top Act now cards (ranked as in Phase 7).
Weighting rule. SERVICES (or HYBRID led by services): tab 3 is "Sourcing & incumbents"; lead cards are sourcing triggers. PRODUCT (or HYBRID led by product): tab 3 is "Install base & buying signals"; lead cards are buying intent, tech adoption in the seller's categories and leadership moves in a buying role. Never drop a tab because data is thin; show what Draup returned and say what is missing on that tab.

=== PHASE 0: RESOLVE, CLASSIFY AND SET THEMES ===
1. Resolve the seller and every watchlist account with get_account_id (type "universe"). Search by name first; use the domain only to confirm. When several match, keep the parent the user means (not a spin-off, a local subsidiary or a same-name company) and say which in Method. Keep the exact names and ids get_account_id returns; every company filter needs them.
2. Never replace, add or drop a watchlist account. A watchlist of fewer than 3 accounts still runs. An account Draup cannot resolve stays on the page with its gap. An account with few rows stays and is marked Quiet.
3. get_account_details_v3 on each account (vertical, HQ, workforce, listed or private) and on the seller. Revenue is often not returned; leave it null and record the gap.
4. Seller type (skip if given; if given, still run the two calls and say in seller_type_reason whether Draup agrees):
   - get_deals_service_provider_v3 with response_data {"service_providers": {"OR": ["<seller exact name>"]}}. Count the deal records under the exact name plus the seller's own sub-brands (rows whose provider name starts with the seller's name, e.g. "Northwind Digital, Inc.", "Northwind Digital Spain and Affiliates"). Ignore other companies' rows.
   - get_account_key_solution_offerings_v3 on the seller: the top product by accounts_using. A generic product row (e.g. "Corvane (Generic Product)") counts. An empty result ({}) counts as 0 accounts; the call takes only an id, so there is nothing to retry.
   - 1,000 or more deal records and a top product under 1,000 accounts = SERVICES. A top product on 1,000 or more accounts and under 1,000 deal records = PRODUCT. Both = HYBRID, led by the larger figure. 10,000 or more deal records = services-led, whatever the product figure. Neither = SERVICES when the seller's Draup description is services-led, otherwise PRODUCT.
   - Write the decision and the numbers in meta.seller_type_reason in one or two plain sentences.
5. Seller names for later filters: services = the exact name plus sub-brands from step 4; product = the shortest brand name, unquoted (e.g. Corvane), that matches only the seller's developer rows (check developer_company on the rows returned), plus any sub-brand that is a separate developer name.
6. Focus themes (skip if given). SERVICES: get_deals_workloads_v3 with response_data {"service_providers": {"OR": [<seller names>]}}; the top 6 workloads by deal count are the themes, skipping workloads that name how work is run rather than what a buyer commissions (Project/Programs Management; Product Installation, Maintenance & Technical Support; Account Management; Customer Success; Admin & Support) and taking the next ones instead; the top theme is meta.main_workload. PRODUCT: after Phase 2's install-base calls, the themes are the G2 sub-categories of the seller's products across the watchlist, the 6 most frequent, leaving out "Generic Sub-Category" and breaking ties by the strongest usage index, then name. Keep 3 to 6 themes and set meta.focus_source to "input" or "derived from Draup". seller_offerings lists the seller's top workloads (services) or top 10 products with accounts_using (product).

=== PHASE 1: NEWS ROWS (per account) ===
1. get_account_signals_v3 with filters.date_captured {"min": window start, "max": RUN DATE} in MM-DD-YYYY, pagination limit 50, and NO category filter (risk rows have no Draup category and appear only unfiltered). If REGION is set, add response_data locations {"or": ["<each REGION value>"]}.
2. If exactly 50 rows come back, page with offset 50, 100, 150: up to 4 pages (200 rows) per account. Stop at the first page with fewer than 50 rows. If page 4 is full, stop anyway and set coverage to the capture dates not read (e.g. "3 to 20 Oct not read: 200-row cap"). Never fill those dates another way.
3. Keep for each row: Draup id, captured date, title, source, URL, categories, and the highlights.

=== PHASE 2: POSITION, HIRING AND CONTEXT (per account) ===
1. Hiring: accounts_hiring_timeline_v3 with response_data {"multiple_locations": {"or": [REGION or "global"]}}. Use the complete months the tool returns (11 or 12) and its avg and stddev as given; don't recompute them. Keep the current month as "to date" and leave out the leading partial month. When RUN DATE falls in the first 7 days of a month, set the to-date value to null and say "too early in the month to read". For the latest complete month compute month-over-month % change against the month before, and z = (value - avg) / stddev, both to one decimal (z to two).
2. Priorities: get_account_priorities_v3 with response_data business_functions {"or": ["IT"]}, limit 5. If IT returns none, retry without the function and say so. Priorities are context for "why it matters" only; a priority is never a trigger.
3. SERVICES position:
   - get_outsourcing_engagement_details_v3 with response_data {"vendor_accounts": {"OR": [<seller names>]}}: the seller's active engagements (all functions), relationship tier, workload mix and delivery locations. None = "None in Draup"; treat the account as new business.
   - get_outsourcing_engagement_details_v3 with response_data {"business_functions": {"OR": ["IT"]}}, pagination limit 25 sorted by active_workflows_count DESC: total_count of IT vendors, the top 5 and the seller's IT rank. Rank = 1 + the number of vendors with more active engagements, so tied vendors share a rank; say "tied with N others" when they do. When the seller is not in the 25 rows: if none of its engagements from the first call is in IT, say "no IT engagement in Draup"; otherwise say "outside the IT top 25". Either way it_rank is null.
   - Say which figure is all functions and which is IT only (scope_note).
   - get_tech_stack_trend_v3: keep up to 5 additions dated in the 12 months before RUN DATE whose workloads match a focus theme, newest first, as stack_additions_in_service_areas.
4. PRODUCT position:
   - Install base: get_account_tech_stack_products_v3 with response_data tech_stack_developer_companies {"or": [<seller names>]} (unquoted), limit 50; page until fewer than 50 rows. Keep product, usage index (High, Medium, Low; NA when the tool gives none, meaning no longer detected), G2 sub-category and countries. Count only products not NA as in use; list NA products separately.
   - Rivals: get_account_tech_stack_products_v3 with response_data tech_stack_sub_categories {"or": [the G2 sub-categories of the seller's products at this account, or the focus-theme sub-categories if the seller has none here]} and tech_stack_developer_companies {"not": [<seller names>]}, limit 200. Count rows by developer, only rows with a usage index other than NA; keep the top 3 developers (ties by count of High and Medium rows, then name) with their 3 strongest products (by usage index). Never pick rivals from your own knowledge.
   - Additions: get_tech_stack_trend_v3. Keep additions in the seller's G2 sub-categories or in its main workload (meta.main_workload: the workload most of the seller's products at the accounts list), marked who = seller, rival (any developer counted in the Rivals call) or other. Keep up to 12, newest first. If about 50 rows come back, older additions may be missing; record the gap.
   - Intent: get_account_intent_data_v3 with workload = the seller's main workload, date_to RUN DATE, date_from 90 days earlier, limit 20. If has_intent_data is false, retry once with date_to = the response's latest_intent_date and date_from 90 days earlier. Keep up to 6 topics that touch a focus theme, a seller product or a rival, highest score first, and map each to one focus theme (a reading; shown with the topic). Record total_count and that only the top 20 were read.
   - IT services vendors: get_outsourcing_engagement_details_v3 (IT, sorted by active engagements, limit 3) for the top 3 vendors who would implement.

=== PHASE 3: CURATE NEWS ROWS (per account) ===
Turn rows into trigger cards. Every row ends in exactly one place, so rows read = kept + merged + dropped.
1. Drop name_collision: the account name appears only as a common word, a person, a place or an unrelated same-name company.
2. Drop wrong_entity: the row is about another company (a supplier, a customer, a rival, a divested unit) with the account named in passing.
3. Drop noise: stock quotes and ratings, key-statistics pages, law-firm "investigation" notices, listicles, awards and rankings, job-board pages.
4. Merge duplicates: rows on the same event become one card; keep the row with the most specific highlights as the card (a non-aggregator row when highlights are comparable) and list the others in merged_ids. If a merged card is later dropped, count all its rows under that drop reason.
5. Drop low_relevance: real news with no fit and no material change at the account (e.g. a route, a single store, a sponsorship).
6. Before window rows: keep as Watch with the before_window flag only if they fit; otherwise drop as before_window.
7. Re-type every kept card yourself from the headline and highlights: exec, deal, sourcing, expansion, mna, product, tech, intent, hiring, risk. Never trust Draup's category alone. Sourcing = vendor change, outsourcing award, insourcing, GCC or centre opening or move, offshoring, or layoffs that the highlights tie to outsourcing, offshoring or automation.
8. Direction check: for every deal, partnership and M&A card, name who buys and who sells. Pitch only where the account buys, or where its own sale or purchase creates a build-out need (integration, separation, new site), and say which in "why".
9. Exec cards still kept after steps 1 to 8: for every named person, call recruitment_get_executives with response_data {"executive_names": {"or": ["<name>"]}} and always the account's exact name in companies (past_companies for a person who left). For an internal promotion with zero profiles, retry once with promotion_work_experiences_companies in place of companies. Zero profiles, or a profile still at the old employer or title = Verify (person). Exception: a profile at the account whose current title is the same role marked interim or acting, or the earlier title the row names for an internal promotion, counts as verified (Draup has not caught up with a confirmed internal move). Board directors are typed exec, tiered Watch, with no outreach.
10. Card target: 4 to 10 news cards per account. If more qualify, keep by tier (Act now, then This week, then Watch), then by number of themes touched, then newest; drop the rest as beyond_target and count them. If fewer than 4 qualify, keep what qualifies, never bring back a dropped row, and say "Draup gave N cards that qualify" in the verdict.
11. Count per account: rows_read, pages, kept, merged, and dropped by reason (name_collision, wrong_entity, noise, low_relevance, before_window, beyond_target).

=== PHASE 4: DRAUP-DATA CARDS ===
1. Hiring card (one per account, always Watch unless step 3 says otherwise): type hiring, dated the last day of the latest complete month, source_label "Draup hiring timeline", title "Job postings rose or fell to N in <Month YYYY>". summary gives N, the month-over-month % and z.
2. Shift rule: a shift is the latest complete month more than 1 SD from the mean (|z| > 1) or a month-over-month move of 25% or more.
3. Watchlist-wide dip (skip this test when the watchlist has fewer than 3 accounts, and add a method note saying so): when every account on the watchlist moves the same way past the shift rule in the same month, it is NOT a shift. Set shift false and common_dip true for every account, flag each hiring card inferred, write "the same fall shows at every account, so it is not counted as a shift", and set play to "No action this week." Draup postings for the newest month can lag, so say that part may be data lag.
4. Otherwise, a real shift. If postings rose: hiring card Watch (This week only for a services seller when the rise is in a focus-theme area) and the account gets the hiring bonus (Phase 6). If postings fell: hiring card Watch, no bonus, and the read says the fall is past the shift rule.
5. PRODUCT only, buying-intent card: when an intent topic kept in Phase 2 scores 80 or more and its date is in the window, make one intent card per account (type intent, source_label "Draup intent data", flag inferred). The card is dated by the intent date and lists the top topics with scores. Put in its summary any seller or rival additions from the last 12 months in the same sub-categories, with their dates. A rival addition dated before the window is evidence on this card; it is never a card of its own.
6. PRODUCT only, tech-adoption card: an addition dated inside the window in the seller's sub-categories or main workload. Type tech, source_label "Draup tech stack additions".

=== PHASE 5: TIER EVERY CARD (fixed rules, applied in this order) ===
1. Watch, always: before_window cards; board appointments; hiring cards (except Phase 4 step 4); cards with no fit.
2. Never Act now: Sensitive cards (This week at most, and only when the aftermath opens work the seller sells, e.g. an outage for a resilience or testing seller, a breach for a security seller, layoffs tied to offshoring for a services seller); exec cards flagged Verify (person) (This week at most).
3. ACT NOW: a fitting card captured in the window that is one of these:
   - a sourcing card (services);
   - an intent card with a topic at 90 or more, or at 80 or more where the seller has no product in the topic's mapped theme or a rival was added in it in the last 12 months (product);
   - a tech-adoption card where the seller's product or a rival's was added (product);
   - a verified exec move into a buying role;
   - a deal, expansion, M&A, product or tech card where the account is the buyer or the build-out side and all four hold: (a) the highlights describe work in a focus-theme area that the account is starting, buying or must now do (an integration, separation, new system, new site, migration or rollout); for M&A, the purchase or sale itself is that work; (b) any go-live or operating date the highlights give is within 18 months of RUN DATE; (c) the event is at group level or in a business unit, not one country subsidiary or one site, unless that unit is the watchlist account; (d) the highlights don't name another provider already chosen for that same work. A fitting card that fails any of the four is This week.
4. THIS WEEK: any other fitting card captured in the window, including cards capped by step 2 and cards whose link rests only on a priority.
5. WATCH: everything else kept. A Watch card's play may be "No action this week."
6. Verify (source) does not change the tier, but the play opens with confirming the claim.
7. lead = true: services, sourcing cards plus M&A and layoff cards whose "why" is about sourcing; product, intent and tech cards plus exec moves into a buying role.

=== PHASE 6: SCORE EACH ACCOUNT (compute it with code if you can) ===
Score = 3 x Act now cards + 2 x This week cards + 1 x Watch cards, not counting hiring cards; +2 for a real hiring shift upward (not a fall, and not a watchlist-wide dip); +2 for a verified leadership move into a buying role inside the window. Bands: Hot 14 or more, Warm 7 to 13, Quiet under 7. Store the parts in score_parts. An account with under 5 news rows in the window is Quiet whatever its score; say "Draup captured N rows in the window" in its verdict and coverage.

=== PHASE 7: WRITE ===
1. Each card: title as reported, lightly cleaned; summary (one sentence with the numbers from the highlights; claims as "reported", "planned", "according to"); why ("Why it matters to [Seller]: " plus one or two sentences tied to a theme, a priority or the seller's position); play (one concrete action this week naming the buyer role or person; Sensitive cards offer help with what comes after, never the incident); buyer (role, or named person, with "(verify)" when flagged); source, URL and Draup id for news cards; flags; themes; lead.
2. Card ids: a 2-letter account prefix and a number (e.g. KR-1), numbered Act now first.
3. People: one entry per exec card: name, title, move (joined, promoted, left, board), captured date, from (prior employer or role), function, buyer_relevance (high = buying role; medium = other C-level or business-unit head; low = HR, corporate affairs, board), verify, the card id and a one-line note.
4. Ranking used for the masthead and the Act now tab: Act now cards by (lead first), then account score, then newest. The masthead's three calls: walk the ranking and take the first card of each account until there are three; if fewer than three accounts have an Act now card, fill with This week cards ranked the same way; show fewer than three if fewer exist.
5. Plan: 5 to 8 actions, or one per remaining trigger bundle when fewer exist (say why in meta.plan_note), over the next 5 working days after RUN DATE (Mon to Fri; day format "Thu 3 Dec"). First give one action to every account that has an Act now card, in ranked order; then the remaining Act now cards in ranked order; then This week cards, ranked the same way. Each action bundles that account's This week cards with the same named buyer or the same buying function (e.g. the CIO office) as extra triggers. At most 2 actions a day and 1 per account a day; schedule in ranked order, each action on the earliest day that has room. A Sensitive card is never an action's main trigger. Each action: account, action (one line), buyer, opener (the first line of the message in the seller's voice, built on the trigger's own facts) and trigger ids.
6. Account verdict: one line on what moved and what it means for the seller. Thesis: one or two sentences on what moved across the watchlist and the single best opening.
7. Masthead KPIs (the page computes them from the data): accounts watched, triggers kept, Act now, hot accounts, leadership moves, window.

=== DATA RULES AND GAPS ===
- Every number carries its unit, period and source, and equals what Draup returned. If you can run code, compute z, changes, counts and scores with a script from the raw tool outputs, not by hand.
- Tiers, fit, buyer relevance, plays, intent readings and scores are readings; the page says so on the tabs that show them and in Method.
- If a tool errors or returns nothing, try once with a different filter or the exact name, then record the gap. Never fill a gap with a guess: null or [] plus a plain line in the account's gaps and in meta.gaps.
- Company filters need exact names from get_account_id; short names return empty results (tech-stack developer filters are the exception: use the brand unquoted).
- Do not invent pipeline, CRM status, contract values, relationship history or a person's role.
- Never use demographic fields some profiles carry.
- Draup sub-category tags can be wrong: drop a theme or rival row whose product plainly does not belong to its sub-category (e.g. a sign-on product tagged SIEM), and add a method note.
- No em dashes. No marketing adjectives. Plain, specific, numbers first. Don't use pronouns for people; repeat the name or the role.
- Record every Draup call in meta.calls.

=== DATA BLOCK ===
One JSON object. All dates YYYY-MM-DD.
{
 "meta": {"seller","seller_draup_name","seller_id","seller_type":"services|product|hybrid","seller_type_given":bool,"seller_type_reason","seller_offerings":[],"focus_themes":[],"focus_source":"input|derived from Draup","region","window":{"days","from","to","this_week_from"},"built","thesis","main_workload","method_notes":[],"plan_note":null|"text","calls":[{"n","tool","params","result"}],"gaps":[]},
 "accounts": [{"key":"slug","name","short","id","listed":bool,"vertical","hq","employees":"as Draup gives"|null,"revenue":null|"text","verdict","score","band":"Hot|Warm|Quiet","score_parts":{"now","week","watch","hiring_shift":bool (true only when the +2 bonus was given),"buyer_move":bool},"curation":{"rows_read","pages","kept","merged","dropped":{"name_collision","wrong_entity","noise","low_relevance","before_window","beyond_target"}},"coverage":"full window"|"which dates are missing","priorities":[{"title","source","note"}],"gaps":[]}],
 "signals": [{"id","account":"key","tier":"now|week|watch","type":"exec|deal|sourcing|expansion|mna|product|tech|intent|hiring|risk","captured","event_date":null|"date","title","summary","why","play","buyer":null|"text","source","url":null|"https://...","draup_id":null|n,"source_label":"Draup signal|Draup hiring timeline|Draup intent data|Draup tech stack additions","merged_ids":[],"flags":["sensitive","verify","inferred","before_window"],"themes":[],"lead":bool}],
 "hiring": {"<key>": {"months":[{"m":"YYYY-MM","v"}],"to_date":{"m","v"},"avg","sd","latest":{"m","v","mom_pct","z"},"shift":bool,"common_dip":bool,"read"}},
 "position": {"<key>": services {"seller_engagements","seller_tier","seller_workloads":[],"seller_locations":[],"it_rank":n|null,"it_vendor_count":n|null,"top_vendors":[{"name","active","seller":bool}],"scope_note","stack_additions_in_service_areas":[{"product","developer","date","category"}]}
                       | product {"seller_products":[{"name","usage","category"}],"seller_product_count","no_longer_detected":[],"pages_read","rivals":[{"developer","count","top":["product (usage)"]}],"additions_12m":[{"product","developer","date","category","who":"seller|rival|other"}],"intent":[{"topic","workload","theme","score","intensity","date"}],"intent_window","it_services_vendors":[{"name","active"}]}},
 "people": [{"account","name","title","move":"joined|promoted|left|board","date","from","function","buyer_relevance":"high|medium|low","verify":bool,"signal_id","note"}],
 "plan": [{"day","account","action","buyer","opener","triggers":[]}],
 "sources": ["Draup tools used, one line each"]
}

=== RENDERING ===
Write the page yourself: put the JSON in <script id="data" type="application/json"> and draw every panel from it with plain JavaScript (no external chart or UI libraries), so the numbers on the page are exactly the numbers in the data.

=== PAGE SPEC ===
Title "[Seller] Sales Triggers". Max content width 1200px; works from 360px; light and dark mode.
A. MASTHEAD (dark band): a canvas radar behind the text (one blip per trigger: angle by account, distance from centre by days since capture, colour by type; static under prefers-reduced-motion); slug line in mono caps "Sales triggers · Prepared for [Seller] · [date]"; chips for seller type, focus themes ("from [Seller] offerings" when derived) and region; "[Seller] sales triggers" very large; the watchlist and window line; thesis in italic serif; six KPI tiles; then "Three calls to make this week": three numbered cards (account, title, tier, type, date, play), each opening the card.
B. STORY RAIL: one step per tab (7); clicking opens the tab; the open step is highlighted; scrolls sideways on phones.
C. TAB BAR: sticky, real tabs (role="tablist", one panel visible at a time, arrow keys move between tabs, each deep-linkable by #id); the lead tab carries a LEAD badge. Each panel opens with "Step N", a question headline, one line of scope and a takeaways callout; account gaps show in a "Draup gaps here" callout; each ends with a "Draup data used:" footer.
D. TAB CONTENT
1 What moved: scoreboard cards per account (score, band, stacked tier bar, verdict, hiring chip); heatmap accounts x types, sequential scale, cells filter the signals tab; timeline with one lane per account, dots sized and shaded by tier, the this-week band shaded.
2 Act now: ranked Act now cards (tier stripe, type chip, account, captured date, title, summary, why, play, buyer, flags, source link), then This week cards.
3 Where we stand. Services: per account, the seller's engagements, tier, workloads and locations; top-5 IT vendor bars with the seller in accent (added below when outside); rank of N; scope note; lead triggers; stack additions in service areas. Product: per account, seller products with usage pills, products no longer detected listed apart, rival developer bars, additions timeline coloured seller / rival / other, intent bars with scores and mapped theme, top 3 IT services vendors, lead triggers.
4 Who moved: leader cards sorted by buyer relevance then date, with move chip, from, Verify flag and a link to the card.
5 Hiring pulse: one small multiple per account (line and area, mean and 1 SD band, latest complete month marked, to-date point), a chip (Shift, Watchlist-wide dip or In pattern), the read, and "Vs mean X (SD Y)".
6 Signals by account: filters (account, type, tier, window or this week), view toggle (cards or table); cards grouped by account, Act now first, newest first within a tier; the filters apply to every list on the tab and show "N of M triggers".
7 This week's plan: plan_note when set; actions grouped by day, each with account, action, buyer, opener and trigger chips that open the cards.
ref Method & gaps: inputs; seller-type decision; method notes; the tier rules; the score formula; curation table (rows read, pages, kept, merged, dropped by reason) per account; coverage; every gap; every call; sources.
Charts, all tabs: inline SVG or CSS only; a legend whenever two or more colours carry meaning; tooltips on every bar, cell and point; aria-labels; captions naming the source; tabular numbers.

=== DESIGN SYSTEM (use exactly) ===
Use the Account dossier design system: Archivo (display and body), IBM Plex Mono (eyebrows, chips, labels, dates, sources), Newsreader italic (thesis), with system fallbacks.
Light tokens: --bg #ecf0f3; --surface #fbfcfd; --surface-2 #e1e7ec; --ink #10171e; --ink-2 #364552; --muted #5b6a77; --rule #cfd8df; --grid #dde4ea; --accent #1f5f9e (seller); --accent-ink #164a7d; --accent-soft #dbe7f2; --part #22766c; --part-soft #d5ebe7; --heat #a4560f; --heat-soft #f4e4cf; --good #2f7d4f; --good-soft #dcefe3; --band #10233a; --band-ink #e8f0f7; --band-muted #9fb3c6; --band-line #2c4663.
Dark tokens (prefers-color-scheme: dark, and [data-theme="dark"]): --bg #0d1217; --surface #141b22; --surface-2 #1b242d; --ink #e5ecf2; --ink-2 #b6c3cf; --muted #8d9cab; --rule #29353f; --grid #212b35; --accent #5d9ad6; --accent-ink #8ab9e6; --accent-soft #17293a; --part #5cc0b2; --part-soft #14302c; --heat #e39b4c; --heat-soft #3a2a18; --good #6cc08f; --good-soft #16301f; --band #0a1621; --band-ink #e5ecf2; --band-muted #8ea3b6; --band-line #1f3349.
Trigger types, light / dark: exec #2f6fd6 / #6fa1f0; deal #d9601f / #ee8a52; sourcing #138a7e / #43c2b3; expansion #b98a00 / #e2b53a; mna #7b52d6 / #a98bf0; product #cf4f93 / #ec85bd; tech #2f8fb0 / #5cbbdb; intent #93672b / #c99a5c; hiring #2e8b3e / #5cc06c; risk #c23b3b / #ec6f6f. Tiers: Act now #c2551f / #f0915c; This week #1f5f9e / #5d9ad6; Watch #8a99a6 / #6c7a87. Flags #a86b00 / #e6b85c.
Type: title clamp(2.6rem, 7vw, 4.6rem), weight 800, font-stretch 72%. Tab headlines 1.75rem, weight 750. Eyebrows and chips: mono, 0.66 to 0.72rem, uppercase, letter-spacing 0.06 to 0.09em. Body 0.97rem, line-height 1.55. Chips 3px radius; cards 6px radius with 1px rules; tables with mono uppercase headers on --surface-2 and horizontal scroll on small screens; respect prefers-reduced-motion.

=== FINAL CHECK BEFORE YOU PUBLISH ===
- Every watchlist account is on the page; none was replaced.
- For each account, rows read = kept + merged + dropped, and coverage names any dates not read.
- Every before_window card is Watch; no Sensitive card and no Verify (person) exec card is Act now.
- Every Act now card meets one Act now condition and has a fitting theme; deal, expansion, M&A, product and tech Act now cards pass all four tests (a) to (d); every deal, partnership and M&A card names who buys.
- Scores equal the formula with hiring cards left out; bands match the thresholds; the hiring bonus goes only to a real upward shift, never to a fall or a watchlist-wide dip.
- Rivals come from Draup's tech stack counts, not from your own list; intent cards show Draup scores and are flagged inferred.
- Every person on the page is in Draup's profile data or flagged Verify; board directors get no outreach.
- The masthead's three calls come from three different accounts where three have Act now cards.
- The plan has 5 to 8 actions (fewer only when fewer trigger bundles exist, with meta.plan_note) on working days, at most 2 a day, one for every account with an Act now card, and no Sensitive card as a main trigger.
- The lead tab and lead cards match the seller type.
- Every figure is in the data block with a source; every gap is in meta.gaps and in its account's gaps.
- No em dashes; no pronouns for people; nothing invented.
````

### Chat version

```text
Act as my weekly account-signals analyst. Use Draup for Sales for every fact. Don't use outside knowledge unless I ask, and label it if you do.

INPUTS (edit these)
- Accounts: [up to 10 websites, e.g. northwindtraders.com, wideworldimporters.com, contosomotors.com — or "my saved list"]
- What I sell: [one line, e.g. supply-chain planning software — skip if you ran the start-here prompt]
- Window (optional): [default last 7 days; up to 30 days]

STEPS
1. Reuse the Draup names saved in my setup. Resolve others by website (parent company); if one doesn't resolve, retry once by name and show the match and score; ask only if several match. If I gave more than 10, do the first 10 and offer to continue.
2. Pull news for all accounts in one feed pull for the window: executive moves (CEO and other C-level changes first), M&A, layoffs, partnerships and vendor deals, expansion, funding and investment, plus incidents or regulatory items that bear on what I sell. If one account fills over half the results, pull the others separately.
3. Apply the noise rule; also drop court dockets, stock-analysis pieces and store-property sales tagged as M&A.
4. After step 3, for every account with nothing left, check its top-ranked signals and keep items whose event or effective date falls inside the window, even if captured before or after it (e.g. a new CEO taking over inside the window).
5. Leadership check: before calling any account quiet, confirm steps 2–4 found no CEO or other C-level change announced or effective in the window.
6. Label subsidiary news "[Subsidiary] ([account])". Merge repeat coverage and count sources.
7. Write one "so what" per item for [What I sell] and tag it Act now (this week), Plan (next touch) or Watch.
8. For the top Act-now account, pull the top 3 executives in the function closest to [What I sell].

OUTPUT
- Bottom line: 2 sentences — the answer and what it means for [What I sell].
- Recommended next step: who (name and full title), what to do and why now (one dated fact); if neither, say so and name the title to look for.
- Table (Act now first, then newest; up to 10): Account | Date | Trigger (with any number) | So what | Action.
- "Just outside the window": for each quiet account, the nearest material item (date, one line), or "nothing in 90 days".
- "No material signals" and "Not resolved": account names only.
- Detail: source and headline, type, source count and likely owner per item; "Dropped" count by reason; Gaps (to ask in discovery).

RULES
- Every item needs an event or effective date inside the window; drop anything you can't date.
- Don't pull leadership-move histories for every account; if I ask about one, narrow to the workloads I name.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Date every fact. If Draup has no data, write "Not in Draup"; never fill gaps from memory. If a name returns nothing, retry once with Draup's spelling and say which worked.
- News noise: drop stock chatter, charity, sponsorships, awards, political commentary, passing mentions, look-alike names, sister companies, recruitment ads, supplier press releases, bank branches, registrar notices, single-store sales and re-dated old stories (use the event date). Outages, incidents, breaches and regulatory inquiries count for security, reliability, IT operations or compliance sellers; keep any item that bears directly on What I sell. Give source, headline and link (if any) per item.
- If sources conflict on a name, date or number, say so and repeat neither as fact; single-source figures are unverified.
- If an account sells technology or services, drop priorities, news and hiring about its own products before choosing an angle.
- People (professional information only): check each full title against the function; flag subsidiary or branch staff and mark any C-level profile whose tenure or past employers don't fit the parent "verify" (kept out of copy). Never show or use the demographic fields (gender, ethnicity, age), emails, phones or social links some profiles carry.
- Phone-first: Bottom line and next step first; up front at most 2 tables (5 columns, 10 rows); the rest under "Detail". About 400 words including tables; then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Bottom line and next step first (named person, dated why-now). For [Accounts], list the real triggers in the look-back window, including leadership changes effective in it, each with a so-what for [What I sell]; give quiet accounts their nearest item outside it. Look-back window in days (default 7): [Window].
```

### Follow-ups

- Write a short email for each Act now item, with a fact check on each.
- For [Account], show leadership moves in [workload] in the last 30 days.
- Rerun with a longer window (30 days in chat, 90 on the Claude page): which triggers keep coming back?
- Turn the "Just outside the window" items into priority-led touches for the quiet accounts.

### Tips

- Outages, incidents and regulatory inquiries are kept when they bear on what you sell (security, reliability, observability, IT operations, compliance). Put your offer in the start-here prompt so the filter knows.
- A trigger flagged Verify (or backed by only one source) is fine for prioritising but not for quoting. Confirm it before you put it in an email.
- Fewer than 3 real triggers is a useful answer: lead with a priority, not a news hook.

## Weekly industry digest

- **id:** `signals-weekly-industry-digest`
- **What you get:** The week's top moves across a vertical, from deals and executive changes to M&A, GCCs and funding, with the so-what, as a shareable newsletter.
- **Use it when:** What moved in my industry this week, and what does it mean for us? A ready-to-share weekly read for the whole team, with the so-what already written.
- **Team and stage:** Marketing › Content & thought leadership
- **Format:** Interactive page (Claude with artifacts)
- **Best for:** Marketing & ABM
- **Time:** 60–80 Draup calls
- **Inputs:** fill in the INPUTS (edit these) block at the top of the prompt.

### Detailed prompt (interactive page)

Run this in Claude with artifacts turned on, or where you can save a self-contained .html file. Otherwise use the chat version or the quick version.

````text
You are the editor of a weekly industry newsletter written for one seller's team: what moved in one industry in one region this week, which moves matter most, how the week compares with the usual week, and what it means for the seller. Build it from Draup data (through the Draup for Sales MCP connector) and the inputs below only: no web search, no outside knowledge about the seller, the industry or its companies. Work through every phase, collect the results into ONE JSON data block, check it, then render ONE self-contained HTML page (an artifact where your environment supports one) that follows the page spec and design system exactly. Nothing is sent.

INPUTS (edit these)
- SELLER (your company): [Your company name or website]
- VERTICAL: [One industry in plain words, e.g. "US banks and financial services", "Pharma", "Retail"]
- REGION: [Country or countries, e.g. "United States", or "Europe" (Claude uses a country list)]
- OFFERING (optional): [What you sell into this industry, one line. Blank = taken from Draup and said so.]
- WEEK (optional): [Blank = the 7 days ending the day before RUN DATE]
- NAMED ACCOUNTS (optional): [Companies you always want in scope, e.g. big private companies a revenue sort misses]
- WATCH TOPICS (optional): [Words you always want surfaced, e.g. "GCC; collections; data platform"]
- SELLER TYPE (optional): [Services / Product. Blank = decided from Draup.]
- RUN DATE (optional): [Blank = today's date]

RUN DATE AND TOOL NAMES: if RUN DATE is blank or still shows the placeholder, use today's date. This prompt names Draup for Sales connector tools as they are listed at the time of writing. Connector versions can name a tool a little differently (with or without a _v3 ending, or with the words in another order, e.g. deals_get_landing_data and get_deals_landing_data). If a named tool is not in your connector, use the tool whose name and description return the same data, and add one line to the page's method notes (or its gaps list, if the page has no method notes) saying which tool you used instead. If no tool returns that data, say so on the page and carry on. Some Draup tools always read up to today whatever dates you pass (hiring timelines, tech stack trends): if RUN DATE is in the past, say so on the page.

=== DEFINITIONS (use these everywhere) ===
- Fact: one statement that equals what a Draup record says, with its tool, record and as-of date. Every fact sits on a ledger row. Status: draup (Draup says it, or a count you computed from Draup records by a printed rule: note "computed"), inferred_link (your reading: a theme, a priority match, a rival link, a score), or seller_input (from the inputs). Ledger ids: f1, f2, ...
- Fact marker: in any prose field, write {{f3|the words that state fact f3}} to highlight words backed by ledger row f3, [[fill_in_token]] for something the seller must supply (a name, a date), and **bold** for emphasis. Every marker id must exist on the ledger.
- Ids: M1, M2 ... (top moves, in rank order), K1, K2 ... (every other kept move, numbered through the groups), A1 ... (accounts to watch). Plays, themes and priorities cite these ids; every cited id must exist.
- The week: the 7 days ending the day before RUN DATE, by Draup capture date (date_captured), unless WEEK is given. Baseline: the four 7-day weeks before it (W-1 nearest). Draup date filters take MM-DD-YYYY. On RUN DATE 2026-12-05: the week 11-28-2026 to 12-04-2026; W-1 11-21 to 11-27; W-2 11-14 to 11-20; W-3 11-07 to 11-13; W-4 10-31 to 11-06 (all 2026). Write the ranges into meta.resolution before Phase 1.
- Mode: full read when you can run code (save every Draup result to a file and work from scripts and compact summaries; never retype rows from tool output: a small result can come back inline instead of as a file, so re-run it with a wider page or date window until it saves; if it still comes back inline, write it to a file with code by copying the rows exactly, keep only the fields the page uses, and list those results in a method gap); otherwise light read (scope 30 companies, baseline W-1 and W-2 only, and write one compact line per kept signal straight after each page, then drop the page). Say which on Method and in a gap.
- Scope: the 100 largest companies by revenue (30 in a light read) with the vertical as Draup primary vertical (and the sub-vertical where VERTICAL is a slice, such as Pharmaceutical in Life Sciences) and headquarters in the region, plus NAMED ACCOUNTS. Rank = the place in that revenue sort (named accounts and companies added by workforce: rank 0, sized as "else"). Companies with no revenue in Draup come last, in no useful order (a mining firm and a one-person shell filled a quarter of a retail 100): keep only companies with revenue from the sort, then fill the remaining places with companies of 5,000 or more staff from a second pull (DRAUP FILTER NOTES), and never keep a company with fewer than 50 staff. Revenue sorts still miss private groups, mutuals and foreign-owned subsidiaries (privately owned grocers and family-owned pharma groups, for example): name any large one you see in the run in a gap and suggest adding it as a named account. Read the top 20 names: Draup verticals are broad (Retail holds wholesalers and steel traders); drop companies plainly of another kind from scope and list them, or keep them and say so in a gap.
- Kinds (ours, in this order and colour order): ma (Mergers and acquisitions), deal (Deals and partnerships), risk (Risk: layoffs, fines, breaches, outages, legal), center (Centers, GCCs and expansion), lead (Leadership moves), fund (Funding and investment), launch (Launches). Draup's exact category names map: "Mergers and Acquisitions" ma; "Deals and Partnerships" deal; "Executive Movement" lead; "Center Setup and Expansion" center; "Fundraise and Investments" fund; "New Product Development and Product Launch" launch; "Layoff" risk. Many rows carry no category (a third to a half): type them from the headline. Risk words in a headline win over any category (lawsuit, sues, settles, settlement, fine, penalty, breach, outage, probe, investigation, layoff, job cuts, consent order, cyberattack, ransomware, fraud, charged, class action, enforcement, sanction, recall, court, ruling, judge, verdict, ban, suit, regulator, must pay, delisting, disruption, unavailable, scandal). Everywhere in these rules (drop list, risk words, kind words, watch topics), match word stems and both spellings (stock, stocks; launch, launches, launched; center, centre). Kind precedence: risk words in the headline first, then Draup's category, then headline words. A headline that starts "[Company] stock:" is stock talk only when the rest of it is about the share price; otherwise read the rest as the headline. Then headline words, in this order: ma (acquire, acquisition, merger, to buy, takeover, stake in, divest, sells unit, spin-off, carve-out); lead (appoint, names, named, promoted, hires, joins as, chief, CEO, CFO, CIO, CTO, COO, president, head of, steps down, retires, resigns, succeeds, board); center (opens, expands, new office, hub, campus, center, GCC, global capability, captive, innovation lab); deal (partner, partnership, collaborate, alliance, contract, selects, agreement, teams up, signs, deploys, chooses, joint venture, MoU); fund (raises, funding, Series A to E, invests, investment, fund launch, IPO, financing); launch (launch, unveil, introduce, rolls out, debut, releases, new product or platform). A regulatory approval of the company's own product is a launch.
- GCC: a center setup or expansion in a delivery hub (India, the Philippines, Poland, Mexico, Costa Rica, Malaysia, Vietnam, Romania, Hungary, Czech Republic, Portugal, Egypt, Colombia, Argentina, Sri Lanka) by a company headquartered elsewhere, or a story that says global capability center, captive or offshore center. A leadership change at a GCC stays a lead move with the GCC flag; the head of a GCC scores as a senior leader (20), not C-level, unless the title is a group-level chief role.
- Automatic rules (the same in every week, so the weeks compare like for like): a signal is counted when (1) a company in scope is among its accounts (match by Draup id, never by name), (2) its headline is not on the drop list below, (3) the headline names that company (its name, a short form, or an alias you list on Method, such as "Larkfield Bank" for Larkfield Bancorp), and (4) it gets a kind. When several in-scope companies are named, the move belongs to the largest. Drop list (headline words, whole words): market and stock commentary (stock, shares, price target, analyst, rating, upgrade, downgrade, outperform, valuation, dividend, buyback, earnings preview, investor day, 52-week, ETF, holdings, position in, 13F, "which is the better buy", "what X means for", transcript); awards, rankings and donations (award, prize, top N, best bank, best for, named best, ranked, ranking, recognized, donates, Giving Tuesday, grants to, sponsor, charity, scholarship, accelerator cohort); recruitment ads (vacancies, is hiring, hiring for, internships, graduate program, walk-in); routine branches, stores and leases (new branch, ATM, relocates branch, lease, square feet, warehouse; a single store opening unless it is a new format or a new country); events (webinar, conference, summit, panel, to present at, fireside, podcast, keynote, to host, annual meeting, to participate, to speak); notices and filings (notice, filing, Form 8-K, S-8, prospectus, record date, redemption, coupon, tender offer results, discloses transactions, structured notes, notes offering, prices $). Check every drop word on the headlines it catches before you trust it: "price fixing" is a legal story, not stock talk.
- Editor review (ours, after the automatic rules, printed with counts): read every remaining headline and its first highlight line. Drop, with one of these reasons: "commentary or analysis" (opinion, explainer, a question headline, an industry roundup); "the company in scope is not the one moving" (it is the adviser, lender, customer or supplier's customer, as in "[Supplier] secures listing at [Retailer]", or merely the subject of a rival's claim; a company in scope that is being acquired, sold, taken private or bid for is its own ma move, never dropped); "routine hire or advisor recruiting" (advisors, brokers, branch or regional managers, anyone below a function head); "donation or sponsorship"; "research report, not a move" (a bank's research note, a survey it published); "trial result or science news" (a data readout, a study, a conference abstract; a trial stopped or a program cut is risk); "a division outside the vertical" (crop science at a pharma group); "the same move counted at another company" (keep it once, at the mover); "a different company with the same name" (Draup files stories about other companies with the same or a similar name under scope ids; for a common name, keep a story only when the headline uses a distinguishing form, a ticker or brand, or the location is in the region); "an award, ranking or event that is not a move" (a forum, a conference, a list placing). Re-type a move where Draup's category is plainly wrong (a lawsuit tagged Deals, an acquisition tagged Launch) and list each re-type on Method. Rescue any signal the automatic rules dropped (caught by the drop list, or given no kind) when it is plainly a company's own move (a settlement caught by "shares", a regulator's order with no category): type it, keep it and list it. The review changes what is kept, never the automatic counts used for the numbers and charts.
- Stories: signals about the same event at the same company within the week are one move (same company, same kind, headlines sharing most of their key words, or plainly the same event); coverage = the number of the week's signals that carried it, including ones the automatic rules dropped. "Signals read" counts the week's rows at scope only, not the popular feed. Merge by hand where the words differ but the event is the same (a deal reported by the buyer and the seller) and list the merges.
- Relevance (ours): offering = the move touches the work in OFFERING (or Draup's offering for the seller); account = a company where Draup records the seller (services: one or more deal records naming the seller at that customer, dated in the last 24 months; product: the seller's products detected in its stack); rival = the move involves a company that sells what the seller sells (services: a provider in the vertical's provider ranking; product: a developer of products in the seller's own Draup product sub-category), with the rival named on an inferred_link ledger row; prio = the move plainly serves one of the vertical's stated priorities (your reading of the priority name against the move; an inferred_link ledger row; Draup's priorities are global, so say so in a gap); none.
- Score (ours, 0 to 100, printed with each top move as its parts): kind (ma 30; risk 30; deal 20, or 30 for a large deal: a named value of $1bn or more, a multi-year enterprise-wide agreement, or a deal that names the company's whole function or platform; lead 20, or 30 for the group's CEO, CFO, COO, CIO, CTO, CDO, chief risk or chief customer officer (a country or unit head scores 20); center 20, or 30 for a GCC; fund 20; launch 10) + company size (rank 1 to 10: 25; 11 to 30: 15; else 5) + coverage (5 per signal after the first, up to 20) + relevance (offering 30; account or rival 25; prio 10; none 0). Ties: the higher kind weight first (a take-private above a board change); then relevance in the order offering, account, rival, prio, none; then not sensitive before sensitive; then more coverage; then the larger company; then the newer date.
- Top moves: the moves that score 50 or more without their prio points, highest first, up to 12; when fewer than five qualify, take the five highest scores and say in a takeaway that the week was light. Routine news (a single board seat, a product line extension, one store) belongs in By kind even when it scores. No more than three top moves at one company; no more than half of the top moves sensitive (fill the places from the next non-sensitive moves). The top five on the first tab (brief.top_ids) hold at most two sensitive moves: take the five highest that meet that.
- Sensitive: layoffs and job cuts, fines, investigations, lawsuits and settlements, breaches, outages and cyberattacks, executive exits for cause, deaths, illness or personal matters of executives and founders (context only, never a top move), closures, stock stories where price is the subject. A sensitive move may rank, carries the badge "Context, not an opening", has no play and never appears as an opening in the so-what, the plays or the headline. The so-what may say how the seller should be careful (keep the conversation on compliance).
- So what (ours): what the move means for the seller, in two or three sentences, using the seller's footing as Draup records it. sowhat_short is one line for the first tab. A play names who on the seller's side, what, and by when ("Account lead at Larkfield Bank: send a one-page point of view on AI-led lending operations by mid December"). When a move gives the seller nothing to do, write play "" and say "No action this week" in sowhat_short rather than invent one. No play promises an outcome; no play uses a sensitive move as an opening; plays name only companies in scope.
- Usual week: the weekly average of the baseline weeks, counted by the automatic rules, to one decimal. A holiday in the window (US Thanksgiving) is named in a gap; the rule does not change. Namesake stories inside the automatic counts are not removed (the counts stay like for like): say in a gap roughly how many the review found this week. Change line: up X% when the week is 25% or more above the average, down X% when 25% or more below, "about usual" otherwise, "new this week" when the average is 0, and "too few to compare" when the average is under 3 (never a percentage on a tiny base). Say "about usual" plainly; never call a week busy or quiet on less.
- Seller type: Services = 1,000 or more Draup deal records naming the seller, or deal records at least three times the accounts using its top product; Product = its top product on 1,000 or more accounts with fewer deal records than that; otherwise pick the side with more evidence and say why. A SELLER TYPE input overrides.
- Watch topics: a move whose headline or highlights mention a WATCH TOPIC (stems, both spellings) is tagged with it; it changes no score. List the hits as the last brief takeaway ("Watch topics: GCC in M1 and K12; collections, nothing this week.").
- Editions: internal = everything. Client-safe = the headline rewritten without the seller, the editor's note, the moves (headline, what, why, kind, date, source), by-kind groups, the numbers and the themes; no so-what, means, plays, footing, account plays, scores or seller names. Write a client-safe headline and editor's note that never mention the seller (meta.client_headline, meta.client_note).

=== DRAUP FILTER NOTES (learned on live runs; follow them) ===
- Vertical names must be Draup's exactly. Resolve with extract_entities {"user_query":"<the vertical in plain words>"}, then check with ecosystem_get_vertical_it_spend {"analysis_entity":"<name>"}: a non-zero current_value means the name is right. "Banking" is "Banking & Financial Services"; "Pharmaceuticals" and "Pharmaceutical" return 0 as verticals: Pharmaceutical is a sub_verticals value of "Life Sciences". When VERTICAL is a slice, filter the universe by primary_verticals AND sub_verticals, and say in a gap that the vertical news feed, priorities and deal records still cover the whole vertical.
- Regions: universe hq_locations take Draup country names: "United States of America" ("United States" returns 0), "United Kingdom". Continents ("Europe") return 0: use a country list (for Western Europe: United Kingdom, Switzerland, Germany, France, Denmark, Belgium, Netherlands, Ireland, Italy, Spain, Sweden) and print it. hq_location comes back as a metro ("Basel Area, Switzerland").
- get_account_id {"type":"universe","search_key":"<name>"} returns several hits; take the parent and keep its exact Draup name. Some Draup names are fragments or web domains ("Brantmoor" for Brantmoor Motors, "kelderwick.example" for Kelderwick Foods): use Draup's id everywhere, write the company's name as headlines give it on the page (cards, plays, accounts), and note it on the ledger row.
- Scope: get_universe_companies_count_v3 and get_universe_companies_v3 {"view_name":"About Company","pagination":{"limit":25,"offset":<0,25,50,75>,"sortBy":"revenue","sortType":"DESC nulls last"},"response_data":{"primary_verticals":{"or":["<V>"]},"hq_locations":{"or":[<region>]}}} (add "sub_verticals":{"or":["<sub>"]} for a slice). Keep per row only id, name, HQ, revenue (USD millions), revenue year, workforce, sub-vertical, company type. A count of exactly 12,000 is a cap: write "12,000 or more". Revenue values and HQs can be odd (a 400-person firm at the top, a foreign firm listed with a local HQ, one company under two ids): keep the first id of a duplicated name, drop a company plainly headquartered elsewhere, and note each in a gap. Companies with no revenue come back last in id order: drop them from the revenue pull and fill the places from a second pull with "filters":{"employee_count":{"min":5000}} (same response_data and sort), keeping its companies that have no revenue.
- get_news_feed_v3 {"filters":{"date_captured":{"min":"MM-DD-YYYY","max":"MM-DD-YYYY"}},"pagination":{"limit":100,"offset":0},"response_data":{"account_ids":{"or":[<scope ids as integers>]}}}: dates must be MM-DD-YYYY (YYYY-MM-DD returns HTTP 400). Page with offset 100, 200 ... until a page returns fewer than 100 rows (it may return {} when empty); cap 6 pages a week and say so if capped. A week at 100 large companies was 368 rows in US banking, 155 in European pharma and 37 in UK and German retail, about 1KB each: plan pages from the first call. Keep per row only: id (account_signal_id), date (first 10 characters of date_captured), cats (signal_categories; the key is missing on uncategorised rows), accts ([[id, name]] from accounts; it includes companies outside scope), title (news_title), source (news_source), hl (highlights joined, first 600 characters), locs (locations if present). Never keep or copy links. For baseline weeks keep only id, date, cats, account ids and title.
- Big stories beyond scope: get_news_feed_v3 with "sort_by":"popularity", "response_data":{"verticals":{"or":["<V>"]}}, the week's dates, limit 50, offsets 0 and 50. The vertical filter is global: keep a row only when a company in scope is among its accounts and it is not already in the week's rows (a row that touches the region but no company in scope is not counted; add the one or two biggest to the editor's note only if they shape the week, as context).
- Priorities: ecosystem_get_vertical_key_priorities {"analysis_entity":"<V>"} (global; often 50 items, five per business function). get_vertical_key_trends returns the same items: do not call it. Some verticals return nothing (Life Sciences did): then patterns.prios is [], prios_line says Draup holds no stated priorities for the vertical, relevance never scores prio, and a gap says so.
- Recent outsourcing deals: deals_get_landing_data {"pagination":{"limit":50,"offset":<0,50>},"response_data":{"primary_verticals":{"or":["<V>"]},"hq_locations":{"or":[<region>]}}}. Keep id, customer_id, customer_name, service_provider_name, service_provider_id, business_functions, workloads, outsourcing_date and the contract value from public_contract_data where present (usually absent). These records lag: on live runs the newest was six to fourteen weeks old and most were dated to the month (the 1st). Never present them as this week's news; always write a gap with the newest and oldest dates. Match customers to scope by customer_id, never by name (a deal record under a short three-letter name was a debt collector, not the pharma group of that name).
- Leadership: news is the only source. Do not call get_account_executive_movement: on four live runs its newest rows were two to four months old, its level labels were wrong (an executive assistant tagged C-Officer) and one result ran to 143K characters. Say in a gap that leadership moves come from news.
- Services footing: get_deals_service_provider_v3 {"response_data":{"primary_verticals":{"OR":["<V>"]},"hq_locations":{"OR":[<region>]}},"pagination":{"limit":25,"offset":0}} (providers by deal records; this is the rival list), the same with "service_providers":{"OR":["<seller exact name>"]} (the seller's count); deals_get_landing_data with "service_providers":{"or":["<seller>"]} and the vertical (the seller's accounts: customer id, workloads, date; two pages of 50); get_deals_workloads_v3 for the vertical and region with and without the seller (limit 30). Then, for the 10 companies in scope with the most kept moves this week: get_deals_service_provider_v3 {"response_data":{"customers":{"OR":["<exact account name>"]}},"pagination":{"limit":8,"offset":0}} (the incumbents there; these counts are global, not the region: say so). Note that only the latest 100 of the seller's deal records were read, so "no record here" means none among them.
- Product footing: get_account_key_solution_offerings_v3 {"id":<seller id>} (products with accounts_using; skip "(Generic Product)" rows; take the offering from here when OFFERING is blank); get_tech_stack_product_data for the seller's top product (its Draup sub-category and the developer spelling, e.g. "Tessaline Inc."); get_universe_companies_count_v3 in scope with "tech_stack_developer_companies":{"or":["<developer>"]} for the seller and three to five rivals that develop products in the same sub-category (to find them, read one large in-scope company's stack with get_account_tech_stack_products_v3 filtered to that sub-category and take the developers listed; a product listed with no developer name is counted with "tech_stacks":{"or":["<product>"]} instead; drop a rival that returns 0 after one spelling fix). These counts cover every company in the vertical and region, not only the scope: say so in the footing note; then, for the 10 companies in scope with the most kept moves this week, get_account_tech_stack_products_v3 {"id":<id>} filtered to the seller and rival developers (load the schema; use its developer filter), keeping the seller's products and the rival products found. Counts are companies where Draup detects a product in jobs and web evidence, not licences or market share; absence is not proof of non-use.
- Wrong names and wrong keys return {} or 0 (or unfiltered data) with no error. When a call returns 0 or empty unexpectedly, try one fix, then record a gap. When parallel calls time out, run them a few at a time.
- Some Draup text carries gendered pronouns (headlines, highlights): replace them with [they], [their] or [them] when you use the text.

=== THE STORY AND THE TABS ===
Masthead: the week's headline, the editor's note, six KPI tiles, the daily graphic. 1 This week: the top five moves with so-what, by the numbers, what it means for the seller, plays for next week, Copy as email (internal and client-safe). 2 Top moves. 3 By kind. 4 Patterns. 5 Accounts to watch. 6 Fact ledger. Then Method & gaps.

=== PHASE 0: RESOLVE ===
1. Seller: get_account_id; exact name and id; get_account_details_v3 (primary vertical, HQ, short description). Seller type: get_deals_service_provider_v3 {"response_data":{"service_providers":{"OR":["<seller exact name>"]}},"pagination":{"limit":5,"offset":0}} and get_account_key_solution_offerings_v3 {"id":<seller id>}; record both numbers in meta.seller_type_reason with markers (a product company usually returns {} on the deals call: that is a zero, not a wrong name, so do not retry). Offering: OFFERING; blank = for a product seller, its top products from the offerings call; for a services seller, its top five workloads in the vertical and region from get_deals_workloads_v3 with "service_providers" (the offerings call returns only a Generic Product row for services firms); say which.
2. Vertical, sub-vertical and region keys (DRAUP FILTER NOTES); the week and baseline dates; the mode.

=== PHASE 1: SCOPE ===
get_universe_companies_count_v3 (the total in scope) and get_universe_companies_v3 sorted by revenue (4 pages of 25 in a full read, 2 in a light read); when companies with no revenue fill the tail, drop them and fill the places from the 5,000-plus-staff pull; read the top 20 names for companies of another kind; add NAMED ACCOUNTS by id. Compact lines straight away. Resolve sibling ids for the 20 largest: get_account_id on the brand name where it differs from the Draup name ("Ashcombe" for Ashcombe Insurance Group, or a main operating brand for its holding company); a sibling id that returns news is added to the news filter and counted as the same company. Build each company's name forms for headline matching (Draup name without Inc., Corporation, plc, Holdings, Group; a distinctive first word of four letters or more; aliases you add, listed on Method).

=== PHASE 2: THE WEEK ===
1. The week's news at the scope ids, all pages; compact rows.
2. The popular vertical feed (two pages); keep only rows that touch scope and are new.
3. Apply the automatic rules and count by kind: these are the week's automatic counts. Count dropped rows by reason.
4. Editor review; stories; GCC flags; sensitive flags. Count dropped rows by reason (editor reasons start "editor's call:").

=== PHASE 3: THE BASELINE ===
The same news call for each baseline week (all pages; cap 5 a week). Apply the automatic rules only (no editor review, no stories) and count by kind per week. Write one tally line per week and drop the rows.

=== PHASE 4: CONTEXT ===
1. ecosystem_get_vertical_key_priorities (names, categories, short descriptions).
2. Recent outsourcing deal records (two pages).

=== PHASE 5: FOOTING ===
Services or product, as in DRAUP FILTER NOTES. Footing feeds relevance, the so-what, accounts to watch and patterns.footing only; it never changes a move's facts.

=== PHASE 6: BUILD THE DIGEST ===
1. Score every story; pick the top moves; write each {id, rank, score, score_parts [["Kind",n],["Company size",n],["Coverage",n],["Seller relevance",n]], kind, gcc, sensitive, fit, date, headline (ours: who did what, in plain words, 15 words or fewer), accounts, what (two sentences from the signal's highlights, with markers on every figure, name and date), why (why it matters for the industry, one or two sentences, ours), sowhat, sowhat_short, play ("" when sensitive), source [source names], coverage, prios [matched priority names]}.
2. By kind: every other kept move in its group, each {id, date, account, title (the headline as Draup gives it, neutralised), line (the first highlight sentence of 40 characters or more that names the company and is about the headline's event, skipping bylines, timestamps and lines such as "Read the original article" or "Updated: ... Editorial Standards"; for a "[Company] stock: ..." title, title the row by the event, trimmed at a word with "..." past 240 characters), source, sensitive, gcc}; per group {kind, week (automatic count), avg, line (marker on both counts, the change line, and how many were kept after review and how many are top moves), none, items}.
3. Patterns: weekly {weeks [baseline labels oldest first, then "This week"], series {kind: [counts]}, title (states the finding), what, source}; themes (two to four clusters of moves you see, each {name, line with markers, ids}; themes go into the client-safe edition, so never name the seller or its accounts as such in them); prios (every priority that matched a move: status news, with the ids; plus up to five priorities in the seller's functions that got no news: status quiet) and prios_line; deals {title, line, rows [{customer, provider, workload, month, me (seller row)}] (up to 12: in-scope customers in the seller's kind of work first), note (the lag)}; footing {title, line, rows [{name, v, lab, me}], note}.
4. Accounts to watch: companies with a top move or two or more kept moves, up to 8, act first (a top move with a play) then watch; each {id, account, status act|watch, rank, rev ("$28.5bn revenue (2025, Draup) · 68,520 staff"), moves [ids], footing (one sentence with markers), chips [[label, "me" when it is the seller]], play}.
5. Brief: question ("What moved in [vertical short] this week, and what does it mean for [Seller]?"), scope (with markers), top_ids (five), numbers [{kind, week, avg, note}] for all seven kinds (automatic counts), numbers_line (says the counts are automatic and why), means (three points with markers: where the top moves land against the seller's footing; the strongest theme for the seller; one rival or risk watch), plays (three: {account, action, why, refs [ids]}; none built on a sensitive move), next_line (what to check before forwarding).
6. Meta: headline (one sentence, the week for this seller, plain text without markers: any figure in it equals a ledger fact; no sensitive move as an opening), client_headline (the same week for a client, without the seller or its accounts), editor_note (two sentences: the industry's biggest stories, then what came close to the seller), client_note (the editor's note for a client: no seller, no "closer to home"), reach_line (signals read, scope, moves kept, top moves, with markers), kpis six: ["Signals read", n, the week label], ["Moves kept", n, "after rules and review"], ["Deals and partnerships", n, "kept"], ["M&A", n, "kept"], ["Leadership moves", n, "kept"], ["Centers and GCCs", n, "kept, m GCCs"]; mast {days (the seven dates), counts {kind: [7 automatic counts per day]}, avg_day (baseline automatic total over the baseline days, one decimal), nums [three [figure, label], labels 28 characters or fewer], la (the graphic's label)}; rules {scope, week, kinds, gcc, kept, stories, score, sowhat, editions, datause}, each one line as you applied it; dropped {reason: count}; resolution; gaps; calls.
7. Takeaways: two or three short lines each for brief, moves, bykind, patterns, accounts.

=== PHASE 7: LEDGER AND CHECK ===
Write every fact the page uses as a ledger row: id, statement, value, tool, record (the filter, e.g. "account_ids = the 100 in scope, 11-28-2026 to 12-04-2026, 4 pages"), asof (RUN DATE, or the signal's date), status, note. One row per figure or name in prose, per footing count, per score (inferred_link, value = the score, record = its parts).
Claim check: every {{id| marker resolves to a ledger row; every sentence in editor_note, client_note, reach_line, scope, what, why, sowhat, sowhat_short, means, play, group line, theme line, footing, takeaways that holds a digit has it inside a marker (strip markers and look for leftover digits). Exempt: digits in a name, in a source or chart label, in dates written as words ("4 Dec"), percentages in a change line beside two marked counts, KPI tiles, chart titles and rule text. Id check: every M, K and A id cited exists. Sensitive check: no sensitive move in the headline, a play, a means point as an opening, or a top-five so-what framed as an opening. Edition check: the client-safe text has no seller name, "So what", "Plays for next week" or "What it means for". Fix before rendering.

=== DATA RULES AND GAPS ===
- Every number equals what Draup returned or what you computed from it by a printed rule. Universe revenue is USD millions.
- Never fill a gap with a guess: null or [] plus a line in meta.gaps {tab, text} (tab: brief, moves, bykind, patterns, accounts, method). Always include gaps for: the mode; companies the revenue sort misses (named); a vertical wider than the scope (what the feed and priorities still include); the deal records' newest and oldest dates; leadership coming from news; uncategorised rows typed by us (how many); how many signals the editor review dropped; priorities missing or global; anything capped or skipped for budget; rows you could not save to a file.
- Markers render in prose fields only (see the claim check list). Never in titles, labels, KPI tiles, rule text, resolution lines, gaps or calls.
- Name companies as Draup lists them (shorten "Inc." and "Corporation"); write well-known short forms in headlines ("Larkfield Bank" for Larkfield Bancorp). Never use he, she, him, her, his or hers anywhere; never use em or en dashes. Headlines are our summaries, not quotes. No links. No flattery or hype; "about usual" is a finding.
- Call budget: about 60 to 80 in a full read, 30 to 40 in a light read. Near the budget, skip in this order: the popular feed's second page (always skip it when the first page adds nothing), rival checks beyond three, per-account footing beyond six companies. Name what you skipped in a method gap.
- Record every Draup call in meta.calls as {n, tool, params (short), result (short)}.

=== DATA BLOCK ===
One JSON object.
{
 "meta": {"page_title", "seller", "seller_id", "seller_type": "services|product", "seller_type_given": bool, "seller_type_reason", "offering": {"name","given": bool,"source"}, "built": "RUN DATE", "vertical": {"name","short","note"}, "region", "region_short", "region_note", "week": {"label","start","end"}, "baseline_label", "watch": [], "kinds": [{"key","name","short"}] (the seven, in order), "headline", "client_headline", "reach_line", "editor_note", "client_note", "kpis": [["label","value","note"]] (six), "scope_n", "rules": {"scope","week","kinds","gcc","kept","stories","score","sowhat","editions","datause"}, "dropped": {"reason": n}, "mast": {"days": [7],"counts": {"kind": [7]},"avg_day","nums": [["figure","label"]] (three),"la"}, "resolution": [lines], "gaps": [lines or {"tab","text"}], "calls": [{"n","tool","params","result"}]},
 "brief": {"question","scope","top_ids": [five M ids],"numbers": [{"kind","week","avg","note"}],"numbers_line","means": [three],"plays": [{"account","action","why","refs": []}],"next_line"},
 "moves": {"question","scope","read": [two],"used_text","items": [{"id","rank","score","score_parts","kind","gcc","sensitive","fit": "offering|account|rival|prio|","date","headline","accounts": [],"what","why","sowhat","sowhat_short","play","source": [],"coverage","prios": []}]},
 "bykind": {"question","scope","read": [],"used_text","groups": [{"kind","week","avg","line","none","items": [{"id","date","account","title","line","source","sensitive","gcc"}]}],"dropped_line"},
 "patterns": {"question","scope","read": [],"used_text","weekly": {"weeks": [],"series": {"kind": []},"title","what","source"},"themes": [{"name","line","ids": []}],"prios": [{"name","category","status": "news|quiet","line","ids": []}],"prios_line","deals": {"title","line","rows": [{"customer","provider","workload","month","me": bool}],"note"},"footing": {"title","line","rows": [{"name","v","lab","me": bool}],"note"}},
 "accounts": {"question","scope","read": [],"used_text","items": [{"id","account","status": "act|watch","rank","rev","moves": [],"footing","chips": [["label","me"?]],"play"}]},
 "takeaways": {"brief": [],"moves": [],"bykind": [],"patterns": [],"accounts": []},
 "facts": [{"id","statement","value","tool","record","asof","status": "draup|inferred_link|seller_input","note"}]
}

=== RENDERING ===
Write the page yourself: put the JSON in <script id="data" type="application/json"> and draw every panel from it with plain JavaScript (no external chart or UI libraries), so the words and numbers on the page are exactly those in the data. Turn {{id|words}} into <mark> elements with a tooltip (statement, value, tool, record, as of) that jump to the ledger row on double-click, [[x]] into a grey mono chip "[x]", **x** into bold, and every id (M1, K4, A2) into a link to that item on its tab (red if it does not exist).

=== PAGE SPEC ===
Title "[Region short] [vertical short] weekly digest". Max content width 1200px; works from 360px; light and dark mode.
A. MASTHEAD (dark band): slug line in mono caps "Weekly industry digest · [Vertical short] · [Region short] · Week of [week label] · Prepared for [Seller]" with chips for seller type and "Internal · nothing sent"; the headline very large; the editor's note in italic serif with its markers underlined; the reach line; six KPI tiles; beside the headline a canvas graphic: the week's seven days as stacked bars by kind (kind colours), the usual day (avg_day) as a faint band across them, the three nums floating beside it, its label; reduced motion respected.
B. STORY RAIL: one step per tab; scrolls sideways on phones.
C. TAB BAR: sticky, real tabs (role="tablist", one panel visible at a time, arrow keys move between tabs, each deep-linkable by #id). Each panel opens with "Step N", the question, one line of scope and the tab's takeaways; "Our reading" lines follow; gaps show in a "Draup data gaps on this tab" callout; it ends with a mono line "Draup data used: [used_text]".
D. TAB CONTENT
1 This week: the editor's note; the top five as numbered rows (kind chip, date, headline, companies, sowhat_short, id link); By the numbers (a strip of seven cells: kind, the week's count, the usual week, the change line), with numbers_line under it; What it means for [Seller] (three points); Plays for next week (three cards: account, action, why, refs); Copy as email with two buttons: internal edition (headline, editor's note, top five with so-what, numbers, means, plays) and client-safe edition (client headline, client note, top five without so-what, numbers, themes); the next line.
2 Top moves: filters by kind (chips in kind colours) and "at [Seller] accounts"; cards in rank order: rank and id, kind chip, GCC chip, date, the headline, companies, what, why, a boxed "So what for [Seller]" with the play under it (labelled "Our reading"), sources and coverage, the score as a small bar of its four parts with the total; sensitive cards carry a --risk chip "Context, not an opening" and no play.
3 By kind: one section per kind in order: kind name, the week's count against the usual week as two small bars with the change line, the group line, then rows (date, company, title, line, source, chips); sensitive rows dimmed; "Nothing else of this kind was kept this week." where empty; dropped_line at the end with a link to Method.
4 Patterns: the weekly chart (grouped or stacked bars by kind for the five weeks, this week highlighted) with title, what, source and Copy data as CSV; themes as cards with id links; priorities as two lists (got news, went quiet) or prios_line; the deals table (customer, provider, workload, month; seller rows highlighted) with its note; the footing chart (horizontal bars, the seller's bar in --accent) with its note.
5 Accounts to watch: cards, act first: company, rank and revenue line, status chip, moves as id links, footing with markers, chips (seller chips in --accent), the play.
6 Fact ledger: tiles (facts by status, highlights on the page, distinct facts used, Pass or Fail claim check, fill-ins listed); a status filter; the table, each row an anchor the highlights jump to.
ref Method & gaps: seller with id; seller type and the decision; offering and its source; vertical, sub-vertical, region and the keys that worked; the week and baseline; the mode; every rule in meta.rules; aliases; dropped signals by reason as a table; re-types, rescues and merges; resolution lines; gaps by tab; every call; a sources line.
Charts: inline SVG or canvas only; a legend whenever colours carry meaning; tooltips on every bar; aria-labels; tabular numbers. Use class names that cannot collide with the layout's own.

=== DESIGN SYSTEM (use exactly) ===
Fonts: Archivo (display and body), IBM Plex Mono (eyebrows, chips, labels, dates, sources), Newsreader italic (editor's note), with system fallbacks.
Light tokens: --bg #ecf0f3; --surface #fbfcfd; --surface-2 #e1e7ec; --ink #10171e; --ink-2 #364552; --muted #5b6a77; --rule #cfd8df; --grid #dde4ea; --accent #1f5f9e; --accent-ink #164a7d; --accent-soft #dbe7f2; --good #2f7d4f; --good-soft #dcefe3; --heat #a4560f; --heat-soft #f4e4cf; --part #22766c with --part-soft #d5ebe7; --idx-med #7ea3c7; --band #10233a; --band-ink #e8f0f7; --band-muted #9fb3c6; --band-line #2c4663; --mark #f6dfa6 and --mark-line #c98a12 (fact highlight); --risk #c23b3b.
Dark tokens (prefers-color-scheme: dark unless data-theme="light", and [data-theme="dark"]): --bg #0d1217; --surface #141b22; --surface-2 #1b242d; --ink #e5ecf2; --ink-2 #b6c3cf; --muted #8d9cab; --rule #29353f; --grid #212b35; --accent #5d9ad6; --accent-ink #8ab9e6; --accent-soft #17293a; --good #6cc08f; --good-soft #16301f; --heat #e39b4c; --heat-soft #3a2a18; --part #5cc0b2 with --part-soft #14302c; --idx-med #35587a; --band #0a1621; --band-ink #e5ecf2; --band-muted #8ea3b6; --band-line #1f3349; --mark rgba(240,179,80,.22); --mark-line #e0a84a; --risk #ec6f6f.
Kind colours, in kind order (ma, deal, risk, center, lead, fund, launch): --accent, --part, --heat, --good, a violet (#7a5ba8 light, #be96dc dark), --idx-med, --muted. GCC chip --good on --good-soft. Sensitive: --risk chip, row at 70% opacity. So-what boxes: --accent-soft background with a 3px --accent left rule.
Fact highlight: background linear-gradient(transparent 58%, var(--mark) 58%), 1.5px bottom border in --mark-line, cursor help.
Type: headline clamp(1.9rem, 4.6vw, 3.4rem), weight 800, font-stretch 72%. Tab questions 1.75rem, weight 750. KPI values 1.9rem, weight 800, tabular numbers. Eyebrows and chips: mono, 0.58 to 0.72rem, uppercase, letter-spacing 0.05 to 0.09em. Body 0.95rem, line-height 1.55, prose max 70 characters wide. Chips 3px radius; cards 6px radius with 1px rules; tables with mono uppercase headers on --surface-2 and horizontal scroll on small screens; respect prefers-reduced-motion.

=== FINAL CHECK BEFORE YOU PUBLISH ===
- Seller, seller type, offering, vertical and sub-vertical names, region keys, the week, the baseline and the mode resolved and shown on Method, with the names that returned data.
- The automatic counts use the same rules in every week; the review changed only what is kept; every dropped signal is counted by reason; re-types, rescues, merges and aliases are listed.
- Every top move's score equals its parts; ties follow the rule; no more than three top moves at one company, no more than half sensitive, at most two sensitive in the top five; sensitive moves carry the badge, have no play and open nothing; routine news is not a top move.
- Change lines follow the 25% rule, "too few to compare" under an average of 3, averages to one decimal; "about usual" is written plainly. Watch-topic hits are listed.
- Deal records are labelled as lagging, with their dates; leadership comes from news; missing priorities are said plainly.
- The client-safe edition has no seller name, so-what, means, plays, footing or scores.
- Every {{id| marker resolves; every number-stating sentence carries one; every M, K and A id resolves; the claim, id, sensitive and edition checks pass.
- No em or en dashes, no he, she, him, her, his or hers, no links, nothing invented.
````

### Chat version

```text
Act as my industry news editor. Use Draup for Sales for every fact. Don't use outside knowledge unless I ask, and label it if you do.

INPUTS (edit these)
- Vertical: [industry, e.g. Insurance, Life Sciences]
- What I sell: [one line, e.g. claims automation software — skip if you ran the start-here prompt]
- Country (optional): [in full, e.g. United Kingdom; blank uses my saved territory]
- Window (optional): [default last 7 days; up to 30 days]

STEPS
1. Use Draup's exact industry and country names. If the industry returns nothing, try its parent and name it.
2. Pull the most-covered industry news in the window: M&A, executive moves, partnerships, expansion, layoffs, funding, plus incidents or regulatory actions that bear on what I sell. Review at least 30 items.
3. Check each company really belongs to the industry; tags can leak to similar names or unrelated events.
4. Apply the noise rule; also drop board-nominee filings and minor marketing deals. The named company must be the actor, and if I gave a country, the event must happen there.
5. Keep regional-unit news (e.g. a country CEO change at a global insurer) but name the unit. Merge repeat coverage and count sources.
6. Rank parent companies by relevance to [What I sell], then size; keep the top 10. For the top 3 companies, attach one fitting stated priority with fiscal quarter.
7. For the best account to touch, pull the top 3 executives in the function closest to [What I sell].

OUTPUT
- Bottom line: 2 sentences — the answer and what it means for [What I sell].
- Recommended next step: who (name and full title), what to do and why now (one dated fact); if neither, say so and name the title to look for.
- Table (up to 10): Date | Company (unit) | What happened (with any number) | Why it matters for [What I sell] | Sources (count).
- "Accounts to touch": 3–5, each with reason, linked priority and likely owner.
- Detail: "Themes" (2–3 patterns citing the rows behind each); region, type and source and headline per row; "Dropped" count by reason; Gaps (to ask in discovery).

RULES
- Keep amounts in the reported currency; convert to USD in brackets only if I ask, using Draup's rate.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Date every fact. If Draup has no data, write "Not in Draup"; never fill gaps from memory. If a name returns nothing, retry once with Draup's spelling and say which worked.
- News noise: drop stock chatter, charity, sponsorships, awards, political commentary, passing mentions, look-alike names, sister companies, recruitment ads, supplier press releases, bank branches, registrar notices, single-store sales and re-dated old stories (use the event date). Outages, incidents, breaches and regulatory inquiries count for security, reliability, IT operations or compliance sellers; keep any item that bears directly on What I sell. Give source, headline and link (if any) per item.
- If sources conflict on a name, date or number, say so and repeat neither as fact; single-source figures are unverified.
- Quarter and year labels follow the company's fiscal calendar and can run ahead of the calendar year; say so when they do.
- Pull company lists and priorities 10 at a time; show the top results first and offer to continue.
- People (professional information only): check each full title against the function; flag subsidiary or branch staff and mark any C-level profile whose tenure or past employers don't fit the parent "verify" (kept out of copy).
- Phone-first: Bottom line and next step first; up front at most 2 tables (5 columns, 10 rows); the rest under "Detail". About 420 words including tables; then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Bottom line and next step first (a named person, a dated why-now). This week's [Vertical] digest for [Country]: the 10 most material moves with date, source count and why each matters for my team, plus 3–5 accounts to touch.
```

### Follow-ups

- Turn this digest into a 150-word LinkedIn post for our industry page, using only items with 2+ sources. Check your Draup licence before publishing Draup data externally.
- For each company on the accounts list, write a 2-sentence opener.
- Run the same digest for the last 30 days and show which themes are growing.
- Which of this week's companies run my competitors' products?

### Tips

- Industry tags can catch companies with similar names. The "Dropped" count shows how much the assistant filtered out.
- Run it every Monday with the same inputs so you can compare themes week to week.

## Signal-led emails for up to 10 accounts

- **id:** `signals-signal-to-email`
- **What you get:** For one account or up to 10 per pass: the most relevant recent signal (preferring your territory), the priority it supports, a fact check, and a short opener written in your persona's language that ends in one easy ask.
- **Use it when:** Use this when you have one to 10 named accounts and want each email anchored on that account's own recent event. Use “ABM cluster brief” instead for a longer campaign list, a fixed theme or a joint partner note.
- **Team and stage:** Sales › Prospecting; Marketing › Campaigns & events; Marketing › Account-based marketing
- **Format:** Chat answer (any AI)
- **Best for:** SDR / BDR, Account Executive, Marketing & ABM
- **Time:** 4–6 min
- **Inputs:** Accounts (e.g. contosomotors.com, wideworldimporters.com); What I sell (e.g. supply-chain planning software); Persona (e.g. VP Supply Chain); Territory (optional) (e.g. North America); Contact name (optional) (e.g. sponsor's name); Proof point (optional) (e.g. cut forecast error for Contoso Retail)

### Detailed prompt

```text
Act as my outbound copywriter and researcher. Use Draup for Sales for every fact. Don't use outside knowledge unless I ask, and label it if you do.

INPUTS (edit these)
- Accounts: [one website, or up to 10, e.g. contosomotors.com, wideworldimporters.com]
- What I sell: [one line, e.g. supply-chain planning software — skip if you ran the start-here prompt]
- Persona: [reader, e.g. VP Supply Chain]
- Territory (optional): [region I cover, e.g. North America]
- Contact name (optional): [e.g. sponsor's name]
- Proof point (optional): [e.g. cut forecast error for Contoso Retail]

STEPS
1. Find each account by website (parent company). If one doesn't resolve, retry once by name and show the match and score; ask if several match. Never drop an account silently. Up to 10 per pass: after each 5, show the table and continue unless I say stop.
2. Pull 60 days of news for all accounts in one feed pull: deals, expansion, executive moves, M&A, investment plans, and incidents that bear on what I sell. If one account fills over half the results, pull the quiet ones separately. The account must be the actor.
3. Per account, pick the signal most relevant to [What I sell] and the persona, preferring events in my territory (say if none).
4. Fact-check it and pick the persona's best-fit stated priority (source, fiscal quarter).
5. For one account, or a list's strongest row, pull the top 3 executives in the persona's function and name the best match.
6. Write in [Persona]'s language and goals.

OUTPUT
- Bottom line: 2 sentences — the answer and what it means for [What I sell].
- Recommended next step: who (name and full title), what to do and why now (one dated fact); if neither, say so and name the title to look for.
- "Check before sending": each message leaning on a single-source or conflicting fact or a "verify" profile, and what to check (or "none").
- One account: signal (date, source, fact check), priority, Subject (7 words max) and opener (70 words max): the signal, the priority as a question, one easy ask. Contact name and proof point only if given.
- Several accounts: Account | Signal (date; in territory?) | Fact check | Message (2 sentences, 45 words max, ending in the ask).
- Detail: source and headline per account; priority used; priority-only openers where no signal qualified; "Not found" accounts; Gaps (to ask in discovery).

RULES
- Quote only Confirmed numbers, exactly as the source states them. Keep fiscal quarters out of the copy.
- Pose the signal–priority link as a question; no flattery, "I noticed", hype or exclamation marks.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Date every fact. If Draup has no data, write "Not in Draup"; never fill gaps from memory. If a name returns nothing, retry once with Draup's spelling and say which worked.
- News noise: drop stock chatter, charity, sponsorships, awards, political commentary, passing mentions, look-alike names, sister companies, recruitment ads, supplier press releases, bank branches, registrar notices, single-store sales and re-dated old stories (use the event date). Outages, incidents, breaches and regulatory inquiries count for security, reliability, IT operations or compliance sellers; keep any item that bears directly on What I sell. Give source, headline and link (if any) per item.
- Fact check before copy: tag each fact Confirmed (company announcement, filing or 2+ sources), Single source or Conflicting; keep single-source numbers and disputed names or dates out of copy.
- Quarter and year labels follow the company's fiscal calendar and can run ahead of the calendar year; say so when they do.
- If an account sells technology or services, drop priorities, news and hiring about its own products before choosing an angle.
- People (professional information only): check each full title against the function; flag subsidiary or branch staff and mark any C-level profile whose tenure or past employers don't fit the parent "verify" (kept out of copy). Never show or use the demographic fields (gender, ethnicity, age), emails, phones or social links some profiles carry.
- Phone-first: Bottom line and next step first; up front at most 2 tables (5 columns, 10 rows); the rest under "Detail". About 450 words including tables; then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Bottom line and next step first. For each of [Accounts] (up to 10), pick the 60-day signal most relevant to [What I sell] and my [Territory], fact-check it, and write a 45-word [Persona] opener ending in one ask.
```

### Follow-ups

- Write a second-touch email for each account using a different priority.
- Rewrite the openers for a CIO instead of [Persona].
- Run the next 10 accounts in the same way.
- For the rows marked Single source, find a second source or swap in another signal.

### Tips

- Give the assistant a real proof point you're allowed to quote. A specific, permitted result often beats a generic value statement.
- Add your territory once in the start-here prompt; signals in your region rank first and the table says when an account has none.
- If most accounts come back with no qualifying signal, widen the window to 90 days in a follow-up.

## Are they hiring more than usual?

- **id:** `signals-hiring-spike`
- **What you get:** A plain-English verdict on whether job postings in the function you sell into are running above or below normal, which workloads drive it, whether it's seasonal, and who to call.
- **Use it when:** Timing outreach, or checking a hunch that an account is gearing up (or slowing down).
- **Team and stage:** Sales › Prospecting
- **Format:** Chat answer (any AI)
- **Best for:** SDR / BDR, Account Executive, Services, SI & Staffing Seller
- **Time:** 2–4 min
- **Inputs:** Company (e.g. wideworldimporters.com); What I sell (e.g. data and AI staff augmentation); Workload (optional) (e.g. Artificial Intelligence & Data Science)

### Detailed prompt

```text
Act as my hiring-signals analyst. Use Draup for Sales for every fact. Don't use outside knowledge unless I ask, and label it if you do.

INPUTS (edit these)
- Company: [website, e.g. wideworldimporters.com]
- What I sell: [one line, e.g. data and AI staff augmentation — skip if you ran the start-here prompt]
- Workload (optional): [a type of work, e.g. Artificial Intelligence & Data Science; blank uses the function closest to what I sell]

STEPS
1. Find [Company] by website and confirm the parent, not a subsidiary, brand or sister company. If it doesn't resolve, retry once by name; show the match and score. Use Draup's exact name.
2. Pull monthly job postings for the last 12 months, company-wide and for the function closest to [What I sell] (or [Workload]); full months only, and say which months you used.
3. Work out the monthly average and standard deviation, and the last 5 full months against the 5 before.
4. Verdict on the last 3 full months (editable defaults): Spiking = any month over 2 standard deviations above average; Above normal = their average over 1 above; Slowing = over 1 below; Normal = anything else.
5. Label a flagged month seasonal if it's an industry peak (e.g. retail holidays), or company-wide if many unrelated workloads rose together.
6. For each flagged month, list the top 5 workloads against their usual month.
7. For the next step, pull the top 3 executives in the function closest to [What I sell] and [Company]'s top 90-day news item where it is the actor.

OUTPUT
- Bottom line: 2 sentences — the answer and what it means for [What I sell].
- Recommended next step: who (name and full title), what to do and why now (one dated fact); if neither, say so and name the title to look for.
- Verdict: one plain-English line (e.g. "Above normal in IT, not seasonal") with the 5-vs-5 change in %, for the function and company-wide.
- Table (last 6 full months, function view): Month | Postings | Gap from average (standard deviations) | Flag.
- Table "What drove it" (top 5): Workload | Postings in flagged month | Usual month | Likely owner.
- Detail: the full 12-month series; the company-wide view; "Why this matters for [What I sell]" (2–3 bullets); Gaps (to ask in discovery).

RULES
- Standard deviations go in the table; the verdict uses plain words.
- State the exact window, e.g. "Dec 2025 – Oct 2026".
- A seasonal frontline spike is rarely a buying signal; say so when it's the driver.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Unless I say otherwise, narrow hiring, priority and workload pulls to the function closest to What I sell (e.g. IT) and say which; map any function I give to its main workloads and name them.
- Date every fact. If Draup has no data, write "Not in Draup"; never fill gaps from memory. If a name returns nothing, retry once with Draup's spelling and say which worked.
- Postings are openings, not hires. The monthly series has partial first and last months; compare the last 5 full months with the 5 before.
- If one company's posting count is in the millions or above its workforce, the company match failed. Say so and drop it.
- If [Company] sells technology or services, drop priorities, news and hiring about its own products before choosing an angle.
- People (professional information only): check each full title against the function; flag subsidiary or branch staff and mark any C-level profile whose tenure or past employers don't fit the parent "verify" (kept out of copy). Never show or use the demographic fields (gender, ethnicity, age), emails, phones or social links some profiles carry.
- Phone-first: Bottom line and next step first; up front at most 2 tables (5 columns, 10 rows); the rest under "Detail". About 380 words including tables; then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Bottom line and next step first (named owner, dated why-now). Is [Company] hiring more than usual in the function closest to [What I sell]? Last 5 full months vs the 5 before, flagged months, drivers, and whether it's seasonal.
```

### Follow-ups

- Show 3 recent postings from the flagged month in [Workload], with title, location and date.
- Which cities did the extra postings come from?
- Is this backed by a stated priority? Check their priorities in the same workloads.
- Write a 70-word email to the person in the next step about the capability being built, with no posting counts.

### Tips

- The function view is the one that matters: store or warehouse hiring can swamp a retailer's company-wide total.
- Slowing is a signal too: it can mean a freeze, a reorganisation or a shift to outsourcing worth asking about.

## Are they really investing in X?

- **id:** `signals-investing-in-x`
- **What you get:** A Yes / Early / No verdict on whether hiring, headcount and stated priorities back up a technology theme, with proof postings, three talking points and a named person to call.
- **Use it when:** Before you claim an account is "investing in GenAI" (or SAP, or cloud) in a pitch or email.
- **Team and stage:** Sales › Prospecting
- **Format:** Chat answer (any AI)
- **Best for:** Account Executive, Presales & Solutions, SDR / BDR
- **Time:** 2–4 min
- **Inputs:** Company (e.g. woodgrovebank.com); Technology (e.g. generative AI for software development); What I sell (e.g. AI developer-productivity platform)

### Detailed prompt

```text
Act as my investment-signals analyst. Use Draup for Sales for every fact. Don't use outside knowledge unless I ask, and label it if you do.

INPUTS (edit these)
- Company: [website, e.g. woodgrovebank.com]
- Technology: [theme in plain words, e.g. generative AI for software development]
- What I sell: [one line, e.g. AI developer-productivity platform — skip if you ran the start-here prompt]

STEPS
1. Find [Company] by website and confirm the parent, not a subsidiary, brand or sister company. If it doesn't resolve, retry once by name; show the match and score. Use Draup's exact name.
2. Pull the skills and workloads in the company's job postings over the last 12 months, trending up first, and pick those related to my theme using Draup's exact names. Broad labels ("Generative AI") may match nothing; specific ones ("AI-Assisted Development") usually do.
3. For each: 12-month postings and average per month in the last 5 full months against the 5 before. Flag one-off spikes (one month over half the total). Read declining skills' monthly numbers before trusting the label.
4. Pull 3 recent postings for the strongest skill: title, date, location, key responsibilities.
5. Pull the headcount trend for the matching job family (e.g. software developers): a year before the latest month against the latest month.
6. Pull stated priorities that mention the theme, with source and fiscal quarter.
7. For the next step, pull the top 3 executives in the function closest to [What I sell] and [Company]'s top 90-day news item where it is the actor.

OUTPUT
- Bottom line: 2 sentences — the answer and what it means for [What I sell]. Start with the verdict: Yes (rising hiring, growing headcount and a stated priority), Early (rising hiring only) or No.
- Recommended next step: who (name and full title), what to do and why now (one dated fact); if neither, say so and name the title to look for.
- Table (top 8): Skill | 12-month postings | Avg/month, prior 5 | Avg/month, last 5 | Note.
- "Talking points": 3, each with a number and its date.
- Detail: proof postings (Title | Date | Location | What the role does); headcount (job family, then and now, % change, months covered); stated priorities (name, source, quarter, likely owner); Gaps (to ask in discovery).

RULES
- "Rising" = the last 5 full months beat the 5 before by more than 20% (editable default).
- Salaries are often missing from postings; don't estimate them.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Date every fact. If Draup has no data, write "Not in Draup"; never fill gaps from memory. If a name returns nothing, retry once with Draup's spelling and say which worked.
- Postings are openings, not hires. The monthly series has partial first and last months; compare the last 5 full months with the 5 before.
- Quarter and year labels follow the company's fiscal calendar and can run ahead of the calendar year; say so when they do.
- Talent-flow data ends about 3 months ago; state the months covered.
- If one company's posting count is in the millions or above its workforce, the company match failed. Say so and drop it.
- If [Company] sells technology or services, drop priorities, news and hiring about its own products before choosing an angle.
- People (professional information only): check each full title against the function; flag subsidiary or branch staff and mark any C-level profile whose tenure or past employers don't fit the parent "verify" (kept out of copy). Never show or use the demographic fields (gender, ethnicity, age), emails, phones or social links some profiles carry.
- Phone-first: Bottom line and next step first; up front at most 2 tables (5 columns, 10 rows); the rest under "Detail". About 400 words including tables; then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Bottom line (Yes, Early or No) and next step first, with a named owner. Is [Company] really investing in [Technology]? Related job-ad skills, last 5 full months vs the 5 before, 3 proof postings, headcount trend and stated priorities.
```

### Follow-ups

- Which tools did they start hiring for from near zero this year?
- Who leads this area? Find executives tagged to the matching workload.
- Turn the talking points into a 3-sentence opener for the person in the next step.
- Compare the same theme at [a peer] so I can say whether they're ahead or behind.

### Tips

- Use Draup's own skill names. The assistant reads them off the trending list first, so broad labels don't come back empty.
- Early is often a good verdict for a seller: hiring is rising but the work isn't fully staffed yet.

## Which tools their job ads are building

- **id:** `signals-practice-shift`
- **What you get:** The software tools in the account's job ads, matched against its installed stack and sorted into New, Building, Core and Coasting, so you see where people and budget are moving before it hits the press, with a named person to call.
- **Use it when:** Validating a technology priority, or looking for an early, non-obvious why-now in engineering, data and AI.
- **Team and stage:** Sales › Prospecting
- **Format:** Chat answer (any AI)
- **Best for:** Account Executive, Presales & Solutions, SDR / BDR, Services, SI & Staffing Seller
- **Time:** 2–4 min
- **Inputs:** Company (e.g. proseware.com); What I sell (e.g. AI code-review and governance tooling); Business function (optional) (e.g. IT)

### Detailed prompt

```text
Act as my hiring and stack-signals analyst. Use Draup for Sales for every fact. Don't use outside knowledge unless I ask, and label it if you do.

INPUTS (edit these)
- Company: [website, e.g. proseware.com]
- What I sell: [one line, e.g. AI code-review and governance tooling — skip if you ran the start-here prompt]
- Business function (optional): [e.g. IT or ER&D (engineering and R&D); blank uses the function closest to what I sell]

STEPS
1. Find [Company] by website and confirm the parent, not a subsidiary, brand or sister company. If it doesn't resolve, retry once by name; show the match and score. Use Draup's exact name.
2. Pull the skills in the company's job postings over the last 12 months in the function: the top 50 plus those trending up. Keep named software tools only.
3. For each tool, compare average postings per month in the last 5 full months with the 5 before. Set aside one-off spikes (one month over half the total).
4. Pull the installed stack for the makers of the top 15 tools: usage strength, last seen, and whether first detected in the last 12 months. For very broad makers (Google, Microsoft, Amazon), also narrow by category. Say which tools you couldn't find.
5. Group each tool (editable defaults): New = 5 or fewer a month before, 20+ (or 5x) after; Building = rising in job ads but Low, absent or new in the stack; Core = in job ads and High or Medium in the stack; Coasting = High in the stack, under 5 postings in 12 months.
6. For the top 3 New or Building tools, pull 2 recent postings each: title, date, location.
7. For the next step, pull the top 3 executives in the function closest to [What I sell] and [Company]'s top 90-day news item where it is the actor.

OUTPUT
- Bottom line: 2 sentences — the answer and what it means for [What I sell].
- Recommended next step: who (name and full title), what to do and why now (one dated fact); if neither, say so and name the title to look for.
- Table (top 10, by recent volume): Tool | Avg/month, prior 5 | Avg/month, last 5 | In stack (strength) | Group.
- "What it signals": 3 bullets on the practice change, and the opening for [What I sell] with its likely owner.
- Detail: makers, first-detected flags and sample titles; rows 11–20; Gaps (to ask in discovery).

RULES
- Job-ad mentions measure hiring demand, not licences or spend; say so once.
- If nothing is New, say so and lead with Building.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Unless I say otherwise, narrow hiring, priority and workload pulls to the function closest to What I sell (e.g. IT) and say which; map any function I give to its main workloads and name them.
- Date every fact. If Draup has no data, write "Not in Draup"; never fill gaps from memory. If a name returns nothing, retry once with Draup's spelling and say which worked.
- Postings are openings, not hires. The monthly series has partial first and last months; compare the last 5 full months with the 5 before.
- If one company's posting count is in the millions or above its workforce, the company match failed. Say so and drop it.
- Trust last-seen date and usage strength. Ignore the confidence score and "Generic" rows. Say "fading", never "dropped".
- If [Company] sells technology or services, drop priorities, news and hiring about its own products before choosing an angle.
- People (professional information only): check each full title against the function; flag subsidiary or branch staff and mark any C-level profile whose tenure or past employers don't fit the parent "verify" (kept out of copy). Never show or use the demographic fields (gender, ethnicity, age), emails, phones or social links some profiles carry.
- Phone-first: Bottom line and next step first; up front at most 2 tables (5 columns, 10 rows); the rest under "Detail". About 400 words including tables; then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Bottom line and next step first (named owner, dated why-now). Which software tools appear in [Company]'s job ads this year, and how do they match its stack? Sort into New, Building, Core and Coasting.
```

### Follow-ups

- Show 3 full job descriptions for the top New tool so I can quote the responsibilities.
- Has anyone senior been hired into this area recently? Check executive moves in the matching workload.
- Write a 70-word email to the person in the next step that opens on this practice shift.
- Which of these tools are made by my competitors?

### Tips

- A tool that shows up in job ads before it shows up in the stack is often a project in its first months: a good time to engage.
- Big employers' company-wide results can be swamped by frontline hiring, so the prompt reads the function closest to what you sell unless you name another.

## Priorities with no hiring behind them

- **id:** `signals-priorities-vs-hiring`
- **What you get:** Which stated priorities in your function have hiring behind them and which don't: the gaps where the account may need to buy rather than build, with a named person to call.
- **Use it when:** Shaping a services or software pitch, or deciding which priority to lead with.
- **Team and stage:** Sales › Qualify & compete
- **Format:** Chat answer (any AI)
- **Best for:** Account Executive, Services, SI & Staffing Seller, Presales & Solutions
- **Time:** 2–4 min
- **Inputs:** Company (e.g. wideworldimporters.com); What I sell (e.g. intelligent automation and RPA services); Business function (optional) (e.g. Supply Chain)

### Detailed prompt

```text
Act as my account strategy analyst. Use Draup for Sales for every fact. Don't use outside knowledge unless I ask, and label it if you do.

INPUTS (edit these)
- Company: [website, e.g. wideworldimporters.com]
- What I sell: [one line, e.g. intelligent automation and RPA services — skip if you ran the start-here prompt]
- Business function (optional): [e.g. Supply Chain, IT; blank uses the function closest to what I sell]

STEPS
1. Find [Company] by website and confirm the parent, not a subsidiary, brand or sister company. If it doesn't resolve, retry once by name; show the match and score. Use Draup's exact name.
2. Pull the workloads in the stated priorities for the function, ranked by how many priorities involve each. Keep the top 15. If the function has none, say so and don't borrow from others.
3. Pull hiring by workload for the last 12 months, up to 5 pages: postings and trend. Set frontline workloads (store operations, food and beverage, warehousing) aside unless they relate to what I sell.
4. Match each priority workload to its hiring; where names differ, use the closest and say so.
5. Mark each (editable defaults): Backed = top 20 hiring workload or trending up; Partial = 50+ postings but not Backed; Thin = under 50; Silent = none; Not comparable = strategy or governance work that rarely appears in job ads.
6. For the 3 biggest gaps (most priorities, least hiring), pull the priority names with source and fiscal quarter.
7. For the next step, pull the top 3 executives in the function closest to [What I sell] and [Company]'s top 90-day news item where it is the actor.

OUTPUT
- Bottom line: 2 sentences — the answer and what it means for [What I sell].
- Recommended next step: who (name and full title), what to do and why now (one dated fact); if neither, say so and name the title to look for.
- "Build-or-buy gaps" (top 3): priority, source and quarter, hiring numbers, and why [What I sell] could fill it.
- Table (top 10): Workload | Priorities involving it | Postings (12 months) | Trend | Read.
- Detail: the remaining workloads; "Already backed" (2–3 workloads they're building in-house, with likely owners); Gaps (to ask in discovery).

RULES
- Little hiring doesn't prove they will buy; they may already outsource the work. Say so, and suggest checking their outsourcing for those workloads.
- State the hiring window.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Unless I say otherwise, narrow hiring, priority and workload pulls to the function closest to What I sell (e.g. IT) and say which; map any function I give to its main workloads and name them.
- Date every fact. If Draup has no data, write "Not in Draup"; never fill gaps from memory. If a name returns nothing, retry once with Draup's spelling and say which worked.
- Postings are openings, not hires. The monthly series has partial first and last months; compare the last 5 full months with the 5 before.
- Quarter and year labels follow the company's fiscal calendar and can run ahead of the calendar year; say so when they do.
- Pull company lists and priorities 10 at a time; show the top results first and offer to continue.
- If [Company] sells technology or services, drop priorities, news and hiring about its own products before choosing an angle.
- People (professional information only): check each full title against the function; flag subsidiary or branch staff and mark any C-level profile whose tenure or past employers don't fit the parent "verify" (kept out of copy). Never show or use the demographic fields (gender, ethnicity, age), emails, phones or social links some profiles carry.
- Phone-first: Bottom line and next step first; up front at most 2 tables (5 columns, 10 rows); the rest under "Detail". About 380 words including tables; then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Bottom line and next step first (named owner, dated why-now). Compare [Company]'s priority workloads in my function with 12 months of hiring; mark each Backed, Partial, Thin or Silent, and name the 3 biggest build-or-buy gaps for [What I sell].
```

### Follow-ups

- For the top gap, which service providers already work that workload at [Company]?
- Who owns the top gap? List executives tagged to that workload.
- Write a one-paragraph point of view on the top gap for the person in the next step.
- Run the same check for [another function].

### Tips

- Silent or Thin workloads with several priorities are worth testing as buy signals, after you check who already does the work for them.
- Backed workloads still matter. They show where the account has in-house teams you'd work alongside.

## Who in my market just [did X]?

- **id:** `signals-news-question-templates`
- **What you get:** A clean, dated list of the companies in your industry and country that just did one thing you choose (M&A, layoffs, leadership changes, expansion or new centres, funding, or partnerships), with source counts and a named person at the best account.
- **Use it when:** Building a themed list, prepping an industry call, or finding companies that just changed.
- **Team and stage:** Sales › Prospecting; Marketing › Campaigns & events
- **Format:** Chat answer (any AI)
- **Best for:** SDR / BDR, Marketing & ABM, Account Executive, Services, SI & Staffing Seller
- **Time:** 4–6 min
- **Inputs:** Event type (e.g. expansion or new centres); Vertical (e.g. Banking & Financial Services); Country (e.g. India); What I sell (e.g. cloud migration services); Window (optional) (e.g. 6 months (default 90 days)); Theme (optional) (e.g. cloud migration (partnerships only))

### Detailed prompt

```text
Act as my market-news researcher. Use Draup for Sales for every fact. Don't use outside knowledge unless I ask, and label it if you do.

INPUTS (edit these)
- Event type: [one of M&A; layoffs; leadership change; expansion or new centres; funding; partnership — e.g. expansion or new centres]
- Vertical: [industry, e.g. Banking & Financial Services]
- Country: [in full, e.g. India; blank uses my saved territory]
- What I sell: [one line, e.g. cloud migration services — skip if you ran the start-here prompt]
- Window (optional): [default 90 days; up to 12 months]
- Theme (optional): [for partnerships, e.g. cloud migration]

STEPS
1. Use Draup's exact industry and country names; say which you used.
2. Search Draup news first with "Which [Vertical] companies in [Country] [Event type] in the last [Window]?" (main source; up to 20 results, often without links). Then page the news feed for the same filters to add links and catch misses. Review at least 30 items in total.
3. Apply the noise rule. Keep only items where the named company is the actor, the event happened in [Country], and the company really is in [Vertical].
4. By type: M&A: Acquisition, Merger or Divestiture, and Announced or Completed. Layoffs: store and branch closures listed separately; headcount only if stated. Leadership: C-level and VP, at the new employer. Expansion: add Type (capability centre, tech centre, office); leave out factories, stores, branches and wealth centres. Funding: no donations or grants. Partnerships: no sponsorships or marketing tie-ins.
5. Merge repeat coverage (earliest date, source count) and merge subsidiaries into their parents.
6. For the most relevant company, pull the top 3 executives in the function closest to [What I sell].

OUTPUT
- Bottom line: 2 sentences — the answer and what it means for [What I sell].
- Recommended next step: who (name and full title), what to do and why now (one dated fact); if neither, say so and name the title to look for.
- Table (top 10, newest first): Date | Company | What happened (with any number) | Sources (count).
- "Pattern": 3 bullets, and why it matters for [What I sell]; name the 3 companies to approach first.
- Detail: rows 11–20; source and headline (link if available) and type for every row; "Excluded" count by reason; Gaps (to ask in discovery).

RULES
- Search results come back by relevance, not date; sort by date yourself.
- One event type per run.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Date every fact. If Draup has no data, write "Not in Draup"; never fill gaps from memory. If a name returns nothing, retry once with Draup's spelling and say which worked.
- News noise: drop stock chatter, charity, sponsorships, awards, political commentary, passing mentions, look-alike names, sister companies, recruitment ads, supplier press releases, bank branches, registrar notices, single-store sales and re-dated old stories (use the event date). Outages, incidents, breaches and regulatory inquiries count for security, reliability, IT operations or compliance sellers; keep any item that bears directly on What I sell. Give source, headline and link (if any) per item.
- If sources conflict on a name, date or number, say so and repeat neither as fact; single-source figures are unverified.
- Hiring, new-technology and news data cover the last 12 months; if my window is longer, say what was covered.
- People (professional information only): check each full title against the function; flag subsidiary or branch staff and mark any C-level profile whose tenure or past employers don't fit the parent "verify" (kept out of copy). Never show or use the demographic fields (gender, ethnicity, age), emails, phones or social links some profiles carry.
- Phone-first: Bottom line and next step first; up front at most 2 tables (5 columns, 10 rows); the rest under "Detail". About 420 words including tables; then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Bottom line and next step first (a named person, a dated why-now). Which [Vertical] companies in [Country] did [Event type] in the last [Window]? Top 10: date, company, what happened and how many sources report it.
```

### Follow-ups

- For the top 5 companies, pull a one-line profile: workforce, revenue and HQ.
- Run the same event type for [another country].
- Write a 2-sentence opener for each of the top 5, using only items with 2+ sources.
- Which of these companies already run my competitors' products?

### Tips

- The news search finds more but often without links; the feed adds links. The assistant uses both and gives source and headline either way.
- Phrase the theme the way a press release would ("core banking", "cloud migration").
- A single-source item is worth a look but not a quote; the Sources column shows which ones to double-check.

## Who just picked a vendor

- **id:** `signals-vendor-selection-news`
- **What you get:** A dated list of companies in your industry that just selected, deployed or replaced a vendor in your category: competitor wins to watch, peer proof, and the implementation partners involved, with a named person at the best account.
- **Use it when:** Weekly or monthly competitive watch, or before a campaign in a new industry.
- **Team and stage:** Sales › Prospecting; Marketing › Market research; Alliances › Partner discovery
- **Format:** Chat answer (any AI)
- **Best for:** Account Executive, Marketing & ABM, Partnerships & Alliances, Services, SI & Staffing Seller, Sales Leader & RevOps
- **Time:** 4–6 min
- **Inputs:** Technology (e.g. demand forecasting software); Vertical (e.g. Retail); Competitor (e.g. RELEX, Blue Yonder); What I sell (e.g. supply-chain planning software); My company (optional) (e.g. Northwind Data Services; Tailspin Partners); Window (optional) (e.g. 90 days (default)); Territory (optional) (e.g. United States of America)

### Detailed prompt

```text
Act as my competitive-intelligence analyst. Use Draup for Sales for every fact. Don't use outside knowledge unless I ask, and label it if you do.

INPUTS (edit these)
- Technology: [your category in plain words, e.g. demand forecasting software]
- Vertical: [industry, e.g. Retail, Insurance]
- Competitor: [one or more rival vendors, e.g. RELEX, Blue Yonder]
- What I sell: [one line, e.g. supply-chain planning software — skip if you ran the start-here prompt]
- My company (optional): [our firm and partners, e.g. Northwind Data Services; Tailspin Partners]
- Window (optional): [default 90 days; up to 12 months]
- Territory (optional): [buyer HQ country or region, e.g. United States of America; blank uses my saved territory]

STEPS
1. Turn my industry into Draup's exact name; say which you used.
2. Search Draup news for the window with 3 phrasings: "[Vertical] company selects or partners with a [Technology] vendor", "... deploys, goes live on or migrates to new [Technology]" and "... replaces its legacy [Technology] system", then one search per competitor. Add links from the news feed where you can. Review at least 30 items.
3. Keep only stories where a named buyer chose a named vendor: buyer, vendor, implementation partner, scope (sites, regions, modules), what it replaced, and stage (Selected, Implementing, Live, Expanded).
4. Drop vendor roundups, rankings, "editorial picks", product launches and single stores named as the buyer. Merge repeat coverage and count sources; a win reported only by the vendor's own release is single-source. Drop stories whose tagged buyer is a look-alike name (check the buyer's country in the text).
5. Look up the 10 most relevant buyers in one company-list lookup for HQ and workforce; merge subsidiaries into parents, rank buyers in [Territory] first, and mark the rest "not checked".
6. For the best buyer to approach, pull the top 3 executives in the function closest to [What I sell].

OUTPUT
- Bottom line: 2 sentences — the answer and what it means for [What I sell].
- Recommended next step: who (name and full title), what to do and why now (one dated fact); if neither, say so and name the title to look for.
- Table (top 10, newest first): Date | Buyer (HQ) | Vendor | Stage | Sources (count).
- "Competitor wins": with later phases still open.
- Detail: implementation partner, scope and what it replaced per row; "Peer proof" (rows where [My company] or a partner won, or "none found"); "Implementation partners seen" (Partner | Wins | Vendors); source and headline per row; Gaps (to ask in discovery).

RULES
- A selection isn't a go-live; always show the stage.
- Search results come back by relevance, not date; sort by date yourself.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Date every fact. If Draup has no data, write "Not in Draup"; never fill gaps from memory. If a name returns nothing, retry once with Draup's spelling and say which worked.
- News noise: drop stock chatter, charity, sponsorships, awards, political commentary, passing mentions, look-alike names, sister companies, recruitment ads, supplier press releases, bank branches, registrar notices, single-store sales and re-dated old stories (use the event date). Outages, incidents, breaches and regulatory inquiries count for security, reliability, IT operations or compliance sellers; keep any item that bears directly on What I sell. Give source, headline and link (if any) per item.
- If sources conflict on a name, date or number, say so and repeat neither as fact; single-source figures are unverified.
- Hiring, new-technology and news data cover the last 12 months; if my window is longer, say what was covered.
- Pull company lists and priorities 10 at a time; show the top results first and offer to continue.
- People (professional information only): check each full title against the function; flag subsidiary or branch staff and mark any C-level profile whose tenure or past employers don't fit the parent "verify" (kept out of copy). Never show or use the demographic fields (gender, ethnicity, age), emails, phones or social links some profiles carry.
- Phone-first: Bottom line and next step first; up front at most 2 tables (5 columns, 10 rows); the rest under "Detail". About 420 words including tables; then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Bottom line and next step first (a named person, a dated why-now). Which [Vertical] companies, my territory first, selected, deployed or replaced a [Technology] vendor in [Window]? Top 10 with buyer, vendor, stage and source count; flag [Competitor] wins.
```

### Follow-ups

- For each competitor win, which phases or regions are still open?
- Which implementation partner appears most often? Profile them as a co-sell target.
- Write a 3-sentence peer-proof email using our most recent win for 5 lookalike accounts.
- Check the stack at the top 3 competitor wins: is the product already showing as active?

### Tips

- Phrase your category the way a press release would ("demand forecasting", "replenishment", "core banking"). Search works on meaning, not exact words.
- Multi-year rollouts often start with one module. A competitor win today can still leave later modules open.

## What changed since [Date]

- **id:** `signals-change-log`
- **What you get:** A dated log of what changed at an account since a date you choose, ranked by impact on your deal, with competitor tools rated and a clear call: reopen, wait or watch for a lost deal; defend, expand or monitor for a customer.
- **Use it when:** Revisiting a closed-lost deal, prepping a renewal or QBR, or picking up an account from a colleague.
- **Team and stage:** Sales › Prospecting; AM & CS › Account health; AM & CS › QBR / EBR; AM & CS › Onboarding & handover
- **Format:** Chat answer (any AI)
- **Best for:** Account Executive, Account & Customer Success Manager, Sales Leader & RevOps
- **Time:** 4–6 min
- **Inputs:** Company (e.g. northwindtraders.com); Date (e.g. 2026-03-01); Relationship (e.g. current customer (or lost deal)); What I sell (e.g. supply-chain planning software); Business function (optional) (e.g. Supply Chain)

### Detailed prompt

```text
Act as my account-intelligence analyst. Use Draup for Sales for every fact. Don't use outside knowledge unless I ask, and label it if you do.

INPUTS (edit these)
- Company: [website, e.g. northwindtraders.com]
- Date: [e.g. 2026-03-01: when we lost the deal or held the last QBR]
- Relationship: [current customer or lost deal]
- What I sell: [one line, e.g. supply-chain planning software — skip if you ran the start-here prompt]
- Business function (optional): [e.g. Supply Chain, IT; blank uses the function closest to what I sell]

STEPS
1. Find [Company] by website and confirm the parent, not a subsidiary, brand or sister company. If it doesn't resolve, retry once by name; show the match and score. Use Draup's exact name.
2. Priorities: function priorities sourced after [Date], with fiscal quarter and workloads.
3. Leadership: hires, exits and promotions since [Date], one workload at a time, with full titles, rows checked and latest move date; then the top 3 executives in the function now.
4. Technology: products first detected since [Date] in the function, and any competitor product anywhere in the stack; rate each (see rules).
5. Hiring: average monthly postings in the function before vs after [Date], full months only.
6. News since [Date]: executive moves, M&A, partnerships, expansion, layoffs, investment plans, and incidents bearing on what I sell.
7. Financials: any new fiscal year's revenue growth; check for a divestment before calling a drop a cut.

OUTPUT
- Bottom line: 2 sentences, starting with the call (lost deal: reopen, wait or watch; current customer: defend, expand or monitor) and the top change.
- Recommended next step: who (name and full title), what to do and why now (one dated fact); if neither, say so and name the title to look for.
- Table "Change log" (highest impact first, up to 10 rows, then offer more): Date | Type | What changed | Impact | Likely owner.
- Detail: sources; competitor ratings; hiring before and after; Gaps (to ask in discovery).

RULES
- Technology, hiring and news cover 12 months; if [Date] is older, say so.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Unless I say otherwise, narrow hiring, priority and workload pulls to the function closest to What I sell (e.g. IT) and say which; map any function I give to its main workloads and name them.
- Date every fact. If Draup has no data, write "Not in Draup"; never fill gaps from memory. If a name returns nothing, retry once with Draup's spelling and say which worked.
- Leadership moves show about the 10 latest per type and lag about 3 months; keep rows where [Company] is the current employer (previous, for exits).
- News noise: drop stock chatter, charity, sponsorships, awards, political commentary, passing mentions, look-alike names, sister companies, recruitment ads, supplier press releases, bank branches, registrar notices, single-store sales and re-dated old stories (use the event date). Outages, incidents, breaches and regulatory inquiries count for security, reliability, IT operations or compliance sellers; keep any item that bears directly on What I sell. Give source, headline and link (if any) per item.
- If sources conflict on a name, date or number, say so and repeat neither as fact; single-source figures are unverified.
- Quarter and year labels follow the company's fiscal calendar and can run ahead of the calendar year; say so when they do.
- Rating: count a rival only at High or Medium usage (ignore Low or very-low-confidence detections; say so). High in my workloads is Red, Medium Amber, none Green; newly detected (first seen in 12 months) is a separate Amber signal.
- If [Company] sells technology or services, drop priorities, news and hiring about its own products before choosing an angle.
- People (professional information only): check each full title against the function; flag subsidiary or branch staff and mark any C-level profile whose tenure or past employers don't fit the parent "verify" (kept out of copy). Never show or use the demographic fields (gender, ethnicity, age), emails, phones or social links some profiles carry.
- Phone-first: Bottom line and next step first; up front at most 2 tables (5 columns, 10 rows); the rest under "Detail". About 450 words including tables; then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Bottom line first (customer: defend, expand or monitor; lost deal: reopen, wait or watch) and next step with a named person. Then up to 10 dated changes at [Company] since [Date] that matter for [What I sell].
```

### Follow-ups

- Draft a re-engagement email to the new leader in the function, tied to the top change.
- Has any competitor product been first detected since [Date]? Show usage strength and countries.
- Turn this into a 5-bullet update for my manager.
- Compare this with the risk check for the same account.

### Tips

- For a closed-lost revisit, use the date you lost. For renewals, use the date of the last QBR.
- A competitor tool rated Red in your workloads is the first thing to raise at a renewal; Amber means ask about it in discovery.
- Leadership data can lag about 3 months; the latest move date tells you how fresh it is.

## Monthly tracker for a market theme

- **id:** `signals-market-theme-tracker`
- **What you get:** A monthly report on one theme across an industry or a set of companies: what is new since last month, who did what and when, what it means for what you sell, and a carry-forward list so next month's run only shows what changed.
- **Use it when:** When you track one theme (for example automation initiatives) for a team update, a newsletter or your own outreach, and want the same report every month. Use “Weekly industry digest” instead when you want all news for an industry, and “Sales triggers” for all triggers on your own accounts.
- **Team and stage:** Marketing › Content & thought leadership; Sales › Territory planning; AM & CS › Account health
- **Format:** Chat answer (any AI)
- **Best for:** Account Executive, SDR / BDR, Sales Leader & RevOps, Marketing & ABM, Account & Customer Success Manager
- **Time:** 2–4 min
- **Inputs:** Theme (e.g. warehouse and store automation initiatives); Scope (e.g. Retail, or up to 10 websites such as northwindtraders.com, tailwindtraders.com); What I sell (e.g. robotics integration and warehouse software services); Since (optional) (e.g. the date of my last run (default: last 30 days)); Last report (optional) (e.g. paste last month's carry-forward list (default: none, this run is the baseline))

### Detailed prompt

```text
Act as my market-signals analyst running a monthly tracker. Use Draup for Sales for every fact.

INPUTS (edit these)
- Theme: [what to track, in plain words, e.g. warehouse and store automation initiatives]
- Scope: [one industry, e.g. Retail — or up to 10 company websites, e.g. northwindtraders.com, tailwindtraders.com]
- What I sell: [one line, e.g. robotics integration and warehouse software services — skip if you ran the start-here prompt]
- Since (optional): [date of my last run; default: last 30 days]
- Last report (optional): [paste last month's carry-forward list; default: none]

STEPS
1. Restate [Theme] as one plain search question that says what counts (deployments, pilots, investments, vendor selections) and what doesn't. Resolve the industry or each website to Draup's name. Show the question, scope and window.
2. Search the news for that question inside the window: one search narrowed to the industry, or to my companies (if one company fills over half the results, search the others separately). A search returns the 20 best matches, not the newest.
3. Keep only items where a company in scope is the one doing the thing. Apply the noise rule; also drop distributors and items with no concrete action. Count drops by reason.
4. Date each item by when it happened, not when it was captured. Anything that happened before the window but was written about again goes under "Earlier, re-covered". Merge repeat coverage and count sources.
5. Compare with [Last report]: mark each item New, Update or Repeat (drop it). With no last report, everything is New and this run is the baseline.
6. For each kept item write who did what, any number, one "so what" for [What I sell], and a tag: Act now (this week), Plan (next touch) or Watch.
7. For the top Act-now company, pull the top 3 executives in the function that owns the theme, and search its stated priorities once with a theme keyword.

OUTPUT
- Bottom line: 2 sentences — what moved on [Theme] this month and what it means for [What I sell].
- Recommended next step: who (name and full title), what to do and why now (one dated fact); if neither, say so and name the title to look for.
- "New this month" (Act now first, then newest; up to 10): Date | Company | What they did (with any number) | So what | Tag.
- "Updates on earlier items": Date | Company | What changed.
- "Earlier, re-covered": company, original date and one line each.
- "Pattern": up to 2 bullets, or "No pattern yet".
- "Quiet" (company scope only): companies with nothing on theme.
- "Carry forward": a plain list (Date | Company | Item) of everything kept, to paste into Last report next month.
- Detail: sources per item; whether the top company's priorities name the theme; drops by reason.
- Gaps: what Draup didn't have — worth asking in discovery.

RULES
- Every item needs an event date inside the window; drop anything you can't date.
- A count of news items is not a market size. Call something a pattern only with 3 or more companies behind it, and name them.
- Keep the search question's wording the same every month so runs compare.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Date every fact. If Draup has no data, write "Not in Draup"; never fill gaps from memory. If a name returns nothing, retry once with Draup's spelling and say which worked.
- News noise: drop stock chatter, charity, sponsorships, awards, political commentary, passing mentions, look-alike names, sister companies, recruitment ads, supplier press releases, bank branches, registrar notices, single-store sales and re-dated old stories (use the event date). Outages, incidents, breaches and regulatory inquiries count for security, reliability, IT operations or compliance sellers; keep any item that bears directly on What I sell. Give source, headline and link (if any) per item.
- People (professional information only): check each full title against the function; flag subsidiary or branch staff and mark any C-level profile whose tenure or past employers don't fit the parent "verify" (kept out of copy). End any list of people with one line: profiles found in the function, pages read, and how many were dropped and why. Never show or use the demographic fields (gender, ethnicity, age), emails, phones or social links some profiles carry.
- Phone-first: Bottom line and Recommended next step first; up front at most 2 tables (5 columns, 10 rows); the rest under "Detail". About 450 words including tables; then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Monthly Draup tracker for [Theme] across [Scope]: items new since [Since], dated by event date — who did what, any number, and what it means for what I sell. Drop suppliers, awards and re-covered older stories. End with a carry-forward list for next month.
```

### Follow-ups

- Run it again next month: here is the carry-forward list as Last report.
- Run "Signal-led emails for up to 10 accounts" on the Act-now companies.
- Narrow the theme to [sub-theme] and re-run the same window.
- Which of these companies are in my saved accounts?
- Write this up as a 150-word update for my team, with dates and sources.

### Tips

- Save the "Carry forward" block. Pasting it into Last report next month is what turns this from a search into a tracker.
- Keep the Theme wording stable from month to month, and say what counts ("deployments, pilots and vendor selections") so supplier marketing gets dropped.
- An industry scope finds companies you weren't watching; a company scope tells you which of your accounts were quiet. Run both if you need both.
- Older announcements get re-reported for weeks. The prompt dates each item by when it happened and lists re-coverage separately.
