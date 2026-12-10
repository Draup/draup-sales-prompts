[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-team-and-stage) · [Playbooks](../../playbooks/README.md) · [Glossary](../../guides/glossary.md)

# Incumbent and competitor map

> **Each provider's share of active engagements, a vendor-by-workload heat grid, a where-to-play chart, and the platforms in use.**

| Use it when | Team and stage | Format | Seller type | Time | Draup data |
|---|---|---|---|---|---|
| Who already serves this account, and where can we get in? Shows who holds the work today and where the gaps are, so you choose a way in you can win. | Sales › Qualify & compete, AM & CS › Account health | Interactive page + chat version | Everyone | 50–70 Draup calls | Company profile & financials, Business priorities, Signals & news, Hiring, talent & locations, Outsourcing & workloads |

**What it produces:** an interactive map of who already serves one target account, who you are up against there, and where you can get in. It answers one question: "Who already serves this account, who are we up against, and where can we get in?" The masthead shows the seller and the account, a two-sentence thesis and six headline numbers over a small field graphic. A story rail and tabs then walk through a one-screen brief (bottom line, the way in, the top three openings, rivals to watch, where to stay out, next steps), who serves the account, the battleground workload by workload or category by category, the rivals up close, what is moving, your own proof, where to play (a bubble chart and ranked openings), and a fact ledger. A Method & gaps tab sits at the end. Every statement about the account, a rival or the seller traces to a Draup record and is highlighted on the page. Nothing is sent to anyone.

**Where it sits:** Sales uses it to qualify and compete once an account is worth pursuing, and account management and customer success teams use it to check account health, by watching which rivals are gaining ground at an account they already serve. It follows the [**Account dossier**](../../prompts/01-account-research/account-dossier.md) (the account), the [**Buying committee map**](../../prompts/02-buyers-and-stakeholders/buying-committee-map.md) (who) and the [**Executive meeting brief**](../../prompts/02-buyers-and-stakeholders/executive-meeting-brief.md) (the conversation), and feeds the [**Competitor battlecard**](../../prompts/09-competitive-intelligence/competitor-battlecard.md) and the [**Deal win plan**](../../prompts/08-deal-strategy/win-plan.md). On existing accounts, read it with the [**Renewal risk radar**](../../prompts/11-account-planning/renewal-risk.md).

**Built for your kind of seller:** Claude works out whether you sell services or products and platforms, and builds the map to match.
- **Services sellers** (for example an IT services firm): share is active engagements per provider. The battleground is a vendor by workload grid with exact counts, the rivals are other service providers with their own same-industry customers, momentum is dated engagement starts, and openings are Enter, Expand or Defend by workload.
- **Product sellers** (for example a security software vendor): share is products per vendor and usage per product. The battleground is a category map of every product in your categories with its usage and evidence dates, the rivals are other product vendors with their install base, the services firms that run the work are shown separately, momentum is when each product arrived, and openings are Displace, Expand, Defend or Land by category.

**What you need:** Claude (Opus or Sonnet) with artifacts turned on, and the Draup for Sales connector added and signed in. Web search is not needed: the map uses Draup data only.

**How to use it:**
1. Copy the prompt below into a new Claude chat.
2. Fill in the INPUTS block. Only SELLER and ACCOUNT are required. Leave any other line blank and Claude works it out from Draup. RUN DATE can be left blank: Claude uses today's date.
3. Send it. A run makes about 50 to 70 Draup calls. Claude builds the page as an artifact you can share or download.
4. Optional, and it makes the map sharper: fill in FOCUS (the workloads or products you are selling), KNOWN RIVALS (the rivals you already worry about) and SELLER PROOF (references and case studies you may name). Draup does not hold your references, so without them proof comes from Draup deal and install records only.
5. Before you use it: read the brief, check "Not checked" items on the Method & gaps tab, and confirm anything marked inferred with your account team.

