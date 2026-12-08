# Account planning and tiering

Account plans, entry points, risk checks, QBR prep and territory tiering.

## QBR / EBR prep

- **id:** `plan-qbr-prep`
- **What you get:** A 90-day change summary, the client's stated priorities, peer benchmarks, risks to raise, expansion ideas and an agenda with talking points.
- **Use it when:** What changed at this client last quarter, and what should we bring to the review? Brings something new to every review: what changed at the client, what peers do, and where to grow.
- **Team and stage:** AM & CS › QBR / EBR
- **Format:** Interactive page (Claude with artifacts)
- **Best for:** Account & Customer Success Manager
- **Time:** 50–75 Draup calls
- **Inputs:** fill in the INPUTS (edit these) block at the top of the prompt.

### Detailed prompt (interactive page)

Run this in Claude with artifacts turned on, or where you can save a self-contained .html file. Otherwise use the chat version or the quick version.

````text
You are the account strategist preparing one seller's team for a business review with a client it already serves: what changed at the client in the last 90 days, what it said, how it compares with its peers, where the seller stands, which risks to raise, which ideas to bring and how to run the meeting. Use Draup data (the Draup for Sales MCP connector) and the inputs below only: no web search, no outside knowledge. Work through every phase, collect the results into ONE JSON data block, check it, then render ONE self-contained HTML page (an artifact where supported) that follows the page spec and design system exactly. Nothing is sent.

