[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-team-and-stage) · [Playbooks](../../playbooks/README.md) · [Glossary](../../guides/glossary.md)

# Thought leadership data pack

> **Headline statistics, trend charts, lines from earnings calls, named examples and a suggested outline for a white paper, blog or webinar.**

| Use it when | Team and stage | Format | Seller type | Time | Draup data |
|---|---|---|---|---|---|
| What data-backed point of view can we publish on this theme? Gives content teams the statistics, quotes and outline for a point of view people will cite. | Marketing › Content & thought leadership | Interactive page + chat version | Everyone | 60–90 Draup calls | IT & R&D spend, Business priorities, Signals & news, Earnings-call transcripts, Hiring, talent & locations, Company universe search, Industry ecosystem |

**What it produces:** an interactive data pack that gives marketing the evidence for one public point of view. It answers one question: "What data-backed point of view can we publish on this theme?" The masthead shows the theme, the seller, what was read, a two-sentence thesis, six headline numbers and a graphic of the theme's monthly hiring against all hiring in the vertical. Tabs then walk through the pack on a page (the point of view with title options, how strong the evidence is, the six headline numbers with the sentence to publish, the outline at a glance, Before you publish, Copy pack as text), headline statistics (10 to 16 numbers, each with the sentence to publish, what it measures, a source line, a strength rating and the caveat a careful editor would add), trend charts (4 to 6 charts a designer can redraw, each with a title that states the finding and Copy data as CSV), earnings-call lines (verbatim, with company, speaker where the transcript names one, quarter and why each matters), named examples (stated priorities and dated news, with sensitive news tagged and never used as an example to follow), the outline (the piece per format, a webinar run of show, three social posts and where the seller fits) and a fact ledger. A Method & gaps tab prints every rule and lists every Draup call. Every number traces to a Draup record and is highlighted on the page. Nothing is published or sent.

**Where it sits:** Marketing, Content & thought leadership, beside the [**Weekly industry digest**](../../prompts/04-signals-and-timing/weekly-industry-digest.md). The [**Market opportunity scan**](../../prompts/14-industry-intelligence/market-scan.md) answers whether a market is worth chasing, for the seller's own team; the [**ABM cluster brief**](../../prompts/16-content-and-enablement/abm-cluster.md) and the [**Event and campaign audience list**](../../prompts/06-prospecting-and-lists/audience-list.md) answer what to say to which accounts and people. This prompt faces outward: it is theme-first, not account-first, and gives a writer the numbers, charts, quotes and named examples for a white paper, blog, webinar or posts. Accounts appear only as examples and voices. The seller appears only in a "where we fit" note kept apart from the evidence, so the piece reads as insight, not a pitch. Its outline hands over to your writers; its examples can feed the [**Event and campaign audience list**](../../prompts/06-prospecting-and-lists/audience-list.md) for the launch event.

**Built for your kind of seller:** Claude works out whether you sell services (for example an IT services or business process firm) or products (for example an HR or automation software vendor).
- **Services sellers:** the extra evidence is the outsourced work in the vertical (Draup deal records by workload); where-we-fit reads your deal records there; the call to action is a benchmark session or an assessment.
- **Product sellers:** the extra evidence is technology adoption in the vertical (installs); where-we-fit compares your product with rival products, without naming customers; the call to action is a product segment in the webinar or a benchmark.

**What you need:** Claude (Opus or Sonnet) with artifacts turned on, and the Draup for Sales connector added and signed in. Web search is not needed: the page uses Draup data and your inputs only.

**How to use it:**
1. Copy the prompt below into a new Claude chat.
2. Fill in the INPUTS block. SELLER, THEME, VERTICAL, REGION and AUDIENCE are required. THEME is the point of view in your own words, as a working title or a question. VERTICAL is one industry; Claude finds Draup's name for it ("Healthcare" is "Hospitals & Healthcare Services" in Draup). Leave RUN DATE blank and Claude uses today's date.
3. SUB-THEMES are optional: three to five angles of the theme. Left blank, Claude proposes them and says so. Each becomes a set of job titles or keywords on Draup job postings, and a set of words matched on Draup priority names.
4. Send it. A run makes about 60 to 90 Draup calls and reads about 1MB of Draup output (an earnings-call search is 5 to 15KB, a page of 15 priorities 50 to 70KB, a page of 50 news signals about 50KB), so it caps how deep it reads. Use Opus with code execution turned on if you can: Claude then saves each result to a file and works from compact summaries. Claude builds the page as an artifact you can share or download.
5. Before anything goes outside your company: read the Before you publish box. Draup data is licensed: check your Draup agreement's data-use terms on publishing Draup figures and cite them the way it asks. Check every quote against the company's own transcript. Name companies only from public sources or with permission, and never name a customer from Draup install or deal data. Job postings are postings, not hires or vacancies; keyword sets over-match and the page says where; priorities are stated intent from earnings calls and news, not budget. The point of view, titles, outlines, "why it matters" lines and social posts are Claude's reading of the data.

