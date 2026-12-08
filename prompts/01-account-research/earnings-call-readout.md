[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-team-and-stage) · [Playbooks](../../playbooks/README.md) · [Glossary](../../guides/glossary.md)

# Earnings call readout

> **A quarter-by-quarter readout of stated priorities, cost programmes, investment themes and quotable lines, mapped to your offerings.**

| Use it when | Team and stage | Format | Seller type | Time | Draup data |
|---|---|---|---|---|---|
| What did leadership tell investors this quarter, and what does it mean for us? Turns hours of transcripts into the client's own words, tied to what you sell, ready for the next conversation. | Sales › Account research, AM & CS › QBR / EBR | Interactive page + chat version | Everyone | 35–55 Draup calls | Company profile & financials, IT & R&D spend, Business priorities, Signals & news, Earnings-call transcripts, Hiring, talent & locations |

**What it produces:** an interactive earnings call readout on one listed company, written for your sales or account team. It reads the account's last four earnings calls (up to eight) and turns them into one story, from what leadership told investors to what your team says in the next meeting: a masthead with a thesis, six headline numbers and three headline messages, then 10 tabs with charts, a filterable quote wall and a Method & sources tab. Every quote on the page is checked word for word against Draup's transcript text before it is published. It answers one question: "What did leadership tell investors over the last few quarters, and what does it mean for us?"

**Where it sits:** Sales uses it in account research, beside the [**Account dossier**](../../prompts/01-account-research/account-dossier.md), when the account is a listed company. Account management and customer success teams use it before a client review: read it with [**QBR / EBR prep**](../../prompts/11-account-planning/qbr-prep.md) so the review opens with what the client's leadership has just told investors. Its headline messages and quotes also feed the [**Executive meeting brief**](../../prompts/02-buyers-and-stakeholders/executive-meeting-brief.md) and the [**Outreach email sequence**](../../prompts/05-outreach-and-messaging/outreach-email-sequence.md).

**Built for your kind of seller:**
- **Services sellers** (for example an IT services firm): cost programmes come first, then the vendor landscape at the account and plays built on cost pressure and vendor consolidation.
- **Product sellers** (for example an engineering software vendor): investment themes come first, then the install base beside rival products and plays built on new capacity and new products.
The quarter cards, theme heat map, quote wall and analyst tabs are the same for both.

**What you need:** Claude (Opus or Sonnet) with artifacts turned on, and the Draup for Sales connector added and signed in. No web search is needed. Earnings calls exist only for listed companies: if the account is private, or Draup holds no calls for it, Claude stops after the first checks, says so and points you to the [**Account dossier**](../../prompts/01-account-research/account-dossier.md) instead.

**How to use it:**
1. Copy the prompt below into a new Claude chat.
2. Fill in the INPUTS (edit these) block. ACCOUNT and SELLER are required; leave any other line blank and Claude works it out from Draup. RUN DATE can be left blank: Claude uses today's date.
3. Send it. A four-call run makes about 35 to 55 Draup calls and takes several minutes; eight calls add about 15 more. Claude builds the readout as an artifact you can share or download.

**Optional inputs that change the readout:**
- **QUARTERS** sets how many calls to read: 4 by default, up to 8.
- **FOCUS THEME** (for example AI, cost takeout, supply chain or cloud) adds that theme to the heat map, sets the keyword set for the hiring check and moves quotes on it to the top of the quote wall.

