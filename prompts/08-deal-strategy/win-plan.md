[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-team-and-stage) · [Playbooks](../../playbooks/README.md) · [Glossary](../../guides/glossary.md)

# Deal win plan

> **Deal context, incumbents and rivals, the buying committee, win themes tied to stated priorities, proof points, risks and a 30-day action plan.**

| Use it when | Team and stage | Format | Seller type | Time | Draup data |
|---|---|---|---|---|---|
| How do we win this specific pursuit? Pulls the pursuit into one plan with win themes, proof points and the next 30 days of actions. | Sales › Proposal & close | Interactive page + chat version | Everyone | 70–120 Draup calls | Company profile & financials, IT & R&D spend, Business priorities, Signals & news, Earnings-call transcripts, Hiring, talent & locations, Outsourcing & workloads, Executives & moves |

**What it produces:** an interactive win plan for one pursuit: your company, one account, one opportunity. It answers one question: "How do we win this specific deal?" The masthead shows the seller, the account and the scope, a two-sentence thesis and six headline numbers over a small deal-field graphic. Tabs then walk through a plan on a page (our position, the thesis, three win themes, the top risks, the next five actions, a MEDDPICC strip and a Copy plan button), why this deal and why now, the field (who holds the scope today and who will bid), the buying committee, win themes and proof, MEDDPICC, a risk register, a 30-day plan and a fact ledger. A Method & gaps tab sits at the end and says what came from Draup and what from your deal notes. Every number about the account, the seller or a rival traces to a Draup record or to your notes and is highlighted on the page. Nothing is sent to anyone.

**Where it sits:** Sales, Proposal & close, after the [**Incumbent and competitor map**](../../prompts/09-competitive-intelligence/incumbent-competitor-map.md) (who serves the account), the [**Competitor battlecard**](../../prompts/09-competitive-intelligence/competitor-battlecard.md) (how you compare with rivals) and the [**Buying committee map**](../../prompts/02-buyers-and-stakeholders/buying-committee-map.md) (who decides). The Deal win plan is narrower and later than all three: one account, one opportunity, and the next 30 days. If you have already run any of them in the same chat, Claude reuses what they found instead of pulling it again.

**Built for your kind of seller:** Claude works out whether you sell services (for example an IT services or engineering firm) or products (for example a security software vendor), and builds the plan to match.
- **Services sellers:** the field is providers by active engagements in the scope workloads at the account, the leader in each workload, and deal records with the account. Proof is your deal records with the account's same-industry peers in the scope workloads.
- **Product sellers:** the field is the account's tech stack in the scope categories, with Draup's usage index and first and last evidence, and the service providers who run that area. Proof is your install base among same-industry peers, with named peers and their usage index.

**What you need:** Claude (Opus or Sonnet) with artifacts turned on, and the Draup for Sales connector added and signed in. Web search is not needed: the plan uses Draup data and what you paste.

**How to use it:**
1. Copy the prompt below into a new Claude chat.
2. Fill in the INPUTS (edit these) block. SELLER, ACCOUNT and OPPORTUNITY SCOPE are required. Leave any other line blank and Claude works it out from Draup; leave RUN DATE blank and Claude uses today's date.
3. Send it. A run makes about 70 to 120 Draup calls, more for a product seller. Claude builds the page as an artifact you can share or download.
4. Optional, and it makes the plan much sharper: paste your DEAL NOTES from the CRM (stage, close date, value, decision process, success metrics, contacts and their stance, paper process). Draup cannot see your CRM, so without notes Metrics and Paper process show as gaps with the questions to ask. Everything from notes is marked Seller input.
5. Optional: SELLER PROOF (references and case studies you may name). Without it, proof comes from Draup records only and reference names stay as fill-ins.
6. Before you use it: read the plan, check the Method & gaps tab, and confirm the position, roles, themes and plan steps with your account team. They are Claude's reading of the data, marked as such.