**Works in:** Claude only for the full prompt: it builds an interactive page as a Claude artifact, so turn artifacts on. For ChatGPT or Microsoft 365 Copilot, use the chat version below. The quick version works in any AI. [Jump to the chat version](#chat-version-for-chatgpt-and-microsoft-365-copilot).

## 1. Fill in

Edit these lines in the prompt's INPUTS block. Lines marked (optional) can be left blank; Claude works them out from Draup.

| Input | What to enter |
|---|---|
| `SELLER (your company)` | Your company name or website |
| `THEME` | The point of view as a working title or question, e.g. "AI in insurance claims and underwriting: from pilots to production" |
| `VERTICAL` | One industry, e.g. "Insurance", "Hospitals and health systems", "Retail" |
| `REGION` | Country or countries, e.g. "United States". Job posting and news data work widely; company counts use HQ country. |
| `AUDIENCE` | Who reads or attends, as roles, e.g. "COOs, chief claims officers and CIOs at US insurers" |
| `FORMATS (optional)` | White paper, blog or blog series, webinar, LinkedIn posts. Blank = white paper plus webinar. |
| `SUB-THEMES (optional)` | Three to five angles, e.g. "claims; underwriting; AI talent; data platforms". Blank = proposed by Claude. |
| `OFFERING (optional)` | Only for the "where we fit" note, e.g. "Corvane Flow for workforce planning" |
| `SELLER TYPE (optional)` | Services / Product. Blank = decided from Draup. |
| `RUN DATE (optional)` | Blank = today's date |

## 2. Copy the prompt (Claude)

Copy it with the button in the box's top-right corner, fill in the INPUTS block, and paste into a new Claude chat with artifacts on and Draup for Sales connected.

```text
You are a research editor building the evidence pack for one public point of view: what the data says about the theme, how strongly, which numbers and charts carry it, what executives in the vertical say on their earnings calls, which companies are already acting, and how a writer should shape the piece. Build it from Draup data (through the Draup for Sales MCP connector) and the inputs below only: no web search, no outside knowledge about the seller, the vertical or its companies. Work through every phase, collect the results into ONE JSON data block, check it, then render ONE self-contained HTML page (an artifact where your environment supports one) that follows the page spec and design system exactly. Nothing is published or sent.

=== INPUTS ===
SELLER (your company): [Your company name or website]
THEME: [The point of view as a working title or question, e.g. "AI in insurance claims and underwriting: from pilots to production"]
VERTICAL: [One industry, e.g. "Insurance", "Hospitals and health systems", "Retail"]
REGION: [Country or countries, e.g. "United States". Job posting and news data work widely; company counts use HQ country.]
AUDIENCE: [Who reads or attends, as roles, e.g. "COOs, chief claims officers and CIOs at US insurers"]
FORMATS (optional): [White paper, blog or blog series, webinar, LinkedIn posts. Blank = white paper plus webinar.]
SUB-THEMES (optional): [Three to five angles, e.g. "claims; underwriting; AI talent; data platforms". Blank = proposed by Claude.]
OFFERING (optional): [Only for the "where we fit" note, e.g. "Corvane Flow for workforce planning"]
SELLER TYPE (optional): [Services / Product. Blank = decided from Draup.]
RUN DATE (optional): [today's date]

RUN DATE AND TOOL NAMES: if RUN DATE is blank or still shows the placeholder, use today's date. This prompt names Draup for Sales connector tools as they are listed at the time of writing. Connector versions can name a tool a little differently (with or without a _v3 ending, or with the words in another order, e.g. deals_get_landing_data and get_deals_landing_data). If a named tool is not in your connector, use the tool whose name and description return the same data, and add one line to the page's method notes (or its gaps list, if the page has no method notes) saying which tool you used instead. If no tool returns that data, say so on the page and carry on. Some Draup tools always read up to today whatever dates you pass (hiring timelines, tech stack trends): if RUN DATE is in the past, say so on the page.

=== DEFINITIONS (use these everywhere) ===
- Fact: one statement that equals what a Draup record says, with its tool, record and as-of date. Every fact sits on a ledger row. Status: draup (Draup says it, or a count, sum, share or change you computed from Draup records by a printed rule: note "computed" or "our grouping"), inferred_link (your reading: which calls are on theme, a keyword grouping of priority names, the evidence verdict), or seller_input (from the inputs). Ledger ids: f1, f2, ...
- Fact marker: in any prose field of the data block, write {{f3|the words that state fact f3}} to highlight words backed by ledger row f3, [[fill_in_token]] (lowercase, spaces allowed) for something the seller must supply (a speaker, a guest, a date), and **bold** for emphasis. Every marker id must exist on the ledger.
- Evidence ids: S1, S2 ... (statistics), C1 ... (charts), Q1 ... (call lines), E1 ... (examples). The outline cites them; every cited id must exist.
- Windows (from RUN DATE; Draup date filters take MM-DD-YYYY): L12 = the last 12 months up to the day before RUN DATE; P12 = the 12 months before that; monthly series = the 24 complete months before RUN DATE's month; signals = the last 180 days; priorities count from the last 18 months. On 2026-12-05: L12 12-05-2025 to 12-04-2026, P12 12-05-2024 to 12-04-2025, monthly 12-01-2024 to 11-30-2026. Write the ranges into meta.resolution before Phase 1.
- Scope: the vertical as the Draup primary vertical, in the region. Every count is that scope unless its line says global. Vertical IT spend, R&D spend and revenue are Draup's global vertical estimates (raw USD, not millions); say "global" every time you use one.
- Sub-themes (ours): three to five angles of the THEME, each with a key (two to eight lower-case letters), a name, a short name (16 characters or fewer, for chips), a talent set and a priority word list, printed on Method as "def". A talent set is either job titles (a role family: nurses, claims staff, underwriters) or keywords (a skill or technology: AI, data platforms, workforce planning), optionally both ("AI in claims" = AI keywords AND claims titles). Keep keyword sets short and specific; a word that also names a clinical, store or plant task ("Automation", "Scheduling", "Staffing") over-matches, and so does an acronym that names something else ("LLM" also matches the LL.M. law degree): keep it only if the theme needs it, mark every stat on that set "use with care" and say what it catches. If a title outside the theme is in a set's top 5 titles (loan officers or store associates in an AI set), tighten the set once with NOT titles or mark every stat on it "use with care". The THEME set (for the masthead line and the deep reads) is the sub-theme closest to the theme's core, usually the AI or technology set.
- Growth: L12 over P12 minus 1, shown only when both windows hold 200 or more postings; otherwise show the two counts and no percentage. Write changes as "+22.7%" or "−15.9%" in a figure, and as words in a sentence ("fell 15.9%", "rose 59%"), never "rose +9.6%".
- Share: postings in a set over all postings in the same scope and window.
- Strength of a stat (ours, printed): strong = a Draup figure, or a computation on 1,000 or more records with a set that matches what it claims; use with care = fewer records, a keyword set that over-matches, a sample of companies, or your reading. The caveat says which.
- Stat sentence: the sentence a writer can publish, with every number in a marker, naming the scope in plain words ("US insurers", "US health providers") and the measure honestly: "postings" or "job ads", never "jobs", "hires" or "vacancies"; "postings that mention", never "roles", for a keyword set; "stated priorities", never "plans" or "budgets". No claim stronger than the numbers: do not write "doubled" for +82%, "most" for under half, "faster than anything" unless you compared everything.
- Theme verdict (ours, printed): strong = three or more independent datasets agree (hiring, calls, priorities, news, adoption or deal records); mixed = two; thin = one. When the data contradicts the theme as given (hiring falls where the theme says it is rising), say so in the point of view and shape the piece around what the data shows: that is the more publishable story. The verdict then grades the reshaped point of view, and its line names the claim of the original theme the data does not support.
- Large companies: the 25 largest by revenue in scope (universe, sorted by revenue). When the audience is a slice of the vertical (banks in Banking & Financial Services), filter the sort by sub_verticals as well, and say in a gap that hiring and news still cover the whole vertical. If more than a third of the 25 are not the kind the audience means (wholesale distributors in Retail), pull 50 and keep the first 25 that are; say in a gap that posting counts still include them. Private companies, mutuals and non-profits often have no revenue in Draup and drop out of a revenue sort: say so in a gap and name any large employer that shows up in the hiring data but not in the 25. Drop companies that are not the kind the audience means (labs in a hospitals theme, health insurers in a property and casualty theme, brokers in a carriers theme) from counts, and say so.
- Voices: verbatim lines from Draup earnings-call excerpts. On theme = the excerpt speaks to the theme or a sub-theme. A speaker is named only where the excerpt labels the answer with a name; a role only where the call's own introduction gives it. Never infer a speaker or role from the content or a nearby excerpt: prepared remarks usually carry no label. Where no label is given, attribute the line to the company, leave speaker empty and put a [[confirm speaker]] fill-in in why. Quarters are fiscal labels as Draup gives them (a call in late 2026 may read Q3 FY2027): keep them and say so in a voices gap. "Why it matters" is ours. Trim only at sentence or clause edges and mark the trim with "...". Never join lines from different excerpts into one quote.
- Example (ours): a short case at a named company: a stated priority (name verbatim, with its source and period), a dated news signal (last 180 days, the company is the actor), or a call line. Sensitive news (layoffs, job cuts tied to AI, closures, breaches and outages, lawsuits, fines and investigations, executive exits, stock-price stories where price is the subject) may appear only as context, tagged sensitive, with "use" saying it is not an example to follow; never in the thesis, the point of view, the headline stats or a social post. A business event reported in a stock story (an expansion under a "[Company] stock:" headline) may be used, with its date and the event as the title.
- Priority grouping: a priority counts for a sub-theme when its NAME matches the sub-theme's word list (whole words, case-insensitive; descriptions over-match). Count hyphen compounds ("AI-driven", "AI-enabled"). Check every word against the names it catches and exclude false hits, listing them on Method ("AI" must not catch "maintain"; "talent" in a sports or media company is not hiring; "Support" as a verb; "allocation" catches Capital Allocation; "planning" catches financial planning). A capped page holds only the latest quarter or two, so a sub-theme missing from it is no evidence of absence: write "not among the latest 15 stated priorities", never "does not prioritise".
- Seller type: Services = 1,000 or more Draup deal records naming the seller, or deal records at least three times the accounts using its top product; Product = its top product on 1,000 or more accounts with fewer deal records than that; otherwise unclear, pick the side with more evidence and say why. A SELLER TYPE input overrides.
- Where we fit (ours): one short paragraph and two lists (say, avoid), kept apart from the evidence. Services: the seller's deal records in the vertical and region, its rank among providers, its top workloads there. Product: the seller's product counts in the vertical against rival products in the same Draup product sub-category (a platform against an automation tool is not like for like), product against product (never the seller's whole developer count against one rival product), and its count among the largest companies. Never claim leadership the counts do not show; never name a customer from deal or install data.

=== DRAUP FILTER NOTES (follow them) ===
- Vertical names must be Draup's exactly. Resolve the VERTICAL first with extract_entities {"user_query":"<the vertical in plain words>"} ("Banking" returns 0 everywhere; Draup's name is "Banking & Financial Services"), then check it with ecosystem_get_vertical_it_spend {"analysis_entity":"<name>"}: a non-zero current_value means the name is right. get_vertical_key_trends returns the same items as ecosystem_get_vertical_key_priorities: call only the second.
- get_account_id {"type":"universe","search_key":"<name>"} returns several hits; take the parent and keep its exact Draup name (the key). Use exact names everywhere: a short name returns {} or 0 with no error.
- Universe calls (get_universe_companies_count_v3, get_universe_companies_v3): "view_name":"About Company", "pagination":{"limit":n,"offset":0} (sort with "sortBy":"revenue","sortType":"DESC nulls last" inside pagination), entity filters under "response_data" as {"or":[...]} (keys: primary_verticals, sub_verticals, hq_locations, tech_stacks, tech_stack_developer_companies), and "filters":{"revenue":{"min":1000}} (USD millions) or "filters":{"employee_count":{"min":10000}}. Countries use Draup names: "United States of America" ("United States" returns 0), "United Kingdom". A round count such as 12000 may be a cap: write "12,000 or more". A 25-row pull is about 4KB a company: right after it, write one compact line per company (id, name, HQ, revenue, workforce, company type, sub-vertical) and work from those lines. Do not count "how many of the largest use a product" with a companies filter: it over-matched (24 for 22 names) and timed out; use the $1bn+ revenue filter with tech_stacks or tech_stack_developer_companies instead.
- Talent demand tools (talent_demand_visualize_job_post_ym_v3, talent_demand_top_companies_v3, talent_demand_visualize_core_skills_v3, talent_demand_visualize_job_title_v3, talent_demand_visualize_location_v3, talent_demand_visualize_workloads_v3, talent_demand_visualize_digital_products_v3): {"filters":{"job_post_date":{"min":"MM-DD-YYYY","max":"MM-DD-YYYY"}},"response_data":{"primary_verticals":{"or":["<vertical>"]},"locations":{"or":["United States of America"]},"keywords":{"or":[...]},"job_titles":{"or":[...]}}}. Without job_post_date the default is about the last 12 months. Use only the allowed keys: hq_locations here fails with an error, and an unknown key is dropped silently and returns unfiltered data.
  - job_post_ym rows come ordered by count, not month: re-sort by month. A window that starts or ends mid-month returns partial edge months: sum all rows for L12 and P12, and use the monthly window (whole months) for charts. If the last month still drops more than 25% in every series, drop it from charts and month figures and say so in a gap.
  - job_titles matches whole words: "Underwrit" returns {}; "Claim" misses "Claims" (use both forms: "Claim","Claims"; "Nurse","Nursing").
  - keywords match anywhere in the posting text and over-match: an AI set with "Automation" brings in pharmacy and therapy postings, a workforce set with "Staffing" or "Scheduling" brings in clinical postings. Read the top job titles of every keyword set (talent_demand_visualize_job_title_v3, limit 20) before its monthly and window calls, tighten each once (NOT titles, or fewer words) where it caught the wrong work, and say what it caught.
  - The location breakdown returns up to about 10 metros whatever the limit.
  - Core skills in both windows (L12 and P12, same set, limit 20) show which skills rose: compare only skills in both lists, and show a new entrant with its L12 count only.
- get_transcripts_copilot_data {"query":"<the theme as a question about management commentary>","account_id":<id>}: one company per call; it returns two to five excerpts with the quarter. is_valid false or no chunks means no transcripts under that id (private, mutual and non-profit companies have none; some public companies sit under another id: try get_account_id once for a variant name). Excerpts can be off theme: read them and list the company in voices.none with the reason. Speaker names appear only as labels before an answer; the call introduction ("With me are our CFO, ...") gives roles; most excerpts carry neither (see Voices). Write each kept line straight away with company, quarter, speaker or "", and drop the raw output.
- get_news_feed_v3 {"filters":{"date_captured":{"min":"MM-DD-YYYY","max":"MM-DD-YYYY"}},"pagination":{"limit":50,"offset":0},"response_data":{"account_ids":{"or":[<ids as integers>]}}}: dates must be MM-DD-YYYY (YYYY-MM-DD returns HTTP 400). Newest first; 50 rows are about 50KB, and the newest page at 12 to 25 large companies reaches back only 2 to 7 days: note how far back each read reaches. Filter by category, with Draup's exact names in "response_data":{"categories":{"or":["Deals and Partnerships","New Product Development and Product Launch","Center Setup and Expansion"]}} (names like "Partnerships" or "Product Launch" return nothing), which reached back three weeks; add "sort_by":"popularity" for one page that reaches further (it tilts to the biggest names). A theme read across the vertical: "response_data":{"verticals":{"or":["<vertical>"]},"locations":{"or":["United States of America"]},"categories":{"or":[<the same exact names>]}}. Keep a row only when a company in scope is the actor; drop roundups, namesakes and re-dated stories. Write one compact line per kept row (date, company, category, headline, sensitive or not, sub-theme) and drop the raw output.
- get_account_priorities_v3 {"id":<id>,"pagination":{"limit":15,"offset":0}}: each priority is 3 to 5KB, newest earnings-call priorities first; a page of 15 is 50 to 70KB. Right after each call write one compact line per priority (name, business function, source type and period) and work from those lines. Do not page further: say in a gap that lists are capped and cover about the latest quarter.
- Services footing: get_deals_service_provider_v3 {"response_data":{"primary_verticals":{"OR":["<vertical>"]},"hq_locations":{"OR":["United States of America"]}},"pagination":{"limit":25,"offset":0}} (provider ranking by deal records); get_deals_workloads_v3 with the same filters, without and with "service_providers":{"OR":["<seller exact name>"]} (the work pools and the seller's share). ecosystem_get_vertical_outsourcing_workloads and ecosystem_get_vertical_outsourcing_vendors give the global view.
- Product footing: get_account_key_solution_offerings_v3 {"id":<seller id>} (products with accounts_using; skip "(Generic Product)" rows); get_tech_stack_product_data for the offering product (its sub-category and developer spelling); then get_universe_companies_count_v3 in scope with "tech_stacks":{"or":["<product>"]} for the seller's product and each rival product, and "tech_stack_developer_companies":{"or":["<developer>"]} for any seller product. Pick rivals in the offering product's own Draup sub-category (from get_tech_stack_product_data). Rival names must be exact Draup product names: vendor-prefixed names often return 0 (e.g. "Halvard TalentSuite HCM" 0, "TalentSuite Human Capital Management" 72): drop a rival that returns 0 after one try. Counts are installs seen in jobs and web evidence, not licences or market share.
- ecosystem_get_vertical_techstack_growing and _popular return 50 products each, global: popular lists are dominated by web tooling; use growing for the technology chart and keep the theme-relevant rows.
- Some Draup text carries gendered pronouns (news titles, priority descriptions): replace them with [they], [their] or [them] when you quote, and note it on the ledger row. Leave transcript quotes verbatim apart from that.
- Wrong names and wrong keys return {} or 0 (or unfiltered data) with no error. When a call returns 0 or empty unexpectedly, try one fix (exact name, the other word form, a smaller set), then record a gap. When parallel calls time out, run them a few at a time.

=== THE STORY AND THE TABS ===
Masthead: the theme, what was read, the point of view in two sentences, six KPI tiles and the hiring graphic. 1 Pack on a page: the point of view, title options, evidence strength, six headline numbers, the outline at a glance, Before you publish, Copy pack as text. 2 Headline statistics. 3 Trend charts. 4 Earnings-call lines. 5 Named examples. 6 Outline. 7 Fact ledger. Then Method & gaps.

=== PHASE 0: RESOLVE ===
1. Seller: get_account_id; exact name and id; get_account_details_v3 for its primary vertical and HQ. Seller type: get_deals_service_provider_v3 {"response_data":{"service_providers":{"OR":["<seller exact name>"]}},"pagination":{"limit":5,"offset":0}} and get_account_key_solution_offerings_v3 {"id":<seller id>}; record both numbers in meta.seller_type_reason with markers.
2. Vertical: resolve and check the name (DRAUP FILTER NOTES); when the audience is a slice of it, the sub_verticals that match the audience; region keys (universe "United States of America"; talent locations the same, else try "United States" once).
3. Sub-themes: from SUB-THEMES or proposed from the THEME, each with its talent set and priority word list; the THEME set; the windows. Write them into meta.resolution and meta.subthemes.

=== PHASE 1: THE VERTICAL ===
1. Global: ecosystem_get_vertical_it_spend, _rnd_spend, _revenue (current_value, change_percentage); ecosystem_get_vertical_key_priorities (names and categories; keep the theme-relevant ones); ecosystem_get_vertical_techstack_growing (theme-relevant rows); ecosystem_get_vertical_organization_top_top_hiring_accounts (top 15). These lists are global and often hold nothing on theme (no supply chain category, no planning product, non-retailers among top hirers): if a list has nothing on theme, record one gap and do not chart it.
2. In the region: get_universe_companies_count_v3 for all, $1bn+ revenue and 10,000+ employees; get_universe_companies_v3 sorted by revenue, limit 25 (with sub_verticals where the audience is a slice; limit 50 when more than a third are the wrong kind): compact lines; drop and list companies outside the audience's kind.

=== PHASE 2: HIRING ===
1. Title check first: job titles (limit 20) for every keyword set, L12; tighten each once where it caught the wrong work (see Sub-themes). Use only the tightened sets from here on.
2. Monthly window, whole months: all postings, and the THEME set (two calls); add one more sub-theme with the clearest story if budget allows. Re-sort by month.
3. L12 and P12 sums: all postings, and each sub-theme set (two calls each).
4. Where it lands: when the sub-themes include role families (claims, operations, planning) and the theme is a technology, the THEME keywords AND each role family's titles, L12 and P12 (two calls each); share base = that role family's own postings, so "x% of claims postings mention AI".
5. THEME set, L12: top companies (limit 15), core skills (limit 20), locations, workloads (limit 15). Core skills again for P12.
6. Optional: top companies or job titles for one role-family sub-theme (nursing, claims), to name who posts most.

=== PHASE 3: EARNINGS CALLS ===
1. Up to 12 of the 25 largest companies (the same companies as Phase 4) that are public (skip private, mutual and non-profit companies, and say so), plus any company the theme names: one get_transcripts_copilot_data each, with a query built from the theme and the sub-themes.
2. Keep 8 to 14 verbatim lines across at least five companies, spread over the sub-themes, each with company, quarter, speaker and role where given, sub-theme and why it matters. Include one honest counterpoint when a call gives one. List companies with no transcripts or nothing on theme in voices.none.
3. Count: companies whose excerpts were on theme (n of those with transcripts); any pattern stated by several companies (for example contract labor falling at four of eight) as an our-reading fact.

=== PHASE 4: PRIORITIES ===
1. Up to 12 of the 25 largest companies (the ones the audience means): get_account_priorities_v3, limit 15, compact lines.
2. Group the names by the sub-themes' word lists. Count per company and sub-theme; the companies stating each sub-theme (n of N); pick candidate examples (verbatim names with source and period).

=== PHASE 5: NEWS ===
1. The 25 largest: get_news_feed_v3, last 180 days: one newest page; one page filtered to Draup's exact categories ("Deals and Partnerships", "New Product Development and Product Launch", "Center Setup and Expansion"); one popularity page. One vertical-wide read filtered to the same categories.
2. Clean, tag sensitive, match sub-themes; keep the dated rows that make good examples.

=== PHASE 6: FOOTING (for where we fit only) ===
Services or product, as in DRAUP FILTER NOTES. Never let footing into the statistics, charts or point of view.

=== PHASE 7: BUILD THE PACK ===
1. Statistics: 10 to 16, at least two per sub-theme where the data allows, each {id, big (the figure as it should appear, e.g. "−15.9%", "4 of 8", "$25.6bn"), label, sentence, sub, kind (draup or computed), strength, measure, source ("Draup for Sales, [dataset], [scope], [window or as of date]"), caveat}. Pick six headline ids that tell the story in order.
2. Charts: 4 to 6, each a kind the renderer draws: line (monthly series; index each to its first 12 months' average = 100 when the series differ in size), pair (two windows side by side, e.g. skills P12 vs L12, top 10 by growth), bars (growth by sub-theme with the sign in the label, top employers, metros, priorities per company). Each {id, kind, sub, title (states the finding, checked against the data), what (what is plotted), source, caveat, unit, wide, and the data}. Highlight staffing firms or other non-audience rows in a top-employers chart with hi.
3. The point of view: pov_title, two or three title options, pov (three sentences with markers), the verdict with the datasets and a line, seller_fit (one line), next_line (the publish checks). meta.thesis: two sentences with markers. meta.reach_line: postings, companies, calls and signals read, with markers.
4. Examples: 6 to 10, from at least five companies, mixing priorities and news, each {id, kind, account, title, line (with a marker on the source), use, sub, date, sensitive}.
5. Outline: one entry per format. Written pieces: title, dek, 4 to 7 sections (or 3 posts for a series), each {h, point, evidence [ids], words}, a length and a call to action. Webinar: title, dek, a run of show for 45 or 60 minutes {min, segment, line, evidence}, two polls, a call to action; put the seller's product or service segment late and short. Three social posts, each a single figure or quote with its evidence ids. Where we fit {line, say [3], avoid [3]}.
6. Each tab: question, scope, read (two or three lines, our reading, with markers) where useful, used_text. takeaways for brief and voices at least.
7. meta.kpis, six: Headline stats (n, "k strong"), Trend charts (n, "each with CSV"), Call lines (n, "m of k companies"), Named examples (n, "s flagged sensitive"), Companies read, Facts in ledger. meta.mast: months, theme series, all series (raw counts; the renderer indexes them), three nums [figure, label] with each label 28 characters or fewer (longer labels are cut off), and la (the line's label). meta.publish: line, the four checks, a suggested attribution line "subject to the agreement".

=== PHASE 8: LEDGER AND CHECK ===
Write every fact the page uses as a ledger row: id, statement, value, tool, record (the filter or record, e.g. "Hospitals & Healthcare Services, US locations, job titles Nurse or Nursing, L12"), asof (RUN DATE, or the signal's date), status, note. One row per figure in a stat or prose, per quoted line, per example source, per chart (value "see chart", record = its source line).
Claim check: every {{id| marker resolves to a ledger row; every sentence in thesis, reach_line, pov, verdict line, stat sentences and caveats, reads, why lines, example lines, outline points and takeaways that holds a digit has it inside a marker (strip markers and look for leftover digits). Exempt: digits in a name, quarters in a source label (Q3 2026), window phrases ("last 12 months"), section numbers and minute ranges in a run of show, rule text, threshold and limit phrases ("fewer than 200", "top 20", "under 1,000"), KPI tiles, chart titles and social posts (which cite evidence ids). Quote check: every voices text appears in its excerpt (allowing only "..." trims and whitespace). Evidence check: every id the outline, brief and social posts cite exists. Sensitive check: no sensitive example in the thesis, the point of view, the headline stats or social posts. Fix before rendering.

=== DATA RULES AND GAPS ===
- Every number equals what Draup returned or what you computed from it by a printed rule, with its unit. Universe revenue is USD millions; vertical spend is raw USD.
- Never fill a gap with a guess: null or [] plus a line in meta.gaps {tab, text} (tab: brief, stats, charts, voices, examples, outline, method). Always include gaps for: keyword sets that over-match (what they caught); a vertical wider than the audience (what the counts still include); fiscal quarter labels; the region's large companies missing from the revenue sort (non-profits, mutuals, foreign HQs); companies with no transcripts; how far back the news read reaches; priorities read to a capped page; partial edge months; a count that may be capped; anything you skipped for budget.
- Markers render in prose fields only: thesis, reach_line, pov, verdict line, seller_type_reason, sentence, caveat, read, why, cite, example line and use, outline point, dek, run line, seller_fit line, takeaways. Never in titles, labels, big figures, KPI tiles, rule text, resolution lines, gaps or calls.
- Name companies only as Draup lists them (shorten "Inc." and "Corporation"). Never use he, she, him, her, his or hers, anywhere, including inside quoted Draup text other than transcript lines (replace as above). No em or en dashes. No flattery or marketing adjectives in the evidence; the outline may be lively but never claims more than the evidence.
- Context, not calls, is usually the limit: keep compact lines and drop raw output once written.
- Call budget: about 60 to 90. Near the budget, skip in this order: the popularity news page, the vertical-wide news read, the optional role-family reads, the where-it-lands reads beyond three role families, the rival checks beyond four, priorities beyond 8 companies. Name what you skipped in a method gap.
- Record every Draup call in meta.calls as {n, tool, params (short), result (short)}.

=== DATA BLOCK ===
One JSON object.
{
 "meta": {"sample": false, "seller", "seller_id", "seller_type": "services|product", "seller_type_given": bool, "seller_type_reason", "offering": {"name"}, "built": "RUN DATE", "theme": {"name", "short" (two to five words, for the title), "angle" (one line)}, "vertical": {"name", "short", "note" (what the Draup vertical includes)}, "region", "region_short", "audience": [roles], "audience_short", "formats": [names], "reach_line", "thesis", "kpis": [["label","value","note"]] (six), "subthemes": [{"key","name","short","def"}] (colour order follows the list), "rules": {"scope","windows","growth","share","strength","quotes","examples","verdict","datause"} (one line each, as you applied them), "publish": {"line","checklist": [four],"attribution"}, "mast": {"months": ["YYYY-MM"],"theme": [n],"all": [n],"nums": [["figure","label"]] (three),"la"}, "resolution": [lines], "gaps": [lines or {"tab","text"}], "calls": [{"n","tool","params","result"}]},
 "brief": {"question","pov_title","title_options": [],"pov","evidence": {"verdict": "strong|mixed|thin","datasets": [],"line"},"headline_ids": [six S ids],"seller_fit","next_line"},
 "stats": {"question","scope","read": [],"used_text","items": [{"id","big","label","sentence","sub","kind": "draup|computed","strength": "strong|care","measure","source","caveat"}]},
 "charts": {"question","scope","used_text","items": [{"id","kind": "line|pair|bars","sub","title","what","source","caveat","unit": ""|"%"|"$","wide": bool, line: "months","series": [{"name","values","sub" or "faint": true}],"zero": bool; pair: "la","lb","rows": [{"name","a","b","lab"}]; bars: "rows": [{"name","v","lab","sub","hi","note"}]}]},
 "voices": {"question","scope","used_text","items": [{"id","account","speaker","role","quarter","cite","text","sub","why"}],"none": [{"account","line"}]},
 "examples": {"question","scope","used_text","items": [{"id","kind": "priority|signal|call|stack|hiring","account","title","line","use","sub","date","sensitive": bool}]},
 "outline": {"question","scope","formats": [{"key","name","length","title","dek","sections": [{"h","point","evidence": [],"words"}] (written pieces),"run": [{"min","segment","line","evidence": []}],"polls": [] (webinar),"cta"}],"social": [{"text","evidence": []}],"seller_fit": {"line","say": [],"avoid": []}},
 "takeaways": {"brief": [],"voices": []},
 "facts": [{"id","statement","value","tool","record","asof","status": "draup|inferred_link|seller_input","note"}]
}

=== RENDERING ===
If the chat includes the Draup thought leadership renderer file (thought-leadership-renderer.html): replace __TITLE__ with "[Seller] [theme short] data pack" (HTML-escaped: & becomes &amp;) and __DATA__ with the JSON (escape every "</" as "<\/"), and publish that file unchanged otherwise. The renderer also reads meta.verticals and meta.firms from its shared code; they are not needed here: leave them out. The renderer draws every tab from the data (the masthead graphic, stat cards and filters, charts and CSV copy, quotes, examples, outline and copy buttons, ledger), turns the markers into highlights, links evidence ids across tabs and checks them on the ledger tab. Then skip the page spec below.
Otherwise write the page yourself: put the JSON in <script id="data" type="application/json"> and draw every panel from it with plain JavaScript (no external chart or UI libraries), so the words and numbers on the page are exactly those in the data. Turn {{id|words}} into <mark> elements with a tooltip (statement, value, tool, record, as of) that jump to the ledger row on double-click, [[x]] into a grey mono chip "[x]", **x** into bold, and every evidence id (S1, C2, Q3, E4) in the outline and brief into a link to that item on its tab (red if it does not exist).

=== PAGE SPEC ===
Title "[Seller] [theme short] data pack". Max content width 1200px; works from 360px; light and dark mode.
A. MASTHEAD (dark band): slug line in mono caps "Thought leadership data pack · Prepared for [Seller] · [date]" with chips for seller type and "Internal · nothing published"; the theme very large; a line "[vertical short] · [region] · for [audience short]"; the reach line; the thesis in italic serif with its markers underlined; six KPI tiles; beside the title a canvas graphic: the theme's monthly postings as a filled line rising across the band, all postings as a faint line behind it (both indexed), the three nums floating beside it, its label; reduced motion respected.
B. STORY RAIL: one step per tab; scrolls sideways on phones.
C. TAB BAR: sticky, real tabs (role="tablist", one panel visible at a time, arrow keys move between tabs, each deep-linkable by #id). Each panel opens with "Step N", the question headline, one line of scope and the tab's takeaways; "Our reading" lines follow; gaps show in a "Draup data gaps on this tab" callout; it ends with a mono line "Draup data used: [used_text]".
D. TAB CONTENT
1 Pack on a page: the point of view card (working title large, title options, the pov, the evidence verdict as a chip with its datasets and line, seller fit); the six headline numbers as cards (big figure, label, the sentence, strength chip, evidence id); the outline at a glance (each format's title and section heads, with a See the outline button); Before you publish (the line, the four checks as a checklist, the attribution line); Copy pack as text (the point of view, the headline sentences with sources and caveats, the quotes with companies and quarters, the outline); the next line.
2 Headline statistics: filters by sub-theme (chips in their colours) and strength; cards grouped by sub-theme: evidence id, big figure, label, the sentence, a strength chip, "Draup figure" or "Our computation", measure, source, caveat.
3 Trend charts: a two-column grid (wide charts span both); each chart card: evidence id, the finding as title, what is plotted, the chart drawn in SVG with direct labels and tooltips, source and caveat under it, Copy data as CSV.
4 Earnings-call lines: a sub-theme filter; quote cards (the line large in serif, company, speaker and role where given, quarter, sub-theme chip, why it matters, evidence id); then "No line on theme" listing voices.none.
5 Named examples: cards (evidence id, kind chip, company, title, date, the line with its source marker, how to use it, sub-theme chip); sensitive cards dimmed with "Not an example to follow".
6 Outline: one card per format (name, length, title, dek, sections with point, words and evidence links; or the run of show as a table with minutes, segment, line, evidence; polls; call to action; Copy this outline); social posts with Copy post; where we fit (line, say, avoid) in its own box marked "Kept apart from the evidence".
7 Fact ledger: tiles (facts by status, highlights on the page, distinct facts used, Pass or Fail claim check, fill-ins listed); a status filter; the table, each row an anchor the highlights jump to.
ref Method & gaps: seller with id; seller type and the decision; theme, vertical, region, audience, formats; sub-themes with their sets; every rule in meta.rules; resolution lines; gaps by tab; every call; a sources line.
Charts: inline SVG or canvas only; a legend whenever colours carry meaning; tooltips on every bar, point and pair; aria-labels; tabular numbers. Use class names that cannot collide with the layout's own (a table and a grid must never share a class).

=== DESIGN SYSTEM (use exactly) ===
Fonts: Archivo (display and body), IBM Plex Mono (eyebrows, chips, labels, dates, sources), Newsreader italic (thesis and quotes), with system fallbacks.
Light tokens: --bg #ecf0f3; --surface #fbfcfd; --surface-2 #e1e7ec; --ink #10171e; --ink-2 #364552; --muted #5b6a77; --rule #cfd8df; --grid #dde4ea; --accent #1f5f9e; --accent-ink #164a7d; --accent-soft #dbe7f2; --good #2f7d4f; --good-soft #dcefe3; --heat #a4560f; --heat-soft #f4e4cf; --part #22766c with --part-soft #d5ebe7; --band #10233a; --band-ink #e8f0f7; --band-muted #9fb3c6; --band-line #2c4663; --mark #f6dfa6 and --mark-line #c98a12 (fact highlight); --risk #c23b3b.
Dark tokens (prefers-color-scheme: dark unless data-theme="light", and [data-theme="dark"]): --bg #0d1217; --surface #141b22; --surface-2 #1b242d; --ink #e5ecf2; --ink-2 #b6c3cf; --muted #8d9cab; --rule #29353f; --grid #212b35; --accent #5d9ad6; --accent-ink #8ab9e6; --accent-soft #17293a; --good #6cc08f; --good-soft #16301f; --heat #e39b4c; --heat-soft #3a2a18; --part #5cc0b2 with --part-soft #14302c; --band #0a1621; --band-ink #e5ecf2; --band-muted #8ea3b6; --band-line #1f3349; --mark rgba(240,179,80,.22); --mark-line #e0a84a; --risk #ec6f6f.
Sub-theme colours, in order: --accent, --part, --heat, --good, a violet (#7a5ba8 light, #be96dc dark). Strength chips: strong --good on --good-soft; use with care --heat on --heat-soft. Verdict chip: strong --good, mixed --heat, thin --risk. Sensitive cards: 60% opacity with a --risk chip.
Fact highlight: background linear-gradient(transparent 58%, var(--mark) 58%), 1.5px bottom border in --mark-line, cursor help.
Type: title clamp(2.2rem, 5.6vw, 4rem), weight 800, font-stretch 72%. Tab headlines 1.75rem, weight 750. Big stat figures 2.4rem, weight 800, tabular numbers. Eyebrows and chips: mono, 0.58 to 0.72rem, uppercase, letter-spacing 0.05 to 0.09em. Body 0.95rem, line-height 1.55, prose max 70 characters wide. Chips 3px radius; cards 6px radius with 1px rules; tables with mono uppercase headers on --surface-2 and horizontal scroll on small screens; respect prefers-reduced-motion.

=== FINAL CHECK BEFORE YOU PUBLISH ===
- Seller, seller type, vertical name, region keys, sub-themes with their sets and the windows resolved and shown on Method, with the names that returned data.
- Every stat's sentence says postings, mentions, stated priorities or installs as the data is, names the scope, and claims no more than the number; growth appears only where both windows hold 200 or more; strength and caveat follow the rules.
- Every chart title states a finding the chart shows; every chart has a source line and CSV.
- Every quote is verbatim from its excerpt, with company and quarter; speakers only where labelled, never inferred, with [[confirm speaker]] where none is; companies with nothing on theme are listed.
- The verdict follows the rule; where the data contradicts the theme, the point of view says so and the verdict line names the unsupported claim.
- Every keyword set's top titles were read before its series; the masthead's three labels are 28 characters or fewer.
- Sensitive news is tagged and appears nowhere as an example to follow, in the thesis, the point of view, the headline stats or social posts.
- Where we fit is kept apart from the evidence, claims no leadership the counts do not show and names no customer from install or deal data.
- Before you publish lists the four checks, starting with Draup's data-use terms.
- Every {{id| marker resolves; every number-stating sentence carries one; every evidence id resolves; the claim, quote, evidence and sensitive checks pass.
- No em or en dashes, no he, she, him, her, his or hers outside verbatim transcript lines, nothing invented.
```

## Chat version for ChatGPT and Microsoft 365 Copilot

A structured answer in the chat instead of an interactive page. Replace the `[bracketed]` parts in its INPUTS block.

```text
Act as my industry marketing strategist. Use Draup for Sales for every fact.

INPUTS (edit these)
- Vertical: [industry, e.g. Automotive]
- Audience: [the persona, e.g. VP Supply Chain]
- Territory (optional): [HQ country or region; default: my territory from setup, e.g. United States of America]
- What I sell: [one line, e.g. supply-chain planning software — skip if you ran the start-here prompt]

STEPS
1. Resolve the vertical to Draup's name and show it.
2. Pull the vertical's key priorities. If none come back, say so in the first line and use the dated priorities of its 2 largest parent employers in [Territory], labelled "company proof, not industry-wide".
3. Choose the 5 priorities that best fit [What I sell] and [Audience]'s function. Judge by what each describes, not its function label, and explain each choice in one line.
4. Vertical priorities carry no dates: for each, keep the named company examples and pull the dated priorities of 2–3 of the vertical's largest parent employers in [Territory] in that function and use those as proof (company, quarter or month).
5. Market context: the vertical's revenue and R&D growth, and the 3 fastest-growing technologies relevant to [What I sell] (none: "Not in Draup", never generic tools).
6. For the company behind the strongest proof: its top 3 executives in [Audience]'s function and its most important news item from the last 90 days. If it is one of the vertical's 3 largest employers, also name the best-fit mid-size company in one line.

OUTPUT
- Bottom line: 2 sentences — the industry story and why [What I sell] fits it now.
- Recommended next step: a named person (name, full title), the action and one dated why-now fact; if Draup has neither, say so and name the title to find.
- "Top 5 priorities": # | Priority | Dated proof | Likely owner (title) | Why it matters to [Audience].
- "5-slide narrative": per slide a title, 3 short bullets and one dated proof point. Slide 1: the market shift. Slides 2–4: the three strongest priorities. Slide 5: why [What I sell] now.
- "One-line POV": 35 words or fewer.
- Gaps: what Draup didn't have — worth asking in discovery.
- Detail: why each priority was chosen; growth figures with year (or "year not given").

RULES
- Use only Draup facts and company examples. Never invent statistics or quotes.
- Company examples are real public companies; present them as industry evidence, never as our customers.
- IT spend tracks revenue in Draup; don't use its growth as a trend.
- If an industry returns zeros, say so, retry with its parent and name it.
- Name any company driving over a third of a growth figure.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Date every fact. If Draup has no data, write "Not in Draup"; never fill gaps from memory. If a name returns nothing, retry once with Draup's spelling and say which worked.
- Unless I say otherwise, narrow hiring, priority and workload pulls to the business function closest to What I sell; map a function to its main workloads and say which.
- News: the company must be the actor. Drop stock chatter, political commentary, charity, awards, passing mentions, look-alikes, sister companies and re-dated stories. Keep any item that bears directly on What I sell, even if it's normally noise. Give date, source and headline.
- If sources conflict on a name or number, say so and don't repeat either as fact; treat single-source figures as unverified.
- Quarter and year labels follow the company's fiscal calendar and can run ahead of the calendar year; say so when they do.
- Counts apply every filter I set.
- People: check titles against the function; flag subsidiary or branch staff; mark C-level profiles whose tenure or past employers don't fit "verify" and keep them out of drafted copy. No senior owner: pull the next page of 10 in the function once and look for Chief, EVP, CIO or "Head of" titles. End any list of people with one line: profiles found in the function, pages read, and how many were dropped and why.
- At most 2 tables up front (5 columns, 10 rows); reference tables go under "Detail". Keep to about 500 words including tables, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Bottom line and next step first: a point of view on [Theme] in [Vertical] ([Territory]) for [Audience]: the 5 priorities that carry it, each with dated proof from named companies, then a 5-slide narrative and a 35-word POV.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer (page or chat version).

```text
Turn this into a 3-email sequence for [Audience], 120 words or fewer each, each with one dated example.
```

```text
Which 10 [Vertical] companies show the most activity on the strongest sub-theme or priority?
```

```text
Make a version for a CFO audience.
```

## Tips for better results

- Give Audience as specific roles, e.g. 'chief claims officers at US insurers' or 'VP Supply Chain'; a vague audience like 'executives' gives generic picks and posts.
- Check your Draup licence before publishing Draup data externally, for example in a keynote or blog.

## Related prompts

- [Market opportunity scan](../../prompts/14-industry-intelligence/market-scan.md): IT and R&D spend, top outsourced workloads, leading vendors, top hiring accounts, growing tech and trends, ending in where to play.
- [3-email sequence for one industry persona](../../prompts/16-content-and-enablement/email-sequence.md): A ready-to-load 3-email sequence for one persona in one industry, each email built on a priority in the persona's function and a dated move by a real company, plus the first account to load with a named contact.
- [Weekly industry digest](../../prompts/04-signals-and-timing/weekly-industry-digest.md): The week's top moves across a vertical, from deals and executive changes to M&A, GCCs and funding, with the so-what, as a shareable newsletter.

<details>
<summary>Under the hood: Draup tools this prompt typically uses</summary>

`ecosystem_get_vertical_it_spend`, `ecosystem_get_vertical_key_priorities`, `ecosystem_get_vertical_organization_top_top_hiring_accounts`, `ecosystem_get_vertical_outsourcing_vendors`, `ecosystem_get_vertical_outsourcing_workloads`, `ecosystem_get_vertical_techstack_growing`, `extract_entities`, `get_account_details_v3`, `get_account_id`, `get_account_key_solution_offerings_v3`, `get_account_priorities_v3`, `get_deals_landing_data`, `get_deals_service_provider_v3`, `get_deals_workloads_v3`, `get_news_feed_v3`, `get_tech_stack_product_data`, `get_transcripts_copilot_data`, `get_universe_companies_count_v3`, `get_universe_companies_v3`, `get_vertical_key_trends`, `talent_demand_top_companies_v3`, `talent_demand_visualize_core_skills_v3`, `talent_demand_visualize_digital_products_v3`, `talent_demand_visualize_job_post_ym_v3`, `talent_demand_visualize_job_title_v3`, `talent_demand_visualize_location_v3`, `talent_demand_visualize_workloads_v3`

Status: **tested live**. Prompt id: `content-thought-leadership`.

</details>

---

[Back to Content and enablement](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-team-and-stage) · [Playbooks](../../playbooks/README.md) · [Glossary](../../guides/glossary.md)
