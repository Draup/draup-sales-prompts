[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-team-and-stage) · [Playbooks](../../playbooks/README.md) · [Glossary](../../guides/glossary.md)

# Competitor battlecard

> **Side by side on deals, workloads, verticals, delivery locations, hiring and recent wins, then their strengths, weak spots, landmines and win themes.**

| Use it when | Team and stage | Format | Seller type | Time | Draup data |
|---|---|---|---|---|---|
| How do we stack up against a named rival, and how do we beat them? Arms sellers and marketers with proof-based win themes against a named rival, for positioning and live deals. | Sales › Qualify & compete, Marketing › Competitive positioning | Interactive page + chat version | Everyone | 70–140 Draup calls | Company profile & financials, Signals & news, Hiring, talent & locations |

**What it produces:** an interactive battlecard that puts your company next to one to three named rivals and answers one question: "How do we stack up against these rivals, and how do we beat them?" The masthead shows the seller and the rivals, a two-sentence thesis and six headline numbers over a small field graphic. Tabs then walk through a one-screen card (bottom line, how to win, a stance per rival, why we win, where they beat us, landmines, objections, next steps and what not to say), a tale of the tape, where each firm wins segment by segment, head to head on shared customers, the live deal account (optional), what is moving, what to say, and a fact ledger. A Method & gaps tab sits at the end. Every number about the seller or a rival traces to a Draup record and is highlighted on the page. Nothing is sent to anyone.

**Where it sits:** Sales, Qualify & compete, after the [**Incumbent and competitor map**](../../prompts/09-competitive-intelligence/incumbent-competitor-map.md) (who is already at one account) and before the [**Deal win plan**](../../prompts/08-deal-strategy/win-plan.md). Marketing uses the same card for Competitive positioning: leave the live deal account blank and the card works across a whole industry.

**Built for your kind of seller:** Claude works out whether you sell services (for example an IT services firm) or products (for example an identity or monitoring software vendor), and builds the card to match.
- **Services sellers:** the counts are Draup deal records. The tape compares records overall and in the battle industry, customers, rank, revenue, postings and delivery locations. "Where each wins" goes workload by workload. Head to head compares each firm's customers in the industry. At a live deal, the card shows each firm's engagements there.
- **Product sellers:** the counts are companies where Draup detects each firm's products (installs). The tape compares installs overall, in the battle industry and by size and country. "Where each wins" goes segment by segment (size band and headquarters country). Head to head counts companies that run both. At a live deal, the card shows the account's stack in the battle category with Draup's usage index. A rival can be a product (for example a named identity product) rather than a company.

**What you need:** Claude (Opus or Sonnet) with artifacts turned on, and the Draup for Sales connector added and signed in. Web search is not needed: the card uses Draup data only.

**How to use it:**
1. Copy the prompt below into a new Claude chat.
2. Fill in the INPUTS block. Only SELLER and RIVALS are required. Leave any other line blank and Claude works it out from Draup; leave RUN DATE blank and Claude uses today's date.
3. Send it. A run makes about 70 to 140 Draup calls, more for a product seller. Claude builds the page as an artifact you can share or download.
4. Optional, and it makes the card sharper: the industry you are fighting in (VERTICAL), a live deal account, and SELLER PROOF (references and case studies you may name). Draup does not hold win/loss data or your references, so without them proof comes from Draup records only and reference names stay as fill-ins.
5. Before you use it: read the card, check the Method & gaps tab, and confirm every stance and talk track with your account team. Stances and tracks are Claude's reading of the counts, marked as such.