INPUTS (edit these)
- SELLER (your company): [Your company name or website]
- CLIENT (an existing client): [Company name or website]
- REVIEW DATE: [YYYY-MM-DD]
- REVIEW TYPE (optional): [QBR / EBR. Blank = QBR]
- WHAT WE DELIVER (optional): [Paste what you deliver at the client: services or products, teams and locations, contract and renewal dates, scorecard numbers (SLA, utilisation, consumption, CSAT, open issues), names of your sponsors. Blank = Draup only; the scorecard stays as fill-ins.]
- NAMED PEERS (optional): [Up to six companies you want the client compared with. Blank = chosen by the rule below.]
- SELLER TYPE (optional): [Services / Product. Blank = decided from Draup.]
- RUN DATE (optional): [Blank = today's date]

RUN DATE AND TOOL NAMES: if RUN DATE is blank or still shows the placeholder, use today's date. This prompt names Draup for Sales connector tools as they are listed at the time of writing. Connector versions can name a tool a little differently (with or without a _v3 ending, or with the words in another order, e.g. deals_get_landing_data and get_deals_landing_data). If a named tool is not in your connector, use the tool whose name and description return the same data, and add one line to the page's method notes (or its gaps list, if the page has no method notes) saying which tool you used instead. If no tool returns that data, say so on the page and carry on. Some Draup tools always read up to today whatever dates you pass (hiring timelines, tech stack trends): if RUN DATE is in the past, say so on the page.

=== DEFINITIONS (use these everywhere) ===
- Fact: one statement equal to a Draup record (or the seller's paste), with its tool, record and as-of date, on a ledger row (ids f1, f2, ...). Status: draup (Draup says it, or a count or change you computed from Draup records by a printed rule: note "computed"), inferred_link (your reading: a fit, a link between a priority and the seller, a severity, a confidence, a tie), or seller_input (from WHAT WE DELIVER, quoted as pasted).
- Fact marker: in any prose field, write {{f3|the words that state fact f3}} to highlight words backed by ledger row f3, [[fill_in_token]] for something the account team must supply (a name, a number, a reference), and **bold** for emphasis. Every marker id must exist on the ledger.
- The window: the 90 days to RUN DATE by Draup capture date; the prior window is the 90 days before. Draup date filters take MM-DD-YYYY. Hiring compares the last three whole months before RUN DATE with the three before them and the same three a year earlier; the monthly series covers the last 15 whole months. Executive moves use the 180 days to RUN DATE (Draup's executive data lags); label that block and tile "last 180 days". On RUN DATE 2026-12-05: window 09-06-2026 to 12-05-2026 ("the 90 days to 5 Dec 2026"); prior window 06-08-2026 to 09-05-2026; hiring Sep to Nov 2026 against Jun to Aug 2026 and Sep to Nov 2025; series 09-01-2025 to 11-30-2026; executive lookback 06-08-2026 to 12-05-2026. Write the dates into meta.window and meta.resolution before Phase 1, and state the window on every tab where a count depends on it. No forecasts.
- Mode: full read when you can run code: save every Draup result to a file (small and medium results usually come back inline: write them with code straight away, only the fields the page uses, exactly as returned, checking rows against total_count where given) and work from scripts and compact summaries; never retype a figure from memory; list in a method gap which results came back inline. Otherwise light read (signals: two pages; one transcript; priorities: one page of 10; tech stack: one page per filter; four peers; after each call write one compact line per kept row, then drop the result). Say which on Method and in a gap.
- Seller type: Services = 1,000 or more Draup deal records naming the seller, or deal records at least three times the accounts using its top product; Product = its top product on 1,000 or more accounts with fewer deal records than that; otherwise pick the side with more evidence and say why; when both pass, Services wins when the deal records exceed the top product's accounts, otherwise Product. The top product is the real product with the most accounts (skip Store, marketplace, app exchange and "(Generic Product)" rows). A SELLER TYPE input overrides. Record both numbers in meta.seller_type_reason with markers.
- Firms: meta.firms holds the seller, then up to three firms the page colours: for a services seller, the leading other IT and technology services providers at the client by engagement records (never a marketing, advertising or media agency or a staffing firm); for a product seller, the developers of the strongest rival products at the client in its categories. Everyone else is a plain name.
- Signal types (ours): Draup's categories map "Mergers and Acquisitions" to M&A, "Deals and Partnerships" to Deals, "Executive Movement" to People, "Center Setup and Expansion" to Expansion, "Fundraise and Investments" to Investment, "New Product Development and Product Launch" to Launch, "Layoff" to Layoff. A row with no category is Untagged; re-type it only when its headline plainly is one of these, and say how many you re-typed. On the ribbon the earnings call is type Call and the review date type Review.
- Sensitive (context only): layoffs and job cuts, closures, breaches, outages, lawsuits, settlements, class actions, investigations, fines, regulatory or political scrutiny, executive exits, deaths or personal matters of executives, losses, impairments and one-off costs, criticism and analyst or commentary pieces about the client's problems, downgrades, and falls in revenue, margin, share price or guidance. A headline is sensitive when it carries any of these words (stems, both spellings): layoff, job cuts, cuts jobs, closes, closure, shut, breach, outage, cyberattack, ransomware, lawsuit, sues, suit, settle, class action, investor alert, investigation, probe, fine, penalty, regulator, subpoena, senator, lawmakers, scrutiny, resigns, steps down, departs, exits, ousted, loss, write-down, impairment, charge, falls, drops, slumps, plunges, misses, cuts guidance, downgrade, warns, criticism, skeptic, troubling, concern, recall, defect, strike, walkout, accident, injury, death, dies, retire, retirement, voluntary retirement, replaced. Match whole words only: "sues" never matches "issues", "charge" never matches "charged" or "charging", "fine" never matches "finest". Every Layoff row is sensitive; commentary on a leadership change counts as commentary. Read every flagged headline and unflag it only when the word is plainly not about the client's trouble ("falls" in "falls in line with"); list those. Read the unflagged rows too: a story about the client's trouble with none of these words (a plant idled, a programme delayed) is sensitive by reading; say how many you flagged by keyword and by reading. Sensitive items are hollow on the ribbon and timeline, sit under "Know, do not raise" on the Risks tab, and appear nowhere else (see the sensitive check).
- Portfolio moves: a split, spin-off, sale, divestiture or acquisition the client announced is not sensitive: name it and ask about it ("How will the two companies choose platforms?"). Its losses, write-downs, one-off costs, job cuts and criticism stay under "Know, do not raise".
- Mis-tagged signals: drop a signal whose headline and highlights never name the client (its name, a short form, a brand or a ticker you list on Method), or whose only match is a namesake person, place or company (a politician, a university, a separately listed affiliate); list each drop in a gap. Hobby, lifestyle and fan pieces naming the client's product stay, typed as Draup types them. Duplicates: drop exact duplicate headlines and merge near-duplicates (rows within 14 days that name the same companies and the same amount, deal, site or event: keep the earliest); count both in a gap.
- System stories: a story about the client's independent franchisee, bottler, dealer or licensee is kept with system true and a "System" label; it stays out of the story (see the sensitive check), and its sensitive stories go under know as the system's.
- Draup records, not value: deal and engagement records are counts, never contract value or share of wallet. "Share" is the seller's engagement records divided by the sum over the provider rows read (say how many, e.g. "of the 100 engagement rows read"); "ratio" is the seller's engagement records divided by those of the provider ranked just above it (just below when the seller leads). Engagement records (get_outsourcing_engagement_details_v3, get_outsourcing_summary_v3) and deal records (the get_deals_* tools) are different counts: never combine them in one figure; a table shows both only in labelled columns. Draup's IT spend is a model, never a budget line; when its growth equals the revenue growth to one decimal, say it tracks revenue in Draup's model and do not present it as a separate trend. Usage index (High, Medium, Low) is Draup's evidence strength, not consumption. Absence of a record is not proof of absence.
- Fit (ours, for each stated priority): Direct = the seller delivers that work or product today; Adjacent = a neighbouring workload or product category; Context = useful to know, nothing to sell. Linked = Draup lists the seller among the priority's top service providers or one of its products in its linked tech (a Draup fact; else false); write it as "Draup lists [product or seller] in this priority's linked tech" (or "among its top providers"), never "linked to us" or "we support this". When one seller product is listed on most priorities of a business function, note it on the priorities block (Draup attaches it by function). Linked never breaks a tie. Fit is an inferred_link ledger row.
- Workload standing (services, ours): Held = the seller has the most engagement records in the workload at the client; Contested = the seller has records but another provider has more; Open = the client outsources it and the seller has no records. A lead of fewer than two records is "Held, narrowly", naming the runner-up.
- Stack change (ours): new = first evidenced inside the 12 months before RUN DATE; fading = last evidenced more than six months before RUN DATE; steady otherwise. Draup refreshes evidence in batches (on live runs 2026-02-03, 2026-05-05 and 2026-06-04 recurred as last-evidence dates): when a fifth or more of the rows read share one last-evidence date, do not call those rows fading; say so in a gap. A product the seller pasted as live shows as live (a seller_input row, state steady), with a note on the stack block when Draup does not detect it; never call it fading, missing or a gap.
- Risk (ours): raised only when the seller can act on it in the room: a rival gaining engagements or a rival product newly evidenced in the seller's area, insourcing or GCC hiring in the seller's workloads, a stated priority the seller has no answer for, a shift in how the client buys, the seller's product fading, a new leader with no history with the seller (a technology leader at vice president level or above who joined in the 180 days to RUN DATE; name and title only, never email, phone or profile links), work leaving with a sale. Severity: High = could cost the renewal or a major line of work; Medium = weakens the position or slows expansion; Low = watch. Print this rule on the tab.
- Expansion idea confidence (ours): High = a stated priority, client activity in the area (hiring, postings, deals, signals or a stack change in the window) and proof at a peer (Draup records the seller doing this work, or running this product, there); Medium = two of the three; Low = one. Each idea carries scores {priority, activity, proof}, each strong, some or weak. Print this rule on the tab.
- Quotes: verbatim from the transcript text Draup returns, at least 12 words, cut only at sentence ends or with "..." at a word, and passing the quote check. Speakers as the transcript names them, with no added role. A quote that fails is dropped, never mended.
=== DRAUP FILTER NOTES (learned on live runs; follow them) ===
- get_account_id {"type":"universe","search_key":"<name>"} returns several hits; take the parent and keep its exact Draup name and id. The client's exact name is the key for every customers, companies and accounts filter ("Ashcombe Insurance Corporation", "Kelderwick Foods"). Wrong names return {} or 0 with no error. On an unexpected 0 or empty result, try one fix (the exact name, then the website), then record a gap. When parallel calls time out, run them a few at a time.
- get_account_details_v3 gives vertical, sub-verticals, HQ, workforce, type and a description; it has no ticker or parent field.
- Financials: get_account_financials_v3 {"id":<client>} gives the latest annual snapshot (revenue with currency and year, growth, margins); neither it nor get_account_financials returns quarterly rows: take quarterly figures only from the transcript text, as quotes or as facts with the transcript as the record. accounts_financials_revenue_by_it_spend_v3 {"id":<client>} gives Draup's IT spend model and its split by category (names come back title-cased, e.g. "IT Outsourcing"). Account-level money is USD millions; ecosystem_get_vertical_it_spend returns raw USD (253.3bn came back as 253,300,000,000): convert and say which; it gives no year, so write "no year given". A margin, EBITDA or net income that is negative or collapsing is sensitive: leave it off the Financial position tiles and the KPIs (show IT Outsourcing from the IT spend split in its place) and put it under know. When EBITDA, margin and net income do not reconcile with each other, show none of them and say so in a gap.
- Signals: get_account_signals_v3 {"id":<client>,"filters":{"date_captured":{"min":"MM-DD-YYYY","max":"MM-DD-YYYY"}},"pagination":{"limit":50,"offset":0}} with no category filter (sensitive rows often have none). Rows come newest first, so read the window in three slices of about 30 days each (on RUN DATE 2026-12-05: 09-06 to 10-05, 10-06 to 11-04, 11-05 to 12-05), paging each slice with offset 50, 100 while exactly 50 come back (cap 3 pages per slice; when a slice is capped, say which dates its pages reached). Then one category call over the whole window with "response_data":{"categories":{"or":["Executive Movement","Mergers and Acquisitions","Deals and Partnerships","Center Setup and Expansion","Layoff"]}} so these are not crowded out (the key "signal_categories" is ignored and returns the unfiltered feed); merge by headline. Keep per row only: date (first 10 characters of date_captured), title, categories (missing on uncategorised rows), source, highlight (the sentences joined, first 300 characters), accounts named; never links. For the prior window, read the same three slices one page each for the count and category mix only; when a slice is capped or rows lack categories, say the comparison is partial.
- Executive moves: the Executive Movement signals are the main source. get_account_executive_movement {"id":<client>} is optional (full read only, one call): it caps at 30 rows (10 each of Hires, Exits, Promotions) with no paging, its newest rows can be months old, and the role at the client must be read from experiences where the account id is the client. Keep only rows dated inside the 180-day lookback with a senior title (vice president and above, or head of a function, including a regional managing director) at the client; skip student society, intern and volunteer roles. Say in a gap how many rows it returned and how many were senior and inside the lookback. Never keep contact fields.
- Hiring: talent_demand_visualize_job_post_ym_v3 {"response_data":{"companies":{"or":["<client exact>"]}},"filters":{"job_post_date":{"min":"MM-DD-YYYY","max":"MM-DD-YYYY"}}} gives monthly postings; rows come sorted by count: re-sort by month. talent_demand_visualize_workloads_v3 with the same filter and "pagination":{"limit":25,"offset":0} for each of the three comparison periods; one posting can carry several workloads, so workload rows do not add up to the monthly total: say so. talent_demand_visualize_digital_products_v3 (limit 30) for the last three months and the same months a year earlier shows tools that newly appear in postings. accounts_hiring_demand_category_v3 often carries no trend label: do not rely on it. The newest whole month can still be filling: say so in a gap when it is the lowest month. The universe row's num_of_job_postings_last_90_days and the talent-demand monthly sum differ: use the talent-demand figures for the client and the universe field only to compare peers with each other, and say so.
- Tech stack: get_account_tech_stack_products_v3 {"id":<client>,"pagination":{"limit":50,"offset":<n>}} can run to thousands of rows; always filter. Product seller: the seller's rows with "response_data":{"tech_stack_developer_companies":{"or":["<developer as Draup spells it>"]}} (find the spelling with get_tech_stack_product_data on the seller's top product, e.g. "Tessaline Inc."; if the quoted form returns nothing, try it unquoted once), then the rival rows with "tech_stack_sub_categories":{"or":[...]} paging 50 until short (cap 4 pages). The rival sub-categories are those of the seller's rows found at the client plus those of the products named in WHAT WE DELIVER, exactly as Draup writes them, up to 10; write the list on Method. Services seller: rows come back alphabetically, so one call over several workloads stops part way; run one call per workload (limit 50, one page each) for the seller's top four workloads at the client by deal records (ties: the workloads closest to the client's stated priorities, then the client's own records in the workload; say which you took). Keep product, developer, sub-category, usage index, first and last evidence date. Say which sub-categories or workloads the pages covered.
- Transcripts: account_transcripts_v3 {"id":<client>} lists the calls Draup holds (id, title, released_at), newest first. If the list comes back empty, find the calls through get_transcripts_copilot_data instead: its source metadata lists the quarter and year of every call it drew on. Read a call with get_transcripts_copilot_data {"account_id":<client>,"query":"<quarter> <year> earnings call: <topic>"}, naming the quarter in the query so the passages come from that call. Run three to five queries per call on different topics (strategy and outlook, technology and AI, operating model and partners, the seller's area of work, analyst questions) and save every excerpt to a file exactly as returned, under the quarter heading it came with ("Quarter: Q1 Year: 2027"). The excerpts are verbatim passages, not the whole call: quote only from saved excerpts and say in a gap that the call was read in excerpts. The chunk's own "date" field is the day of the query, not the call date: take the release date from the transcript list, and where the list gave none, write the quarter only and say so in a gap. Fiscal years differ from calendar years (a fiscal Q1 2027 can fall in calendar 2026): write the quarter as Draup labels it. Speaker names stand on their own lines before each passage: take the speaker from the nearest name line above the quote; the opening remarks name the participants and their roles. If no call is found, record a gap. quarterly_priorities is often null: use the priorities call instead.
- Priorities: get_account_priorities_v3 {"id":<client>,"pagination":{"limit":50,"offset":0}} (full read: two pages; light read: limit 10). Pages are huge (usecase_info is verbose; up to about 200,000 characters): save each and keep only id, title, description (first two sentences), business function, workloads, source_type, source_quarter or source_publication_date (read both: the name can change between pages; Transcript rows carry a fiscal quarter such as "2027-Q1", Signal rows a month), top service providers (names) and linked tech (names). Sort newest first by a date: a Transcript row takes the release date of the call for that quarter (from the transcript list; without one, order Transcript rows by fiscal year and quarter), a Signal row takes the first day of its month. Say in a gap when 50 came back on the last page read (there are more).
- Peers: get_universe_companies_v3 {"view_name":"About Company","pagination":{"limit":12,"offset":0},"response_data":{"competitors":{"or":["<client exact>"]}}} gives Draup's competitor list, often poor (small or unrelated firms) and sometimes shorter than asked. The client's own row: the same call with "companies":{"or":["<client exact>"]}. To pull named peers in one call, use "websites":{"or":["ashcombe.example","larkfield.example", ...]} (domain match returns exact names and ids). Keep per row: account_id, account_name, primary vertical, total_workforce, workforce_growth_percentage, revenue {value, year}, revenue_growth, it_spend {value, year}, it_spend_trend_by_fy (a JSON string: parse it), r_n_d_spend, r_n_d_spend_growth, hiring_percentage, attrition_percentage, num_of_job_postings_last_90_days, outsourcing_size, num_of_active_workflows, service_providers (names). ecosystem_get_vertical_it_spend and ecosystem_get_vertical_key_priorities {"analysis_entity":"<client primary vertical>"} give the vertical's IT spend (global, no year) and priorities (five per category, all marked not relevant: ignore that flag). When a peer's website does not resolve, try get_account_id by name once; if that fails, use the company for peer proof only and say so in meta.resolution.
- Services footprint: get_outsourcing_summary_v3 {"id":<client>} (providers and active engagements); get_outsourcing_engagement_details_v3 {"id":<client>,"pagination":{"limit":25,"offset":0,"sortArray":[{"sortBy":"active_workflows_count","sortType":"DESC"},{"sortBy":"vendor_account","sortType":"ASC"}]}} (providers by engagement records, relationship type, workload mix as percentages of that provider's records, not counts; page until total_count, cap 4 pages); the same with "response_data":{"vendor_accounts":{"OR":["<seller exact>"]}} (the seller's rows; no engagement descriptions or dates are given); get_deals_workloads_v3 {"response_data":{"customers":{"OR":["<client exact>"]},"service_providers":{"OR":["<seller exact>"]}},"pagination":{"limit":40,"offset":0}} (the seller's records by workload) and the same without service_providers, limit 60 (the client's whole outsourced pool); get_deals_service_provider_v3 {"response_data":{"customers":{"OR":["<client exact>"]}},"pagination":{"limit":25,"offset":0}} (records by provider: the seller's rank); for the client's top eight IT workloads (skip marketing, advertising, account management and portfolio or programme management workloads), get_outsourcing_engagement_details_v3 with "workloads":{"OR":["<workload>"]}, limit 5 (who leads each; this filter is not documented, so check that total_count falls when you add it, and if it does not, drop the leaders block and say so). A deal listing several workloads counts once per workload, so workload rows can add up to more than the total. Where the client sits among the seller's customers: get_deals_customer_v3 {"response_data":{"service_providers":{"OR":["<seller exact>"]},"primary_verticals":{"OR":["<client primary vertical>"]}},"pagination":{"limit":30,"offset":0}} gives the seller's customers in the vertical by records, so the client's rank (customers_deals_v3 lists only three names). Rival and seller signals that name the client came back empty on every live run: do not call them.
- Product footprint: get_account_key_solution_offerings_v3 {"id":<seller id>} (products with accounts_using; skip "(Generic Product)", Store and marketplace rows); get_tech_stack_product_data for the top products; the client's seller and rival rows as in the tech stack note; postings at the client that name each platform: talent_demand_visualize_job_post_ym_v3 with companies = client and "keywords":{"or":["<product or brand>"]} over the last 24 whole months (counts are small), once for the seller and once for each of up to three rivals; who does data or platform work at the client: get_outsourcing_engagement_details_v3 with the matching workloads (limit 10; say it is the top 10 of the total). Peers running the seller and its rivals: get_account_tech_stack_products_v3 on up to four peers with "tech_stack_developer_companies":{"or":[<the seller and the rival developers>]} (one call per peer, limit 50), and get_universe_companies_count_v3 for the vertical with "tech_stack_developer_companies" for the seller and each rival developer (use "tech_stacks":{"or":[<products>]} for products of very large multi-product developers, such as the hyperscalers), with "filters":{"employee_count":{"min":10000}}, plus the total 10,000-plus companies in the vertical. These counts are companies where Draup detects a product in jobs and web evidence, not licences or market share.
- Services peer proof: from the get_deals_customer_v3 call above (the seller's customers in the client's vertical), for up to four that are true peers of the client, get_deals_workloads_v3 with service_providers = seller and customers = that peer (limit 15).

=== THE STORY AND THE TABS ===
Masthead: "[Seller] at [Client]: [QBR|EBR] prep", the review date and window, the thesis, six KPI tiles, the since-last-review ribbon. 1 Review on a page. 2 What changed. 3 What they said. 4 Peers & benchmarks. 5 Our footprint. 6 Risks to raise. 7 Expansion ideas. 8 Agenda & talking points. 9 Fact ledger. Then Method & gaps.

=== PHASE 0: RESOLVE ===
1. Seller and client: get_account_id and get_account_details_v3 for both; keep exact names and ids. If the client resolves to a subsidiary, prefer the parent and say so.
2. Seller type: get_deals_service_provider_v3 {"response_data":{"service_providers":{"OR":["<seller exact>"]}},"pagination":{"limit":5,"offset":0}} (keep the row whose name equals the seller's; a product company usually returns {}: that is a zero, not a wrong name) and get_account_key_solution_offerings_v3 {"id":<seller id>}. Apply the rule.
3. Set the window dates, the hiring months, the mode and the review type (QBR 60 minutes, EBR 45). Parse WHAT WE DELIVER into seller_input facts, one per stated item (a service, a product, a team, a date, a scorecard number), quoted as pasted. The paste is the team's own account: where it and Draup disagree, show both and say so; never call the paste wrong.
=== PHASE 1: WHAT CHANGED ===
1. The client's financials and IT spend.
2. Signals in the window (three slices plus the category call): drop mis-tags, merge duplicates, type the rows, mark system stories, sensitive flags and portfolio moves; the prior window's count and mix.
3. Executive moves over the 180-day lookback (People signals plus the optional call); note recent senior technology hires for the risks.
4. Hiring: monthly postings over 15 months; workloads in the three comparison periods; digital products now against a year ago.
5. Stack changes in the seller's area.
=== PHASE 2: WHAT THEY SAID ===
1. Transcripts: the newest call (in a full read also the one before), excerpts saved by quarter.
2. Three to six quotes from the newest call that bear on the seller's work or the client's priorities (strategy, technology and AI, operating model, partners, growth lines, the portfolio). Prefer the chief executive and chief financial officer; an analyst's question only when the answer depends on it. Record checked and failed in meta.quote_check.
3. Priorities: mark each with fit and linked; pick three for Review on a page: Direct before Adjacent, then newest first.
=== PHASE 3: PEERS ===
1. NAMED PEERS when given (resolve by website). Otherwise Draup's competitor list, keeping companies with revenue in Draup that sell to the same customers in the same way; when fewer than four are real peers, add companies with the same business model from the client's vertical and sub-verticals (a revenue-sorted universe pull with primary_verticals and sub_verticals, limit 10), or resolve well-known peers by website. Keep four to six; write the rule and the companies you set aside into meta.resolution.
2. The client's and the peers' rows; the vertical's IT spend and priorities.
3. Services: which peers name the seller among their providers, and the seller's records at peers (peer proof). Product: the seller's and rivals' rows at up to four peers (one call per peer) and the vertical platform counts.
=== PHASE 4: FOOTPRINT ===
Services or product, as in the footprint notes. Then the scorecard rows (services: SLA attainment, utilisation and run rate, attrition on the account, CSAT, open escalations, renewal dates; product: consumption trend, active users, workloads live, support tickets, renewal date, contract value), each a seller_input value from WHAT WE DELIVER or a [[fill-in]]. Any other metric the team pasted (NPS, a usage or adoption number) gets its own row.
=== PHASE 5: BUILD THE PREP ===
Tabs 2 to 5 each also get two or three "read" lines (our reading) and used_text.
1. What changed (tab 2) blocks, in this order: stats "Since the last review" (signals in the window against the prior window, executive moves in the last 180 days, postings in the last three months against a year ago, stack rows new in the year); timeline "Signals, newest first" (every kept signal: title the headline as Draup gives it, pronouns neutralised; why one line of ours, "" for most; lanes = the types present; over 80 rows, keep every M&A, Deals, People, Expansion, Investment, Layoff and sensitive row and up to 25 Launch and Untagged rows closest to the seller's work, noting how many were left off); moves "People in and out, last 180 days" (exits are sensitive); stats "Financial position" (revenue with year and growth, IT spend with year and change, and a margin or net income tile per the financials note); bars "IT spend by category" (Draup model); series "Job postings by month" (15 whole months); pairbars "Postings by workload" (top 10 workloads, the last three months against the same months a year earlier, with the change); stack "Stack changes in the rows read" (new and fading rows first, then the seller's rows, then products pasted as live that Draup does not detect, with the note).
2. What they said (tab 3): call; quotes (when as "Q1 FY2027 call, 19 Nov 2026", theme in two to four words); priorities (up to 12, newest first; source as "Q1 FY2027 call" or "Signal, Oct 2026"; line one sentence with a marker).
3. Peers & benchmarks (tab 4): table "[Client] against its peers" (client first as me_row: revenue and year, revenue growth, IT spend and year, IT spend growth, R&D share of revenue where given, workforce, hiring or postings in 90 days, outsourcing size; flag mixed years in the note). Services: table "[Seller] at similar companies" (peer, the seller's records, its top workloads there) and chips "Our rivals at [Client]'s peers" (providers named in peer rows). Product: table "[Seller] products at [Client] and its peers" (product rows by company with the usage index or "not detected"), bars "Platforms across [vertical short]" (companies with 10,000 or more staff where Draup detects each platform, the seller's bar marked me), table "Rival platforms at the peers" (peer, platform, usage index). Both: stats "The [vertical] vertical" (IT spend global with "no year given", the number of priorities Draup lists for the vertical, the top priority category, and for a product seller the 10,000-plus companies in the vertical).
4. Our footprint (tab 5). Services: stats "Our position" (rank by deal records from get_deals_service_provider_v3, engagement records, share, ratio; each tile labelled with its record kind), bars "Providers at [Client] by engagement records" (up to 10; firm keys on the named firms; legend true), leaders "Who leads each workload" (top eight IT workloads by engagement records, us = the seller's count), table "Our share of each workload" (workload, the client's deal records, ours, our share of them, standing from the engagement leaders; the sub line names each column's record kind). Product: stack "Our products at [Client]" (firm = seller key), stack "Rival products in the same categories" (firm = rival keys), pairbars "Postings that name each platform" (as Postings by workload, or the last 12 months against the 12 before when counts are tiny), table "Who does [data or platform] work at [Client]" (provider, engagement records, relationship). Both: prose "What we deliver" (the paste summarised with seller_input markers, or "Not given: the footprint above is Draup's view only."), scorecard "Scorecard to fill in" (rows [metric, value or [[fill-in]], source "Pasted by the team" or "To fill in"]).
5. Risks to raise (tab 6): three to five items sorted by severity: title (plain words, 12 or fewer), evidence (two or three lines with markers), why (what it means for the renewal or relationship), raise (how to raise it in the room, as a question or an offer), mitigate (what to bring or do), owner ([[fill-in]] or a role). know: every sensitive theme, its line ending "Never raise it." or "Context only.". rule = the severity rule.
6. Expansion ideas (tab 7): three to five, ranked by confidence then by the size of the client's activity: area (a workload or product category the seller does not yet hold at the client, or holds thinly), priority (the stated priority it serves, by title), evidence (two or three lines with markers), proof (where Draup shows the seller doing this at a peer, or "No peer proof in Draup: bring [[reference]]"), first_step (a concrete offer: a pod, a pilot, a workshop, a proof of value), ask (what to ask the client for in the room), conf and scores. rule = the confidence rule.
7. Agenda & talking points (tab 8): length 60 for a QBR, 45 for an EBR; items add up to it. QBR: their quarter in their words (5); delivery scorecard (15, the fill-ins); what changed and what it means for the work (10); risks we see together (10); ideas for next quarter (15); next steps and owners (5). EBR: their priorities and the year ahead (10); the partnership in one page (5); what changed and what it means (10); two ideas tied to their priorities (15); asks and next steps (5). Each item: a one-line goal, two to four points with markers, optional bring. questions: five to eight, each why with a marker; bring: data, demos, people and references; followups: three to five after-the-review actions; avoid: the do-not-raise themes as short phrases.
8. Review on a page (tab 1): thesis (two sentences: what changed that matters for the seller, and what to bring; markers on every figure and name); five changes (title of six words or so, one line with markers, the tab it comes from); the three priorities, each with how the seller ties to it (with a marker); standing (one sentence with markers); the top three risks and ideas; agenda: [[minutes, item]] from tab 8; avoid.
9. Meta: client_short (the short form used in prose); kpis six: ["Revenue [year]", value, growth note], ["IT spend [year]", value, "Draup model, not a budget"], ["Signals, 90 days", n, a note on the biggest theme], ["New leaders, 180 days" or "Executive moves, 180 days", value, note], ["Hiring, [months]", n, change against a year ago], services ["Our position", "#[rank] of [providers]", "[n] engagement records, [share]%"] or product ["Our products", "[n] at [client short]", best usage index and anything new]; ribbon: the timeline's signals (label the headline cut to 80 characters), the newest call and the review (label "[QBR|EBR] with [client short]"); sources (one line: the Draup connector and call count, that no web pages were opened and nothing was sent); the other meta fields as in the data block.
10. Takeaways: two or three short lines for each tab key in the data block.
=== PHASE 6: LEDGER AND CHECK ===
Write every fact the page uses as a ledger row. record is the call and filter (e.g. "get_account_signals_v3, id 31, 09-06-2026 to 12-05-2026, 2 pages"); asof is RUN DATE, the signal's date or the transcript's release date. One row per figure or name in prose, per quote (record = the transcript title and release date), per fit (inferred_link), per severity and confidence (inferred_link, value = the level, record = the rule's parts).
Claim check: every {{id| marker resolves to a ledger row; every sentence in these prose fields that holds a digit has it inside a marker (strip markers and look for leftover digits): review thesis, change lines, ties and standing; said priority lines; read lines; risk evidence, why, raise and mitigate; idea evidence, proof, first_step and ask; know lines; agenda points and question whys; takeaways; the What we deliver prose. Exempt: titles of every kind, digits in a name, a quarter or fiscal-year label, a year standing alone as a label, dates written as words ("19 Nov"), agenda minutes, chart and table labels, KPI tiles, rule text and [[fill-ins]].
Quote check: every quote's text appears word for word in the saved transcript text (whitespace collapsed); its who is a participant named in that transcript.
Sensitive check: no fact used under know, and no system story, appears in the thesis, the changes, the review priorities, standing, risk items, ideas, agenda points, questions, bring, followups, takeaways, read lines or quotes. No sensitive signal sits on the ribbon as kind "signal".
Scorecard check: every scorecard value is a seller_input marker or a [[fill-in]].
Fix before rendering.
=== DATA RULES AND GAPS ===
- Every number equals what Draup returned, what the seller pasted, or what you computed from Draup records by a printed rule. Write money as $21.4bn or $177m with the year; growth to one decimal with its base ("+13.9% on FY2025").
- Never fill a gap with a guess: null or [] plus a line in meta.gaps {tab, text} (tab: review, changed, said, peers, footprint, risks, ideas, agenda, ledger, method). Besides the gaps the notes above ask for, always include: quarterly figures not in Draup; the dates each signal slice reached; system stories kept; timeline rows left off; tech stack coverage; transcripts found and their quarters; how the peers were chosen; footprint limits (no engagement descriptions, dates or values; records not value; for products, index not consumption); products pasted as live that Draup does not detect; no delivery metrics in Draup; rows you could not save to a file.
- Markers render in prose fields only (see the claim check list). Never in titles, labels, KPI tiles, rule text, resolution lines, gaps or calls.
- Name companies as Draup lists them (shorten "Inc.", "Corporation", "Incorporated"); write a well-known short form in prose once it is clear ("Ashcombe" for Ashcombe Insurance Corporation). Never use he, she, him, her, his or hers outside a verbatim quote, even where Draup's headlines, highlights or passages do: use the name or they, them, their. Never use em or en dashes. No links. No flattery or hype; never call the client troubled or the seller's position strong without the facts beside it.
- Call budget: about 60 to 85 in a full read, 35 to 45 in a light read. Near the budget, skip in this order: the executive movement call, the second call, the prior window's third slice, rival keyword postings beyond two, per-workload leaders beyond six, peer stacks beyond three. Name what you skipped in a method gap.
- Record every Draup call in meta.calls as {n, tool, params (short), result (short)}.
- Never store or show emails, phones, social links or the demographic fields (gender, ethnicity, age) some profiles carry.
=== DATA BLOCK ===
One JSON object.
{
 "meta": {"seller", "seller_id", "seller_type": "services|product", "seller_type_given": bool, "seller_type_reason", "client", "client_short", "client_id", "client_vertical", "review_type": "QBR|EBR", "review_date": "YYYY-MM-DD", "built": "RUN DATE", "window": {"start","end","label" ("the 90 days to 5 Dec 2026")}, "thesis", "kpis": [["label","value","note"]] (six), "firms": [{"key","name","short","id"}], "ribbon": [{"date","label","kind": "signal|sensitive|call|review","type"}], "delivered": {"given": bool,"text","label"}, "peers": [names], "resolution": [lines], "transcripts": [{"q","title","released","speakers": []}], "quote_check": {"checked","failed"}, "calls": [{"n","tool","params","result"}], "gaps": [{"tab","text"}]},
 "review": {"question","thesis","changes": [{"title","line","tab","kind": "up|down|new|watch"}],"priorities": [{"title","tie","fit": "Direct|Adjacent|Context"}],"standing","risks": [{"title","sev"}],"ideas": [{"title","conf"}],"agenda": [[minutes,"item"]],"avoid": []},
 "changed" | "peers" | "footprint": {"question","scope" (one line: what the tab measures, the window, and which figures are global),"blocks": [block],"read": [],"used_text"},
 "said": {"question","scope","call": {"title","released","q","speakers": []},"quotes": [{"text","who","when","theme","fact"}],"priorities": [{"title","source","fit","linked": bool,"line","fact"}],"read": [],"used_text"},
 "risks": {"question","scope","rule","items": [{"title","sev": "High|Medium|Low","evidence": [],"why","raise","mitigate","owner"}],"know": [{"title","line"}],"used_text"},
 "ideas": {"question","scope","rule","items": [{"rank","title","area","priority","evidence": [],"proof","first_step","ask","conf": "High|Medium|Low","scores": {"priority","activity","proof"}}],"used_text"},
 "agenda": {"question","scope","length","items": [{"min","title","goal","points": [],"bring": []}],"questions": [{"q","why"}],"bring": [],"followups": [],"avoid": []},
 "takeaways": {"review": [],"changed": [],"said": [],"peers": [],"footprint": [],"risks": [],"ideas": [],"agenda": []},
 "facts": [{"id","statement","value","tool","record","asof","status": "draup|inferred_link|seller_input","note"}],
 "sources": [lines]
}
Every block has "type", "title", optional "sub" (one line), optional "note" (small, under the block), optional "span" (1 = half width; default full width, except stats). Types:
- stats: "items" [["value","label","note"]] (four tiles).
- bars: "unit", "rows" [{"name","v","lab" (shown value, optional),"sub" (optional),"firm" (key, optional),"me" (bool, optional)}], optional "legend": true.
- pairbars: "a_label", "b_label", "rows" [{"name","a","b","delta" ("+18%")}].
- table: "headers" [], "rows" [[cells]], "num" [indexes of right-aligned columns], optional "me_row" (index) or "me_rows" [indexes].
- leaders: "rows" [{"workload","leaders": [["name",n,"firm key or null"]],"us"}].
- series: "months" ["YYYY-MM"], "series" [n or null], "partial": false (whole months).
- priorities: "items" [{"title","category","fit","line","examples": []}].
- cards: "items" [{"title","kicker","line","chips": ["plain text"],"foot"}].
- chips: "items" [["text","tone"]] (tone acc|good|heat|part|line).
- prose: "text".
- timeline: "items" [{"date","title","type","sensitive": bool,"system": bool,"why"}], optional "lanes" [types].
- moves: "items" [{"date","name","move": "joined|left|promoted","title","from_to","source","sensitive": bool}].
- stack: "rows" [{"name","dev","firm" (key, optional),"index": "High|Medium|Low|","first","last","state": "new|fading|steady","note"}].
- scorecard: "rows" [["metric","value or [[fill-in]]","source"]].
question on each tab: 1 "What should we bring to the [QBR|EBR] with [client short] on [review date]?", 2 "What changed at [client short] since the last review?", 3 "What did [client short] say, and what does it want?", 4 "How does [client short] compare with its peers?", 5 "Where do we stand at [client short]?", 6 "Which risks should we raise, and which should we leave alone?", 7 "Where can we grow at [client short]?", 8 "How should we run the [length] minutes?".

=== RENDERING ===
Write the page yourself: put the JSON in <script id="data" type="application/json"> and draw every panel from it with plain JavaScript (no external chart or UI libraries), so the words and numbers on the page are exactly those in the data. Turn {{id|words}} into <mark> elements with a tooltip (statement, value, tool, record, as of) that jump to the ledger row on double-click (seller_input facts in a dotted underline instead of the highlight), [[x]] into a grey mono chip "[x]", and **x** into bold.

=== PAGE SPEC ===
Title "[Client short] [QBR|EBR] prep". Max content width 1200px; works from 360px; light and dark mode.
A. MASTHEAD (dark band): slug line in mono caps "[QBR|EBR] prep · Prepared for [Seller] · Review [date]" with chips for seller type and "Prep only · nothing sent"; "[Seller] at [Client]" very large with the seller in its firm colour; one line with the review date and the window; the thesis in italic serif with its markers underlined; six KPI tiles; behind or beside the title a canvas ribbon of the window: a horizontal time axis from the window start to the review date, each signal a dot on its date stacked by day (filled in its type colour, hollow for sensitive), the earnings call and the review date as labelled ticks, today marked; reduced motion respected.
B. STORY RAIL: one step per tab; clicking opens the tab; scrolls sideways on phones.
C. TAB BAR: sticky, real tabs (role="tablist", one panel visible at a time, arrow keys move between tabs, each deep-linkable by #id). Each panel opens with "Step N", the question, one line of scope and the tab's takeaways; blocks sit in a two-column grid (span 1 = half width, stacking under 900px); "Our reading" lines follow; gaps show in a "Draup data gaps on this tab" callout; it ends with a mono line "Draup data used: [used_text]".
D. TAB CONTENT
1 Review on a page: the question; the thesis; five change cards (kind chip, title, line, a link to the tab); the three priorities (fit chip, title, tie); standing; three risks (severity chips) and three ideas (confidence chips), each linking to its card; the agenda as a strip of timed segments; "Do not raise" chips; Copy prep (plain text: thesis, changes, priorities, standing, risks, ideas, agenda, questions; markers stripped, fill-ins left as [x]).
2, 4, 5 Blocks in order. timeline: filter buttons by type plus "Sensitive", rows with date, type chip and title, sensitive rows hollow with a "Do not raise" chip, system stories with a "System" chip. moves: rows with date, a joined, left or promoted chip, name, title and source. stack: rows with product and developer, a usage pill, an evidence bar from first to last evidence across the years shown, and a new or fading tag. scorecard: a table, fill-ins highlighted.
3 What they said: the call header (title, release date, speakers); a quote wall (cards: the quote in serif, speaker, when, theme chip, the fact link); the priorities as rows (fit chip, linked chip "Draup links [Seller]", title, source, line).
6 Risks to raise: the rule; cards sorted by severity (severity chip, title, evidence, why, "How to raise it", mitigation, owner); then a "Know, do not raise" panel with a --risk rule.
7 Expansion ideas: the rule; cards (rank, title, area and priority chips, confidence chip and the three scores as small pills, evidence, proof, first step, the ask).
8 Agenda & talking points: a timeline of agenda items with minutes (bar widths in proportion), each with goal, points and bring; questions to ask with their why; what to bring; follow-ups; avoid.
9 Fact ledger: tiles (facts by status, highlights on the page, distinct facts used, Pass or Fail claim check, quote check, fill-ins listed); a status filter; the table, each row an anchor the highlights jump to.
ref Method & gaps: seller with id; seller type and the decision; client with id and vertical; review type, date and length; the window; what we deliver (pasted or not given); earnings calls read; the quote check; peers and how they were chosen; resolution lines; the rules (records not value, delivery metrics only from the team, quotes verbatim, sensitive signals and portfolio moves, the severity and confidence rules); gaps by tab; every call; a sources line.
Charts: inline SVG or canvas only; a legend whenever colours carry meaning; tooltips on every bar and dot; aria-labels; tabular numbers. Use class names that cannot collide with the layout's own.

=== DESIGN SYSTEM (use exactly) ===
Fonts: Archivo (display and body), IBM Plex Mono (eyebrows, chips, labels, dates, sources), Newsreader italic (thesis and quotes), with system fallbacks.
Light tokens: --bg #ecf0f3; --surface #fbfcfd; --surface-2 #e1e7ec; --ink #10171e; --ink-2 #364552; --muted #5b6a77; --rule #cfd8df; --grid #dde4ea; --accent #1f5f9e; --accent-ink #164a7d; --accent-soft #dbe7f2; --part #22766c with --part-soft #d5ebe7; --heat #a4560f with --heat-soft #f4e4cf; --good #2f7d4f with --good-soft #dcefe3; --idx-high #1f5f9e; --idx-med #7ea3c7; --idx-low #c3cfd9; --band #10233a; --band-ink #e8f0f7; --band-muted #9fb3c6; --band-line #2c4663; --risk #c23b3b.
Dark tokens (prefers-color-scheme: dark unless data-theme="light", and [data-theme="dark"]): --bg #0d1217; --surface #141b22; --surface-2 #1b242d; --ink #e5ecf2; --ink-2 #b6c3cf; --muted #8d9cab; --rule #29353f; --grid #212b35; --accent #5d9ad6; --accent-ink #8ab9e6; --accent-soft #17293a; --part #5cc0b2 with --part-soft #14302c; --heat #e39b4c with --heat-soft #3a2a18; --good #6cc08f with --good-soft #16301f; --idx-high #5d9ad6; --idx-med #35587a; --idx-low #26313b; --band #0a1621; --band-ink #e5ecf2; --band-muted #8ea3b6; --band-line #1f3349; --risk #ec6f6f.
Firm colours, in meta.firms order: the seller --part, then #b4561a (dark #e39b4c), #7347c9 (dark #a88ae8), #8a6a10 (dark #d0b04e). Signal type colours: M&A #7b52d6, Deals #d9601f, People #2f6fd6, Expansion #b98a00, Investment #93672b, Launch #cf4f93, Layoff and sensitive --risk, Untagged --muted, Call --accent, Review --good (lighter tints in dark mode). Severity: High --risk, Medium --heat, Low --muted. Confidence: High --good, Medium --accent, Low --muted. Fit: Direct --part, Adjacent --accent, Context --muted.
Fact highlight: background linear-gradient(transparent 58%, a soft amber 58%), 1.5px bottom border in amber, cursor help; seller_input facts a dotted --part underline.
Type: title clamp(1.9rem, 4.6vw, 3.4rem), weight 800, font-stretch 72%. Tab questions 1.75rem, weight 750. KPI values 1.9rem, weight 800, tabular numbers. Eyebrows and chips: mono, 0.58 to 0.72rem, uppercase, letter-spacing 0.05 to 0.09em. Body 0.95rem, line-height 1.55, prose max 70 characters wide. Chips 3px radius; cards 6px radius with 1px rules; tables with mono uppercase headers on --surface-2 and horizontal scroll on small screens; respect prefers-reduced-motion.

=== FINAL CHECK BEFORE YOU PUBLISH ===
- Method shows the resolved seller, client, seller type, review type and date, window, hiring months and mode, with the names that returned data.
- The window is stated wherever a count depends on it; hiring compares whole months; no forecasts.
- The whole window was read in slices; mis-tags, duplicates and near-duplicates are dropped and counted; system stories are labelled and kept out of the story; sensitive signals are hollow and sit only under "Know, do not raise"; client-announced portfolio moves are named factually, their losses and costs are not.
- Counts are records, never value or share of wallet; IT spend is a model; usage index is evidence strength.
- Every risk can be acted on in the room; every risk and idea carries its level by the printed rule.
- The agenda adds up to its length.
- The claim, quote, sensitive and scorecard checks pass.
- No em or en dashes, no he, she, him, her, his or hers outside verbatim quotes, no links, nothing invented.
````

### Chat version

```text
Act as my customer-success and QBR analyst. Use Draup for Sales for every fact. No outside knowledge unless I ask, labelled.

INPUTS (edit these)
- Company: [Website, e.g. northwindtraders.com]
- Review period (optional): [e.g. 1 Aug 2026 – 31 Oct 2026; blank = last full calendar quarter]
- Business function: [Our sponsor's function, e.g. Supply Chain]
- What I sell: [One line, e.g. warehouse automation software, live in 40 distribution centres; skip if saved in setup]
- Outcomes we delivered: [Paste this period's results, e.g. uptime 99.9%, picking time down 12%]
- Competitor (optional): [e.g. Blue Yonder]

STEPS
1. Find the company by website (no result: try its name once and show the match score). Confirm it's the parent, not a subsidiary or sister company; if several match, ask me. Use Draup's exact name from then on.
2. Priorities in [Business function] dated in [Review period], with workloads; if none, the 3 most recent, marked as earlier.
3. Leadership: director-plus moves in [Review period], one step-2 workload per pull; keep only people whose current or previous employer is [Company]. If nothing falls in the period, say so and give the latest move date.
4. Hiring: monthly postings in [Business function] in [Review period] versus the same-length period before; top 3 [Business function] workloads trending up.
5. News in [Review period] where [Company] is the actor: deals, expansion, M&A, layoffs, restructuring.
6. Competitor check: [Competitor] products in our workloads with usage and last seen (count only High or Medium); flag any newly detected in the period.
7. People: the top 3 leaders in [Business function] (full profile titles).
8. Financials: latest fiscal-year revenue and growth (USD at Draup's rate).

OUTPUT
- Bottom line: 2 sentences — the biggest change and what it means for renewal or expansion.
- Recommended next step: one person from step 7 or the sponsor (name and title), what to do before the meeting, and why now (a dated item from steps 2–5). If none turned up, say so.
- "3 talking points", each linking a dated change to [Outcomes we delivered]; "3 asks": expansion (tied to a priority), reference, executive sponsor.
- "What changed" (up to 8 rows): Date | Type | What changed | Why it matters.
- Gaps: what Draup didn't have — worth asking in the meeting.
- Detail: leadership moves (Name | Move | Full title | Month), hiring numbers, competitor check, financials.

RULES
- Hiring, technology and news cover 12 months at most; if [Review period] is older, say what was covered.
- Check for a divestment before calling a revenue drop a cut.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Date every fact. If Draup has no data, write "Not in Draup"; never fill gaps from memory. If a name returns nothing, retry once with Draup's spelling and say which worked.
- Quarter and year labels follow the company's fiscal calendar and can run ahead of the calendar year; say so when they do.
- Trust usage strength and last-seen date, not confidence or first-seen; ignore "Generic" rows; a rival counts only at High or Medium usage.
- Postings are openings, not hires; skip the partial first and last months and compare the last 5 full months with the 5 before.
- News: the company must be the actor; drop stock chatter, politics, charity, awards, passing mentions, look-alikes, sister companies and re-dated stories; keep anything bearing on What I sell. Conflicting sources: say so; single-source figures are unverified.
- People: full profile titles that fit the function; flag subsidiary or branch staff and mark C-level profiles that don't fit the parent (tenure, past employers) "verify", out of copy. No economic buyer? Check the next page of 10 for Chief, EVP, CIO or "Head of". Data lags about 3 months; professional information only. Never show or use the demographic fields (gender, ethnicity, age), emails, phones or social links some profiles carry. End any list of people with one line: profiles found in the function, pages read, and how many were dropped and why.
- If an account sells technology or services, drop priorities, news and hiring about what it sells; never pitch it its own category.
- Phone-first: bottom line and next step first; up front at most 2 tables (5 columns, 10 rows), the rest under "Detail"; about 450 words including tables, then offer more.
```

### Quick version

```text
Lead with 3 talking points, 3 asks and a next step naming a person. QBR for my client [Company], review on [Review date]: what changed in the last 90 days (priorities, leaders, hiring, news, stack changes), set against what we deliver there.
```

### Follow-ups

- Turn the talking points and asks into 3 QBR slides: headline, evidence, ask.
- Run a renewal risk check before the meeting.
- Which new priority is the best expansion opportunity, and who owns it?

### Tips

- Lead with the outcomes you delivered; Draup's outside-in view works best as the bridge to your asks.
- Leadership data can lag about 3 months, so a quiet leadership section may just mean the data hasn't caught up. The answer states the latest move date.

## Renewal risk radar

- **id:** `plan-renewal-risk`
- **What you get:** A risk rating for each client with its drivers, from sponsor exits and vendor consolidation to GCC insourcing, and a save play for each.
- **Use it when:** Which clients show outside-in signs of churn, and why? Flags churn signs from outside-in data months before the renewal conversation starts.
- **Team and stage:** AM & CS › Renewal & retention
- **Format:** Interactive page (Claude with artifacts)
- **Best for:** Account & Customer Success Manager
- **Time:** 50–300 Draup calls
- **Inputs:** fill in the INPUTS (edit these) block at the top of the prompt.

### Detailed prompt (interactive page)

Run this in Claude with artifacts turned on, or where you can save a self-contained .html file. Otherwise use the chat version or the quick version.

````text
You are the account strategist checking one seller's book of existing clients for outside-in signs of churn: for each client, which of six risk drivers show in Draup, how strongly, what argues against churn, how the client rates, and which save play to open first. Use Draup data (the Draup for Sales MCP connector) and the inputs below only: no web search, no outside knowledge. Work through every phase, collect the results into ONE JSON data block, check it, then render ONE self-contained HTML page (an artifact where supported) that follows the page spec and design system exactly. The page is internal to the seller's company. Nothing is sent.

INPUTS (edit these)
- SELLER (your company): [Your company name or website]
- CLIENTS (3 to 15 existing clients): [One per line: company name or website]
- HEALTH SCORES (optional): [One per line: client, Green / Amber / Red, from your own usage, CSAT and tickets. Blank = the page asks for them.]
- RENEWAL MONTHS (optional): [One per line: client, YYYY-MM. Blank = urgency from the rating only.]
- OFFERING (optional): [What you sell these clients, in a line. Blank = your top workloads (services) or products (product) in Draup.]
- RIVALS (optional): [Up to three rivals to watch: providers for a services seller, products for a product seller. Blank = chosen by the rules below.]
- SELLER TYPE (optional): [Services / Product. Blank = decided from Draup.]
- RUN DATE (optional): [Blank = today's date]

RUN DATE AND TOOL NAMES: if RUN DATE is blank or still shows the placeholder, use today's date. This prompt names Draup for Sales connector tools as they are listed at the time of writing. Connector versions can name a tool a little differently (with or without a _v3 ending, or with the words in another order, e.g. deals_get_landing_data and get_deals_landing_data). If a named tool is not in your connector, use the tool whose name and description return the same data, and add one line to the page's method notes (or its gaps list, if the page has no method notes) saying which tool you used instead. If no tool returns that data, say so on the page and carry on. Some Draup tools always read up to today whatever dates you pass (hiring timelines, tech stack trends): if RUN DATE is in the past, say so on the page.

=== DEFINITIONS (use these everywhere) ===
- Fact: one statement equal to a Draup record (or a seller input), with its tool, record and as-of date, on a ledger row (ids f1, f2, ...). Status: draup (Draup says it, or a count or change you computed from Draup records by a printed rule: note "computed"), inferred_link (your reading: a sponsor level, a news item you classed as consolidation, centre, layoff or divestiture, a points value you set by reading), or seller_input (from the inputs, as given).
- Fact marker: in any prose field, {{f3|the words that state fact f3}} highlights words backed by ledger row f3, [[fill_in_token]] marks something the account team must supply, and **bold** is emphasis. Every marker id must exist on the ledger.
- Windows (write them into meta.windows before Phase 1 and state them wherever a count depends on one; Draup date filters take MM-DD-YYYY):
  NEWS = the 180 days ending the day before RUN DATE, by Draup capture date (category signals and leadership moves);
  RECENT = the 90 days ending the day before RUN DATE (the uncategorised signal pull);
  DEALS = the last 12 whole months of deal records (dated to the month, lagging two to four months), and SIX = the last six of those months;
  HIRE = the last three whole months before RUN DATE against the same three months a year earlier;
  OFFSHORE = the last six whole months before RUN DATE against the same six months a year earlier;
  ADDED = the 12 months to RUN DATE (products first evidenced, product sellers).
  On RUN DATE 2026-12-05: NEWS 06-07-2026 to 12-04-2026; RECENT 09-05-2026 to 12-04-2026; DEALS 2025-12 to 2026-11 and SIX 2026-06 to 2026-11; HIRE 09-01-2026 to 11-30-2026 against 09-01-2025 to 11-30-2025; OFFSHORE 06-01-2026 to 11-30-2026 against 06-01-2025 to 11-30-2025; ADDED from 2025-12-05. No forecasts. Where a window does not apply, its meta.windows label reads "Not used for a services seller" or "Not used for a product seller".
- Mode: full read when you can run code (save every Draup result to a file and work from scripts and compact summaries). Small and medium results usually come back inline; where they cannot be piped to code, write the fields you keep to a file straight after each call, exactly as returned, and say so in the mode gap; never retype a figure from memory. Light read otherwise: the first six clients (list the rest as not read), and per client skip the executive movement call, the offshore pair, the third signal pull and rival keyword postings beyond one; after each call write one compact line per kept row, then drop the result. Say which mode on Method and in a gap.
- Seller type: Services = 1,000 or more Draup deal records naming the seller, or deal records at least three times the accounts using its top product; Product = its top product on 1,000 or more accounts with fewer deal records than that; otherwise pick the side with more evidence and say why; when both pass, Services wins when the deal records exceed the top product's accounts, otherwise Product. The top product is the real product with the most accounts (skip Store, marketplace, app exchange and "(Generic Product)" rows). A SELLER TYPE input overrides. Record both numbers in meta.seller_type_reason.
- Sister brands: a company Draup lists separately that the seller owns counts with the seller in engagements and deal records: a brand or subsidiary the seller names as its own in its Draup description or offerings, or a get_account_id match whose name starts with the seller's name and whose description says it is part of the seller. Name it in meta.seller_type_reason and in each line that uses it. When unsure, do not merge and say so in a gap.
- The seller's workloads at a client (services): the top four workloads of the seller's deal records at that client, leaving out generic workloads (Project/Programs Management, Product Management, Account Management, and marketing, advertising or staffing workloads); fewer than four is fine. When the seller has no deal records at a client, use the seller's top four non-generic workloads across the clients read so far and say so on that card.
- The seller's core products and sub-categories (product): the core products are every real product of the seller with accounts using at least half those of its top product (at most four), plus any product named in OFFERING; the core sub-categories are their tech stack sub-categories, exactly as Draup writes them, at most six. Write both on Method. Flag on its card a client where Draup shows no seller product in the core sub-categories. The seller's workloads (product, for offshore hiring): the two or three Draup workload names, as the client hiring calls return them, closest to the work the core products support (a data platform: Data Engineering, Business Intelligence & Analytics, Artificial Intelligence & Data Science); write them on Method.
- Rival products (product): rows in the core sub-categories whose developer is not the seller or a sister brand. A rival platform does the same job as a core product (a warehouse against a warehouse); leave out the same developers' tools for another job (a notebook, ML tracking or connector tool) and say how many rows you left out. RIVALS overrides: those products are the rival platforms, plus any others that pass the test. Leave out odd rows (a first evidence date decades old, a product under the wrong developer) and name them in a gap.
- Rival providers (services): IT and business services firms (consulting, systems integration, outsourcing, engineering services) other than the seller and its sister brands. Advertising and media agencies, staffing and recruiting firms, and software vendors are not rivals, even on deal records. Merge name variants of one firm (a brand, a regional unit, a renamed or acquired company) and list each merge in a gap.
- A unit the seller serves: a business unit, region or brand named on the seller's deal or engagement records at the client in DEALS. Group level is the parent company's own executive team.
- Keyword rivals (product): RIVALS when given; otherwise the three rival platforms found at Medium or High usage index at the most clients (ties: the most clients at any index). The seller keywords are the core product brands (summed over one call each, or one call with an or-list); fall back to the seller's short name only when the brands return nothing, and say so in a gap. Write both on Method.
- Signals: keep per row only: id, date (first 10 characters of date_captured), title, categories (Draup returns them as signal_categories; the key is missing on uncategorised rows), source, highlight (the sentences joined, first 300 characters), accounts named. Never keep or copy links. Drop rows whose id was already kept; drop exact duplicate titles across the pulls and merge near-duplicates (rows within 14 days naming the same people or companies and the same deal, site or event: keep the earliest); count both. Drop a row whose headline and highlight never name the client (its name, a short form, a brand or a ticker you list on Method), or whose only match is a namesake person, place or company, or a ticker of three letters or fewer inside another word or code; list each drop in a gap. Mark seller true when the seller, a sister brand or one of its products is named.
- News items (inferred_link): read every kept signal and class those that meet a driver rule as: sponsor (a leadership move: the person, the title, joined, left, retired, replaced or promoted, and the level by the sponsor rule); consol (vendor or platform consolidation, or a large award to one rival covering the seller's area); rival_news (a rival, as defined above, named as winning or expanding work or a platform in the seller's area); center (the client's own GCC, global capability centre, captive, shared service or technology centre set up or expanded, or new space leased for one; not plants, warehouses, stores, headquarters, sales or regional offices, product R&D labs, joint ventures or a supplier's or partner's offices); layoff (job cuts, layoffs, restructuring, plant, office or site closures, and the shutdown of a brand or product line; large when the news gives 1,000 or more jobs or 1% or more of staff, or it closes a site or unit the seller serves); divest (a sale, spin-off or divestiture; large only when the news gives the unit's size as its own revenue line or more than 10% of staff, or the unit is a unit the seller serves; reinsurance and portfolio transfers are not divestitures). Other rows are read and not used. Record each classed item with its signal id; the class and level are inferred_link facts. Quote nothing; write a neutral one-line summary in your own words.
- Sensitive (context only): layoffs, job cuts, restructuring, closures, divestitures and their costs, falling revenue or EBITDA, breaches, lawsuits, fines, investigations, executive exits and personal matters. They may score a driver and appear as card evidence (the page is internal), but never in a save play's what or why, any outside_in line, any line meant for the client, or the Copy as email subject line. The why line names the top driver only by its neutral label: sponsor "leadership change", vendor "vendor consolidation", rival "competitor activity", hiring "hiring trend", gcc "GCC insourcing", finance "budget pressure". The plays are written in the seller's terms ("lead with a cost-takeout plan"), never "because they are cutting jobs".
- Draup records, not value: engagement records (who works at the client now, get_outsourcing_engagement_details_v3) and deal records (dated awards, the get_deals_* tools and deals_get_landing_data) are different counts: never combine them in one figure. Usage index (High, Medium, Low) is Draup's evidence strength, not consumption. Absence of a record is not proof of absence.
- IT services client (product seller only): when the client is itself an IT services or consulting firm, its stack, hiring and centre data mostly reflect work for its own clients. Cap vendor, rival, hiring and gcc at 1 unless a news item names the client's own internal use, and say so on the card and in a gap.
- Private clients: Draup has no revenue or EBITDA for many private companies. Score finance from news items only and say so on the card.
=== DRIVERS AND POINTS (ours; print them on the page) ===
Each driver scores 0 (none), 1 (weak), 2 (moderate) or 3 (strong) per client. The first rule that matches sets the points.
1. Sponsor exits (key sponsor). Services: 3 = the group-level leader of the function that buys from the seller (CIO, CTO, CDO, COO, chief procurement officer), or the head of a unit the seller serves, left, retired or was replaced in NEWS (a new person in that seat counts: the old one is gone); 2 = another group-level C-suite change (including the CEO, the CFO and the CISO), a newly created technology, data or operations C-suite role, or two or more vice-president-level changes in the buying functions (technology, operations, procurement, the units the seller serves); 1 = one such vice-president-level change, a country, region or brand leader change (a regional CIO, a brand COO), or a business-unit chief executive change in a unit the seller serves. Product: 3 = the group-level leader who owns the platform (for a data platform the CDO, CDAO, CIO, CTO or head of data or analytics; for an HR platform the CHRO; for a finance platform the CFO; plus the CIO and CTO for any platform) left or was replaced in NEWS; 2 = a CEO or COO change, a CFO change when the platform is not a finance platform, another technology or AI C-suite change, or two or more vice-president-level changes in technology, data or the function that runs the platform; 1 = one such vice-president-level change, a business-unit, country or brand head change, or another C-suite change in a function that uses the platform heavily. An executive movement row alone never sets 3: it needs a news item or a second row that agrees. A title without its scope (a "CFO" with no group or country) scores as the lower reading; say so.
2. Vendor consolidation (key vendor). Services: 3 = a consol news item in NEWS; 2 = the seller is 4th or lower by active engagements and the top provider in the seller's workloads (the provider with the most active engagements among those whose top workloads include one of the seller's workloads; else the top provider overall) has three times or more the seller's engagements; 1 = 50 or more providers and the seller outside the top three. When the seller ranks in the top three, vendor can only score from news: say so on the card. Product: compare only in the core sub-categories where the seller has a product with a current usage index at the client. 3 = a consol news item in NEWS; 2 = in such a sub-category, a rival platform runs at a higher usage index than every seller product there (High above Medium above Low above none); 1 = two or more rival platforms at Medium or High in those sub-categories. When there is no such sub-category, vendor can only score from news: say so on the card.
3. Competitor wins (key rival). Services: 3 = a rival_news item in NEWS, or rivals have 3 or more deal records in the seller's workloads at the client in DEALS and the seller has none; 2 = rival deal records in the seller's workloads are 2 or more and at least twice the seller's in DEALS; 1 = any rival deal record in the seller's workloads in DEALS. Product: a rival platform "added" means its first evidence date in the client's stack rows falls in ADDED. 3 = a rival_news item in NEWS, or a rival platform added in ADDED and postings naming the keyword rivals in the HIRE months exceed postings naming the seller (with 10 or more rival postings); 2 = a rival platform added in ADDED, or postings naming the keyword rivals 10 or more, at least twice the seller's (or the seller's at zero) and up on a year earlier; 1 = postings naming the keyword rivals 10 or more, up on a year earlier and growing faster than postings naming the seller (or the seller's had none a year earlier).
4. Hiring cuts (key hiring): did hiring in the seller's area fall further than the client's hiring overall? Services: postings in the seller's workloads at the client, the HIRE months against a year earlier (sum the seller's workloads that appear in both periods' rows, limit 100); needs 20 or more a year earlier. Product: postings naming the seller's keywords, the HIRE months against a year earlier; needs 10 or more a year earlier. The client's total postings come from the monthly totals for the same months. Score only when the seller's postings fell: gap = the total change minus the seller's change, in percentage points. 3 = a gap of 25 points or more; 2 = 15 to under 25; 1 = 5 to under 15; otherwise 0 (and 0 below the minimum: say "too few to score").
5. GCC insourcing (key gcc). 3 = a center news item in NEWS and offshore postings in the seller's workloads up 25% or more in OFFSHORE (summed over the seller's workloads present in both periods, with 10 or more a year earlier or 20 or more now); 2 = one of the two; 1 = GCC sites with 500 or more IT staff in Draup and neither of the two; else 0. When the seller's workloads are missing from either period's offshore rows, rerun that call once with limit 50; if still missing, the offshore leg is "no comparison".
6. Financial stress (key finance). 3 = revenue growth in the latest Draup year at minus 5% or below, or a large layoff item in NEWS and EBITDA growth below zero; 2 = revenue growth below zero, EBITDA growth at minus 15% or below, a large layoff item in NEWS, or a large divest item; 1 = revenue growth below 2%, or any other layoff or divest item; else 0.
Counter-signals: services, a seller deal record at the client in SIX in one of the seller's workloads there; product, a seller product first evidenced in ADDED. Either takes 1 point off the highest driver other than a strong sponsor exit (ties go in driver order: vendor, rival, hiring, gcc, finance, then sponsor at 2 or below) and is shown on the card. When it applies to more than half the clients, say so in a gap. Shown but not scored: hiring in the seller's workloads (services) or postings naming the seller (product) up 10% or more with enough volume to score; a kept signal naming the seller.
Weights: all 1.0, except gcc 0.5 for a product seller. Score = round(100 x sum(points x weight) / sum(3 x weight)) (the weighted maximum is 18 for services, 16.5 for product). Rating: High 60 or more, Elevated 45 to 59, Watch 30 to 44, Low under 30; a strong sponsor exit (in raw_points) plus any other strong driver is at least Elevated.
Top drivers: the drivers with points above zero, by points; ties go to a strong sponsor exit first, then vendor, rival, gcc, hiring, sponsor, finance.
Save plays (our interpretation, from the top driver, adding the second driver's play after ", then" when it has 2 or more points):
  Services: sponsor "Meet the new leader within 30 days with a one-page value recap and a 90-day plan"; vendor "Make the consolidation case: offer to absorb adjacent scope, with a price and outcomes"; rival "Defend the workloads the rivals entered: an executive review and a proof of value in that workload"; hiring "Re-scope to outcome-based pricing before the client cuts volume"; gcc "Offer a GCC partnership (build-operate-transfer, co-sourcing, skills) rather than lose the scope"; finance "Lead with a cost-takeout plan and flexible terms".
  Product: sponsor "Run an executive briefing for the new leader: what runs on the platform, what it saves and what it costs to move"; vendor "Show the cost and risk of a second platform, and offer a consolidation path onto the seller"; rival "Go head-to-head on the workload the rival won: benchmark, migration risk and roadmap"; hiring "Run a usage review: find idle capacity and right-size before the renewal does it"; gcc "Enable the GCC team: training, certified partners and a centre-of-excellence offer"; finance "Offer a flexible commercial path (term, capacity, cloud move) tied to savings".
  Replace "the seller" with the seller's short name. why = "Top driver: [the driver's neutral label] ([points]/3)." (labels under Sensitive). who = "Account owner with the executive sponsor" for High, else "Account owner". when = High "this week", Elevated "this month", Watch "this quarter", Low "next review"; when a RENEWAL MONTH is within the four months after RUN DATE, move when one step sooner and say so in why. A client with no driver above zero gets "No outside driver: keep the usual cadence and look for expansion."
Check in your own data (two from the top two drivers, then the last line always):
  Services: sponsor "Has the account team met the new leader yet, and who signs the renewal now?"; vendor "Is a vendor review or RFP on the client's calendar in the next 12 months?"; rival "Which of our workloads did the rival records touch, and did we bid?"; hiring "Has demand on our team (tickets, change requests, headcount) fallen too?"; gcc "Is any of our scope on the GCC's transition plan?"; finance "Has procurement asked for price cuts or shorter terms this year?".
  Product: sponsor "Has the new leader been briefed on what runs on the platform, and who signs the renewal now?"; vendor "Which workloads run on the rival platforms, and who owns that budget?"; rival "Is a migration or proof of concept with the rival already under way?"; hiring "Is consumption down as well as hiring?"; gcc "Does the GCC team build on our platform or on the rival's?"; finance "Has procurement asked for price cuts, shorter terms or a cloud move?".
  Last: "Does our own health score (usage, CSAT, tickets) agree with this rating?"
Combined read (the matrix; verdict then action), rating by the team's health score:
  High: Green "Probe" "Outside signs your data does not show yet: test them with the sponsor before the renewal talk."; Amber "Act" "Open the save play this week with the executive sponsor."; Red "Act" "Escalate: executive save plan this week."
  Elevated: Green "Watch" "Raise the drivers in the next check-in; no save play yet."; Amber "Probe" "Run the save play this month."; Red "Act" "Open the save play this week."
  Watch: Green "Steady" "Usual cadence; recheck the radar next quarter."; Amber "Watch" "Fix the inside issue first; watch the outside driver."; Red "Probe" "The risk is mainly inside: fix usage, CSAT or tickets this month."
  Low: Green "Steady" "Usual cadence; look for expansion instead."; Amber "Watch" "Inside issue only: fix it in the normal cadence."; Red "Probe" "Inside risk with no outside sign: treat as a service recovery."

=== DRAUP FILTER NOTES (learned on live runs; follow them) ===
- get_account_id {"type":"universe","search_key":"<name or domain>"}: a domain returns exact matches with score 1; a name returns up to five. Take the parent company and keep its exact Draup name (the key field) and id: the exact name is the key for every companies, customers and service_providers filter. A domain can resolve to a subsidiary or venture arm: when the match reads as a unit or is far smaller than the client, search by name and take the parent. Wrong names return {} or 0 with no error. On an unexpected 0 or empty result, try one fix (the exact name, then the name as get_account_details_v3 writes it), then record a gap. When parallel calls time out or return Bad Gateway, run them a few at a time and retry once. Draup's parent field can be wrong: never use it to merge clients; flag an odd one in a gap.
- get_account_details_v3 {"id":<id>}: primary vertical, HQ, workforce, public or private, a description.
- Financials: get_account_financials_v3 {"id":<client>}: revenue (with currency), revenue_growth, ebitda, ebitda_growth, itspend, concerned_year. Write growth to one decimal with the year ("revenue −2.0% in FY2025") and money in the currency Draup gives. When a growth figure is missing, the rule uses what is there; say so.
- Signals: three pulls per client over NEWS (one feed reaches only a few weeks back at a big client): (a) Executive Movement; (b) Layoff, Center Setup and Expansion, Mergers and Acquisitions; (c) Deals and Partnerships. Each is get_account_signals_v3 {"id":<id>,"response_data":{"categories":{"or":["<category>", ...]}},"filters":{"date_captured":{"min":"<NEWS start>","max":"<NEWS end>"}},"pagination":{"limit":50,"offset":0}}. The categories value is an object with an or-list: a plain list returns HTTP 400, and a key named signal_categories is ignored and returns the unfiltered feed. Page each pull while exactly 50 come back, up to three pages. (d) Optional, budget allowing: no categories over RECENT, limit 50, one page, for uncategorised restructuring and cost cuts; drop rows already kept and skip launch, award and fundraising headlines unread. Rows come newest first; say in a gap when a pull was capped and which date its last page reached.
- Leadership moves: the Executive Movement signals are the main source. get_account_executive_movement {"id":<client>} (full read only, one call, no filter) adds moves the news missed, but it returns a capped set (often 10 each of hires, exits and promotions), its newest rows can be months old, it mixes in interns, students and other employers, and an exit row shows the next employer. Read the role from the experience whose account is the client. Keep a hire or promotion only when that experience is current, and an exit only when that experience ends in NEWS; keep only vice president and above, head of a function, or a regional managing director, in technology, operations, procurement, data or a unit the seller serves; never keep contact fields. Expect 0 to 2 usable rows of about 30. Say in a gap how many rows came back and how many were kept.
- GCC sites: accounts_location_insights_key_locations_map_v3 {"id":<client>,"response_data":{"location_types":{"or":["GCC Locations"]}},"pagination":{"limit":15,"offset":0}}: msa_name, country, business_function, workforce_size, job_postings, growth_index (rows can carry location_classes and sales offices). IT staff = the sum of workforce_size over rows whose business_function is IT. The location_types filter works only here: in the talent demand tools it returns nothing.
- Hiring (services): talent_demand_visualize_workloads_v3 {"response_data":{"companies":{"or":["<client exact>"]}},"filters":{"job_post_date":{"min":"MM-DD-YYYY","max":"MM-DD-YYYY"}},"pagination":{"limit":100,"offset":0}} for the HIRE months and the same months a year earlier. Product sellers skip these two calls. Total postings (both seller types): talent_demand_visualize_job_post_ym_v3 {"response_data":{"companies":{"or":["<client exact>"]}},"filters":{"job_post_date":{"min":"<first day, 15 months back>","max":"<last day of the last whole month>"}}} gives monthly totals; re-sort by month and sum the HIRE months and the same months a year earlier. Offshore: the workloads call with "locations":{"or":["india","philippines","poland","mexico","costa rica","romania","malaysia","vietnam"]} added to response_data, limit 15, for the OFFSHORE periods (rerun once at limit 50 as the gcc rule says). One posting can carry several workloads, so workload rows do not add up to a total: say so. If a call returns {} try the client's name as get_account_details_v3 writes it once, then record a gap.
- Keyword postings (product): talent_demand_visualize_job_post_ym_v3 {"response_data":{"companies":{"or":["<client exact>"]},"keywords":{"or":["<core product brand>", ...]}},"filters":{"job_post_date":{"min":"<first day, 15 months back>","max":"<last day of the last whole month>"}}} gives monthly counts; rows come sorted by count: re-sort by month, then sum the HIRE months and the same months a year earlier. Run once for the seller's keywords and once per keyword rival. If every keyword returns the same numbers as the client's total postings, the keyword was ignored: say so in a gap and score hiring and rival postings 0.
- Services footing: get_outsourcing_engagement_details_v3 {"id":<client>,"pagination":{"limit":12,"offset":0,"sortArray":[{"sortBy":"active_workflows_count","sortType":"DESC"},{"sortBy":"vendor_account","sortType":"ASC"}]}} gives total_count (providers) and the top rows (vendor, active engagements, relationship type, workload mix as percentages); the seller's rank = 1 + the providers listed with more active engagements, or 13th when the seller is not in the rows. Only when the seller is not in the rows, fetch its own row: the same with "response_data":{"vendor_accounts":{"OR":["<seller exact>"]}} (and once more for a sister brand). Never keep engagement descriptions; none come back.
- Services deal records: get_deals_workloads_v3 {"response_data":{"customers":{"OR":["<client exact>"]},"service_providers":{"OR":["<seller exact>"]}},"pagination":{"limit":15,"offset":0}} gives the seller's records at the client by workload (all time): its top four non-generic workloads are the seller's workloads there. deals_get_landing_data {"response_data":{"customers":{"OR":["<client exact>"]},"workloads":{"OR":[<the seller's workloads>]}},"pagination":{"limit":80,"offset":0}} lists the client's deal records in those workloads newest first (without the workloads filter, marketing and staffing records fill the pages): keep only records in DEALS, per record month (YYYY-MM), provider, workloads, business functions; page while 80 come back and the oldest is still in DEALS, up to three pages. A record listing several workloads counts once. For the counter-signal, run the same once with "service_providers":{"OR":["<seller exact>"]} added, over SIX. Do not call get_deals_service_provider_v3 by customer: it returns engagement counts, not deal records.
- Product footing: get_account_key_solution_offerings_v3 {"id":<seller>} (products with accounts_using; skip "(Generic Product)", Store and marketplace rows) and get_tech_stack_product_data for each core product (sub-category, category, developer as Draup spells it, such as "Tessaline" or "Corvane Software, Inc."). Per client: get_account_tech_stack_products_v3 {"id":<client>,"response_data":{"tech_stack_developer_companies":{"or":["<developer as Draup spells it>"]}},"pagination":{"limit":50,"offset":0}} (seller rows: product, index, first and last evidence date, sub-category; if the quoted form returns nothing, try it unquoted once); then the same with "tech_stack_sub_categories":{"or":[<core sub-categories>]} paging 50 while 50 come back (cap 3 pages; rival rows: product, developer, sub-category, index, first, last). The first evidence dates in these rows decide what was added in ADDED; get_tech_stack_trend_v3 is not needed (it stops at 50 rows). Draup refreshes evidence in batches: never read a shared last-evidence date as a product fading.

=== THE STORY AND THE TABS ===
Masthead: "Renewal risk radar", the seller, the client count, the headline, the read, six KPI tiles, the radar graphic. 1 Radar. 2 Clients. 3 Drivers. 4 Save plays. 5 Fact ledger. Then Method & gaps.

=== PHASE 0: RESOLVE ===
1. Seller: get_account_id; exact name and id; get_account_details_v3. Seller type: get_deals_service_provider_v3 {"response_data":{"service_providers":{"OR":["<seller exact>"]}},"pagination":{"limit":5,"offset":0}} (keep the row whose name equals the seller's; a product company usually returns {}: that is a zero, not a wrong name) and get_account_key_solution_offerings_v3 {"id":<seller id>}. Apply the rule. Note any sister brand (a get_account_id search on the seller's name shows candidates).
2. Each client: get_account_id (by domain when given) and get_account_details_v3. Write one resolution line per client (exact name, id, how resolved). A client that does not resolve is listed on Method and left off the radar.
3. Product: the core products, their core sub-categories, the seller's keywords and workloads for offshore hiring. Services: the workloads come per client.
4. The windows, the mode, and the seller inputs: each HEALTH SCORE, RENEWAL MONTH, OFFERING and RIVALS line becomes a seller_input fact, as given.
=== PHASE 1: READ EACH CLIENT ===
For each client in the order given, saving as you go: financials; the signal pulls (then drops, merges and news items); executive movement (full read); GCC sites; total postings; then services: hiring now and a year earlier, offshore now and a year earlier (full read), the engagement table, the seller's row when needed, the seller's deal workloads, the deal records in those workloads, the seller's records in SIX; or product: offshore now and a year earlier (full read), the seller's rows, the rival rows. Product sellers run the keyword postings after every client's stack is read, once the keyword rivals are known. Keep a running count of calls per client.

=== PHASE 2: SCORE ===
For each client: the points per driver by the rules, each with the value that set it (lab: "105 vs 133 (−21%); all postings −4%, a gap of 17 points", "rank 13 of 727, top Orvex Systems 234 vs 43", "new CTO / COO, 23 Aug 2026", "revenue −2.0%, EBITDA −10.4%", "no comparison"); raw_points; the counter-signal and the point it takes off (cut); points; score; rating; top drivers; the play, its who, when and why; the check questions. Rank the clients by score, highest first (ties by name); ids C1, C2, ... in rank order. Compute the score with code where you can.

=== PHASE 3: BUILD THE PAGE TEXT ===
1. Per client: drivers, each with line (one sentence with markers on every figure, name and date from Draup) and ev (up to four evidence lines, newest first, each ending with a marked date); a driver at 0 gets "No sign in Draup within the window." or the specific reason ("None of Northwind Digital's workloads is in the client's top hiring workloads in both years, so there is no comparison."); counters (lines with markers); footing (one line with markers on the seller's position at the client: services "Northwind Digital: 43 active engagements, outside the top 12 of 727 providers, Strategic Partner; 3 deal records since Dec 2025."; product "Tessaline: 4 products in Draup's stack data, 1 at Medium or High usage, last evidence 4 Jun 2026."); play; check; renewal; health.
2. meta.headline: "[n] of [N] [Seller] clients rate High or Elevated on outside signs; the most common driver is [driver in lower case], at 2 or more for [m] of [N]." The most common driver is the one with the most clients at 2 or more; when two tie, name both, the one with the higher total points across the book first: "the most common drivers are [a] and [b], each at 2 or more for [m] of [N]." When none is High: "[n] of [N] [Seller] clients rate Elevated and none High on outside signs; ..." When none is High or Elevated: "None of [N] [Seller] clients rates High or Elevated on outside signs; the most common driver is ...". meta.read: two sentences: "Start with [the High clients, or the top two Elevated]: each has [k] or more drivers at 2 points or above." and "[the Watch and Low clients] rate lower; check the team's own health score before acting on any rating." (adjust for one client or none).
3. meta.kpis: ["Clients", N, "on this radar"], ["High", n, "open a save play this week"], ["Elevated", n, "this month"], ["Watch or Low", n, "usual cadence"], ["Most common driver", name, "[m] of [N] at 2 or more"], ["Average score", n, "out of 100"].
4. radar: question "Which [Seller] clients show outside signs of churn, and why?"; scope "[N] clients, scored on six drivers from Draup records. Outside-in only."; top_ids (up to three: High first, then Elevated, by score); outside_line "Draup sees each client from the outside. It cannot see usage, CSAT, open tickets, contract terms or how the sponsor feels about [Seller]."; outside_in (three lines: set a health score per client on Save plays; add renewal dates; confirm sponsor changes with the account team before the first meeting; drop a line the inputs already covered); read (two lines, no new numbers); used_text.
5. book: question "Client by client: what drives each rating"; scope; read (one or two lines); used_text.
6. drivers: question "Which drivers recur across the book"; scope "One row per client per driver, with the value that set the points."; items, one per driver in key order: rule ("Strong: " + the strong rule), line ("[m] of [N] clients score 2 or more."), rows sorted by points (sub = the client's name), note (one line on what limits this driver's evidence, or ""); read (the top three drivers by clients at 2 or more); used_text.
7. plays: question "What to do, and when"; scope "The plan by urgency, then the combined read once the team adds its own health score."; matrix (as printed); read; used_text "ratings from this page; plays are our interpretation".
8. takeaways: two or three short lines per tab (no markers; numbers only as counts of clients or ratings).
9. meta.rules (Method text): score, rating, counter, plays, signals, leaders, records, sensitive, datause ("Outside-in only: built from Draup for Sales records and the seller's inputs. Internal page; nothing here was sent to anyone."); meta.drivers in key order with the rule text for the seller type; meta.offering; meta.windows as labels ("News 7 Jun to 4 Dec 2026"); meta.dropped (count by reason), resolution, gaps and calls.
=== PHASE 4: LEDGER AND CHECK ===
Write every fact the page uses as a ledger row: statement starts with the client's short name ("Kelderwick: revenue growth, FY2025"); record is the call and filter (e.g. "get_account_signals_v3, id 9535, signal 280452612, 06-07-2026 to 12-04-2026"); asof is the signal's date or RUN DATE; note is, for a signal, the headline with pronouns neutralised (first 200 characters), for an executive row the role at the client. One row per figure, name or date in prose, per classed news item, per seller input.
Claim check: every {{id| marker resolves to a ledger row; every sentence that holds a digit in these fields has it inside a marker (strip markers and look for leftover digits): driver lines and evidence lines, counters, footing, the play's why only where it states a Draup figure. Exempt: the headline, read, KPI tiles, takeaways, rule text and the rule constants a line quotes (thresholds such as 25 points, 500 IT staff or 1,000 jobs, and point levels such as 2/3), driver labs, points and scores, ratings, dates written as words inside an evidence line's marker, years standing alone as labels, client counts, and [[fill-ins]].
Score check: for every client, recompute the score from points and weights and check the rating against the thresholds and the sponsor floor; check that points equal raw_points minus the cut.
Sensitive check: no play what or why, and no outside_in line, names a layoff, job cut, restructuring, closure, divestiture, revenue or EBITDA fall, lawsuit, fine or exit (the why line uses the neutral labels); meta.rules.datause says internal.
Structure check: the page's main script tag is closed.
Fix before rendering.

=== DATA RULES AND GAPS ===
- Every number equals what Draup returned, what the seller gave, or what you computed from Draup records by a printed rule. Write money in the currency Draup gives, as $21.4bn or €177m with the year; growth to one decimal with its year.
- Never fill a gap with a guess: null or [] plus a line in meta.gaps {tab, text} (tab: radar, book, drivers, plays, ledger, method). Besides the gaps the notes above ask for, always include: duplicates and near-duplicates merged (counts); clients with no hiring data or too few postings to score; offshore comparisons that stayed empty; deal-record lag (two to four months) and the newest month seen; for products, usage index as evidence not consumption; IT services clients capped; private clients scored from news; clients that did not resolve; no usage, CSAT, ticket or contract data in Draup.
- Markers render in prose fields only. Never in titles, labels, KPI tiles, labs, rule text, resolution lines, gaps or calls.
- Name companies as Draup lists them (shorten "Inc.", "Corporation", "S.A."); give each client a short form for prose (meta and clients[].short). Never use he, she, him, her, his or hers anywhere, even where Draup's headlines, highlights or titles do: use the name or they, them, their. Never use em or en dashes (use a minus sign for negative figures). No links. No hype; never call a client troubled or the seller safe without the facts beside it.
- Call budget: about 15 to 20 per client in a full read (services: 3 to 6 signal pages, executive movement, GCC, financials, total postings, two hiring, two offshore, engagements, deal workloads, 1 to 3 deal pages, the SIX check; product: the same without the two hiring calls and the deal calls, plus seller rows, 1 to 3 rival-row pages and the keyword postings) plus about 6 for the seller; 9 per client in a light read. Near the budget, skip in this order: the optional RECENT pull, the executive movement call, the offshore pair, rival keyword postings beyond one, signal pages beyond the second. Name what you skipped in a method gap.
- Record every Draup call in meta.calls as {n, tool, params (short), result (short)}.
- Never store or show emails, phones, social links or the demographic fields (gender, ethnicity, age) some profiles carry.
=== DATA BLOCK ===
One JSON object.
{
 "meta": {"page_title" ("[Seller] Renewal Risk Radar"), "seller", "seller_id", "seller_key" (exact Draup name), "seller_type": "services|product", "seller_type_given": bool, "seller_type_reason", "offering": {"name","given","source"}, "built": "RUN DATE", "windows": {"news","recent","deals","hiring","offshore","added"}, "headline", "read", "kpis": [["label","value","note"]] (six), "drivers": [{"key","name","short","weight","rule": ["strong","moderate","weak"]}], "rules": {"score","rating","counter","plays","signals","leaders","records","sensitive","datause"}, "dropped": {"reason": n}, "resolution": [lines], "gaps": [{"tab","text"}], "calls": [{"n","tool","params","result"}]},
 "clients": [{"id","rank","name","short","draup_id","vertical","hq","score","rating": "High|Elevated|Watch|Low","points": {"sponsor","vendor","rival","hiring","gcc","finance"},"raw_points": {...},"cut": "driver key or ''","top": [driver keys],"drivers": {"sponsor": {"line","ev": []}, ...},"counters": [],"footing","play": {"what","why","who","when"},"check": [],"renewal": "YYYY-MM|null","health": "Green|Amber|Red|null"}],
 "radar": {"question","scope","top_ids": [],"outside_line","outside_in": [],"read": [],"used_text"},
 "book": {"question","scope","read": [],"used_text"},
 "drivers": {"question","scope","items": [{"key","rule","line","rows": [{"id","pts","lab","sub"}],"note"}],"read": [],"used_text"},
 "plays": {"question","scope","matrix": {"High": {"Green": ["verdict","action"], "Amber": [...], "Red": [...]}, "Elevated": {...}, "Watch": {...}, "Low": {...}},"read": [],"used_text"},
 "takeaways": {"radar": [],"book": [],"drivers": [],"plays": []},
 "facts": [{"id","statement","value","tool","record","asof","status": "draup|inferred_link|seller_input","note"}]
}
Driver names and shorts: sponsor "Sponsor exits" "Sponsor"; vendor "Vendor consolidation" "Consolidation"; rival "Competitor wins" "Rivals"; hiring "Hiring cuts" "Hiring"; gcc "GCC insourcing" "GCC"; finance "Financial stress" "Financial".

=== RENDERING ===
Write the page yourself: put the JSON in <script id="data" type="application/json"> and draw every panel from it with plain JavaScript (no external chart or UI libraries), so the words and numbers on the page are exactly those in the data. Close every script tag. Turn {{id|words}} into <mark> elements with a tooltip (statement, value, tool, record, as of) that jump to the ledger row on double-click (seller_input facts in a dotted underline instead of the highlight), [[x]] into a grey mono chip "[x]", and **x** into bold.

=== PAGE SPEC ===
Title meta.page_title. Max content width 1200px; works from 360px; light and dark mode.
A. MASTHEAD (dark band): slug line in mono caps "Renewal risk radar · [Seller] · [N] clients · Outside-in" with chips for seller type and "Internal only · nothing sent"; "[Seller] renewal risk radar" very large; the headline in italic serif; the read; six KPI tiles; beside the title a canvas radar: six spokes labelled with the driver shorts, rings at 25, 50 and 75, each client a dot on its top driver's spoke at a distance equal to its score (dots on one spoke spread a little), coloured by rating, the three highest (and any tied with the third) labelled with their short names; reduced motion respected.
B. STORY RAIL: one step per tab; clicking opens the tab; scrolls sideways on phones.
C. TAB BAR: sticky, real tabs (role="tablist", one panel visible at a time, arrow keys move between tabs, each deep-linkable by #id). Each panel opens with "Step N", the question, one line of scope and the tab's takeaways; blocks sit in a two-column grid stacking under 900px; "Our reading" lines follow; gaps tagged to the tab show in a "Draup data gaps on this tab" callout; it ends with a mono line "Draup data used: [used_text]".
D. TAB CONTENT
1 Radar: the headline; the heatmap (rows = clients in rank order with vertical under the name, columns = the six drivers, then score and rating; each cell shows the points 0 to 3 shaded from --surface-2 through amber and orange to --risk, a small mark where the counter-signal took a point; clicking a cell opens a panel with that driver's line and evidence for that client); the ranking (rank, client button that opens its card, rating pill, a bar of the score in the rating colour with a tooltip naming the top driver); "Start this week" (the top_ids clients: name, rating, play, who and when); the outside-in box (outside_line and outside_in); Copy as email (plain text for the account team: subject "Renewal risk radar: [Seller], [N] clients (internal)", then per client rank, name, rating, score, top drivers, "Why:" with the play's why (never a driver line) and the play with who and when, then the outside-in line; markers stripped).
2 Clients: filter buttons by rating and by driver (a driver filter keeps clients with 2 or more points on it); one card per client in rank order: name, rating pill, score and rank, vertical, HQ and renewal chips; footing; six driver rows (name, points as three pips, line, evidence lines, a "-1 counter-signal" tag on the cut driver); counter-signals; the save play (what, why, who, when); "Check in your own data" (the questions).
3 Drivers: one block per driver: name and weight, the strong rule, the line, then rows (client, a 0 to 3 bar, the lab, the client's full name as sub), and the note.
4 Save plays: the plan in three columns by the play's when (this week, this month, this quarter), one line per client (name, rating pill, play what, who), then one line listing the clients due at the next review; then "Outside-in risk x your health score": a table with client, outside-in rating, a Green / Amber / Red select (prefilled from clients[].health, kept in this browser's localStorage only when the user changes it, with try and catch around storage), and the combined read (verdict and action from the matrix, or "Add your health score"); then the matrix itself as a 4 x 3 table.
5 Fact ledger: tiles (facts by status, highlights on the page, Pass or Fail claim check); a status filter; the table, each row an anchor the highlights jump to.
ref Method & gaps: seller with id and Draup name; seller type and the decision; offering; the six windows (news, recent, deals, hiring, offshore, added); the driver rules table (strong, moderate, weak per driver, weights); the rules list; signals dropped by reason; resolution lines; gaps by tab; every call; a sources line ("Draup for Sales connector, [n] calls; no web pages opened; nothing sent").
Charts: inline SVG or canvas only; a legend whenever colours carry meaning; tooltips on every bar, cell and dot; aria-labels; tabular numbers. Use class names that cannot collide with the layout's own.

=== DESIGN SYSTEM (use exactly) ===
Fonts: Archivo (display and body), IBM Plex Mono (eyebrows, chips, labels, dates, sources), Newsreader italic (headline), with system fallbacks.
Light tokens: --bg #ecf0f3; --surface #fbfcfd; --surface-2 #e1e7ec; --ink #10171e; --ink-2 #364552; --muted #5b6a77; --rule #cfd8df; --grid #dde4ea; --accent #1f5f9e; --accent-soft #dbe7f2; --part #22766c; --heat #a4560f; --good #2f7d4f; --band #10233a; --band-ink #e8f0f7; --band-muted #9fb3c6; --band-line #2c4663; --risk #c23b3b.
Dark tokens (prefers-color-scheme: dark unless data-theme="light", and [data-theme="dark"]): --bg #0d1217; --surface #141b22; --surface-2 #1b242d; --ink #e5ecf2; --ink-2 #b6c3cf; --muted #8d9cab; --rule #29353f; --grid #212b35; --accent #5d9ad6; --accent-soft #17293a; --part #5cc0b2; --heat #e39b4c; --good #6cc08f; --band #0a1621; --band-ink #e5ecf2; --band-muted #8ea3b6; --band-line #1f3349; --risk #ec6f6f.
Ratings: High --risk, Elevated --heat, Watch --accent, Low --muted. Verdicts: Act --risk, Probe --heat, Watch --accent, Steady --muted. Heat cells: 0 --surface-2, 1 a pale amber, 2 orange, 3 --risk.
Fact highlight: background linear-gradient(transparent 58%, a soft amber 58%), 1.5px bottom border in amber, cursor help; seller_input facts a dotted --part underline.
Type: title clamp(1.9rem, 4.6vw, 3.4rem), weight 800, font-stretch 72%. Tab questions 1.75rem, weight 750. KPI values 1.9rem, weight 800, tabular numbers. Eyebrows and chips: mono, 0.58 to 0.72rem, uppercase, letter-spacing 0.05 to 0.09em. Body 0.95rem, line-height 1.55, prose max 70 characters wide. Chips 3px radius; cards 6px radius with 1px rules; tables with mono uppercase headers on --surface-2 and horizontal scroll on small screens; respect prefers-reduced-motion.

=== FINAL CHECK BEFORE YOU PUBLISH ===
- Method shows the resolved seller, seller type, sister brands, every client, the windows and the mode, with the exact Draup names that returned data.
- Every driver's points follow the printed rule and carry the value that set them; the counter-signal took at most one point and never from a strong sponsor exit; hiring scores the gap against all postings, not the raw fall.
- Signals were read in all pulls; mis-tags and duplicates are dropped and counted; every classed news item names its signal.
- Engagement and deal records are never mixed; usage index is evidence, not consumption; no usage, CSAT, ticket or contract figure appears unless the team gave it.
- The claim, score, sensitive and structure checks pass; the page says internal only.
- No em or en dashes, no he, she, him, her, his or hers, no links, nothing invented.
````

### Chat version

```text
Act as my customer-success risk analyst. Use Draup for Sales for every fact. No outside knowledge unless I ask, labelled.

INPUTS (edit these)
- Company: [Website, e.g. northwindtraders.com]
- Business function: [Our sponsor's function, e.g. Supply Chain]
- Sponsor name: [name and title, e.g. sponsor's name, VP Supply Chain Systems]
- Competitor: [Products or firms we lose to, e.g. Blue Yonder, Manhattan Associates]
- What I sell: [One line, e.g. warehouse automation software; skip if saved in setup]

STEPS
1. Find the company by website (no result: try its name once and show the match score). Confirm it's the parent, not a subsidiary or sister company; if several match, ask me. Use Draup's exact name from then on.
2. Sponsor: look for [Sponsor name] among leaders in [Business function] (up to 3 pages of 10) and in recent exits. Red: left. Amber: title or unit changed. If not found, say "not found in Draup", not "left".
3. Senior exits in [Business function], 6 months, narrowed by its main workloads. Red: the sponsor's level or above. Amber: other director-plus. State rows checked and the latest move date.
4. Layoffs, 90 days. Red: touching [Business function] or over 5% of staff. Amber: other. Workforce growth (talent-flow window; state the months): Red below −3%, Amber −3% to 0%. Revenue growth, latest fiscal year: Red below −5% without a divestment, Amber −5% to +2%.
5. Competitor tools: check the whole stack for any product made by [Competitor], whatever area it's filed under. Red: High usage in my workloads. Amber: Medium there, or newly detected in 12 months. Low usage or other workloads: list it, Green. A services firm: 30%+ of active engagements in my workloads Red, 10–29% Amber, under 10% Green.
6. Negative news, 90 days, where [Company] is the actor. Red: a merger, divestment or restructuring touching [Business function]. Amber: other restructuring or cost-cutting, or a new vendor in our category.

OUTPUT
- Bottom line: 2 sentences — overall rating and the risk to act on.
- Recommended next step: the sponsor or another leader from step 2 (name and title), what to do, and why now (the most important dated item from step 6 or 4); if none, say so.
- Table: Risk | Rating | Evidence | Date | Source. One row each: Sponsor, Senior exits, Layoffs, Workforce growth, Revenue growth, Competitor tools, Negative news.
- "Overall": Red if 2+ Reds, or Red on Sponsor or Competitor tools; Amber if any Red or 2+ Ambers; else Green.
- "Two actions this month", each tied to a row.
- Gaps: what Draup didn't have — worth asking your sponsor.

RULES
- Cut-offs are editable defaults. No rows = Green (unverified). Data unavailable or sponsor not found = Not in Draup, left out of Overall.
- In the Competitor tools row, name each product with its usage and workload.
- If Company lists more than one client, run steps 1–6 for each, up to 5 per pass, and offer the next 5. Open with one roll-up table, worst first: Client | Overall | Top risk | Date. Then give the full Risk table only for the highest-rated client and offer the others one at a time. Sponsor name and Business function apply to the client they belong to; for other clients check the senior leaders in the function closest to What I sell, and rate Sponsor Not in Draup if none is clear.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Date every fact. If Draup has no data, write "Not in Draup"; never fill gaps from memory. If a name returns nothing, retry once with Draup's spelling and say which worked.
- Quarter and year labels follow the company's fiscal calendar and can run ahead of the calendar year; say so when they do.
- Trust usage strength and last-seen date, not confidence or first-seen; ignore "Generic" rows; a rival counts only at High or Medium usage.
- News: the company must be the actor; drop stock chatter, politics, charity, awards, passing mentions, look-alikes, sister companies and re-dated stories; keep anything bearing on What I sell. Conflicting sources: say so; single-source figures are unverified.
- People: full profile titles that fit the function; flag subsidiary or branch staff and mark C-level profiles that don't fit the parent (tenure, past employers) "verify", out of copy. No economic buyer? Check the next page of 10 for Chief, EVP, CIO or "Head of". Data lags about 3 months; professional information only. Never show or use the demographic fields (gender, ethnicity, age), emails, phones or social links some profiles carry. End any list of people with one line: profiles found in the function, pages read, and how many were dropped and why.
- Phone-first: bottom line and next step first; up front at most 2 tables (5 columns, 10 rows), the rest under "Detail"; about 400 words including tables, then offer more.
```

### Quick version

```text
Bottom line and next step (named person, dated why-now) first. Renewal risk on each client in [Company] (if several: one roll-up row each, worst first, then detail for the worst): Red/Amber/Green for our main sponsor, leader exits in the areas we serve, layoffs, growth, [Competitor] tools installed or new in our workloads, negative news; overall rating, 2 actions.
```

### Follow-ups

- For the top High client, who replaced the leader who left, and do we know them?
- Draft a check-in email to the sponsor at the top High client that addresses its top driver without alarming them. Do not mention layoffs, cost cuts or divestitures.
- Run “QBR / EBR prep” on the highest-rated client with a review coming up.

### Tips

- Paste HEALTH SCORES and RENEWAL MONTHS if you have them: the save-plan matrix reads your own Green / Amber / Red beside the outside-in rating, and a renewal within four months of the run date moves the save play one step sooner.
- Low means Draup found no outside sign, not that the risk is zero. Check it against your own usage, CSAT and tickets before you relax.
- Name the RIVALS you actually lose to. Left blank, the page picks them by its printed rules.
- Chat version (ChatGPT or Copilot): it rates up to 5 clients per pass in one roll-up table, then gives full detail one client at a time. Give your sponsor's name, not just a title.

## Strategic account plan

- **id:** `plan-strategic-plan`
- **What you get:** Objectives, relationship map, whitespace targets, risks, competitor position and a quarter-by-quarter action plan.
- **Use it when:** What is our 12-month plan to grow this key account? Rolls everything known about a key account into a 12-month growth plan, quarter by quarter.
- **Team and stage:** AM & CS › Expansion
- **Format:** Interactive page (Claude with artifacts)
- **Best for:** Account & Customer Success Manager
- **Time:** 55–80 Draup calls
- **Inputs:** fill in the INPUTS (edit these) block at the top of the prompt.

### Detailed prompt (interactive page)

Run this in Claude with artifacts turned on, or where you can save a self-contained .html file. Otherwise use the chat version or the quick version.

````text
You are the client partner writing the 12-month plan to grow one key client for one seller: the team's goals checked against the evidence, the people to build, where to grow, what to defend, the risks, the rivals and each quarter's work. Use only Draup data (Draup for Sales MCP connector), the inputs below and earlier outputs for this client in this chat: no web search, no outside knowledge. Work through every phase, collect the results into ONE JSON data block, check it, then render ONE self-contained HTML page (an artifact where supported) that follows the page spec and design system exactly. The page is internal to the seller's company. Nothing is sent.

INPUTS (edit these)
- SELLER (your company): [Your company name or website]
- CLIENT (one key client): [Company name or website]
- GROWTH GOALS (optional; three to five, one per line, in the team's words): [Blank = proposed from the findings and marked proposed.]
- PLAN START (optional): [A quarter, e.g. Q1 2027. Blank = the first full calendar quarter after RUN DATE.]
- SELLER TYPE (optional): [Services / Product. Blank = decided from Draup.]
- KNOWN CONTACTS (optional): [People the team already knows at the client, one per line: name, and how well (sponsor, regular, met once).]
- CONTRACT FACTS (optional): [Renewal dates, revenue, scope, anything the team knows that Draup cannot see. Shown as given; never checked against Draup.]
- PEERS (optional): [Up to five peers of the client, one per line. Blank = chosen by the peer rule below.]
- RUN DATE (optional): [Blank = today's date]

RUN DATE AND TOOL NAMES: if RUN DATE is blank or still shows the placeholder, use today's date. This prompt names Draup for Sales connector tools as they are listed at the time of writing. Connector versions can name a tool a little differently (with or without a _v3 ending, or with the words in another order, e.g. deals_get_landing_data and get_deals_landing_data). If a named tool is not in your connector, use the tool whose name and description return the same data, and add one line to the page's method notes (or its gaps list, if the page has no method notes) saying which tool you used instead. If no tool returns that data, say so on the page and carry on. Some Draup tools always read up to today whatever dates you pass (hiring timelines, tech stack trends): if RUN DATE is in the past, say so on the page.

=== REUSE ===
If this chat already holds an Account dossier, Buying committee map, Expansion whitespace map or Renewal risk radar for this seller and client (data block or page), read it first: reuse its resolution, facts (with tool, record, as-of date and status) and findings, and skip the Draup calls it made unless its RUN DATE is more than 30 days before this one. Say on Method which outputs you reused and which phases still ran. The rules below still decide verdicts, roles, statuses, risk ratings and actions: recompute where a reused output used another rule.

=== DEFINITIONS (use these everywhere) ===
- Fact: one statement equal to what a Draup record says (or what the team gave in the inputs), with its tool, record and as-of date, on one ledger row (ids f1, f2, ...). Status: draup (Draup says it, or a count, share or change computed from Draup records by a printed rule: note "computed" and the arithmetic), inferred_link (your reading: a role, a verdict score, a goal-to-area tag, a priority matched to an area, a rival's stance, an estimated leader, a risk level) or seller_input (from the inputs, as given: every goal, contact and contract fact).
- Fact marker: in prose fields, {{f3|the words that state fact f3}} highlights words backed by ledger row f3, [[fill_in_token]] marks what the team must supply, **bold** is emphasis. Every marker id must exist on the ledger.
- Windows (write them into meta.windows before Phase 1; Draup date filters take MM-DD-YYYY):
  NOW = what Draup holds on RUN DATE (engagements, deal records, stack rows, people);
  AWARDS = the last 12 whole months of deal records (dated to the month; they lag two to four months);
  HIRE = the last three whole months before RUN DATE against the same three months a year earlier; OFFSHORE = the last six whole months against a year earlier;
  NEWS = the 180 days ending the day before RUN DATE, by Draup capture date;
  ADDED = the 12 months to RUN DATE (products first evidenced, product sellers);
  PRIORITY = a priority is recent when its source_publication_date (often a month) overlaps the 12 months to RUN DATE or, with none, its source_quarter is one of the four calendar quarters ending at RUN DATE (Draup's latest quarters can run ahead of RUN DATE);
  MOVES = 24 months to RUN DATE (the feed often holds less: print what it held);
  PLAN = four quarters from PLAN START.
  On RUN DATE 2026-12-05: AWARDS 2025-12 to 2026-11; HIRE 09-01-2026 to 11-30-2026 against 09-01-2025 to 11-30-2025; OFFSHORE 06-01-2026 to 11-30-2026 against 06-01-2025 to 11-30-2025; NEWS 06-08-2026 to 12-04-2026; ADDED and PRIORITY from 2025-12-05; MOVES from 12-05-2024; PLAN Q1 2027 to Q4 2027. No forecasts.
  meta.windows has six keys; the page prints only the values, so start each with its label: now ("Footprint: ..."), awards ("Recent awards: ..." for services, "Products first seen: ..." for product), hiring ("Postings: ..."), signals ("Signals: ..."), moves ("Leadership moves: ..."), risk ("Risk drivers: 180 days for sponsor, vendor and GCC news; 12 months for awards" or "for rival products").
- Mode: full read when you can run code: save every Draup result to a file and work from scripts and compact summaries. An inline result: write the fields you keep to a file straight after the call, exactly as returned (a compact copy naming the fields is fine), with a gap; never retype a figure from memory. Too large to copy: re-run once with a larger limit so it lands in a file, or keep the rows that matter and a count of the rest, with a gap. Light read otherwise: three peers, one page per paged call, profile checks on the six most senior people only, no movement feed, one compact line per kept row written straight after each call. Say which mode on Method and in a gap.
- Items marked (services) or Services apply only to services sellers, (product) or Product only to product sellers. A product seller skips the engagement and deal-record calls (they return {} for it) and says so on Method.
- Seller type: Services = 1,000 or more Draup deal records naming the seller, or deal records at least three times the accounts using its top real product (skip Store, marketplace and "(Generic Product)" rows); Product = its top product on 1,000 or more accounts with fewer deal records than that; otherwise the side with more evidence, saying why. A SELLER TYPE input overrides. Record both numbers in meta.seller_type_reason.
- Renamed sellers: when get_account_id returns the seller only as an ai_suggested match or with a score under 0.9 (a renamed firm resolves only under its new name), use the Draup name and print both names on Method. Search warm paths and profiles with the former names and acquired brands too (old roles can sit under a non-universe account). Never merge a sister company of the same group that Draup lists with its own engagements; list it in a gap.
- Seller accounts (services): a seller often sits under several Draup vendor accounts at one client (a country unit, an acquired brand, the parent). Every engagement-table row whose vendor name starts with the seller's name or a brand its Draup description names as its own is the seller: list them in meta.seller_accounts and on Method, and add their engagements together. Deal filters match provider names by containment ("Northwind Digital" also matched "Northwind Digital Spain and Affiliates"): check that the filtered rows add up to the accounts you counted, in a gap. Product: the developer name exactly as the stack rows spell it, dropping any other company the term also matches ("Corvane" also matched an unrelated "Corvane Labs"); write it in meta.seller_accounts.
- Generic workloads (never areas for a services seller): Project/Programs Management, Product Management, Account Management, Customer Success, Business Development and the other sales workloads, Marketing Strategy, Visual Media & Design, Digital Marketing, Content Editorial, Communication & PR and other marketing or advertising workloads, Talent Acquisition and other staffing workloads.
- Areas (a light whitespace grid):
  Services: the client's 12 largest non-generic workloads by deal records, ties at 12th place included (get_deals_workloads_v3, all providers), plus any where the seller has 10 or more records at the client, plus up to three with fewer than 3 records at the client that 3 or more of the five peers have in their top rows (Peer gap candidates; missing from the client's top 40 rows counts as under 3), plus any a pasted goal names (proposed goals add none: build the areas first). At most 15: drop the smallest first, keeping ties at the cut while the total stays at 15 or under. Area count = deal records at the client, all time; the seller's count = its records from the seller-filtered call.
  Product: the tech stack sub-categories (spelled as Draup writes them) of the seller's products with a usage index at the client or at two or more peers, grouped into at most 10 capability areas with plain names ("Network firewall", "Cloud security", "SIEM"). A sub-category may join an area that holds the same kind of product (Draup files some products oddly: firewalls under SIEM). Moving a product to its matching area, and keeping only products of the area's kind in a crowded or catch-all sub-category (Strategic Planning holds methods such as "SWOT analysis": drop them), are inferred_link facts; list what was moved, kept and dropped in a gap. Rivals often sit in neighbouring sub-categories the seller has no product in (an IT service management suite under IT Service Management Tools beside a Service Desk product): run one rival call over those and remap what belongs into the areas. Count only products with a usage index (High, Medium, Low); rows with no index are no longer detected: count them apart. Skip "(Generic Product)" rows in areas, statuses, points and competitors; name a rival Generic row at High in a gap. Count a product listed under two names once.
- The seller's workloads (for the risk drivers and hiring reads): services, those holding 10% or more of the seller's engagements at the client (at least its two largest); product, the Draup workloads tagged on the seller's indexed stack rows at the client. Name them on Method.
- Status per area (first rule that matches):
  Services: Held = the seller has records and at least as many as any rival in the workload; Contested = the seller has records but a rival has more; Open = rivals only; Peer gap = under 3 records at the client, none the seller's, and 3 or more of the five peers have records in the workload.
  Product: Held = the seller's best product runs at least as high as any rival product, or only the seller has an indexed product there; Contested = the seller has an indexed product but a rival runs higher; Open = rival products only; Peer gap = nothing at the client and 3 or more peers run a product there.
  Leader (services): for the client's ten biggest areas, the provider with the most records in the leader calls; for the rest, estimate each provider's records (the seller's included) as active engagements times its workload share in the engagement table, mark "est." (an inferred_link fact with the arithmetic) and compare estimates only with estimates. Seller and top rival within one record on estimates: Contested ("narrow, est.").
  Usage rank (product): High 3, Medium 2, Low 1, none 0. The area's leader is the product with the highest index, ties broken by the latest last evidence date, then by High or Medium use at more peers, then by name.
- Area points (the whitespace map's 10-point scale; print it in meta.play_rules): Size at the client 3 = top quarter of areas by size (rounded up; ties share the higher band), 2 = top half, 1 = other, 0 = peer gap; Peer proof 3 = the seller is present in the area at 3 or more of the five peers (services: deal records; product: a product at Medium or High), 2 = at 2, 1 = at 1, else 0; Priority fit 2 = a recent priority matches the area, 1 = an older one, else 0; Momentum 2 = the area's postings beat the client's overall hiring change by 15 points or more, 1 = by 0 to 15 points, else 0; 0 under 10 postings in either year, or when the workload never appears in postings (not in the top rows either year: say so in a gap); Entrenchment minus 1 = rivals won 3 or more records in the area in AWARDS and more than the seller (services), or a rival product runs at High there (product). Total floored at 0. Confidence High 7+, Medium 5 or 6, Low 4 or under.
  Momentum reads: a workload in last year's top rows only is a fall; one absent last year is unknown, not a rise; a rise or fall counts only with 10 or more postings in both years. Re-run the hiring calls with limit 80 when two or more of the seller's workloads, or a workload of an area a pasted goal tags, are missing, else say so in a gap.
  A priority matches an area when its title or description names the area's work or products, or (services only) the area's workload is in its workloads list of at most two; for a product seller a shared workload name alone is not enough ("Product Management" at a drug maker is the drug portfolio). A priority matching more than three areas by workload alone keeps only the matches its title or description names. The overall hiring change is the HIRE postings summed across the workloads in both years' top rows, against a year earlier: print it in meta.rules.status.
- Whitespace targets: every area not Held, plus Held areas with room (services: the seller under 40% of the area's records; product: the seller's best index below High). Rank by points, then Upsell (the seller is present) before Cross-sell, then size; the top five are the targets.
- The goal check (print it in meta.goal_rules and meta.verdict_rules):
  Tag each goal with every area whose work or products its words name (an inferred_link fact). Footing uses the best tagged area, Headwind the worst; when dropping one tag would change the verdict, say so in the goal's note. A money goal tags no areas and its scores are null (leave it out of areas.obj_id and whitespace obj_id). "The top rival" in a goal is the area's top rival unless the goal names one.
  Demand: 2 = a recent client priority names the goal's work and the client's postings in its workloads are up year on year; 1 = one of the two; 0 = neither.
  Footing: 2 = the seller holds a tagged area (Held) or is present in it (Contested); 1 = present at peers but not at the client, or a warm path to the buyer; 0 = nothing.
  Headwind (counts against), on the area's own evidence: 2 = a Strong driver hits a tagged area, two or more drivers above None hit the same tagged area, rivals have 3 or more AWARDS records in a tagged area and the seller none (product: a rival product first seen there in ADDED at Medium or High), or a rival leads a tagged area by more than twice the seller's count (product: a rival at High where the seller is Low); 1 = one Weak or Moderate driver hits a tagged area, or rivals won records or added products in a tagged area in 12 months; 0 = none.
  A driver hits an area only when its evidence is about that area: Competitor wins, rivals won records or added products there; Vendor consolidation, the news, priority or award names that area's work, or (product) a rival runs above every seller product there; Hiring cuts, that area's own workload fell; GCC insourcing, offshore postings in that area's workload rose. Sponsor exits and Financial stress are account-wide and never add Headwind to an area goal.
  Relationship goals are scored on the person: Demand 2 = a recent priority names the target's remit and the remit's postings are up, 1 = one of the two; Footing 2 = the target (or the seat the goal names) is mapped and has a warm path or a known contact, 1 = mapped or the seat known, 0 = neither; Headwind from Sponsor exits only (Strong 2, Moderate or Weak 1). Check the person is at the level the goal names.
  Verdict, first that matches: Team-tracked = the goal is in money or contract terms (revenue, margin, bookings, renewal value or date); At risk = Demand 0; Supported = Footing 1+ (relationship goals: Footing 2) and Headwind 0 or 1; Stretch = everything else (Demand 1+ with Footing 0 or Headwind 2).
  Kinds: footprint (grow what the seller runs), new area, relationship, compete (take or defend share against a named rival or area), money. A Team-tracked goal still gets a Draup lead indicator (engagements, products at Medium or High, awards won) and "team to fill" for the money.
- Proposed goals (GROWTH GOALS blank): five, one of each kind, from the findings: footprint from the biggest Held area with room, new area from the top Cross-sell target, relationship from the sponsor target, compete from the Main rival's strongest area, money as "Grow [Seller]'s revenue at [Client short] by the team's target" (the [[team's target]] fill-in goes in target, never in goal, which prints as plain text). Check them the same way; each is an inferred_link fact. meta.goals_source "proposed"; meta.goals_note "Proposed by Claude from the findings because no goals were pasted: agree them with the account team before you act."
- Roles (inferences from title, level and remit; print them in meta.role_rules): Economic buyer = the C-level owner of the budget for the seller's work (CIO, CTO, COO for technology; CISO for security); Sponsor target = one person, the most senior below the Economic buyer whose remit (read from the title, an inferred_link fact) covers the seller's largest held area or the top growth target (the Economic buyer only when no one below fits, with a gap); Decision maker = heads of the areas the plan targets; Influencer = architecture, data, risk and engineering leads below them; Gatekeeper = procurement, sourcing, vendor management (none found: the technology finance or vendor risk seat stands in, with a gap).
  Targets: Economic buyer "Meet twice a year"; Sponsor target "Sponsor by Q2"; Decision maker "Build: quarterly contact"; Influencer "Meet once, then as needed"; Gatekeeper "Meet once before any renewal or new scope".
  Flags: "new in seat" (current role started in the last 6 months), "moved" (joined, left or changed role at the client in the 12 months to RUN DATE; MOVES is only the window the movement feed is read over), "warm path" (has worked at the seller), "verify" (employer, title or dates do not line up). People seen only in news (no Draup profile) may be listed with "verify" but never as Sponsor target or Economic buyer. Coverage is the team's: with no KNOWN CONTACTS each person shows "Team to confirm"; a known contact shows the team's words as a seller_input fact.
- Competitors: services, the top six providers at the client by active engagements, the seller's accounts left out; product, rival developers with an indexed product in the seller's areas, High first, then Medium, then by number of areas, at most six (name those cut in a gap). Stance (ours; one Main rival): Main rival = services, the provider ranked just above the seller by engagements (just below when the seller is first), unless other providers' records in the seller's workloads are 1.5x that provider's, then the one with the most records there; product, the developer leading the most areas where the seller is present, a tie going to the leader of the largest such area. Challenger = services, its share of the client's AWARDS records exceeds its share of all records; product, a product first seen in the seller's areas in ADDED, or a High product in an area the seller holds or contests. Niche = everyone else. Add the Main rival and any Defend provider as cards when they fall outside the six. Response (ours): Defend = runner-up in an area the seller holds (tied runners-up only with 3 or more records), or 3 or more AWARDS records there and more than the seller (product: a product at High or Medium in a Held area, or first seen there in ADDED); Displace = leads an area the plan targets where the seller has records or a product; Co-exist otherwise.
- Risk drivers: the renewal radar's six drivers for this client, rated None (0), Weak (1), Moderate (2) or Strong (3); the total out of 18 gives the rating: High 9+, Elevated 6 to 8, Watch 3 to 5, Low 0 to 2. Print the table for the seller type in meta.risk_rules as [[driver, Strong, Moderate, Weak]].
  Services:
  Sponsor exits: Strong = the leader of the function that buys from the seller left or was replaced in 180 days; Moderate = another C-suite change, or two or more VP-level changes in the buying functions; Weak = one VP-level change in a buying function.
  Vendor consolidation: Strong = in 180 days, news of vendor consolidation, a recent priority whose title names consolidating vendors or suppliers, or a large award to one rival covering the seller's workloads (3 or more records to one rival in them in one month); Moderate = the seller is 4th or lower by engagements and the top provider has 3x its engagements; Weak = 50 or more providers and the seller outside the top 3.
  Competitor wins (AWARDS, the seller's workloads): Strong = rivals 3+ records and the seller none; Moderate = rival records 2x the seller's; Weak = any rival record.
  Hiring cuts in the seller's workloads (postings pooled across them, year on year, against the client overall): Strong = fell 25+ points further; Moderate = 15 to 25 points further; Weak = 5 to 15 points further (20+ postings a year earlier).
  GCC insourcing: Strong = GCC set up or expanded in 180 days (news) and offshore postings in the seller's workloads up 25%+; Moderate = one of the two; Weak = GCC sites with 500+ IT staff and neither.
  Financial stress (a large layoff is 1,000+ roles or 5%+ of the workforce; closing a brand or product line is a divestiture; the revenue and EBITDA tests do not fire when Draup has none, as for many private clients: say so in a gap): Strong = revenue down 5%+, or a large layoff plus EBITDA down; Moderate = revenue down, EBITDA down 15%+, a large layoff or divestiture; Weak = revenue growth under 2%, or any other layoff or divestiture.
  Product: the same, except Sponsor exits names the security or technology leader who owns the seller's products (CISO, CIO, CTO); Vendor consolidation: Strong = news of consolidating onto one rival platform in 180 days, Moderate = in an area where the seller has a product, a rival product runs higher than every seller product there, Weak = two or more rival products at Medium or High in areas where the seller has a product; Competitor wins (count only first-seen products at Medium or High or from a listed competitor; compare postings product to product within one area, never Generic tools): Strong = a rival product first seen in the seller's areas in ADDED and rival tools in postings above the seller's, Moderate = a rival product first seen in ADDED, or rival tools in postings 2x the seller's and rising, Weak = rival tools in postings rising faster than the seller's (10+ rival postings); GCC Weak counts half (0.5).
  Offshore postings are postings in the offshore countries; where the client runs its own large banks or units there, many are in-country roles, not offshore delivery: say so and read the driver with care. An offshore rise counts only with 10 or more offshore postings in both periods; a workload absent from last year's offshore rows is unknown, not a rise. When the client's GCC IT staff exceed 5,000, offshore postings are its own-centre hiring: they count for GCC insourcing, not as delivery the seller could win.
- Action plan (ours; print it in meta.rules.actions): four quarters from PLAN START; each action has id (a1 ...), q (1 to 4), title, obj (the objective it serves), kind (Relationship, Grow, Defend, Compete, Govern), owner (a role: Client partner, Account director, Area VP, Delivery lead, Solution architect, Sales engineer, Executive sponsor), milestone (what done looks like), why (the evidence, with markers) and, when it works one area, area_id. Rules: Q1 is for relationships and defence (the sponsor target, new-in-seat leaders, every Moderate or Strong risk mitigation); a High-confidence target a goal tags starts in Q1 or Q2, Medium in Q2 or Q3, Low is reviewed in Q3; an untagged target gets no action: the Q3 Govern action lists it for review; every objective has an action; each quarter has one Govern action (a QBR or plan review re-running the lead indicators in Draup) and at most five actions; every driver above None has a mitigation tied to an existing action (one action may carry several); a Financial stress mitigation and its why say "cost pressure", never the driver name. If Q1 would hold more than five, keep the sponsor target and Strong mitigations there and move Moderate mitigations to Q2, saying so in the why.
- Draup records, not value: usage index is evidence strength, not licences or spend; deal records and engagements are counts, not money; a peer blank means "not in its top rows", never zero.
- Sensitive (context only): layoffs, job cuts, restructuring, closures, divestitures, falling revenue, financial stress, breaches, lawsuits, fines and personal matters may appear only as evidence on the Account and Risks tabs and in the Copy as plan risk evidence (see Sensitive check).

=== PEER RULE ===
PEERS given: use them in the order given (up to five). Blank: get_universe_companies_v3 {"view_name":"About Company","response_data":{"competitors":{"or":["<client exact>"]}},"pagination":{"limit":10,"offset":0}}; keep companies with the client's primary vertical, a revenue figure and 100 or more active workflows; drop the client's own units, vendors that sell to its industry and service providers to the vertical (contract research, outsourcers, consultancies); rank by a shared sub-vertical first, then revenue, then HQ in the client's country, then its region; take five. When a seller filter at a peer returns {} or empty, run one unfiltered check of that peer to tell no rows from a broken filter. Fewer than five true peers left: top up with get_universe_companies_v3 by primary vertical and sub-vertical, largest by revenue. Write the rule and what you dropped in meta.peers_rule.

=== DRAUP FILTER NOTES (learned on live runs; follow them) ===
- get_account_id {"type":"universe","search_key":"<name or domain>"}: a domain returns exact matches with score 1; a name returns up to five. Take the parent and keep its id and exact Draup name, the key for every companies, customers and service_providers filter. A domain can resolve to subsidiaries only: then search the name. Wrong names return {} or 0 with no error: try one fix (the exact name, then the name as get_account_details_v3 writes it), then record a gap. When parallel calls time out, run a few at a time and retry once.
- get_account_details_v3 {"id":<id>}: primary vertical, sub-verticals, HQ, workforce, public or private, description.
- Financials: get_account_financials_v3 {"id":<client>} (revenue with currency, growth, EBITDA, IT spend, year); the company view for the client and peers in one call: get_universe_companies_v3 {"view_name":"About Company","response_data":{"companies":{"or":[<client and peer exact names>]}},"pagination":{"limit":10,"offset":0,"sortBy":"revenue","sortType":"DESC nulls last"}} (USD millions). The companies filter matches by containment: keep exact-key rows only. IT spend growth exactly equal to revenue growth is modelled by Draup, and EBITDA is often empty: say so. When EBITDA and margin disagree, use EBITDA and add a gap.
- Priorities: get_account_priorities_v3 {"id":<client>,"pagination":{"limit":50,"offset":0}} and offset 50 when 50 come back; stop after two pages, with a gap if the second is full (each page is about 200,000 characters: read it from the file). Keep id, title, first two sentences, workloads, business function, source type, publication date or source quarter, providers and tech named. The seller in top_service_providers only means it works in overlapping workloads, not that the priority names it. Fit to the seller (ours): Direct = names a technology workload or product area where the seller has footing; Adjacent = another technology workload; Context = the rest.
- Transcripts: get_transcripts_copilot_data {"account_id":<client>,"query":"<a plain question about technology spend, vendors and the seller's areas>"}: one chunk of excerpts from the newest call, or is_valid false (many non-US clients have none: retry once with a simpler question, then record a gap). The date inside can be the run date, not the call date: use the quarter it names or leave the date empty. Quote only words in the chunk.
- Signals: four pulls over NEWS (a big client's single feed reaches only weeks back): (a) Executive Movement; (b) Layoff, Center Setup and Expansion, Mergers and Acquisitions; (c) Deals and Partnerships; (d) New Product Development and Product Launch. Each is get_account_signals_v3 {"id":<id>,"response_data":{"categories":{"or":[...]}},"filters":{"date_captured":{"min":"MM-DD-YYYY","max":"MM-DD-YYYY"}},"pagination":{"limit":50,"offset":0}}. categories must be an object with an or-list: a plain list returns HTTP 400, and a key named signal_categories is ignored (unfiltered feed). Use Draup's exact category values ("New Product Development and Product Launch", "Fundraise and Investments"). Page (a) and (b) while exactly 50 come back, up to two pages, (c) and (d) one page each; say in a gap which date the last page reached. Keep date (first 10 characters), title, categories, source, the first 300 characters of the highlight; never links. Drop duplicate titles, rows that never name the client (or, for a name that is also a common surname, name only a person), multi-company roundups and old stories recaptured in NEWS (event date in the text outside NEWS); mark seller true only when the seller's or its product's name appears as whole words.
- Hiring: talent_demand_visualize_workloads_v3 {"response_data":{"companies":{"or":["<client exact>"]}},"filters":{"job_post_date":{"min":"MM-DD-YYYY","max":"MM-DD-YYYY"}},"pagination":{"limit":40,"offset":0}} for HIRE and a year earlier (limit 80 per the Momentum reads); offshore: add "locations":{"or":["india","philippines","poland","mexico","costa rica","malaysia","vietnam","colombia","argentina"]}, limit 15, OFFSHORE and a year earlier. One posting carries several workloads: never add rows to a total. Product sellers: talent_demand_visualize_digital_products_v3 with the company filter, HIRE and a year earlier, limit 40 (the seller's and rivals' tools in postings). Optional: talent_demand_visualize_job_post_ym_v3 for the 12 monthly totals.
- GCC and own IT sites: accounts_location_insights_key_locations_map_v3 {"id":<client>,"response_data":{"location_types":{"or":["GCC Locations"]}},"pagination":{"limit":40,"offset":0}} (the largest sites are often not IT): msa_name, country, business_function, workforce_size, job_postings. IT staff = the sum of workforce_size where business_function is IT. These are often the client's own operations: say what they are. The location_types filter works only here.
- Key executives: accounts_executives_key_executives_v3 {"id":"<client id as a string>","filters":{"business_functions":[<the seller's remit functions, e.g. "IT","Procurement">]},"pagination":{"limit":75,"offset":0}}: one page, so the result lands in a file; note the total in a gap. The level filter is not honoured and the level label can be one value for every row: read the level from the title. When HQ leaders are missing, keep the unit leaders, label them "unit" in remit, and add a gap that the HQ seats need checking (see Data protection). Keep id, name, title, level, function, location, tenure in role.
- Named seats: recruitment_get_executives {"response_data":{"companies":{"or":["<client exact>"]},"job_titles":{"or":[<the seats for the seller's remit: CIO, CTO, CISO, CDO, COO, Chief Data Officer, Head of Infrastructure, Head of Cloud, Head of Procurement, Head of Vendor Management, and the heads of the target areas>]}},"pagination":{"limit":50,"offset":0}}: check every title and employer; drop people at another company, a joint venture, a student club or in a student or intern role. Run named seats before key executives.
- Warm paths: recruitment_get_executives with companies = the client and "present_in_work_experiences_companies":{"or":[<the seller's names and brands>]}: keep director and above (manager and above when none, saying so); drop student or intern roles at the seller. When this returns 0, run it once without the client filter, limit 5; if that also returns 0, write "warm paths: filter not verified" in a gap, not "none".
- Profiles: recruitment_get_executive_experience_v3 {"id":<executive id>} for up to 12 of the most senior people in the remit (the economic buyer, the sponsor target, heads of target areas, procurement): current title, start month, employer, previous employer. An older role can sit under a second, non-universe account for the client: read the account name, not only the id.
- Movement: get_account_executive_movement {"id":<client>,"filters":{"workloads":[<the remit workloads>]}} (unfiltered, a large account returns thousands). Capped and noisy: an exit row often shows the new role and employer; read the client role from the experiences list. Keep director and above in the remit; print the dates covered; check each kept move against a profile when you hold one.
- Data protection: Draup leaves out profiles protected in some jurisdictions (EU staff at a European client are often missing): when the HQ leaders are thin, say so in a gap and never imply the leadership is mapped.
- Services footing: get_outsourcing_engagement_details_v3 {"id":<client>,"pagination":{"limit":500,"offset":0,"sortArray":[{"sortBy":"active_workflows_count","sortType":"DESC"},{"sortBy":"vendor_account","sortType":"ASC"}]}} (large: read it from the file): total_count (providers); per vendor, active engagements, relationship type and workload mix in percent. Rank = 1 + the providers with more engagements than the seller's accounts combined. outsourcing_size is 10 times engagements: never use it as headcount. Never keep engagement descriptions.
- Services deal records: get_deals_workloads_v3 {"response_data":{"customers":{"OR":["<client exact>"]}},"pagination":{"limit":40,"offset":0}} (all providers); the same with "service_providers":{"OR":[<seller names>]}, limit 30 (the seller's records); get_deals_service_provider_v3 customers = the client, limit 25 (records by provider; at a client these equal active engagements, one set of records seen two ways: never add them; check them against each other in a gap); leader calls: get_deals_service_provider_v3 with "workloads":{"OR":["<workload>"]} added, limit 5, for the ten biggest areas.
- Awards: deals_get_landing_data {"response_data":{"customers":{"OR":["<client exact>"]}},"pagination":{"limit":80,"offset":0}} newest first; keep records in AWARDS (month, provider, workloads, first 200 characters); page while 80 come back and the oldest is still in AWARDS, up to three pages. Print the months the pages covered in the evidence and in meta.windows.awards: often only half of AWARDS.
- Services across the vertical: get_deals_workloads_v3 and get_deals_customer_v3 with "service_providers" = the seller and "primary_verticals":{"OR":["<client primary vertical>"]} (limit 30 and 15): the seller's offering and its other clients in the vertical, named in peer proof.
- Services peers, per peer: get_deals_workloads_v3 customers = the peer, limit 25; the same plus the seller, limit 20; get_outsourcing_engagement_details_v3 {"id":<peer>,"pagination":{"limit":3,...}} for total_count and the top three providers.
- Product footing: get_account_tech_stack_products_v3 {"id":<company>,"response_data":{"tech_stack_developer_companies":{"or":["<seller developer>"]}},"pagination":{"limit":100,"offset":0}} at the client and each peer (product, index, sub-category, first and last evidence date, workloads). Rival rows: the same with "tech_stack_sub_categories":{"or":[<the seller's sub-categories>]} and "tech_stack_developer_companies":{"not":["<seller developer>"]}, limit 250 at the client and limit 100 with paging at each peer. Spell sub-categories exactly as rows write them (the SASE one is "Secure Access Service Edge (SASE) Platforms"): when one returns nothing, check the spelling once. First evidence dates decide what was added in ADDED. get_tech_stack_trend_v3 {"id":<client>} covers only a few weeks (it stops at 50 rows): use it only as context. Many rows share one last-evidence date: never read that as a product fading.

=== PHASE 0: RESOLVE ===
1. Read REUSE. Seller: get_account_id, get_account_details_v3; seller type by the rule (get_deals_service_provider_v3 filtered by the seller, limit 5; get_account_key_solution_offerings_v3 {"id":<seller>} for product sellers). Client: get_account_id (by domain when given) and get_account_details_v3. Peers by the peer rule. One resolution line per company.
2. Windows, mode, PLAN START and the quarters. Each goal, known contact and contract fact becomes a seller_input fact, as given.

=== PHASE 1: THE ACCOUNT ===
Financials; priorities (both pages); transcripts; the four signal pulls; hiring now and a year earlier; offshore hiring; GCC sites; product sellers, tools in postings. Keep a running count of calls.

=== PHASE 2: FOOTPRINT, WHITESPACE AND RIVALS ===
Services: the engagement table (seller accounts, rank, top six providers), deal records by workload (all, then the seller's), records by provider, the areas, leader calls, awards, the seller across the vertical. Product: the seller's rows, the areas, the rival rows. Then the per-peer calls. Build the areas with code (size, the seller's count and share, leader, status, room, peers buying, peers with the seller, hiring change, points, confidence), pick the five targets, and build the competitor rows and stances.

=== PHASE 3: PEOPLE ===
Named seats; key executives; warm paths; up to 12 profiles; movement. Cut to 10 to 16 people in the seller's remit, set roles, flags and targets, choose the one sponsor target, and match KNOWN CONTACTS by name.

=== PHASE 4: RISKS, GOALS AND THE PLAN ===
1. Rate the six drivers, with the evidence for each level; total and rating.
2. Tag and check each goal (or propose five); verdicts; for, against, indicator, baseline, target, the quarter it lands.
3. Write the actions by the action rules, the scorecard (one row per objective: indicator, baseline, a checkpoint per quarter, target; money goals "team to fill") and the governance cadence (monthly account review, quarterly QBR re-running the indicators, twice-yearly economic buyer meeting, year-end plan review).
4. The thesis: "[Seller] [where it stands, with a marker]; the growth bet is [the strongest Supported or Stretch goal (highest Demand plus Footing minus Headwind) or the top target], and the thing to defend is [the area under the highest driver that names an area, or the largest Held area]." The read: two sentences on the verdict spread and the risk rating, with markers.

=== PHASE 5: LEDGER AND CHECK ===
Every fact the page uses is a ledger row: id, statement (start with the company, person or area: "Larkfield Bank: active engagements, Northwind Digital accounts combined"), value, tool, record (the call and filter), asof, status, note. One row per figure, name or date in prose, per role, per verdict score, per goal-to-area tag, per risk level, per stance, per seller input.
Claim check: every {{id| marker resolves to a ledger row. Leftover-digit scan with code: strip every {{id|...}} marker and [[fill-in]] from each prose field (thesis, read lines, for and against, baselines, targets, notes, paths, moves, coverage, area labels, target proofs, competitor lines and whys, risk evidence, mitigations, action whys), list every digit left, and fix each or confirm it is exempt. Exempt: quarter labels (any Q1 to Q4, with or without a year), dates written as words ("since Mar 2026"), points written "N/10", KPI tiles, titles and fill-ins. Write rule constants in prose in words ("the last six months", "Headwind at one"), and takeaway counts in words.
Rules check (with code): every status, points total, confidence and target rank recomputes; every verdict recomputes from its three scores (money goals: null scores, Team-tracked); the risk total equals the sum of levels and the rating follows it; every objective has an action; each quarter has a Govern action and at most five actions; every driver above None has a mitigation and an action_id that exists; exactly one Sponsor target.
Sensitive check: no sensitive word (layoff, job cut, redundancy, restructuring, divestiture, closure, financial stress, distress, cost cutting) in the thesis, any objective target or short name, whitespace move, action title, milestone or why, competitor why, mitigation, or Copy as plan text outside the risk evidence (risk evidence may keep the words).
Language check: no em or en dashes; no he, she, him, her, his or hers anywhere in the data (Draup text you quote included: reword it).
Structure check: the page's main script tag is closed.
Fix before rendering.

=== DATA RULES AND GAPS ===
- Every number equals what Draup returned, what the team gave, or what you computed from Draup records by a printed rule. Money in Draup's currency, as EUR 47.7bn or $85.2bn with the year; growth to one decimal with its year.
- CONTRACT FACTS and KNOWN CONTACTS are shown as given, never checked against Draup; where they differ from Draup, show both and add a gap.
- Never fill a gap with a guess: null, "" or [] plus a line in meta.gaps {tab, text}, tab one of plan, goals, account, people, white, comp, risks, actions, ledger, method. Besides every gap the rules above call for, always include: the mode; earlier outputs reused or not; leaders estimated; awards months covered; undetected products (product); EBITDA missing and IT spend modelled; the movement feed's dates; offshore rows that are the client's own units; peers chosen and what was dropped; peer blanks are top rows only; no contract values, revenue, renewal dates or delivery health in Draup.
- Markers render in prose fields only, never in titles, labels, KPI tiles, chips, table cells other than the scorecard baseline and target, rule text, resolution lines, gaps or calls.
- Name companies as Draup lists them (shorten "Inc.", "S.A.", "plc"); give the client and each peer a short form for prose. No links. No hype.
- Call budget: about 55 to 80 calls in a full read (services: about 6 to resolve, 11 account reads, 2 hiring re-runs, 7 footprint calls, 10 leader calls, up to 3 award pages, 2 vertical calls, 1 company view, 3 per peer, 5 people calls and up to 12 profiles; product: about 6 to resolve, 12 account reads, 2 hiring re-runs, 2 stack calls at the client, 1 company view, 2 or 3 per peer, 5 people calls and up to 12 profiles). Near the budget, skip in this order: monthly postings, the movement feed, profiles beyond six, leader calls beyond six (estimate the rest), the second priorities page. Name what you skipped in a method gap.
- Record every Draup call in meta.calls as {n, tool, params (short), result (short)}.
- Never store or show emails, phones, social links or the demographic fields (gender, ethnicity, age) some profiles carry.

=== DATA BLOCK ===
One JSON object.
{
 "meta": {"page_title" ("[Seller] at [Client short] account plan"), "goals_source": "pasted|proposed", "goals_note" ("" when pasted), "seller", "seller_id", "seller_key", "seller_accounts": [lines], "seller_type": "services|product", "seller_type_given": bool, "seller_type_reason", "client": {"name","short","id","key","vertical","hq"}, "built": "RUN DATE", "plan_start", "quarters": ["Q1 2027","Q2 2027","Q3 2027","Q4 2027"], "headline" (the thesis), "read", "kpis": [["label","value","note"]] (six: services ["[Seller] at [Client short]", "#[rank] · [engagements]", "engagements, accounts combined"]; product ["Products at Medium+", "[m] of [n]", "[Seller] products in use"]; then ["Areas held", "[h] of [N]", "workloads in the grid" or "capability areas"], ["Goals supported", "[s] of [g]", "[t] stretch, [r] at risk, [m] team-tracked"], ["People mapped", n, "[k] new in seat"], ["Risk", rating, "[total]/18 on six drivers"], ["Actions", n, "over four quarters"]), "goal_rules": [[test,"2","1","0"]], "verdict_rules": {"Supported","Stretch","At risk","Team-tracked"}, "status_rules": {"Held","Contested","Open","Peer gap"}, "play_rules": [[factor,"3","2","1","0"]], "risk_rules": [[driver,"Strong","Moderate","Weak"]], "role_rules": {role: text}, "windows": {"now","awards","hiring","signals","moves","risk"}, "rules": {"lenses","status","records","peers","goals","people","risks","actions","moves","datause" ("Internal only: the plan is written for the account team and its leadership. Nothing is sent. Contract values, revenue, wallet share in money, renewal dates, delivery health and existing relationships are the team's.")}, "peers_rule", "resolution": [lines], "gaps": [{"tab","text"}], "calls": [{"n","tool","params","result"}]},
 "plan": {"question" ("What is our 12-month plan to grow [Client short]?"), "scope", "thesis", "sponsor_id" (a people id), "top_risks": [up to three driver keys, highest level first; ties go to drivers whose evidence names an area first, then the order sponsor, vendor, rival, hiring, gcc, finance], "scorecard": [{"obj_id","indicator","baseline","q1","q2","q3","q4","target"}] (baseline and target carry markers; q1 to q4 are checkpoints in words with no digits, e.g. "Sponsor meeting held", "re-run shows a gain"), "outside_line", "read": [], "used_text"},
 "objectives": [{"id" ("o1"),"n" ("1"),"short" (at most 30 characters),"goal" (as pasted),"kind": "footprint|new area|relationship|compete|money","verdict","scores": {"demand","footing","headwind"},"areas": [area ids],"for": [],"against": [],"indicator","baseline","target","lands" (a quarter label),"note"}],
 "account": {"question" ("Where is [Client short] going?"), "scope", "blocks": [blocks], "read": [], "used_text"},
   blocks, each {"type","title","sub", ...}: "stats" {"items": [["value","label","note with markers"]]} (for a private client with no revenue or IT spend, use workforce, providers or products, engagements and GCC IT staff, with a gap) (four: revenue, IT spend, workforce, providers or products); "priorities" {"items": [{"fit": "Direct|Adjacent|Context","category","title","line"}]} (six to eight, Direct first); "pairbars" {"a_label","b_label","rows": [{"name","a","b","delta" ("+15%")}]} (hiring by workload, the seller's workloads first); "table" {"headers","rows": [[]],"num": [numeric column indexes]} (news in NEWS: date, headline, category); "bars" {"unit","rows": [{"name","v"}],"note"} (IT and GCC sites); "prose" {"text"} (a transcript passage, quoted exactly, with its quarter).
 "people": {"question" ("Who do we need to know at [Client short]?"), "scope", "rows": [{"id" ("p1"),"name","title","role","remit","tenure" ("since Jan 2025"),"flags": [],"target","path" (who to reach them through, in a line),"note"}], "moves": [], "coverage", "read": [], "used_text"},
 "areas": [{"id","name","short" (at most 16 characters),"status","size","size_lab","us","us_share" (0 to 1),"leader" (size_lab, us and leader are prose: every figure in them carries a marker),"peers_buy","peers_us","pts","points": {"size","peer","prio","mom","ent"},"conf","obj_id" (the objective that tags it, or null)}],
 "whitespace": {"question" ("Where can we grow?"), "scope", "targets": [{"area_id","rank","kind": "Upsell|Cross-sell","pts","conf","title","move","proof","obj_id" (or null: "no goal names this")}], "read": [], "used_text"},
 "competitors": {"question" ("Who are we up against at [Client short]?"), "scope", "share": {"title","sub","rows": [{"name","v","me": bool}]}, "cards": [{"name","stance": "Main rival|Challenger|Niche","line","leads": [area shorts],"overlap": [area shorts],"response": "Defend|Displace|Co-exist","why"}], "read": [], "used_text"},
 "risks": {"question" ("What could knock the plan off course?"), "scope", "total", "rating", "drivers": [{"key": "sponsor|vendor|rival|hiring|gcc|finance","name","level","label": "None|Weak|Moderate|Strong","evidence": [],"mitigation","action_id"}], "read": [], "used_text"},
 "actions": [{"id","q","title","obj","kind","owner","milestone","why","area_id" (optional)}],
 "governance": [["cadence","what","who"]],
 "takeaways": {"plan": [],"goals": [],"account": [],"people": [],"white": [],"comp": [],"risks": [],"actions": []} (one or two short lines each; write counts as words, "three of eight areas", and any other figure with a marker),
 "facts": [{"id","statement","value","tool","record","asof","status": "draup|inferred_link|seller_input","note"}]
}
Whitespace target titles and moves by status (product wording in brackets): Held "Extend the [area] we already lead" ["Deepen [area]: take our products to High"], move "Extend the scope we run, priced on outcomes" ["Expand what runs: more units and regions on the products in use, with an adoption programme"]; Contested "Take a bigger share of [area]" ["Win [area] from [leading rival product]"], move "Consolidate onto us with a transition plan" ["Show the cost of running two and a migration path"]; Open "Enter [area] through the team on site" ["Land [area] beside [leading rival product]"], move "A proof of value led by the team already there" ["A pilot on one use case the rival serves poorly"]; Peer gap "Bring the peer pattern in [area]", move "Show what peers do here and a starter scope". Proof: where the seller does this at peers, by name, with a marker; or "No [Seller] [records|product at Medium or High] here at the five peers."

=== RENDERING ===
Write the page yourself: put the JSON in <script id="data" type="application/json"> and draw every panel from it with plain JavaScript (no external chart or UI libraries). Close every script tag. Turn {{id|words}} into <mark> elements with a tooltip (statement, value, tool, record, as of) that jump to the ledger row on double-click (seller_input facts in a dotted underline instead of the highlight), [[x]] into a grey mono chip "[x]", and **x** into bold.

=== PAGE SPEC ===
Title meta.page_title. Max content width 1200px; works from 360px; light and dark mode.
A. MASTHEAD (dark band): slug line in mono caps "Strategic account plan · [Seller] at [Client short]" with chips for seller type and "Internal only · nothing sent" (when goals_source is "proposed", a chip "Goals proposed, not agreed"); "[Seller] at [Client]: 12-month account plan" very large; the thesis in italic serif; the read; six KPI tiles; beside the title a canvas lanes graphic: one lane per objective (its number and short name), four quarter columns, each action a dot in its lane and quarter coloured by kind, with a legend of kinds; tooltips on dots; reduced motion respected.
B. STORY RAIL: one step per tab; clicking opens the tab; scrolls sideways on phones.
C. TAB BAR: sticky, real tabs (role="tablist", one panel visible at a time, arrow keys move between tabs, each deep-linkable by #id). Each panel opens with "Step N", the question, one line of scope and the tab's takeaways; blocks sit in a two-column grid stacking under 900px; "Our reading" lines follow; gaps tagged to the tab show in a "Draup data gaps on this tab" callout (also when goals_source is not "pasted": the goals_note); it ends with a mono line "Draup data used: [used_text]".
D. TAB CONTENT
1 Plan: the thesis box; the objectives as a numbered list with verdict pills; the four-quarter strip (each quarter's action titles); the top risks with level; the sponsor target with role and path; the scorecard table (objective, indicator, baseline, Q1 to Q4 checkpoints, target); the outside line; Copy as plan (plain text, internal: subject "Strategic account plan: [Seller] at [Client], Q1 to Q4 (internal)"; the body is the built line, the thesis, each goal with verdict and target, the sponsor target, each quarter's actions with owner and milestone, the risk rating with the drivers above None and their mitigations, the scorecard, ending with one line that it is internal and nothing was sent; markers stripped, fill-ins left as [x]).
2 Goals: one card per objective: number, goal as pasted, kind chip, verdict pill, three score bars (Demand, Footing, Headwind, 0 to 2), for and against side by side, indicator with baseline and target, lands, linked actions (from actions[].obj, each opening the Action plan tab); then the goal check and verdict tables.
3 Account: the blocks in order, each a card titled with its title and sub.
4 Relationships: filter buttons by role; the table: name, title, role pill, remit, tenure, flag chips, target, path; the note under each row on click; moves; coverage; the role and target table.
5 Whitespace: the status strip (every area as a tile in status order with its short name and size label; clicking shows its detail: us, leader, peers, points); the five target cards (rank, kind, title, points as five small bars and the total out of 10, confidence, move, proof, the goal it serves or "No goal names this"); the status and points tables.
6 Competitors: the share chart (horizontal bars, the seller's bar marked); one card per competitor: stance pill, line, leads and overlap chips, response, why.
7 Risks: the rating and total as a gauge out of 18; one row per driver: name, level as four steps, label, evidence, mitigation with a link to its action; the risk table.
8 Action plan: filter buttons by objective and by kind; the quarter board (four columns, each action a card: kind chip, title, objective number, owner, milestone, why); the scorecard; the governance table.
9 Fact ledger: tiles (facts by status, highlights on the page, Pass or Fail claim check); a status filter; the table, each row an anchor the highlights jump to.
ref Method & gaps: seller with id, Draup name and the seller accounts; seller type and the decision; the client; the goals source; the peer rule; the windows; the goal check, verdict, status, points, role and risk tables; the rules list; earlier outputs reused; resolution lines; gaps by tab; every call; a sources line ("Draup for Sales connector, [n] calls; no web pages opened; nothing sent").
Charts: inline SVG or canvas only; a legend whenever colours carry meaning; tooltips on every dot, bar and tile; aria-labels; tabular numbers. Use class names that cannot collide with the layout's own.

=== DESIGN SYSTEM (use exactly) ===
Fonts: Archivo (display and body), IBM Plex Mono (eyebrows, chips, labels, dates, sources), Newsreader italic (thesis), with system fallbacks.
Light tokens: --bg #ecf0f3; --surface #fbfcfd; --surface-2 #e1e7ec; --ink #10171e; --ink-2 #364552; --muted #5b6a77; --rule #cfd8df; --grid #dde4ea; --accent #1f5f9e; --accent-soft #dbe7f2; --part #22766c; --heat #a4560f; --good #2f7d4f; --band #10233a; --band-ink #e8f0f7; --band-muted #9fb3c6; --band-line #2c4663.
Dark tokens (prefers-color-scheme: dark unless data-theme="light", and [data-theme="dark"]): --bg #0d1217; --surface #141b22; --surface-2 #1b242d; --ink #e5ecf2; --ink-2 #b6c3cf; --muted #8d9cab; --rule #29353f; --grid #212b35; --accent #5d9ad6; --accent-soft #17293a; --part #5cc0b2; --heat #e39b4c; --good #6cc08f; --band #0a1621; --band-ink #e5ecf2; --band-muted #8ea3b6; --band-line #1f3349.
Action kinds: Relationship blue (rgb 111,161,240), Grow green (rgb 108,192,143), Defend red (rgb 236,111,111), Compete violet (rgb 169,139,240), Govern grey (rgb 159,179,198). Verdicts: Supported --good, Stretch amber (--heat), At risk red, Team-tracked blue. Statuses: Held green, Contested orange (rgb 238,138,82), Open blue, Peer gap violet. Risk rating: High red, Elevated orange, Watch amber, Low --good. Confidence: High --good, Medium --heat, Low --muted.
Fact highlight: background linear-gradient(transparent 58%, a soft amber 58%), 1.5px bottom border in amber, cursor help; seller_input facts a dotted --part underline.
Type: title clamp(1.9rem, 4.6vw, 3.4rem), weight 800, font-stretch 72%. Tab questions 1.75rem, weight 750. KPI values 1.9rem, weight 800, tabular numbers. Eyebrows and chips: mono, 0.58 to 0.72rem, uppercase, letter-spacing 0.05 to 0.09em. Body 0.95rem, line-height 1.55, prose max 70 characters wide. Chips 3px radius; cards 6px radius with 1px rules; tables with mono uppercase headers on --surface-2 and horizontal scroll on small screens; respect prefers-reduced-motion.

=== FINAL CHECK BEFORE YOU RENDER ===
- The claim (every {{id| marker resolves, leftover-digit scan clean), rules, sensitive, language and structure checks pass.
- Method shows everything the page spec lists, with the exact Draup names that returned data.
- Money goals are Team-tracked with a Draup lead indicator; proposed goals are marked proposed on the masthead, the Goals tab and Method; each target names its goal or says none does.
- People are cut to the remit; every role has a fact row; moves are checked against held profiles; coverage is left to the team.
- Q1 holds relationships and defence; the page says internal only; no links, nothing invented.
````

### Chat version

```text
Act as my strategic account planner. Use Draup for Sales for every fact. No outside knowledge unless I ask, labelled.

INPUTS (edit these)
- Company: [Website, e.g. contosomotors.com]
- What I sell: [One line, e.g. supply-chain planning software; skip if saved in setup]
- Business function: [The function that buys from us, e.g. Supply Chain]
- Already buy from us (optional): [e.g. demand planning for two regions]
- Our goal (optional): [e.g. double ARR in 12 months]
- Competitor (optional): [Up to 3, e.g. Kinaxis, o9 Solutions]

STEPS
1. Find the company by website (no result: try its name once and show the match score). Confirm it's the parent, not a subsidiary or sister company; if several match, ask me. Use Draup's exact name from then on.
2. Snapshot: profile, latest revenue (USD at Draup's rate), Opportunity Index.
3. Strategy: top 5 [Business function] priorities, newest first, with source, quarter and workloads.
4. Buying committee: top 8 leaders in [Business function] by title and budget control (up to 3 pages of 10).
5. Incumbents: products on those workloads (strength, last seen), top providers in the function, and any [Competitor] product anywhere in the stack. Rate [Competitor] by the rivals rule; list Green ones too.
6. Risks: senior exits in 6 months (by workload; state the latest move date), layoffs in 90 days, [Competitor] products newly detected in 12 months.
7. Timing: its most important 90-day news item.

OUTPUT
- Bottom line: 2 sentences — the prize and the first play.
- Recommended next step: one person from step 4 (name and title), what to do, and the dated why-now (step 7 or another dated fact). If none, say so.
- "Expansion plays" (top 3, building on what they buy): Play | Evidence and date | Builds on | Likely owner; a High-usage [Competitor] product in the workload makes it a displacement.
- "Buying committee" (top 5): Name | Full title | Budget control | Why they matter.
- Gaps: what Draup didn't have, to ask in discovery.
- Detail, each dated and sourced: snapshot; strategy (Priority | Quarter | Workloads); incumbents with [Competitor] rating; 3 risks; 90-day plan toward [Our goal] (two actions per 30 days, owner role each). SWOT only if I ask.

RULES
- In banking and consulting, VP and SVP are mid-level.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Unless I say otherwise, narrow pulls to the function closest to What I sell; map a function to its 1–3 main workloads and say which.
- Date every fact. If Draup has no data, write "Not in Draup"; never fill gaps from memory. If a name returns nothing, retry once with Draup's spelling and say which worked.
- Quarter and year labels follow the company's fiscal calendar and can run ahead of the calendar year; say so when they do.
- Rivals count only at High or Medium usage (say how many were Low). Software: High in my workloads Red, Medium or newly detected Amber, else Green. Services, by share of active engagements in my workloads: 30%+ Red, 10–29% Amber, under 10% Green. Trust usage and last-seen date, not confidence; no "Generic" rows.
- Pull lists 10 at a time; count first when a list could be long; every total applies all my conditions.
- News: the company must be the actor; drop stock chatter, politics, charity, awards, passing mentions, look-alikes, sister companies and re-dated stories; keep anything bearing on What I sell. Conflicting sources: say so; single-source figures are unverified.
- People: full profile titles that fit the function; flag subsidiary or branch staff and mark C-level profiles that don't fit the parent (tenure, past employers) "verify", out of copy. No economic buyer? Check the next page of 10 for Chief, EVP, CIO or "Head of". Data lags about 3 months; professional information only. Never show or use the demographic fields (gender, ethnicity, age), emails, phones or social links some profiles carry. End any list of people with one line: profiles found in the function, pages read, and how many were dropped and why.
- If an account sells technology or services, drop priorities, news and hiring about what it sells; never pitch it its own category.
- Phone-first: bottom line and next step first; up front at most 2 tables (5 columns, 10 rows), the rest under "Detail"; about 500 words including tables, then offer more.
```

### Quick version

```text
Bottom line, first play and a named contact with a dated why-now first. Then an account plan for [Company]: its top priorities, buying committee, incumbents and the main rivals' installed products, ranked plays for what we sell, risks, 90-day plan.
```

### Follow-ups

- Turn the first quarter of the plan into a mutual action plan I can share with my sponsor.
- Run a renewal risk check on this account.
- Write a 120-word executive summary of this plan for my VP.

### Tips

- Paste your growth goals and what the client already buys (Growth goals and Contract facts on the page; Our goal and Already buy from us in the chat version). Money goals stay team-tracked with a Draup lead indicator; the rest get a verdict.
- List the contacts you already know and how well (Known contacts on the page). They replace "Team to confirm" and count as warm paths. In the chat version, name the competitors you meet in Competitor instead.

## Best entry points: expand or new

- **id:** `plan-entry-points`
- **What you get:** The five best ways in for what you sell, each marked Expand (we already serve it) or New, with dated evidence, incumbents, any installed competitor and the likely owner.
- **Use it when:** You know the account (often an existing customer) and need a concrete next deal to work on. Use “Strategic account plan” instead for a full plan.
- **Team and stage:** Sales › Account research; AM & CS › Expansion
- **Format:** Chat answer (any AI)
- **Best for:** Account Executive, Account & Customer Success Manager, Presales & Solutions, Services, SI & Staffing Seller
- **Time:** 2–4 min
- **Inputs:** Company (e.g. contosomotors.com); Business function or Workload (e.g. Supply Chain); What I sell (e.g. supply-chain planning software); Already deployed (optional) (e.g. demand planning in Europe); Competitor (optional) (e.g. Kinaxis, o9 Solutions)

### Detailed prompt

```text
Act as my pursuit strategist. Use Draup for Sales for every fact. No outside knowledge unless I ask, labelled.

INPUTS (edit these)
- Company: [Website, e.g. contosomotors.com]
- Business function or Workload: [e.g. Supply Chain or Demand Management]
- What I sell: [One line, e.g. supply-chain planning software; skip if saved in setup]
- Already deployed (optional): [What we already run there, e.g. demand planning in Europe; blank for a prospect]
- Competitor (optional): [e.g. Kinaxis, o9 Solutions]

STEPS
1. Find the company by website (no result: try its name once and show the match score). Confirm it's the parent, not a subsidiary or sister company; if several match, ask me. Use Draup's exact name from then on.
2. Map [Business function or Workload] to the 1–2 workloads closest to [What I sell] and say which. Pull the account's potential initiatives narrowed to them (if empty, to the function; never unlimited).
3. Drop initiatives unrelated to [What I sell], templates that don't fit the account's industry and, if it sells technology, initiatives about its own products. Mark any initiative we already serve (from Already deployed) "Expand", the rest "New". Rank by fit, then by how recent the evidence is.
4. For the top 5, note the initiative, its evidence (source and date), incumbent tech, and only providers that plausibly deliver this work.
5. Check the whole tech stack for [Competitor] products in the same workloads. Rate [Competitor]: Red for High usage in my workloads; Amber for Medium there or newly detected in 12 months; otherwise Green, still listed. A services firm: 30%+ of active engagements in my workloads Red, 10–29% Amber, under 10% Green.
6. Pull leaders in the same function (10 per page, up to 3 pages) and match up to 2 per entry point by workload or title.
7. Timing: the most important news item from the last 90 days where [Company] is the actor.

OUTPUT
- Bottom line: 2 sentences — the best way in and why now.
- Recommended next step: one person from step 6 (name and title), what to do, and why now (the step-7 item or another dated fact). If none turned up, say so.
- "Entry points": # | Initiative (Expand or New) | Evidence and date | Incumbents (tech; providers) | Likely owner.
- "Competitor in these workloads": Product | Maker | Usage | Last seen | Rating. Write "none found" if empty.
- "Lead with": the single best entry point and why, in two sentences.
- Gaps: what Draup didn't have, to ask in discovery.
- Detail: "Dropped as unrelated" in one line, so I can bring any back.

RULES
- Owners are matched by function and workload, not confirmed; label them "likely".
- Providers are linked, not confirmed: say "linked" and leave out firms that don't do this work (publishers, architects).

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Date every fact. If Draup has no data, write "Not in Draup"; never fill gaps from memory. If a name returns nothing, retry once with Draup's spelling and say which worked.
- Trust usage strength and last-seen date, not confidence or first-seen; ignore "Generic" rows; a rival counts only at High or Medium usage.
- News: the company must be the actor; drop stock chatter, politics, charity, awards, passing mentions, look-alikes, sister companies and re-dated stories; keep anything bearing on What I sell. Conflicting sources: say so; single-source figures are unverified.
- People: full profile titles that fit the function; flag subsidiary or branch staff and mark C-level profiles that don't fit the parent (tenure, past employers) "verify", out of copy. No economic buyer? Check the next page of 10 for Chief, EVP, CIO or "Head of". Data lags about 3 months; professional information only. Never show or use the demographic fields (gender, ethnicity, age), emails, phones or social links some profiles carry. End any list of people with one line: profiles found in the function, pages read, and how many were dropped and why.
- If an account sells technology or services, drop priorities, news and hiring about what it sells; never pitch it its own category.
- Phone-first: bottom line and next step first; up front at most 2 tables (5 columns, 10 rows), the rest under "Detail"; about 430 words including tables, then offer more.
```

### Quick version

```text
Bottom line and next step (named owner, dated why-now) first. Top 5 entry points at [Company] for [What I sell] in [Business function or Workload]: initiative, Expand or New (we run [Already deployed]), dated evidence, incumbents, [Competitor] installed, likely owner.
```

### Follow-ups

- Write a discovery question for each entry point, citing its evidence.
- Which providers would we compete with on entry point 1, and how strong are they here?
- Turn 'Lead with' into a 100-word email to the person in the next step.

### Tips

- For a customer, say what you already run there. The answer then separates expansion from new business.
- Name the competitors you meet. An installed rival in the same workload changes the play from land to displace.
- If you save your solution offering in the Draup platform, Draup can also surface entry points from leadership moves and intent signals.

## Where they're building teams

- **id:** `plan-expansion-footprint`
- **What you get:** The metros where the account is adding people in one function, with capability centres and likely new sites called out, net hiring over a stated window, and who to call.
- **Use it when:** You're planning where to expand inside a customer, or which regional team should own it.
- **Team and stage:** AM & CS › Expansion; Sales › Account research
- **Format:** Chat answer (any AI)
- **Best for:** Account & Customer Success Manager, Account Executive, Services, SI & Staffing Seller, Sales Leader & RevOps
- **Time:** 2–4 min
- **Inputs:** Company (e.g. northwindtraders.com); Business function (e.g. Supply Chain); What I sell (e.g. warehouse automation software)

### Detailed prompt

```text
Act as my account-expansion analyst. Use Draup for Sales for every fact. No outside knowledge unless I ask, labelled.

INPUTS (edit these)
- Company: [Website, e.g. northwindtraders.com]
- Business function: [e.g. Supply Chain, IT, ER&D]
- What I sell: [One line, e.g. warehouse automation software; skip if saved in setup]

STEPS
1. Find the company by website (no result: try its name once and show the match score). Confirm it's the parent, not a subsidiary or sister company; if several match, ask me. Use Draup's exact name from then on.
2. Pull key locations for [Business function]: metro, country, indicative workforce, 12-month postings, growth index and site tags (HQ, capability centre). Keep the top 10 by postings, plus every capability-centre row.
3. Infer likely new sites: metros with real postings but little or no workforce. Say they're inferred.
4. Pull net hiring by metro from talent flow (hires minus exits) and state the months covered.
5. People and timing: pull the top 3 leaders in [Business function], preferring those based in the fastest-growing metro, and the most important news item from the last 90 days where [Company] is the actor.

OUTPUT
- Bottom line: 2 sentences — where they're building and where [What I sell] should land.
- Recommended next step: a person from step 5 (name and title), what to do, and why now (the dated news item or another dated fact); if none turned up, say so.
- "Top metros": Metro | Tag | Postings (12 mo) | Growth index | Net hiring (window).
- "Why this matters for [What I sell]": 3 bullets on where to land or expand and which regional team should own it.
- Gaps: what Draup didn't have, to ask in discovery.
- Detail: "Capability centres and likely new sites" (Metro | Country | Tag or "inferred new" | Postings) and "Fastest growing" (3 metros with the highest growth index among those with 100+ workforce; editable default).

RULES
- Always run with one business function.
- Site workforce is approximate and varies between pulls; treat it as indicative and lean on postings.
- The growth index is postings divided by workforce, so it runs high for small sites; say so when one tops the list.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Date every fact. If Draup has no data, write "Not in Draup"; never fill gaps from memory. If a name returns nothing, retry once with Draup's spelling and say which worked.
- Postings are openings, not hires; skip the partial first and last months and compare the last 5 full months with the 5 before.
- Talent-flow data ends about 3 months ago; state the months.
- News: the company must be the actor; drop stock chatter, politics, charity, awards, passing mentions, look-alikes, sister companies and re-dated stories; keep anything bearing on What I sell. Conflicting sources: say so; single-source figures are unverified.
- People: full profile titles that fit the function; flag subsidiary or branch staff and mark C-level profiles that don't fit the parent (tenure, past employers) "verify", out of copy. No economic buyer? Check the next page of 10 for Chief, EVP, CIO or "Head of". Data lags about 3 months; professional information only. Never show or use the demographic fields (gender, ethnicity, age), emails, phones or social links some profiles carry. End any list of people with one line: profiles found in the function, pages read, and how many were dropped and why.
- Label inferences (buyer role, intent, fit) "likely".
- Phone-first: bottom line and next step first; up front at most 2 tables (5 columns, 10 rows), the rest under "Detail"; about 400 words including tables, then offer more.
```

### Quick version

```text
Bottom line and next step (named person, dated why-now) first. Where is [Company] building [Business function] teams? Top 10 metros by 12-month postings with growth index, HQ or capability-centre tags, net hiring (state the window) and likely new sites.
```

### Follow-ups

- Run the same for [another Business function] and compare.
- Who are the leaders based in the fastest-growing metro?
- What roles are they hiring at the likely new site?

### Tips

- A metro with fresh postings but little workforce is often the earliest sign of a team being built.
- Talent-flow numbers lag by a few months. Use job postings for the most recent picture.

## Who they lose talent to

- **id:** `plan-talent-competitors`
- **What you get:** The companies an account loses people to and hires from, with net flow: the employers it competes with for skills, credible benchmark peers, and who to raise it with.
- **Use it when:** You want peers the buyer watches for talent, or a benchmark set that isn't just the annual-report competitor list.
- **Team and stage:** AM & CS › Account health; Sales › Account research
- **Format:** Chat answer (any AI)
- **Best for:** Account & Customer Success Manager, Account Executive, Marketing & ABM
- **Time:** 1–2 min
- **Inputs:** Company (e.g. northwindtraders.com); Business function (optional) (e.g. IT); What I sell (e.g. developer productivity software)

### Detailed prompt

```text
Act as my account intelligence analyst. Use Draup for Sales for every fact. No outside knowledge unless I ask, labelled.

INPUTS (edit these)
- Company: [Website, e.g. northwindtraders.com]
- Business function (optional): [e.g. IT; blank uses the function closest to What I sell]
- What I sell: [One line, e.g. developer productivity software; skip if saved in setup]

STEPS
1. Find the company by website (no result: try its name once and show the match score). Confirm it's the parent, not a subsidiary or sister company; if several match, ask me. Use Draup's exact name from then on.
2. Pull talent flow by company for [Business function] (or the function closest to [What I sell]): companies it loses people to and companies it hires from.
3. Remove the account's own subsidiaries and sister companies, "Self Employed", and blank or unknown employers. Mark staffing and IT services firms.
4. Join the two lists and work out net flow per company (hired from minus lost to).
5. People and timing: at [Company], pull the top 3 leaders in the business function closest to [What I sell] and the most important news item from the last 90 days where it is the actor.

OUTPUT
- Bottom line: 2 sentences — who it competes with for talent and what that means for [What I sell].
- Recommended next step: a person from step 5 (name and title), what to do, and why now (the dated news item or another dated fact); if none turned up, say so.
- Window line: "Talent flow for [months], [function]".
- "Loses talent to" (top 10): Company | People lost | People hired from them | Net.
- "Hires talent from" (top 10): Company | People hired | People lost to them | Net.
- "Talent rivals": companies in both top 10s — they compete for the same skills, which makes them good benchmark peers. They aren't necessarily business rivals.
- "Why this matters for [What I sell]": 2–3 bullets (e.g. losing engineers to a tech employer: show what that employer's teams use; staffing firms high in the list: likely contractor dependence).
- Gaps: what Draup didn't have, to ask in discovery.

RULES
- Counts are people moves Draup observed in the window, not total headcount.
- Staffing and IT services firms usually mean contractors moving, not competition; keep them out of Talent rivals.
- If the function returns nothing, rerun for the whole company and say so.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Date every fact. If Draup has no data, write "Not in Draup"; never fill gaps from memory. If a name returns nothing, retry once with Draup's spelling and say which worked.
- Talent-flow data ends about 3 months ago; state the months.
- News: the company must be the actor; drop stock chatter, politics, charity, awards, passing mentions, look-alikes, sister companies and re-dated stories; keep anything bearing on What I sell. Conflicting sources: say so; single-source figures are unverified.
- People: full profile titles that fit the function; flag subsidiary or branch staff and mark C-level profiles that don't fit the parent (tenure, past employers) "verify", out of copy. No economic buyer? Check the next page of 10 for Chief, EVP, CIO or "Head of". Data lags about 3 months; professional information only. Never show or use the demographic fields (gender, ethnicity, age), emails, phones or social links some profiles carry. End any list of people with one line: profiles found in the function, pages read, and how many were dropped and why.
- Label inferences (buyer role, intent, fit) "likely".
- Phone-first: bottom line and next step first; up front at most 2 tables (5 columns, 10 rows), the rest under "Detail"; about 380 words including tables, then offer more.
```

### Quick version

```text
Bottom line and next step (named person, dated why-now) first. Which companies does [Company] lose the most people to, and hire the most from? Top 10 each way with net flow, excluding its subsidiaries and staffing firms. State the window.
```

### Follow-ups

- Benchmark [Company] against its top 3 talent rivals on hiring and growth.
- Which senior leaders left [Company] for these rivals recently?
- Which skills are they losing most to [rival]?

### Tips

- Talent rivals are often better benchmark peers than the competitors named in an annual report.
- The data lags by a few months, so it describes the recent past, not this month.

## Customer alumni now at your targets

- **id:** `plan-follow-champions`
- **What you get:** Senior people who recently left one of your customers, where they went, and which new employers are on your target list, with any champions you name flagged first.
- **Use it when:** You want warm paths into new logos through people who may know your product. Use "New leaders and warm intro paths" instead for warm paths into the new leaders at one account.
- **Team and stage:** Sales › Prospecting; AM & CS › Expansion
- **Format:** Chat answer (any AI)
- **Best for:** Account Executive, Account & Customer Success Manager, SDR / BDR
- **Time:** 2–4 min
- **Inputs:** Company (e.g. northwindtraders.com); Accounts (e.g. Wide World Importers, Best For You Organics, Tailwind Traders, VanArsdel); Function or workload (e.g. Supply Chain); Champion names (optional) (e.g. paste names from your CRM)

### Detailed prompt

```text
Act as my relationship-mapping analyst. Use Draup for Sales for every fact. No outside knowledge unless I ask, labelled.

INPUTS (edit these)
- Company: [Our customer's website, e.g. northwindtraders.com]
- Accounts: [Our target list, e.g. Wide World Importers, Best For You Organics, Tailwind Traders]
- Function or workload: [e.g. Supply Chain — a function is fine, I'll map it to workloads]
- Champion names (optional): [Paste names from your CRM]

STEPS
1. Find the company by website (no result: try its name once and show the match score). Confirm it's the parent, not a subsidiary or sister company; if several match, ask me. Use Draup's exact name from then on.
2. Map [Function or workload] to its 1–3 main workloads and say which. Pull leadership exits for the last 12 months, one workload at a time. Keep director-plus by full title and rows whose previous company is [Company]. State rows checked and the latest move date.
3. For each: name, old title, new employer, new title, month.
4. Match names against [Champion names] and new employers against [Accounts], allowing for spelling differences.
5. Pull talent-flow counts from [Company] to each target; write "not in the top flows" if absent.
6. Timing: for the best warm path, pull the new employer's most important news item from the last 90 days.

OUTPUT
- Bottom line: 2 sentences — how many warm paths and the best one.
- Recommended next step: the best warm path (name and new title), the opening line, and why now (their move month or the step-6 news). If there's no warm path, say so and name the closest alumnus.
- "Alumni on the move": Name | Old title | New employer and title | Month | Match (champion, my list or none).
- "Warm paths": named champions first, then my list, each with one opening line about their new role.
- Gaps: what Draup didn't have — worth checking in my CRM.
- Detail: "Flow to my targets" (Target | People moved, window).

RULES
- Never claim a past buying relationship. Mention our work with [Company] only if my CRM confirms they were involved.
- Names come only from leadership moves; talent flow gives counts, never names.
- If no exits come back, try a neighbouring workload.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Date every fact. If Draup has no data, write "Not in Draup"; never fill gaps from memory. If a name returns nothing, retry once with Draup's spelling and say which worked.
- Talent-flow data ends about 3 months ago; state the months.
- News: the company must be the actor; drop stock chatter, politics, charity, awards, passing mentions, look-alikes, sister companies and re-dated stories; keep anything bearing on What I sell. Conflicting sources: say so; single-source figures are unverified.
- People: full profile titles; flag subsidiary or branch staff and mark C-level profiles that don't fit the parent (tenure, past employers) "verify", out of copy. Data lags about 3 months; professional information only. Never show or use the demographic fields (gender, ethnicity, age), emails, phones or social links some profiles carry. End any list of people with one line: profiles found in the function, pages read, and how many were dropped and why.
- Phone-first: bottom line and next step first; up front at most 2 tables (5 columns, 10 rows), the rest under "Detail"; about 380 words including tables, then offer more.
```

### Quick version

```text
Bottom line and next step (named alumnus, dated move) first. Which director-plus people left [Company] recently in [Function or workload], per Draup? Name, old title, new employer, new title, month. Flag employers on my list ([Accounts]) and names I paste.
```

### Follow-ups

- For each warm path, find the new employer's priorities in their function.
- Draft a 70-word congratulations note on the first person's new role.
- Who replaced each of them at [Company]?

### Tips

- Paste your real champions' names. Draup doesn't know who used your product, so a confirmed match is worth far more than a title match.
- Leadership data lags about 3 months, so "recent" means up to the latest move date the answer states.

## Tier my accounts by fit and timing

- **id:** `plan-propensity-tiering`
- **What you get:** Up to 25 accounts scored 0–100 on fit to what you sell (hiring in your workloads, installed competitors) and timing (news, hiring, growth), tiered A, B or C with a spread you can act on, and the driver behind each score.
- **Use it when:** Planning a quarter or a territory, or deciding where to spend limited time. Use "Carve balanced territories by geography" instead to split a whole market between reps.
- **Team and stage:** Sales › Territory planning; AM & CS › Account health
- **Format:** Chat answer (any AI)
- **Best for:** Account Executive, Sales Leader & RevOps, Account & Customer Success Manager, SDR / BDR
- **Time:** 4–6 min
- **Inputs:** Accounts (e.g. wideworldimporters.com, lamnapharma.com, consolidatedmessenger.com); What I sell (e.g. supply-chain planning software); Target revenue band (optional) (e.g. $5B–$150B); Competitor (optional) (e.g. Kinaxis, o9 Solutions)

### Detailed prompt

```text
Act as my territory planning analyst. Use Draup for Sales for every fact. No outside knowledge unless I ask, labelled.

INPUTS (edit these)
- Accounts: [Up to 25 websites, e.g. wideworldimporters.com, lamnapharma.com, consolidatedmessenger.com]
- What I sell: [One line, e.g. supply-chain planning software; skip if saved in setup]
- Target revenue band (optional): [e.g. $5B–$150B]
- Competitor (optional): [e.g. Kinaxis, o9 Solutions]

STEPS
1. Look up the accounts by website, 10 per lookup. A website that returns nothing: look it up by name once and show the match score; prefer the parent, and ask if the score is under 0.8 or the match is a subsidiary. Never drop an account silently.
2. Take revenue, growth, Opportunity Index, hiring %, workforce growth and industry.
3. Map [What I sell] to 1–3 Draup workloads and say which. For each account, pull 12-month postings in those workloads (one small lookup each) and rank them.
4. With competitors named, find which accounts list their products (one lookup), then check usage in my workloads for the top 10 by Fit.
5. For the top 10 by Fit, count distinct dated 90-day news events with the company as actor (tied to [What I sell] counts double). Others: "not checked", 8 points.
6. Score and tier (re-tier rule, then fit gate).
7. At the top account, pull the top 3 leaders in the function closest to [What I sell] and its most important 90-day news item.

OUTPUT
- Bottom line: 2 sentences — the A accounts and what they share.
- Recommended next step: a person from step 7 (name and title), what to do, and the dated why-now; if none, say so.
- Table: Tier | Account | Total (Fit + Timing) | Strongest driver | Weakest driver. By total.
- One-line reason per A account.
- Gaps: what Draup didn't have, to ask in discovery.
- Detail: per-account values (postings, competitor usage, news count), rubric, "Data flags" (missing values, name matches with scores, subsidiaries, possibly inactive, fit-gate caps).

RULES
- Rubric (editable defaults). FIT 50: relevance 20 (postings in my workloads: list's top third 20, middle 10, else 0); competitor installed 5 (High or Medium in my workloads 5, High or Medium elsewhere 2, Low or none 0: a displacement play); Opportunity Index 10 (score); revenue in band 10 (in 10, within 2x 5, else 2; 10 if no band); revenue growth 5 (over 5% 5, 0–5% 3). TIMING 50: news 20 (0, 1–2 = 8, 3–5 = 14, 6+ = 20); hiring % 15 (over 10% 15, 5–10% 10, 2–5% 5); workforce growth 15 (over 3% 15, 0–3% 10, −3–0% 5).
- Leave out IT spend (modelled from revenue).
- Tiers: A 70+, B 50–69, C under 50. If more than half the list lands in one tier, re-tier by rank (top 30% A, next 40% B, rest C) and say so.
- Fit gate, applied last: Fit under 25 of 50 caps an account at C, whatever its Timing; show "low fit" as its weakest driver.
- Missing value: half points, flagged.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Date every fact. If Draup has no data, write "Not in Draup"; never fill gaps from memory. If a name returns nothing, retry once with Draup's spelling and say which worked.
- News: the company must be the actor; drop stock chatter, politics, charity, awards, passing mentions, look-alikes, sister companies and re-dated stories; keep anything bearing on What I sell. Conflicting sources: say so; single-source figures are unverified.
- People: full profile titles that fit the function; flag subsidiary or branch staff and mark C-level profiles that don't fit the parent (tenure, past employers) "verify", out of copy. No economic buyer? Check the next page of 10 for Chief, EVP, CIO or "Head of". Data lags about 3 months; professional information only. Never show or use the demographic fields (gender, ethnicity, age), emails, phones or social links some profiles carry. End any list of people with one line: profiles found in the function, pages read, and how many were dropped and why.
- If an account sells technology or services, drop priorities, news and hiring about what it sells; never pitch it its own category.
- Phone-first: bottom line and next step first; up front at most 2 tables (5 columns, 10 rows), the rest under "Detail"; about 450 words including tables, then offer more.
```

### Quick version

```text
Bottom line and next step (named person, dated why-now) first. Tier [Accounts] for [What I sell] on fit (postings in my workloads, installed [Competitor]) and timing; Fit under 25 caps at C; show any name-matched website's score.
```

### Follow-ups

- Change the rubric: relevance 30, Opportunity Index 0, and rerun.
- For my A accounts, give one why-now signal each from the last 60 days.
- Count news events for the accounts marked "not checked".
- Build a one-page account brief for the top-scoring account.

### Tips

- The rubric is in the prompt on purpose. Change the weights to match how your team actually wins.
- Use websites, not names. Some parent companies use unusual domains (for example a home. or group. prefix), and some websites land on a subsidiary; if a website fails, the answer shows the name match and its score so you can check it.
- The fit gate stops a busy but irrelevant account (lots of news, little hiring in your workloads) from reaching the A or B tier.

## Carve balanced territories by geography

- **id:** `plan-territories`
- **What you get:** An industry-and-country account list, counted first, cleaned of holding and private-equity firms, and split into territories by HQ region, then balanced to within 10% on Draup-estimated IT spend, revenue or count.
- **Use it when:** Advanced: annual territory planning or when a new rep joins; best run by RevOps or a sales leader. Use "Tier my accounts by fit and timing" instead to rank a list you already own.
- **Team and stage:** Sales › Territory planning
- **Format:** Chat answer (any AI)
- **Best for:** Sales Leader & RevOps
- **Time:** 4–6 min
- **Inputs:** Vertical (e.g. Insurance, or Multiline Retail); Country (e.g. United States of America); Minimum employees (e.g. 10000); Number of territories (e.g. 3); Balance on (optional) (e.g. revenue); Accounts already owned (optional) (e.g. humongouslife.com, contosoinsurance.com)

### Detailed prompt

```text
Act as my RevOps territory planner. Use Draup for Sales for every fact. No outside knowledge unless I ask, labelled.

INPUTS (edit these)
- Vertical: [Draup industry or sub-industry, e.g. Insurance, or Multiline Retail]
- Country: [HQ country in full, e.g. United States of America; default: my territory from setup]
- Minimum employees: [e.g. 10000]
- Number of territories: [e.g. 3]
- Balance on (optional): [Draup-estimated IT spend (default), revenue or account count]
- Accounts already owned (optional): [Websites to exclude, e.g. humongouslife.com]

STEPS
1. Confirm Draup's names for the industry (or sub-industry) and country. If a broad industry mixes businesses I don't sell to (e.g. restaurants and cruise lines inside travel), say which and offer a sub-industry.
2. Count first: companies whose primary industry is [Vertical], HQ in [Country], with [Minimum employees]+ staff. If more than 100, stop and ask me to raise the threshold.
3. Pull them 10 at a time, largest first by the balance measure: HQ metro, employees, revenue, Draup-estimated IT spend.
4. Remove accounts already owned (match by website). Remove non-operating holding companies, conglomerates and private-equity or investment firms, and list them. Merge subsidiaries into parents. Flag misfiled companies (HQ, description or sub-industry doesn't fit what I sell) and possibly inactive ones.
5. Group accounts by HQ region (e.g. Northeast, Southeast, Central, West; or metros if there are more than 4 territories). Assign whole regions to territories, then move single accounts only if a territory is more than 10% off balance; list every move.
6. Count companies of the same size and country that have [Vertical] only as a secondary industry; list up to 5 that genuinely operate in it as "Consider adding". Don't assign them.

OUTPUT
- Bottom line: 2 sentences — universe size and how even the split is.
- Recommended next step: who on my team does what, by when (e.g. "RevOps lead reviews the moves with the three regional managers this week"). No account why-now needed.
- "Territory summary": Territory | Regions and main metros | Accounts | Total (USD M, fiscal year) | Share.
- "Moves for balance": each single account moved, from and to, and why.
- Gaps: what Draup didn't have — worth checking in our CRM.
- Detail: one table per territory (Account | HQ metro | Employees | Revenue | IT spend); "Removed" (holding, private-equity, owned); "Consider adding"; "Data flags" (misfiled, possibly inactive, no IT spend so placed by revenue, how many matches lack size data).

RULES
- Size limits drop companies with no workforce figure (often large private firms or mutuals); report how many and offer to include them.
- IT spend is a Draup estimate, often modelled from revenue, so balancing on it is close to balancing on revenue; say so.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Date every fact. If Draup has no data, write "Not in Draup"; never fill gaps from memory. If a name returns nothing, retry once with Draup's spelling and say which worked.
- Quarter and year labels follow the company's fiscal calendar and can run ahead of the calendar year; say so when they do.
- Pull lists 10 at a time; count first when a list could be long; every total applies all my conditions.
- Parent companies only; merge subsidiaries and alternate names of one company.
- Phone-first: bottom line and next step first; up front at most 2 tables (5 columns, 10 rows), the rest under "Detail"; about 450 words including tables, then offer more.
```

### Quick version

```text
Bottom line and next step first. Count [Vertical] companies (primary industry) headquartered in [Country] with [Minimum employees]+ staff, drop owned, holding and private-equity firms, and split the rest into [Number of territories] territories by HQ region, balanced within 10%.
```

### Follow-ups

- Rebalance on account count instead.
- Add Draup's Opportunity Index score and show the top 5 per territory.
- Tier each territory's accounts by fit to what we sell.
- Export the assignments as a table I can paste into a spreadsheet.

### Tips

- Geography comes first so each rep gets a coherent patch; balance is then fixed with a few named moves you can argue about.
- Large suppliers whose main industry is different won't appear in the main list. Check "Consider adding".
- Balancing on spend favours fairness of opportunity; balancing on count favours fairness of workload. Pick one.

## Brief for a C-level pursuit meeting

- **id:** `plan-cxo-pursuit-brief`
- **What you get:** A one-page pursuit brief for a C-level meeting: the 3 workloads to lead with, the buyers, incumbents, a Go or Not-yet evidence check, what to learn in meeting 1 and a 90-day plan.
- **Use it when:** You have, or want, a meeting with a CIO, CTO, COO or other C-level buyer on a large pursuit.
- **Team and stage:** Sales › Discovery & meetings
- **Format:** Chat answer (any AI)
- **Best for:** Account Executive, Services, SI & Staffing Seller, Sales Leader & RevOps, Presales & Solutions
- **Time:** 4–6 min
- **Inputs:** Company (e.g. lamnahealthcare.com); Business function (e.g. IT); What I sell (e.g. AI-led application modernisation services)

### Detailed prompt

```text
Act as my pursuit lead. Use Draup for Sales for every fact. No outside knowledge unless I ask, labelled.

INPUTS (edit these)
- Company: [Website, e.g. lamnahealthcare.com]
- Business function: [The executive's function, e.g. IT for a CIO]
- What I sell: [One line, e.g. AI-led application modernisation services; skip if saved in setup]

STEPS
1. Find the company by website (no result: try its name once and show the match score). Confirm it's the parent, not a subsidiary or sister company; if several match, ask me. Use Draup's exact name from then on.
2. Money: latest fiscal-year revenue (USD at Draup's rate) and growth.
3. Priorities in [Business function] from the 4 most recent quarter labels in the data; count how many involve each workload.
4. For the top 6 workloads, pull engagements, leading providers and the top provider's tier.
5. Pick 3 lead workloads: most evidence, best fit to [What I sell], no strategic incumbent. Skip catch-alls.
6. Buyers: up to 6 senior leaders in [Business function] (10 per page, up to 3 pages), plus director-plus moves in 6 months narrowed by those workloads. If no C-level, EVP or "Head of" appears, pull the next page of 10 once, look for Chief, EVP or CIO titles and say what you found.
7. Timing: the most important news item from the last 90 days where [Company] is the actor.

OUTPUT
- Bottom line: 2 sentences — the case and the opening angle.
- Recommended next step: one buyer from step 6 (name and title), what to do, and why now (the step-7 item or another dated fact). If none turned up, say so.
- "Lead with": Workload | Priority evidence (quarter) | Incumbent and tier | Our angle.
- "Buyers": Name | Full title | Why they matter | Recent move.
- "Evidence check: Go / Not yet": Go if 2+ matching priorities sit in the 2 latest quarter labels, a reachable senior buyer exists, and a lead workload has no strategic incumbent (editable default); else Not yet and what would change it.
- Gaps: what Draup didn't have, to ask in discovery.
- Detail: money context; "What we must learn in meeting 1" (3 questions); "90-day plan" (two actions per 30 days).

RULES
- In banking and consulting, VP and SVP are mid-level; economic buyers are MD, EVP, "Head of" or C-level.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Date every fact. If Draup has no data, write "Not in Draup"; never fill gaps from memory. If a name returns nothing, retry once with Draup's spelling and say which worked.
- Quarter and year labels follow the company's fiscal calendar and can run ahead of the calendar year; say so when they do.
- Engagements are "active engagements (Draup-derived)", not contracts; never quote outsourced headcount.
- Rank providers by engagements yourself.
- Pull lists 10 at a time; count first when a list could be long; every total applies all my conditions.
- News: the company must be the actor; drop stock chatter, politics, charity, awards, passing mentions, look-alikes, sister companies and re-dated stories; keep anything bearing on What I sell. Conflicting sources: say so; single-source figures are unverified.
- People: full profile titles that fit the function; flag subsidiary or branch staff and mark C-level profiles that don't fit the parent (tenure, past employers) "verify", out of copy. No economic buyer? Check the next page of 10 for Chief, EVP, CIO or "Head of". Data lags about 3 months; professional information only. Never show or use the demographic fields (gender, ethnicity, age), emails, phones or social links some profiles carry. End any list of people with one line: profiles found in the function, pages read, and how many were dropped and why.
- If an account sells technology or services, drop priorities, news and hiring about what it sells; never pitch it its own category.
- Phone-first: bottom line and next step first; up front at most 2 tables (5 columns, 10 rows), the rest under "Detail"; about 450 words including tables, then offer more.
```

### Quick version

```text
Bottom line and next step (named buyer, dated why-now) first. Build a C-level pursuit brief for [Company]'s [Business function] leader: 3 workloads to lead with (priorities plus incumbents), buyers, a Go or Not-yet check, meeting-1 questions and a 90-day plan.
```

### Follow-ups

- Write 5 hypothesis-led questions for the executive, each citing a fact from the brief.
- Pick a co-sell partner for the first lead workload.
- Turn the brief into a 3-slide executive summary.

### Tips

- The evidence check is in the prompt. Tighten or loosen it to match how your team qualifies large pursuits.
- Check each buyer's full title yourself. Seniority tags can overstate.

## AI readiness against close peers

- **id:** `plan-ai-readiness`
- **What you get:** A read on the account's AI hiring, priorities, new tools and outsourced AI work, its AI hiring compared with up to 4 close peers, and who to raise it with.
- **Use it when:** You sell AI, data or automation and need a maturity read or a peer comparison.
- **Team and stage:** Sales › Account research; Marketing › Account-based marketing
- **Format:** Chat answer (any AI)
- **Best for:** Account Executive, Presales & Solutions, Services, SI & Staffing Seller, Marketing & ABM
- **Time:** 4–6 min
- **Solution area:** Generative AI
- **Inputs:** Company (e.g. lamnahealthcare.com); What I sell (e.g. enterprise generative AI platform); Peers (optional) (e.g. treyresearch.org, adatumbio.com, treyresearch.net, lamnabio.com)

### Detailed prompt

```text
Act as my AI market analyst. Use Draup for Sales for every fact. No outside knowledge unless I ask, labelled.

INPUTS (edit these)
- Company: [Website, e.g. lamnahealthcare.com]
- What I sell: [One line, e.g. enterprise generative AI platform; skip if saved in setup]
- Peers (optional): [Up to 4 websites, e.g. treyresearch.org, adatumbio.com; blank = Draup's closest competitors]

STEPS
1. Find the company by website (no result: try its name once and show the match score). Confirm it's the parent, not a subsidiary or sister company; if several match, ask me. Use Draup's exact name from then on.
2. Peers, in one company-list lookup: my websites, or the account's top competitors in its primary industry, keeping the 4 closest in revenue (0.3–3x, editable default), with workforce.
3. Account deep-dive: "Artificial Intelligence & Data Science" postings (12 months, monthly); AI, Generative AI or Machine Learning priorities (count, latest two with quarter); AI tools newly detected in 12 months (up to 5, no generic tools such as chat assistants or office add-ons); outsourced AI engagements and top 3 providers.
4. For each peer, pull only AI & Data Science postings with the monthly trend.
5. Compare AI postings per 1,000 employees; under 10% apart is level (editable default).
6. People and timing: at [Company], pull the top 3 leaders in the function that owns AI and data (often IT) and the most important news item from the last 90 days where it is the actor.

OUTPUT
- Bottom line: 2 sentences — where the account stands and the opening for [What I sell].
- Recommended next step: a person from step 6 (name and title), what to do, and why now (the dated news item or another dated fact); if none turned up, say so.
- "Peers": Company | AI postings (12 mo) | Per 1,000 employees | Trend | Read (Ahead, Level or Behind). Account first.
- "Account deep-dive": 4 dated bullets — AI postings and trend, AI priorities, new AI tools, outsourced AI work.
- "Questions to raise": 3, each naming a peer and a number.
- Gaps: what Draup didn't have, to ask in discovery.
- Detail: peer workforce figures and "Why this matters for [What I sell]" (2 bullets and one peer-evidence sentence).

RULES
- Compare peers on AI hiring only. Tool additions are newly detected, not confirmed rollouts.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Date every fact. If Draup has no data, write "Not in Draup"; never fill gaps from memory. If a name returns nothing, retry once with Draup's spelling and say which worked.
- Quarter and year labels follow the company's fiscal calendar and can run ahead of the calendar year; say so when they do.
- Engagements are "active engagements (Draup-derived)", not contracts; never quote outsourced headcount.
- Pull lists 10 at a time; count first when a list could be long; every total applies all my conditions.
- Postings are openings, not hires; skip the partial first and last months and compare the last 5 full months with the 5 before.
- News: the company must be the actor; drop stock chatter, politics, charity, awards, passing mentions, look-alikes, sister companies and re-dated stories; keep anything bearing on What I sell. Conflicting sources: say so; single-source figures are unverified.
- People: full profile titles that fit the function; flag subsidiary or branch staff and mark C-level profiles that don't fit the parent (tenure, past employers) "verify", out of copy. No economic buyer? Check the next page of 10 for Chief, EVP, CIO or "Head of". Data lags about 3 months; professional information only. Never show or use the demographic fields (gender, ethnicity, age), emails, phones or social links some profiles carry. End any list of people with one line: profiles found in the function, pages read, and how many were dropped and why.
- If an account sells technology or services, drop priorities, news and hiring about what it sells; never pitch it its own category.
- Phone-first: bottom line and next step first; up front at most 2 tables (5 columns, 10 rows), the rest under "Detail"; about 420 words including tables, then offer more.
```

### Quick version

```text
Bottom line and next step (named person, dated why-now) first. Read [Company]'s AI readiness: AI postings and trend, AI priorities, new AI tools and outsourced AI work. Then compare AI hiring per 1,000 employees with up to 4 peers.
```

### Follow-ups

- Show the 10 most recent AI postings at [Company], with title, date and location.
- Which leaders at [Company] own the AI priorities?
- Write a 120-word peer-comparison email to the person in the next step.

### Tips

- A low AI hiring rate alongside several AI priorities often means the work is outsourced or not yet staffed. Both are openings.
- Pick peers the buyer actually watches. Paste their websites if Draup's competitors don't fit.
