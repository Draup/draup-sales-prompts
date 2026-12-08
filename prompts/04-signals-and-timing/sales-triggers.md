[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-team-and-stage) · [Playbooks](../../playbooks/README.md) · [Glossary](../../guides/glossary.md)

# Sales triggers

> **A digest of executive moves, deals, expansions, M&A, hiring shifts and risks across a watchlist, ranked Act now, This week or Watch.**

| Use it when | Team and stage | Format | Seller type | Time | Draup data |
|---|---|---|---|---|---|
| What just changed at my accounts that gives me a reason to act? Gives every rep a dated reason to reach out this week, with the urgent accounts at the top. | Sales › Prospecting, AM & CS › Account health | Interactive page + chat version | Everyone | 40–55 Draup calls | Company profile & financials, Signals & news, Hiring, talent & locations, Tech stack & install base, Outsourcing & workloads |

**What it produces:** an interactive sales-triggers page for 3 to 6 named accounts, written for a seller or account team. It answers one question: "What just happened at my accounts that gives me a reason to call this week, who do I call, and what do I say?" The page opens with a radar masthead, a thesis, six headline numbers and the three calls to make this week. A story rail and tabs then walk through what moved, what to act on now, where you stand, who moved, the hiring pulse, every trigger and a day-by-day plan. A Method & gaps tab sits at the end. Every trigger traces to a Draup record. Tiers, scores and plays are readings and are labelled as readings. Every Draup gap is shown on the tab it affects and in Method.

**Where it sits:** Sales uses it in prospecting to find the reason to call, and account management and customer success teams use it to watch account health between reviews. It is step 1 of prospecting: the [**Buying committee map**](../../prompts/02-buyers-and-stakeholders/buying-committee-map.md) then says who to reach and the [**Outreach email sequence**](../../prompts/05-outreach-and-messaging/outreach-email-sequence.md) turns both into emails. On accounts you already serve, read it with the [**Renewal risk radar**](../../prompts/11-account-planning/renewal-risk.md) and the [**Expansion whitespace map**](../../prompts/12-expansion-and-cross-sell/expansion-whitespace.md).

**Built for your kind of seller:** Claude works out whether you sell services or products and platforms, and weights the page to match.
- **Services sellers** (for example an IT services firm): the lead tab is "Sourcing & incumbents". It covers vendor changes, outsourcing and GCC moves, the top IT vendors at each account with your rank, and your engagements there.
- **Product sellers** (for example a security software vendor): the lead tab is "Install base & buying signals". It covers your products in use, rival products in the same categories, stack additions in the last 12 months and buying-intent research with scores.

**What you need:** Claude (Opus or Sonnet) with artifacts turned on, and the Draup for Sales connector added and signed in. Web search is not needed.

**How to use it:**
1. Copy the prompt below into a new Claude chat.
2. Fill in the INPUTS (edit these) block. Only SELLER and WATCHLIST are required. Leave any other line blank and Claude works it out from Draup. RUN DATE can be left blank: Claude uses today's date.
3. Send it. A four-account run makes about 40 to 55 Draup calls; busy accounts add up to three more pages of news each. Claude builds the page as an artifact you can share or download.
4. Rerun it every week or two with the same watchlist. Where your tool supports scheduled tasks, you can set it up as one.

**Optional inputs that change the page:**
- **Window** sets how many days back to look. Blank means 30 days. "This week" is always the last 7 days of the window.
- **Focus themes** names the 3 to 6 things you most want to sell (for example cloud security, SASE, SOC automation). Blank means Claude derives them from Draup: your top outsourced workloads if you sell services, or the categories of your products if you sell products.
- **Region** limits news, hiring and install base to one country or region. Blank means global.