**Works in:** Claude only for the full prompt: it builds an interactive page as a Claude artifact, so turn artifacts on. For ChatGPT or Microsoft 365 Copilot, use the chat version below. The quick version works in any AI. [Jump to the chat version](#chat-version-for-chatgpt-and-microsoft-365-copilot).

## 1. Fill in

Edit these lines in the prompt's INPUTS block. Lines marked (optional) can be left blank; Claude works them out from Draup.

| Input | What to enter |
|---|---|
| `SELLER (your company)` | Your company name or website |
| `RIVALS (one to three)` | Company names, websites or, for product sellers, a product name such as "Pellucid Edge" |
| `VERTICAL (optional)` | The industry you are fighting in, e.g. Insurance. Blank = your largest industry in Draup (by records for services, by installs for products). |
| `REGION (optional)` | A country or region lens, e.g. Australia. Blank = "Global". |
| `LIVE DEAL ACCOUNT (optional)` | One account where the seller is up against these rivals now. Blank = no account tab; the card works for marketing positioning. |
| `SELLER TYPE (optional)` | Services / Product. Blank = decided from Draup. |
| `SELLER PROOF (optional)` | References, case studies with outcomes, customers you may name. Blank = "Not given: reference names are fill-ins for the seller to confirm". |
| `RUN DATE (optional)` | Blank = today's date |

The chat version also asks for:

| Placeholder | What to enter |
|---|---|
| `[What I sell]` | SAP S/4HANA migration and managed services |
| `[Where we lose to them]` | lost the Contoso Retail bid on offshore price |

## 2. Copy the prompt (Claude)

Copy it with the button in the box's top-right corner, fill in the INPUTS block, and paste into a new Claude chat with artifacts on and Draup for Sales connected.

```text
You are a competitive intelligence analyst building a battlecard for a sales team: the SELLER against one to three named RIVALS. Build it from Draup data (through the Draup for Sales MCP connector) and the optional inputs below only: no web search, no outside knowledge about the seller, the rivals or the account. Work through every phase, collect the results into ONE JSON data block, check it, then render ONE self-contained HTML page (an artifact where your environment supports one) that follows the page spec and design system exactly. Nothing is sent to anyone.

=== INPUTS ===
SELLER (your company): [Your company name or website]
RIVALS (one to three): [Company names, websites or, for product sellers, a product name such as "Pellucid Edge"]
VERTICAL (optional): [The industry you are fighting in, e.g. Insurance. Blank = the seller's largest industry by Draup records (services) or installs (product), chosen in Phase 0 and written into meta.vertical with "(derived)".]
REGION (optional): [A country or region lens, e.g. Australia. Blank = "Global".]
LIVE DEAL ACCOUNT (optional): [One account where the seller is up against these rivals now. Blank = no account tab; the card works for marketing positioning.]
SELLER TYPE (optional): [Services / Product. Blank = decided from Draup.]
SELLER PROOF (optional): [References, case studies with outcomes, customers you may name. Blank = "Not given: reference names are fill-ins for the seller to confirm".]
RUN DATE (optional): [today's date]

RUN DATE AND TOOL NAMES: if RUN DATE is blank or still shows the placeholder, use today's date. This prompt names Draup for Sales connector tools as they are listed at the time of writing. Connector versions can name a tool a little differently (with or without a _v3 ending, or with the words in another order, e.g. deals_get_landing_data and get_deals_landing_data). If a named tool is not in your connector, use the tool whose name and description return the same data, and add one line to the page's method notes (or its gaps list, if the page has no method notes) saying which tool you used instead. If no tool returns that data, say so on the page and carry on. Some Draup tools always read up to today whatever dates you pass (hiring timelines, tech stack trends): if RUN DATE is in the past, say so on the page.

=== DEFINITIONS (use these everywhere) ===
- Fact: one statement about the seller, a rival or the account that equals what a Draup record says, with its tool, record and as-of date. Every fact sits on a ledger row. Status: draup (Draup says it), inferred_link (your reading or a number you computed from Draup facts, e.g. a shared-customer count, a stance, a talk track; always worded as a reading), seller_input (from SELLER PROOF, never Draup).
- Fact marker: in any text field of the data block, write {{f3|the words that state fact f3}} to highlight words backed by ledger row f3, [[fill-in]] for something the seller must supply, and **bold** for emphasis. Every marker id must exist on the ledger.
- Firms: the seller and each rival, in meta.firms, each with a short key of three lowercase letters (e.g. "nwd", "hal"), name (as Draup writes it), short (a label of 12 characters or fewer), id (Draup id), kind (a few words, e.g. "IT services", "Identity platform"). The seller is always first. Every per-firm value in the data block is keyed by these keys. Colours follow the order: seller teal, rival 1 orange, rival 2 violet, rival 3 ochre.
- Seller type: take two numbers, the seller's deal records as a service provider (get_deals_service_provider_v3) and the accounts_using of its top named product (get_account_key_solution_offerings_v3). Services = 1,000 or more deal records and at least five times the top product's accounts. Product = the top named product is on 1,000 or more accounts and there are fewer than 1,000 deal records. Otherwise use the larger side and say so. Before using the top product, check with get_tech_stack_product_data that its developer is the firm; skip it and take the next when it is not. A SELLER TYPE input overrides the rule (seller_type_given true); still record both numbers in meta.seller_type_reason. Rivals take the seller's type: a services battlecard compares service providers, a product battlecard compares products. Classify a rival only when its type is in doubt (e.g. it has no deal records in a services card); a rival of the other type gets a gap line and only the rows that make sense for it.
- Deal record (services): one Draup deal record between a provider and a customer. Counts are records, never contract value, win rates or market share; say so once in the tape gaps. Draup has no win/loss data; say so once.
- Install (product): one company where Draup detects one of the firm's products. Counts are companies, never seats, licences, revenue or market share; say so once in the tape gaps.
- Product list (product): the firm's own products, from get_account_key_solution_offerings_v3 checked with get_tech_stack_product_data. Keep a row when the product is the firm's own (its product data names the firm as developer), whatever sub-category Draup files it under; Draup misfiles some flagships (e.g. an APM product under Synthetic Data Software), so list any misfiled flagship in a tape gap. Keep the firm's own "(Generic Product)" row (e.g. "Orvex Systems (Generic Product)"): for some firms it is where Draup files most detections. Drop store, marketplace, portal and integration-listing rows, and any row whose product data shows another company's product (e.g. an API gateway Draup files under an identity vendor's integration network). Products beyond the six checked in Phase 0 join the list only when their names carry the firm's brand; name the ones left out in a tape gap. When a rival is a single product (e.g. "Pellucid Edge"), its list is that one product.
- Install filter (product): count a firm's installs with "tech_stack_developer_companies":{"or":["<developer as Draup writes it on stack rows>"]} when the dropped rows (integration listings and other companies' products) are on fewer than 5% of the firm's accounts; otherwise with "tech_stacks":{"or":[<the product list>]}, and if that list leaves out a Generic row the tech_stacks filter does not accept, say in a tape gap that the count is a floor. Say which filter each firm uses in a tape gap. Use the same filter for that firm everywhere.
- Flagship (product): the firm's largest kept product by accounts_total_count; name it in the tape row's note.
- Battle vertical: VERTICAL as Draup writes it. When VERTICAL is blank: the LIVE DEAL ACCOUNT's primary vertical when an account is given, else the seller's largest vertical by headline measure (Phase 1 step 4). Write it into meta.vertical with "(derived)" and say how in card.scope. Draup only accepts its own names; a wrong name returns {} or 0 with no error. Names that work include "Insurance", "Banking & Financial Services", "Retail", "Telecommunications", "Energy & Utilities", "Travel & Hospitality", "Media & Entertainment", "Hospitals & Healthcare Services", "Industrial", "Enterprise Software", "Life Sciences", "Government Organizations". When a name returns nothing, run build_company_filters_v3 {"query":"<plain words, e.g. hospitals and healthcare providers>"} once and use the vertical name it returns; if it still returns nothing, record the gap. Same-industry counts always filter with primary_verticals, never verticals.
- Headline count: the one number per firm the stances rest on. Services: the firm's deal records in the battle vertical. Product: the firm's installs in the battle vertical.
- Ground call: for each segment row and each rival, compare the seller's value s with the rival's value r. ours = s >= r + 3 and s >= 1.25 x r; theirs = r >= s + 3 and r >= 1.25 x s; open = both under 3; contested = anything else. The call rule goes in ground.note in plain words.
- Entrenched at the account: services, the rival is among the account's top five providers by active engagements, or holds 10 or more engagements there, or is among the providers Draup names on an account priority; product, a rival product in the battle category, or any rival row found in the Phase 4 developer sweep, carries Draup usage index High at the account.
- Present at the account: the seller has at least one engagement (services) or one current product row (product) there. A seller not present gets a 0 row "none on record" at the foot of the footprint, a KPI value of "0" with the rivals' counts in its note, and an account gap; it cannot Defend.
- Stance (our call, one per rival, apply in this order): Avoid = the rival's headline count is at least twice the seller's (position next to it, never against it); Defend = a live deal account is given, the seller is present there and leads this rival there (more engagements, or a higher best usage index across its battle-category rows and developer-sweep rows; equal counts or equal indexes are not a lead); Attack = the seller's headline count is at least 1.15 times the rival's and the rival is not entrenched at the account; Contest = everything else. The stances are one inferred_link ledger row; the verdict line says the numbers the stance rests on. When the rival is Avoid and also entrenched at the account, the verdict line says that it holds the deal account too. When the rival is Defend and Attack's count test also passes, the verdict line says so.
- Shared account: a company where Draup has records (services) or detects products (product) for both the seller and the rival in the battle vertical. Stronghold: a company in the battle vertical where one firm has 4 or more records and the other none (services), or the largest companies by workforce where Draup detects only one of the two (product).
- Sensitive signal: layoffs, breaches, outages, lawsuits, regulatory action, executive exits, share-price falls, lowered guidance. Marked sensitive, shown as context, never the pitch, and always listed under "Do not" in the card.
- Signal type: Draup's category, or one of these when Draup's is plainly wrong: Results, Partnership, Acquisition, Product launch, Leadership, Funding, Expansion, Layoff, Legal, Share price, Security. Say once in a moves gap that some types are ours.
- Renamed firm: when get_account_id marks its match ai_suggested, or the name Draup returns differs from the one given other than by a legal suffix or a web-domain form (e.g. "haverleigh.example" for Haverleigh Retail is not a rename), read the firm's description, and if it is silent the firm's signals, for the rename (if neither confirms it, say in a method gap that the match is unconfirmed), record it in meta.resolution and a method gap, and treat a sudden drop in that firm's early hiring or signals as a possible tracking gap from the rename, never as a hiring freeze.
- Landmine: a question the seller asks the buyer that moves the comparison onto ground where the seller leads: q (the question), why (why ask it, with a marker), listen (what answer to listen for).

=== THE STORY AND THE TABS ===
| # | Tab (#id) | Question | Main visual |
| 1 | The card (#card) | How do we win? | Bottom line, how to win, a verdict per rival, why we win, where they beat us, landmines, objections, next steps, do not |
| 2 | Tale of the tape (#tape) | How do we compare? | A scoreboard, one bar per firm per measure, and the battle-vertical mix |
| 3 | Where each wins (#ground) | Where do they lead? | A butterfly chart, seller left and one rival right, a call per segment |
| 4 | Head to head (#h2h) | Where do we meet? | Overlap strip, shared accounts, each side's strongholds |
| 5 | At [account] (#account) | Who is in the deal? | Footprint, stack or engagements, priorities, the play. Only with a live deal account |
| 6 | What is moving (#moves) | Who is gaining? | Signal timeline, signal list, hiring lines, skills, locations |
| 7 | What to say (#talk) | What do we say? | Win themes, how to beat each rival, proof points |
| 8 | Fact ledger (#ledger) | Can I trust it? | Claim check and every fact |
| ref | Method & gaps (#method) | How was it built? | Inputs, seller-type decision, calls, gaps |
Never drop a tab other than At [account] (left out when no account is given). A tab with thin data keeps its place and says what Draup did not return.

=== PHASE 0: RESOLVE AND CLASSIFY ===
1. get_account_id {"type":"universe","search_key":"<name>"} for SELLER, each rival company and the LIVE DEAL ACCOUNT. Keep the operating company; use its parent only when the parent is an operating company in the same business, never an investor or private equity owner. Apply the renamed-firm rule in DEFINITIONS. If nothing comes back, retry once with the legal name or the website domain (e.g. "corvane.example"). For a rival named as a product, resolve its developer company (for the profile) and find the product's tech_stack_product_id through the developer's get_account_key_solution_offerings_v3 or a stack row; record both in meta.resolution. Write down the exact names Draup returns: every service_providers, customers, companies and developer filter later must use them.
2. get_account_details_v3 {"id":<id>} for every firm and the account: primary vertical, HQ, workforce, public or private, parent.
3. Seller type: get_deals_service_provider_v3 {"response_data":{"service_providers":{"OR":["<seller exact name>"]}},"pagination":{"limit":5,"offset":0}} and get_account_key_solution_offerings_v3 {"id":<seller id>}. The provider filter matches names that contain the word (e.g. "Halvard Group" also returns "Halvard Group Insurance"): use only the row whose name equals the firm's exact name, and note the others in a tape gap. Apply the rule in DEFINITIONS.
4. Product sellers: build each firm's product list (DEFINITIONS). Run get_tech_stack_product_data {"id":<tech_stack_product_id>} on each firm's top products by accounts_using (up to six per firm) to read sub-category, developer and accounts_total_count. Pick the battle category: the Draup sub-categories where the seller's and the rivals' top products sit (e.g. IAM Software, CIAM Software, SSO Software). Write it in meta.category with the sub-category names; the grouping is one inferred_link ledger row.
5. Battle vertical. If VERTICAL is given, resolve it to the Draup name. If blank, follow the battle vertical rule in DEFINITIONS: the account's primary vertical from step 2 when an account is given; otherwise run Phase 1 step 4 first and pick the seller's largest vertical. Say which in meta.vertical and in a method gap.

=== PHASE 1: TALE OF THE TAPE ===
Services, one call covering all firms wherever the tool takes a list:
1. get_deals_service_provider_v3 {"response_data":{"service_providers":{"OR":[<all firms>]}},"pagination":{"limit":10,"offset":0}}: deal records, all verticals.
2. The same with "primary_verticals":{"OR":["<battle vertical>"]}: the headline counts.
3. Rank in the battle vertical: get_deals_service_provider_v3 with only the vertical filter, limit 25, records highest first. Page by 25 only while a firm still missing has more records than the last row read; a firm with fewer records than row 25 is "below 25th (row 25 holds N)", with value 26 (the last row read plus one) so the rank row can still mark a leader. The ranking covers every provider type Draup holds (staffing, agencies and others); say so in the row note. Keep the vertical's leader and its count for context.
4. Vertical mix: get_deals_service_provider_v3 with the firms and one primary vertical per call, for the battle vertical (reuse step 2) plus the five verticals from this list where the seller is largest: Banking & Financial Services, Insurance, Retail, Telecommunications, Energy & Utilities, Travel & Hospitality, Media & Entertainment, Hospitals & Healthcare Services, Industrial, Enterprise Software, Life Sciences, Government Organizations. To find the seller's five: when VERTICAL is blank and no account is given, run the seller alone across the whole list first and take its largest as the battle vertical; otherwise run all firms across every other vertical in the list, one call per vertical, and keep the five where the seller is largest. tape.vmix.rows: one row per vertical with every firm's count, the battle vertical first with hl true.
5. Customers in the vertical: get_deals_customer_v3 {"response_data":{"service_providers":{"OR":["<firm>"]},"primary_verticals":{"OR":["<vertical>"]}},"pagination":{"limit":500,"offset":0}} once per firm. Keep only rows for that firm's exact name. The count of rows is the firm's customers in the vertical; keep the full lists for Phase 3. If a list returns 500 rows, page on and say so.
6. get_account_financials_v3 {"id":<id>} per firm: the latest revenue, its year, growth and EBITDA growth as Draup gives them. The revenue row keeps unit "" and carries the currency in lab for every firm (e.g. "INR 120,432m"), never "$m" unless Draup gives US dollars. Say in a tape gap when the firms' latest years differ (e.g. calendar 2025 against a fiscal year to March 2026) and the currency Draup uses. Private firms: accounts_private_financials_v3 for funding, and say no revenue is held.
7. Postings: accounts_hiring_summary_v3 {"id":<id>,"response_data":{"multiple_locations":{"or":["global"]}}} per firm: postings in Draup's 12-month window (it includes the current partial month; say so in the row note) and locations.
8. Delivery locations: get_deals_service_provider_location_v3 {"response_data":{"service_providers":{"OR":["<firm>"]},"primary_verticals":{"OR":["<vertical>"]}}} per firm: the number of delivery locations on the firm's records in the vertical, and its top three locations by records. When REGION is given, also note each firm's records in the region's locations.
tape.rows, services, in this order: Deal records, all verticals; [Vertical] deal records; [Vertical] customers; Rank in [vertical] (better low); Deal records in the seller's largest vertical other than the battle vertical (from step 4); Revenue, latest year; Revenue growth (%); EBITDA growth (%); Employees; Job postings, last 12 months; [Vertical] delivery locations. better is "high" where more is clearly better, "low" for rank, null for context lines (employees, postings, locations).
Product:
1. Installs, all companies: get_universe_companies_count_v3 {"view_name":"About Company","pagination":{"limit":10,"offset":0},"response_data":{"tech_stacks":{"or":[<firm's product list>]}}} per firm (or the developer filter where DEFINITIONS allow it: "tech_stack_developer_companies":{"or":["<developer as Draup writes it on stack rows, e.g. Corvane Software, Inc.>"]}).
2. The same with "primary_verticals":{"or":["<battle vertical>"]}: the headline counts.
3. Vertical mix: the same count for the battle vertical (reuse step 2) plus the five verticals from the Phase 1 services step 4 list where the seller is largest, one call per firm per vertical. When VERTICAL is blank and no account is given, run the seller alone across the whole list first and take its largest as the battle vertical. tape.vmix.rows as for services.
4. Size and country: the battle vertical count split by workforce band and headquarters country.
   Bands: first run the seller's vertical count with "filters":{"employee_count":{"min":1}} for coverage: many companies carry no employee count, often most of them. Then "filters":{"employee_count":{"min":1,"max":999}}, {"min":1000,"max":9999} and {"min":10000} per firm. Band rows always say the coverage in their sub and in ground.note (e.g. "245 of 1,553 Retail installs carry an employee count"), and no stance, theme or bottom line rests on a band alone. When coverage is under 25%, leave the bands and the 10,000+ tape row out and say so in ground.note; a row that describes a small slice misleads more than it helps.
   Countries: "hq_locations":{"or":["<country>"]} in response_data. Probe the seller in this order and keep REGION's country plus the seller's top three other countries by count, ties broken by probe order: United States of America, United Kingdom, Germany, India, Canada, Japan, Australia, France (and REGION's country when it is not listed). The United States is written "United States of America"; "United States" returns 0. Then run the rivals for the kept countries only.
5. get_account_financials_v3 per firm (or per developer for a rival named as a single product (e.g. Pellucid Edge): then the revenue line is the developer's and is marked context only). Private firms: accounts_private_financials_v3, and say no revenue is held.
6. Postings: accounts_hiring_summary_v3 per firm (not for a rival named as a single product (e.g. Pellucid Edge); say so).
7. Install base of each flagship (DEFINITIONS): the accounts_total_count from Phase 0 step 4.
tape.rows, product, in this order: Installs, all companies; Installs in [vertical]; [Vertical] firms with 10,000+ staff (better null, coverage in the note; leave out when bands are left out); [Vertical] installs headquartered in REGION's country (when given) or in the seller's largest country; Installs in the seller's largest vertical other than the battle vertical; Flagship install base (flagship named in the note); Revenue, latest year (better null when any firm's revenue is not its own or missing); Employees; Job postings, last 12 months.
Both: each row has metric, note (one short line: the filter and what the number is), unit ("" for counts and revenue, "%" for rates), values {key: number or null}, lab {key: display label, e.g. "INR 120,432m"} for revenue and wherever the number alone would mislead, better. In a call that lists several firms, a firm missing from a non-empty result is 0; use null only when the call for that firm returned nothing or errored, and say why in a tape gap.

=== PHASE 2: WHERE EACH WINS ===
Services:
1. get_deals_workloads_v3 {"response_data":{"service_providers":{"OR":["<firm>"]},"primary_verticals":{"OR":["<vertical>"]}},"pagination":{"limit":60,"offset":0}} per firm: records by workload in the vertical. When a list still fills the limit, a workload absent from it holds at most that list's smallest count: show the value as null and use the bound for the call, saying so in ground.note.
2. The vertical's workload pools: get_deals_workloads_v3 with only the vertical filter, limit 20 (records per workload across all providers).
3. ground.rows: every workload where any firm has 5 or more records in the vertical, ordered by the vertical pool, largest first; workloads outside the top 20 pools follow, ordered by their largest firm count. At most 18 rows; name the ones cut in ground.note. Each row: label (the workload as Draup writes it), sub ("pool N" from step 2, or "" when the workload is outside the top 20 pools), values {key: count, 0 when the firm's list was complete and the workload absent}, status {rival key: ours|theirs|contested|open} by the ground call.
4. get_deals_workloads_v3 with the firm only (all verticals), limit 15, per firm: each firm's largest workloads overall, for ground.extra (title "Largest workloads, all verticals").
Product:
1. ground.rows from Phase 1 product step 4: the three size bands first (sub "size band"), then the countries (sub "HQ country"), then optionally one or two other verticals where the firms differ most (sub "vertical"). values are installs; status by the ground call.
2. ground.extra: the vertical mix rows when they tell a different story from the bands (e.g. a rival that leads everywhere because it ships inside a larger suite), with a note.
Both: ground.question names the vertical; ground.title "[Seller] left, rival right"; ground.label names what a row is ("Insurance workload", "Bank segment"); ground.unit names the count; ground.read: two or three lines with markers, one per rival, saying where it leads and where the seller leads. A rival that leads every row gets that said plainly.

=== PHASE 3: HEAD TO HEAD ===
Services, for each rival:
1. From the Phase 1 customer lists, match customers by exact name. overlap: only_us, both, only_them (counts of customers), unit "customers" or the vertical's word (e.g. "insurers"), note with a marker. The counts are computed, so their ledger rows are inferred_link.
2. shared[rival]: the shared customers ordered by the two firms' records added together, at most 12, each {name, us, them, note}; note "Seller stronghold" or "Rival stronghold" when one side has three times the other's records or more, else "".
3. strong_us[rival] and strong_them[rival]: the stronghold lists (DEFINITIONS), at most 9 each, {name, n (records)}, largest first.
Product, for each rival:
1. Overlap counts in the battle vertical. tech_stacks only takes "or" and "not"; an "and" on it returns 0. Two ways work. (a) Same key, or with not: tech_stacks {"or":[seller list],"not":[rival list]} gives the seller-only count, so both = the seller's count less it. This needs both firms counted with tech_stacks. (b) Different keys: one firm's list on tech_stacks "or" and the other's developer on tech_stack_developer_companies "or" gives both directly. (c) Both firms on the developer filter: "tech_stack_developer_companies":{"or":["<seller developer>"],"not":["<rival developer>"]} gives the seller-only count, so both = the seller's count less it; check it against the reverse not count (the rival's count less rival-only must give the same both). Pick the pairing that matches each firm's install filter (DEFINITIONS): the firm on the developer filter goes on the developer key. Never put a firm on a key its install filter does not use, and check that both is not larger than either firm's count; when it is, the pairing mixed filters: try the other way, else leave overlap out for that rival with an h2h gap. Use the same filters, with "not" taken off, for the shared list in step 2. only_us = the seller's count less both; only_them = the rival's count less both.
2. shared[rival]: get_universe_companies_v3 with the same filters and "pagination":{"limit":16,"offset":0,"sortBy":"total_workforce","sortType":"DESC nulls last"} (sorting by employee_count is ignored; the About Company view is heavy, so keep the limit at 16): the largest companies that run both, each {name, where (HQ country), note}. Leave "us" and "them" out: Draup gives no per-company counts for products, and the renderer then draws a name list.
3. strong_us[rival] and strong_them[rival]: the same call with the other firm on "not" (e.g. tech_stacks {"or":[seller list],"not":[rival list]}): the largest companies that run only one of the two, at most 9 each, {name, sub (HQ country), n (workforce), lab ("N staff", or "staff not held" when workforce is null)}. Drop rows whose primary vertical is not the battle vertical, if any slip in. When Draup files a plainly different business under the battle vertical (e.g. an industrial group under Retail), leave it out and name it in strong_note. A row whose parent_company (its id or name) is a shared account, or shares its parent with one, (e.g. a national subsidiary of a shared retailer) is not a stronghold: drop it and say so in strong_note.
Both: h2h.scope, overlap_note, shared_note, strong_note in plain words; h2h.read: two or three lines with markers.

=== PHASE 4: AT THE ACCOUNT (only with a LIVE DEAL ACCOUNT) ===
Services:
1. get_outsourcing_summary_v3 {"id":<account id>}: partners, active engagements, outsourcing size.
2. get_outsourcing_engagement_details_v3 {"id":<account id>,"pagination":{"limit":15,"offset":0,"sortArray":[{"sortBy":"active_workflows_count","sortType":"DESC"},{"sortBy":"vendor_account","sortType":"ASC"}]}}: the top 15 providers. Then the same with {"response_data":{"vendor_accounts":{"OR":[<all firms>]}}} for every firm's row, rank, relationship type and workload mix.
3. get_deals_workloads_v3 {"response_data":{"customers":{"OR":["<account exact name>"]}},"pagination":{"limit":15,"offset":0}}: the account's pools; then once per firm with the provider added, skipping a firm the engagement call shows absent (say so in an account gap, no retry).
4. account.footprint.rows: the top 10 providers plus any firm below them (ties at the 10th row follow Draup's order; name the tied providers in footprint.note), {name, v (engagements), lab, firm (the firm key or null)}; a firm not present gets the 0 row in DEFINITIONS. account.engagements: one per firm, {name, firm, n, work (Draup's workload mix as a string, or "none on record")}.
Product:
1. get_account_tech_stack_products_v3 {"id":<account id>,"response_data":{"tech_stack_sub_categories":{"or":[<battle category sub-categories>]}},"pagination":{"limit":50,"offset":0}}, paging by 50 to the end. Then a developer sweep: the same call with "tech_stack_developer_companies":{"or":[<every firm's developer>]} and no sub-category filter, to catch firm products Draup files elsewhere (including Generic rows). account.stack: one group per buyer function you can name from the sub-categories (e.g. workforce identity, customer identity, privileged access), plus a group "Filed outside the category" for sweep rows, each item {name, dev, firm (key or null), index (High|Medium|Low|null), first, last}, firm products first, then by index. Use the sweep rows in the entrenched, present and Defend tests. When a first evidence date is more than 20 years before RUN DATE, set first to null and say so in an account gap.
2. account.footprint: count the account.stack rows per developer (top 10 plus each firm), with lab giving the High/Medium/Low split. Use get_product_competitors {"id":<account id>,"filters":{"workloads":["<workload>"]}} instead only when the battle category maps to one Draup workload and the firms' products appear in its result; it often returns unrelated vendors (e.g. storage makers for monitoring).
3. get_outsourcing_engagement_details_v3 with {"response_data":{"workloads":{"OR":[<every workload of the firms' checked products in the battle category>]}}}, limit 10: who delivers that work at the account (account.engagements, firm null). These run the work; they are context, never linked to a product.
4. get_tech_stack_trend_v3 {"id":<account id>}: the newest additions (about 50); keep those in the battle category, and say in account.stack_note the window as the oldest and newest dates returned.
Both:
5. get_account_priorities_v3 {"id":<account id>,"pagination":{"limit":12,"offset":0}}: keep up to five priorities whose workloads match the ground rows or the battle category, or whose linked providers or products name a firm (title, source as "Transcript <source_quarter as Draup gives it>" or "Signal YYYY-MM", note with a marker saying how it bears). Transcript quarters are the company's fiscal quarters and can look like future dates; keep the label as given. Product sellers have no workload ground rows: match priorities whose workloads include a workload of the firms' checked products (from get_tech_stack_product_data) or whose linked tech stack names a firm's product. When none match, keep up to three IT priorities as context and say in pri_note that none bear directly. Say in pri_note whether Draup links any firm to them.
6. get_account_signals_v3 {"id":<account id>,"filters":{"date_captured":{"min":"<RUN DATE minus 6 months, MM-DD-YYYY>","max":"<RUN DATE, MM-DD-YYYY>"}},"response_data":{"categories":{"or":["Deals and Partnerships","Executive Movement","Mergers and Acquisitions","Center Setup and Expansion","New Product Development and Product Launch"]}},"pagination":{"limit":50,"offset":0}}: context for the play. For a retailer or consumer-brand account leave out New Product Development and Product Launch, which there is mostly shelf listings. Say in an account gap the window the items actually cover. Drop items about other organisations with the same name or initials and count them in an account gap.
7. account.stats: four tiles [value, label, note]. account.play: three or four lines with markers: where to start, what not to open on, who to involve ([[account lead]] style fill-ins where only the seller knows). The play is inferred.

=== PHASE 5: WHAT IS MOVING ===
1. Signals: get_account_signals_v3 {"id":<firm id>,"filters":{"date_captured":{"min":"<RUN DATE minus 12 months, MM-DD-YYYY>","max":"<RUN DATE>"}},"response_data":{"categories":{"or":["Deals and Partnerships","Mergers and Acquisitions","New Product Development and Product Launch","Executive Movement","Fundraise and Investments","Layoff"]}},"pagination":{"limit":50,"offset":0}} per firm (for a rival named as a single product (e.g. Pellucid Edge), the developer's id). Drop duplicates by title and items that only mention the firm in passing. When 50 come back, run one more call with date_captured max = the oldest date returned; then say in a moves gap how far back the items reach. Only when fewer than five kept items bear on the battle vertical and it has a distinctive word stem (insur, bank, pharma, telecom, retail), add one call per firm with "search_key":"<stem>", limit 15, the same date filter and no categories filter; it matches news titles only and often finds nothing (services firms rarely name the client industry in their titles), so when it returns nothing note it in the moves gap and do not retry with another stem. search_key is a substring match ("Pellucid" also matches "Pellucidity"): drop items whose highlights are not about the firm or the battle, and count the drops in a moves gap. For a rival named as a single product, keep only items about that product. When two signals contradict each other (e.g. two different acquirers, or different values for the same deal), use no value and add a moves gap.
   moves.signals: 15 to 25 items across firms, {date YYYY-MM-DD, firm (key), title (your short words), type (Draup's category, or yours where Draup's is plainly wrong; say so in a gap), sensitive, why (one line with a marker)}. Keep items about the battle vertical, the battle category, AI, partnerships, acquisitions, leadership and results first.
2. Hiring: accounts_hiring_timeline_v3 {"id":<id>,"filters":{},"response_data":{"multiple_locations":{"or":["global"]}}} per firm (not for a rival named as a single product (e.g. Pellucid Edge)). moves.hiring.months: the complete months in the 12 months to RUN DATE (leave out RUN DATE's own month when partial, and the first month when partial); series {key: [counts in month order]}; partial null (partial months are left out); title; scope with the totals of the months shown (say how many months) and a marker, and the summary's 12-month figure only as a separate, labelled number. When a firm's last complete month is under half its mean for the other months, say in a moves gap that it may still be filling in.
3. Skills: services, accounts_hiring_demand_category_v3 {"id":<id>,"filter_name":"core_skills","demand_type":"All","pagination":{"limit":10,"offset":0,"sortBy":"job_posting","sortType":"DESC"},"response_data":{"multiple_locations":{"or":["global"]}}}; product, talent_demand_visualize_core_skills_v3 {"response_data":{"companies":{"or":["<firm exact name>"]}},"pagination":{"limit":10,"offset":0}}. Drop a skill that is the firm's own product name (e.g. "Corvane Shield") and take the next. moves.skills {key: [[skill, postings]]}, top eight per firm; skills_shared: the skills in every firm's top eight.
4. Locations: services, the delivery locations from Phase 1 step 8 ([[place, records, label]]), loc_title "Where each firm delivers [vertical] work"; product, talent_demand_visualize_location_v3 with the companies filter (postings by metro), loc_title "Where each firm is hiring". When REGION is given, add REGION's top metro for each firm even if outside the top eight, keeping only rows whose country is REGION (a posting can list several countries).
5. moves.read: one or two lines with markers on who is investing where.

=== PHASE 6: WHAT TO SAY AND THE CARD ===
1. talk.themes: up to three win themes, each {title (a few plain words), line (one or two sentences with markers), proof (two or three short marked items), answers (the buyer concern it meets)}. A theme stands only on ground where the seller leads at least one rival in tabs 2 to 5; when it holds against one rival only, its title or line names that rival. Never a theme the counts do not back: when the seller leads no rival anywhere, use fewer themes and say so in a talk gap.
2. talk.beat: one per rival, {rival (key), stance, track (two or three sentences: how to position against this rival, with markers), strengths (three to five marked items: what to concede or neutralise), weak (three or four marked items: where to press), landmines [one or two], objections [one or two {they, we}]}. Never press on a sensitive signal; it goes under avoid instead.
3. talk.proof: three or four proof points {name, sub (one line of counts), lines (two or three marked lines)}: services, the seller's largest customers in the vertical, strongest where a rival is thin; product, peer companies or groups from Phase 3. Draup does not know which customers may be named: unless SELLER PROOF names them, add one talk gap and keep names as they appear in Draup, with [[confirm reference]] where the seller would name them to a buyer. SELLER PROOF adds cards whose facts are seller_input rows.
4. The card: bottom_line (two sentences: the call against the biggest threat and where to win), way_in (two sentences with markers), verdicts (one per rival: firm, stance, line with the numbers the stance rests on), we_win and they_win (four or five each {title, line with markers}; they_win must be as honest as we_win), landmines (four or five), objections (three or four {they, we}), next (three or four steps the seller can take this week; [[fill-in]] where only the seller knows, e.g. [[deal owner]]), avoid (three or four lines: sensitive signals grouped by kind with each named, reading a count as market share or seats, attacking an entrenched incumbent head on).
5. Meta: thesis (two sentences with markers), lead_finding (one sentence for reuse outside the page, e.g. in an email to the account team; shown on the Method tab), takeaways (one or two lines per tab), six KPIs [label, value, note]: services, headline counts "N / N / N" with the firm order in the note, all deal records, revenue growth, customers in the vertical, shared customers per rival, the seller's position at the account (or rank in the vertical with no account); product, installs in the vertical with the rivals in the note, companies running both, the top size band, the seller at the account (or installs in REGION), all installs, postings.

=== PHASE 7: LEDGER AND CHECK ===
Write every fact the page uses as a ledger row: id f1..., statement (plain, as used), value, tool, record (the filter or the row, e.g. "providers Northwind Digital, Halvard Group; primary vertical Insurance"), asof (RUN DATE for live counts; the source date for signals and records; the source_quarter label as Draup gives it for transcript priorities, noted as the company's fiscal quarter), status, note (caveat). Computed numbers (overlaps, shares, sums) are inferred_link with the inputs named in note. If you can run code, compute counts, overlaps, calls and the claim check from the raw tool outputs with a script, not by hand.
Claim check (the renderer checks only that marker ids exist on the ledger, so run this check yourself, in a script where you can, before rendering): collect every {{id| marker and [[fill-in]] in the string values of the data block; each id must be on the ledger; every sentence in bottom_line, way_in, verdict lines, we_win, they_win, read, play, track, themes, proof cards and thesis that holds a digit, a firm's name or the account's name carries a marker, unless it is plainly advice (e.g. "Ask for the comparison on our ground"). Fix before rendering.

=== DATA RULES AND GAPS ===
- Every number equals what Draup returned, with its unit, period and source. Sums across separate filters are written as "about" or not made.
- If a tool errors or returns nothing, try once with a different filter or the exact name, then record the gap. Never fill a gap with a guess: null or [] plus a plain line in meta.gaps, tagged with the tab it affects.
- An empty page or a page with no data key is the end of a list. Lists cut by a limit are "top N of M"; when a list returns as many items as the limit, write "top N, may be more" and do not rely on Draup's count field.
- meta.category is the battle category for a product seller and null for services.
- Company filters need exact names from get_account_id or from rows Draup returned (developer filters take the developer as Draup writes it on stack rows, e.g. "Corvane Software, Inc.").
- Markers render in: thesis, every card field, scope, read, takeaways, notes on tape rows, h2h overlap notes, account stats notes, account play and priority notes, signal why, hiring scope, loc_note, talk fields. Never put a marker in titles, labels, KPIs, gaps or method fields; keep those to plain wording.
- Dates in date fields use the formats in the data block; dates inside sentences are written as month and year words ("July 2026").
- Never infer contract values, win rates, seat counts, pricing, market share, reseller or integrator-to-product links. Never say who reports to whom.
- Name people only where a Draup signal names them in a leadership move the seller needs to know; never more. No emails, phones, social links or demographic fields.
- Never use he, she, him, her or his for anyone; use the name or "they". No em dashes or en dashes anywhere. No flattery, no marketing adjectives, nothing disparaging about a rival beyond what a Draup record says. Plain, specific, numbers first.
- Record every Draup call in meta.calls as {n, tool, params (a short string), result (a short string)}.

=== DATA BLOCK ===
One JSON object. Dates YYYY-MM-DD or YYYY-MM.
{
 "meta": {"sample":null,"seller","seller_id","seller_type":"services|product","seller_type_given":bool,"seller_type_reason","firms":[{"key","name","short","id","kind"}],"rivals_given":true,"vertical","category","region","account","account_short","account_id","built":"RUN DATE","thesis","lead_finding","resolution","kpis":[["label","value","note"]],"calls":[{"n","tool","params","result"}],"gaps":[{"tab":"card|tape|ground|h2h|account|moves|talk|ledger|method","text"}]},
 "card": {"scope","bottom_line","way_in","verdicts":[{"firm","stance":"Attack|Contest|Defend|Avoid","line"}],"we_win":[{"title","line"}],"they_win":[{"title","line"}],"landmines":[{"q","why","listen"}],"objections":[{"they","we"}],"next":[],"avoid":[]},
 "tape": {"scope","rows":[{"metric","note","unit","values":{"key":0},"lab":{"key":"label"},"better":"high|low|null"}],"vmix":{"title","note","unit","rows":[{"name","values":{"key":0},"hl":bool}]},"read":[],"used"},
 "ground": {"question","scope","title","sub","label","unit","note","rows":[{"label","sub","values":{"key":0},"status":{"rival key":"ours|theirs|contested|open"}}],"extra":[{"title","note","rows":[{"name","values":{"key":0}}]}],"read":[],"used"},
 "h2h": {"scope","overlap_note","overlap":[{"rival","only_us","both","only_them","unit","note"}],"shared_note","shared":{"rival key":[{"name","us","them","note"} or {"name","where","note"}]},"strong_note","strong_us":{"rival key":[{"name","n","lab","sub"}]},"strong_them":{"rival key":[{"name","n","lab","sub"}]},"read":[],"used"},
 "account": {"question","scope","stats":[["value","label","note"]],"footprint":{"title","note","unit","rows":[{"name","firm","v","lab"}]},"stack_title","stack_note","stack":[{"name","items":[{"name","dev","firm","index","first","last"}]}],"eng_title","eng_note","engagements":[{"name","firm","n","work"}],"pri_note","priorities":[{"title","source","note"}],"play":[],"read":[],"used"},
 "moves": {"scope","signals":[{"date","firm","title","type","sensitive":bool,"why"}],"hiring":{"title","scope","months":["YYYY-MM"],"series":{"key":[0]},"partial":"YYYY-MM|null"},"skills_title","skills_note","skills":{"key":[["skill",0]]},"skills_shared":[],"loc_title","loc_note","locations":{"key":[["place",0,"label"]]},"read":[],"used"},
 "talk": {"scope","themes":[{"title","line","proof":[],"answers"}],"beat":[{"rival","stance","track","strengths":[],"weak":[],"landmines":[{"q","why","listen"}],"objections":[{"they","we"}]}],"proof_note","proof":[{"name","sub","lines":[]}],"used"},
 "takeaways": {"card":[],"tape":[],"ground":[],"h2h":[],"account":[],"moves":[],"talk":[]},
 "facts": [{"id":"f1","statement","value","tool","record","asof","status":"draup|inferred_link|seller_input","note"}],
 "sources": ["Draup tools used, one line each"]
}
Leave "account" out entirely when no LIVE DEAL ACCOUNT is given. A product seller leaves stack in and engagements as the integrators; a services seller leaves stack as []. Keys a firm has no value for take null, never 0 and never a missing key.

=== RENDERING ===
If the chat includes the Draup battlecard renderer file (competitor-battlecard-renderer.html): replace __TITLE__ with "[Seller] vs [Rival short names joined with and] battlecard" and __DATA__ with the JSON (escape every "</" as "<\/"), and publish that file unchanged otherwise. The renderer draws every tab from the data, turns the markers into highlights and checks them on the ledger tab. Then skip the page spec below.
Otherwise write the page yourself: put the JSON in <script id="data" type="application/json"> and draw every panel from it with plain JavaScript (no external chart or UI libraries), so the words and numbers on the page are exactly those in the data. Turn {{id|words}} into <mark> elements with a tooltip (statement, value, tool, record, as of) that jump to the ledger row on double-click, [[x]] into a grey mono chip "[x]", and **x** into bold.

=== PAGE SPEC ===
Title "[Seller] vs [Rivals] battlecard". Max content width 1200px; works from 360px; light and dark mode.
A. MASTHEAD (dark band): slug line in mono caps "Competitor battlecard · Prepared for [Seller] · [date]" with chips for seller type and "Prep only · nothing sent"; "[Seller] vs [Rivals]" very large, each name underlined in its firm colour; the vertical, region and live deal; the thesis in italic serif with its markers underlined; six KPI tiles; a field graphic beside the title: the seller node in teal, rival nodes in their colours sized by headline count, links thickened by shared accounts.
B. STORY RAIL: one step per tab; clicking opens the tab; scrolls sideways on phones.
C. TAB BAR: sticky, real tabs (role="tablist", one panel visible at a time, arrow keys move between tabs, each deep-linkable by #id). Each panel opens with "Step N", a question headline, one line of scope and the tab's takeaways; its gaps show in a "Draup data gaps on this tab" callout; it ends with a mono line naming the Draup tools used.
D. TAB CONTENT
1 The card: bottom line in a large card; how to win; a verdict card per rival with a stance chip (marked "our call"); Why we win and Where they beat us side by side; landmines (question, why ask, listen for); When they say / we say; next steps; Do not; a Copy card button that copies a plain-text version.
2 Tale of the tape: one row per measure, a bar per firm in its colour with the value, the leader marked where better is high or low, context rows unmarked; then the vertical mix as grouped bars with the battle vertical highlighted.
3 Where each wins: a rival switch; a butterfly chart, the seller's bars to the left and the rival's to the right of a centre line, one row per segment, the call chip (Ours, Theirs, Contested, Open) at the row end; then ground.extra tables.
4 Head to head: a rival switch; an overlap strip (seller only, both, rival only, proportional widths); the shared accounts as a table (with us/them counts and the edge, or as a name list when there are no counts); strongholds side by side.
5 At [account]: stat tiles; the footprint bars with the firms highlighted; the stack by function with usage pills and evidence dates (product) or the firms' engagements with their mix (services); priorities; the play.
6 What is moving: a signal timeline, one lane per firm, sensitive items as hollow dots; the signal list with a firm filter and "Sensitive · do not raise" chips; monthly hiring lines per firm; top skills side by side with shared skills in bold; locations.
7 What to say: three theme cards; a "How to beat [rival]" card per rival (stance chip, track, concede or neutralise, press on, landmines, objections); proof cards.
8 Fact ledger: tiles (facts by status, highlights on the page, distinct facts used, Pass or Fail claim check, fill-ins listed); a status filter; the table (id, statement, value, tool, record, as of, status pill), each row an anchor the highlights jump to.
ref Method & gaps: inputs with the seller-type decision, resolution, lead finding, run date; the gaps by tab; every call; sources.
Charts, all tabs: inline SVG or CSS only; a legend whenever two or more colours carry meaning; tooltips on every bar and point; aria-labels; captions naming the source; tabular numbers.

=== DESIGN SYSTEM (use exactly) ===
Fonts: Archivo (display and body), IBM Plex Mono (eyebrows, chips, labels, dates, sources), Newsreader italic (thesis), with system fallbacks.
Light tokens: --bg #ecf0f3; --surface #fbfcfd; --surface-2 #e1e7ec; --ink #10171e; --ink-2 #364552; --muted #5b6a77; --rule #cfd8df; --grid #dde4ea; --accent #1f5f9e; --accent-ink #164a7d; --accent-soft #dbe7f2; --good #2f7d4f; --good-soft #dcefe3; --band #10233a; --band-ink #e8f0f7; --band-muted #9fb3c6; --band-line #2c4663; --mark #f6dfa6 and --mark-line #c98a12 (fact highlight); --flag #a86b00; --flag-soft #fdf3dc; --risk #c23b3b; --idx-high #1f5f9e; --idx-med #7ea3c7; --idx-low #c3cfd9; firm colours --f0 #22766c (seller, teal) with --f0-soft #d5ebe7, --f1 #b4561a (orange) with --f1-soft #f6e2d2, --f2 #7347c9 (violet) with --f2-soft #e9e1f7, --f3 #8a6a10 (ochre) with --f3-soft #f3ead0.
Dark tokens (prefers-color-scheme: dark unless data-theme="light", and [data-theme="dark"]): --bg #0d1217; --surface #141b22; --surface-2 #1b242d; --ink #e5ecf2; --ink-2 #b6c3cf; --muted #8d9cab; --rule #29353f; --grid #212b35; --accent #5d9ad6; --accent-ink #8ab9e6; --accent-soft #17293a; --good #6cc08f; --good-soft #16301f; --band #0a1621; --band-ink #e5ecf2; --band-muted #8ea3b6; --band-line #1f3349; --mark rgba(240,179,80,.22); --mark-line #e0a84a; --flag #e6b85c; --flag-soft #352a12; --risk #ec6f6f; --idx-high #5d9ad6; --idx-med #35587a; --idx-low #26313b; --f0 #5cc0b2 with --f0-soft #14302c; --f1 #e39b4c with --f1-soft #3a2a18; --f2 #a88ae8 with --f2-soft #2a2140; --f3 #d0b04e with --f3-soft #332a10.
Stance chips (mono caps, 3px radius): Attack solid --f1 with --surface text; Contest solid --accent with --surface text; Defend --f3 on --f3-soft with a 1px --f3 border; Avoid --muted on --surface-2 with a 1px dashed --muted border. Ground call pills: Ours solid --f0 with --surface text; Theirs solid in the rival's colour with --surface text; Contested --accent-ink on --accent-soft with a 1px --accent border; Open dashed --muted outline. Overlap strip: seller only --f0, both --accent, rival only the rival's colour.
Usage pills: High --idx-high with --surface text, Medium --idx-med with --surface text, Low --idx-low with --ink text, none dashed --muted.
Fact highlight: background linear-gradient(transparent 58%, var(--mark) 58%), 1.5px bottom border in --mark-line, cursor help.
Type: title clamp(2.4rem, 6vw, 4.2rem), weight 800, font-stretch 72%. Tab headlines 1.75rem, weight 750. Eyebrows and chips: mono, 0.58 to 0.72rem, uppercase, letter-spacing 0.05 to 0.09em. Body 0.95rem, line-height 1.55, prose max 70 characters wide. Chips 3px radius; pills 10px; cards 6px radius with 1px rules; tables with mono uppercase headers on --surface-2 and horizontal scroll on small screens; respect prefers-reduced-motion.

=== FINAL CHECK BEFORE YOU PUBLISH ===
- Every firm resolved to the parent (or, for a rival named as a single product (e.g. Pellucid Edge), to its product and developer), with names as Draup writes them; substring matches (e.g. "Halvard Group Insurance") left out and noted.
- The seller-type decision states both numbers. Product counts use each firm's install filter as DEFINITIONS set it, and say which; no firm's own Generic row or misfiled flagship was dropped; band rows state their coverage.
- Every same-industry count used primary_verticals with a Draup vertical name that returned data; a derived vertical follows the live deal account when one is given.
- Any renamed firm is flagged; no firm resolved to an investor.
- Every ground call follows the call rule; every stance follows the stance order and its verdict line names the numbers; every theme rests on ground where the seller leads.
- Overlaps and other computed numbers are inferred_link rows; no tech_stacks "and" filter was used.
- Every {{id| marker resolves to a ledger row; every fact-stating sentence carries one; the claim check passes.
- Sensitive signals appear only as marked context and in avoid, never in a theme, track or the bottom line.
- No em or en dashes, no he, she, him, her or his, no emails, phones, social links or demographic fields, nothing invented.
```

## Chat version for ChatGPT and Microsoft 365 Copilot

A structured answer in the chat instead of an interactive page. Replace the `[bracketed]` parts in its INPUTS block.

```text
Act as my competitive analyst for a services or software deal. Use Draup for Sales for every fact. Don't use outside knowledge unless I ask, and label it if you do.

INPUTS (edit these)
- Competitor: [rival's website, or a product name, e.g. orvexsystems.com or Pellucid Edge]
- What I sell: [one line, e.g. SAP S/4HANA migration and managed services — skip if you ran the start-here prompt]
- Vertical (optional): [e.g. Automotive]
- Territory (optional): [HQ country in full, e.g. Germany; blank uses my saved territory]
- Where we lose to them (optional): [paste win/loss notes, e.g. lost on offshore price]
- Proof we can cite (optional): [e.g. halved SAP ticket backlog at Fabrikam Foods]

CONTEXT (optional)
Whole-firm totals flatter a big rival; what matters is my workloads (e.g. ERP Implementation). Implementers and resellers look like big users of a software rival; they're partners, not targets.

STEPS
1. Find [Competitor] by website and confirm the parent, not a subsidiary or brand; if unclear, ask me. Map What I sell to its 1–3 main workloads and say which. If I named a product, use its maker. If the rival sells mainly software (its products are on far more companies than it has engagements), follow the software branch in steps 3, 4 and 6 and say so.
2. Pull HQ, workforce, and latest fiscal-year revenue and growth (USD). Software rival: also its top 5 products by installs.
3. Pull its top 10 parent-company customers by active engagements in my workloads (primary industry [Vertical], HQ in [Territory], if given). Then, in one customer lookup without the provider filter, get those 10 accounts' total engagements in my workloads; share = rival ÷ total: Red 30%+ (entrenched), Amber 10–29%, Green under 10%. Software rival, instead: in one short company list (sorted by total_workforce), pull the 10 largest parent companies running [Competitor] products (primary industry [Vertical], HQ in [Territory], if given). Exclude IT services, consulting and outsourcing firms and say how many. For the top 5, check the whole stack for any [Competitor] product (usage, last seen): High = Red, Medium or new in 12 months = Amber, Low = Green. Not seen for 6 months = "fading".
4. Pull its top 8 workloads and top 3 delivery locations from the firm's summary. Software rival: skip delivery locations.
5. Search 180 days of news on them (deals, acquisitions, leadership); review 30+ items.
6. Pick the first account: the top-10 customer with the most engagements in my workloads where they rate Green or Amber. Pull its top 3 executives in the function closest to What I sell and its top 90-day news item. Software rival: the largest Amber or fading install whose executives sit at the parent.

OUTPUT
- Bottom line: 2 sentences — their strength in my workloads and where [What I sell] can win.
- Recommended next step: the first account, who to contact (name and title from step 6), what to do, and the dated fact. If none, say so.
- "Where they deliver my work" (top 10): Customer | Industry | Rival / all engagements in my workloads | Share | Rating. Green = under 10%.
- Software rival, instead: "Where they're installed" (top 10): Company | Industry | Workforce | Main product | Usage rating. Rows 6–10: "usage not checked".
- "How we win": 3 angles tied to facts above and [Proof we can cite]; one landmine where they're strongest.
- "Trap questions": 3 questions that expose their weak spots without naming them.
- "Objection to expect": their likely claim and a one-line, data-backed reply.
- Detail: what they win (workload, engagements); delivery hubs; recent moves (up to 6, dated, sourced, why it matters); "Where we lose" counters.
- Gaps: what Draup lacked, to ask in discovery.

RULES
- Never build an angle on catch-all workloads (Project/Programs Management, Account Management).
- Mark the card "Internal use" (customer lists are for targeting, not quoting); claim no results beyond [Proof we can cite].
- Software rival: installs are companies, not seats or spend; say "fading", never "dropped"; ignore Generic rows unless they are the only signal.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Date every fact. If Draup has no data, write "Not in Draup"; never fill gaps from memory. If a name returns nothing, retry once with Draup's spelling and say which worked.
- Engagements are "active engagements (Draup-derived)": activity estimates, not contracts or headcount.
- Quarter and year labels follow the company's fiscal calendar and can run ahead of the calendar year; say so when they do.
- News: the company must be the actor. Drop stock chatter, politics, charity, sponsorships, awards, passing mentions, look-alikes and re-dated stories; keep outages, breaches or inquiries only if they bear on What I sell. Flag conflicting or single-source figures as unverified.
- Never return a blank table: say what came back empty and use the fallback.
- People (professional information only): check each full title against the function; flag subsidiary or branch staff. To widen, pull the next page of 10 in the function once and look for Chief, EVP, CIO or 'Head of' titles. A C-level profile whose tenure or past employers don't fit the parent is "verify": keep them out of copy.
- Phone-first: Bottom line and next step first; up front at most 2 tables (5 columns, 10 rows); the rest under "Detail". About 450 words including tables; then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Bottom line and next step first: internal battlecard on [Competitor] for my company: top customers in my workloads rated Red/Amber/Green by its share (services rival) or its largest installs rated by usage (software rival), 180 days of moves, three ways we win, trap questions, first account.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer (page or chat version).

```text
Which of my target accounts already use [Competitor]? Check [Accounts], 5 at a time.
```

```text
Turn the ways we win and the landmine (trap) questions into a 90-second talk track for a discovery call.
```

```text
Build the same card for the services rival we meet second most, and compare the two side by side.
```

```text
Show [Competitor]'s engagement trend in my workloads at [Account].
```

## Tips for better results

- Draup holds no win/loss data. Paste references and case studies into SELLER PROOF; without them, reference names stay as fill-ins for you to confirm.
- Counts are deal records (services) or installs (product), never revenue or market share: a rival with hundreds of records firm-wide can be small in your industry.

## Related prompts

- [Deal win plan](../../prompts/08-deal-strategy/win-plan.md): Deal context, incumbents and rivals, the buying committee, win themes tied to stated priorities, proof points, risks and a 30-day action plan.
- [Incumbent and competitor map](../../prompts/09-competitive-intelligence/incumbent-competitor-map.md): Each provider's share of active engagements, a vendor-by-workload heat grid, a where-to-play chart, and the platforms in use.
- [A rival's footprint and your wedge](../../prompts/10-outsourcing-and-services/competitor-at-account.md): How deep a rival services firm is at the account (or, if it's absent, who really is), how it delivers, and the workloads where it's weakest: your wedge, with a named buyer and a dated why-now.
- [Is a competitor installed?](../../prompts/03-tech-stack-and-displacement/competitor-installed.md): Whether a named competitor is really installed (High or Medium usage), where it sits, any overlapping product or one the account owns, the priorities that could trigger a switch, and three bullets on how to win.
- [Profile a services firm, rival or partner](../../prompts/10-outsourcing-and-services/competitor-profile.md): A services firm's size, top customers, workloads and delivery hubs in your segment, ending in how to out-position it (rival) or where to team with it (partner), and a named person to act on.
- [Target list: companies running a competitor](../../prompts/03-tech-stack-and-displacement/displacement-list.md): A true count and a ranked list of parent companies in your industry and territory whose stack includes a competitor's products, with usage checked for the top 10 (only High or Medium counted), distributors and inactive names flagged, and a named person at the top account.

<details>
<summary>Under the hood: Draup tools this prompt typically uses</summary>

`accounts_hiring_demand_category_v3`, `accounts_hiring_summary_v3`, `accounts_hiring_timeline_v3`, `accounts_private_financials_v3`, `build_company_filters_v3`, `get_account_details_v3`, `get_account_financials_v3`, `get_account_id`, `get_account_key_solution_offerings_v3`, `get_account_priorities_v3`, `get_account_signals_v3`, `get_account_tech_stack_products_v3`, `get_deals_customer_v3`, `get_deals_landing_data`, `get_deals_service_provider_location_v3`, `get_deals_service_provider_v3`, `get_deals_workloads_v3`, `get_outsourcing_engagement_details_v3`, `get_outsourcing_summary_v3`, `get_product_competitors`, `get_tech_stack_product_data`, `get_tech_stack_trend_v3`, `get_universe_companies_count_v3`, `get_universe_companies_v3`, `talent_demand_visualize_core_skills_v3`, `talent_demand_visualize_location_v3`

Status: **tested live**. Prompt id: `compete-competitor-battlecard`.

</details>

---

[Back to Competitive intelligence](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-team-and-stage) · [Playbooks](../../playbooks/README.md) · [Glossary](../../guides/glossary.md)
