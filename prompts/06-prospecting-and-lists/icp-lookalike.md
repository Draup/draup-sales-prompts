[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-team-and-stage) · [Playbooks](../../playbooks/README.md) · [Glossary](../../guides/glossary.md)

# ICP and lookalike builder

> **An ICP drawn from your existing clients, the patterns behind your strongest accounts, and a lookalike list of companies you don't serve yet.**

| Use it when | Team and stage | Format | Seller type | Time | Draup data |
|---|---|---|---|---|---|
| What does our best-fit customer look like, and who else looks like them? Turns your best clients into a clear profile and a list of lookalikes ready for targeting. | Marketing › ICP & segmentation | Interactive page + chat version | Everyone | 75–110 Draup calls | Tech stack & install base, Company universe search |

**What it produces:** an interactive ICP page for your company and one offering. It answers one question: "What does our best-fit customer look like, and who else looks like them?" The masthead shows the seller, the offering, the clients read, a two-sentence thesis, six headline numbers and a target graphic (your clients inside by tier, the lookalikes outside by fit). Tabs then walk through the ICP on a page (industry, size, home country, tech markers and what else clients buy, with a Copy ICP button), who buys today (client share against the market and the lift, by industry, revenue band and country), your strongest accounts (tiers, by a printed rule), the tech and buying pattern, a scored lookalike list of companies you do not serve yet, plays, and a fact ledger. A Method & gaps tab says how clients, the baseline, the ICP, the tiers and the fit score were worked out, and lists every Draup call. Every number traces to a Draup record and is highlighted on the page. Nothing is sent to anyone.

**Where it sits:** Marketing, ICP and segmentation, after the [**Market opportunity scan**](../../prompts/14-industry-intelligence/market-scan.md) and before the [**Target account finder (opportunity-led)**](../../prompts/06-prospecting-and-lists/target-account-finder.md). The Market opportunity scan sizes a market from the outside; the Target account finder (opportunity-led) starts from criteria you already have. This prompt starts from your own clients for one offering, as Draup sees them, and works out the criteria. Its ICP filters and lookalikes hand over to the [**Target account finder (opportunity-led)**](../../prompts/06-prospecting-and-lists/target-account-finder.md), the [**Account dossier**](../../prompts/01-account-research/account-dossier.md) and the [**Outreach email sequence**](../../prompts/05-outreach-and-messaging/outreach-email-sequence.md).

**Built for your kind of seller:** Claude works out whether you sell services (for example an IT services or quality engineering firm) or products (for example an observability or data platform vendor), and reads your clients to match.
- **Services sellers:** your clients are the companies with Draup outsourcing deal records naming you in the offering's workloads (for example Software Testing). The market is every company that outsources those workloads to anyone. Lookalikes outsource the same work and have no Draup link to you; the page shows who holds that work today.
- **Product sellers:** your clients are the companies whose Draup tech stack shows the offering's products. The market is every company running your products or a rival's in the same category. Lookalikes run a rival and none of your products. Fill in RIVALS if you know them: Draup only finds rivals in your core product's own category, so a rival filed elsewhere (a lakehouse against a warehouse, say) is missed.

**What you need:** Claude (Opus or Sonnet) with artifacts turned on, and the Draup for Sales connector added and signed in. Web search is not needed: the page uses Draup data and your inputs only.

**How to use it:**
1. Copy the prompt below into a new Claude chat.
2. Fill in the INPUTS block. SELLER and OFFERING are required. Leave any other line blank and Claude works it out from Draup; leave RUN DATE blank and Claude uses today's date.
3. Send it. A run makes about 75 to 110 Draup calls. Company profiles in Draup are long (about 4 to 5KB each), so a run profiles up to 40 clients and up to 40 lookalikes. Use LOOKALIKES 25 if your Claude plan has a small context window. Claude builds the page as an artifact you can share or download.
4. Optional, and it makes the ICP far more reliable: paste your CUSTOMERS list (names, one per line, up to 60). It replaces Draup's client evidence; names Draup cannot match are listed.
5. Before you use it: read the Method & gaps tab. Draup's client evidence is weak by nature. A deal record is public evidence of work (press, case studies, job posts), not contract value or a live engagement. A product install is evidence in a company's tech stack, which often comes from job posts, not a licence. Tech markers are the weakest signal on the page. The ICP, tiers, fit scores and plays are Claude's reading of the data, by rules printed on the page.

