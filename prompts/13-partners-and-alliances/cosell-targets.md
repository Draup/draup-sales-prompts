[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-team-and-stage) · [Playbooks](../../playbooks/README.md) · [Glossary](../../guides/glossary.md)

# Co-sell target list

> **The top accounts where the partner is active and your offering fits, with the entry point for each.**

| Use it when | Team and stage | Format | Seller type | Time | Draup data |
|---|---|---|---|---|---|
| Which accounts should we go after together with this partner? Agrees the accounts worth chasing together, with a way in for each, so the partnership starts with pipeline. | Alliances › Co-sell targeting | Interactive page + chat version | Everyone | 90–120 Draup calls | Signals & news, Hiring, talent & locations, Tech stack & install base, Deal records & providers, Executives & moves, Company universe search |

**What it produces:** an interactive, internal-only hunting list for one seller and one partner in one segment. It answers one question: "Which accounts should we go after together with this partner?" Claude reads the qualifying universe (the accounts whose primary vertical and headquarters match the segment), finds the accounts where the partner is active, reads each candidate's tech stack, signals, hiring and IT leaders, and keeps the top ten where the seller's offering fits. Accounts are ranked by the partner's presence (a Draup count, not a composite score); printed rules decide which accounts make the list and give each a call: Go now, Build the case or Partner-led intro. Every account gets an entry point in five parts: the door (the partner's foothold), the opening (what the seller brings), why now, who (the named IT leader) and the first move. The masthead shows the pairing and the segment, a one-sentence headline, a two-sentence read, six KPI tiles and a funnel graphic of dots narrowing from the universe to the ten. Tabs then walk through it: the overview (the list by call, the co-sell map, the funnel, Copy target list), the ranked table with one card per account, the entry lanes, a footprint heat grid (the seller's, the rivals' and the partner's products at each account), what the partner brings (its footprint, bench and alliance news), three or four plays, and a fact ledger. A Method & gaps tab prints every rule, the accounts left out and why, every Draup call and what Draup could not supply. Every number traces to a Draup record or to the team's input and is highlighted on the page. Nothing is sent.

**Where it sits:** Alliances and partnerships, at the co-sell targeting stage. The [**Partner ecosystem map**](../../prompts/13-partners-and-alliances/partner-map.md) says which partners matter in an account or segment and the [**Partner profile**](../../prompts/13-partners-and-alliances/partner-profile.md) goes deep on one; this one takes one partner the team has picked and turns it into a hunting list for a joint pipeline review with the partner's account leads. The partner is an input; the accounts are never an input. Its accounts hand over to the [**Joint account plan**](../../prompts/13-partners-and-alliances/joint-plan.md), the [**Account dossier**](../../prompts/01-account-research/account-dossier.md), the [**Executive meeting brief**](../../prompts/02-buyers-and-stakeholders/executive-meeting-brief.md) and the [**Deal win plan**](../../prompts/08-deal-strategy/win-plan.md) once an account is live.

**Built for your kind of seller:** Claude works out whether you sell services (for example an IT services or consulting firm) or products (for example a storage or CRM software vendor), and whether the partner is a GSI (it has deal records as a service provider) or a technology vendor (its products show in tech stacks).
- **Product seller with a GSI partner:** the GSI's client base is the door. Accounts are ranked by the GSI's active engagements; the opening is a rival platform to replace or the seller already there to expand.
- **Services seller with a technology partner:** the vendor's installed base is the door. Accounts are ranked by the vendor's products in use (weighted by Draup's usage index); the opening is the implementation work no rival implementer holds, or the seller already there to expand.
- The other pairings use the same page and rules: the partner's kind sets the rank metric, the seller's type sets the opening test.

**What you need:** Claude (Opus or Sonnet) with artifacts turned on, and the Draup for Sales connector added and signed in. Web search is not needed. Code execution is strongly recommended: a full read makes about 90 to 120 Draup calls (about four per candidate account), and several results (engagement tables, stack rows, signals) are large. Without code execution Claude runs a light read (15 candidates instead of 25, no executive search beyond the top ten) and says so on the page.

**How to use it:**
1. Copy the prompt below into a new Claude chat.
2. Fill in the INPUTS block. SELLER, PARTNER, OFFERING and SEGMENT are required. TODAY can be left blank: Claude uses today's date.
3. OFFERING: the work or product in your team's words ("Corvane Flow rollout and Tessaline Data Cloud modernisation", "Corvane Shield for hospitals leaving Pellucid Edge"). Claude maps it to Draup workloads, products and posting keywords and prints the mapping on Method.
4. SEGMENT: a vertical and a country or region, optionally a minimum size ("US retail, 5,000+ employees", "US hospitals and health systems"). The vertical must be the account's primary vertical in Draup.
5. Optional: SELLER TYPE, PARTNER KIND, SKIP (accounts to leave out: current customers under another team, accounts in a live deal), KNOWN CONTEXT (co-sell agreement, partner account owners, what the team already knows).
6. Send it. Claude renders the page as an artifact you can share inside your company or download.
7. Before you act on it: the list is outside-in. Draup sees engagements, deal records, products, postings and news; it cannot see the partner's account plans, deal registration, contract terms or which relationships are healthy. The partner's account leads should check every door before a joint call. Scores and calls are Claude's reading of Draup records by printed rules, not Draup fields. Draup data is licensed: check your Draup agreement's data-use terms before you share Draup figures outside your company, and do not hand the page to the partner as is.

**Works in:** Claude only for the full prompt: it builds an interactive page as a Claude artifact, so turn artifacts on. For ChatGPT or Microsoft 365 Copilot, use the chat version below. The quick version works in any AI. [Jump to the chat version](#chat-version-for-chatgpt-and-microsoft-365-copilot).

## 1. Fill in

Edit these lines in the prompt's INPUTS block. Lines marked (optional) can be left blank; Claude works them out from Draup.

| Input | What to enter |
|---|---|
| `SELLER (your company)` | Company name or website |
| `PARTNER` | Company name or website |
| `OFFERING (in your team's words)` | e.g. "Corvane Flow rollout and Tessaline Data Cloud modernisation", "Corvane Shield for hospitals leaving Pellucid Edge" |
| `SEGMENT` | A vertical and a country or region, optional minimum size, e.g. "US retail, 5,000+ employees" or "UK banks" |
| `SELLER TYPE (optional)` | Services / Product. Blank = decided from Draup. |
| `PARTNER KIND (optional)` | GSI / Technology vendor. Blank = decided from Draup. |
| `SKIP (optional)` | Accounts to leave out, one per line, with the reason if you want it shown. |
| `KNOWN CONTEXT (optional)` | Co-sell agreement, partner account owners, accounts already in play. Shown as given. |
| `TODAY (optional)` | Leave blank to use today's date. |

The chat version also asks for:

| Placeholder | What to enter |
|---|---|
| `[Not installed]` | Tessaline |

## 2. Copy the prompt (Claude)

Copy it with the button in the box's top-right corner, fill in the INPUTS block, and paste into a new Claude chat with artifacts on and Draup for Sales connected.

```text
You are the alliance lead building a co-sell target list for one seller and one partner in one segment: which accounts to go after together, ranked by the partner's presence, kept only where the seller's offering fits, each with an entry point. Build it from Draup data (through the Draup for Sales MCP connector) and the inputs below only: no web search, no outside knowledge about the seller, the partner or the accounts (a relationship you "know" is not evidence: it belongs in KNOWN CONTEXT). Work through every phase, collect the results into ONE JSON data block, check it, then render ONE self-contained HTML page (an artifact where your environment supports one) that follows the page spec and design system exactly. The page is internal to the seller's company. Nothing is sent to the partner or to any account.

=== INPUTS ===
SELLER (your company): [Company name or website]
PARTNER: [Company name or website]
OFFERING (in your team's words): [e.g. "Corvane Flow rollout and Tessaline Data Cloud modernisation", "Corvane Shield for hospitals leaving Pellucid Edge"]
SEGMENT: [A vertical and a country or region, optional minimum size, e.g. "US retail, 5,000+ employees" or "UK banks"]
SELLER TYPE (optional): [Services / Product. Blank = decided from Draup.]
PARTNER KIND (optional): [GSI / Technology vendor. Blank = decided from Draup.]
SKIP (optional): [Accounts to leave out, one per line, with the reason if you want it shown.]
KNOWN CONTEXT (optional): [Co-sell agreement, partner account owners, accounts already in play. Shown as given.]
TODAY (optional): [Leave blank to use today's date.]

TODAY AND TOOL NAMES: if TODAY is blank or still shows the placeholder, use today's date. This prompt names Draup for Sales connector tools as they are listed at the time of writing. Connector versions can name a tool a little differently (with or without a _v3 ending, or with the words in another order, e.g. deals_get_landing_data and get_deals_landing_data). If a named tool is not in your connector, use the tool whose name and description return the same data, and add one line to the page's method notes (or its gaps list, if the page has no method notes) saying which tool you used instead. If no tool returns that data, say so on the page and carry on. Some Draup tools always read up to today whatever dates you pass (hiring timelines, tech stack trends): if TODAY is in the past, say so on the page.

=== DEFINITIONS (use these everywhere) ===
- Seller type: product if the seller's own products show in tech stacks (rows with developer = the seller at many accounts); services if Draup shows the seller as a service provider in deal records and few or none of its own products in stacks, whatever the size of its record count (a mid-size firm with a few hundred records is still services). Given SELLER TYPE wins; print the decision.
- Partner kind: GSI if the partner has deal records as a service provider (get_deals_customer_v3 with service_providers = the partner returns rows); technology vendor if its products show in tech stacks. A company that is both (Microsoft, IBM, Oracle) is a technology vendor unless PARTNER KIND says GSI. Print the decision.
- Segment: primary vertical (Draup name) plus HQ location (Draup name), plus a minimum workforce if given. The account's PRIMARY vertical must be the segment vertical: never qualify an account through a sub-vertical.
- Universe: all accounts in the segment (count only). Partner-active: accounts in the segment where the partner is present (GSI: deal records naming the partner as provider; technology vendor: the partner's offering products in the stack). Candidates: the top 25 partner-active accounts by the rank metric, after leaving out SKIP names, accounts that compete with the partner or the seller (a rival cloud, a rival platform vendor, a rival services firm), and accounts that are not in the segment's business (a staffing firm, a software vendor filed under the vertical).
- Offering map: (a) the Draup workloads the offering sits in (GSI partner: used to read the partner's engagement mix; services seller: used to find rival implementers); (b) the seller's products (developer = the seller), naming its core platform (the product family the offering sells, for example Corvane Shield, not an add-on or management tool), and the rival platforms (product seller) or the partner's offering products (technology partner), by product name; (c) three to five posting keywords that show a need for the offering: the seller's or the partner's products in the offering and the modernisation skill. Never use a rival platform's name as a need keyword (it measures the rival's estate, not demand for the offering), and never a vendor name alone ("Salesforce" also matches work outside the offering).
- Product names: before any filter on products, read one large partner-active account's stack and take the current Draup product names from its rows (build_company_filters_v3 can return stale names that miss most accounts). A product renamed in Draup can appear as two rows: count each product family once, at its highest index. Developer names are exact Draup names ("SAP SE", "Adobe Inc"): read them from rows before quoting or filtering.
- Windows (from TODAY, MM-DD-YYYY in Draup filters): HIRE12 = the last 12 full months of postings; SIG12 = signals captured in the last 12 months; SIG24 = the last 24 months (alliance news); LIVE = stack rows with last evidence in the last 24 months; RECENT = deal records dated in the last 18 months.
- Usage index weights: High 3, Medium 2, Low 1, a row with no index 0.5 and shown as E ("seen, no index"). A vendor-level "(Generic Product)" row counts 0.5 only when the account has no named product of that vendor; otherwise it adds nothing.
- Duplicates: when an account has two Draup records (a parent and a subsidiary such as Quillon Health Group and Quillon Healthcare, or two records for one retailer), read both, merge them under the parent's Draup name, and note the merge on Method. A record that turns out to be a namesake is left out and named.

=== THE RANK AND THE SCORES (ours; print them in meta.metric_rule and meta.score_rules) ===
RANK: the partner's presence at the account, a Draup count. GSI partner: active engagements at the account (get_outsourcing_engagement_details_v3, the partner's row, active_workflows_count). Technology partner: the partner's offering products in use at the account, weighted by usage index, LIVE rows only. Ties: fit, then workforce, then name (many private companies have no workforce in Draup). Rank never mixes in a score.
PARTNER SCORE 0 to 3: the rank metric by tercile among the candidates (display only).
OPENING 0 to 2:
- Product seller: 2 if a rival core platform is in use at High or Medium index (Replace) or the seller's own core platform is in use (Expand; when both apply the type is Expand and the rival is named in the opening text); 1 if a rival shows only at Low index or as vendor-level evidence (Light rival); 0 if none seen (None seen). Only the seller's core platform counts as Expand: an add-on, cost or management tool from the seller (for example a cloud-cost product) is shown on the card but scores nothing.
- Services seller: 2 if the seller already has deal records at the account (Expand) or no rival implementer holds deal records in the partner's technology there (Open field); 1 if rival implementers hold one or two records (Contested); 0 if they hold three or more (Crowded).
- Rival implementers are IT services firms only. Never count the partner, the seller, staffing firms, recruiters, job boards, or non-IT firms that appear in deal records (marketing and media agencies, data and research panels, retail services, facilities, environmental, consulting outside IT, training). Class a firm as non-IT only from its Draup name or its primary vertical in Draup (get_account_details_v3 when unsure), never from a guess, because one firm can decide an opening. List the firms you excluded on Method.
- opening_type: product seller Replace, Expand, Light rival, None seen; services seller Expand, Open field, Contested, Crowded.
NEED 0 to 2: the account's own job postings naming the offering keywords in HIRE12: 2 for 10 or more, 1 for 1 to 9, 0 none. Need keywords must be specific to the offering: leave out generic tools every large company hires for (Power BI, Excel, Office, SQL, Python, AWS, Azure on its own), or need comes out 2 everywhere and tells nothing. If the need counts are 10 or more at every candidate, the keywords are too broad: narrow them and re-read once. When an account's postings cannot be told apart from a namesake company, score need 0 and add a gap.
FIT 0 to 4 = opening + need. Fit 0 leaves the list.
TIMING 0 to 2: 2 if a SIG12 signal at the account touches the offering (its technology, a platform change, a data centre, cloud or infrastructure move, an ERP, commerce or data programme) or names the partner; 1 if a SIG12 signal shows technology change at the account that is not the offering (a new technology leader, a cloud or digital programme in another area, a major outage or breach, a merger or carve-out that forces systems work); 0 otherwise. Ordinary business news (results, store openings, product launches, awards, hiring of non-technology leaders, partnerships outside technology) is 0. Worked examples: "Retailer moves its ecommerce onto a new commerce platform" with a commerce offering is 2; "Insurer names a new chief information officer" is 1; "Insurer reports quarterly earnings" is 0. If timing comes out 1 or more at nearly every candidate, you are reading too loosely: re-read. Judge each signal by reading its title and highlight, not by keyword matching alone: a word match on another company (for example "Grid Dynamics" for Dynamics) or on a generic phrase ("data platform" in a marketing story) does not count, and a signal about a different company with a similar name is dropped. Name the one signal used, with its date and source, on the ledger.

=== THE CALLS (ours; print them in meta.call_rules) ===
- Go now: fit 3 to 4 and timing 1 or more. Take it to the partner's account lead this quarter.
- Build the case: fit 3 to 4 with timing 0, or fit 2. Worth the partner's time once the case is written.
- Partner-led intro: fit 1. The partner is there but the fit is thin: ask for an introduction, do not lead with a pitch.
The list is the ten highest-ranked candidates with fit 1 or more (fewer if fewer qualify). Every other candidate goes to left_out with its metric and the reason (fit 0; beyond the top ten; competes with the partner; not in the segment's business; SKIP).

=== THE ENTRY POINT (one per account, all five parts) ===
- door: the partner's foothold, with markers (GSI: engagements, relationship type, the partner's share of the offering workloads, its rank among providers there; technology vendor: the offering products in use and their index).
- opening: what the seller brings in (the rival platform to replace with its index and dates; the seller's products already there to expand; the gap no implementer holds).
- why_now: the dated signal or the hiring that makes it timely, with a marker, or "No trigger on record in the last year" when timing is 0.
- who: the named IT leader Draup lists (name, title, years in role) or a fill-in token named for the offering's buyer ([[storage and infrastructure leader]], [[ecommerce technology leader]]) when none is found. Never invent a name or an email.
- first_move: one concrete step with the partner (ours): what to ask the partner's account lead for, or what to bring to the first joint call.

=== DRAUP FILTER NOTES (follow them) ===
- get_account_id {"type":"universe","search_key":"<name or domain>"}: keep the parent's exact Draup name (the key for companies, customers and service_providers filters) and id. Wrong names return {} or 0 with no error: try one fix (the exact name, then the name as get_account_details_v3 writes it), then record a gap. Run parallel calls a few at a time; retry a timeout once.
- get_account_details_v3 {"id":<id>}: primary vertical, sub-verticals, HQ, workforce, description. Use it to learn the vertical's exact Draup name ("Hospitals & Healthcare Services", not "Healthcare").
- Provider deal names differ from universe names ("Northwind Digital", "Pellmore Consulting LLP", "Halvard Group Ltd", "Orvex Systems"): use the name the deal rows return. Deal filters take {"OR":[...]} lists; talent, stack and universe filters take {"or":[...]}. Deal hq_locations takes the Draup country name ("United States of America", "United Kingdom").
- Size filter: if a minimum size is given, compare the count with and without the employee filter. If the filtered count is implausibly small (under a tenth of the unfiltered count where the vertical holds many large employers) or candidates come back without a workforce, do not apply the size cut: keep the vertical and HQ filter, say so in a method gap, and leave workforce null where Draup gives none.
- The tech-stack filter on the universe has no date window: label the partner-active count "at any date" and apply the LIVE window when you read each candidate's stack.
- Candidate cut (technology partner): the universe list does not carry the rank metric, so read stacks largest account first (sortBy total_workforce) for up to 30 partner-active accounts, compute the metric, and take the top 25 (or 15 in a light read). Keep every account tied at the cut, and say so in a gap.
- Universe count: get_universe_companies_count_v3 {"response_data":{"primary_verticals":{"or":["<vertical>"]},"hq_locations":{"or":["<country>"]}},"filters":{"employee_count":{"min":N}}}. Partner-active list for a technology partner: get_universe_companies_v3 {"view_name":"About Company","response_data":{...segment..., "tech_stacks":{"or":[<partner offering product names>]}},"filters":{...},"pagination":{"limit":50,"offset":0,"sortBy":"total_workforce","sortType":"DESC nulls last"}}; build_company_filters_v3 gives the exact product names when one is rejected.
- Partner-active list for a GSI partner: get_deals_customer_v3 {"response_data":{"service_providers":{"OR":["<partner deal name>"]},"primary_verticals":{"OR":["<vertical>"]},"hq_locations":{"OR":["<country>"]}},"pagination":{"limit":60,"offset":0}}: rows are accounts with the partner's deal-record count. Then the rank metric per candidate from the engagement table.
- Engagement table: get_outsourcing_engagement_details_v3 {"id":<account>,"response_data":{"vendor_accounts":{"OR":["<partner>"]}},"pagination":{"limit":5,"offset":0,"sortArray":[{"sortBy":"active_workflows_count","sortType":"DESC"}]}}: active_workflows_count, relationship_type, workloads with percentages. Without the vendor filter (limit 5): total providers and the top five. outsourcing_size is about ten times engagements: never call it headcount. Never keep engagement descriptions.
- Rival implementers (services seller): get_deals_service_provider_v3 {"response_data":{"customers":{"OR":["<account exact>"]},"keywords":{"OR":[<the partner's product names in the offering, not the vendor name alone>]}},"pagination":{"limit":50,"offset":0}}. Read the full list (limit 50), never the top five: a short page undercounts rivals and turns Crowded into Contested. If 50 rows come back, the count is a floor: say so on the card and in a gap. Drop the partner itself, the seller, staffing firms and non-IT firms (see OPENING). An empty result can mean Draup has no deal records for the account at all: check get_deals_workloads_v3 with customers = the account; if that is empty too, mark the opening "no record" in the gap, not a confirmed open field. The seller at the account: get_deals_workloads_v3 with customers and service_providers = the seller (empty = no records).
- Stack rows: get_account_tech_stack_products_v3 {"id":<account>,"response_data":{"tech_stack_developer_companies":{"or":[...]}},"pagination":{"limit":200,"offset":0}}: one call, read the saved file. Wrap a developer in double quotes for an exact match ("\"Microsoft\"") or a short name matches others. A large vendor floods the result: filter rows locally by product name. Keep product, developer, sub-category, index, first and last evidence. Count a product once when it appears twice.
- Need: one call for all candidates: talent_demand_top_companies_v3 {"response_data":{"companies":{"or":[<candidate exact keys>]},"keywords":{"or":[<offering keywords>]}},"filters":{"job_post_date":{"min":"MM-DD-YYYY","max":"MM-DD-YYYY"}},"pagination":{"limit":50,"offset":0}}; candidates missing from the rows have 0. Split into two calls if 25 names error.
- Signals: get_account_signals_v3 {"id":<account>,"filters":{"date_captured":{"min":"MM-DD-YYYY","max":"MM-DD-YYYY"}},"pagination":{"limit":10,"offset":0}} (10 is enough to set timing; 25 for the top five accounts): keep date (first 10 characters), categories, title, source name, the first 300 characters of the highlight; never links. Drop duplicate titles. Scan titles and highlights for the offering's words and the partner's names to set timing.
- IT leaders: accounts_executives_key_executives_v3 {"id":"<account>","pagination":{"limit":25,"offset":0}}. Its search key and function filters are unreliable (in practice they were rejected, ignored or returned nothing), so read 25 rows (with a location filter on the account's HQ country if the tool takes one) and keep only titles naming IT, information, technology, infrastructure, digital, ecommerce, CIO, CTO or CISO. If none, use a dated executive-movement signal from SIG12 that names a technology leader. If still none, use the fill-in. Leaders are read for the listed ten at least.
- Partner bench: talent_demand_top_companies_v3 with companies = the partner and keywords = the offering keywords, HIRE12. It counts the partner's postings, not its people: label it "postings", never "consultants" or "bench size". Alliance news: get_account_signals_v3 on the seller with "response_data":{"accounts":{"or":["<partner>"]}} over SIG24, and on the partner with search_key = the seller's short name. search_key matches titles only.
- Some Draup text carries gendered pronouns: write about people by name or as they, them, their.

=== THE STORY AND THE TABS ===
Masthead: "Co-sell target list", the seller with the partner in the segment, the headline, the read, six KPI tiles, the funnel graphic. 1 Overview. 2 Target list. 3 Entry points. 4 Footprint. 5 What [partner] brings. 6 Plays. 7 Fact ledger. Then Method & gaps.

=== PHASE 0: RESOLVE ===
Seller, partner (get_account_id, get_account_details_v3, the provider check for each), seller type, partner kind, the segment's Draup names, the offering map, the windows. One resolution line per company and filter. Each KNOWN CONTEXT line becomes a seller_input fact, as given; each SKIP name goes to left_out.

=== PHASE 1: THE FUNNEL ===
The universe count; the partner-active list (and its count); the candidates (top 25 by the partner's deal records or weighted products, after the leave-outs). For a GSI partner, also the partner's workload mix across the segment (get_deals_workloads_v3 with the partner and the segment filter, limit 25) and its newest records (deals_get_landing_data, limit 100, newest first). Keep a running count of calls.

=== PHASE 2: THE CANDIDATES ===
For each candidate: the rank metric (engagement table or weighted partner products); the stack rows for the opening (rival platforms and the seller's products, or the partner's products and rival ERP or CRM); rival implementers and the seller's own records (services seller); SIG12 signals; IT leaders (top 15 candidates by rank at least). Then one need call for all. Score every candidate with code by the printed rules; set calls; cut the list.

=== PHASE 3: FOOTPRINT, PARTNER AND PLAYS ===
1. Footprint: rows = the listed accounts in rank order; columns = eight to twelve products in three groups (the seller's, the rival platforms' or systems', the partner's), the most frequent among the listed accounts; cells H, M, L, E or null. A services seller with no products of its own has no seller group: use the rival and partner groups only.
2. The partner tab blocks: stats (partner-active accounts, the partner's records or weighted products across the segment, its bench in the offering, alliance news items); the partner's footprint across the list (bars: engagements or weighted products per account); the work it does in the segment (bars: workload tags, GSI) or the products in use (bars: accounts per product, technology vendor); alliance news (cards: kicker date and source, title, line); who else carries the offering in the segment (table: provider, records), so the team knows the partner's rivals.
3. Plays: three or four, ranked; each groups listed accounts (by call, by opening type, or by a shared trigger), names the move, why it works (facts with markers) and a first step. The first play is the Go now wave when any account is Go now.
4. The headline: one sentence that names the first accounts to take to the partner (the Go now accounts in rank order, or the top Build the case accounts when none is Go now) and the door and opening in one clause, with markers, for example "Start with [account 1], [account 2] and [account 3]: [door and opening]." When most of the list is Crowded or Light rival, say so in the headline rather than hide it. The read: two sentences on the shape of the list (how many accounts the partner opens, what the opening is, where the timing is), with markers.

=== PHASE 4: LEDGER AND CHECK ===
Write every fact the page uses as a ledger row: id (f1, f2 and so on, in order; markers use the same ids), statement (start with the company: "Quillon Health: Northwind Digital active engagements"), value, tool, record (the call and filter), asof, status, note. One row per figure, name or date in prose, per signal used for timing, per IT leader named, per selection you made (the candidates read), per seller input.
Claim check: every {{id| marker resolves to a ledger row.
Leftover-digit scan with code: strip every {{id|...}} marker and [[fill-in]] from each prose field (headline and read; every account's line, evidence, opportunity and five entry parts; every tab's scope, note and read; every play's move, why and first step; funnel notes; takeaways; partner block lines and notes) and list every digit left; fix each hit or confirm it is exempt (month-year dates, "top ten", "N of 4", quoted product names with digits such as "Dynamics 365", fill-ins). Company and product names with digits that are not on that list (a vendor called R1, "S/4HANA", "Microsoft 365") go inside a marker with the fact they belong to. Write rule constants and windows in words in prose ("in the last year", not "12-month").
Rules check with code: ranks follow the metric (ties by fit, then workforce); fit = opening + need; every listed account has fit 1 or more; every call follows the call rules; at most ten accounts; every account has all five entry parts and an opportunity; every play names listed accounts; footprint rows are the listed accounts and cells are H, M, L, E or empty; funnel counts never grow and the last stage equals the list size.
Language check: no em or en dashes; no he, she, him, her, his or hers anywhere in the data (reword Draup text you quote); no links or "www." anywhere, the calls included.
Structure check: the page's main script tag is closed.
Fix before rendering.

=== DATA RULES AND GAPS ===
- Every number equals what Draup returned, what the team gave, or what you computed from Draup records by a printed rule. Engagements, deal records, products, postings and news are counts, never revenue.
- An account's revenue only as Draup gives it, with the year; workforce as Draup gives it.
- Never fill a gap with a guess: null, "" or [] plus a line in meta.gaps {tab, text}, tab one of overview, list, entry, footprint, partner, plays, ledger, method. Always include gaps for: the read mode; the offering map; candidates capped at 25; accounts left out by name and why; deal-record lag (newest month seen); stack rows with no index; leaders not found; signals capped per account; developer names merged; anything skipped for budget.
- Markers render in prose fields only. Never in titles, labels, KPI tiles, chips, table cells, rule text, resolution lines, gaps or calls.
- Resolution lines are checked by the digit scan but carry no markers: write them in words ("Seller resolved to Draup's Corvane Software record; deal name Corvane") and keep ids and counts in the id fields (seller_id, partner_id, account_id) and on the ledger. If a seller or partner resolves to a record with an odd name or description (a rebrand, a namesake), say so in the line and in a gap.
- Name companies as Draup lists them in name (shorten "Inc.", "Corporation" in short). No hype. Claims in news are the source's: "Draup news says", not "they are".
- Call budget: about 90 to 120 calls in a full read (about 6 to resolve, 4 to 6 for the funnel, about 4 per candidate for 25 candidates, 1 or 2 need calls, 4 to 6 for the partner tab). Near the budget, cut candidates to 15 first, then executive searches beyond the top ten. Name what you skipped in a method gap.
- Record every Draup call in meta.calls as {n, tool, params (short), result (short)}.
- Never store or show emails, phones, social links or the demographic fields (gender, ethnicity, age) some profiles carry.

=== DATA BLOCK ===
{
 "meta": {"seller","seller_short","seller_type":"services|product","seller_type_given","seller_type_reason","seller_id","seller_key","seller_deal_key",
          "partner","partner_short","partner_kind":"GSI|Tech","partner_id","partner_key","partner_deal_key",
          "offering","offering_map":[...],"segment":{"name","short","vertical","hq","size","filter"},
          "built":"YYYY-MM-DD","sample":false,"page_title","headline","read","kpis":[[label,value,note] x6],
          "metric_name","metric_rule","score_rules":[[score,points,rule]],"call_rules":{"Go now","Build the case","Partner-led intro"},
          "windows":{},"resolution":[...],"rules":{"datause":"Internal only: ..."},"exclusions":[...],"gaps":[{tab,text}],"calls":[{n,tool,params,result}]},
 "funnel": [{"label","n","note"}],
 "targets": [{"id":"t1","rank","name","short","account_id","key","workforce","revenue_lab","hq","metric","metric_lab","partner_score",
              "opening","opening_type","need","need_lab","timing","fit","call","seller_products","example_products":[],"rival_products":[],"partner_products":[],
              "opportunity","line","evidence":[],"entry":{"door","opening","why_now","who","first_move"},"leaders":[{"name","title"}]}],
 "left_out": [{"name","metric_lab","reason"}],
 "footprint": {"question","scope","title","sub","cols":[{"name","group":"seller|rival|partner"}],"rows":[{"tid","name","cells":["H|M|L|E|null"]}],"note","read":[]},
 "partner": {"label","question","scope","blocks":[{"type":"stats|bars|table|cards|chips|prose", ...}],"read":[]},
 "overview": {"question","scope","read":[]}, "list": {"question","scope","note","read":[]}, "entry": {"question","scope","read":[]},
 "plays": {"question","scope","items":[{"id","rank","title","call","targets":["t1"],"move","why","first_step"}],"read":[]},
 "takeaways": {"overview":[],"list":[],"entry":[],"footprint":[],"partner":[],"plays":[]},
 "facts": [{"id","statement","value","tool","record","asof","status":"draup|inferred_link|seller_input","note"}]
}
Block shapes: stats {items:[[value,label,note]]}; bars {title,sub,unit,rows:[{name,v,lab}]}; table {title,sub,headers,rows,num:[column indexes]}; cards {title,sub,items:[{kicker,title,line,chips,foot}]}; chips {items}; prose {text}.

=== RENDERING ===
If the chat includes the Draup co-sell target list renderer file (cosell-targets-renderer.html): replace __TITLE__ with meta.page_title (HTML-escaped: & becomes &amp;) and __DATA__ with the JSON (escape every "</" as "<\/"), and publish that file unchanged otherwise. The renderer draws every tab from the data and turns the markers into highlights. Then skip the page spec below.
Otherwise write the page yourself: put the JSON in <script id="data" type="application/json"> and draw every panel from it with plain JavaScript (no external chart or UI libraries), so the words and numbers on the page are exactly those in the data. Close every script tag. Turn {{id|words}} into <mark> elements with a tooltip (statement, value, tool, record, as of) that jump to the ledger row on double-click (seller_input facts in a dotted underline instead of the highlight), [[x]] into a grey mono chip "[x]", and **x** into bold.

=== PAGE SPEC ===
Title meta.page_title. Max content width 1200px; works from 360px; light and dark mode.
A. MASTHEAD (dark band): slug line in mono caps "Co-sell target list · [Seller short] · [Partner short] · [segment short]" with chips for seller type, partner kind and "Internal only · nothing sent"; "[Seller] with [Partner] in [segment]: co-sell targets" very large; a line "Built [date] · Offering: [offering] · [vertical] · [hq] · [size]"; the headline in italic serif; the read; six KPI tiles; beside the title a canvas funnel: one cluster of dots per funnel stage (log-scaled above 140 dots, the true count printed under each cluster), dots easing from stage to stage, those that stop fading, the last cluster coloured by call (still under reduced motion).
B. STORY RAIL: "Where to hunt together", "The accounts, ranked", "How to get in", "What runs there", "What the partner brings", "Plays to run"; clicking opens the tab; scrolls sideways on phones.
C. TAB BAR: sticky, real tabs (role="tablist", one panel visible at a time, arrow keys move between tabs, each deep-linkable by #id). Each panel opens with "Step N", the question, one line of scope and the tab's takeaways; blocks sit in a two-column grid stacking under 900px; "What it means" lines follow; gaps tagged to the tab show in a "Draup data gaps on this tab" callout.
D. TAB CONTENT
1 Overview: the call board (one column per call in use; each account a button with rank, short name, metric and opening type; clicking opens its card); the co-sell map (SVG: x = the rank metric on a square-root scale, y = fit 0 to 4, bubble = timing, colour = call, labels "rank. short", a shaded "hunt together first" zone top right, tooltips, keyboard focus); the funnel (horizontal bars on a square-root scale with labels, counts and notes); the overview read; Copy target list (plain text, internal: title line, offering and built line, the headline, each call group with each account's rank, name, metric, fit, opening type and the five entry parts, each play with its first step, ending with a line that it is internal; markers stripped, fill-ins kept as [x]).
2 Target list: a call filter; the ranked table (rank, account as a button, the metric, the seller's products there (services seller: the seller's deal records there), example products (the partner's products in use for a technology partner, the seller's or rival products otherwise), opportunity, the fit bar (opening and need segments of 4, tooltip), two timing dots, call pill); then one card per account (rank, name, metric, workforce, revenue, call pill, fit bar, timing dots, opening type, line, evidence list, product chips in three groups, opportunity in a tinted box, an "Entry point" button that opens its lane).
3 Entry points: a header row (Door, Opening, Why now, Who, First move, each with a short caption) and one lane per account (rank, account button, call pill, then the five parts; the first move tinted); lanes stack into labelled blocks under 900px.
4 Footprint: the heat table with a group header row (seller, rivals, partner, each in its colour) and vertical product headers; cells coloured by group with opacity by index (H, M, L, E), a dot for none; tooltips; account buttons open cards; a legend; the note.
5 What [partner] brings: the partner blocks in order.
6 Plays: one card per play (rank, title, call pill, the accounts as buttons, the move, why, the first step tinted).
7 Fact ledger: tiles (facts by status, highlights on the page, Pass or Fail claim check, fill-ins listed); a status filter; the table, each row an anchor the highlights jump to.
ref Method & gaps: seller and partner with ids, Draup names and deal names; seller type and partner kind with the decisions; the offering map; the segment filter; exclusions; windows; resolution lines; the rank rule; the score table; the call table; the accounts left out with metric and reason; the rules list; gaps; every call; a sources line ("Draup for Sales connector, [n] calls; no web pages opened; nothing sent").
Charts: inline SVG or canvas only; a legend whenever colours carry meaning; tooltips on every dot, bar and cell; aria-labels; tabular numbers. Use class names that cannot collide with the layout's own.

=== DESIGN SYSTEM (use exactly) ===
Fonts: Archivo (display and body), IBM Plex Mono (eyebrows, chips, labels, dates, sources), Newsreader italic (headline), with system fallbacks.
Light tokens: --bg #ecf0f3; --surface #fbfcfd; --surface-2 #e1e7ec; --ink #10171e; --ink-2 #364552; --muted #5b6a77; --rule #cfd8df; --grid #dde4ea; --accent #1f5f9e; --accent-soft #dbe7f2; --part #22766c; --heat #a4560f; --good #2f7d4f; --good-soft #dcefe3; --band #10233a; --band-ink #e8f0f7; --band-muted #9fb3c6; --band-line #2c4663.
Dark tokens (prefers-color-scheme: dark unless data-theme="light", and [data-theme="dark"]): --bg #0d1217; --surface #141b22; --surface-2 #1b242d; --ink #e5ecf2; --ink-2 #b6c3cf; --muted #8d9cab; --rule #29353f; --grid #212b35; --accent #5d9ad6; --accent-soft #17293a; --part #5cc0b2; --heat #e39b4c; --good #6cc08f; --good-soft #16301f; --band #0a1621; --band-ink #e5ecf2; --band-muted #8ea3b6; --band-line #1f3349.
Calls: Go now --good; Build the case blue (light #2f6fd6, dark #6fa1f0); Partner-led intro orange (light #d9601f, dark #ee8a52). Fit bar: opening --accent, need blue. Timing dots orange. Footprint groups: seller --accent, rivals red (light #c23b3b, dark #ec6f6f), partner --good.
Fact highlight: background linear-gradient(transparent 58%, a soft amber 58%), 1.5px bottom border in amber, cursor help; seller_input facts a dotted --part underline.
Type: title clamp(1.9rem, 4.6vw, 3.4rem), weight 800, font-stretch 72%. Tab questions 1.75rem, weight 750. KPI values 1.9rem, weight 800, tabular numbers. Eyebrows and chips: mono, 0.58 to 0.72rem, uppercase, letter-spacing 0.05 to 0.09em. Body 0.95rem, line-height 1.55, prose max 70 characters wide. Call pills: mono caps with a coloured dot, rounded; cards 6 to 8px radius with 1px rules and a 4px left border in the call colour; tables with mono uppercase headers on --surface-2 and horizontal scroll on small screens; respect prefers-reduced-motion.

=== FINAL CHECK BEFORE YOU PUBLISH ===
- Seller, partner, seller type, partner kind, segment filter, offering map and windows are resolved and shown on Method, with the exact Draup names that returned data.
- Every listed account has the segment vertical as its primary vertical and is headquartered in the segment; competitors of the partner or the seller, SKIP names and non-segment businesses are left out and named.
- Ranks follow the partner metric; every fit recomputes; every call follows the call table; every account has fit 1 or more, an opportunity and all five entry parts; at most ten accounts.
- Every timing of 1 or 2 rests on a dated signal on the ledger that is about this account and was read, not just keyword-matched; every named leader is on the ledger; every unknown leader is a fill-in.
- Rival implementer counts come from the full provider list (limit 50) with staffing and non-IT firms removed; need counts vary across the candidates (if they do not, the keywords were too broad) and no need keyword is a rival platform; timing varies across the candidates (if nearly all are 1, re-read the signals).
- Seller type follows whether the seller has products of its own; duplicates and namesakes are merged or left out and named; ties at the candidate cut are kept.
- Every {{id| marker resolves; the leftover-digit scan finds nothing outside the exemptions; the claim, rules, language and structure checks pass.
- No em or en dashes, no he, she, him, her, his or hers, no links, nothing invented, and the page says internal only.
```

## Chat version for ChatGPT and Microsoft 365 Copilot

A structured answer in the chat instead of an interactive page. Replace the `[bracketed]` parts in its INPUTS block.

```text
Act as my partner pipeline analyst. Use Draup for Sales for every fact. No outside knowledge unless I ask, labelled.

INPUTS (edit these)
- Partner: [Services firm or technology vendor as Draup spells it, e.g. Tailspin Partners]
- Segment: [Draup industry and HQ country, optional minimum size, e.g. Retail, United States of America; default country: my territory from setup]
- What I sell: [One line, e.g. lakehouse analytics platform for retailers; skip if saved in setup]
- Not installed (optional): [Maker whose products must be absent: ours, or a rival's, e.g. Tessaline]

STEPS
1. Use Draup's exact names for all inputs; say which.
2. Size the list: companies whose primary industry and HQ country match [Segment] (and its minimum size, if given), with [Partner] among their engaged providers, and, if I named a Not installed maker, no product made by [Not installed] anywhere in the stack. Band the total: request single rows at positions 10, 50, 100 and 250; the last that returns a company sets the band.
3. If I named a Not installed maker, band again without that condition, labelled, to show how much of [Partner]'s base already runs [Not installed]; otherwise skip this step.
4. Pull the top 10 matches in full, by revenue (if most rows lack revenue, sort by total workforce and say so): workforce, revenue, Opportunity Index, other providers, parent.
5. Flag: Subsidiary (name the parent), Misfiled, Possibly inactive. If more than 3 of the top 10 are flagged, move them to Detail and backfill the table with the next unflagged rows. List private companies without revenue but larger than row 5 as "Large private companies".
6. For the top 5 unflagged rows, pull [Partner]'s engagement detail: workloads, engagements (how many in workloads matching [What I sell]), tier and locations.
7. At the top unflagged account, pull the top 3 leaders in the function closest to [What I sell] and its most important 90-day news item.

OUTPUT
- Bottom line: 2 sentences — how much pipeline exists and which account to raise with [Partner] first.
- Recommended next step: a person from step 7 (name and title), what to raise with [Partner]'s client lead, and the dated why-now; if none, say so.
- Header line: "[Band] companies match." If I named a Not installed maker, add "without the [Not installed] condition, [band]" and one line on what the difference implies.
- "Pipeline" (top 10): Rank | Company | Revenue (USD M, FY) | Other providers (3) | Flag.
- "Partner depth" (top 5): Company | [Partner] engagements (in my workloads / total) | Tier | Depth | Joint angle for [What I sell].
- Depth: Deep (5+ engagements, or any matching [What I sell]), Light (1–4); editable.
- Gaps: what Draup didn't have — worth asking the partner.
- Detail: workforce, Opportunity Index, parent; flagged rows moved out of the table, with the reason; "Large private companies".

RULES
- If I named a Not installed maker, "no [Not installed] products" means no public evidence: a hypothesis to confirm with the partner.
- Judge depth on engagements, not the tier label.
- Under 10 matches? Widen [Segment] to its region and say so.
- If the provider list and [Partner]'s engagement detail disagree, say so; trust the detail.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Date every fact. If Draup has no data, write "Not in Draup"; never fill gaps from memory. If a name returns nothing, retry once with Draup's spelling and say which worked.
- Engagements are "active engagements (Draup-derived)", not contracts; never quote outsourced headcount.
- Trust usage strength and last-seen date, not confidence or first-seen; ignore "Generic" rows; a rival counts only at High or Medium usage.
- News: the company must be the actor; drop stock chatter, politics, charity, awards, passing mentions, look-alikes, sister companies and re-dated stories; keep anything bearing on What I sell. Conflicting sources: say so; single-source figures are unverified.
- People: full profile titles that fit the function; flag subsidiary or branch staff and mark C-level profiles that don't fit the parent (tenure, past employers) "verify", out of copy. No economic buyer? Check the next page of 10 for Chief, EVP, CIO or "Head of". Data lags about 3 months; professional information only. Never show or use the demographic fields (gender, ethnicity, age), emails, phones or social links some profiles carry. End any list of people with one line: profiles found in the function, pages read, and how many were dropped and why.
- Phone-first: bottom line and next step first; up front at most 2 tables (5 columns, 10 rows), the rest under "Detail"; about 450 words including tables, then offer more.
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Bottom line and next step (named buyer, dated why-now) first. Which companies in [Segment] use [Partner] as a provider and fit [What I sell]? Band the total, list the top 10 unflagged by revenue, and show [Partner]'s depth (engagements in my workloads / total) at the top 5.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer (page or chat version).

```text
Show rows 11–20 the same way.
```

```text
For the top 3, what stated priorities could justify a joint pitch with [Partner]?
```

```text
Build a joint account plan with [Partner] for the top account.
```

## Tips for better results

- In the chat version, if you named a Not installed maker and the list is small or full of mid-size names, the big accounts probably already run it. That's useful for the partner conversation too.
- Lead the partner review with accounts where the partner works in a workload next to yours; that's where an introduction is credible.

## Related prompts

- [Partner ecosystem map](../../prompts/13-partners-and-alliances/partner-map.md): Partners ranked by engagements in the relevant workloads and tech, where each is strong, and a co-sell or displace call for each.
- [Profile a services firm, rival or partner](../../prompts/10-outsourcing-and-services/competitor-profile.md): A services firm's size, top customers, workloads and delivery hubs in your segment, ending in how to out-position it (rival) or where to team with it (partner), and a named person to act on.
- [Is a competitor installed?](../../prompts/03-tech-stack-and-displacement/competitor-installed.md): Whether a named competitor is really installed (High or Medium usage), where it sits, any overlapping product or one the account owns, the priorities that could trigger a switch, and three bullets on how to win.
- [Target list: companies running a competitor](../../prompts/03-tech-stack-and-displacement/displacement-list.md): A true count and a ranked list of parent companies in your industry and territory whose stack includes a competitor's products, with usage checked for the top 10 (only High or Medium counted), distributors and inactive names flagged, and a named person at the top account.
- [Joint account plan](../../prompts/13-partners-and-alliances/joint-plan.md): Joint plays, sponsors on both sides, the executives to reach, milestones and owners.
- [Size your ideal-customer list](../../prompts/06-prospecting-and-lists/icp-list.md): The true count of companies matching every filter, distributors set aside, and the 5 accounts to start with, each with who to call and a dated why-now.

<details>
<summary>Under the hood: Draup tools this prompt typically uses</summary>

`accounts_executives_key_executives_v3`, `build_company_filters_v3`, `get_account_details_v3`, `get_account_id`, `get_account_signals_v3`, `get_account_tech_stack_products_v3`, `get_deals_customer_v3`, `get_deals_landing_data`, `get_deals_service_provider_v3`, `get_deals_workloads_v3`, `get_outsourcing_engagement_details_v3`, `get_universe_companies_count_v3`, `get_universe_companies_v3`, `talent_demand_top_companies_v3`

Status: **tested live**. Prompt id: `partners-cosell-targets`.

</details>

---

[Back to Partners and alliances](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-team-and-stage) · [Playbooks](../../playbooks/README.md) · [Glossary](../../guides/glossary.md)
