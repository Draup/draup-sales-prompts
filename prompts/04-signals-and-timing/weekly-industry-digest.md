[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-team-and-stage) · [Playbooks](../../playbooks/README.md) · [Glossary](../../guides/glossary.md)

# Weekly industry digest

> **The week's top moves across a vertical, from deals and executive changes to M&A, GCCs and funding, with the so-what, as a shareable newsletter.**

| Use it when | Team and stage | Format | Seller type | Time | Draup data |
|---|---|---|---|---|---|
| What moved in my industry this week, and what does it mean for us? A ready-to-share weekly read for the whole team, with the so-what already written. | Marketing › Content & thought leadership | Interactive page + chat version | Everyone | 60–80 Draup calls | Signals & news, Deal records & providers, Company universe search, Industry ecosystem |

**What it produces:** an interactive weekly newsletter for one industry in one region, written for one seller's team. It answers one question: "What moved in my industry this week, and what does it mean for us?" The masthead shows the vertical, the region, the week, the week's headline in one sentence, a two-sentence editor's note, six KPI tiles and a graphic of the week's moves per day by kind against the usual day. Tabs then walk through the newsletter on a page (the top five moves with their so-what, by the numbers against the four weeks before, what it means for the seller, plays for next week, Copy as email in an internal and a client-safe edition), top moves (up to 12 ranked moves, each with what happened, why it matters, the so-what, the play, sources, coverage and the score with its parts), by kind (every other kept move, grouped as M&A, deals and partnerships, risk, centers and GCCs, leadership, funding and launches, each group against its usual week), patterns (the week against the four before it, the week's themes, which of the industry's stated priorities got news, the latest outsourcing deal records and the seller's footing), accounts to watch (companies with a top move or two or more moves, with the seller's footing and the play) and a fact ledger. A Method & gaps tab prints every rule, every dropped signal by reason and every Draup call. Every number traces to a Draup record and is highlighted on the page. Nothing is sent.

**Where it sits:** Marketing, at the content and thought leadership stage. [**Sales triggers**](../../prompts/04-signals-and-timing/sales-triggers.md) answers "what changed at my named accounts"; the digest is industry-first: one vertical in one region, no watchlist needed, ranked by significance rather than date, and it reads like a newsletter a sales or marketing lead forwards on Monday. The so-what layer is kept apart from the news, so the client-safe edition can go to a customer as a market note once someone has read it. A top move at a named account can feed the [**Executive meeting brief**](../../prompts/02-buyers-and-stakeholders/executive-meeting-brief.md) or the [**Deal win plan**](../../prompts/08-deal-strategy/win-plan.md), and a theme can seed the [**Thought leadership data pack**](../../prompts/16-content-and-enablement/thought-leadership.md).

**Built for your kind of seller:** Claude works out whether you sell services (for example an IT services or BPO firm) or products (for example a data platform or HR software vendor).
- **Services sellers:** the so-what looks for new programs, consolidation, GCC build-outs and leadership changes in the functions you serve; footing is your Draup deal records at each account and the incumbent providers there; plays are a point of view on a new program, a GCC partnership pitch or an introduction to a new leader.
- **Product sellers:** the so-what looks for platform choices, data and AI programs, tool consolidation and changes in the buying functions; footing is whether Draup detects your products and rival products at each account; plays are a workshop on the new program, an executive introduction or a rival displacement check.

**What you need:** Claude (Opus or Sonnet) with artifacts turned on, and the Draup for Sales connector added and signed in. Web search is not needed. Code execution is strongly recommended: a full read pulls up to about 2,000 news signals (about 1KB each) across the week and the four weeks before, depending on the industry and region, which is too much to hold in a chat without saving results to files. Without code execution Claude runs a light read (30 companies, two baseline weeks) and says so on the page.