**Works in:** Claude only for the full prompt: it builds an interactive page as a Claude artifact, so turn artifacts on. For ChatGPT or Microsoft 365 Copilot, use the chat version below. The quick version works in any AI. [Jump to the chat version](#chat-version-for-chatgpt-and-microsoft-365-copilot).

## 1. Fill in

Edit these lines in the prompt's INPUTS block. Lines marked (optional) can be left blank; Claude works them out from Draup.

| Input | What to enter |
|---|---|
| `SELLER (your company)` | Your company name or website |
| `OFFERING` | The offering in your own words, e.g. "Quality engineering and testing" or "observability platform" |
| `CUSTOMERS (optional)` | Your current customers for this offering, one per line, up to 60. Blank = Draup's evidence is used. |
| `REGION (optional)` | Countries or a named region for the lookalikes only. Blank = the ICP's own home countries. |
| `RIVALS (optional, product sellers)` | Competing product names. Blank = found from Draup. |
| `SELLER TYPE (optional)` | Services / Product. Blank = decided from Draup. |
| `LOOKALIKES (optional)` | How many lookalikes to profile, 20 to 40. Blank = 40. |
| `RUN DATE (optional)` | Blank = today's date |

## 2. Copy the prompt (Claude)

Copy it with the button in the box's top-right corner, fill in the INPUTS block, and paste into a new Claude chat with artifacts on and Draup for Sales connected.

```text
You are a marketing strategist building an ideal customer profile (ICP) and a lookalike list for the SELLER's OFFERING: which companies buy it today, where they over-index against the whole market for it, what the strongest clients have in common, and which companies match that profile but are not clients yet. Build it from Draup data (through the Draup for Sales MCP connector) and the inputs below only: no web search, no outside knowledge about the seller, its clients or its rivals. Work through every phase, collect the results into ONE JSON data block, check it, then render ONE self-contained HTML page (an artifact where your environment supports one) that follows the page spec and design system exactly. Nothing is sent to anyone.

=== INPUTS ===
SELLER (your company): [Your company name or website]
OFFERING: [The offering in your own words, e.g. "Quality engineering and testing" or "observability platform"]
CUSTOMERS (optional): [Your current customers for this offering, one per line, up to 60. Blank = Draup's evidence is used.]
REGION (optional): [Countries or a named region for the lookalikes only. Blank = the ICP's own home countries.]
RIVALS (optional, product sellers): [Competing product names. Blank = found from Draup.]
SELLER TYPE (optional): [Services / Product. Blank = decided from Draup.]
LOOKALIKES (optional): [How many lookalikes to profile, 20 to 40. Blank = 40.]
RUN DATE (optional): [today's date]

RUN DATE AND TOOL NAMES: if RUN DATE is blank or still shows the placeholder, use today's date. This prompt names Draup for Sales connector tools as they are listed at the time of writing. Connector versions can name a tool a little differently (with or without a _v3 ending, or with the words in another order, e.g. deals_get_landing_data and get_deals_landing_data). If a named tool is not in your connector, use the tool whose name and description return the same data, and add one line to the page's method notes (or its gaps list, if the page has no method notes) saying which tool you used instead. If no tool returns that data, say so on the page and carry on. Some Draup tools always read up to today whatever dates you pass (hiring timelines, tech stack trends): if RUN DATE is in the past, say so on the page.

=== DEFINITIONS (use these everywhere) ===
- Fact: one statement that equals what a Draup record says, with its tool, record and as-of date. Every fact sits on a ledger row. Status: draup (Draup says it), inferred_link (your reading, or a number you computed from Draup facts: a share, a lift, a percentile, a tier count, a difference), or seller_input (from the CUSTOMERS list). Ledger ids: f1, f2, ...
- Fact marker: in any prose field of the data block, write {{f3|the words that state fact f3}} to highlight words backed by ledger row f3, [[fill_in_token]] (lowercase, spaces allowed) for something the seller must supply, and **bold** for emphasis. Every marker id must exist on the ledger.
- Seller type: Services = 1,000 or more Draup deal records naming the seller, or deal records at least five times the accounts using its top product; Product = its top product on 1,000 or more accounts and fewer than 1,000 deal records; otherwise the larger side, said so. A SELLER TYPE input overrides.
- Offering in Draup terms. Services: one to three Draup outsourcing workloads whose names match OFFERING, chosen from the seller's own workloads (exact names, with the seller's record count for each). Product: the seller's own products that make up OFFERING (exact names from get_account_key_solution_offerings_v3, skipping "(Generic Product)" rows), the core product being the one on the most accounts, and the developer name Draup gives the core product (created_by). Show the mapping on the Method tab next to the seller's words. When nothing matches, take the closest and say so in a gap.
- Rivals (product only): four to seven competing products in the same Draup category, exact names, each with a non-zero universe count. Renamed products of one developer (e.g. "AppDynamics" and "Splunk AppDynamics") count as one rival wherever rivals are counted.
- Client evidence. Services: a client is a company with deal records naming the seller in the offering's workloads; its offering records are those records (a deal tagged with two offering workloads counts once per workload, so call them workload records when you add across workloads), its all records every deal record naming the seller. Product: a client is a company whose Draup tech stack shows one of the offering's products (an install). Neither is revenue, contract value, licences or a live engagement; call them clients, deal records and installs only. With CUSTOMERS given, the clients are the names that resolve to Draup companies (status seller_input), and Draup evidence is shown beside them as context.
- Clients read (the denominator for every client share). Services: clients with 3 or more offering records, up to the 40 with the most (profiled clients), after set-asides; clients with 1 or 2 records are counted and listed, not profiled, and the page says so. When fewer than 15 clients (after set-asides) have 3 or more offering records, read clients with 1 or more records instead, up to the 40 with the most (ties broken by all records), and add a clients gap saying the evidence is thin. Product: all installs of the offering products (the products in the mapping, not every product of the seller's developer; name any own product left out, such as a free or open-source tool, and why), unless 60% or more of installs sit under $1bn revenue or have no revenue in Draup, in which case read installs at companies with revenue of $1bn or more and show the all-installs band table as the reason (small firms that show a product in their stack are often staffing or services firms posting the skill). CUSTOMERS: the resolved names.
- Set aside (shown, never counted): private equity, investment and holding companies (their deal records usually belong to portfolio companies), staffing intermediaries whose records look like onward contracting (flag, keep if unsure), and rows whose revenue plainly is not the company's own (trading volume, policyholder returns). A government body stays in. Services sellers: IT services, consulting, outsourcing and managed cloud or hosting providers are set aside as lookalikes (they are rivals or partners, not buyers).
- Baseline (the market for the offering). Services: companies Draup records as outsourcing the offering's workloads to anyone. Product: companies running one of the seller's offering products or a rival product, at the same revenue scope as the clients read. Penetration = installs read / baseline. When penetration is over 40% (a market leader), lift against that baseline cannot rise far above 1, so compare clients with the non-client market instead: companies running a rival and none of the offering products (the rival filter plus tech_stacks {"not":[<offering products>]}; if Draup returns 0 or ignores it, tech_stack_developer_companies {"not":["<seller developer>"]}, and say which). Client shares stay over installs read. Print the rule and the penetration on Method.
- Revenue bands (USD millions): B1 under 1,000 or no revenue in Draup; B2 1,000 to 5,000; B3 5,000 to 20,000; B4 20,000 to 50,000; B5 50,000 and over. Count calls: B2 {"min":1000,"max":4999}, B3 {"min":5000,"max":19999}, B4 {"min":20000,"max":49999}, B5 {"min":50000}; B1 = total minus B2 to B5 (say so).
- Lift = client share of a segment divided by baseline share of the same segment. Above 1, the seller holds clients there more often than the market buys there. It is not a win rate. Test every threshold on the unrounded number.
- Countries: Draup country names, e.g. "United States of America" (never "United States"), "United Kingdom", "United Arab Emirates". Named regions, unless the seller lists countries: North America = United States of America, Canada; Europe = Germany, France, United Kingdom, Italy, Spain, Netherlands, Sweden, Switzerland, Belgium, Poland; DACH = Germany, Austria, Switzerland; Nordics = Sweden, Denmark, Norway, Finland; UK and Ireland = United Kingdom, Ireland; APAC = Japan, Australia, Singapore, India, South Korea, China; Middle East = United Arab Emirates, Saudi Arabia, Qatar, Israel.
- ICP rule (ours, printed on the page): Industries = Draup primary verticals with client share of at least 8% and lift of at least 1.2, up to 4, highest lift first (when fewer than 2 qualify, add the next by lift among those with share of at least 4% and lift above 1, and say so; never add a vertical with lift of 1 or less). Size = the contiguous revenue bands with lift of at least 1 that hold the most clients, extended until they hold 60% of clients (when they fall short, keep the bands and say how far short; never add B1, which would drop the size filter). Home countries = countries in order of clients until 70% of clients are covered, up to 6 (mark any with lift under 1). Lifts are compared on unrounded numbers; show two decimals for any lift between 0.95 and 2. Tech markers = products with client share of at least 20% (services) or 30% (product) and lift of at least 1.5 (services) or 1.3 (product), up to 5. When none qualifies, the ICP has no tech dimension: say so, score tech 0 for every lookalike, state that the best possible score is 80, and leave the markers column out. Also buys (services) = the seller's other workloads most common among the strongest clients. Coverage = share of clients read that match industry, size and country together.
- Tier rule (ours, printed). Services: among profiled clients, deep = offering records at or above the 67th percentile of profiled clients and above the lowest count among them (when most clients share the lowest count, deep is any count above it); broad = 4 or more distinct workloads with the seller (where read) or, for clients whose workloads were not read, 5 or more non-offering records. Tier 1 = deep and broad; Tier 2 = one of the two; Tier 3 = neither. Product: from the installs whose stacks you read one by one: deep = runs the core product and at least one other offering product; high = a High or Medium usage index on an offering product (a row with no usage index, often shown as no longer detected, does not count). Tier 1 = both; Tier 2 = one; Tier 3 = neither. Say how many accounts the tiers rest on.
- Fit score (ours, printed, 100 points, ranks the list, not a probability): industry 30 (ICP industries in the top half by lift, rounded up, 30, the rest 20; a company filed in an ICP industry whose Draup description plainly shows another main business, e.g. a distributor filed under Retail, 10 and flagged; a description of a subsidiary or a foundation is not a reason to flag); size 20 (B5 20, B4 17, B3 14, B2 10, scaled to the ICP bands; outside the bands 0); home country 15 (ICP countries with lift of at least 1: 15; ICP countries with lift under 1: 8; say so when every row shares the same points); tech markers 20 (half the points to a marker that is plainly a tool of the offering itself, e.g. a test tool for testing services, when there is exactly one; the rest split across the other markers in proportion to lift minus 1; with no such marker, or more than one, split all 20 that way; a marker shown at 90% or more of the lookalikes cannot separate them, so it scores nothing there and the page says so; a vertical platform such as a core banking or policy system counts only at a company in that vertical); buying signal 15 (services: Draup outsourcing size 5,000 or more 9, 2,000 or more 7, 500 or more 4, else 2, plus offering records with other providers 10 or more 6, 1 to 9 3, not read 0; product: distinct rival products 3 or more 15, two 12, one 9). A lookalike added by widening (Phase 6) scores 0 on the part it misses.
- Confidence (plays): High = the segment, the proof and the first accounts all rest on Draup facts on the page; Medium = one of the three rests on your reading; Low = a hypothesis to test.

=== DRAUP FILTER NOTES (follow them) ===
- Universe calls (get_universe_companies_v3, get_universe_companies_count_v3) take "view_name":"About Company", "pagination":{"limit":n,"offset":0} (counts: limit 10), entity filters as {"or":[...]} or {"not":[...]} under "response_data", and "filters":{"revenue":{"min":..,"max":..}} in USD millions. Useful keys: primary_verticals, hq_locations, companies, tech_stacks, tech_stack_developer_companies, outsourced_workloads, service_provider_partners. Sort lists with "sortBy":"it_spend","sortType":"DESC nulls last" inside pagination.
- The companies filter is a contains match ("Larkfield, Inc." also returns Larkfield Bank). Wrap every name in double quotes inside the string for an exact match: {"companies":{"or":["\"Larkfield Bank, Inc.\""]}}. Send at most 25 names per call and no sortBy with a names list (long lists with a sort time out); sort locally.
- tech_stacks {"and":[...]} returns 0: Draup cannot require two products at once in that key. To count companies with product A among the seller's users, pair tech_stacks {"or":["A"]} with tech_stack_developer_companies {"or":["<seller developer>"]} (unquoted). tech_stack_developer_companies {"not":["<seller developer>"]} excludes the seller's users.
- tech_stacks behaves like a family match and includes job-post evidence: very common products (Kubernetes, ServiceNow, Jenkins, Selenium, Microsoft Azure) show at most large companies and cannot discriminate. Skip a marker candidate whose baseline share is 60% or more (services) or 90% or more (product).
- Deals tools (get_deals_customer_v3, get_deals_workloads_v3, get_deals_service_provider_v3) take {"OR":[...]} lists under response_data and pagination {limit, offset} only. Their names are contains matches too ("Airways" pulls three airlines): join rows by id, never by name, and keep only the row whose name equals the one you asked for.
- Wrong names return {} or 0 with no error. When a call returns 0 or empty unexpectedly, try one fix (spelling, quotes, a smaller list), then record a gap. When parallel calls time out, run them one at a time.
- Company profiles are about 4 to 5KB each. Right after each list call, write one compact line per company (id, name, primary vertical, HQ country, revenue, IT spend, outsourcing size, top providers, company type) and work from those lines; never copy profiles forward.

=== THE STORY AND THE TABS ===
Masthead: who buys the offering from the seller and who else looks like them. 1 ICP on a page: the profile, coverage, the segment that fits and is not served, what the strongest accounts share, the top lookalikes, what to avoid. 2 Who buys today: share and lift by industry, size band and country; the client table with tiers; set-asides. 3 Strongest accounts: the tier rule, the tiers, how Tier 1 differs. 4 Tech & buying pattern: markers (services also: what clients buy alongside the offering; product also: rivals already in place). 5 Lookalikes: the pull, the fit score, the ranked list with markers and who holds the work today. 6 Plays. 7 Fact ledger. Then Method & gaps.

=== PHASE 0: RESOLVE ===
1. get_account_id {"type":"universe","search_key":"<seller>"}; confirm with get_account_details_v3 {"id":<id>} when the name differs beyond a legal suffix. Keep the id and the exact Draup name (the account_name get_account_id returns, e.g. "Northwind", not the typed "Northwind Digital Services"), and use that name in every deals call: a typed name returns {} with no error.
2. Seller type: get_deals_service_provider_v3 {"response_data":{"service_providers":{"OR":["<seller exact name>"]}},"pagination":{"limit":5,"offset":0}} (use only the row whose name equals the seller's) and get_account_key_solution_offerings_v3 {"id":<seller id>} (products with accounts_using). Record both numbers in meta.seller_type_reason with markers.
3. Services: get_deals_workloads_v3 {"response_data":{"service_providers":{"OR":["<seller>"]}},"pagination":{"limit":30,"offset":0}}: the seller's workloads with record counts. Map OFFERING to one to three of them; record the offering's share of all the seller's records. Also get_universe_companies_count_v3 with "service_provider_partners":{"or":["<seller>"]} (companies Draup links to the seller).
4. Product: the offering products from step 2; get_tech_stack_product_data {"id":<core product id>} for the developer (created_by) and category. Rivals: use RIVALS if given; otherwise read the stacks of two of the largest installs filtered to the core product's sub-category (get_account_tech_stack_products_v3 {"id":<id>,"response_data":{"tech_stack_sub_categories":{"or":["<sub-category>"]}},"pagination":{"limit":50,"offset":0}}), and one related sub-category the same way (for a data warehouse: a data lake or big data sub-category), and take products from other developers. Never read a full stack (200 rows is too large for the chat). Say on Method which sub-categories the rivals came from. Check each rival's universe count (tech_stacks {"or":["<rival>"]}); drop names that return 0. Then the developer names of the kept rivals (get_tech_stack_product_data on one product each, when its id is known, else as the stack row shows it).
5. CUSTOMERS given: resolve names with get_universe_companies_v3 and quoted names, 25 per call; list unresolved names in a gap.
Write the mapping, rivals, revenue scope and the rules into meta.resolution before Phase 1.

=== PHASE 1: THE CLIENTS ===
Services:
1. get_deals_customer_v3 {"response_data":{"service_providers":{"OR":["<seller>"]},"workloads":{"OR":[<offering workloads>]}},"pagination":{"limit":100,"offset":0}} (offset 100 when 100 came back): {key, count, id} = offering clients and offering records. Total clients and total offering records.
2. Profiled clients: those with 3 or more offering records, up to 40 by records. All records for them: get_deals_customer_v3 with the seller and "customers":{"OR":[<profiled names>]}, limit 100, no workload filter; join by id.
3. Firmographics: get_universe_companies_v3 with "companies":{"or":[<quoted profiled names>]}, 10 per call, limit 15 (larger calls of 20 or more names fail with a gateway error; each call returns about 50KB). Join by account_id (the deals id). Set aside investors, holding companies and the rest as DEFINITIONS says; record each with its offering records and reason.
Product:
1. Installs: get_universe_companies_count_v3 with "tech_stacks":{"or":[<offering products>]}: total; the same with revenue B2, B3, B4, B5 (B1 = total minus those). Decide the revenue scope (DEFINITIONS, clients read) and say why with the numbers.
2. get_universe_companies_v3 with the install filter and the scope, sorted by IT spend, limit 20, twice (offset 0 and 20; one call of 40 is too large for the chat): the 40 largest installs (compact lines). Then one pull of 20 sorted by IT spend ascending ("it_spend":"ASC nulls last") at the scope: mid-size installs, so the verticals are not only the giants'. Count both pulls by primary vertical and HQ country to find the segments to measure.
CUSTOMERS given: the resolved rows from Phase 0 step 5 are the clients; still pull the Draup evidence (services: offering records per client; product: whether each runs an offering product) as context.

=== PHASE 2: THE BASELINE AND LIFT ===
Baseline filter: services "outsourced_workloads":{"or":[<offering workloads>]}; product "tech_stacks":{"or":[<offering products + rivals>]} with the revenue scope.
1. Baseline total. Services: also the baseline with "service_provider_partners":{"or":["<seller>"]} (baseline companies linked to the seller).
2. Industries: one count per primary vertical that holds at least 3 clients (services and CUSTOMERS: counted locally; product: the verticals seen in the two pulls, most common first, each counted for installs with the install filter plus the vertical, adding verticals until the counted ones hold 70% of installs read or 10 are counted; say what share they hold). Up to 10 verticals.
3. Size: B2 to B5 baseline counts (product: installs too, already from Phase 1). B1 = total minus those.
4. Countries. Services and CUSTOMERS: one count per HQ country that holds at least 3 clients, up to 8. Product: the countries among the pulled installs plus United States of America, United Kingdom, Germany, France, Japan, India, Canada and Australia, in that order, up to 8 counted, each for installs and baseline; say what share of installs they hold.
5. Compute per segment: clients, client share, baseline, baseline share, lift. Product: also penetration (installs / baseline). Services shares are over profiled clients; say that clients with 1 or 2 records are not in them. Product: when the verticals measured cover less than 70% of installs read, say what share they cover.

=== PHASE 3: THE STRONGEST ACCOUNTS ===
Services:
1. For the 15 profiled clients with the most offering records (ties broken by all records): get_deals_workloads_v3 {"response_data":{"service_providers":{"OR":["<seller>"]},"customers":{"OR":["<client>"]}},"pagination":{"limit":15,"offset":0}}: workloads with counts. n_workloads (capped at 15: say so when a client returns 15), the top three other workloads.
2. Tiers by the rule, computed over profiled clients (the 67th percentile among them, not among all clients). Per tier: count, median revenue (where Draup has it), industry mix.
3. Cross-sell: across those 15 clients, each other workload with the number of clients that have it and their records.
Product:
1. get_account_tech_stack_products_v3 {"id":<id>,"response_data":{"tech_stack_developer_companies":{"or":["<seller developer>"]}},"pagination":{"limit":20,"offset":0}} for up to 15 installs: the 10 largest by IT spend and 5 between $1bn and $20bn revenue in the top industries. Keep the offering products with usage index and first and last evidence dates. Treat a first evidence date that predates the product as unreliable.
2. Deep adopters in the universe: count with "tech_stacks":{"or":[<offering products other than the core>]} at the scope.
3. Tiers by the rule over the accounts read one by one. Tier 1 can be empty; say so rather than loosen the rule.

=== PHASE 4: TECH AND BUYING PATTERN ===
Services markers:
1. Candidates: stacks of four Tier 1 or top clients, each read filtered to the two or three G2 sub-categories closest to the offering (get_account_tech_stack_products_v3 with "tech_stack_sub_categories":{"or":[...]}, limit 50, about 15 to 20KB). An unfiltered or developer-filtered read returns 40KB or more, sorted by sub-category, and cuts off part way. Keep products at 3 or more of the 4, preferring tools of the offering itself (for testing: test tools; for cloud and infrastructure: cloud platforms, automation and monitoring tools) and industry platforms (core banking, policy administration, airline reservation, CRM, ERP). Do not exclude the hyperscalers when the offering is cloud or infrastructure: the 60% rule below already drops products every company shows. Start from 10 to 12 candidates (the 60% rule often removes a third or more), exact names.
2. For each: clients_with = get_universe_companies_count_v3 with the quoted profiled names (25 per call; add the batches) and "tech_stacks":{"or":["<p>"]}; baseline_with = the baseline filter plus "tech_stacks":{"or":["<p>"]}. The client names already sit inside the baseline, so the two counts compare like with like; say so on Method. Compute shares and lift; mark candidates skipped by the 60% rule. Run counts a few at a time; eight in parallel time out.
Product markers:
1. Candidates: the Phase 3 reads show only the seller's products, so read three of the largest installs again filtered to two or three sub-categories that sit next to the offering (tech_stack_sub_categories, e.g. data integration and business intelligence for a data platform; limit 50 each). Keep products that show at 2 or more of the 3 and are not the seller's or a rival's, up to 10, exact names.
2. Marker baseline: tech_stack_developer_companies {"or":[<seller developer + rival developers>]} at the scope; check each developer alone first and drop one whose count is more than half of all companies at the scope (a giant such as IBM or Microsoft would swamp it), saying so. For each candidate: installs_with = "tech_stacks":{"or":["<p>"]} + developer {"or":["<seller developer>"]} + scope; baseline_with = "tech_stacks":{"or":["<p>"]} + developer {"or":[<marker baseline developers>]} + scope. Shares and lift; mark candidates skipped by the 90% rule. Say that the seller's own users sit inside this baseline, so lifts are conservative. Before testing, check the highest lift the baseline allows (marker baseline / seller users inside it): when it is under 1.3, use the non-client baseline (marker baseline developers plus developer {"not":["<seller developer>"]}) and say so; when even that cannot pass, record that no marker can qualify.
3. Rivals in place: for each rival, users at the scope ("tech_stacks":{"or":["<rival>"]}), and the same plus developer {"or":["<seller developer>"]} (also run the seller).

=== PHASE 5: THE ICP ===
1. Apply the ICP rule to the Phase 2 and 4 tables. Write each dimension with its items (share, lift, fact) and one line of reading.
2. Coverage: services and CUSTOMERS: count locally; product: a count of installs with the ICP verticals, bands and countries, divided by installs read.
3. The segment: count of companies in the ICP industries, bands and countries that buy the offering (services: the baseline filter; product: rival products). Not served: services adds "service_provider_partners":{"not":["<seller>"]} (this drops every company Draup links to the seller for any work, not only clients of the offering; always add a look gap with the count of baseline companies linked to the seller against the clients of the offering); product adds tech_stacks {"not":[<offering products>]} (or the developer "not" when Draup ignores it, as in DEFINITIONS, baseline). Also served = the difference (services) or the same with developer {"or":[...]} (product).

=== PHASE 6: THE LOOKALIKES ===
1. get_universe_companies_v3 with the not-served segment filters (REGION countries instead of the ICP countries when REGION is given), sorted by IT spend, in pages of 20 (one call of 45 profiles is about 165KB and is saved to a file; parse it from there if so). Pull LOOKALIKES plus 5. Drop any client and any set-aside type; list set-asides with the reason. Keep LOOKALIKES rows. When the not-served segment holds fewer than LOOKALIKES companies, widen in this order, one step at a time, until it holds enough: drop the country filter; add B2 to the bands; add the next industry with lift above 1. Say on the Lookalikes tab which steps were taken; widened rows score 0 on the part they miss. If the segment is still smaller, show what there is.
2. Markers: for each ICP marker (up to 4), repeat the step 1 pull with the marker added ("tech_stacks":{"or":["<marker>"]}), same sort, same pages, and keep the ids that are lookalikes: which lookalikes show it. (A quoted-names call per marker returns 55 to 90KB per 25 names.) Product: which rivals each lookalike runs: one get_account_tech_stack_products_v3 per lookalike filtered to the core product's sub-category (limit 20) for up to 20 lookalikes; the quoted-names universe call per rival for the rest.
3. Services: who holds the offering's work there: get_deals_service_provider_v3 {"response_data":{"customers":{"OR":[<the 30 lookalikes with the highest IT spend>]},"workloads":{"OR":[<offering workloads>]}},"pagination":{"limit":15,"offset":0}}, and get_deals_customer_v3 with the same filters, limit 60: offering records per lookalike (join by id; contains matches pull look-alike names).
4. Score each lookalike by the fit score, with the parts. Rank by score, then IT spend. Each row: markers found, who holds the work (services: the top providers from the profile other than the seller, up to 4; product: rival products found), and one line of why when a flag applies.

=== PHASE 7: PLAYS, READS AND TAKEAWAYS ===
1. plays.items: three to five, each {rank, title (under 60 characters), motion (Displace, Land, Expand, or Hand to target account finder), conf, segment (one line with markers), message (one or two sentences), proof (two or three lines with markers, plus [[fill-ins]] for what only the seller can show, e.g. [[banking testing case study]]), accounts (two to four {name, why}: lookalikes with their fit and the evidence, or clients for Expand), next (one line)}. Usually: displace incumbents at the top lookalikes; land the highest-lift segment (when that segment has no not-served company, land Tier 3 installs or one-record clients there instead and say so); expand Tier 2 clients into what Tier 1 buys; hand the rest of the segment to the target account finder. plays.rule = the confidence rule; plays.avoid = three or four lines (always "do not cite deal records or installs as contract value or licences" and "do not use layoffs, breaches or legal news as hooks").
2. icp: headline (one sentence: the best-fit client, marked as our reading), dims, coverage, coverage_line, segment {line, sub}, strongest (three or four lines with markers), avoid (three or four lines: investors, mis-filed companies, under-indexing industries, markers read as proof).
3. Each tab: question, scope, read (two or three lines, our reading, with markers), used_text (the tools it rests on), and blocks (DATA BLOCK). Clients: dims for industry, band and country (product adds the all-installs band table when the scope was cut), the client table (services: offering records, all records, tier; product: offering products found and core usage index where read, tier where read). Strong: bars of cross-sell (services) or of offering products across the accounts read (product), and a Tier 1 table. Tech: pairbars of markers (clients vs baseline), plus a stats block (services) or a rivals table (product). Look: bars of who holds the work (services) or rival counts (product), and a set-aside table.
4. meta.thesis: two sentences with markers: who the best-fit client is (our reading) and how many companies fit and are not served, and where they buy today. meta.kpis: six [label, value, note]: clients read; Tier 1; top industry lift; clients inside the ICP; fit, not served; lookalikes scored. takeaways: one or two lines per tab (icp, clients, strong, tech, look, plays), with markers.

=== PHASE 8: LEDGER AND CHECK ===
Write every fact the page uses as a ledger row: id, statement, value, tool, record (the filter, e.g. "outsourced_workloads or [Software Testing, Quality Assurance] + primary_verticals Insurance"), asof (RUN DATE), status, note (e.g. "computed", "tier by our rule"). If you can run code, compute shares, lifts, percentiles, tiers, scores and the checks from the raw outputs with a script, not by hand.
Claim check: every {{id| marker resolves to a ledger row; every sentence in thesis, reach_line, reads, strongest, coverage_line, segment, play segment and proof, and takeaways that holds a digit or a percentage has it inside a marker (strip markers and look for leftover digits). Digits inside a name are exempt (S/4HANA, z/OS, Northwind 360), and so are band names ($1bn+, $5bn to $20bn), tier names (Tier 1) and rule text. Lookalike check: no lookalike is a client, a set-aside or a duplicate. Fix before rendering.

=== DATA RULES AND GAPS ===
- Every number equals what Draup returned, with its unit. Universe revenue and IT spend are USD millions.
- Never fill a gap with a guess: null or [] plus a line in meta.gaps {tab, text} tagged with the tab it affects (icp, clients, strong, tech, look, plays, ledger, method). Always include gaps for: what client evidence is and is not; clients left out of the shares (services: 1 or 2 records; product: the revenue scope); contains matching and how rows were joined; related entities counted separately as Draup lists them; how many accounts the tiers rest on; markers being weak (size, job-post evidence, family matching), with the skipped candidates; the lookalike pull being the top of the segment by IT spend (so it leans to the largest companies); providers on a profile being Draup's top providers for all work, not the offering alone; and IT spend being a Draup model.
- Markers render in prose fields: thesis, reach_line, read, line, sub, note, strongest, coverage_line, segment, proof, why, takeaways, table cells and stat notes. Never put a marker in titles, labels, KPI tiles, rule text, resolution lines, gaps or calls.
- No people. Never use he, she, him, her or his. No em or en dashes. No flattery or marketing adjectives. Plain, specific, numbers first.
- Context, not calls, is usually the limit: profiles are 4 to 5KB each and stack reads 15 to 45KB. Keep compact lines and drop raw output once written.
- Call budget: about 70 to 110. Near the budget, skip in this order: product stack reads beyond 10, marker candidates beyond 6, rival checks beyond 3, the services offering-records read at lookalikes beyond the top 20. Name what you skipped in a method gap.
- Product: set-asides cannot be taken out of universe counts, so every product share still includes them. Always add a clients gap saying so, naming them.
- Record every Draup call in meta.calls as {n, tool, params (short), result (short)}.

=== DATA BLOCK ===
One JSON object.
{
 "meta": {"sample": null, "seller", "seller_id", "seller_type": "services|product", "seller_type_given": bool, "seller_type_reason", "offering": {"name" (cleaned), "short" (one to three lower-case words that read well in "Who buys [short] from [seller]", e.g. "testing", "observability", "cloud data warehousing"; also used in the title), "given" (as typed), "draup": [workloads or products]}, "built": "RUN DATE", "reach_line" (one line under the title: clients read and the baseline, with markers), "thesis", "kpis": [["label","value","note"]] (six), "firms": [{"key","name","short"}] (seller as "cf" first, then the providers or rivals shown), "score_parts": [["ind","Industry",30],["size","Size",20],["reg","Home country",15],["tech","Tech markers",20],["sig","Buying signal",15]], "customers_line" (the CUSTOMERS input, or "Not given. Draup deal records are used instead." / "... installs ..."), "clients_line", "baseline_line", "icp_rule", "lookalike_line", "region" (optional, the REGION input), "resolution": [lines], "calls": [{"n","tool","params","result"}], "gaps": [{"tab","text"}]},
 "icp": {"question", "headline", "dims": [{"label", "rule", "items": [{"name", "share" (0 to 1), "of" (e.g. "profiled clients"), "lift", "vs" (e.g. "companies outsourcing testing"), "fact", "note"}], "line", "empty"}], "coverage" (0 to 1), "coverage_line", "segment": {"line", "sub"}, "strongest": [], "avoid": []},
 "clients": {"question", "scope", "dims": [{"title", "sub", "labels": {"a","b"}, "rows": [["segment", clients, client_share, baseline, baseline_share, lift, "fact id"]], "span"}], "headers": [7 column names], "rows": [{"name","vertical","vshort","country","country_short","revenue","c1","c2","tier","flag"}] (c1 and c2 are the two evidence columns: services offering and all records; product products found and core usage index), "table_title", "table_sub", "set_aside": [{"name","n" (services: deal records; product: leave null),"why"}], "set_aside_head" (optional column name, default "Records" for services, "Installs" for product), "blocks": [], "read": [], "used_text"},
 "strong": {"question", "scope", "rule", "tiers": [{"tier","n","fact","line","names":[]}], "blocks": [], "read": [], "used_text"},
 "tech": {"question", "scope", "blocks": [], "read": [], "used_text"},
 "look": {"question", "scope", "rule" (the fit score in words), "table_title", "table_sub", "marker_head", "held_head", "rows": [{"rank","name","short" (20 characters or fewer, for the canvas label),"id","vertical","vshort","country","country_short","revenue","it_spend","score","parts":{"ind","size","reg","tech","sig"},"markers":[],"held":[],"why"}], "blocks": [], "read": [], "used_text"},
 "plays": {"question", "rule", "items": [{"rank","title","motion","conf","segment","message","proof":[],"accounts":[{"name","why"}],"next"}], "avoid": []},
 "takeaways": {"icp":[],"clients":[],"strong":[],"tech":[],"look":[],"plays":[]},
 "facts": [{"id","statement","value","tool","record","asof","status":"draup|inferred_link|seller_input","note"}],
 "sources": ["one line: the Draup connector and call count, and that no web pages were opened and nothing was sent"]
}
vshort and country_short are short display names ("Banking & financial", "US"). Every block has "type", "title", optional "sub", optional "note", optional "span" (1 = half width), optional "legend" (true adds the colour key for the firms in meta.firms) and optional "empty". Leave out meta.verticals and block.vertical: they belong to the market scan. KPI tiles and stat tiles that state a number carry a fact marker in their note. Types:
- stats: "items" [["value","label","note"]] (three or four tiles).
- bars: "unit", optional "max", "rows" [{"name","v","lab" (optional),"sub" (optional),"firm" (key, optional)}].
- pairbars: "a_label", "b_label", "rows" [{"name","a","b" (0 to 100),"a_lab","b_lab","delta" (the lift, e.g. "2.3x")}].
- table: "headers" [], "rows" [[cells]], "num" [indexes of right-aligned columns].
- chips: "items" [["text","tone"]] (tone acc|good|heat|part|line).
- prose: "text".

=== RENDERING ===
If the chat includes the Draup ICP renderer file (icp-lookalike-renderer.html): replace __TITLE__ with "[Seller] [offering short] ICP" (HTML-escaped: & becomes &amp;) and __DATA__ with the JSON (escape every "</" as "<\/"), and publish that file unchanged otherwise. The renderer draws every tab from the data (the target graphic, the ICP card, the lift tables, the tiers, the lookalike table with score parts), turns the markers into highlights and checks them on the ledger tab. Then skip the page spec below.
Otherwise write the page yourself: put the JSON in <script id="data" type="application/json"> and draw every panel from it with plain JavaScript (no external chart or UI libraries), so the words and numbers on the page are exactly those in the data. Turn {{id|words}} into <mark> elements with a tooltip (statement, value, tool, record, as of) that jump to the ledger row on double-click, [[x]] into a grey mono chip "[x]", and **x** into bold.

=== PAGE SPEC ===
Title "[Seller] [offering short] ICP". Max content width 1200px; works from 360px; light and dark mode.
A. MASTHEAD (dark band): slug line in mono caps "ICP and lookalike builder · Prepared for [Seller] · [date]" with chips for seller type and "Prep only · nothing sent"; "Who buys [offering short] from [Seller], and who else looks like them" very large; the reach line; the thesis in italic serif with its markers underlined; six KPI tiles; beside the title a target graphic: three rings (Tier 1 innermost, then Tier 2, Tier 3) with one dot per tiered client, and outside the rings one dot per lookalike, placed nearer the centre the higher its fit score; the top three lookalikes labelled.
B. STORY RAIL: one step per tab; scrolls sideways on phones.
C. TAB BAR: sticky, real tabs (role="tablist", one panel visible at a time, arrow keys move between tabs, each deep-linkable by #id). Each panel opens with "Step N", the question headline, one line of scope and the tab's takeaways; blocks sit in a two-column grid (span 1 = half width, one column under 900px); "Our reading" lines follow; gaps show in a "Draup data gaps on this tab" callout; it ends with a mono line "Draup data used: [used_text]".
D. TAB CONTENT
1 ICP on a page: the headline; the ICP card with one row per dimension (label, rule in small mono, items as chips with share and lift, the line); a coverage meter with coverage_line; the segment line large with its sub; what the strongest share; the top eight lookalikes (rank, name, fit, markers); Do not; a Copy ICP button that copies a plain-text version (headline, dimensions with shares and lifts, the segment, the top eight lookalikes, Do not).
2 Who buys today: per dimension a paired bar chart (client share against baseline share per segment, lift at the end, lifts of 1.2 or more in the accent); the client table (sortable, tier pill, flag shown under the name); set-asides.
3 Strongest accounts: the rule; three tier cards (count, line, names); the blocks.
4 Tech & buying pattern: the blocks in order.
5 Lookalikes: the rule; the score parts legend; the ranked table (rank, name with industry and HQ, revenue, a stacked bar of the five score parts with the total, markers, who holds the work, why under the name); the blocks.
6 Plays: the rule; one card per play (rank, title, motion tag, confidence pill; segment; message; proof; first accounts with their reasons; next step); Do not under them.
7 Fact ledger: tiles (facts by status, highlights on the page, distinct facts used, Pass or Fail claim check, fill-ins listed); a status filter; the table, each row an anchor the highlights jump to.
ref Method & gaps: seller with id; seller type and the decision; offering mapping; customers line; clients line; baseline line; ICP rule; tier rule; fit score; lookalike line; resolution lines; gaps by tab; every call; sources.
Charts: inline SVG or CSS only; a legend whenever colours carry meaning; tooltips on every bar and dot; aria-labels; tabular numbers.

=== DESIGN SYSTEM (use exactly) ===
Fonts: Archivo (display and body), IBM Plex Mono (eyebrows, chips, labels, dates, sources), Newsreader italic (thesis), with system fallbacks.
Light tokens: --bg #ecf0f3; --surface #fbfcfd; --surface-2 #e1e7ec; --ink #10171e; --ink-2 #364552; --muted #5b6a77; --rule #cfd8df; --grid #dde4ea; --accent #1f5f9e; --accent-ink #164a7d; --accent-soft #dbe7f2; --good #2f7d4f; --good-soft #dcefe3; --heat #a4560f; --heat-soft #f4e4cf; --part #22766c (the seller) with --part-soft #d5ebe7; --band #10233a; --band-ink #e8f0f7; --band-muted #9fb3c6; --band-line #2c4663; --mark #f6dfa6 and --mark-line #c98a12 (fact highlight); --risk #c23b3b.
Dark tokens (prefers-color-scheme: dark unless data-theme="light", and [data-theme="dark"]): --bg #0d1217; --surface #141b22; --surface-2 #1b242d; --ink #e5ecf2; --ink-2 #b6c3cf; --muted #8d9cab; --rule #29353f; --grid #212b35; --accent #5d9ad6; --accent-ink #8ab9e6; --accent-soft #17293a; --good #6cc08f; --good-soft #16301f; --heat #e39b4c; --heat-soft #3a2a18; --part #5cc0b2 with --part-soft #14302c; --band #0a1621; --band-ink #e5ecf2; --band-muted #8ea3b6; --band-line #1f3349; --mark rgba(240,179,80,.22); --mark-line #e0a84a; --risk #ec6f6f.
Tier pills: Tier 1 solid --part with --surface text; Tier 2 --accent-ink on --accent-soft; Tier 3 --ink-2 on --surface-2 with a 1px dashed --muted border. Confidence pills: High solid --good; Medium --accent-ink on --accent-soft; Low as Tier 3. Score parts: industry --accent, size --part, home country --muted, tech markers --heat, buying signal --good.
Fact highlight: background linear-gradient(transparent 58%, var(--mark) 58%), 1.5px bottom border in --mark-line, cursor help.
Type: title clamp(2.4rem, 6.6vw, 4.4rem), weight 800, font-stretch 72%. Tab headlines 1.75rem, weight 750. Eyebrows and chips: mono, 0.58 to 0.72rem, uppercase, letter-spacing 0.05 to 0.09em. Body 0.95rem, line-height 1.55, prose max 70 characters wide. Chips 3px radius; pills 10px; cards 6px radius with 1px rules; tables with mono uppercase headers on --surface-2 and horizontal scroll on small screens; respect prefers-reduced-motion.

=== FINAL CHECK BEFORE YOU PUBLISH ===
- Seller, offering mapping, rivals (product) and revenue scope resolved and shown on Method, with the names that returned data.
- Clients read, set-asides and the baseline follow DEFINITIONS; every share uses the clients read as its denominator, and the page says who is left out.
- Lifts compare like with like; the ICP, tiers and fit score follow the printed rules, computed on unrounded numbers.
- Rows from contains-matched calls were joined by id; no lookalike is a client, a set-aside or a duplicate.
- Counts are called clients, deal records, installs or companies, never revenue, contract value, licences or market share; markers are called weak signals.
- Every play follows the confidence rule and is marked as our reading; fill-ins mark what only the seller can show.
- No people, no sensitive signal used as a hook.
- Every {{id| marker resolves; every number-stating sentence carries one; the claim check passes.
- No em or en dashes, no he, she, him, her or his, nothing invented.
```

## Chat version for ChatGPT and Microsoft 365 Copilot

A structured answer in the chat instead of an interactive page. Replace the `[bracketed]` parts in its INPUTS block.

```text
Act as my go-to-market strategist refining an ideal customer profile. Use Draup for Sales for every fact. No outside knowledge unless I ask, labelled.

INPUTS (edit these)
- Best customers: [5–10 websites, e.g. contosomutual.com, contosoinsurance.com, humongousgroup.com, woodgroveinsurance.com, contosore.com]
- What I sell: [one line, e.g. claims-automation software; skip if saved in setup]
- My competitors (optional): [rival products or firms; skip if saved in setup]
- Territory (optional): [HQ country or region for look-alikes, e.g. United States of America; default: my territory from setup]

STEPS
1. Map What I sell to its 1–3 main workloads and say which. Look up all customers by website (exact) in one company list. If Best customers is not specified, take my 10 clients for What I sell with the most Draup deal records (services) or installs (product), list them and say so. If a row shows a parent, fund, venture arm or unit, look up the parent and ask me which to use. If a website returns nothing, look it up by name once and show the match and its score.
2. For each: primary industry, sub-industries, HQ country, workforce, revenue, growth, service providers, hiring %, and whether it's active in my workloads.
3. Find shared traits: an industry or sub-industry held by 80%+ (editable), HQ countries, workforce and revenue range (rounded), providers at 60%+, workload activity.
4. Write the look-alike definition, including "active in my workloads" if 80%+ share it. Count matches in [Territory] if given (names only, up to 100) minus the customers.
5. Test up to 2 loosenings one at a time (drop the provider, widen the size band, add a neighbouring sub-industry), counted the same way. If I named competitors, test once adding "runs a rival product" (presence only; usage not checked, say so).
6. Recommend the tightest definition returning 15–100 new companies (editable). Pull its top 10 by revenue in one detail page.
7. For the first look-alike, pull its top 3 executives in the function closest to What I sell and its most important 90-day news item.

OUTPUT
- Bottom line: 2 sentences — the recommended ICP and what it means for [What I sell].
- Recommended next step: who owns the ICP update and by when; then the first account to open, with a named person (name and title from step 7) and one dated fact. If none is found, say so.
- "Definitions tested": Version | Conditions | New companies | What it adds or loses.
- "Recommended ICP": the conditions in plain words for a planning doc, plus 2 traits to qualify by hand.
- Detail: shared traits (n of N; Strong 80%+, Moderate 60–79%); customer data check; first 10 look-alikes with why each matches.
- Gaps: what Draup didn't have, to ask in discovery.
- Slide version (only if asked): 5 dated bullets plus 1 table.

RULES
- Never count the customers, their subsidiaries or sister companies as look-alikes.
- Name well-known companies missing for lack of a workforce figure (e.g. large mutuals) and offer to add them.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Date every fact. If Draup has no data, write "Not in Draup"; never fill gaps from memory. If a name returns nothing, retry once with Draup's spelling and say which worked.
- Every count and total applies all my conditions.
- Size limits drop companies with no workforce figure (often private firms or mutuals); say so.
- People: full profile titles that fit the function; flag subsidiary or branch staff and mark C-level profiles that don't fit the parent (tenure, past employers) "verify", out of copy. No economic buyer? Check the next page of 10 for Chief, EVP, CIO or "Head of". Data lags about 3 months; professional information only. End any list of people with one line: profiles found in the function, pages read, and how many were dropped and why.
- News: the company must be the actor; drop stock chatter, politics, charity, awards, passing mentions, look-alikes, sister companies and re-dated stories; keep anything bearing on What I sell. Conflicting sources: say so; single-source figures are unverified.
- Never return a blank table: say what came back empty and use the fallback.
- Parent companies only; merge subsidiaries and alternate names of one company.
- Phone-first: bottom line and next step first; up front at most 2 tables (5 columns, 10 rows), the rest under "Detail"; about 450 words including tables, then offer more.
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Bottom line and next step first: find what my strongest clients for [What I sell] share in Draup (industry, HQ country, size band, the products they run, activity in my workloads), write it up as a look-alike definition, count the new companies it returns, then list the best 20 I don't serve yet with why each matches, and name who to call at the first one.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer (page or chat version).

```text
Run a full ICP list with the recommended definition, 10 rows at a time.
```

```text
Tier the first 10 look-alikes by fit and timing for what I sell.
```

```text
Repeat with my 5 most recent losses to see which traits they lack.
```

```text
Write the ICP as a one-paragraph brief for SDRs.
```

## Tips for better results

- Paste your real customers for the offering into CUSTOMERS (up to 60): the ICP is then drawn from them rather than from Draup's evidence alone.
- Feed it customers that renewed or expanded, not just the biggest logos; the traits are sharper.
- Some websites resolve to a venture arm or regional unit; the customer check catches it, so read that table first.
- If the tight version only finds a handful of new companies, the market for that profile is small — that's a finding, not a failure.

## Related prompts

- [Target account finder (opportunity-led)](../../prompts/06-prospecting-and-lists/target-account-finder.md): A ranked shortlist with a fit score, momentum and the reason each account made the cut, plus the funnel from universe to shortlist.
- [Size your ideal-customer list](../../prompts/06-prospecting-and-lists/icp-list.md): The true count of companies matching every filter, distributors set aside, and the 5 accounts to start with, each with who to call and a dated why-now.
- [Sell into your customer's competitors](../../prompts/06-prospecting-and-lists/competitor-set.md): Your customer's real competitors, ranked, with what happened at each in the last 90 days, a reference angle and a named person to call first.
- [Tier my accounts by fit and timing](../../prompts/11-account-planning/propensity-tiering.md): Up to 25 accounts scored 0–100 on fit to what you sell (hiring in your workloads, installed competitors) and timing (news, hiring, growth), tiered A, B or C with a spread you can act on, and the driver behind each score.
- [Benchmark an account against its peers](../../prompts/06-prospecting-and-lists/peer-benchmark.md): How an account compares with its closest peers on growth, hiring in what you sell, your competitors in the stack and recent news, with discovery questions and who to call.
- [Which region gets the next rep](../../prompts/15-sales-leadership-and-revops/territory-potential.md): A ranked comparison of 2–5 countries for one industry, or 2–4 industries in one country: how many sizeable accounts each holds, how many are active in the work you sell, where your rivals are really in use, and the revenue at stake, with where to add the next rep and the first account to open.

<details>
<summary>Under the hood: Draup tools this prompt typically uses</summary>

`get_account_details_v3`, `get_account_id`, `get_account_key_solution_offerings_v3`, `get_account_tech_stack_products_v3`, `get_deals_customer_v3`, `get_deals_landing_data`, `get_deals_service_provider_v3`, `get_deals_workloads_v3`, `get_tech_stack_product_data`, `get_universe_companies_count_v3`, `get_universe_companies_v3`

Status: **tested live**. Prompt id: `prospect-icp-lookalike`.

</details>

---

[Back to Prospecting and target lists](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-team-and-stage) · [Playbooks](../../playbooks/README.md) · [Glossary](../../guides/glossary.md)