**Works in:** Claude only for the full prompt: it builds an interactive page as a Claude artifact, so turn artifacts on. For ChatGPT or Microsoft 365 Copilot, use the chat version below. The quick version works in any AI. [Jump to the chat version](#chat-version-for-chatgpt-and-microsoft-365-copilot).

## 1. Fill in

Edit these lines in the prompt's INPUTS block. Lines marked (optional) can be left blank; Claude works them out from Draup.

| Input | What to enter |
|---|---|
| `ACCOUNT` | A listed company: name, ticker or website, e.g. Brantmoor Motors or BRMR |
| `SELLER (your company)` | Your company name |
| `SELLER TYPE (optional)` | Services / Product. Blank = decided from Draup. |
| `QUARTERS (optional)` | How many earnings calls to read, 4 to 8. Blank = 4, the latest four. |
| `FOCUS THEME (optional)` | e.g. AI, cost takeout, supply chain, cloud. Blank = the themes the calls themselves lead with. |
| `FOCUS OFFERINGS (optional)` | The 3 to 8 products or services you most want to sell here. Blank = derive from Draup. |
| `RUN DATE (optional)` | Blank = today's date |

## 2. Copy the prompt (Claude)

Copy it with the button in the box's top-right corner, fill in the INPUTS block, and paste into a new Claude chat with artifacts on and Draup for Sales connected.

```text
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
```

## Chat version for ChatGPT and Microsoft 365 Copilot

A structured answer in the chat instead of an interactive page. Replace the `[bracketed]` parts in its INPUTS block.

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

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
From [Company]'s latest earnings call: bottom line and who to raise it with, then the 3 numbers that matter for [What I sell], each with period, speaker and a question to ask.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer (page or chat version).

```text
Which analyst question should we be ready for in our next meeting, and what is our answer?
```

```text
Build a one-slide business case from the strongest number or play, quoting their own guidance word for word.
```

```text
Which of these ties to a stated priority in Draup?
```

## Tips for better results

- Their own guidance is the strongest anchor for a business case. Quote it rather than analyst estimates.
- Analyst calls carry the most guidance. If the newest transcript is a press or investor-day call, ask for the latest analyst call instead.

## Related prompts

- [Account dossier](../../prompts/01-account-research/account-dossier.md): An interactive dossier: thesis, headline numbers, ranked plays, install base or service footprint, partners and competition, people, priorities and financials.
- [QBR / EBR prep](../../prompts/11-account-planning/qbr-prep.md): A 90-day change summary, the client's stated priorities, peer benchmarks, risks to raise, expansion ideas and an agenda with talking points.
- [Executive meeting brief](../../prompts/02-buyers-and-stakeholders/executive-meeting-brief.md): A bottom line and meeting card with objective, opener, lead plays, the ask and what to avoid, then how the executive operates and talking points.
- [Outreach email sequence](../../prompts/05-outreach-and-messaging/outreach-email-sequence.md): Six emails in two threads over 14 days, to the person to start with and a second committee member, every fact traced in a fact ledger.
- [Their leaders' own words on [Topic]](../../prompts/01-account-research/proof-points.md): Up to six verbatim leadership quotes on your topic with speaker and fiscal quarter, who to take them to, or the annual-filing sections to read when there's no call.

<details>
<summary>Under the hood: Draup tools this prompt typically uses</summary>

`account_transcripts_v3`, `accounts_financials_forecast_v3`, `accounts_financials_revenue_by_it_spend_v3`, `accounts_financials_revenue_by_region_post_v3`, `accounts_financials_revenue_rnd_timelines_v3`, `accounts_get_account_annual_reports_v3`, `get_account_details_v3`, `get_account_financials_v3`, `get_account_id`, `get_account_key_solution_offerings_v3`, `get_account_priorities_v3`, `get_account_signals_v3`, `get_account_tech_stack_products_v3`, `get_deals_landing_data`, `get_deals_service_provider_v3`, `get_deals_workloads_v3`, `get_outsourcing_engagement_details_v3`, `get_outsourcing_summary_v3`, `get_revenue_by_business_v3`, `get_transcripts_copilot_data`, `get_universe_companies_v3`, `talent_demand_visualize_job_post_ym_v3`

Status: **tested live**. Prompt id: `research-earnings-call-readout`.

</details>

---

[Back to Account research](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-team-and-stage) · [Playbooks](../../playbooks/README.md) · [Glossary](../../guides/glossary.md)