**Works in:** Claude only for the full prompt: it builds an interactive page as a Claude artifact, so turn artifacts on. For ChatGPT or Microsoft 365 Copilot, use the chat version below. The quick version works in any AI. [Jump to the chat version](#chat-version-for-chatgpt-and-microsoft-365-copilot).

## 1. Fill in

Edit these lines in the prompt's INPUTS block. Lines marked (optional) can be left blank; Claude works them out from Draup.

| Input | What to enter |
|---|---|
| `SELLER (your company)` | Your company name or website |
| `WATCHLIST` | 3 to 6 account names or websites, one per line |
| `SELLER TYPE (optional)` | Services / Product / Hybrid. Blank = decided from Draup. |
| `WINDOW (optional)` | Days to look back, e.g. 14. Blank = 30 on the Claude page, 7 in the chat and quick versions. |
| `FOCUS THEMES (optional)` | 3 to 6 things you most want to sell. Blank = derived from Draup. |
| `REGION (optional)` | A country or region, e.g. India; Northern Europe. Blank = global. |
| `RUN DATE (optional)` | Blank = today's date |

## 2. Copy the prompt (Claude)

Copy it with the button in the box's top-right corner, fill in the INPUTS block, and paste into a new Claude chat with artifacts on and Draup for Sales connected.

```text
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
```

## Chat version for ChatGPT and Microsoft 365 Copilot

A structured answer in the chat instead of an interactive page. Replace the `[bracketed]` parts in its INPUTS block.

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

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Bottom line and next step first (named person, dated why-now). For [Accounts], list the real triggers in the look-back window, including leadership changes effective in it, each with a so-what for [What I sell]; give quiet accounts their nearest item outside it. Look-back window in days (default 7): [Window].
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer (page or chat version).

```text
Write a short email for each Act now item, with a fact check on each.
```

```text
For [Account], show leadership moves in [workload] in the last 30 days.
```

```text
Rerun with a longer window (30 days in chat, 90 on the Claude page): which triggers keep coming back?
```

```text
Turn the "Just outside the window" items into priority-led touches for the quiet accounts.
```

## Tips for better results

- Outages, incidents and regulatory inquiries are kept when they bear on what you sell (security, reliability, observability, IT operations, compliance). Put your offer in the start-here prompt so the filter knows.
- A trigger flagged Verify (or backed by only one source) is fine for prioritising but not for quoting. Confirm it before you put it in an email.
- Fewer than 3 real triggers is a useful answer: lead with a priority, not a news hook.

## Related prompts

- [Buying committee map](../../prompts/02-buyers-and-stakeholders/buying-committee-map.md): The buying committee by role, from economic buyer to user, with remit, tenure, recent moves and the angle for each person.
- [Outreach email sequence](../../prompts/05-outreach-and-messaging/outreach-email-sequence.md): Six emails in two threads over 14 days, to the person to start with and a second committee member, every fact traced in a fact ledger.
- [Signal-led emails for up to 10 accounts](../../prompts/04-signals-and-timing/signal-to-email.md): For one account or up to 10 per pass: the most relevant recent signal (preferring your territory), the priority it supports, a fact check, and a short opener written in your persona's language that ends in one easy ask.
- [Account dossier](../../prompts/01-account-research/account-dossier.md): An interactive dossier: thesis, headline numbers, ranked plays, install base or service footprint, partners and competition, people, priorities and financials.
- [Renewal risk radar](../../prompts/11-account-planning/renewal-risk.md): A risk rating for each client with its drivers, from sponsor exits and vendor consolidation to GCC insourcing, and a save play for each.

<details>
<summary>Under the hood: Draup tools this prompt typically uses</summary>

`accounts_hiring_timeline_v3`, `get_account_details_v3`, `get_account_id`, `get_account_intent_data_v3`, `get_account_key_solution_offerings_v3`, `get_account_priorities_v3`, `get_account_signals_v3`, `get_account_tech_stack_products_v3`, `get_deals_landing_data`, `get_deals_service_provider_v3`, `get_deals_workloads_v3`, `get_outsourcing_engagement_details_v3`, `get_tech_stack_trend_v3`, `recruitment_get_executives`

Status: **tested live**. Prompt id: `signals-sales-triggers`.

</details>

---

[Back to Signals and timing](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-team-and-stage) · [Playbooks](../../playbooks/README.md) · [Glossary](../../guides/glossary.md)
