[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-team-and-stage) · [Playbooks](../../playbooks/README.md) · [Glossary](../../guides/glossary.md)

# ABM cluster brief

> **Shared priorities, tech moves, signals and personas across the cluster, three or four messaging themes, content ideas and a hook per account.**

| Use it when | Team and stage | Format | Seller type | Time | Draup data |
|---|---|---|---|---|---|
| What do these 5 to 15 accounts have in common that one programme can speak to? Lets one programme speak to a whole cluster while still giving every account its own hook. | Marketing › Account-based marketing | Interactive page + chat version | Everyone | 50–100 Draup calls | Business priorities, Signals & news, Hiring, talent & locations, Tech stack & install base, Executives & moves, Company universe search |

**What it produces:** an interactive programme brief for one-to-few account-based marketing. It answers one question: "What do these 5 to 15 accounts have in common that one programme can speak to?" The masthead shows the cluster, the seller, what was read, a two-sentence thesis, six headline numbers and a graphic that joins each theme to the accounts that state it. Tabs then walk through the brief on a page (the cluster, the three or four themes to run on, a test of your own programme theme, wave 1, Do not, with a Copy brief button), the cluster (who is in it, the seller's footing, a readiness score and a wave per account), shared priorities (a theme by account grid and the Draup priority names inside each theme), tech and sourcing (shared products, stack moves, who holds the work today, offering hiring), signals and timing (what is new, account by account, and who is hot now), buyers (the seats that own the themes and named people per account), messaging and programme (one message per theme, proof, content and a three-wave plan), account hooks (one line per account with the evidence) and a fact ledger. A Method & gaps tab says how the cluster, themes, scores and waves were worked out, and lists every Draup call. Every number traces to a Draup record and is highlighted on the page. Nothing is sent to anyone.

**Where it sits:** Marketing, Account-based marketing, as one-to-few ABM. The [**Target account finder (opportunity-led)**](../../prompts/06-prospecting-and-lists/target-account-finder.md) and the [**ICP and lookalike builder**](../../prompts/06-prospecting-and-lists/icp-lookalike.md) answer who to target; the [**Account dossier**](../../prompts/01-account-research/account-dossier.md) goes deep on one account (one-to-one). This prompt sits between them: it takes a cluster you want to run one programme against and finds what the accounts share. Its themes and hooks hand over to the [**Outreach email sequence**](../../prompts/05-outreach-and-messaging/outreach-email-sequence.md), its wave 1 accounts to the [**Account dossier**](../../prompts/01-account-research/account-dossier.md) and the [**Executive meeting brief**](../../prompts/02-buyers-and-stakeholders/executive-meeting-brief.md).

**Built for your kind of seller:** Claude works out whether you sell services (for example an IT services firm) or products (for example a workflow or identity software vendor), and reads the accounts to match.
- **Services sellers:** your footing is the Draup deal records naming you at each account; headroom is the offering's work held by other providers there.
- **Product sellers:** your footing is your products in each account's Draup tech stack, with usage; headroom is rival products running there. Fill in RIVALS if you know them.

**What you need:** Claude (Opus or Sonnet) with artifacts turned on, and the Draup for Sales connector added and signed in. Web search is not needed: the page uses Draup data and your inputs only.

**How to use it:**
1. Copy the prompt below into a new Claude chat.
2. Fill in the INPUTS block. SELLER, OFFERING and CLUSTER are required. CLUSTER is either a list of 5 to 15 account names (one per line) or a segment (industry, HQ country or region, revenue band), from which Claude takes the largest accounts by IT spend. Leave RUN DATE blank and Claude uses today's date.
3. Optional: PROGRAMME THEME, the angle you have in mind in your own words. The page tests it against the evidence (holds, partly holds, does not hold) and still shows the themes the data supports.
4. Send it. A run makes about 50 to 100 Draup calls and reads about 0.5 to 1MB of Draup output (a priority is about 4KB, a signal or a profile about 1 to 2KB), so it caps how deep it reads each account. Use Opus with code execution turned on if you can: Claude then saves each result to a file and works from compact summaries. With a small context window, use ACCOUNTS 8 or a list of 8. Claude builds the page as an artifact you can share or download.
5. Before you use it: read the Method & gaps tab. Draup priorities are stated intent from earnings calls, annual reports and news, not budget or a live programme. Deal records are public evidence of work, not contract value. Installs often come from job posts, not licences. Themes, readiness scores, waves, messages and hooks are Claude's reading of the data, by rules printed on the page.

**Works in:** Claude only for the full prompt: it builds an interactive page as a Claude artifact, so turn artifacts on. For ChatGPT or Microsoft 365 Copilot, use the chat version below. The quick version works in any AI. [Jump to the chat version](#chat-version-for-chatgpt-and-microsoft-365-copilot).

## 1. Fill in

Edit these lines in the prompt's INPUTS block. Lines marked (optional) can be left blank; Claude works them out from Draup.

| Input | What to enter |
|---|---|
| `SELLER (your company)` | Your company name or website |
| `OFFERING` | The offering in your own words, e.g. "Banking application and core modernisation" or "customer service and workflow automation" |
| `CLUSTER` | EITHER a list of 5 to 15 account names, one per line, OR a segment: industry, HQ country or named region, revenue band, e.g. "US banks, revenue $5bn to $40bn" |
| `CLUSTER NAME (optional)` | What you call the cluster, e.g. "US super-regional banks". Blank = written from the definition. |
| `PROGRAMME THEME (optional)` | The angle you have in mind, e.g. "modernising core and payments without a rip-and-replace". Blank = themes come from the data only. |
| `ACCOUNTS (optional, segment only)` | How many accounts to take from the segment, 5 to 15. Blank = 10. |
| `RIVALS (optional, product sellers)` | Competing product names. Blank = found from Draup. |
| `SELLER TYPE (optional)` | Services / Product. Blank = decided from Draup. |
| `RUN DATE (optional)` | Blank = today's date |

The chat version also asks for:

| Placeholder | What to enter |
|---|---|
| `[Business function]` | Supply Chain |
| `[Persona]` | VP Supply Chain Planning |
| `[Proof point]` | cut planning cycle time at Fabrikam Foods |
| `[Co-sell partner]` | Tailspin Partners |

## 2. Copy the prompt (Claude)

Copy it with the button in the box's top-right corner, fill in the INPUTS block, and paste into a new Claude chat with artifacts on and Draup for Sales connected.

```text
You are a marketing strategist writing an account-based marketing (ABM) programme brief for a cluster of accounts: what the accounts state they are working on, which of those themes the SELLER's OFFERING can speak to, what makes the timing right, who owns each theme, what to say to the whole cluster, and one hook per account. Build it from Draup data (through the Draup for Sales MCP connector) and the inputs below only: no web search, no outside knowledge about the seller, the accounts or their people. Work through every phase, collect the results into ONE JSON data block, check it, then render ONE self-contained HTML page (an artifact where your environment supports one) that follows the page spec and design system exactly. Nothing is sent to anyone.

=== INPUTS ===
SELLER (your company): [Your company name or website]
OFFERING: [The offering in your own words, e.g. "Banking application and core modernisation" or "customer service and workflow automation"]
CLUSTER: [EITHER a list of 5 to 15 account names, one per line, OR a segment: industry, HQ country or named region, revenue band, e.g. "US banks, revenue $5bn to $40bn"]
CLUSTER NAME (optional): [What you call the cluster, e.g. "US super-regional banks". Blank = written from the definition.]
PROGRAMME THEME (optional): [The angle you have in mind, e.g. "modernising core and payments without a rip-and-replace". Blank = themes come from the data only.]
ACCOUNTS (optional, segment only): [How many accounts to take from the segment, 5 to 15. Blank = 10.]
RIVALS (optional, product sellers): [Competing product names. Blank = found from Draup.]
SELLER TYPE (optional): [Services / Product. Blank = decided from Draup.]
RUN DATE (optional): [today's date]

RUN DATE AND TOOL NAMES: if RUN DATE is blank or still shows the placeholder, use today's date. This prompt names Draup for Sales connector tools as they are listed at the time of writing. Connector versions can name a tool a little differently (with or without a _v3 ending, or with the words in another order, e.g. deals_get_landing_data and get_deals_landing_data). If a named tool is not in your connector, use the tool whose name and description return the same data, and add one line to the page's method notes (or its gaps list, if the page has no method notes) saying which tool you used instead. If no tool returns that data, say so on the page and carry on. Some Draup tools always read up to today whatever dates you pass (hiring timelines, tech stack trends): if RUN DATE is in the past, say so on the page.

=== DEFINITIONS (use these everywhere) ===
- Fact: one statement that equals what a Draup record says, with its tool, record and as-of date. Every fact sits on a ledger row. Status: draup (Draup says it), inferred_link (your reading, or a number you computed from Draup facts: a count of accounts, a share, a score, a year-on-year change), or seller_input (from the inputs). Ledger ids: f1, f2, ...
- Fact marker: in any prose field of the data block, write {{f3|the words that state fact f3}} to highlight words backed by ledger row f3, [[fill_in_token]] (lowercase, spaces allowed) for something the seller must supply, and **bold** for emphasis. Every marker id must exist on the ledger.
- Windows (from RUN DATE; Draup date filters take MM-DD-YYYY): last 90 days; last 180 days; last 12 months; the 12 months before that. Write the four ranges into meta.resolution before Phase 1.
- Seller type: Services = 1,000 or more Draup deal records naming the seller, or deal records at least five times the accounts using its top product; Product = its top product on 1,000 or more accounts and fewer than 1,000 deal records; otherwise the larger side, said so. A SELLER TYPE input overrides.
- Offering in Draup terms. Services: two to four Draup outsourcing workloads whose names match OFFERING, chosen from the seller's own workloads (exact names, with the seller's record count for each); when none of the first 30 matches, read the next page (offset 30) before choosing. Skip a catch-all workload (Application Development & Maintenance, IT Infrastructure Management) unless OFFERING names it or the seller's matching records sit mainly there, and say why; a kept catch-all counts for the seller's footing but never for headroom. Product: the seller's own products that make up OFFERING (exact names from get_account_key_solution_offerings_v3, skipping "(Generic Product)" rows and products that plainly belong to another developer, which Draup sometimes lists under a seller; note any you skip in a gap), the core product being the one on the most accounts, its developer name (created_by) and its G2 sub-category. Show the mapping on Method beside the seller's words. When nothing matches, take the closest and say so in a gap.
- Offering functions: the two or three Draup business functions the offering serves, from this list: Management & Strategy, Sales & Marketing, Finance & Accounting, IT, ER&D, Customer Support & Service, Procurement, Supply Chain, Human Resources, Legal, Manufacturing & Production, Financial Services Operations, Construction Operations, Healthcare Operations, Retail Operations, Academic Operations, Travel & Transport Operations, Real Estate Operations, Media Operations, Hospitality Operations. IT is almost always one. A horizontal offering (identity, security, data platforms, cloud) serves every function: use IT plus at most one other, or the read fills with unrelated priorities. Used to read priorities and to aim the buyer search.
- Rivals (product only): four to eight competing products that do the same job, exact Draup names, each with a non-zero universe count. Renamed products of one developer count as one rival. For a workforce offering leave out customer-facing sub-categories (for identity, CIAM), and the other way round.
- The cluster. List mode: each name resolved to one Draup company (the parent, not a subsidiary, hospital or branch), unresolved names listed in a gap. Segment mode: the segment count, then the 40 largest by IT spend; drop companies that are not the kind of company the segment means (for "banks": card networks, asset managers, brokers, exchanges, insurers; for "insurers": brokers, asset managers, reinsurance-only vehicles; for any segment: investment and holding companies, companies whose Draup description shows another main business or another HQ country than the filter), and list each with the reason; when a parent and its subsidiary are both left, keep the one that fits the segment (an insurer owned by an asset manager stays; the asset manager goes) and say so; the cluster = the first ACCOUNTS (default 10) left, by IT spend; the rest are the next wave (named on the Cluster tab, not read). An account is never the seller or a company in the seller's own industry of supply (an IT services firm in a services seller's cluster). The segment filter works on Draup's primary vertical and revenue band, so companies of the same kind filed under another vertical or above the band are missed: say so in a gap.
- Theme (ours): a group of Draup priority NAMES that name the same job, e.g. "core and platform modernisation", "real-time payments", "member service", "prior authorisation and claims". Build five to eight themes from the priority names you read: three to five offering themes (the OFFERING can plainly serve them) and two or three context themes (what else fills the agenda: AI, cost, vendor consolidation, regulation, acquisitions). Each theme has a key (two to five lower-case letters), a name, a short name (22 characters or fewer, for the grid header, e.g. "Core modernisation", "Search & personalise", "Access risk"), a keyword list and an exclusion list for false hits (e.g. "core" must not catch "core earnings" or "core deposits"; "access" must not catch "access to care"). Keywords match case-insensitively as whole words or phrases, never inside another word ("ai" must not hit "maintain" or "claims"), on priority names only (descriptions over-match). On signals they match the title, and the highlight only for phrases of two or more words; always on the full text, never on your own summary of it. A priority can sit in more than one theme. Show the verbatim priority names inside each theme on the page so the reader sees what was grouped.
- States: an account states a theme when at least one of its Draup priorities from the last 18 months falls in it (by source quarter or publication month; Draup labels quarters by the company's fiscal year, so a label can run ahead of RUN DATE: show it as given and count it). Older priorities are listed, not counted. That is stated intent, not spend or a live programme; never call it more.
- Evidence kinds per theme, each counted as accounts: priorities (accounts stating it); signals (accounts with at least one non-sensitive signal in the last 180 days whose title or highlight matches the theme's keywords); stack (accounts where a product you mapped to the theme was first seen by Draup in the last 12 months: a stack move); hiring (accounts whose offering-keyword postings rose year on year, counted only for the themes you mapped the hiring keywords to in Phase 0, and not at all when the top skills in those postings are not the offering's, e.g. store or general IT skills; say which); buyers (accounts with a new leader in the seat that owns the theme; a seat that is merely filled, as every large company has a CIO, does not count).
- Leading theme rule (ours, printed): a theme leads when it is an offering theme, at least half of the cluster states it, and at least one other evidence kind shows at 3 or more accounts. Up to 4; when more qualify, keep the 4 with the most evidence kinds at 3 or more accounts, then the most accounts stating them; say which theme the cap left out. Offering themes that fail the rule are emerging; the rest are context. When no theme leads, say so on the Brief and run the programme on the best emerging theme, marked Low confidence.
- Programme theme test (when PROGRAMME THEME is given): split it into its parts ("cutting access risk while moving off legacy tools" has two) and map each to a theme. Holds = every part maps to a leading theme; partly holds = at least one part maps to a leading theme, or to a theme stated by a quarter or more of the cluster; does not hold = otherwise. Show the counts for each part.
- Relevant signal: a non-sensitive signal that matches a leading theme. Sensitive signals: layoffs (the Layoff category), executive exits, legal action, breaches and outages, regulatory fines, orders and investigations, closures, divestments and sales of units, splits and restructurings, stock-price stories. They may appear on the Signals tab as context with a "not a hook" tag; never in hooks, messages, the thesis or the brief.
- Buying seat: an enterprise-level seat (group or US, not a country, region, division or subsidiary) that owns a leading theme: CIO, CTO, chief digital, data, operations, customer or marketing officer, the head of the business process the offering serves, and security seats only when the offering is security or identity. The CEO is not a buying seat.
- New leader: a person at Director level or above who joined or was promoted into a buying seat at the account in the last 12 months (from title search start dates, executive movements or an Executive Movement signal). A new title for the same person in the same seat, or a seat widened to add the theme, counts only when the record shows a new role start date. When two people hold one seat, take the newer and note it. Exits are sensitive: never hooks.
- Hot now: an account with 2 or more relevant signals in the last 90 days, or a new leader in a buying seat. Up to six cards, ranked by readiness.
- Readiness score (ours, printed, 100 points; it ranks the cluster, it is not a probability): theme fit 35 (35 x the sum, over the leading themes, of 1 for a theme with 2 or more of the account's counted priorities in it and 0.5 for a theme with 1, divided by the number of leading themes); timing 25 (5 per relevant signal in the last 90 days, up to 15, plus 10 for a new leader in a buying seat); access 20 (services: the seller's deal records at the account, records in the offering workloads counted twice, 20 x value / the highest value in the cluster; product: the seller's active offering products at the account, those above Low usage counted twice, scaled the same way); headroom 20 (services: offering-workload records, catch-all workloads left out, held by other IT or business services providers, scaled to the highest; agencies, marketplaces, resellers and staffing firms are not providers unless the offering is marketing or staffing; product: active rival products, scaled to the highest). Round each part to a whole number. With no seller footing anywhere in the cluster, access is 0 for every account and the best possible score is 80: say so.
- Waves (ours, printed): rank by readiness, ties broken by IT spend; Wave 1 = the first third (rounded up), Wave 2 = half of the rest (rounded up), Wave 3 = the rest.
- Message confidence (ours, printed): High = a leading theme stated by at least 70% of the cluster and backed by three other evidence kinds at 3 or more accounts; Medium = any other leading theme; Low = an emerging theme or a hypothesis to test.
- Active product: a stack row with a usage index (Low, Medium or High); a row shown as no longer detected, or with no usage index, is not active. Low usage rows are often job-post mentions: never call them installs, and list a product as shared only at Medium or High usage. Treat a first evidence date that predates the product (a renamed product carries its predecessor's dates, e.g. Microsoft Entra ID shown from 2001) as unreliable: show it as "before" the product and never count it as a stack move. Leave libraries, protocols and code packages (OAuth libraries, LDAP servers, SDKs) out of product lists.

=== DRAUP FILTER NOTES (follow them) ===
- get_account_id {"type":"universe","search_key":"<name>"} returns several hits with scores; take the parent company and keep its exact Draup name (the key). Use the exact name in every deals and talent call: a typed or short name returns {} or 0 with no error.
- Universe calls (get_universe_companies_v3, get_universe_companies_count_v3) take "view_name":"About Company", "pagination":{"limit":n,"offset":0} (counts: limit 10), entity filters as {"or":[...]} or {"not":[...]} under "response_data", and "filters":{"revenue":{"min":..,"max":..}} in USD millions. Keys: primary_verticals, hq_locations, companies, tech_stacks, tech_stack_developer_companies, outsourced_workloads. Sort with "sortBy":"it_spend","sortType":"DESC nulls last" inside pagination. A segment pull of 40 profiles is large (about 4KB each): right after it, write one compact line per company (id, name, primary vertical, sub-verticals, HQ country, revenue, revenue growth, IT spend, workforce, outsourcing size, company type) and work from those lines.
- The companies filter is a contains match (a short or common-word name pulls other names). Wrap each name in double quotes inside the string for an exact match, send at most 12 names per call and no sortBy with a names list. Join every result by account id.
- Countries: Draup names, e.g. "United States of America", "United Kingdom". Named regions: North America = United States of America, Canada; Europe = Germany, France, United Kingdom, Italy, Spain, Netherlands, Sweden, Switzerland, Belgium, Poland; DACH = Germany, Austria, Switzerland; Nordics = Sweden, Denmark, Norway, Finland; APAC = Japan, Australia, Singapore, India, South Korea, China; Middle East = United Arab Emirates, Saudi Arabia, Qatar, Israel.
- get_account_priorities_v3 {"id":<id>,"response_data":{"business_functions":{"or":[<offering functions>]}},"pagination":{"limit":15,"offset":0}}: each priority is about 3 to 4KB (it carries use cases, products and providers). A read at limit 15 is about 50 to 60KB. Earnings-call priorities come first, latest quarter first, then news priorities. Right after each call (or with a script, if you can run code: save the raw result to a file, compact it, read only the compact file) write one compact line per priority (name, business function, source type and quarter or month, up to three top products, up to three providers) and work from those lines. Transcript rows carry source_quarter (YYYY-Qn); news rows carry a publication month.
- get_account_tech_stack_products_v3 {"id":<id>,"response_data":{...},"pagination":{"limit":n,"offset":0}}: rows are sorted by G2 sub-category, then name, so a call that hits its limit is cut alphabetically and silently loses the later categories. Always filter, by tech_stack_sub_categories for both seller types (a workloads filter floods: four workloads can return 100 rows, cut, about 65KB), and when a call returns exactly the limit, split the filter and read again. A developer-company filter on a giant developer (Microsoft, IBM, Oracle) floods the result; developer names are Draup's (e.g. "Salesforce.com", not "Salesforce"). Keep per row: product, sub-category, developer, usage index, first and last evidence dates.
- Deals tools (get_deals_customer_v3, get_deals_workloads_v3, get_deals_service_provider_v3) take {"OR":[...]} lists under response_data and pagination {limit, offset} only. Their names are contains matches too: keep only rows whose key equals the exact name you asked for, or join by id. Provider lists come top N per account (use limit 25); when the limit comes back the total is a floor: say so.
- get_account_signals_v3 {"id":<id>,"filters":{"date_captured":{"min":"MM-DD-YYYY","max":"MM-DD-YYYY"}},"pagination":{"limit":25,"offset":0}}: always send pagination (without it the full history comes back). response_data accepts only categories, locations and accounts. Rows are 0.5 to 1KB each. 20 to 60% of rows are noise: conference notices, disclaimers, charity and community items, stories whose events predate the window (re-dated), and other organisations with the same or a similar name (a company abroad with the same name as the account, a government agency sharing an acronym, a satellite or product named like the account, an account name that is also a common word): keep a row only when its title or highlight is about the account, checked on country and business. Uncategorised rows have no category key.
- recruitment_get_executives {"response_data":{"companies":{"or":[<3 or 4 exact names>]},"job_titles":{"or":[<6 to 8 seat titles>]}},"pagination":{"limit":25,"offset":0}}: a title search across several accounts in one call, with total_count. Profiles are long (about 2KB each; 25 rows about 50KB): write one line per person (name, current title, company as the row names it, role start date) and drop the rest. Large accounts fill the 25 rows with country and divisional seats: read the three largest accounts one per call. Short titles over-match ("CDO" catches collateralized debt staff, "COO" catches subsidiary and hospital COOs) and company names over-match ("Ashcombe" also matches Ashcombe Defence Systems; exclude with "not"): keep only rows whose company is exactly the account, whose seat is a buying seat (DEFINITIONS) and whose role is current (drop rows whose start date is many years old with no later record, or whose exit appears in a signal). An unknown key is dropped silently and returns unfiltered data.
- accounts_executives_key_executives_v3 takes id as a string, but its level filter leaks and any "Chief ... Officer" title reads as C-level: use the title search above for buyers, and this tool only as a fallback for an account the title search misses.
- get_account_executive_movement {"id":<id>,"filters":{"workloads":[<workloads>]}}: up to 10 hires, 10 promotions and 10 exits over about 12 months, with dates; 25 to 80KB per call, mostly engineering directors. For exits, "account" is the new employer, and some rows are mis-mapped to other companies. Keep buying seats only. Optional: the title search gives role start dates already.
- Talent demand: talent_demand_top_companies_v3 {"response_data":{"companies":{"or":[<all exact names>]},"keywords":{"or":[<keywords>]}},"filters":{"job_post_date":{"min":"MM-DD-YYYY","max":"MM-DD-YYYY"}},"pagination":{"limit":20,"offset":0}} returns postings per company in one call; companies with none are simply absent. talent_demand_visualize_job_post_ym_v3 rows come sorted by count: re-sort by month. A bare product name or acronym over-matches ("Pega" in unrelated text, "IAM") and a broad word ("customer service", "ecommerce") pulls store jobs at a retailer: use two-word technical phrases tied to the offering, check the top skills, and say where a count is inflated.
- IT spend in Draup is modelled (often a near-constant share of revenue). Use it to rank, never as a budget.
- Wrong names and wrong keys return {} or 0 with no error. When a call returns 0 or empty unexpectedly, try one fix (exact name, quotes, a smaller list), then record a gap. When parallel calls time out, run them a few at a time.

=== THE STORY AND THE TABS ===
Masthead: the cluster, what the accounts share, and how the seller speaks to all of them. 1 Brief on a page: the cluster line, the themes to run on, the programme theme test, wave 1, the programme in one line, Do not. 2 The cluster: how it was built, the account table with footing, headroom, readiness and wave, how alike the accounts are. 3 Shared priorities: the theme rule, the theme by account grid, the themes with the priority names inside them, which functions own the priorities. 4 Tech & sourcing (product: Tech & installs): products the cluster shares, stack moves, who holds the work or which rivals run, the seller's footing, offering hiring. 5 Signals & timing: hot now, signals by month, the signal table. 6 Buyers: personas, seats found by account, named people, new leaders. 7 Messaging & programme: one message per theme, then three waves. 8 Account hooks. 9 Fact ledger. Then Method & gaps.

=== PHASE 0: RESOLVE ===
1. Seller: get_account_id; keep the id and exact Draup name. Seller type: get_deals_service_provider_v3 {"response_data":{"service_providers":{"OR":["<seller exact name>"]}},"pagination":{"limit":5,"offset":0}} (the row whose name equals the seller's; {} means no deal records) and get_account_key_solution_offerings_v3 {"id":<seller id>} (products with accounts_using). Record both numbers in meta.seller_type_reason with markers.
2. Services: get_deals_workloads_v3 {"response_data":{"service_providers":{"OR":["<seller>"]}},"pagination":{"limit":30,"offset":0}}: the seller's workloads with record counts. Map OFFERING to two to four of them.
3. Product: the offering products from step 1; get_tech_stack_product_data {"id":<core product id>} for the developer and G2 sub-category (and for one rival, if needed). Rivals: use RIVALS if given; otherwise name them provisionally from the core product's sub-category and confirm them in Phase 3 from the stack reads (products from other developers in that sub-category and one or two related ones), checking each with get_universe_companies_count_v3 tech_stacks {"or":["<rival>"]}; drop names that return 0.
4. Offering functions, the hiring keywords (five to eight two-word technical phrases tied to the offering, each mapped to the themes it can evidence once themes exist) and the buyer seat titles (six to eight, e.g. CIO, CTO, Chief Digital Officer, Head of Payments, Chief Operating Officer, Chief Customer Officer, Head of Claims): write them into meta.resolution with the windows.

=== PHASE 1: THE CLUSTER ===
List mode:
1. get_account_id per name (parallel calls are fine); pick the parent company. List names that resolve only to a subsidiary or not at all.
2. Firmographics: get_universe_companies_v3 with "companies":{"or":[<quoted exact names>]}, 12 names per call, limit 20, no sortBy; keep rows whose id is a cluster id.
Segment mode:
1. get_universe_companies_count_v3 with the segment filters: the segment size.
2. get_universe_companies_v3 with the same filters, sorted by IT spend, limit 20, twice (offset 0 and 20): the 40 largest (compact lines). Drop and list companies outside the segment's meaning (DEFINITIONS, the cluster). Take ACCOUNTS (default 10) by IT spend; the rest are the next wave. If fewer than ACCOUNTS remain, widen the revenue band one step and say so.
Both: per account keep name, short name (as people say it, e.g. "Larkfield" or "Ashcombe"), id, primary vertical, HQ country, revenue, revenue growth, IT spend, workforce. Flag numbers that are plainly not the company's own (a growth rate from an acquisition, revenue that includes a pharmacy or retail arm) and never score on them. Private companies often have no revenue in Draup: show n/a, never a guess.

=== PHASE 2: PRIORITIES AND THEMES ===
1. Per account: get_account_priorities_v3 filtered to the offering functions, limit 15. With 12 or more accounts use limit 10. When an account returns fewer than 8, read it once more filtered to Management & Strategy, limit 10 (never unfiltered: that returns unrelated priorities). Compact lines only.
2. Build the themes from the names you read (DEFINITIONS, theme): keywords and exclusions per theme. Count per account and theme the priorities that fall in it (this is the grid), the accounts stating each theme, and the priorities per theme. Pick two to four verbatim examples per theme from different accounts, with their source ("Earnings call 2026-Q3", "News 2026-10").
3. Which functions own the priorities: count priorities read by business function across the cluster (a bars block).
4. Optional, when the budget allows: get_vertical_key_trends {"vertical":"<the cluster's primary vertical>"} for an industry contrast (what the cluster states more or less often than its industry). Use it only when its rows are specific; when they are generic or flagged not relevant, leave it out and add a prio gap.

=== PHASE 3: TECH, SOURCING AND HIRING ===
1. Stack filter, tested once: tech_stack_sub_categories {"or":[...]}. Product: the core product's sub-category, each rival's sub-category, and two to four next to them (e.g. contact centre, help desk, BPM, RPA, low-code). Services: four to six G2 sub-categories for the platforms the offering builds on (for commerce: e-commerce platforms, order management, product information management, personalisation, search, customer data platforms; for core banking: core banking, payment processing, loan origination). Run it on the largest account at limit 100. If it returns exactly 100 (cut) or fewer than 10, adjust once (split or swap the filter) and record what worked. Then read every account with the same filter.
2. From the reads: shared products (at 3 or more accounts, with the accounts); stack moves (first evidence in the last 12 months; mark which are at 2 or more accounts); map each product that plainly serves a theme to that theme (for the stack evidence).
3. Services footing and headroom: get_deals_customer_v3 {"response_data":{"service_providers":{"OR":["<seller>"]},"customers":{"OR":[<all exact names>]}},"pagination":{"limit":50,"offset":0}} (all the seller's records per account) and the same with "workloads":{"OR":[<offering workloads>]}; keep rows whose key equals a cluster name. Then per account get_deals_service_provider_v3 {"response_data":{"customers":{"OR":["<exact name>"]},"workloads":{"OR":[<offering workloads, catch-all left out>]}},"pagination":{"limit":25,"offset":0}}: providers holding the offering's work with records; drop the seller and names that are plainly not IT or business services providers; headroom = the sum of the rest.
4. Product footing and headroom: from the stack reads, per account the seller's offering products (active or not, usage, first and last evidence) and the rival products (active, usage). Where a stack read was cut or missed the seller, confirm with one get_universe_companies_v3 call with the quoted cluster names plus tech_stacks {"or":[<offering products>]}. Optional: providers in the offering's service workloads (step 3) for up to 5 accounts, as partners to work with.
5. Hiring: talent_demand_top_companies_v3 with all exact names and the hiring keywords, last 12 months and the 12 before (two calls): postings per account and the year-on-year change. talent_demand_visualize_job_post_ym_v3 with the same filters over 24 months: the monthly series for the cluster (mark the current month partial). talent_demand_visualize_core_skills_v3 with the same filters, last 12 months, limit 20: the skills those postings ask for.

=== PHASE 4: SIGNALS ===
1. Per account: get_account_signals_v3, last 180 days, limit 25. For an account that hits the limit, read the last 90 days again at offset 25 (and 50 if needed) so timing is complete for every account; note how far back each read reaches. When sensitive rows are more than half of a read (one legal story can fill it), read again with categories that exclude them.
2. Clean: keep rows about the account; drop the rest and count them. Tag each kept row: the themes it matches (keywords on title and highlight), sensitive or not (DEFINITIONS), and the date.
3. Per account: relevant signals in the last 90 days, and the latest relevant one. A monthly series of relevant signals for the cluster. Hot now cards by the rule.

=== PHASE 5: BUYERS ===
1. Title search: recruitment_get_executives with three or four accounts per call and the seat titles, limit 25. Keep senior people in the seats (DEFINITIONS); note their role start dates. For an account with no seats found, one fallback call: accounts_executives_key_executives_v3 {"id":"<id>","filters":{"business_functions":[<offering functions>],"level_in_orgs":["c-officer","senior leadership"]},"pagination":{"limit":15,"offset":0}}, checking titles by hand.
2. Moves (optional, skip near the budget): get_account_executive_movement for the four largest accounts, filtered to the offering workloads (services) or the tech workloads of the offering (product): hires and promotions into buying seats in the last 12 months. Also read Executive Movement signals from Phase 4 (a new CIO is often only there).
3. Group seats into three to five personas (e.g. CIO and CTO; digital; payments; service operations; COO), each with the themes it owns and the number of accounts where Draup shows it. A grid of seats found per account. Two to four named people per account (prefer new leaders and the seats that own the leading themes). Draup shows titles, not reporting lines or buying roles: personas say who to aim at, never who decides.

=== PHASE 6: THEMES, SCORES AND WAVES ===
1. Evidence per theme (five counts), the leading theme rule, emerging and context. The programme theme test.
2. Readiness per account with the parts, the wave, the rank, and the lead theme for that account (the leading theme it states with the most supporting evidence there: a signal, a stack move or a new leader in the owning seat).
3. lead_line per account: one short line, e.g. "Lead with core modernisation. New technology leader. 2 relevant signals in 90 days."

=== PHASE 7: MESSAGES, PROGRAMME, HOOKS AND THE BRIEF ===
1. msg.items: one per leading theme (and, when fewer than three lead, the best emerging one), each {rank, title (under 60 characters), theme, conf, why (one line: the counts and evidence, with markers), message (two or three sentences to the whole cluster, in the seller's voice, no claims about any account's plans beyond what Draup holds), persona, proof (two or three lines: Draup facts about the seller, e.g. its deal records in the offering workloads or its installs, with markers, plus [[fill-ins]] for what only the seller can show, e.g. [[regional bank core migration case study]]), content (two or three {format, line}: point of view, peer benchmark of the cluster, executive roundtable, workshop, displacement offer, value assessment), cta (one line)}.
2. msg.programme: three waves over 8 to 10 weeks, each {wave, weeks, title, accounts (the wave's short names), steps (three or four lines with channels: point of view, benchmark, roundtable, account workshops, executive outreach)}. Services usually: a point of view and a roundtable on the lead theme, a cluster benchmark, then account workshops. Product usually: a peer benchmark of the cluster's stacks and priorities, an expand offer where the seller is installed at low usage, a displacement offer where a rival runs, a value workshop for greenfield accounts. msg.avoid: three or four lines (always: no sensitive news as hooks; do not cite deal records or installs as contract value or licences; do not claim an account told the seller anything).
3. hooks.items: one per account in rank order, each {rank, name, wave, score, parts, theme, hook (one or two sentences that name the theme and carry at least one marker; it cites what Draup holds, e.g. "the 2026-Q3 call names...", "Draup first saw ... in March", never what the account told anyone), aim (one or two named people with titles, or the seat when none was found), cite (one priority name or signal title with its marker and source), footing (the seller's footing and the headroom, with markers), avoid (the account's sensitive news, by kind, or "nothing found")}.
4. brief: headline (one sentence: what to lead with, marked as our reading), cluster_line (with markers: the cluster and the counts behind the leading themes), test (or null), wave_line, programme_line, avoid (three or four lines).
5. Each tab: question, scope, read (two or three lines, our reading, with markers), used_text (the tools it rests on), and its blocks (DATA BLOCK). takeaways: one or two lines per tab (brief, cluster, prio, tech, signals, buyers, msg, hooks), with markers.
6. meta.thesis: two sentences with markers: the shared agenda (our reading) with the counts behind the top two themes, and where to start (the wave 1 accounts). meta.reach_line: accounts, their combined revenue and IT spend (say "across the N with revenue in Draup" when some have none), and what was read. meta.kpis: six [label, value, note]: Accounts; Leading themes; State the lead theme (n of N); Signals, 90 days (relevant); Buyers mapped (named, senior); [Seller] footprint (services: accounts with a deal record; product: accounts with an active offering product).

=== PHASE 8: LEDGER AND CHECK ===
Write every fact the page uses as a ledger row: id, statement, value, tool, record (the filter or the record, e.g. "get_account_priorities_v3 id 735343, priority name"), asof (RUN DATE), status, note (e.g. "computed", "theme by our grouping"). If you can run code, compute the theme counts, evidence, scores, waves and the checks with a script, not by hand, and match theme keywords on the full saved text, not on your compact lines.
Claim check: every {{id| marker resolves to a ledger row; every sentence in thesis, reach_line, reads, theme lines, cluster_line, test line, why, proof, hook, cite, footing and takeaways that holds a digit has it inside a marker (strip markers and look for leftover digits). Digits inside a name are exempt (S/4HANA, Northwind 360, Fabrikam 3D), and so are dates in a source label (2026-Q3), window phrases ("in 90 days", "last 12 months"), wave names, rule text and KPI tiles. Grid check: the matrix has one row per account and one cell per theme key, in the themes' order; each theme's n equals the accounts with a non-zero cell, and its np the sum of its column. Hook check: every account has one hook; no hook or message uses a sensitive signal. Fix before rendering.

=== DATA RULES AND GAPS ===
- Every number equals what Draup returned, with its unit. Universe revenue and IT spend are USD millions.
- Never fill a gap with a guess: null or [] plus a line in meta.gaps {tab, text} tagged with the tab it affects (brief, cluster, prio, tech, signals, buyers, msg, hooks, ledger, method). Always include gaps for: priorities being stated intent read at a capped depth per account; IT spend being modelled; accounts with no revenue in Draup; stack reads that were cut or filtered, and installs coming partly from job posts; provider lists being a floor (services) or usage being an index, not seats or spend (product); signal limits hit and the noise removed; title search being titles, not reporting lines; hiring counts inflated by keyword matching where you saw it; and the vertical contrast when it was left out.
- Markers render in prose fields: thesis, reach_line, line, read, cluster_line, test line, why, message, proof, cta, hook, aim, cite, footing, persona line, hot line, table cells, stat notes and takeaways. Never put a marker in titles, labels, KPI tiles, rule text, resolution lines, gaps or calls.
- Name people only as Draup lists them, in aim and named fields. Never use he, she, him, her or his, including inside a quoted record title: replace the pronoun with "the" or the person's name and say so in the ledger note. No em or en dashes. No flattery or marketing adjectives. Plain, specific, numbers first.
- Context, not calls, is usually the limit: priorities are 3 to 4KB each, title-search profiles about 3KB, stack rows about 0.5KB. Keep compact lines and drop raw output once written.
- Call budget: about 70 to 100. Near the budget, skip in this order: the vertical contrast, executive movements, the second priority read, the product partner read, the skills call. Name what you skipped in a method gap.
- Record every Draup call in meta.calls as {n, tool, params (short), result (short)}.
- Never store or show emails, phones, social links or the demographic fields (gender, ethnicity, age) some profiles carry.

=== DATA BLOCK ===
One JSON object.
{
 "meta": {"sample": false, "seller", "seller_id", "seller_type": "services|product", "seller_type_given": bool, "seller_type_reason", "offering": {"name" (cleaned), "short" (two to four words, e.g. "core and payments modernisation"), "given" (as typed), "draup": [workloads or products], "rivals": [product only]}, "cluster": {"name", "short" (for the page title, e.g. "US regional banks"), "mode": "segment|list", "definition" (prose: the filter or the list, and how the accounts were picked)}, "theme_given" (or null), "theme_line" (the input and that it was tested, or "None given. The themes come from the data."), "theme_rule", "wave_rule", "signals_line", "buyers_line", "built": "RUN DATE", "reach_line", "thesis", "kpis": [["label","value","note"]] (six), "firms": [{"key","name","short"}] (the seller first), "score_parts": [["fit","Theme fit",35],["timing","Timing",25],["access","Access",20],["headroom","Headroom",20]] (product: label access "Installed base" and headroom "Rival pressure"), "resolution": [lines], "calls": [{"n","tool","params","result"}], "gaps": [{"tab","text"}]},
 "themes": [{"key","name","short","status": "lead|emerging|context","n" (accounts stating it),"of" (cluster size),"np" (priorities in it),"fact" (the ledger id for "n of of"),"line" (one line with markers),"persona","ev": {"priorities","signals","stack","hiring","buyers"} (account counts),"examples": [{"account","text" (verbatim priority name),"source"}]}] (order: leading themes in the offering's own order, then emerging, then context),
 "brief": {"headline","cluster_line","test": {"given","verdict": "holds|partly|no","line"} or null,"wave_line","programme_line","avoid": []},
 "cluster": {"question","scope","table_title","table_sub","rows": [{"name","short","id","flag","vertical","vshort","country","country_short","revenue","it_spend","growth","foot" (services: "all (offering)" records, e.g. "4 (2)"; product: active offering products, e.g. "3 (1 above Low)"),"held": [] (services: up to 3 providers holding the offering work; product: up to 3 rival products at High usage),"score","parts": {"fit","timing","access","headroom"},"wave","rank","lead" (theme key),"lead_line"}] (in rank order),"blocks_top": [] (a stats block: how the cluster was built),"blocks": [] (a bars block: accounts stating each theme; the next wave as a table or chips),"read": [],"used_text"},
 "prio": {"question","scope","rule" (how themes were grouped and how many priorities were read),"matrix_sub","matrix": [{"name","cells": {"<theme key>": n}}] (one row per account, same order as cluster.rows; a key for every theme),"blocks": [] (bars: priorities by owning function; optional priorities block for the industry contrast),"read": [],"used_text"},
 "tech": {"question","scope","blocks": [] (tables: products the cluster shares, stack moves; services: bars of providers holding the offering work, a table of the seller's records per account; product: a table of the seller's installs with usage, bars of rival products running; then a series of offering hiring by month, pairbars of hiring by account (last 12 vs prior 12) and chips of skills),"read": [],"used_text"},
 "signals": {"question","scope","hot": [{"kicker": "Hot now","name","line"}],"table_title","table_sub","rows": [{"date","account","type","title","source","fact","themes": [],"sensitive": bool}] (newest first; relevant and sensitive rows, up to 60),"blocks": [] (a series: relevant signals by month),"read": [],"used_text"},
 "buyers": {"question","scope","personas": [{"kicker" (e.g. "CIO / CTO · found at 7 of 10"),"title","line","themes": [],"foot"}],"grid": {"title","sub","functions": [] (seat names),"rows": [{"name","cells": [counts in the functions' order]}]},"named_title","named_sub","named": [{"account","people": [{"name","title","new": bool}]}],"blocks": [],"read": [],"used_text"},
 "msg": {"question","scope","rule","items": [{"rank","title","theme","conf": "high|medium|low","why","message","persona","proof": [],"content": [{"format","line"}],"cta"}],"programme": {"title","sub","waves": [{"wave","weeks","title","accounts": [],"steps": []}]},"avoid": [],"used_text"},
 "hooks": {"question","scope","rule" (the readiness score in words),"items": [{"rank","name","wave","score","parts","theme","hook","aim","cite","footing","avoid"}],"used_text"},
 "takeaways": {"brief":[],"cluster":[],"prio":[],"tech":[],"signals":[],"buyers":[],"msg":[],"hooks":[]},
 "facts": [{"id","statement","value","tool","record","asof","status":"draup|inferred_link|seller_input","note"}],
 "sources": ["one line: the Draup connector and call count, and that no web pages were opened and nothing was sent"]
}
vshort and country_short are short display names ("Banking", "US"). Revenue, IT spend and growth are numbers or null (the page shows n/a). Every block has "type", "title", optional "sub", optional "note", optional "span" (1 = half width) and optional "empty". KPI tiles and stat tiles that state a number carry a fact marker in their note. Types:
- stats: "items" [["value","label","note"]] (three or four tiles).
- bars: "unit", optional "max", "rows" [{"name","v","lab" (optional),"sub" (optional)}].
- pairbars: "a_label", "b_label", "rows" [{"name","a","b","a_lab","b_lab","delta" (e.g. "+28%")}].
- series: "unit", "months" ["YYYY-MM"], "series" [numbers], "partial" (true when the last month is partial).
- table: "headers" [], "rows" [[cells]], "num" [indexes of right-aligned columns].
- chips: "items" [["text","tone"]] (tone acc|good|heat|part|line).
- priorities: "items" [{"title","category","fit" (Direct|Adjacent|Context),"line","examples": []}].
- prose: "text".

=== RENDERING ===
If the chat includes the Draup ABM renderer file (abm-cluster-renderer.html): replace __TITLE__ with "[Seller] [cluster short] ABM brief" (HTML-escaped: & becomes &amp;) and __DATA__ with the JSON (escape every "</" as "<\/"), and publish that file unchanged otherwise. The renderer draws every tab from the data (the masthead graphic, the theme cards, the grid, the readiness bars, the hooks), turns the markers into highlights and checks them on the ledger tab. Then skip the page spec below.
Otherwise write the page yourself: put the JSON in <script id="data" type="application/json"> and draw every panel from it with plain JavaScript (no external chart or UI libraries), so the words and numbers on the page are exactly those in the data. Turn {{id|words}} into <mark> elements with a tooltip (statement, value, tool, record, as of) that jump to the ledger row on double-click, [[x]] into a grey mono chip "[x]", and **x** into bold.

=== PAGE SPEC ===
Title "[Seller] [cluster short] ABM brief". Max content width 1200px; works from 360px; light and dark mode.
A. MASTHEAD (dark band): slug line in mono caps "ABM cluster brief · Prepared for [Seller] · [date]" with chips for seller type and "Prep only · nothing sent"; "[Cluster name]: what [N] accounts share, and how [Seller] speaks to all of them" very large; the reach line; the thesis in italic serif with its markers underlined; six KPI tiles; beside the title a graphic: the non-context themes in the middle in their colours, the accounts on a ring around them, a thread from each theme to each account that states it (thicker for more priorities), Wave 1 accounts labelled with short names and the rest named on hover; reduced motion respected.
B. STORY RAIL: one step per tab; scrolls sideways on phones.
C. TAB BAR: sticky, real tabs (role="tablist", one panel visible at a time, arrow keys move between tabs, each deep-linkable by #id). Each panel opens with "Step N", the question headline, one line of scope and the tab's takeaways; blocks sit in a two-column grid (span 1 = half width, one column under 900px); "Our reading" lines follow; gaps show in a "Draup data gaps on this tab" callout; it ends with a mono line "Draup data used: [used_text]".
D. TAB CONTENT
1 Brief on a page: the headline; the cluster line; the accounts as chips coloured by wave; the programme theme test with its verdict; the leading themes as cards (name, status, "n of N accounts state it" with a meter, the line, five evidence dots with counts, who it speaks to); emerging themes in one line; wave 1 accounts (rank, name, lead line, score) linking to Account hooks; the programme in one line; Do not; a Copy brief button that copies a plain-text version (thesis, accounts with wave and score, the test, themes, messages with content, the programme, the hooks with aim, Do not).
2 The cluster: the build stats; the account table (name with flag, industry and HQ, revenue, IT spend, growth, footing, held by or rivals, a stacked readiness bar with the total and a tooltip of the parts, wave pill) with a legend of the four parts; the blocks.
3 Shared priorities: the rule; the grid (accounts down, themes across with their colour, "n/N" under each theme name, cells shaded by count, a dot for none, a Themes count per row); the theme list (name, status, counts, line, verbatim examples with sources); the blocks.
4 Tech & sourcing: the blocks in order.
5 Signals & timing: hot now cards; the monthly series; the signal table (captured, account, type, title highlighted with its marker and source, theme chips, a "Context only, not a hook" chip on sensitive rows, which are dimmed) with a filter by type.
6 Buyers: persona cards; the seats grid; named people per account with a "New in role" chip.
7 Messaging & programme: the rule; one card per message (rank, title, theme chip, confidence pill; why; three columns: the message and who it is for, proof, content and formats; call to action); the three waves side by side; Do not.
8 Account hooks: the rule; a wave filter; one card per account (rank, name, wave pill, readiness bar; "Lead with" theme chip; the hook large; Aim at, Cite, Footing, Avoid).
9 Fact ledger: tiles (facts by status, highlights on the page, distinct facts used, Pass or Fail claim check, fill-ins listed); a status filter; the table, each row an anchor the highlights jump to.
ref Method & gaps: seller with id; seller type and the decision; offering mapping (and rivals); the cluster and how it was built; programme theme; theme grouping; leading theme rule; readiness score; waves; signals read; buyers read; message confidence; resolution lines; gaps by tab; every call; sources.
Charts: inline SVG, canvas or CSS only; a legend whenever colours carry meaning; tooltips on every bar, cell and dot; aria-labels; tabular numbers. Use class names that cannot collide with the layout's own (a table and a grid must never share a class).

=== DESIGN SYSTEM (use exactly) ===
Fonts: Archivo (display and body), IBM Plex Mono (eyebrows, chips, labels, dates, sources), Newsreader italic (thesis), with system fallbacks.
Light tokens: --bg #ecf0f3; --surface #fbfcfd; --surface-2 #e1e7ec; --ink #10171e; --ink-2 #364552; --muted #5b6a77; --rule #cfd8df; --grid #dde4ea; --accent #1f5f9e; --accent-ink #164a7d; --accent-soft #dbe7f2; --good #2f7d4f; --good-soft #dcefe3; --heat #a4560f; --heat-soft #f4e4cf; --part #22766c (the seller) with --part-soft #d5ebe7; --band #10233a; --band-ink #e8f0f7; --band-muted #9fb3c6; --band-line #2c4663; --mark #f6dfa6 and --mark-line #c98a12 (fact highlight); --risk #c23b3b.
Dark tokens (prefers-color-scheme: dark unless data-theme="light", and [data-theme="dark"]): --bg #0d1217; --surface #141b22; --surface-2 #1b242d; --ink #e5ecf2; --ink-2 #b6c3cf; --muted #8d9cab; --rule #29353f; --grid #212b35; --accent #5d9ad6; --accent-ink #8ab9e6; --accent-soft #17293a; --good #6cc08f; --good-soft #16301f; --heat #e39b4c; --heat-soft #3a2a18; --part #5cc0b2 with --part-soft #14302c; --band #0a1621; --band-ink #e5ecf2; --band-muted #8ea3b6; --band-line #1f3349; --mark rgba(240,179,80,.22); --mark-line #e0a84a; --risk #ec6f6f.
Theme colours, in theme order: --accent, --part, --heat, --good, a violet (#7a5ba8 light, #be96dc dark), --muted, then --ink-2. Wave pills: Wave 1 solid --part with --surface text; Wave 2 --accent-ink on --accent-soft; Wave 3 --ink-2 on --surface-2 with a 1px dashed --muted border. Confidence pills: High solid --good; Medium --accent-ink on --accent-soft; Low as Wave 3. Readiness parts: theme fit --accent, timing --heat, access --part, headroom --good.
Fact highlight: background linear-gradient(transparent 58%, var(--mark) 58%), 1.5px bottom border in --mark-line, cursor help.
Type: title clamp(2.4rem, 6.6vw, 4.4rem), weight 800, font-stretch 72%. Tab headlines 1.75rem, weight 750. Eyebrows and chips: mono, 0.58 to 0.72rem, uppercase, letter-spacing 0.05 to 0.09em. Body 0.95rem, line-height 1.55, prose max 70 characters wide. Chips 3px radius; pills 10px; cards 6px radius with 1px rules; tables with mono uppercase headers on --surface-2 and horizontal scroll on small screens; respect prefers-reduced-motion.

=== FINAL CHECK BEFORE YOU PUBLISH ===
- Seller, offering mapping, rivals (product), the cluster and the windows resolved and shown on Method, with the names that returned data.
- Every account was read the same way (priorities, stack, footing, signals, buyers), and the page says where a read was cut or thin; priorities older than 18 months are listed, not counted; signals cover the full 90 days at every account; same-name organisations are dropped.
- Themes group priority names by printed keywords; the grid, the theme counts and the evidence counts agree; the leading theme rule, readiness, waves and confidence follow the printed rules.
- Rows from contains-matched calls were kept only for the exact account; no signal about another company is counted.
- Counts are called priorities, signals, deal records, installs, postings or people, never spend, contract value, licences or market share; priorities are called stated intent.
- No sensitive signal is used in a hook, a message, the thesis or the brief.
- Every hook names a theme and carries a marker; every message is marked as our reading; fill-ins mark what only the seller can show.
- Every {{id| marker resolves; every number-stating sentence carries one; the claim check and the grid check pass.
- No em or en dashes, no he, she, him, her or his, nothing invented.
```

## Chat version for ChatGPT and Microsoft 365 Copilot

A structured answer in the chat instead of an interactive page. Replace the `[bracketed]` parts in its INPUTS block.

```text
Act as my ABM copywriter. Use Draup for Sales for every fact. Don't use outside knowledge unless I ask, and label it if you do.

INPUTS (edit these)
- Accounts: [websites, up to 10 per pass, e.g. cohowinery.com, proseware.com, consolidatedmessenger.com]
- Business function: [e.g. Supply Chain]
- Persona: [title, e.g. VP Supply Chain Planning]
- What I sell: [one line, e.g. supply-chain planning software — skip if you ran the start-here prompt]
- Proof point (optional): [e.g. cut planning cycle time at Fabrikam Foods]
- Co-sell partner (optional): [e.g. Tailspin Partners]

CONTEXT (optional)
A CFO hears cost and risk; a planning VP hears forecast accuracy and inventory. One dated, relevant signal beats three generic ones.

STEPS
1. Take the first 10 accounts and resolve them by website in one company lookup, confirming each parent (not a subsidiary or brand). Retry any that don't resolve with one name lookup using the group or legal name (the registered group name, not the brand name), showing the match and score; list any that still fail and carry on, never dropping one silently.
2. For each, pull its top 3 [Business function] priorities (newest first, with source and quarter) and keep the best fit for [What I sell].
3. Pull one news feed for all 10, last 60 days, money-or-change categories (deals, new sites, leadership moves, acquisitions, investments, layoffs). If one account fills over a third of items, pull again without it. For accounts with nothing, check top-ranked signals in the window.
4. Keep one item per account where the account is the actor, preferring one linked to the priority. Orders placed with the account are context only.
5. Write 2 sentences to [Persona], in their language: the signal and date; then the priority link and the problem [What I sell] solves for them, ending in a soft question. [Proof point] in at most two messages; with [Co-sell partner], add ONE joint note for the strongest row.
6. For the first account, pull its top 3 executives in [Business function] and pick the closest match to [Persona].

OUTPUT
- Bottom line: 2 sentences — how many accounts have a strong hook and which to send first.
- Recommended next step: who to send first (name and title from step 6), and the dated signal; if none, say so.
- Table: Account | Signal (date) | Priority (quarter) | Strength | Message. Strong first. Strong = signal links to priority; OK = both, unlinked; Weak = priority only.
- Detail: sources for each row; the joint partner note; "Skipped" (not found or no [Business function] priority).
- Gaps: what Draup lacked, to ask in discovery.

RULES
- If Accounts is a segment (industry, country, revenue band) instead of names or websites, take its 10 largest companies by IT spend in Draup, list them with their websites, then run the steps.
- 45 words or fewer per message. No flattery or claims about the reader's own work.
- No qualifying signal: write from the priority alone, mark Weak. Never invent or re-date a signal.
- Quote priorities in Draup's words. After 10 accounts, show the table and continue unless I say stop.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Date every fact. If Draup has no data, write "Not in Draup"; never fill gaps from memory. If a name returns nothing, retry once with Draup's spelling and say which worked.
- Quarter and year labels follow the company's fiscal calendar and can run ahead of the calendar year; say so when they do.
- News: the company must be the actor. Drop stock chatter, politics, charity, sponsorships, awards, passing mentions, look-alikes and re-dated stories; keep outages, breaches or inquiries only if they bear on What I sell. Flag conflicting or single-source figures as unverified.
- If an account sells technology or services, drop priorities, news and hiring about its own products before choosing an angle.
- People (professional information only): check each full title against the function; flag subsidiary or branch staff. To widen, pull the next page of 10 in the function once and look for Chief, EVP, CIO or 'Head of' titles. A C-level profile whose tenure or past employers don't fit the parent is "verify": keep them out of copy. Never show or use the demographic fields (gender, ethnicity, age), emails, phones or social links some profiles carry.
- Phone-first: Bottom line and next step first; up front at most 2 tables (5 columns, 10 rows); the rest under "Detail". About 450 words including tables; then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Bottom line and next step first. For [Accounts] (up to 10; if it is a segment, take its 10 largest by IT spend), selling [What I sell]: the 2–3 priorities most of them share in Draup (how many accounts, dated proof), then a 2-sentence opener per account, tied to one stated priority and one 60-day signal. Table: Account | Shared theme | Signal (date) | Strength | Opener. Strong first (signal ties to the priority).
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer (page or chat version).

```text
Turn the wave 1 hooks (or the Strong rows, in the chat version) into a 3-touch sequence per account: day 1 email, day 4 LinkedIn, day 9 close-the-loop.
```

```text
Run it again with PROGRAMME THEME set to the strongest theme, and show where it holds and where it does not.
```

```text
Do the next 10 accounts on my list.
```

```text
Write a LinkedIn connection note under 300 characters for each wave 1 account.
```

## Tips for better results

- The interactive page builds the cluster brief from the themes the accounts share; the chat and short versions write a two-sentence opener per account, up to 10 per pass.
- Fill in PROGRAMME THEME to test your own angle against the evidence before you build content around it.
- Accounts in later waves (Weak rows in the chat version) aren't wasted: they often need a call or a different theme rather than an email.
- In the chat version, narrow to one business function and persona: the same signal reads very differently to a CFO and a planning lead.

## Related prompts

- [Outreach email sequence](../../prompts/05-outreach-and-messaging/outreach-email-sequence.md): Six emails in two threads over 14 days, to the person to start with and a second committee member, every fact traced in a fact ledger.
- [Account dossier](../../prompts/01-account-research/account-dossier.md): An interactive dossier: thesis, headline numbers, ranked plays, install base or service footprint, partners and competition, people, priorities and financials.
- [Executive meeting brief](../../prompts/02-buyers-and-stakeholders/executive-meeting-brief.md): A bottom line and meeting card with objective, opener, lead plays, the ask and what to avoid, then how the executive operates and talking points.
- [Signal-led emails for up to 10 accounts](../../prompts/04-signals-and-timing/signal-to-email.md): For one account or up to 10 per pass: the most relevant recent signal (preferring your territory), the priority it supports, a fact check, and a short opener written in your persona's language that ends in one easy ask.
- [Event and campaign audience list](../../prompts/06-prospecting-and-lists/audience-list.md): Executives by title, function, level and location at target accounts, with why each fits, who is new in role, and a hook per person.

<details>
<summary>Under the hood: Draup tools this prompt typically uses</summary>

`accounts_executives_key_executives_v3`, `get_account_executive_movement`, `get_account_id`, `get_account_key_solution_offerings_v3`, `get_account_priorities_v3`, `get_account_signals_v3`, `get_account_tech_stack_products_v3`, `get_deals_customer_v3`, `get_deals_landing_data`, `get_deals_service_provider_v3`, `get_deals_workloads_v3`, `get_tech_stack_product_data`, `get_universe_companies_count_v3`, `get_universe_companies_v3`, `get_vertical_key_trends`, `recruitment_get_executives`, `talent_demand_top_companies_v3`, `talent_demand_visualize_core_skills_v3`, `talent_demand_visualize_job_post_ym_v3`

Status: **tested live**. Prompt id: `content-abm-cluster`.

</details>

---

[Back to Content and enablement](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-team-and-stage) · [Playbooks](../../playbooks/README.md) · [Glossary](../../guides/glossary.md)