**Works in:** Claude only for the full prompt: it builds an interactive page as a Claude artifact, so turn artifacts on. For ChatGPT or Microsoft 365 Copilot, use the chat version below. The quick version works in any AI. [Jump to the chat version](#chat-version-for-chatgpt-and-microsoft-365-copilot).

## 1. Fill in

Edit these lines in the prompt's INPUTS block. Lines marked (optional) can be left blank; Claude works them out from Draup.

| Input | What to enter |
|---|---|
| `SELLER (your company)` | Your company name or website |
| `ACCOUNT (target account)` | Company name or website |
| `FOCUS (optional)` | Services: 4 to 8 workloads you sell, e.g. Data Engineering, Software Testing. Product: the products or categories you sell, e.g. endpoint protection, SIEM. Blank = worked out from Draup. |
| `KNOWN RIVALS (optional)` | Names you already worry about. Each gets a rival card even when small at the account. Blank = "Not given: rivals picked from the data". |
| `SELLER TYPE (optional)` | Services / Product / Hybrid. Blank = decided from Draup. |
| `SELLER PROOF (optional)` | References, case studies with outcomes, customers you may name. Blank = "Not given: proof points come from Draup deal records only" (services) or "...from Draup install records only" (product). |
| `RUN DATE (optional)` | Blank = today's date |

The chat version also asks for:

| Placeholder | What to enter |
|---|---|
| `[Business function]` | Supply Chain |

## 2. Copy the prompt (Claude)

Copy it with the button in the box's top-right corner, fill in the INPUTS block, and paste into a new Claude chat with artifacts on and Draup for Sales connected.

```text
You are a competitive intelligence analyst mapping the incumbents at one target account for a sales team. Build the map from Draup data (through the Draup for Sales MCP connector) and the optional inputs below only: no web search, no outside knowledge about the account, the seller or the rivals. Work through every phase, collect the results into ONE JSON data block, check it, then render ONE self-contained HTML page (an artifact where your environment supports one) that follows the page spec and design system exactly. Nothing is sent to anyone.

=== INPUTS ===
SELLER (your company): [Your company name or website]
ACCOUNT (target account): [Company name or website]
FOCUS (optional): [Services: 4 to 8 workloads you sell, e.g. Data Engineering, Software Testing. Product: the products or categories you sell, e.g. endpoint protection, SIEM. Blank = derived in Phase 0 and written into meta.focus as "Blank: derived".]
KNOWN RIVALS (optional): [Names you already worry about. Each gets a rival card even when small at the account. Blank = "Not given: rivals picked from the data".]
SELLER TYPE (optional): [Services / Product / Hybrid. Blank = decided from Draup.]
SELLER PROOF (optional): [References, case studies with outcomes, customers you may name. Blank = "Not given: proof points come from Draup deal records only" (services) or "...from Draup install records only" (product).]
RUN DATE (optional): [today's date]

RUN DATE AND TOOL NAMES: if RUN DATE is blank or still shows the placeholder, use today's date. This prompt names Draup for Sales connector tools as they are listed at the time of writing. Connector versions can name a tool a little differently (with or without a _v3 ending, or with the words in another order, e.g. deals_get_landing_data and get_deals_landing_data). If a named tool is not in your connector, use the tool whose name and description return the same data, and add one line to the page's method notes (or its gaps list, if the page has no method notes) saying which tool you used instead. If no tool returns that data, say so on the page and carry on. Some Draup tools always read up to today whatever dates you pass (hiring timelines, tech stack trends): if RUN DATE is in the past, say so on the page.

=== DEFINITIONS (use these everywhere) ===
- Fact: one statement about the account, a rival or the seller that equals what a Draup record says, with its tool, record and as-of date. Every fact sits on a ledger row. Status: draup (Draup says it), inferred_link (your link or reading between Draup facts, e.g. "these products form the endpoint category", "the ranking is ours"; always worded as a reading), seller_input (from SELLER PROOF, never Draup).
- Fact marker: in any text field of the data block, write {{f3|the words that state fact f3}} to highlight words backed by ledger row f3, [[fill-in]] for something the seller must supply, and **bold** for emphasis. Every marker id must exist on the ledger. Inferred rows are ledger rows too (status inferred_link) and use the same f ids.
- Seller type: take two numbers, the seller's deal records as a service provider (get_deals_service_provider_v3) and the accounts_using of its top named product (get_account_key_solution_offerings_v3). Services = 1,000 or more deal records and at least five times the top product's accounts. Product = the top named product is on 1,000 or more accounts and there are fewer than 1,000 deal records. Hybrid only when both numbers reach 1,000 and neither is five times the other; it is led by the larger side, and its product side covers only the seller products Draup shows at the account (Phase 1 product step 3); if there are none, treat the seller as services and say so. If none of these holds, use the larger side and say so. A SELLER TYPE input overrides the rule (seller_type_given true); still record both numbers.
- Engagement: one active engagement (Draup's active_workflows_count) between a provider and the account. Share is by engagement count (services) or product count (product), never spend: Draup holds no contract values for most records; say so once in the gaps. Draup's active engagement counts equal its deal records for the pair and can include records several years old: say once in the gaps that "active" is Draup's label, and give each provider's newest record date in Phase 4.
- Pool: the active engagements at the account in one workload, from get_outsourcing_summary_v3 filtered to that workload. Leader = the provider with the most engagements in the pool; when several tie at the top, all of them (leaders lists them; leader joins them with " and " and adds " (tied)"). Leader share = the leader's count divided by the pool. Largest rival share = the largest count held by a provider other than the seller, divided by the pool. Top-four share = the four largest providers' engagements divided by all active engagements at the account. The seller is in a pool's top two when fewer than two providers hold more engagements than the seller (ties at the seller's count included).
- Shares: every share in the data block (leader_share, x when xpct is true) is a fraction from 0 to 1 (0.1875, not 18.75).
- IT and digital workloads (services): Application Development & Maintenance, Software Testing, Data Engineering, Business Intelligence & Analytics, DevOps, Infrastructure Management System, Legacy Modernization, Mobile Application Development, System Integration, Cybersecurity, Artificial Intelligence & Data Science, Robotic Process Automation, Project/Programs Management. Every other workload counts as business operations or marketing. A provider's cat is "it" when these workloads make up most of its Draup mix, "bps" otherwise (inferred; say so in field.scope).
- Same industry: Draup's primary vertical equals the account's. Filter with primary_verticals, never verticals: verticals also matches companies with a secondary vertical and pulls banks and health firms into Insurance. Judge a provider's line of work only from its Draup workload mix and a company's industry only from its Draup primary vertical, never from its name or general knowledge.
- Usage index (product): Draup's High, Medium or Low strength of public evidence (job posts, documents) that the account uses a product. It is not seat count, licence count or spend. A product with no index is "seen before, not current". On the timeline, it (product) = the product has a current index.
- Category (product): a buyer category (e.g. endpoint protection) defined as a list of Draup tech-stack sub-categories (the g2_sub_category_name values on stack rows, passed to the tech_stack_sub_categories filter exactly as written). The grouping is inferred and goes on the ledger as one inferred_link row.
- Category status (product): owned = the seller has a current product in the category at Medium or High and no rival product there is at Medium or High; contested = the seller has a current product in the category and the category is not owned; open = the seller has no current product there and fewer than 10% of the rival products with an index are at Medium or High; rival_led = the seller has no current product there and the category is not open. When fewer than 5 rival products in a category carry an index, say in its note that the share rests on a small count.
- Opening kinds. Services: Enter = the seller has no engagement in the pool and the pool has no clear leader (leader share under 25%); Expand = the seller has engagements in the pool; Defend = the seller leads the pool alone, or the pool is the seller's largest at the account while a rival holds more. Product: Displace = the seller has a current product in the category, no rival product there is at High, and at least one rival product at Medium or Low sits in the same Draup sub-category as the seller's product, so the seller can push to be the standard (when none does, use Expand and name the comparable products in the category note); Defend = the seller owns the category, or the seller's product there has its last evidence 4 or more months before RUN DATE while the seller's newest evidence elsewhere at the account is within 2 months; Expand = the seller has a current product in the category beside a rival at High (add products or lift usage, never a replacement pitch); Land = the seller has no current product in the category and no rival product there is at High.
- Scores (each 0 to 3; label them on the page with play.score_labels):
  weak, services "Fragmentation": the largest rival share of the pool (the seller excluded): 3 = under 25%; 2 = 25% to under 40%; 1 = 40% to under 55%; 0 = 55% or more.
  weak, product "Incumbent weakness": share of rival products with an index at Medium or High: 3 = under 8%; 2 = 8% to under 15%; 1 = 15% to under 30%; 0 = 30% or more. For an Expand opening, leave out the rival products at High beside the seller, and say so in play.scope.
  proof, services "Seller proof": the seller's same-industry deal records in the workload (primary_verticals): 3 = 500 or more; 2 = 200 to 499; 1 = 50 to 199; 0 = under 50.
  proof, product "Seller proof": the install base (accounts_using) of the seller's product for the category: 3 = 1,000 or more and at least three named same-industry peers run it; 2 = 1,000 or more with fewer named peers, or 200 to 999 with at least one; 1 = 30 to 999; 0 = no product for the category or under 30.
  priority "Live priority" (product: "Live demand"): count distinct priorities from both priorities calls whose title or description names the workload's or category's work (a workload tag alone does not count; list the ones left out in a play gap): 3 = three or more; 2 = two; 1 = one, or (product only) no priority but postings in the category in the 12 months to RUN DATE or a dated signal about it in that window; 0 = none.
  foothold "Foothold": services: 3 = the seller is in the pool's top two (by the definition above) or holds 10% or more of it; 2 = 5% to under 10%; 1 = under 5%; 0 = no engagement. Product: 3 = a current seller product in the category; 2 = a seller product seen there with no current index; 1 = nothing in the category but a current seller product elsewhere at the account; 0 = no current seller product at the account.
  If a score cannot be computed because a list was cut, score it at the highest value the cut allows and say so in the opening's risk or the point's slab; if that bound could change the ranking, page the list instead.
  Rank openings by the sum of the four scores, highest first, and list play.openings in rank order; on a tie, the larger pool (services) or the category with more products (product) first. The scores and the ranking are inferred: one inferred_link ledger row says so and the play scope cites it.
- Stay out: a pool or category the seller should not lead with: big pools held by firms the seller does not compete with (business operations, staffing), pools where a rival holds 25% or more and the seller has no engagement, product categories with a rival at High and no seller product, and priorities Draup links to rivals and not to the seller. A stay-out pool or category is never an opening; when it is in the focus, it also goes in play.points.
- Sensitive signal: layoffs, breaches, outages, lawsuits, regulatory action, executive exits. Marked sensitive, shown as context, never the pitch.
- Draup has no vendor-to-platform, reseller or integrator-to-product links. Integrators are shown next to a category, never linked to a product.

=== THE STORY AND THE TABS ===
| # | Tab (#id) | Question | Main visual |
| 1 | The brief (#brief) | What should we do here? | Bottom line, the way in, top three openings, rivals to watch, stay out, next three steps |
| 2 | Who serves them (#field) | Who is already in? | Services: provider share bars with a filter. Product: vendor bars by product count |
| 3 | The battleground (#grid) | Who holds which work? | Services: vendor by workload heat grid. Product: category map |
| 4 | Rivals up close (#rivals) | Who are we up against? | Three or four rival cards; integrators for product sellers |
| 5 | What is moving (#momentum) | Who is winning lately? | Timeline lanes, signals, hiring |
| 6 | Our proof (#proof) | What do we already have? | Seller at the account, same-industry proof, peers |
| 7 | Where to play (#play) | Where do we go first? | Bubble chart, ranked openings, priorities, stay out |
| 8 | Fact ledger (#ledger) | Can I trust it? | Claim check and every fact |
| ref | Method & gaps (#method) | How was it built? | Inputs, seller-type decision, focus map, calls, gaps |
Never drop a tab. A tab with thin data keeps its place and says what Draup did not return.

=== PHASE 0: RESOLVE, CLASSIFY AND MAP THE FOCUS ===
1. get_account_id {"type":"universe","search_key":"<name>"} for SELLER and ACCOUNT. Keep the parent company; get_account_id rarely returns sub-brands, so do not wait for them. A former brand can resolve to a new name (say so in meta.resolution). If nothing comes back, retry once with the legal name or the website domain (e.g. "corvane.example"). Write down the exact names Draup returns: every customers, companies and service_providers filter later must use them.
2. get_account_details_v3 {"id":<id>} for both: primary vertical (exact, for vertical filters), HQ, employees. Keep the account's vertical as Draup writes it.
3. Seller type: get_deals_service_provider_v3 {"response_data":{"service_providers":{"OR":["<seller exact name>"]}},"pagination":{"limit":5,"offset":0}}. Use the row whose name equals the seller's; a sub-brand row (e.g. "Northwind Digital Interactive") is a separate entity and is not added. Then get_account_key_solution_offerings_v3 {"id":<seller id>}: products with accounts_using and tech_stack_product_id. Skip "(Generic Product)" rows and store, marketplace and portal rows. Skip a row named after the seller only when it is a company-level row: get_tech_stack_product_data {"id":<tech_stack_product_id>} shows no sub-category, or its description is about the company or its services (e.g. a "Northwind Digital" row describing the firm). When a product carries the brand name (e.g. a "Tessaline" row that is the data platform itself), keep it as a product and say so in meta.seller_type_reason. Apply the rule in DEFINITIONS and write meta.seller_type_reason as one or two sentences with both numbers.
4. Focus. If FOCUS is given, map it to Draup names (workloads as Draup writes them in the lists below; for products, the seller's products and the categories they belong to) and say how in meta.focus_map.note. If blank:
   Services: get_deals_workloads_v3 {"response_data":{"customers":{"OR":["<account exact name>"]}},"pagination":{"limit":30,"offset":0}} gives the account's workloads by record count. get_deals_workloads_v3 {"response_data":{"service_providers":{"OR":["<seller>"]},"primary_verticals":{"OR":["<account vertical>"]}},"pagination":{"limit":25,"offset":0}} gives the seller's same-industry records by workload. Pick 4 to 8 workloads from the IT and digital list (DEFINITIONS) that rank high in both; use business operations workloads only when the seller's own top workloads are business operations. Break ties by how many account priorities name the workload: run the Phase 4 priorities call now, filtered to the candidate workloads, and reuse its result in Phase 4.
   Product: first run Phase 1 product step 3 (every seller product at the account), then get_tech_stack_product_data {"id":<tech_stack_product_id>} for each top seller product from step 3 (by accounts_using), including those not at the account. Map them to 3 to 6 buyer categories, each a list of the sub_category values those calls and the stack rows return. Add a category with no seller product only when a Draup record about the seller names that work, and mark it inferred in meta.focus_map.note. Never guess a sub-category or business function name: a name Draup does not use returns nothing, silently. The mapping is one inferred_link ledger row. The focus workloads for later calls are the Draup workloads on the focus-category stack rows (their workloads field), most common first; use the top two.
   Hybrid: do both and lead with the larger side.
   Record the focus list in meta.focus_map.items and how it was chosen, with the numbers, in meta.focus_map.note.

=== PHASE 1: WHO SERVES THEM ===
Services:
1. get_outsourcing_summary_v3 {"id":<account id>}: outsourcing size (Draup's estimate of outsourced headcount), partners, active engagements. Again with {"response_data":{"business_functions":{"or":["IT"]}}} for the IT share (size can be null under a filter; say so rather than guess).
2. The relationship-type mix: get_outsourcing_summary_v3 once per relationship type Draup uses (Strategic Partner, Operational Partner, Specialist Partner, Limited Engagement Partner): partners, engagements, size. These go in field.rel_mix.
3. get_outsourcing_engagement_details_v3 {"id":<account id>,"pagination":{"limit":40,"offset":0,"sortArray":[{"sortBy":"active_workflows_count","sortType":"DESC"},{"sortBy":"vendor_account","sortType":"ASC"}]}}: the top 40 providers with engagements, size, relationship type and workload mix, plus total_count. If the seller is not among them, call again with {"response_data":{"vendor_accounts":{"OR":["<seller>"]}}}. Each row in field.rows gets cat by the IT and digital list in DEFINITIONS. mix is one string of the provider's top three workloads with Draup's percentages, e.g. "Application Development & Maintenance 45%, Software Testing 15%, Data Engineering 10%".
4. Concentration: top-four share, the number of providers with one engagement, and the seller's rank. Providers with one engagement: count rows with active_workflows_count 1 in the top 40; if total_count is over 40, add (total_count less 40) only when the engagements outside the top 40 equal that number, otherwise page with offset 40 until the rows run out. Show "top N of M" whenever a list is cut; never say a provider is "not present" when it may sit below the cut.
Product:
1. get_product_competitors {"id":<account id>} and again with {"filters":{"workloads":["<focus workload, e.g. Cybersecurity>"]}}: vendors by product count at the account. It returns up to 10 vendors and may return fewer: show "top N" with the number returned. The seller is often missing from this list; when it is, build the focus field from step 2 instead and add a gap.
2. Once Phase 0 has the sub-category names: get_account_tech_stack_products_v3 {"id":<account id>,"response_data":{"tech_stack_sub_categories":{"or":[<the focus sub-category names>]}},"pagination":{"limit":50,"offset":0}}, paging by 50 to the end (a page with fewer than 50 rows, or with no data key, is the last). A pull by tech_stack_categories (e.g. "Security Software") or by workload is for discovering names only: one page, and say "first 50 rows" in a gap. Each row gives the product, developer, usage index, g2_sub_category_name, workloads and first and last evidence dates. Count products by developer as Draup writes it for field.vendors (top 14 plus the seller, seller true). When two developer names look like one vendor (e.g. "Amazon.com" and "Amazon Web Services"), keep them apart and name the pair in a field gap; never merge them on outside knowledge. Show open-source foundations (e.g. Apache Software Foundation) in the bars with an "open source" note, but leave them out of the top vendor KPI and the rival cards. field.concentration: three or four tiles (products in the focus area, vendors, the top vendor's share of products, products at High), same shape as services.
3. get_account_tech_stack_products_v3 with {"tech_stack_developer_companies":{"or":["<seller>"]}} and no category: every seller product at the account in any category. Some focus products sit in another Draup category (e.g. a threat intelligence product filed under IT infrastructure monitoring); keep them in the category they serve and say where Draup files them.
4. get_account_tech_stack_products_v3 with the focus workload, one page, to catch focus products filed under other sub-categories.
5. field.vendors_overall: the overall list from step 1, with field.overall_title and overall_note saying it covers every category.

=== PHASE 2: THE BATTLEGROUND ===
Services, for each focus workload:
1. get_outsourcing_summary_v3 {"id":<account id>,"response_data":{"workloads":{"or":["<workload>"]}}}: the pool (active engagements) and providers.
2. get_outsourcing_engagement_details_v3 with {"response_data":{"workloads":{"OR":["<workload>"]}}} and the sort above, limit 25 (raise it to total_count when that is 25 or less): exact counts per provider in that workload, and total_count. Exact counts come only from this filtered call, never from percentage mixes.
3. grid.workloads: name, short (a label of 12 characters or fewer), pool, providers, leader, leaders (every provider tied at the top), leader_share. grid.rows: the 6 to 8 largest providers whose cat matches the focus (it for an IT focus), plus the seller and any KNOWN RIVALS, sorted by engagements at the account, highest first; each cell is that provider's count from step 2, 0 when the call returned every provider (total_count at or under the limit) and the provider is absent, and null when the list was cut and the provider is not in it ("not among the named holders").
Product:
1. Build grid.categories from the Phase 1 rows: for each category, every product whose sub-category is in its list (plus focus products filed elsewhere), with name, dev, index (High, Medium, Low or null), sub, first, last and seller true for the seller's products. Skip the seller's company-level and generic rows (Phase 0 step 3) unless they are the only seller rows; if one is shown, say what Draup files it under. When a Draup sub-category mixes unlike products, name the comparable ones in the category note.
2. Set each category's status by the definition and write a one or two sentence note with markers. Product rows with missing dates keep the row with null dates. Call first_evidence "first evidence", never "since": it is Draup's earliest record and can predate the product, so add a grid gap saying so. The shared year axis starts no earlier than 15 years before RUN DATE.

=== PHASE 3: RIVALS UP CLOSE ===
Pick three or four rivals, in this order, and stop at four. Services: every KNOWN RIVALS name, then the largest providers with cat it (or the seller's own cat) that hold at least one engagement in a focus pool. Product: KNOWN RIVALS; vendors with a High product in a category where the seller has a current product; vendors with a Medium product there; vendors with the most products in the focus categories. Skip open-source foundations. Where Draup files a brand under a parent (e.g. Splunk under Cisco, Symantec under Broadcom), name the card the way Draup files it, with the brand in brackets.
Services card: headline (one line), stats (engagements, rank, relationship type, size), mix ([workload, percent] pairs, percent as a number), leads (focus pools where it leads), proof: get_deals_customer_v3 {"response_data":{"service_providers":{"OR":["<rival>"]},"primary_verticals":{"OR":["<account vertical>"]}},"pagination":{"limit":8,"offset":0}} gives its top same-industry customers; rank = the account's place among them, or null with "not in the top 8" in proof_note (do not page further). In-vertical totals for the seller and the rivals in one call: get_deals_service_provider_v3 {"response_data":{"service_providers":{"OR":[<seller and rivals>]},"primary_verticals":{"OR":["<vertical>"]}}}. how: one or two sentences on how to compete, marked inferred.
Product card: headline, stats (products at the account, highest index), products (name, index, first, last), mix ([category short name, products in it] pairs), leads (categories where it has Medium or High), install (accounts_using): get_account_id for the rival, then get_account_key_solution_offerings_v3. If that comes back empty or does not list the rival's product seen in the focus categories, use get_tech_stack_product_data {"id":<tech_stack_product_id from the stack row>} for the product's accounts_total_count, and say the two counts can differ slightly. how: inferred.
Integrators (product sellers): get_outsourcing_summary_v3 and get_outsourcing_engagement_details_v3 with the focus workloads (Phase 0) and the nearest IT workloads (e.g. IT Risk Management, Infrastructure Management System). rivals.integrators.rows: [vendor, engagements, relationship type, workloads]; take the workloads from an unfiltered engagement row for that vendor, or leave them out. When every integrator has one engagement, say so in rivals.integrators.note. These run the work; they are context, not rivals, and are never linked to a product.

=== PHASE 4: WHAT IS MOVING ===
1. Timeline. Services: deals_get_landing_data {"response_data":{"customers":{"or":["<account>"]},"service_providers":{"or":["<provider>"]}},"pagination":{"limit":20,"offset":0}} for the seller and the top three rivals: dated records. The provider filter matches names that contain the word (e.g. "Fabrikam" also returns "Fabrikam Digital Inc."): keep only rows whose service_provider_name equals the provider's exact name, and note any others. One lane per provider; points {date YYYY-MM, lane, label (workload), detail, it (true for IT and digital work, false draws a hollow dot)}. Give each provider's newest record date and its count of records in the 36 months to RUN DATE (from the 1st of the month 36 months before). If every count in the last 24 months is 0, say so once in timeline.note. The call returns the newest 20 only; say so in timeline.note. Product: points are focus-category products first seen on or after 1 January four years before RUN DATE's year; one lane per category (its short name); the seller's points get color "var(--part)" and big true. Always add the seller's focus products as points at their first evidence date; when one is older than the window, place it at the window's start and say so in its detail. get_tech_stack_trend_v3 {"id":<account id>} returns about the 50 newest additions across all categories: filter them to the focus sub-categories yourself and state the window it covered in timeline.note.
2. Signals: get_account_signals_v3 {"id":<account id>,"filters":{"date_captured":{"min":"MM-DD-YYYY"}},"response_data":{"categories":{"or":["Deals and Partnerships"]}},"pagination":{"limit":25,"offset":0}} with min = RUN DATE minus 12 months (date format MM-DD-YYYY). Again for "New Product Development and Product Launch". A third call has no category filter, keeps the date filter and sets "search_key" to one word: services, the focus word the account's priorities name most (e.g. "data"); product, the word for the seller's lead category (e.g. "warehouse", "endpoint"). If fewer than 5 items return, try one more focus word. When a filtered call returns empty, retry once without the date filter and keep items from the 24 months to RUN DATE. Keep a signal only when its highlights show the account itself as the actor or partner (drop items about other companies with the same name or using the name as an ordinary word, and note how many were dropped in a momentum gap), and only when it touches the focus, a rival or the seller: date, title, type, sensitive, why (one line with a marker).
3. Priorities: get_account_priorities_v3 {"id":<account id>,"response_data":{"workloads":{"or":[<focus workloads>]}},"pagination":{"limit":25,"offset":0}} is the source of play.priorities (reuse the Phase 0 result when you already ran it). The call again with {"business_functions":{"or":["IT"]}} is optional context; it misses priorities filed under other functions such as ER&D. Keep priorities whose title or description names a focus workload's or category's work: id p1..., title, source, date (YYYY-MM: a transcript priority takes the last month of its source_quarter, e.g. 2026-Q3 = 2026-09; a signal priority takes its source_publication_date; when the quarter's last month would fall after RUN DATE the label is a fiscal quarter, so keep it as given, e.g. "FY 2027-Q3", and add a play gap), workloads, named (the providers or products Draup links to it), opening (the opening id it supports, set in Phase 6). named holds Draup's top six linked products only and repeats across priorities with the same workloads: use it as context, never to conclude that Draup does not link the seller to a priority. Business function names come from Draup's fixed list; IT is safe, a guessed name returns nothing.
4. Hiring: window = from the 1st of the month 11 months before RUN DATE's month to RUN DATE. Every talent call carries "filters":{"job_post_date":{"min":"<MM-01-YYYY>","max":"<RUN DATE as MM-DD-YYYY>"}}. Services and product: talent_demand_visualize_job_post_ym_v3 {"response_data":{"companies":{"or":["<account>"]},"workloads":{"or":[<focus workloads>]}}} gives postings by month (Draup returns MM-YYYY: convert to YYYY-MM); talent_demand_visualize_job_title_v3 (same filter, limit 10) gives the top titles. Services also run talent_demand_visualize_workloads_v3 {"response_data":{"companies":{"or":["<account>"]}},"pagination":{"limit":20,"offset":0}} for the account's top posting workloads, written into hiring.scope. Product also run talent_demand_visualize_digital_products_v3 (same filter, paged by 40) for the products named in postings, which shows whether postings name the seller or its rivals. momentum.hiring.partial = RUN DATE's month if Draup returns it, else null.

=== PHASE 5: OUR PROOF ===
Services:
1. proof.seller_at: the seller's engagements at the account, rank, relationship type and size (from the seller's row in the Phase 1 engagement details, or the vendor-filtered call when the seller was below the top 40), and its newest dated record (Phase 4).
2. proof.seller_mix: the seller's workloads at the account with counts from the Phase 2 grid, or the percentages from its engagement row when counts are missing (set seller_mix_unit "%" then).
3. proof.vertical_mix: [focus workload, seller same-industry records, account pool] from Phase 0 and Phase 2.
4. proof.peers: the seller's top same-industry customers: get_deals_customer_v3 {"response_data":{"service_providers":{"OR":["<seller>"]},"primary_verticals":{"OR":["<vertical>"]}},"pagination":{"limit":15,"offset":0}}, with the account's rank among them. Leave the account itself out of the bars and say its rank in peer_note.
5. proof.cards: the two highest-ranked peers, using the ids on the peer rows (no get_account_id call): get_outsourcing_engagement_details_v3 on each peer id with the seller's vendor filter gives relationship type, engagements and size.
Product:
1. proof.seller_products: the seller's products at the account (Phase 1 step 3) with index, sub-category, first and last evidence.
2. proof.install: the seller's products with accounts_using from Phase 0 step 3 (those on 30 or more accounts).
3. proof.peers: same-industry companies that run the seller's product: get_universe_companies_count_v3 {"response_data":{"primary_verticals":{"or":["<vertical>"]},"tech_stacks":{"or":[<seller product names>]}},"filters":{"employee_count":{"min":10000},"digital_products_developer_companies":["<seller exact name>"]}} for the count; get_universe_companies_v3 with the same filters and {"pagination":{"limit":15,"offset":0,"sortBy":"total_workforce","sortType":"DESC nulls last"}} for names. Leave the account itself out of the count (subtract it) and the list (drop its row). Each peer is [company, seller products seen (a number), "the product names"].
4. proof.cards: two peers or peer groups by category, one or two lines each with markers.
SELLER PROOF, when given, adds cards whose facts are seller_input rows.

=== PHASE 6: WHERE TO PLAY AND THE BRIEF ===
1. Openings: three or four, one per workload or category, each with id o1..., rank, title (what the seller would do, plain), kind (by the definition), focus (short name), x, y, size, here (true when the seller already has engagements or a current product there), xlab, ylab, slab (the hover labels, e.g. "17.6% Halvard Group", "52 records", "17 engagements"), facts (three [label, value-with-marker] pairs, at least two of them draup rows), scores (weak, proof, priority, foothold by the rubric), priority (the p id it answers, or null), why (two or three sentences with markers), first_move (one sentence), risk (one sentence, with a marker when it states a fact). Services axes: x = leader's share of the pool (xpct true, xmin 0, xmax the next 0.1 above the largest x), y = seller same-industry records, size = pool. Product axes: x = share of rival products at Medium or High (xpct true, xmin 0, xmax the next 0.1 above the largest x), y = seller usage in the category (0 None, 1 Low, 2 Medium, 3 High; ymax 3; yticks [[0,"None"],[1,"Low"],[2,"Medium"],[3,"High"]]), size = products in the category. axes.note says what left and up mean; axes.sweet names the top-left corner. play.points: the other focus workloads or categories, same fields. Never propose displacing a provider the seller does not compete with, or replacing a product at High.
2. play.stay_out: two or three {pool, holders, why with markers}. For each stay-out pool outside the focus, run get_outsourcing_summary_v3 and get_outsourcing_engagement_details_v3 (limit 5) with that workload, taking the account's largest business operations workloads from Phase 0.
3. play.priorities: from Phase 4, with opening set. May be [] when no priority names the focus; then add a gap and let the priority score use the product fallback.
4. The brief: bottom_line (two sentences: the first move and why), way_in (two sentences with markers), top (the ids of the three highest-ranked openings), watch (three rivals, one line each with a marker), stay_out (one sentence with markers), next (three steps the seller can take this week; a fill-in where only the seller knows, e.g. [[account lead]]), avoid (three things not to say or do, such as reading a usage index as seats, presenting an integrator as a reseller, or leading with a sensitive signal).
5. Meta: thesis (two sentences with markers: the field, and where the seller can get in), lead_finding (one sentence for reuse outside the page, e.g. in a report or an email to the account team; the page shows it on the Method tab), takeaways (one or two lines per tab), and six KPIs as [label, value, note]. Services: providers (with active engagements), top-four share, the leader (engagements), the seller (rank and engagements), pools where the seller is top two ("N of M"), priorities that name the focus. Product: products in the focus area (with how many at High), the seller (products seen, best index), the lead category's status, the top vendor (products), focus priorities ("N of M"), postings in the focus (12 months).

=== PHASE 7: LEDGER AND CHECK ===
Write every fact the page uses as a ledger row: id f1..., statement (plain, as used), value, tool, record (the filter or the row, e.g. "account 12345, workloads Data Engineering"), asof (RUN DATE for live counts; the source date for signals and records; the quarter's last month for transcript priorities), status, note (caveat). If you can run code, compute counts, shares, scores and the claim check from the raw tool outputs with a script, not by hand.
Claim check (the renderer checks only that marker ids exist on the ledger, so run this check yourself, in a script where you can, before rendering): collect every {{id| marker and [[fill-in]] in the string values of the data block (not in keys or in the JSON as text); each id must be on the ledger; every sentence in bottom_line, way_in, watch, stay_out, notes, why, risk, read, thesis and takeaways that states something about the account, a rival or the seller carries a marker. Fix before rendering.

=== DATA RULES AND GAPS ===
- Every number equals what Draup returned, with its unit, period and source. Sums across separate filters are written as "about" or not made.
- If a tool errors or returns nothing, try once with a different filter or the exact name, then record the gap. Never fill a gap with a guess: null or [] plus a plain line in meta.gaps, tagged with the tab it affects.
- Same-industry counts always use primary_verticals (DEFINITIONS). An empty page or a page with no data key is the end of a list.
- Markers render in: thesis, scope, read, takeaways, brief fields, category notes, rival headline and how, signal why, seller_at and concentration notes, proof cards, peer_note, install_note, integrators note, opening fields and stay_out why. Never put a marker in timeline.note, vendors_note, overall_note, axes.note, gaps, KPIs or method fields; keep those to plain Draup-neutral wording.
- Company filters need exact names from get_account_id or from rows Draup returned (tech-stack developer filters take the brand as Draup writes it on the stack rows, e.g. "Salesforce.com", not "Salesforce").
- Exact vendor counts per workload come from filtered engagement calls, never from percentage mixes. Lists cut by a limit are "top N of M".
- Dates in date fields use the formats in the data block; dates inside sentences are written as month and year words ("July 2026").
- Never infer contract values, revenue per provider, seat counts, reseller or integrator-to-product links, or relationship history. Never say who reports to whom.
- Never use he, she, him, her or his for anyone; use the name or "they". No em dashes or en dashes anywhere. No flattery, no marketing adjectives. Plain, specific, numbers first. No emails, phones, social links or demographic fields.
- Record every Draup call in meta.calls as {n, tool, params (short), result (short)}.

=== DATA BLOCK ===
One JSON object. Dates YYYY-MM-DD or YYYY-MM.
{
 "meta": {"sample":null,"seller","seller_id","seller_type":"services|product|hybrid","seller_type_given":bool,"seller_type_reason","account","account_short","account_id","resolution","account_facts":{"vertical","hq","employees"},"focus","focus_map":{"items":[],"note"},"known_rivals","seller_proof","built":"RUN DATE","thesis","lead_finding","kpis":[["label","value","note"]],"calls":[{"n","tool","params","result"}],"gaps":[{"tab":"brief|field|grid|rivals|momentum|proof|play|ledger|method","text"}]},
 "brief": {"bottom_line","way_in","top":["o1","o2","o3"],"watch":[{"name","line"}],"stay_out","next":[],"avoid":[]},
 "field": services {"scope","rows":[{"name","eng","size","rel","cat":"it|bps","mix":"Workload 45%, Workload 15%, Workload 10%"}],"rel_mix":[["type",partners,engagements]],"concentration":[["value","label","note"]],"read":[]}
        | product {"scope","vendors":[{"name","count","products":[],"seller":bool}],"vendors_title","vendors_note","vendors_overall":[{"name","count"}],"overall_title","overall_note","concentration":[["value","label","note"]],"read":[]},
 "grid": services {"scope","workloads":[{"name","short","pool","providers","leader","leaders":[],"leader_share":0.25}],"rows":[{"vendor","cells":{"<short>":0}}],"read":[]}
       | product {"scope","categories":[{"id":"c1","name","short","status":"owned|contested|open|rival_led","note","products":[{"name","dev","index":"High|Medium|Low|null","sub","first","last","seller":bool}]}],"read":[]},
 "rivals": {"scope","cards":[{"name","headline","stats":[["value","label"]],"mix":[["workload or category",percent or products]],"leads":[],"proof":[["customer",records]],"rank":"integer|null","proof_note","products":[{"name","index","first","last"}],"install":[["product",accounts]],"how"}],"integrators":{"note","rows":[["vendor",engagements,"relationship","workloads"]]}},
 "momentum": {"scope","timeline":{"title","sub","lanes":[],"points":[{"date":"YYYY-MM","lane","label","detail","it":bool,"color","big":bool}],"aria","note"},"signals":[{"date","title","type","sensitive":bool,"why"}],"hiring":{"scope","months":{"YYYY-MM":0},"partial":"YYYY-MM|null","titles":[["title",0]]}},
 "proof": services {"scope","seller_at":[["value","label","note"]],"seller_mix":[["workload",0]],"seller_mix_unit","seller_mix_note","vertical_mix":[["workload",seller_records,account_pool]],"vertical_title","vertical_a","vertical_b","vertical_note","peers":[["customer",0]],"peer_title","peer_note","cards":[{"name","lines":[]}]}
        | product {"scope","seller_at":[["value","label","note"]],"seller_products":[{"name","index","sub","first","last"}],"install":[["product",0]],"install_note","peers":[["company",products_seen,"product names"]],"peer_title","peer_note","cards":[{"name","lines":[]}]},
 "play": {"scope","axes":{"x","y","size","xpct":bool,"xmin","xmax","ymax","xticks","yticks","note","sweet"},"score_labels":{"weak","proof","priority","foothold"},"openings":[{"id","rank","title","kind":"Enter|Expand|Defend|Displace|Land","focus","x","y","size","here":bool,"xlab","ylab","slab","facts":[["label","value"]],"scores":{"weak","proof","priority","foothold"},"priority":"p1|null","why","first_move","risk"}],"points":[{"label","x","y","size","here","xlab","ylab","slab"}],"priorities":[{"id","title","source","date","workloads":[],"named":[],"opening"}],"stay_out":[{"pool","holders","why"}]},
 "takeaways": {"brief":[],"field":[],"grid":[],"rivals":[],"momentum":[],"proof":[],"play":[]},
 "facts": [{"id":"f1","statement","value","tool","record","asof","status":"draup|inferred_link|seller_input","note"}],
 "sources": ["Draup tools used, one line"]
}
A hybrid fills both shapes of field, grid and proof in one object and leads with the larger side. Shared keys (scope, read, seller_at, peers, cards and their titles and notes) take the leading side's values; the other side adds only its own keys (vendors, categories, seller_products, install). Openings and the bubble chart use the leading side only; at most one opening from the other side may be listed in play.points, with a note.

=== RENDERING ===
If the chat includes the Draup incumbent map renderer file (incumbent-competitor-map-renderer.html): replace __TITLE__ with "[Seller] Incumbent map: [Account short name]" and __DATA__ with the JSON (escape every "</" as "<\/"), and publish that file unchanged otherwise. The renderer reads meta.seller_type and draws the right views, turns the markers into highlights and checks them on the ledger tab. Then skip the page spec below.
Otherwise write the page yourself: put the JSON in <script id="data" type="application/json"> and draw every panel from it with plain JavaScript (no external chart or UI libraries), so the words and numbers on the page are exactly those in the data. Turn {{id|words}} into <mark> elements with a tooltip (statement, value, tool, record, as of) that jump to the ledger row on double-click, [[x]] into a grey mono chip "[x]", and **x** into bold.

=== PAGE SPEC ===
Title "[Seller] Incumbent map: [Account short name]". Max content width 1200px; works from 360px; light and dark mode.
A. MASTHEAD (dark band): slug line in mono caps "Incumbent and competitor map · Prepared for [Seller] · [date]" with chips for seller type and "Prep only · nothing sent"; "[Seller] at [Account]" very large; vertical, HQ and employees; the thesis in italic serif with its markers underlined; six KPI tiles; a small field graphic beside the title: the account at the centre, the top providers or vendors as dots sized by share, the seller in the accent colour.
B. STORY RAIL: one step per numbered tab (8); clicking opens the tab; the open step is highlighted; scrolls sideways on phones.
C. TAB BAR: sticky, real tabs (role="tablist", one panel visible at a time, arrow keys move between tabs, each deep-linkable by #id). Each panel opens with "Step N", a question headline, one line of scope and the tab's takeaways; its gaps show in a "Draup data gaps on this tab" callout; it ends with a mono line naming the Draup tools used. An opening chip anywhere opens Where to play at that opening.
D. TAB CONTENT
1 The brief: bottom line in a large card; the way in; the top three openings as cards (rank, kind chip, focus, the facts, first move); rivals to watch; stay out; next three steps; avoid; a Copy brief button that copies a plain-text version.
2 Who serves them: services: horizontal share bars for the top 30 providers plus the seller (engagements, relationship chip), with a filter (All, IT and digital, Business services, Seller); the relationship-type mix; concentration tiles. Product: vendor bars by product count in the focus area with the seller highlighted, then the overall vendor bars; then the read.
3 The battleground: services: a heat grid, vendors as rows and focus workloads as columns, exact counts in the cells, dashed cells for "not among the named holders", a footer row with pool, providers and leader share, and a toggle (All, Top four, Seller). Product: the category map: one block per category with its status chip and note, then one row per product (seller rows first, then by index), a bar from first to last evidence on a shared year axis (faded when the product has no current index), and a tooltip with developer, sub-category, dates and usage.
4 Rivals up close: one card per rival (headline, stats, workload mix or products, where they lead, their same-industry proof or install base, "How to compete" marked inferred); product sellers also get "Who runs it": the integrator table with its note.
5 What is moving: the timeline as SVG lanes on a date axis (filled dots for IT or current, hollow otherwise, the seller in teal and larger); signals on a vertical timeline with sensitive ones marked "Sensitive"; hiring as monthly bars with the partial month faded, then the top titles.
6 Our proof: the seller's stat tiles; services: the seller's workload mix bars, then paired bars of the seller's same-industry records against the account's pools; product: the seller's products with usage pills and evidence dates, then install-base bars; then peers and two proof cards.
7 Where to play: the bubble chart (axes and sweet spot from play.axes, numbered accent bubbles for openings, grey for other points, a teal ring where the seller is already in, tooltips with xlab, ylab and slab); the ranked openings table (rank, kind chip, focus, the four scores as small bars, total) with a reasoning row each (why, facts, first move, risk); the priorities that name the focus; stay out.
8 Fact ledger: tiles (facts by status, highlights on the page, distinct facts used, Pass or Fail claim check, fill-ins listed); a status filter (All, Draup, Inferred link, Seller input); the table (id, statement, value, tool, record, as of, status pill), each row an anchor the highlights jump to.
ref Method & gaps: inputs with the seller-type decision, the focus map, resolution, run date; the gaps by tab; every call; sources.
Charts, all tabs: inline SVG or CSS only; a legend whenever two or more colours carry meaning; tooltips on every bar and point; aria-labels; captions naming the source; tabular numbers.

=== DESIGN SYSTEM (use exactly) ===
Fonts: Archivo (display and body), IBM Plex Mono (eyebrows, chips, labels, dates, sources), Newsreader italic (thesis), with system fallbacks.
Light tokens: --bg #ecf0f3; --surface #fbfcfd; --surface-2 #e1e7ec; --ink #10171e; --ink-2 #364552; --muted #5b6a77; --rule #cfd8df; --grid #dde4ea; --accent #1f5f9e (seller); --accent-ink #164a7d; --accent-soft #dbe7f2; --part #22766c (seller's own bars and points); --part-soft #d5ebe7; --heat #a4560f (incumbents); --heat-soft #f4e4cf; --good #2f7d4f; --good-soft #dcefe3; --idx-high #1f5f9e; --idx-med #7ea3c7; --idx-low #c3cfd9; --band #10233a; --band-ink #e8f0f7; --band-muted #9fb3c6; --band-line #2c4663; --mark #f6dfa6 and --mark-line #c98a12 (fact highlight); --flag #a86b00; --flag-soft #fdf3dc; --risk #c23b3b.
Dark tokens (prefers-color-scheme: dark unless data-theme="light", and [data-theme="dark"]): --bg #0d1217; --surface #141b22; --surface-2 #1b242d; --ink #e5ecf2; --ink-2 #b6c3cf; --muted #8d9cab; --rule #29353f; --grid #212b35; --accent #5d9ad6; --accent-ink #8ab9e6; --accent-soft #17293a; --part #5cc0b2; --part-soft #14302c; --heat #e39b4c; --heat-soft #3a2a18; --good #6cc08f; --good-soft #16301f; --idx-high #5d9ad6; --idx-med #35587a; --idx-low #26313b; --band #0a1621; --band-ink #e5ecf2; --band-muted #8ea3b6; --band-line #1f3349; --mark rgba(240,179,80,.22); --mark-line #e0a84a; --flag #e6b85c; --flag-soft #352a12; --risk #ec6f6f.
Opening kind chips: Enter outlined in --accent; Expand solid --accent with --surface text; Defend --flag on --flag-soft; Displace --risk on a 14% --risk tint; Land --good on --good-soft.
Category status chips: owned solid --part; contested --heat on --heat-soft; open --accent-ink on --accent-soft; rival_led dashed --muted outline, labelled "Rival led".
Usage pills: High --idx-high, Medium --idx-med, Low --idx-low, none dashed.
Fact highlight: background linear-gradient(transparent 58%, var(--mark) 58%), 1.5px bottom border in --mark-line, cursor help.
Type: title clamp(2.4rem, 6vw, 4.2rem), weight 800, font-stretch 72%. Tab headlines 1.75rem, weight 750. Eyebrows and chips: mono, 0.58 to 0.72rem, uppercase, letter-spacing 0.05 to 0.09em. Body 0.95rem, line-height 1.55, prose max 70 characters wide. Chips 3px radius; pills 10px; cards 6px radius with 1px rules; tables with mono uppercase headers on --surface-2 and horizontal scroll on small screens; respect prefers-reduced-motion.

=== FINAL CHECK BEFORE YOU PUBLISH ===
- Seller and account resolved to the parent, with any rename in meta.resolution; the seller-type decision states both numbers and follows the five-times rule.
- Every same-industry count used primary_verticals, and no list includes the account as its own peer.
- Services: per-workload counts come from workload-filtered engagement calls; leader share = leader count / pool, with ties in leaders; shares are fractions; cut lists say "top N of M"; null cells mean "not among the named holders"; grid rows and rival cards are providers that do the focus work. Product: every focus product sits in one category, statuses follow the definition, company-level seller rows are not counted as product usage, brand-named products are kept, and no integrator is linked to a product.
- Three or four openings, listed in rank order, each with at least two Draup facts, a kind that follows the definition, scores that follow the rubric, and ranks by total. No opening is a stay-out pool, displaces a provider the seller does not compete with or replaces a product at High.
- Every {{id| marker resolves to a ledger row; every fact-stating sentence carries one; inferred readings (the category grouping, the scores and ranking, "how to compete", it or bps) are inferred_link rows; seller claims are seller_input.
- Sensitive signals appear only as marked context, never in the bottom line, the way in or an opening.
- KPIs match their definitions. No em or en dashes, no he, she, him, her or his, no flattery, no emails, phones, social links or demographic fields, nothing invented.
```

## Chat version for ChatGPT and Microsoft 365 Copilot

A structured answer in the chat instead of an interactive page. Replace the `[bracketed]` parts in its INPUTS block.

```text
Act as my account strategy analyst. Use Draup for Sales for every fact. Don't use outside knowledge unless I ask, and label it if you do.

INPUTS (edit these)
- Company: [website, e.g. wideworldimporters.com]
- Business function: [e.g. Supply Chain, IT]
- What I sell: [one line, e.g. supply-chain planning software — skip if you ran the start-here prompt]
- I sell: [software or services — skip if you ran the start-here prompt]
- Competitor (optional): [vendors or services firms, e.g. Kinaxis, o9 Solutions]

STEPS
1. Find [Company] by its website (exact match; if none, retry once by name; show the match and score) and confirm it is the parent, not a subsidiary, brand or sister company. If several match or it looks wrong, ask me. Use Draup's exact name from then on.
2. Map [Business function] to its main workloads and name them. Pull stated priorities in the function, newest first; keep up to 8. If none, try the closest function and say so.
3. For each priority: workloads, source and quarter, up to 6 linked tools, up to 6 linked providers.
4. Pull the stack once, filtered to the makers of [Competitor] and the linked tools (look up very broad makers such as Microsoft separately). Keep tools with a usage strength seen in 12 months; rate competitor products (see rules).
5. Count each provider's active engagements in the function's workloads (one lookup filtered to those workloads); add the provider's account-wide total only if it came back. Leave staffing, BPO, agency and market-research firms out of the plays.
6. Tag each priority. Software seller: Displace = a competitor product at High or Medium in its workloads; Co-sell = an IT services firm works it. Services seller: Displace = a rival services firm holds 10%+ of its engagements; Co-sell = a linked software product needs services. Either: Greenfield = nothing relevant; else Not ours.
7. For the next step, pull the top 3 executives in the function closest to [What I sell] and the top news item from the last 90 days where [Company] is the actor.

OUTPUT
- Bottom line: 2 sentences — the answer and what it means for [What I sell].
- Recommended next step: who (name and full title), what (call, email, intro or meeting) and why now (one dated fact). If Draup has neither, say so and name the title to look for.
- Table (newest first, up to 8): Priority (quarter) | Incumbent tools (rating) | Providers (in function) | Play | Likely owner.
- "Top 3 plays": priority, incumbent or partner, opening.
- Detail: linked tools with usage strength and last seen; provider engagement counts in the function (and account-wide if returned); Gaps (what Draup lacked, to ask in discovery).

RULES
- Provider counts are "active engagements (Draup-derived)", not contracts; rank providers by them yourself and rate rivals by share.
- If the same integrators appear on every priority, call it weak evidence, not Co-sell everywhere.
- Tools and providers are linked by workload, not confirmed; say "linked", never "used for".

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Date every fact. If Draup has no data, write "Not in Draup"; never fill gaps from memory. If a name returns nothing, retry once with Draup's spelling and say which worked.
- Rating: High usage in the workloads of What I sell = Red, Medium = Amber, Low or undetected = Green (not counted as present; say so). New in 12 months at High or Medium adds a separate Amber. Services rival, by share of the account's active engagements in those workloads: 30%+ Red, 10–29% Amber, under 10% Green.
- If [Company] sells technology or services, drop priorities, news and hiring about what it sells before choosing an angle; never pitch it its own product category.
- Quarter and year labels follow the company's fiscal calendar and can run ahead of the calendar year; say so when they do.
- People: full profile title; check it fits the function; flag subsidiary or branch staff; mark a C-level profile "verify" if its tenure or past employers don't fit [Company], and keep it out of drafted copy. No Chief, EVP, CIO or "Head of" in the top 3? Pull the next page of 10 once (no title search). End any list of people with one line: profiles found in the function, pages read, and how many were dropped and why.
- Phone-first: bottom line and next step first; at most 2 tables up front (5 columns, 10 rows max); the rest under "Detail". Keep to about 450 words including tables, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Bottom line and next step first (named owner, dated why-now). Map [Company]'s priorities in the areas I sell to the tools and providers linked to each, rate any rival I name ([Competitor]), and tag each priority Displace, Co-sell, Greenfield or Not ours.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer (page or chat version).

```text
For the top Displace priority, how deep is [Competitor]? Show every product with usage strength and last seen.
```

```text
Who owns each of the top 3 priorities? List executives in the matching workloads.
```

```text
Turn the top play into a one-page point of view for the person in the next step.
```

```text
Compare the top two providers head to head in [Business function].
```

## Tips for better results

- A priority with no linked tools or providers is often greenfield: an easier place to be first.
- Set SELLER TYPE if Draup could read you either way: a services firm on a priority is an integrator to work with for a product seller but the incumbent for a services seller.
- Give FOCUS (the workloads or products you sell): counts are taken only in those pools, so a big firm outside your area won't look like your incumbent.

## Related prompts

- [Competitor battlecard](../../prompts/09-competitive-intelligence/competitor-battlecard.md): Side by side on deals, workloads, verticals, delivery locations, hiring and recent wins, then their strengths, weak spots, landmines and win themes.
- [Deal win plan](../../prompts/08-deal-strategy/win-plan.md): Deal context, incumbents and rivals, the buying committee, win themes tied to stated priorities, proof points, risks and a 30-day action plan.
- [Buying committee map](../../prompts/02-buyers-and-stakeholders/buying-committee-map.md): The buying committee by role, from economic buyer to user, with remit, tenure, recent moves and the angle for each person.
- [Is a competitor installed?](../../prompts/03-tech-stack-and-displacement/competitor-installed.md): Whether a named competitor is really installed (High or Medium usage), where it sits, any overlapping product or one the account owns, the priorities that could trigger a switch, and three bullets on how to win.
- [Renewal risk radar](../../prompts/11-account-planning/renewal-risk.md): A risk rating for each client with its drivers, from sponsor exits and vendor consolidation to GCC insourcing, and a save play for each.
- [Co-sell target list](../../prompts/13-partners-and-alliances/cosell-targets.md): The top accounts where the partner is active and your offering fits, with the entry point for each.

<details>
<summary>Under the hood: Draup tools this prompt typically uses</summary>

`get_account_details_v3`, `get_account_id`, `get_account_key_solution_offerings_v3`, `get_account_priorities_v3`, `get_account_signals_v3`, `get_account_tech_stack_products_v3`, `get_deals_customer_v3`, `get_deals_landing_data`, `get_deals_service_provider_v3`, `get_deals_workloads_v3`, `get_outsourcing_engagement_details_v3`, `get_outsourcing_summary_v3`, `get_product_competitors`, `get_tech_stack_product_data`, `get_tech_stack_trend_v3`, `get_universe_companies_count_v3`, `get_universe_companies_v3`, `talent_demand_visualize_digital_products_v3`, `talent_demand_visualize_job_post_ym_v3`, `talent_demand_visualize_job_title_v3`, `talent_demand_visualize_workloads_v3`

Status: **tested live**. Prompt id: `compete-incumbent-competitor-map`.

</details>

---

[Back to Competitive intelligence](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-team-and-stage) · [Playbooks](../../playbooks/README.md) · [Glossary](../../guides/glossary.md)