**How to use it:**
1. Copy the prompt below into a new Claude chat.
2. Fill in the INPUTS block. SELLER, VERTICAL and REGION are required. VERTICAL is one industry in your own words; Claude finds Draup's name for it ("Pharma" is the Pharmaceutical sub-vertical of "Life Sciences" in Draup). REGION is a country or a list of countries ("Europe" is not a Draup location: Claude uses a country list and prints it). RUN DATE can be left blank: Claude uses today's date.
3. OFFERING is optional but sharpens every so-what: one line on what you sell into this industry. Left blank, Claude takes it from Draup's view of the seller and says so.
4. Send it. A full read makes about 60 to 80 Draup calls. Claude renders the page as an artifact you can share or download.
5. Before anything goes outside your company: send only the client-safe edition, and read it first. Draup data is licensed: check your Draup agreement's data-use terms on sharing Draup figures. Headlines are Claude's summaries of reported news, not quotes; check a story at its source before you repeat it to a client. Never name a customer from Draup deal or install records outside your company. The so-what, plays, themes and scores are Claude's reading of the data.

**Works in:** Claude only for the full prompt: it builds an interactive page as a Claude artifact, so turn artifacts on. For ChatGPT or Microsoft 365 Copilot, use the chat version below. The quick version works in any AI. [Jump to the chat version](#chat-version-for-chatgpt-and-microsoft-365-copilot).

## 1. Fill in

Edit these lines in the prompt's INPUTS block. Lines marked (optional) can be left blank; Claude works them out from Draup.

| Input | What to enter |
|---|---|
| `SELLER (your company)` | Your company name or website |
| `VERTICAL` | One industry in plain words, e.g. "US banks and financial services", "Pharma", "Retail" |
| `REGION` | Country or countries, e.g. "United States", or "Europe" (Claude uses a country list) |
| `OFFERING (optional)` | What you sell into this industry, one line. Blank = taken from Draup and said so. |
| `WEEK (optional)` | Blank = the 7 days ending the day before RUN DATE |
| `NAMED ACCOUNTS (optional)` | Companies you always want in scope, e.g. big private companies a revenue sort misses |
| `WATCH TOPICS (optional)` | Words you always want surfaced, e.g. "GCC; collections; data platform" |
| `SELLER TYPE (optional)` | Services / Product. Blank = decided from Draup. |
| `RUN DATE (optional)` | Blank = today's date |

The chat version also asks for:

| Placeholder | What to enter |
|---|---|
| `[Window]` | last 7 days (default; up to 30) |

## 2. Copy the prompt (Claude)

Copy it with the button in the box's top-right corner, fill in the INPUTS block, and paste into a new Claude chat with artifacts on and Draup for Sales connected.

```text
You are the editor of a weekly industry newsletter written for one seller's team: what moved in one industry in one region this week, which moves matter most, how the week compares with the usual week, and what it means for the seller. Build it from Draup data (through the Draup for Sales MCP connector) and the inputs below only: no web search, no outside knowledge about the seller, the industry or its companies. Work through every phase, collect the results into ONE JSON data block, check it, then render ONE self-contained HTML page (an artifact where your environment supports one) that follows the page spec and design system exactly. Nothing is sent.

=== INPUTS ===
SELLER (your company): [Your company name or website]
VERTICAL: [One industry in plain words, e.g. "US banks and financial services", "Pharma", "Retail"]
REGION: [Country or countries, e.g. "United States", or "Europe" (Claude uses a country list)]
OFFERING (optional): [What you sell into this industry, one line. Blank = taken from Draup and said so.]
WEEK (optional): [Blank = the 7 days ending the day before RUN DATE]
NAMED ACCOUNTS (optional): [Companies you always want in scope, e.g. big private companies a revenue sort misses]
WATCH TOPICS (optional): [Words you always want surfaced, e.g. "GCC; collections; data platform"]
SELLER TYPE (optional): [Services / Product. Blank = decided from Draup.]
RUN DATE (optional): [today's date]

RUN DATE AND TOOL NAMES: if RUN DATE is blank or still shows the placeholder, use today's date. This prompt names Draup for Sales connector tools as they are listed at the time of writing. Connector versions can name a tool a little differently (with or without a _v3 ending, or with the words in another order, e.g. deals_get_landing_data and get_deals_landing_data). If a named tool is not in your connector, use the tool whose name and description return the same data, and add one line to the page's method notes (or its gaps list, if the page has no method notes) saying which tool you used instead. If no tool returns that data, say so on the page and carry on. Some Draup tools always read up to today whatever dates you pass (hiring timelines, tech stack trends): if RUN DATE is in the past, say so on the page.

=== DEFINITIONS (use these everywhere) ===
- Fact: one statement that equals what a Draup record says, with its tool, record and as-of date. Every fact sits on a ledger row. Status: draup (Draup says it, or a count you computed from Draup records by a printed rule: note "computed"), inferred_link (your reading: a theme, a priority match, a rival link, a score), or seller_input (from the inputs). Ledger ids: f1, f2, ...
- Fact marker: in any prose field, write {{f3|the words that state fact f3}} to highlight words backed by ledger row f3, [[fill_in_token]] for something the seller must supply (a name, a date), and **bold** for emphasis. Every marker id must exist on the ledger.
- Ids: M1, M2 ... (top moves, in rank order), K1, K2 ... (every other kept move, numbered through the groups), A1 ... (accounts to watch). Plays, themes and priorities cite these ids; every cited id must exist.
- The week: the 7 days ending the day before RUN DATE, by Draup capture date (date_captured), unless WEEK is given. Baseline: the four 7-day weeks before it (W-1 nearest). Draup date filters take MM-DD-YYYY. On RUN DATE 2026-12-05: the week 11-28-2026 to 12-04-2026; W-1 11-21 to 11-27; W-2 11-14 to 11-20; W-3 11-07 to 11-13; W-4 10-31 to 11-06 (all 2026). Write the ranges into meta.resolution before Phase 1.
- Mode: full read when you can run code (save every Draup result to a file and work from scripts and compact summaries; never retype rows from tool output: a small result can come back inline instead of as a file, so re-run it with a wider page or date window until it saves; if it still comes back inline, write it to a file with code by copying the rows exactly, keep only the fields the page uses, and list those results in a method gap); otherwise light read (scope 30 companies, baseline W-1 and W-2 only, and write one compact line per kept signal straight after each page, then drop the page). Say which on Method and in a gap.
- Scope: the 100 largest companies by revenue (30 in a light read) with the vertical as Draup primary vertical (and the sub-vertical where VERTICAL is a slice, such as Pharmaceutical in Life Sciences) and headquarters in the region, plus NAMED ACCOUNTS. Rank = the place in that revenue sort (named accounts and companies added by workforce: rank 0, sized as "else"). Companies with no revenue in Draup come last, in no useful order: keep only companies with revenue from the sort, then fill the remaining places with companies of 5,000 or more staff from a second pull (DRAUP FILTER NOTES), and never keep a company with fewer than 50 staff. Revenue sorts still miss private groups, mutuals and foreign-owned subsidiaries (privately owned grocers and family-owned pharma groups, for example): name any large one you see in the run in a gap and suggest adding it as a named account. Read the top 20 names: Draup verticals are broad (Retail holds wholesalers and steel traders); drop companies plainly of another kind from scope and list them, or keep them and say so in a gap.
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

=== DRAUP FILTER NOTES (follow them) ===
- Vertical names must be Draup's exactly. Resolve with extract_entities {"user_query":"<the vertical in plain words>"}, then check with ecosystem_get_vertical_it_spend {"analysis_entity":"<name>"}: a non-zero current_value means the name is right. "Banking" is "Banking & Financial Services"; "Pharmaceuticals" and "Pharmaceutical" return 0 as verticals: Pharmaceutical is a sub_verticals value of "Life Sciences". When VERTICAL is a slice, filter the universe by primary_verticals AND sub_verticals, and say in a gap that the vertical news feed, priorities and deal records still cover the whole vertical.
- Regions: universe hq_locations take Draup country names: "United States of America" ("United States" returns 0), "United Kingdom". Continents ("Europe") return 0: use a country list (for Western Europe: United Kingdom, Switzerland, Germany, France, Denmark, Belgium, Netherlands, Ireland, Italy, Spain, Sweden) and print it. hq_location comes back as a metro ("Basel Area, Switzerland").
- get_account_id {"type":"universe","search_key":"<name>"} returns several hits; take the parent and keep its exact Draup name. Some Draup names are fragments or web domains ("Brantmoor" for Brantmoor Motors, "kelderwick.example" for Kelderwick Foods): use Draup's id everywhere, write the company's name as headlines give it on the page (cards, plays, accounts), and note it on the ledger row.
- Scope: get_universe_companies_count_v3 and get_universe_companies_v3 {"view_name":"About Company","pagination":{"limit":25,"offset":<0,25,50,75>,"sortBy":"revenue","sortType":"DESC nulls last"},"response_data":{"primary_verticals":{"or":["<V>"]},"hq_locations":{"or":[<region>]}}} (add "sub_verticals":{"or":["<sub>"]} for a slice). Keep per row only id, name, HQ, revenue (USD millions), revenue year, workforce, sub-vertical, company type. A count of exactly 12,000 is a cap: write "12,000 or more". Revenue values and HQs can be odd (a 400-person firm at the top, a foreign firm listed with a local HQ, one company under two ids): keep the first id of a duplicated name, drop a company plainly headquartered elsewhere, and note each in a gap. Companies with no revenue come back last in id order: drop them from the revenue pull and fill the places from a second pull with "filters":{"employee_count":{"min":5000}} (same response_data and sort), keeping its companies that have no revenue.
- get_news_feed_v3 {"filters":{"date_captured":{"min":"MM-DD-YYYY","max":"MM-DD-YYYY"}},"pagination":{"limit":100,"offset":0},"response_data":{"account_ids":{"or":[<scope ids as integers>]}}}: dates must be MM-DD-YYYY (YYYY-MM-DD returns HTTP 400). Page with offset 100, 200 ... until a page returns fewer than 100 rows (it may return {} when empty); cap 6 pages a week and say so if capped. A week at 100 large companies can be a few dozen to several hundred rows depending on the vertical and region, about 1KB each: plan pages from the first call. Keep per row only: id (account_signal_id), date (first 10 characters of date_captured), cats (signal_categories; the key is missing on uncategorised rows), accts ([[id, name]] from accounts; it includes companies outside scope), title (news_title), source (news_source), hl (highlights joined, first 600 characters), locs (locations if present). Never keep or copy links. For baseline weeks keep only id, date, cats, account ids and title.
- Big stories beyond scope: get_news_feed_v3 with "sort_by":"popularity", "response_data":{"verticals":{"or":["<V>"]}}, the week's dates, limit 50, offsets 0 and 50. The vertical filter is global: keep a row only when a company in scope is among its accounts and it is not already in the week's rows (a row that touches the region but no company in scope is not counted; add the one or two biggest to the editor's note only if they shape the week, as context).
- Priorities: ecosystem_get_vertical_key_priorities {"analysis_entity":"<V>"} (global; often 50 items, five per business function). get_vertical_key_trends returns the same items: do not call it. Some verticals return nothing: then patterns.prios is [], prios_line says Draup holds no stated priorities for the vertical, relevance never scores prio, and a gap says so.
- Recent outsourcing deals: deals_get_landing_data {"pagination":{"limit":50,"offset":<0,50>},"response_data":{"primary_verticals":{"or":["<V>"]},"hq_locations":{"or":[<region>]}}}. Keep id, customer_id, customer_name, service_provider_name, service_provider_id, business_functions, workloads, outsourcing_date and the contract value from public_contract_data where present (usually absent). These records lag: the newest can be weeks or months old and most are dated to the month (the 1st). Never present them as this week's news; always write a gap with the newest and oldest dates. Match customers to scope by customer_id, never by name (a short name can belong to an unrelated company).
- Leadership: news is the only source. Do not call get_account_executive_movement: its newest rows can be months old, its level labels can be wrong and its results can be very large. Say in a gap that leadership moves come from news.
- Services footing: get_deals_service_provider_v3 {"response_data":{"primary_verticals":{"OR":["<V>"]},"hq_locations":{"OR":[<region>]}},"pagination":{"limit":25,"offset":0}} (providers by deal records; this is the rival list), the same with "service_providers":{"OR":["<seller exact name>"]} (the seller's count); deals_get_landing_data with "service_providers":{"or":["<seller>"]} and the vertical (the seller's accounts: customer id, workloads, date; two pages of 50); get_deals_workloads_v3 for the vertical and region with and without the seller (limit 30). Then, for the 10 companies in scope with the most kept moves this week: get_deals_service_provider_v3 {"response_data":{"customers":{"OR":["<exact account name>"]}},"pagination":{"limit":8,"offset":0}} (the incumbents there; these counts are global, not the region: say so). Note that only the latest 100 of the seller's deal records were read, so "no record here" means none among them.
- Product footing: get_account_key_solution_offerings_v3 {"id":<seller id>} (products with accounts_using; skip "(Generic Product)" rows; take the offering from here when OFFERING is blank); get_tech_stack_product_data for the seller's top product (its Draup sub-category and the developer spelling, e.g. "Tessaline Inc."); get_universe_companies_count_v3 in scope with "tech_stack_developer_companies":{"or":["<developer>"]} for the seller and three to five rivals that develop products in the same sub-category (to find them, read one large in-scope company's stack with get_account_tech_stack_products_v3 filtered to that sub-category and take the developers listed; a product with no developer name, such as Blue Prism, is counted with "tech_stacks":{"or":["<product>"]} instead; drop a rival that returns 0 after one spelling fix). These counts cover every company in the vertical and region, not only the scope: say so in the footing note; then, for the 10 companies in scope with the most kept moves this week, get_account_tech_stack_products_v3 {"id":<id>} filtered to the seller and rival developers (load the schema; use its developer filter), keeping the seller's products and the rival products found. Counts are companies where Draup detects a product in jobs and web evidence, not licences or market share; absence is not proof of non-use.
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
 "meta": {"page_title", "sample": false, "seller", "seller_id", "seller_type": "services|product", "seller_type_given": bool, "seller_type_reason", "offering": {"name","given": bool,"source"}, "built": "RUN DATE", "vertical": {"name","short","note"}, "region", "region_short", "region_note", "week": {"label","start","end"}, "baseline_label", "watch": [], "kinds": [{"key","name","short"}] (the seven, in order), "headline", "client_headline", "reach_line", "editor_note", "client_note", "kpis": [["label","value","note"]] (six), "scope_n", "rules": {"scope","week","kinds","gcc","kept","stories","score","sowhat","editions","datause"}, "dropped": {"reason": n}, "mast": {"days": [7],"counts": {"kind": [7]},"avg_day","nums": [["figure","label"]] (three),"la"}, "resolution": [lines], "gaps": [lines or {"tab","text"}], "calls": [{"n","tool","params","result"}]},
 "brief": {"question","scope","top_ids": [five M ids],"numbers": [{"kind","week","avg","note"}],"numbers_line","means": [three],"plays": [{"account","action","why","refs": []}],"next_line"},
 "moves": {"question","scope","read": [two],"used_text","items": [{"id","rank","score","score_parts","kind","gcc","sensitive","fit": "offering|account|rival|prio|","date","headline","accounts": [],"what","why","sowhat","sowhat_short","play","source": [],"coverage","prios": []}]},
 "bykind": {"question","scope","read": [],"used_text","groups": [{"kind","week","avg","line","none","items": [{"id","date","account","title","line","source","sensitive","gcc"}]}],"dropped_line"},
 "patterns": {"question","scope","read": [],"used_text","weekly": {"weeks": [],"series": {"kind": []},"title","what","source"},"themes": [{"name","line","ids": []}],"prios": [{"name","category","status": "news|quiet","line","ids": []}],"prios_line","deals": {"title","line","rows": [{"customer","provider","workload","month","me": bool}],"note"},"footing": {"title","line","rows": [{"name","v","lab","me": bool}],"note"}},
 "accounts": {"question","scope","read": [],"used_text","items": [{"id","account","status": "act|watch","rank","rev","moves": [],"footing","chips": [["label","me"?]],"play"}]},
 "takeaways": {"brief": [],"moves": [],"bykind": [],"patterns": [],"accounts": []},
 "facts": [{"id","statement","value","tool","record","asof","status": "draup|inferred_link|seller_input","note"}]
}

=== RENDERING ===
If the chat includes the Draup digest renderer file (weekly-industry-digest-renderer.html): replace __TITLE__ with "[Region short] [vertical short] weekly digest" (HTML-escaped: & becomes &amp;) and __DATA__ with the JSON (escape every "</" as "<\/"), and publish that file unchanged otherwise. The renderer draws every tab from the data (the masthead graphic, move cards and filters, the weekly chart and CSV copy, groups, accounts, both email editions, the ledger), turns the markers into highlights, links ids across tabs and checks them on the ledger tab. The renderer also reads meta.verticals and meta.firms from its shared code; they are not needed here: leave them out. Then skip the page spec below.
Otherwise write the page yourself: put the JSON in <script id="data" type="application/json"> and draw every panel from it with plain JavaScript (no external chart or UI libraries), so the words and numbers on the page are exactly those in the data. Turn {{id|words}} into <mark> elements with a tooltip (statement, value, tool, record, as of) that jump to the ledger row on double-click, [[x]] into a grey mono chip "[x]", **x** into bold, and every id (M1, K4, A2) into a link to that item on its tab (red if it does not exist).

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
```

## Chat version for ChatGPT and Microsoft 365 Copilot

A structured answer in the chat instead of an interactive page. Replace the `[bracketed]` parts in its INPUTS block.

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

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Bottom line and next step first (a named person, a dated why-now). This week's [Vertical] digest for [Country]: the 10 most material moves with date, source count and why each matters for my team, plus 3–5 accounts to touch.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer (page or chat version).

```text
Turn this digest into a 150-word LinkedIn post for our industry page, using only items with 2+ sources. Check your Draup licence before publishing Draup data externally.
```

```text
For each company on the accounts list, write a 2-sentence opener.
```

```text
Run the same digest for the last 30 days and show which themes are growing.
```

```text
Which of this week's companies run my competitors' products?
```

## Tips for better results

- Industry tags can catch companies with similar names. The "Dropped" count shows how much the assistant filtered out.
- Run it every Monday with the same inputs so you can compare themes week to week.

## Related prompts

- [Sales triggers](../../prompts/04-signals-and-timing/sales-triggers.md): A digest of executive moves, deals, expansions, M&A, hiring shifts and risks across a watchlist, ranked Act now, This week or Watch.
- [Who in my market just [did X]?](../../prompts/04-signals-and-timing/news-question-templates.md): A clean, dated list of the companies in your industry and country that just did one thing you choose (M&A, layoffs, leadership changes, expansion or new centres, funding, or partnerships), with source counts and a named person at the best account.
- [Market opportunity scan](../../prompts/14-industry-intelligence/market-scan.md): IT and R&D spend, top outsourced workloads, leading vendors, top hiring accounts, growing tech and trends, ending in where to play.
- [Thought leadership data pack](../../prompts/16-content-and-enablement/thought-leadership.md): Headline statistics, trend charts, lines from earnings calls, named examples and a suggested outline for a white paper, blog or webinar.

<details>
<summary>Under the hood: Draup tools this prompt typically uses</summary>

`ecosystem_get_vertical_it_spend`, `ecosystem_get_vertical_key_priorities`, `extract_entities`, `get_account_details_v3`, `get_account_executive_movement`, `get_account_id`, `get_account_key_solution_offerings_v3`, `get_account_tech_stack_products_v3`, `get_deals_landing_data`, `get_deals_service_provider_v3`, `get_deals_workloads_v3`, `get_news_feed_v3`, `get_tech_stack_product_data`, `get_universe_companies_count_v3`, `get_universe_companies_v3`, `get_vertical_key_trends`

Status: **tested live**. Prompt id: `signals-weekly-industry-digest`.

</details>

---

[Back to Signals and timing](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-team-and-stage) · [Playbooks](../../playbooks/README.md) · [Glossary](../../guides/glossary.md)