**Works in:** Claude only for the full prompt: it builds an interactive page as a Claude artifact, so turn artifacts on. For ChatGPT or Microsoft 365 Copilot, use the chat version below. The quick version works in any AI. [Jump to the chat version](#chat-version-for-chatgpt-and-microsoft-365-copilot).

## 1. Fill in

Edit these lines in the prompt's INPUTS block. Lines marked (optional) can be left blank; Claude works them out from Draup.

| Input | What to enter |
|---|---|
| `SELLER (your company)` | Your company name or website |
| `ACCOUNT` | One account, name or website |
| `OPPORTUNITY SCOPE` | What you are pursuing, in your own words, e.g. "Digital commerce and data platform engineering" or "Zero trust: replace remote-access VPN" |
| `KNOWN RIVALS (optional, up to three)` | Company names. Blank = the top incumbents in the scope, found from Draup. |
| `DEAL NOTES (optional)` | Paste from the CRM: stage, close date, value, decision process, success metrics, contacts and their stance, paper process. Blank = "Not given". |
| `SELLER TYPE (optional)` | Services / Product. Blank = decided from Draup. |
| `SELLER PROOF (optional)` | References, case studies with outcomes, customers you may name. Blank = "Not given: reference names are fill-ins for the seller to confirm". |
| `RUN DATE (optional)` | Blank = today's date |

The chat version also asks for:

| Placeholder | What to enter |
|---|---|
| `[What I sell]` | data platform modernisation services |
| `[Target close]` | end of March (default: 90 days from today) |

## 2. Copy the prompt (Claude)

Copy it with the button in the box's top-right corner, fill in the INPUTS block, and paste into a new Claude chat with artifacts on and Draup for Sales connected.

```text
You are a deal strategist building a win plan for one pursuit: the SELLER trying to win the OPPORTUNITY SCOPE at one ACCOUNT. Use only Draup data (Draup for Sales MCP connector) and the optional inputs below: no web search, no outside knowledge. Work through every phase, collect the results into ONE JSON data block, check it, then render ONE self-contained HTML page (an artifact where supported) that follows the page spec and design system exactly. Nothing is sent to anyone.

INPUTS (edit these)
- SELLER (your company): [Your company name or website]
- ACCOUNT: [One account, name or website]
- OPPORTUNITY SCOPE: [What you are pursuing, in your own words, e.g. "Digital commerce and data platform engineering" or "Zero trust: replace remote-access VPN"]
- KNOWN RIVALS (optional, up to three): [Company names. Blank = the top incumbents in the scope, chosen in Phase 3.]
- DEAL NOTES (optional): [Paste from the CRM: stage, close date, value, decision process, success metrics, contacts and their stance, paper process. Blank = "Not given".]
- SELLER TYPE (optional): [Services / Product. Blank = decided from Draup.]
- SELLER PROOF (optional): [References, case studies with outcomes, customers you may name. Blank = "Not given: reference names are fill-ins for the seller to confirm".]
- RUN DATE (optional): [Blank = today's date]

RUN DATE AND TOOL NAMES: if RUN DATE is blank or still shows the placeholder, use today's date. This prompt names Draup for Sales connector tools as they are listed at the time of writing. Connector versions can name a tool a little differently (with or without a _v3 ending, or with the words in another order, e.g. deals_get_landing_data and get_deals_landing_data). If a named tool is not in your connector, use the tool whose name and description return the same data, and add one line to the page's method notes (or its gaps list, if the page has no method notes) saying which tool you used instead. If no tool returns that data, say so on the page and carry on. Some Draup tools always read up to today whatever dates you pass (hiring timelines, tech stack trends): if RUN DATE is in the past, say so on the page.

=== DEFINITIONS (use these everywhere) ===
- Fact: one statement about the account, the seller or a rival that equals what a Draup record says, or what DEAL NOTES or SELLER PROOF say, with its tool (or "deal notes"), record and as-of date, on one ledger row. Status: draup (Draup says it), inferred_link (your reading or a number you computed from Draup facts, e.g. a sum or a peer switch read from evidence dates; always worded as a reading), seller_input (from DEAL NOTES or SELLER PROOF, never Draup). Ledger ids: f1, f2... for Draup and inferred rows, n1, n2... for seller_input rows.
- Fact marker: in prose fields, {{f3|the words that state fact f3}} highlights words backed by ledger row f3, [[fill_in_token]] (lowercase, underscores) marks what the seller must supply, **bold** is emphasis. Every marker id must exist on the ledger.
- Firms: the seller and each rival in meta.firms, each with key ("s" for the seller, "r1", "r2", "r3" for rivals in order), name (as Draup writes it), short (12 characters or fewer), id. Per-firm values use these keys (colours --f0 to --f3 in this order); other providers are plain names with firm null.
- Seller type: two numbers, the seller's deal records as a service provider (get_deals_service_provider_v3) and the accounts_using of its top named product (get_account_key_solution_offerings_v3, skipping any "(Generic Product)" row; check with get_tech_stack_product_data that the developer is the seller). Services = 1,000 or more deal records and at least five times the top product's accounts. Product = the top product on 1,000 or more accounts and fewer than 1,000 deal records. Otherwise the larger side, saying so. An empty object from the deal-records call means 0 deal records. Key solution offerings empty: the product side is 0; decide on the deal records and say in seller_type_reason that Draup lists no products (do not hunt for a product arm). Hybrid (both sides 1,000 or more): take the side the OPPORTUNITY SCOPE describes (engineering, consulting or managed services = services; licences or a platform = product) and say so. A SELLER TYPE input overrides (seller_type_given true); still record both numbers in meta.seller_type_reason. Rivals take the seller's type.
- Scope map: OPPORTUNITY SCOPE in Draup terms. Services: 3 to 7 Draup workloads (as Draup writes them, e.g. "Data Engineering"). Product: 3 to 5 groups of tech-stack sub-categories, each named in buyer words (e.g. "Remote access and ZTNA": Zero Trust Networking, VPN, Software-Defined Perimeter), plus at most one "adjacent" group (e.g. identity, endpoint) that shapes integration but is not the scope. meta.scope_map: one row each {name, kind "workload" or "category", note naming the Draup terms}. The mapping is one inferred_link ledger row.
- Draup misfiles products: a firewall or CASB may sit under SIEM, a VPN client under Endpoint Management. A sub-category can also mix uses (Help Desk Software holds both employee and customer service desks); say in the row note that Draup does not say which. So for a product seller read the account's stack product by product (Phase 3), never by category counts, and say so once in a field gap.
- Usage index (product): Draup's evidence strength for a product at a company, High, Medium, Low or none; not a contract, seat count or spend. Not currently evidenced: a row with no index whose last evidence is more than six months before RUN DATE. Lapsed: not currently evidenced, with last evidence inside the 24 months before RUN DATE.
- Active engagement (services): one row in get_outsourcing_engagement_details_v3 for a provider at the account. Deal record: one Draup deal record between a provider and a customer. Counts are records, never contract value, wallet share or win rate (say so once on the field tab); Draup has no win/loss data.
- Position (our call, inferred; apply in order and write the rule in meta.position.rule):
  Services: Front-runner = the seller is a top-three provider by active engagements in the scope workloads (summed across them); Contender = the seller has engagements in a scope workload but is not top three; Challenger = the seller has engagements at the account outside the scope; Outsider = no Draup-visible engagements at the account (a new logo).
  Product: Front-runner = a seller product in a scope group carries High or Medium; Contender = its best current scope product is Low; Challenger = no current seller product in the scope groups, but seller products are present outside them or a scope product is lapsed; Outsider = no seller product on record at the account. A "(Generic Product)" row is platform-wide evidence, not a scope product: show it in the stack with that note, never count it for the position.
  meta.position.line: two sentences with markers, the facts the call rests on and the opening.
- Rivals: KNOWN RIVALS when given (rivals_given true). A rival's business line may sit under a sister or carved-out developer (e.g. "Orvex Service Cloud, Inc." beside "Orvex Systems, Inc."): read the developer on the rival's scope products (Phase 0 step 4), include every such developer in the sweeps, tag their rows to the rival, and say so in a method gap. Blank (rivals_given false): services, the top three providers by active engagements in the scope workloads, leaving out the seller and, for a technology scope, plain advertising or media agencies; product, the developers of the account's highest-index products in the scope groups (other than the seller), at most three. Say how in meta.resolution.
- Committee role (our reading from title and remit, never a Draup label): economic (owns the budget the deal spends: usually the CIO, CDO or business-line head for services, the CISO or CIO for security, the owner of the category for other products), decision (the senior technical decision maker for the scope), champion (a candidate who gains most if the seller wins; always "candidate" until notes confirm), influencer (evaluators and owners of what the scope touches), gatekeeper (procurement, supplier management, architecture or transformation offices). New in seat: in the current role 12 months or less before RUN DATE.
- MEDDPICC element states: draup (Draup alone answers it), notes (DEAL NOTES answer it), partly (pointers only, or one source covers part), gap (neither; the card says what to ask). Metrics and Paper process can only be notes or gap. Never fill an element by guess.
- Sensitive signal: layoffs, plant or store closures, breaches, outages, lawsuits, regulatory action, executive exits (retirements included), share-price falls, lowered guidance or a reported decline in earnings or margin, the account's own divestments, unit sales or market exits, take-private or ownership changes of a rival, and any deal the seller lost to a rival (it may sit on the rival card as Draup's signal, never in the pitch). Marked sensitive and shown only as context (hollow, "do not raise") and evidence for a risk; never in a theme, the thesis or a plan step, never raised with the buyer, always listed under avoid.
- Severity (risks, our call): High = it could end the deal or the seller cannot act on it alone; Medium = it slows the deal or weakens a theme; Low = worth watching.

=== THE STORY AND THE TABS ===
| # | Tab (#id) | Question | Main visual |
| 1 | Plan on a page (#plan) | How do we win this deal? | Position call, thesis, three themes, top three risks, next five actions, MEDDPICC strip, Copy plan |
| 2 | Why this deal, why now (#why) | Why would the account buy, and why now? | Stat tiles, scope map, stated priorities, call quotes, signals, hiring bars |
| 3 | The field (#field) | Who holds the scope, and who will bid? | Services: provider bars, leader per workload, deal records; product: stack by group with usage pills; rival cards; our position |
| 4 | Buying committee (#committee) | Who decides, and what does each need? | Five role columns, then a card per person |
| 5 | Win themes and proof (#themes) | Why us, in the account's words? | Three theme cards, proof cards |
| 6 | MEDDPICC (#meddpicc) | What do we know, and what do we ask? | Eight cards with coverage state |
| 7 | Risks (#risks) | What could lose it? | Risk register sorted by severity |
| 8 | 30-day plan (#plan30) | What do we do next? | Four week columns, then Do not |
| 9 | Fact ledger (#ledger) | Can I trust it? | Claim check and every fact |
| ref | Method & gaps (#method) | How was it built? | Inputs, deal notes as given, seller-type decision, scope map, position rule, calls, gaps |
Never drop a tab. A tab with thin data keeps its place and says what Draup did not return.

=== PHASE 0: RESOLVE AND CLASSIFY ===
1. get_account_id {"type":"universe","search_key":"<name>"} for SELLER, ACCOUNT and each known rival. When KNOWN RIVALS is blank, run steps 1 and 2 for the rivals in Phase 3, once they are chosen. Keep the operating company, never an investor or private equity owner. If the returned name differs beyond a legal suffix or a web-domain form, confirm it from the firm's description; if that is silent, say in a method gap that the match is unconfirmed. If nothing comes back, retry once with the legal name or the website domain. Every later service_providers, customers, vendor_accounts, companies and developer filter uses the exact names Draup returns (developer filters take the developer as Draup writes it on stack rows, e.g. "Corvane Software, Inc.", quoted whole, comma included).
2. get_account_details_v3 {"id":<id>} for every firm and the account: primary vertical, sub-vertical, HQ, workforce, public or private.
3. Seller type: get_deals_service_provider_v3 {"response_data":{"service_providers":{"OR":["<seller exact name>"]}},"pagination":{"limit":5,"offset":0}} (use only the row whose name equals the seller's exact name; the filter also matches names that contain the word, e.g. "Inspiring Northwind") and get_account_key_solution_offerings_v3 {"id":<seller id>}. Apply the rule in DEFINITIONS.
4. Product sellers: find the scope products' ids with get_account_key_solution_offerings_v3 {"id":<firm id>} for the seller and each rival. When a rival's scope product is missing from its list, run get_account_id for "<rival> <product line>" (e.g. "Orvex Service Cloud") and read that firm's offerings; treat it as a sister developer (DEFINITIONS, Rivals). Then get_tech_stack_product_data {"id":<tech_stack_product_id>} for each: sub-category and developer; the sub-categories give the scope groups Phase 3 filters the stack by.
5. Scope map (DEFINITIONS). Services: start from the account's own workload pools, get_deals_workloads_v3 {"response_data":{"customers":{"OR":["<account exact name>"]}},"pagination":{"limit":100,"offset":0}} (page with offset while a full page comes back; a scope workload often sits low), and pick the 3 to 7 workloads that match the scope words; name scope words with no Draup workload in a method gap.

=== PHASE 1: THE ACCOUNT ===
1. get_account_financials_v3 {"id":<account id>}: latest revenue, its year, growth, currency as Draup gives it.
2. accounts_financials_revenue_by_it_spend_v3 {"id":<account id>}: IT spend and its growth where held (a Draup model, never a budget line; say so in the note).
3. why.stats: four tiles [value, label, note with a marker]: revenue, IT spend (or employees when no IT spend), the newest growth or performance figure the account has stated on a call (from Phase 2 step 2; when the calls give none, the workforce from Phase 0 step 2 unless tile 2 already shows it, else the count of priorities the scope answers; never a second revenue tile), and postings in the scope (Phase 2 step 4).
4. why.scope: one or two marked sentences: the account's size and direction, and whether any stated priority is about the scope.

=== PHASE 2: WHY THIS DEAL, WHY NOW ===
1. Priorities. Services: get_account_priorities_v3 {"id":<account id>,"response_data":{"workloads":{"OR":[<scope workloads>]}},"pagination":{"limit":15,"offset":0}}. Product, or services when that returns under three: the same with {"business_functions":{"OR":["IT"]}}, limit 15, then once with no filter, limit 15. Read each description before keeping it: the workload filter returns misfiled priorities (office leases under an IT workload): drop those, and never read top_service_providers as a link between a firm and the scope. source_type is a list (["Transcript"] or ["Signal"]); the quarter is in source_quarter (null on Signal rows), the date in source_publication_date (YYYY-MM). Keep up to five that the scope answers or can ride on: {title (with a marker on a ledger row naming the priority id), source ("Transcript <source_quarter>" or "Signal <source_publication_date>"), date (source_publication_date on Signal rows; null on Transcript rows), note (one plain line on what it says), scope_fit (a short label: "Direct", or "Hook: <how the scope rides on it>", or "Adjacent: ...")}. Order them Direct, Hook, Adjacent. A priority about the account's customers (e.g. vehicle-owner self-service) is never Direct for an employee-facing scope. Transcript quarters are often fiscal labels that can look a year ahead: keep the label and say so once in a why gap. Note any firm named in top_service_providers. When no priority is about the scope, say so in why.scope and a why gap, and let the themes ride on business priorities.
2. Call quotes: account_transcripts_v3 {"id":<account id>} often returns nothing; get_transcripts_copilot_data {"account_id":<account id>,"query":"<the scope in plain words plus the account's stated growth themes>"} is the reliable source. Call it once with the scope in plain words; a second time (investment, cost and technology) only when the first returns nothing or more than one quarter (with a single quarter the chunk set is fixed and a second query returns the same chunks). Keep three to five verbatim lines (exact words, trimmed with "..." only at the ends), each tied to a ledger row: {text, who (the speaker's name as the transcript gives it, with the role only when it is given; leave out a line with no speaker label), when ("Q3 2026"), fact (the ledger id)}. Never paraphrase inside quote marks, and anywhere in prose never add a role the transcript did not give. When the calls never mention the scope, say so in a why gap.
3. Signals: get_account_signals_v3 {"id":<account id>,"filters":{"date_captured":{"min":"<RUN DATE minus 12 months, MM-DD-YYYY>","max":"<RUN DATE, MM-DD-YYYY>"}},"response_data":{"categories":{"or":["Deals and Partnerships","Mergers and Acquisitions","Center Setup and Expansion","Executive Movement","Layoff","New Product Development and Product Launch"]}},"pagination":{"limit":50,"offset":0}}. Leave out New Product Development and Product Launch for a retailer, consumer brand or automaker. While 50 come back, page with max = the oldest date returned, up to four pages; if that does not reach 12 months, say how far back it reached in a why gap, and run one more 12-month call with only Executive Movement and Mergers and Acquisitions, limit 25. Drop duplicates by title, items about other organisations or places with a similar name (e.g. an agency called "Brantmoor & Partners" for Brantmoor Motors, a stadium or event carrying the account's name, or people who share it, such as politicians called Brantmoor; count the drops in a why gap) and items about the account only in passing. An item naming the seller or a rival is a footprint fact only when the account itself is the counterparty. A misfiled item (a pay rise under Layoff) gets the type that fits, noted in the why gap. why.signals: 8 to 25 items {date YYYY-MM-DD, title (your short words), type (Draup's category), sensitive, why (a short line on how it bears on the deal, e.g. "A new site to connect"; "" when it is context only)}.
4. Hiring in the scope. Services: accounts_hiring_timeline_v3 {"id":<account id>,"filters":{},"response_data":{"workloads":{"or":[<scope workloads>]},"multiple_locations":{"or":["global"]}}}; always run accounts_hiring_demand_category_v3 {"id":<account id>,"filter_name":"workloads","demand_type":"All","response_data":{"business_functions":{"or":["IT"]},"multiple_locations":{"or":["global"]}},"pagination":{"limit":20,"offset":0}} once (Draup's trend label per workload); when the workload filter plainly catches non-technical roles (store, marketing), say so in the note and give its IT-function count as a separate labelled number. Product: talent_demand_visualize_job_post_ym_v3 {"response_data":{"companies":{"or":["<account exact name>"]},"workloads":{"or":["<the scope's Draup workload, e.g. Cybersecurity>"]}},"filters":{"job_post_date":{"min":"<RUN DATE minus 12 months>","max":"<RUN DATE>"}}} and talent_demand_visualize_digital_products_v3 with the same filters (do postings name the seller's or rivals' products?). When the workload filter plainly catches roles outside the scope (vehicle engineering, store staff), run both again with the workload filter replaced by "keywords":{"or":[<the seller's and rivals' full scope product names, never a bare vendor name, plus the scope's acronym, e.g. "ITSM">]} in response_data. Call the result "postings that name these tools", not scope headcount, in the title and note. why.hiring: {title, note (with a marker: the total, any peak, any named products), months (YYYY-MM, oldest first), series (counts, null for a month Draup returned nothing for), partial (true when the last month is RUN DATE's own, partial month), partial_first (true when the first month starts after its 1st; or drop that month)}. Trend labels the tool adds ("Declining") are Draup's; quote them as such or leave them out.
5. why.read: two or three marked lines: what makes the timing live. why.used: the ledger ids used.

=== PHASE 3: THE FIELD ===
Services:
1. get_outsourcing_summary_v3 {"id":<account id>}: partners, active engagements.
2. get_outsourcing_engagement_details_v3 {"id":<account id>,"response_data":{"workloads":{"OR":[<scope workloads>]}},"pagination":{"limit":25,"offset":0,"sortArray":[{"sortBy":"active_workflows_count","sortType":"DESC"},{"sortBy":"vendor_account","sortType":"ASC"}]}}: providers in the scope by active engagements. Page with offset until total_count (providers in scope) is reached; the engagement total is the sum over every page. field.providers: {title, note (total providers and engagements in scope; counts are engagements, not value), unit "engagements", rows: the top 12 plus any firm below them, {name, firm (key or null), v, lab, sub (the provider's workload mix, Draup's percentages of its engagements written with "%", and its relationship type)}}. outsourcing_size is modelled (ten times the engagement count): never use it. A seller with none gets a 0 row "none on record" at the foot.
3. Once per scope workload, the same call with that one workload, limit 5: field.by_workload.rows {workload ("<name> (N vendors)"), leaders [[name, engagements, firm key or null]], us (a short reading: "Held: <leader> N", "Contested: <leader> N, <next> N", "Open: no vendor above two", adding "us N" when the seller is there)}. Open = no provider has more than two engagements; Held = the leader has more than two and at least twice the next provider's count; Contested = otherwise. Call out every Open workload (usually the opening).
4. The same call with {"vendor_accounts":{"OR":[<seller and rivals exact names>]}} and no workload filter: every firm's engagements at the account, relationship type and workload mix (a firm absent there has 0; say so). This decides the position.
5. get_deals_service_provider_v3 {"response_data":{"customers":{"OR":["<account exact name>"]}},"pagination":{"limit":20,"offset":0}}: deal records with the account as customer, all providers. field.deals: {title, note, rows [{name, firm, v, lab}]}. Deal records often mirror engagements: say so in the note, never present them as independent evidence.
Product:
1. get_account_tech_stack_products_v3 {"id":<account id>,"response_data":{"tech_stack_sub_categories":{"or":[<the scope groups' sub-categories from Phase 0 step 4>]}},"pagination":{"limit":50,"offset":0}}, paging by 50 while a full page comes back. Use the workload filter only when the scope sits in one workload (e.g. Cybersecurity); otherwise it returns mostly off-scope rows. Then a developer sweep: the same call with "tech_stack_developer_companies":{"or":[<seller and rival developers>]} and no workload filter, to catch firm products filed elsewhere, including Generic rows. When a scope group's sub-categories return no rows at the account, run the same call once for the account's largest same-vertical peer (get_universe_companies_v3 with the vertical, sorted by total_workforce, limit 5); if the peer has rows, the absence is real: say so in a field gap and the stack note.
2. field.stack: one group per scope group, in the scope map's order, plus the adjacent group last, each with up to eight items {name, dev (developer short name), firm (key, or leave out), index (High|Medium|Low|null), first, last (YYYY-MM-DD), note (a few words: "The incumbent VPN client", "Ours: not currently evidenced", "Filed under SIEM in Draup")}: firm products first, then by index. Mark every seller row that is lapsed or not currently evidenced in its note. field.stack_title, field.stack_note (with a marker: what is absent).
3. Who runs the area: get_outsourcing_engagement_details_v3 {"id":<account id>,"response_data":{"workloads":{"OR":[<the scope's IT workloads, always with Infrastructure Management System; never business workloads such as Customer Service & Support, which bring in consumer contact centres>]}},"pagination":{"limit":10,"offset":0,"sortArray":[{"sortBy":"active_workflows_count","sortType":"DESC"}]}}. field.msp: {title, note, rows [{name, v, lab, sub (relationship type; with a single workload filter the mix is always 100%, so give the relationship type only)}]}. These run the work; context, never linked to a product.
Both:
6. Rival signals: get_account_signals_v3 for each rival (and the seller), 6 months to RUN DATE, categories Deals and Partnerships, Mergers and Acquisitions, New Product Development and Product Launch, Executive Movement, limit 25, with "keywords":{"or":[<the account's name, its vertical in plain words and two or three scope words>]} in response_data (unfiltered, a large firm's 25 are mostly sponsorships and events). Keep items that bear on the scope. A pending acquisition, ownership change, carve-out or stake sale of a rival is sensitive (see DEFINITIONS) and never used in its play; one of the seller itself is a risk the seller answers only with its own published material, never speculating (under avoid). Either way, state only what the headline says (announced, agreed, "subject to approvals" when it says so), who buys what, never as done.
7. field.rivals: one card per rival {firm, name, footprint (here, with markers), play (its likely play, one or two sentences, marked as our reading), edge (where it is strong, with markers), counter (how the seller counters, one or two sentences)}. Never disparage a rival beyond what a Draup record says.
8. field.us: {title ("<Seller> at <account> today"), line (with markers: the seller's footprint and the position)}. field.read: two or three lines with markers. meta.field_nodes: one per firm {firm, v (the number the position rests on: services, scope engagements; product, the firm's best scope index as High 3, Medium 2, Low 1, lapsed 0.5, none 0), lab (a few words with the unit, drawn beside the node: "21 engagements", "Corvane Flow High", "none at <account>")}.

=== PHASE 4: BUYING COMMITTEE ===
1. Start with accounts_executives_key_executives_v3 {"id":"<account id>","filters":{"business_functions":["IT"]},"pagination":{"limit":25,"offset":0}} (it may ignore a level or function filter; read titles yourself) and step 2's movement rows, which usually hold the global technology leaders. Then recruitment_get_executives {"response_data":{"companies":{"or":["<account exact name>"]},"job_titles":{"or":[<specific titles the scope implies, e.g. "Chief Information Officer","Chief Technology Officer","Head of Global Technology","Chief Digital Officer","Chief Data Officer","Chief Information Security Officer","Head of Infrastructure","Head of Cloud","VP E-Commerce","Head of Network">]}},"pagination":{"limit":25,"offset":0}}. Every list stops at 25 of hundreds and a broad level filter returns regional CEOs and foundation heads: narrow by title rather than paging broad lists. Run the title search once more with gatekeeper titles ("Head of Global Procurement","Head of Sourcing","Vendor Management","Chief Architect","Head of Enterprise Architecture","CFO Technology"), which rarely show up otherwise.
2. get_account_executive_movement {"id":<account id>,"filters":{"workloads":[<scope workloads>]}} (a plain list): joiners and leavers in the scope. When it returns two rows or fewer (an empty object counts as none), run it once with no workload filter and keep the technology roles. Drop people the experiences show were never at the account. On an exit row, executive_title is the new role elsewhere; read the role the person left from experiences.
3. Pick 8 to 16 people whose remit the scope touches, covering every role in DEFINITIONS where Draup has someone. Verify each with recruitment_get_executive_experience_v3 {"id":<executive id>}: current title and start month at the account; drop anyone whose newest role is elsewhere. A role at a company the account acquired counts as the account. The order field is not chronological: sort by start date; month and year only (day values are not real). A senior title (CIO, Group CIO) with no unit name but a country location outside the HQ country and fewer than three experience rows is unverified for company-wide scope: leave it out and say so in a gap. Key-executive and search results mix in subsidiaries and units (a captive finance arm, country businesses): read raw_account_name; a title held at a unit is that unit's role only (say so in short_title), and unit officers stay out, and are never the economic or decision role for the whole account, unless the scope sits in that unit. An unverified person stays only when a key-executive or movement row shows the current role, with a committee gap.
When DEAL NOTES name a role Draup has no one in (procurement, say), keep the notes' role: name it in a committee gap and committee.read, set the MEDDPICC element it feeds to partly, and give the plan a step to find the person (whom may hold a [[fill_in]] such as [[procurement_contact]]). Never stand someone else in for the missing role without saying it is our reading. When a sensitive exit left the role empty, the plan step names the role, never the exit. A leader located outside the account's HQ country with no unit name: give the location in short_title and never the economic or decision role.
4. Leaders named in signals or transcripts but missing from Draup people data: try one name search (recruitment_get_executives with "executive_names"); if only namesakes return, leave them out and name the missing roles (not the people) in a committee gap. When no one holds the role the scope usually reports to (e.g. no CISO for a security deal), say so in committee.read and a gap.
5. committee.people: {name, title (as Draup gives it), short_title (40 characters or fewer), role, function, since (YYYY-MM), prior (one short phrase from experience data, or leave out), remit (a few words), needs (one sentence: what they need from this deal, tied to a priority with a marker where possible), angle (one sentence: what to bring them), flags (["New in seat"], ["Returning"] when they rejoined, or [])}. Month and year only. committee.read: two or three lines with markers.

=== PHASE 5: PROOF ===
Services:
1. get_deals_customer_v3 {"response_data":{"service_providers":{"OR":["<seller exact name>"]},"primary_verticals":{"OR":["<account primary vertical>"]},"workloads":{"OR":[<scope workloads>]}},"pagination":{"limit":30,"offset":0}}: the seller's customers in the account's vertical in the scope workloads. Vertical tags include outliers (a health insurer under Retail): drop customers that are plainly a different business and say so in a themes gap.
2. Choose peers from Draup, never from names: get_account_details_v3 for up to eight candidates; keep those that share at least one Draup sub-vertical with the account, ranked by how many they share. When sub-verticals and description disagree, follow the sub-verticals, with a themes gap. For the three to five closest, get_deals_workloads_v3 {"response_data":{"service_providers":{"OR":["<seller>"]},"customers":{"OR":["<peer exact name>"]}},"pagination":{"limit":10,"offset":0}}: the workload mix behind each.
3. The same customer call for each rival, limit 15: rival proof, for the rival cards.
Product:
1. get_universe_companies_count_v3 {"view_name":"About Company","pagination":{"limit":10,"offset":0},"response_data":{"primary_verticals":{"or":["<account primary vertical>"]},"tech_stacks":{"or":[<the seller's scope products>]}}} for each scope product, and with "tech_stack_developer_companies":{"or":["<seller developer>"]} for any seller product; the same for each rival's scope products. Run each count twice, across the vertical and with "filters":{"employee_count":{"min":<the highest of 1000, 10000, 50000, 100000 at or below the account's workforce>}}; the size-matched count is the headline (small companies swamp vertical counts). Say whether the account itself is in the count. A vertical name that returns 0 may be wrong: run build_company_filters_v3 {"current_input":"<the vertical in plain words>"} once and use the name it returns.
2. get_universe_companies_v3 with the same filter and "pagination":{"limit":20,"offset":0,"sortBy":"total_workforce","sortType":"DESC nulls last"}: the largest peers running the seller's scope product. For four to six peers closest to the account, get_account_tech_stack_products_v3 {"id":<peer id>,"response_data":{"tech_stack_sub_categories":{"or":[<the core scope group's sub-categories>]}},"pagination":{"limit":50,"offset":0}}, paging by 50 while a full page comes back (rows sort by sub-category, so scope rows can sit on page 2): the usage index and dates of each firm's products there. A peer that runs a rival's scope product too is "contested": keep it only with that word. Services: a peer that also appears in a rival's customer list (step 3) is "contested" in sub, with the rival's count on the ledger. A switch at a peer (one firm's evidence ends as the other's starts) is inferred_link, worded as a reading.
Both:
4. themes.proof: three to five cards {name, sub (one line: the peer's business, "closest peer", "contested"), v (number), lab (services: "N scope records", the peer's deal records with the seller in the scope workloads, or "N of M records" only when M is the peer's deal records with the seller across all workloads from step 2; product: the usage index, High, Medium or Low), lines (one or two marked lines)}. Unless SELLER PROOF names customers that may be named, add one themes gap and keep [[reference]] style fill-ins where the seller would name them to a buyer. SELLER PROOF adds cards whose facts are seller_input rows. Outcomes, quotes and case-study numbers come only from SELLER PROOF.

=== PHASE 6: THE PLAN ===
1. DEAL NOTES: when given, split them into seller_input ledger rows (n1...), one per fact used (stage and close date, metrics, decision process, paper process, pain, contacts). Put the notes as pasted into meta.deal_notes, notes_given true, and notes_label "Deal notes as pasted by the seller. Seller input, not Draup data." When blank, notes_given false, deal_notes "", and notes_label "Not given".
2. Position: apply the rule (DEFINITIONS) to Phase 3; meta.position {call, rule, line}.
3. Themes: themes.items, exactly three when the data allows, each {title (a few plain words), line (one or two sentences with markers), priority (the stated priority it answers, with a marker and its source in brackets), why_us (one or two sentences: why the seller over the field, with markers), proof (two or three short marked items), lands_with (two or three committee names), bring (one [[fill_in]] with a few words: the asset the seller must still bring)}. Drop a theme without a stated, sourced priority. When no priority is about the scope, the line says how the theme rides on a business priority (e.g. "new sites to connect").
4. MEDDPICC: meddpicc.items, all eight in this order: M Metrics, E Economic buyer, D1 Decision criteria, D2 Decision process, P Paper process, I Identify pain, C1 Champion, C2 Competition; each {key, label, state, known (one or two sentences with markers; for a gap, "Nothing in Draup or notes."), source (the tools or "Deal notes"), ask (the one question that closes the gap or confirms the element)}. E from the committee's economic role; C1 lists champion candidates; C2 from the field; I is draup when a stated priority with a source is directly about the scope (scope_fit "Direct"), partly when the pain only rides on a hook or an adjacent priority, notes when DEAL NOTES state it; D1 gets pointers (integration needs from the stack, the priorities' criteria); D2 gets pointers from gatekeepers. M and P only from notes.
5. Risks: risks.items, five to eight {risk (a short phrase), evidence (with markers), sev, mitigation (one sentence), week ("1", "2", "1 to 2"), sensitive (true when the evidence rests on a sensitive signal; the page tags the row "Do not raise")}, sorted High, Medium, Low. Always consider: the incumbent's depth in the scope, a rival's platform consolidation, no stated priority or budget for the scope, missing senior owner, a pending acquisition or ownership change of the seller or a rival, the account's own cost-cutting or insourcing (a GCC), and the timeline.
6. 30-day plan: plan30.weeks, four, each {n, title (a few words), exit (the test that the week worked), actions: three to five {what (one sentence), who (the seller-side role, e.g. "Account executive", "Solutions engineer"), whom (committee names), serves ("Theme 1", "Risk: <short>", "Decision process"), asset ([[fill_in]] or leave out)}}. Week 1 clears the biggest risk and books the first meetings; week 2 proves; week 3 builds the case; week 4 goes to the decision makers. plan30.avoid: four to six lines: sensitive signals grouped by kind with each named, claims the data does not support (e.g. a lapsed product called live), reading a count as share or value, attacking an entrenched incumbent head on.
7. Plan on a page: plan.thesis (= meta.thesis); plan.themes [{title, line}] (one plain line each); plan.risks: the top three [{risk, sev}]; plan.next: five [{week, what, who}]; plan.avoid: the top three or four from plan30.avoid. plan.themes, plan.next and avoid lines carry no digits and no markers.
8. Meta: thesis (two sentences with markers: where the seller stands, and the one move that most changes the odds), lead_finding (one marked sentence, reusable in an email to the account team), resolution, gaps; kpis, six [label, value, note] in this order: Our position (the call; note "inferred" plus a few words), Incumbents in scope (services: providers in scope, note the engagements; product: the incumbent product in the core scope group, note its index), Committee mapped (people kept; note "verified current roles", plus "no <role>" for each committee role Draup has no one in, and "notes name <role>" when DEAL NOTES do), Priorities it answers (the count with scope_fit Direct; when that is 0, label the tile "Priorities it rides on" and count Hooks, note "none Direct"; when both are 0, "0" with note "none about the scope"), Peer proof (the headline proof count, note what it counts), MEDDPICC covered ("N of 8", note the split, e.g. "3 notes, 2 Draup, 3 partly"; a gap is not covered). Plain values only in KPIs; tile and KPI values may round (USD 3,732M), the note's marker carrying the exact value.
9. takeaways: one or two lines per tab key (plan, why, field, committee, themes, meddpicc, risks, plan30), markers allowed.

=== PHASE 7: LEDGER AND CHECK ===
Every fact the page uses is a ledger row; drop rows nothing uses unless a gap, the Method tab or a committee card relies on them (committee rows stay: cards show them without markers): id, statement (plain, as used), value, tool, record (the filter or the row, e.g. "Brantmoor Motors (id 9272), developer Corvane Software"), asof (RUN DATE for live counts and stack rows; the source date for signals; the quarter label for transcripts and priorities), status, note (caveat, e.g. "A switch is our inference from dates"). Computed numbers are inferred_link with the inputs named. If you can run code, compute counts, sums and the claim check from the raw tool outputs with a script, not by hand.
Claim check (before rendering): collect every {{id| marker and [[token]] in the string values of the data block; each id must be on the ledger; every sentence in the thesis, lead_finding, position line, scope lines, reads, rival cards, themes, MEDDPICC known, risk evidence and proof lines that holds a digit, a firm's name or the account's name carries a marker. Quotes are covered by their fact id. Advice is exempt: rival counter lines, mitigation, plan30 actions and exits, MEDDPICC ask, and the plain plan and avoid lines. Fix before rendering.

=== DATA RULES AND GAPS ===
- Every number equals what Draup returned (or the notes said), with its unit, period and source. A value that cannot be right (a growth of about -100% for a large going concern, a first-evidence date before 1995 or before the product existed) is left off the page or shown with a ledger note saying so, plus a gap. Sums across separate filters are written as "about" or not made.
- If a tool errors or returns nothing, try once with a different filter or the exact name, then record the gap. Never fill a gap with a guess: null or [] plus a line in meta.gaps {tab, text}, tab one of plan, why, field, committee, themes, meddpicc, risks, plan30, ledger, method.
- An empty page or one with no data key ends a list. A list that returns as many items as the limit is "top N, may be more".
- Markers render in prose fields: thesis, lead_finding, position line, scope, read, notes, needs, line, why_us, priority, proof, known, evidence, mitigation, exit, what, takeaways; never in titles, labels, KPIs, gaps, sources or method fields other than lead_finding and position.line.
- Dates in date fields use YYYY-MM-DD or YYYY-MM; dates inside sentences are month and year words ("November 2025").
- Never infer contract values, renewal dates, deal sizes, win rates, seat counts, pricing, market share or budget lines. Renewal dates, values and stages come only from DEAL NOTES.
- People: names and titles from Draup only; month and year only; no emails, phones, social links, photos or demographic fields; no personality reads; never say who reports to whom.
- Never use he, she, him, her or his for anyone; use the name or "they". No em or en dashes anywhere. No flattery or marketing adjectives; plain, specific, numbers first.
- Call budget: about 90 Draup calls for a services seller, 120 for a product seller. Near it, skip in this order: the seller's own signals, the second transcript call, rival proof (Phase 5 step 3), by-workload calls beyond the four largest scope workloads. Never skip verifying a committee member you keep: keep fewer people. Name what you skipped in a method gap.
- Record every Draup call in meta.calls as {n, tool, params (a short string), result (a short string)}.

=== DATA BLOCK ===
One JSON object. Firms are referred to by key. Dates YYYY-MM-DD or YYYY-MM.
{
 "meta": {"seller","seller_id","seller_type":"services|product","seller_type_given":bool,"seller_type_reason","account","account_short","account_id","scope","scope_map":[{"name","kind":"workload|category","note"}],"firms":[{"key","name","short","id"}],"rivals_given":bool,"notes_given":bool,"notes_label","deal_notes","built":"RUN DATE","position":{"call":"Front-runner|Contender|Challenger|Outsider","rule","line"},"thesis","lead_finding","resolution","kpis":[["label","value","note"]],"field_nodes":[{"firm","v","lab"}],"calls":[{"n","tool","params","result"}],"gaps":[{"tab","text"}]},
 "plan": {"thesis","themes":[{"title","line"}],"risks":[{"risk","sev"}],"next":[{"week","what","who"}],"avoid":[]},
 "why": {"question","scope","stats":[["value","label","note"]],"priorities":[{"title","source","date","note","scope_fit"}],"quotes":[{"text","who","when","fact"}],"signals":[{"date","title","type","sensitive":bool,"why"}],"hiring":{"title","note","months":["YYYY-MM"],"series":[0],"partial":bool,"partial_first":bool},"read":[],"used"},
 "field": {"question","scope","providers":{"title","note","unit","rows":[{"name","firm","v","lab","sub"}]},"by_workload":{"title","note","rows":[{"workload","leaders":[["name",0,"firm key or null"]],"us"}]},"deals":{"title","note","rows":[{"name","firm","v","lab"}]},"stack_title","stack_note","stack":[{"name","items":[{"name","dev","firm","index","first","last","note"}]}],"msp":{"title","note","rows":[{"name","v","lab","sub"}]},"rivals":[{"firm","name","footprint","play","edge","counter"}],"us":{"title","line"},"read":[],"used"},
 "committee": {"question","scope","people":[{"name","title","short_title","role":"economic|decision|champion|influencer|gatekeeper","function","since","prior","remit","needs","angle","flags":[]}],"read":[],"used"},
 "themes": {"question","scope","items":[{"title","line","priority","why_us","proof":[],"lands_with":[],"bring"}],"proof_title","proof_note","proof":[{"name","sub","v","lab","lines":[]}],"used"},
 "meddpicc": {"question","scope","items":[{"key":"M|E|D1|D2|P|I|C1|C2","label","state":"draup|notes|partly|gap","known","source","ask"}],"used"},
 "risks": {"question","scope","items":[{"risk","evidence","sev":"High|Medium|Low","mitigation","week","sensitive":bool}],"used"},
 "plan30": {"question","scope","weeks":[{"n","title","exit","actions":[{"what","who","whom","serves","asset"}]}],"avoid":[],"used"},
 "takeaways": {"plan":[],"why":[],"field":[],"committee":[],"themes":[],"meddpicc":[],"risks":[],"plan30":[]},
 "facts": [{"id":"f1","statement","value","tool","record","asof","status":"draup|inferred_link|seller_input","note"}],
 "sources": ["one line each: the Draup connector and call count, the deal notes if given, and that no web pages were opened and nothing was sent"]
}
A services seller leaves field.stack as [] and field.msp out; a product seller leaves field.providers, field.by_workload and field.deals out. Each tab's question is its question in the story table, with the account's name where it reads better. used names the ledger ids or tools the tab rests on and which parts are our reading.

=== RENDERING ===
Write the page yourself: put the JSON in <script id="data" type="application/json"> and draw every panel from it with plain JavaScript (no external chart or UI libraries). Turn {{id|words}} into <mark> elements with a tooltip (statement, value, tool, record, as of) that jump to the ledger row on double-click, [[x]] into a grey mono chip "[x]", and **x** into bold.

=== PAGE SPEC ===
Title "[Seller] win plan for [Account short name]". Max content width 1200px; works from 360px; light and dark mode.
A. MASTHEAD (dark band): slug line in mono caps "Deal win plan · Prepared for [Seller] · [date]" with chips for seller type and "Prep only · nothing sent"; "[Seller] win plan: [Account short name]" very large, the seller underlined in teal; the scope and "against [rivals]" in one line; the thesis in italic serif with its markers underlined; six KPI tiles; a deal-field graphic beside the title: the account node at the centre, the seller and rival nodes around it in their colours, sized by field_nodes.v with their labels.
B. STORY RAIL: one step per tab; clicking opens the tab; scrolls sideways on phones.
C. TAB BAR: sticky, real tabs (role="tablist", one panel visible at a time, arrow keys move between tabs, each deep-linkable by #id). Each panel opens with "Step N", the question headline, one line of scope and the tab's takeaways; its gaps show in a "Draup data gaps on this tab" callout; it ends with a mono line from used.
D. TAB CONTENT
1 Plan on a page: the position badge (Front-runner, Contender, Challenger, Outsider) with the four-step ladder and the rule beneath (marked "our call"), and the position line; the thesis in a large card; the three themes; the top three risks with severity pills; the next five actions as a numbered list with week and owner; a MEDDPICC strip of eight chips (M, E, D1, D2, P, I, C1, C2) coloured by state (clicking one opens the MEDDPICC tab); Do not; a Copy plan button that copies a plain-text version (position, thesis, themes, risks, next steps).
2 Why this deal, why now: four stat tiles; the scope map as rows (name, kind, Draup terms); priorities as cards with source, date and a scope-fit tag; quotes as pull quotes with speaker and quarter; the signal list (date, title, type, why), sensitive items as hollow dots with "Sensitive · do not raise", a "show all" toggle above eight; priorities in scope-fit order (Direct, Hook, Adjacent); monthly hiring bars with any partial month lighter.
3 The field: services, provider bars (rivals in their colours, the seller marked, 0 row when absent) and the leader per workload as rows of chips; then deal records as bars. Product, the stack by group: a table per group (product, developer, usage pill, first and last evidence, note), firm products tinted in their colours; then the service providers who run the area as bars. Both: a rival card each (footprint, likely play, their edge, how we counter) and an "Us today" card.
4 Buying committee: five role columns (Economic buyer, Decision maker, Champion candidates, Influencers, Gatekeepers) of name chips; clicking a chip highlights the person's card below; cards show name, title, since, prior, remit, needs, angle and flags ("New in seat" as a chip).
5 Win themes and proof: one card per theme (number, title, line, a tinted "Answers" line with the priority, then three columns: why us, proof, lands with; then "Bring" with the fill-in); proof cards with a usage pill (product) or a count (services).
6 MEDDPICC: eight cards in a two-column grid, each with its letter, label, a state chip (Draup, Seller notes, Partly, Gap), known, source and the question to ask.
7 Risks: a table (risk, evidence, severity pill, mitigation, week), sorted by severity; a sensitive row carries a hollow "Do not raise" tag beside the risk.
8 30-day plan: four week columns (week, title, numbered actions with "Us: role · Them: names · Serves: ... · Bring: ..." beneath each, and the exit test at the foot); then Do not.
9 Fact ledger: tiles (facts by status, highlights on the page, distinct facts used, Pass or Fail claim check, fill-ins listed); a status filter; the table (id, statement, value, tool, record, as of, status pill), each row an anchor the highlights jump to.
ref Method & gaps: inputs; the deal notes as given in a dashed mono box labelled with notes_label; the seller-type decision; the scope map; the position rule; resolution; lead finding; run date; the gaps by tab; every call; sources.
Charts, all tabs: inline SVG or CSS only; a legend whenever two or more colours carry meaning; tooltips on every bar; aria-labels; captions naming the source; tabular numbers.

=== DESIGN SYSTEM (use exactly) ===
Fonts: Archivo (display and body), IBM Plex Mono (eyebrows, chips, labels, dates, sources), Newsreader italic (thesis), with system fallbacks.
Light tokens: --bg #ecf0f3; --surface #fbfcfd; --surface-2 #e1e7ec; --ink #10171e; --ink-2 #364552; --muted #5b6a77; --rule #cfd8df; --grid #dde4ea; --accent #1f5f9e; --accent-ink #164a7d; --accent-soft #dbe7f2; --good #2f7d4f; --good-soft #dcefe3; --band #10233a; --band-ink #e8f0f7; --band-muted #9fb3c6; --band-line #2c4663; --mark #f6dfa6 and --mark-line #c98a12 (fact highlight); --flag #a86b00; --flag-soft #fdf3dc; --risk #c23b3b; --idx-high #1f5f9e; --idx-med #7ea3c7; --idx-low #c3cfd9; firm colours --f0 #22766c (seller, teal) with --f0-soft #d5ebe7, --f1 #b4561a (orange) with --f1-soft #f6e2d2, --f2 #7347c9 (violet) with --f2-soft #e9e1f7, --f3 #8a6a10 (ochre) with --f3-soft #f3ead0; MEDDPICC states --m-draup #1f5f9e, --m-notes #2f7d4f, --m-partly #a86b00, --m-gap #c23b3b.
Dark tokens (prefers-color-scheme: dark unless data-theme="light", and [data-theme="dark"]): --bg #0d1217; --surface #141b22; --surface-2 #1b242d; --ink #e5ecf2; --ink-2 #b6c3cf; --muted #8d9cab; --rule #29353f; --grid #212b35; --accent #5d9ad6; --accent-ink #8ab9e6; --accent-soft #17293a; --good #6cc08f; --good-soft #16301f; --band #0a1621; --band-ink #e5ecf2; --band-muted #8ea3b6; --band-line #1f3349; --mark rgba(240,179,80,.22); --mark-line #e0a84a; --flag #e6b85c; --flag-soft #352a12; --risk #ec6f6f; --idx-high #5d9ad6; --idx-med #35587a; --idx-low #26313b; --f0 #5cc0b2 with --f0-soft #14302c; --f1 #e39b4c with --f1-soft #3a2a18; --f2 #a88ae8 with --f2-soft #2a2140; --f3 #d0b04e with --f3-soft #332a10; --m-draup #5d9ad6; --m-notes #5cc06c; --m-partly #e6b85c; --m-gap #ec6f6f.
Position badge (mono caps, 3px radius): Front-runner solid --good with --surface text; Contender solid --accent with --surface text; Challenger --flag on --flag-soft with a 1px --flag border; Outsider --ink-2 on --surface-2 with a 1px dashed --muted border. Severity pills: High solid --risk with --surface text; Medium --flag on --flag-soft; Low --muted on --surface-2. MEDDPICC state chips: solid in the state colour with --surface text; Gap as a dashed --m-gap outline.
Usage pills: High --idx-high with --surface text, Medium --idx-med with --surface text, Low --idx-low with --ink text, none dashed --muted.
Fact highlight: background linear-gradient(transparent 58%, var(--mark) 58%), 1.5px bottom border in --mark-line, cursor help.
Type: title clamp(2.4rem, 6vw, 4.2rem), weight 800, font-stretch 72%. Tab headlines 1.75rem, weight 750. Eyebrows and chips: mono, 0.58 to 0.72rem, uppercase, letter-spacing 0.05 to 0.09em. Body 0.95rem, line-height 1.55, prose max 70 characters wide. Chips 3px radius; pills 10px; cards 6px radius with 1px rules; tables with mono uppercase headers on --surface-2 and horizontal scroll on small screens; respect prefers-reduced-motion.

=== FINAL CHECK BEFORE YOU PUBLISH ===
- Seller, account and rivals resolved to operating companies with names as Draup writes them; similar-name providers and signal items (places and events too) left out and counted.
- Lists paged to the end where a total is stated; percentages written as percentages; outsourcing_size unused.
- Priorities checked against their descriptions; peers chosen from Draup sub-verticals.
- The seller-type decision states both numbers; the scope map names any scope words with no Draup term.
- The position follows the rule and its line names its facts; a lapsed seller product is never called live.
- Every theme names a sourced stated priority; proof is Draup records or seller input, never invented outcomes.
- Every committee member's current role checked; roles are our reading; month and year only.
- Metrics and Paper process are notes or gap; no MEDDPICC element filled by guess; every gap has a question.
- Deal notes facts are seller_input rows (n1...); the Method tab shows the notes as pasted.
- Sensitive signals only as hollow context, risk evidence and avoid.
- The claim check passes.
- The people and writing rules in DATA RULES hold; nothing invented.
```

## Chat version for ChatGPT and Microsoft 365 Copilot

A structured answer in the chat instead of an interactive page. Replace the `[bracketed]` parts in its INPUTS block.

```text
Act as my deal strategist. Use Draup for Sales for every fact.

INPUTS (edit these)
- Company: [website, e.g. adventure-works.com]
- Opportunity: [what the deal is and the area it lands in, e.g. data platform migration for the logistics unit, in data engineering]
- What I sell: [one line, e.g. data platform modernisation services — skip if you ran the start-here prompt]
- Incumbent or rival (optional): [vendor, product or services firm, e.g. Databricks; default: my saved competitors]
- Target close (optional): [e.g. end of March; default: 90 days from today]

STEPS
1. Find [Company] by website (no match: retry once by name; show the match and score) and confirm it is the parent, not a subsidiary, brand or sister company; if unsure, ask me. Use Draup's exact name from then on.
2. Match [Opportunity] to Draup's closest 1–2 workloads and the business function.
3. Pull the company's row in Draup's company directory by website: size, 3-year revenue, growth and top service providers.
4. Pull stated priorities in those workloads, the 5 newest. If none, search priority names once with a keyword from [Opportunity].
5. Who decides: pull executives in the workload, first page of 10. If no economic buyer (Chief, EVP, CIO or "Head of") appears, pull the function's next page of 10 once.
6. Incumbent: pull the makers ranked for the workload, then [Incumbent or rival]'s products across the whole stack with usage strength and last seen. For a services rival, pull its share of the active engagements in those workloads.
7. Build or buy: pull the 12-month monthly postings in the workload (last 3 months against the average).
8. Pull the 5 newest material news items from the last 90 days: leadership changes, deals and partnerships, acquisitions, layoffs.

OUTPUT
- Bottom line: 2 sentences — whether this looks winnable and on what angle, for [What I sell].
- Recommended next step: one person by name and full title, the action this week and why now (one dated fact from the last 90 days); say if either is missing.
- "Who decides" (up to 6): Name | Full title and unit | Likely role (Economic buyer, Technical buyer, Champion candidate, Blocker) | Linked priority + quarter.
- "Incumbent and how entrenched": Rival | Evidence (usage strength and last seen, or share of engagements) | Rating | What it protects.
- "The wedge": 3 bullets: fact → implication → the opening line I'd use.
- "Risks" (up to 5): Risk | Evidence (dated) | What I'd do. Check: entrenched incumbent, no stated priority, in-house build (rising postings), new leadership, cost pressure.
- "30-day plan" to [Target close] (4 rows): Week | Action | With whom | Proof to bring.
- "Ask me": up to 5 things only I know.
- Gaps: what Draup didn't have — worth asking in discovery.

RULES
- Draup can't see my deal: stage, budget, people I've met, procurement steps. Don't guess them; list them under "Ask me".
- Economic buyer and champion are candidates, never confirmed.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Date every fact. If Draup has no data, write "Not in Draup"; never fill gaps from memory. If a name returns nothing, retry once with Draup's spelling and say which worked.
- News: the company must be the actor. Drop noise (outages, stock chatter, charity, awards, political commentary, look-alikes, re-dated stories), but keep any item that bears directly on What I sell. If sources conflict on a name or number, say so and don't repeat either as fact.
- People: full profile title, not the seniority label; flag subsidiary or branch staff. Mark any senior profile whose tenure or past employers don't fit the company "verify" and keep it out of the next step. Professional information only. Never show or use the demographic fields (gender, ethnicity, age), emails, phones or social links some profiles carry. End any list of people with one line: profiles found in the function, pages read, and how many were dropped and why.
- Competitor rating: a [Competitor] product at High usage in the workloads I sell = Red, Medium = Amber, Low or undetected = Green (not counted as present; say so). New in 12 months at High or Medium adds a separate Amber. Services rival, by share of the account's active engagements in those workloads: 30%+ Red, 10–29% Amber, under 10% Green.
- Phone-first: Bottom line and Recommended next step first; at most 2 tables up front (5 columns and 10 rows max); reference tables under "Detail" at the end. Keep to about 550 words including tables, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Win plan for my [Opportunity] at [Company] from Draup: who decides (named, by role), the incumbent or rival and how entrenched, my wedge, top risks with evidence, and a 30-day plan. Bottom line and a named next step with a dated why-now first.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer (page or chat version).

```text
Here is what I know: stage, budget and who I've met are [details]. Update the plan.
```

```text
Run “Competitor battlecard” on the incumbent, with this account as LIVE DEAL ACCOUNT.
```

```text
Run "Arm your champion to sell internally" for the champion candidate.
```

```text
Turn the 30-day plan into a checklist with dates.
```

```text
Draft the first email to the person in the next step, 90 words.
```

## Tips for better results

- Put the area in the OPPORTUNITY SCOPE line ("…in data engineering"). It decides which priorities, people and tools the plan looks at.
- Draup sees the account, not your deal. Paste stage, close date, decision process and contacts into DEAL NOTES.
- For a services rival, the rating uses its share of the account's engagements in your area, not its total footprint.

## Related prompts

- [Mutual action plan on their calendar](../../prompts/08-deal-strategy/mutual-action-plan.md): A mutual action plan built backwards from your close date that respects the buyer's fiscal calendar, names buyer owners at each step, flags events that could move dates and says who to send the draft to.
- [Arm your champion to sell internally](../../prompts/08-deal-strategy/champion-pack.md): A forwardable brief your champion can use to sell the deal inside: why now in their company's words, cost of waiting, answers for the CFO, CIO and procurement, a 150-word internal email, and who to route it to.
- [Buying committee map](../../prompts/02-buyers-and-stakeholders/buying-committee-map.md): The buying committee by role, from economic buyer to user, with remit, tenure, recent moves and the angle for each person.
- [Is a competitor installed?](../../prompts/03-tech-stack-and-displacement/competitor-installed.md): Whether a named competitor is really installed (High or Medium usage), where it sits, any overlapping product or one the account owns, the priorities that could trigger a switch, and three bullets on how to win.
- [A rival's footprint and your wedge](../../prompts/10-outsourcing-and-services/competitor-at-account.md): How deep a rival services firm is at the account (or, if it's absent, who really is), how it delivers, and the workloads where it's weakest: your wedge, with a named buyer and a dated why-now.
- [Competitor battlecard](../../prompts/09-competitive-intelligence/competitor-battlecard.md): Side by side on deals, workloads, verticals, delivery locations, hiring and recent wins, then their strengths, weak spots, landmines and win themes.
- [Answer objections with their own facts](../../prompts/08-deal-strategy/objection-handler.md): Which objections are real and which are cover, with a short reply and a question back for each, built on dated facts about the account, and the named person to take the answer to.

<details>
<summary>Under the hood: Draup tools this prompt typically uses</summary>

`account_transcripts_v3`, `accounts_executives_key_executives_v3`, `accounts_financials_revenue_by_it_spend_v3`, `accounts_hiring_demand_category_v3`, `accounts_hiring_timeline_v3`, `build_company_filters_v3`, `get_account_details_v3`, `get_account_executive_movement`, `get_account_financials_v3`, `get_account_id`, `get_account_key_solution_offerings_v3`, `get_account_priorities_v3`, `get_account_signals_v3`, `get_account_tech_stack_products_v3`, `get_deals_customer_v3`, `get_deals_landing_data`, `get_deals_service_provider_v3`, `get_deals_workloads_v3`, `get_outsourcing_engagement_details_v3`, `get_outsourcing_summary_v3`, `get_tech_stack_product_data`, `get_transcripts_copilot_data`, `get_universe_companies_count_v3`, `get_universe_companies_v3`, `recruitment_get_executive_experience_v3`, `recruitment_get_executives`, `talent_demand_visualize_digital_products_v3`, `talent_demand_visualize_job_post_ym_v3`

Status: **tested live**. Prompt id: `deals-win-plan`.

</details>

---

[Back to Deal strategy and qualification](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-team-and-stage) · [Playbooks](../../playbooks/README.md) · [Glossary](../../guides/glossary.md)
