[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-team-and-stage) · [Playbooks](../../playbooks/README.md) · [Glossary](../../guides/glossary.md)

# Partner ecosystem map

> **Partners ranked by engagements in the relevant workloads and tech, where each is strong, and a co-sell or displace call for each.**

| Use it when | Team and stage | Format | Seller type | Time | Draup data |
|---|---|---|---|---|---|
| Which GSIs and technology partners are active in this account or segment, and which fit our play? Shows which partners already hold sway in an account, and whether to team up or compete. | Alliances › Partner discovery | Interactive page + chat version | Everyone | 35–75 Draup calls | Signals & news, Hiring, talent & locations, Tech stack & install base, Deal records & providers |

**What it produces:** an interactive, internal-only map of the partners around one play, for one seller, at one account or across one segment. It answers one question: "Which GSIs and technology partners are active in this account or segment, and which fit our play?" Every partner is scored by printed rules on Draup records and given a call: Co-sell, Recruit, Develop, Team, Displace or Watch. The masthead shows the seller and the scope, a one-sentence headline (who to bring in first, who is in the way), a two-sentence read, six KPI tiles and a ring graphic with the seller at the centre and each partner a node sized by its score and coloured by its call. Tabs then walk through it: the overview (the call list, the ecosystem quadrant, Copy partner brief), the first partner list with its four factor scores and one card per partner (where it is strong, the evidence, the alliance on record, the ask), the second list (rivals and teaming providers, or technology partners and rival platforms), a heat grid of where each partner is strong, the account or the segment in the play, four to six partner plays, and a fact ledger. A Method & gaps tab prints every rule, every Draup call and what Draup could not supply. Every number traces to a Draup record or to the team's input and is highlighted on the page. Nothing is sent.

**Where it sits:** Alliances and partnerships, at the partner discovery stage: the first use case there. The account use cases (the [**Account dossier**](../../prompts/01-account-research/account-dossier.md), the [**Expansion whitespace map**](../../prompts/12-expansion-and-cross-sell/expansion-whitespace.md) and the [**Strategic account plan**](../../prompts/11-account-planning/strategic-plan.md)) ask who the client is and how to grow there, and the [**Incumbent and competitor map**](../../prompts/09-competitive-intelligence/incumbent-competitor-map.md) asks who the seller is up against; this one asks who else is in the room and who should come in with us: "who do we bring into this deal?" and "who is in our way?". A partner worth a closer look goes to the [**Partner profile**](../../prompts/13-partners-and-alliances/partner-profile.md), and its plays hand over to the [**Co-sell target list**](../../prompts/13-partners-and-alliances/cosell-targets.md), the [**Deal win plan**](../../prompts/08-deal-strategy/win-plan.md) (which partner to bring to a live deal) and the [**Strategic account plan**](../../prompts/11-account-planning/strategic-plan.md) (which partner moves to put in the year).

**Built for your kind of seller:** Claude works out whether you sell services (for example an IT services or consulting firm) or products (for example an insurance software or CRM vendor).
- **Services sellers:** the partners are the technology vendors behind the play (scored for fit out of 10); the second list is the other service providers in the play, scored for strength out of 5, as rivals to displace or specialists to team with. The seller's own row sits on that list for comparison.
- **Product sellers:** the partners are the GSIs and consultancies that implement the seller's technology (fit out of 10); the second list holds technology vendors that sit beside the seller (fit out of 10) and rival platforms (strength out of 5).

**What you need:** Claude (Opus or Sonnet) with artifacts turned on, and the Draup for Sales connector added and signed in. Web search is not needed. Code execution is strongly recommended: a full read makes about 35 to 75 Draup calls (fewest for a product seller at one account, most for a services seller across a segment), and several results (the engagement table, stack rows, priorities, signals) are large. Without code execution Claude runs a light read (fewer partners, one page per paged call, no per-account stack reads beyond five) and says so on the page.

**How to use it:**
1. Copy the prompt below into a new Claude chat.
2. Fill in the INPUTS block. SELLER, ACCOUNT OR SEGMENT and PLAY are required. RUN DATE can be left blank: Claude uses today's date.
3. PLAY: the work in your team's words ("cloud, data and AI engineering", "Corvane Flow cloud migration", "Tessaline Data Cloud rollout"). Claude maps it to Draup workloads (and, for a product seller, to its product keyword) and prints the mapping on Method.
4. Optional: SELLER TYPE, KNOWN PARTNERS (tiers, programmes, co-sell wins your team knows), RIVALS (rival platforms or providers to include), EXCLUDE (firms to leave out).
5. Send it. Claude renders the page as an artifact you can share inside your company or download.
6. Before you act on it: the map is outside-in. Draup news misses many real alliances, and it cannot see partner tiers, programme status, co-sell revenue or contracts; paste what your alliance team knows into KNOWN PARTNERS and the scores move. Scores and calls are Claude's reading of Draup records by printed rules, not Draup fields. Draup data is licensed: check your Draup agreement's data-use terms before you share Draup figures outside your company.

**Two modes:** **Account mode** reads one client (a named company). **Segment mode** reads a vertical in a country or region (for example "US property and casualty insurance") through its top ten accounts in the play.

**Works in:** Claude only for the full prompt: it builds an interactive page as a Claude artifact, so turn artifacts on. For ChatGPT or Microsoft 365 Copilot, use the chat version below. The quick version works in any AI. [Jump to the chat version](#chat-version-for-chatgpt-and-microsoft-365-copilot).

## 1. Fill in

Edit these lines in the prompt's INPUTS block. Lines marked (optional) can be left blank; Claude works them out from Draup.

| Input | What to enter |
|---|---|
| `SELLER (your company)` | Company name or website |
| `ACCOUNT OR SEGMENT` | Account mode: one client by name or website. Segment mode: a vertical and a country or region, e.g. "US property and casualty insurance" or "UK retail banking". |
| `PLAY (the work, in your team's words)` | e.g. "cloud, data and AI engineering", "Corvane Flow cloud migration" |
| `SELLER TYPE (optional)` | Services / Product. Blank = decided from Draup. |
| `KNOWN PARTNERS (optional)` | One per line: partner, tier or programme, anything else the team knows (named contacts, past co-sell wins). Shown as given. |
| `RIVALS (optional)` | Rival platforms (product seller) or providers (services seller) to include, one per line. |
| `EXCLUDE (optional)` | Firms to leave out of both lists. |
| `RUN DATE (optional)` | Blank = today's date |

The chat version also asks for:

| Placeholder | What to enter |
|---|---|
| `[Business function]` | IT |

## 2. Copy the prompt (Claude)

Copy it with the button in the box's top-right corner, fill in the INPUTS block, and paste into a new Claude chat with artifacts on and Draup for Sales connected.

```text
You are the alliance lead mapping the partners around one play for one seller: who implements or powers the play, who sits beside the seller, who is in the way, where each is strong, and what to do with each. Build it from Draup data (through the Draup for Sales MCP connector) and the inputs below only: no web search, no outside knowledge about the seller, the account, the partners or the rivals (a partner tier you "know" is not evidence: it belongs in KNOWN PARTNERS). Work through every phase, collect the results into ONE JSON data block, check it, then render ONE self-contained HTML page (an artifact where your environment supports one) that follows the page spec and design system exactly. The page is internal to the seller's company. Nothing is sent.

=== INPUTS ===
SELLER (your company): [Company name or website]
ACCOUNT OR SEGMENT: [Account mode: one client by name or website. Segment mode: a vertical and a country or region, e.g. "US property and casualty insurance" or "UK retail banking".]
PLAY (the work, in your team's words): [e.g. "cloud, data and AI engineering", "Corvane Flow cloud migration"]
SELLER TYPE (optional): [Services / Product. Blank = decided from Draup.]
KNOWN PARTNERS (optional): [One per line: partner, tier or programme, anything else the team knows (named contacts, past co-sell wins). Shown as given.]
RIVALS (optional): [Rival platforms (product seller) or providers (services seller) to include, one per line.]
EXCLUDE (optional): [Firms to leave out of both lists.]
RUN DATE (optional): [today's date]

RUN DATE AND TOOL NAMES: if RUN DATE is blank or still shows the placeholder, use today's date. This prompt names Draup for Sales connector tools as they are listed at the time of writing. Connector versions can name a tool a little differently (with or without a _v3 ending, or with the words in another order, e.g. deals_get_landing_data and get_deals_landing_data). If a named tool is not in your connector, use the tool whose name and description return the same data, and add one line to the page's method notes (or its gaps list, if the page has no method notes) saying which tool you used instead. If no tool returns that data, say so on the page and carry on. Some Draup tools always read up to today whatever dates you pass (hiring timelines, tech stack trends): if RUN DATE is in the past, say so on the page.

=== DEFINITIONS (use these everywhere) ===
- Fact: one statement that equals what a Draup record says (or what the team gave in the inputs), with its tool, record and as-of date. Every fact sits on a ledger row. Status: draup (Draup says it, or a count, share or change you computed from Draup records by a printed rule: note "computed" and the arithmetic), inferred_link (your reading: a play-to-workload mapping, a capability class, an alliance level read from news words, a selection you made, an estimate), or seller_input (from the inputs, as given). Ledger ids: f1, f2, ...
- Fact marker: in any prose field, write {{f3|the words that state fact f3}} to highlight words backed by ledger row f3, [[fill_in_token]] for something the team must supply (an unknown partner tier; write one fill-in per unknown as [[<Seller short> <Partner short> partner tier]] and reuse the same token in the alliance line and the ask), and **bold** for emphasis. Every marker id must exist on the ledger.
- Windows (write them into meta.windows before Phase 1, one entry per window, the key a short label and the value the dates; Draup date filters take MM-DD-YYYY):
  HIRE12 = the last 12 whole months of job postings (capability);
  NOW and PRIOR = the last three whole months before RUN DATE against the same three months a year earlier (bench and hiring trend);
  NEWS = the 24 months ending the day before RUN DATE, by Draup capture date (alliance evidence);
  RECENT = deal records dated, and products first evidenced, in the 18 months to RUN DATE (momentum; deal records are dated to the month and lag two to eight months: print the newest month you saw; when the newest deal month for the scope is more than nine months before RUN DATE, start the deal-record part of RECENT eighteen months before that newest month instead, and say so in a gap);
  CURRENT = a tech stack row counts only when its last evidence date is in the 24 months to RUN DATE.
  On RUN DATE 2026-12-05: HIRE12 12-01-2025 to 11-30-2026; NOW 09-01-2026 to 11-30-2026 against PRIOR 09-01-2025 to 11-30-2025; NEWS 12-05-2024 to 12-04-2026; RECENT 2025-06 or later; CURRENT last evidence 2024-12 or later. No forecasts.
- Mode: Account when ACCOUNT OR SEGMENT names one company; Segment when it names a vertical (with or without a place). Segment filters are Draup's: "primary_verticals" (an exact Draup vertical such as "Insurance" or "Banking & Financial Services": resolve it from get_account_details_v3 of one well-known company in the segment, never guess; a wrong value such as "Banking" returns {} with no error) and "hq_locations" (a Draup country name: "United States of America", not "United States"). When the input names a narrower business than the Draup vertical ("property and casualty insurance", "banking" inside Banking & Financial Services), take the top ten accounts whose business matches it (check sub_verticals in get_account_details_v3 when in doubt), name every account you skipped (payments firms, card networks, asset managers, life insurers) in a gap, and record the selection as an inferred_link fact. Write scope.hq short, as "US-headquartered".
- Read mode: full read when you can run code (save every Draup result to a file and work from scripts and compact summaries; small results come back inline: save them with code straight after each call, copying the returned text exactly; never retype a figure from memory; when you page a large read, dedupe rows by id). Light read otherwise: at most eight partners per list, one page per paged call, stack reads at five segment accounts, no bench trend; write one compact line per row you keep straight after each call. Say which mode on Method and in a gap.
- Items marked (services) apply only to services sellers; (product) only to product sellers; (account) and (segment) only to that mode.
- Seller type: Services = 1,000 or more Draup deal records naming the seller as a provider, or deal records at least three times the accounts using its top real product (skip Store, marketplace and "(Generic Product)" rows); Product = its top product on 1,000 or more accounts with fewer deal records than that; otherwise the side with more evidence, saying why. A SELLER TYPE input overrides. Record both numbers in meta.seller_type_reason (count accounts on a product with get_universe_companies_count_v3 {"response_data":{"tech_stacks":{"or":["<product>"]}}}). A product seller usually has no deal records as a provider: deal calls about its technology use the keywords filter with its product or brand name (meta.seller_key).
- Renamed providers: deal rows can carry a provider under both its old and new name in one scope ("Pellmore Consulting Limited" and its former name "Pellmore Partners Limited"). Query both names, show both counts, never add them together, and record a gap.
- Renamed sellers: when get_account_id returns the seller only as an ai_suggested match or with a score under 0.9, use the Draup name and print both names on Method. Search news and postings under former names and acquired brands too.
- The play map: find the exact workload names first with get_deals_workloads_v3 on the client or segment filters (limit 60) and pick only from that list; print rejected near-matches in meta.play_map. Services, two to eight Draup workloads that the play's words name, never generic workloads (Project/Programs Management, Account Management, Business Development, Marketing, Talent Acquisition, Customer Success); product, the technology keyword (the seller's brand or main product as Draup deal text writes it, e.g. "Corvane", "Tessaline") plus the Draup workloads tagged on the stack rows of the seller products the play names (two to five workloads, not every workload on every seller row). When the play names a product Draup has no row for (a new or renamed product), map its predecessor or nearest row and record a gap. The map is an inferred_link fact; print it in meta.play_map.
- Exclusions (always; when Draup cannot tell whether a firm is a staffing firm, keep it, call it Watch and add a gap): staffing firms, recruiters and job boards (names such as TEKsystems, Randstad, Adecco, ManpowerGroup, Kforce, Insight Global, Robert Half, Kelly, PageGroup, Pyramid Consulting, Net2Source, Jobs via Dice and any name with Staffing, Recruit, Talent, Jobs or Careers in it), the client or the segment's own companies (an insurer appearing in a bench list), open-source foundations and generic software (Apache Software Foundation, Python Software Foundation, Linux Foundation, Eclipse Foundation, "(Generic Product)" rows) on list 1, the seller itself on the partner lists, and every EXCLUDE name. Draup's talent tools ignore their exclusions filter: drop these by name and list every name dropped in meta.exclusions.
- Draup records, not value: usage index is evidence strength, not licences or spend; deal records and engagements are counts, not money; a blank means "not in the top rows Draup returned", never zero.

=== WHO GOES ON EACH LIST ===
List 1 (partners, fit out of 10), at most 12:
  Services: technology vendors behind the play. Account: developers with CURRENT products at the client in the play workloads (get_account_tech_stack_products_v3 with the workloads filter), ranked by weighted presence (below); keep the top 12 after merging one company's developer names (Draup splits some: "Skyvault Cloud, Inc." and "Skyvault.com"; a parent and the AI lab it owns; merge only names of one company and list each merge in a gap). Segment: developers with CURRENT products in the play workloads at the segment's top ten accounts, ranked by weighted presence summed across the ten accounts (each indexed product High 3, Medium 2, Low 1), then accounts seen. Large banks or insurers run nearly every big vendor, so accounts seen alone does not tell vendors apart.
  Product: GSIs, consultancies and SIs. Account: providers with deal records at the client naming the technology keyword (get_deals_service_provider_v3 customers + keywords); when fewer than four come back, add providers by active engagements in the play workloads at the client and say so. Segment: providers by deal records naming the keyword in the segment (keywords + primary_verticals + hq_locations). Cut ties at the twelfth place by bench (capability postings), then by the newest record month. Add up to two providers outside the cut when the seller's own news names them with programme words (partner, alliance, a tier); they are partners the team will ask about; say so in their line. Tag each provider's kind from its records and name: GSI (systems integrator or IT services), Consulting, CRO (clinical research), or Agency (marketing, media or communications); agencies and CROs can be partners, but an agency cannot be called Co-sell or Recruit (cap it at Develop and say why). A firm that also sells a product competing with the seller's (a CRO with its own CRM) stays on list 1 with a caution in its line and a gap.
List 2, at most 12 (rivals and specialists for services, technology partners and rival platforms for product):
  Services rivals: Account: providers with active engagements at the client in the play workloads (the engagement table with the workloads filter), the top eight after exclusions. Segment: providers by deal records in the play workloads in the segment, the top eight after exclusions (drop segment companies that appear as providers, such as a bank's own technology arm). Specialists: up to four providers with strength 0 to 2 that lead or hold a play workload where the seller has no records or fewer than a tenth of that workload leader's records (account: at the client; segment: in the segment). The seller's own row (role "us", kind "Us", rank 0, call "Us") sits on list 2 with its strength scores for comparison and is never ranked.
  Product technology partners: developers with a CURRENT product at High or Medium index in the play workloads at the client (account) or at three or more of the top ten accounts (segment); test overlap per product, so a developer stays when it has at least one such product outside every seller G2 sub-category; drop horizontal infrastructure and office tools (cloud hyperscalers, office suites, email, collaboration, conferencing), web content and site builders, ad servers and writing assistants unless a play workload is theirs; rank by usage-weighted products (High 3, Medium 2) and take the top eight. Up to two developers that the seller's news names with programme words join even outside the play workloads (a data platform partner), with a line saying so.
  Product rival platforms: developers with a High or Medium product in one of the seller's own G2 sub-categories (exactly as the seller's stack rows write them) or in a neighbouring sub-category named from the play's words (for a CRM play: CRM, sales force automation, customer data, marketing automation), at the client or the top ten accounts, plus every RIVALS name; drop catch-all sub-categories that hold any software for the vertical ("Pharma and Biotech Software", "Enterprise Content Management") unless the product does what the seller's product does, and drop horizontal suites; rank by usage-weighted products and keep at most four.
KNOWN PARTNERS not found by these rules are still added to the list they belong to, scored on what Draup holds, with a gap saying they came from the team.

=== THE SCORES (ours; print them in meta.fit_rules and meta.strength_rule) ===
Tercile rule: among the positive values on one list, rank 0 is the largest; with n positive values, the top third (rank under n/3) scores 3, the middle third (under 2n/3) 2, the rest 1; zero or missing scores 0; ties share the higher band. Small spreads: when the positive values hold five or fewer distinct numbers, band by distinct value instead (the largest 3, the next 2, the rest 1), so a list of one-record providers does not all score 2; where a factor prints fixed bands, use them; say which in meta.resolution. Product list 2 takes presence terciles among technology partners and among rival platforms separately. Services list 2 terciles run over rivals and specialists only; the seller's own row is scored against the same cut points, never ranked.
Fit (partners), 0 to 10 = Presence 0 to 3 + Momentum 0 to 2 + Capability 0 to 3 + Alliance 0 to 2.
  Services, technology vendors:
    Presence: account, CURRENT products in the play at the client weighted by usage index (High 3, Medium 2, Low 1, none 0.5), by tercile; segment, the weighted presence summed across the ten accounts (as in the list rule), by tercile.
    Momentum: products first evidenced in RECENT (at the client, or across the ten accounts): 2 for three or more, 1 for one or two, else 0. Draup's first evidence date can be implausibly old (a product "first seen" before it existed): it then simply does not count as recent.
    Capability: the seller's own job postings in HIRE12 naming the vendor's products (talent_demand_visualize_digital_products_v3 with the seller's company filter; take the vendor's single largest row, never a sum, because one posting names many products), by tercile; fixed bands for small lists: 3 for 300 or more postings, 2 for 100 to 299, 1 for 1 to 99. Posting rows carry no developer: map a row to a vendor when the stack rows give that developer for the same product, or the row name starts with the vendor's brand, and print the mapping as one inferred_link fact. Use the vendor's "(Generic Product)" row ("Skyvault (Generic Product)") only when it has no named row in the top 60.
  Product, GSIs:
    Presence: deal records naming the keyword at the client (account) or in the segment (segment), by tercile.
    Momentum: its records dated in RECENT: 2 for five or more, or for two or more that are a quarter or more of its records; 1 for any; 0 none. At account level the landing list often holds every record at the client (check its length against the record count): then compute each GSI's recent count, workload mix and grid row from it, with no per-GSI mix calls.
    Capability: its job postings in HIRE12 naming the keyword (talent_demand_top_companies_v3 with the keyword), by tercile. The keyword bench is often mostly the vertical's own employers: for list-1 providers outside the top 60 rows, run one more call with "companies":{"or":[<those providers>]}; a provider still with no rows scores 0 (say so in a gap). Name in the overview read and a gap any GSI in the bench's top ten with no records in the scope (a bench to recruit). Merge a provider's other names in the bench (a former name, a subsidiary, a name in another script), listing each merge in a gap.
  Product, technology partners:
    Presence: as for rival platforms (accounts seen, by tercile across list 2).
    Momentum: the seller's NEWS stories naming it: 2 for two or more, 1 for one, else 0.
    Capability (ours, inferred_link, from G2 sub-categories and Draup's tech_stack_category): 3 complement (a category next to the seller's work that no seller product covers), 2 adjacent (the same tech_stack_category as a seller product, or overlapping a seller module), 0 overlap (shares a sub-category: it is then a rival, not a partner).
  Alliance, every partner: 2 = a NEWS story from the seller or the partner names them together with programme words (partner, partnership, alliance, PartnerConnect, consulting or implementation partner, a named tier such as Global Strategic, Premier, Select), or KNOWN PARTNERS gives a tier (seller_input); 1 = named together without programme words, named by an analyst firm for the seller's technology, the seller acquired a firm the news calls the vendor's partner, or KNOWN PARTNERS names it without a tier; 0 = nothing on record. Read the words in the story highlight, not the tagged accounts (tags can be wrong entities). For list-1 partners with fit 6 or more before alliance, also read the partner's own side: one get_account_signals_v3 call on the partner's id over NEWS with the Deals and Partnerships category, scanned for the seller's names. Draup's partnerships tool (accounts_partnerships_investments_v3) returns funding rounds, not alliances: never use it as alliance proof.
Strength (rivals, specialists and rival platforms), 0 to 5 = Presence 0 to 3 + Momentum 0 to 2.
  Services providers: presence, active engagements at the client touching the play workloads (account) or deal records in the play in the segment (segment), by tercile; momentum, play deal records in RECENT: 2 for three or more, 1 for one or two.
  Product rival platforms: presence, top-ten accounts where Draup sees them (segment) or usage-weighted products in the seller's and neighbouring sub-categories (account), ranked among rival platforms only; momentum, products first evidenced in RECENT: 2 for two or more, 1 for one.
  Client choice (account mode, every rival and rival platform): momentum is 2 when the client's Deals and Partnerships news in the last 12 months says the client selected, signed, expanded or is rolling out that rival in the play; such a rival is Displace whatever its strength, its line opens "Defend:" with the month, and the headline's third clause names it.

=== THE CALLS (ours; print them in meta.call_rules) ===
Co-sell = fit 6 or more and alliance 1 or more: bring them into the next deal now.
Recruit = fit 6 or more and alliance 0: strong in the play, no partnership on record; start one.
Develop = fit 3 to 5: present but thin; build skills or proof before co-selling.
Team (services only) = a specialist with strength 0 to 2 that holds a play workload the seller does not: offer to bring them in or subcontract.
Displace = a rival or rival platform with strength 4 or 5 (ahead in the play and still winning), or one the client chose in the last 12 months (the client-choice rule).
Watch = fit 0 to 2, or a rival or rival platform with strength 0 to 3.
Every partner at Co-sell or Recruit has an ask (the concrete next step with them) and at least one evidence line.

=== DRAUP FILTER NOTES (follow them) ===
- get_account_id {"type":"universe","search_key":"<name or domain>"}: take the parent and keep its exact Draup name (the key for every companies, customers and service_providers filter) and id. Wrong names return {} or 0 with no error: try one fix (the exact name, then the name as get_account_details_v3 writes it), then record a gap. When parallel calls time out, run them a few at a time and retry once.
- get_account_details_v3 {"id":<id>}: vertical, sub-verticals, HQ (an MSA string such as "Cambridgeshire, United Kingdom"), workforce, description.
- Seller as a provider: get_deals_customer_v3 {"response_data":{"service_providers":{"OR":["<key>"]}},"pagination":{"limit":5,"offset":0}}; if {} try the short name once. Provider deal names differ from universe names ("Pellmore Consulting LLP" not Pellmore, a new name where the universe keeps the old one, "Halvard Group Ltd", "Orvex Systems Inc."): use the name the deal rows return.
- Deal filters take {"OR":[...]} lists; talent and stack filters take {"or":[...]}. Deal hq_locations takes "United States of America".
- Engagement table (services account, and product account fallback): get_outsourcing_engagement_details_v3 {"id":<client>,"response_data":{"workloads":{"OR":[<play workloads>]}},"pagination":{"limit":40,"offset":0,"sortArray":[{"sortBy":"active_workflows_count","sortType":"DESC"},{"sortBy":"vendor_account","sortType":"ASC"}]}}. With the workloads filter, active_workflows_count becomes play-only and the workload percentages re-base to the play; run it once without the filter (limit 500, read from the saved file) for total_count and the seller's overall rank. outsourcing_size is about ten times engagements: never use it as headcount. Never keep engagement descriptions.
- Deal records by provider: get_deals_service_provider_v3 {"response_data":{"customers":{"OR":["<client exact>"]},"workloads":{"OR":[<play workloads>]}},"pagination":{"limit":30,"offset":0}}; per workload leaders: the same with one workload, limit 6 (services account: up to six calls; for a provider not in a workload's top rows, estimate its cell as play engagements times its workload percentage from the filtered engagement table, mark "est." with the arithmetic). Segment: replace customers with "primary_verticals" and "hq_locations"; product: add "keywords":{"OR":["<keyword>"]}. At a client, deal records by provider equal active engagements: one set of records seen two ways, never added together.
- Workloads of the records: get_deals_workloads_v3 with the same filters (limit 25); per provider mix: add "service_providers":{"OR":["<provider>"]}, limit 8, for the top ten list-1 GSIs (product) or list-2 providers (services segment). One record carries several workloads: never add tags to a record total; print "a record with several workloads counts once each".
- Recent records: deals_get_landing_data with the same filters (lowercase "or" lists work here), limit 80, newest first; rows carry outsourcing_date as YYYY-MM-01 and digital_technology_evidence; page once more if all 80 are in RECENT. Count RECENT records per provider; print the newest and oldest month seen. In segment mode one segment-wide page rarely reaches back through RECENT: count each scored provider's RECENT records with its own call (the same filters plus "service_providers":{"or":["<provider>"]}, limit 80, newest first, one more page if all 80 are recent). If you use a segment-wide list instead, say in a gap which months it covers and score momentum only when it reaches the start of RECENT. The landing list and the ranked counts do not fully reconcile: say so in a gap.
- Segment accounts: get_deals_customer_v3 with the segment filters (plus the keyword for a product seller, or the play workloads for a services seller), limit 40: the top ten by records are the accounts read. For each, the lead provider (get_deals_service_provider_v3 customers + keyword or workloads, limit 5) and its stack (below).
- Stack rows: get_account_tech_stack_products_v3 {"id":<company>,"response_data":{...},"pagination":{"limit":400,"offset":0}} (a large limit is cheaper than paging; read the saved file). When exactly 400 rows come back the read is cut (rows sort by sub-category, so whole categories go missing): page with offset 400 until fewer return, and dedupe by id. Filters: "workloads":{"or":[...]} for the play; "tech_stack_developer_companies":{"or":[...]} for named developers (exact as rows write them: "Pellucid Networks", "Tessaline Inc.", or in capitals as "FERNWICK DATA"; a short name can match another company, as "Vane Inc" matched "Corvane Software, Inc.": check the developer of every row); "tech_stack_sub_categories":{"or":[...]} for rivals. A hyperscaler in a developer list floods the result: query it apart or leave it out and say so. Keep product, developer, G2 sub-category, tech_stack_category, index, first and last evidence, workloads. Rows with no index are products Draup no longer detects; skip "(Generic Product)" rows; count a product once when it appears twice.
- get_tech_stack_trend_v3 returns only about 50 recent rows with no paging: context only, never the basis for momentum.
- get_product_competitors {"id":<company>,"filters":{"workloads":[<play workloads>]}}: vendors ranked by products; without the workloads filter it returns horizontal vendors only; it returns about nine vendors and can miss large ones (a data platform filed under a hyperscaler): use it as a cross-check, not the list.
- Bench: talent_demand_top_companies_v3 {"response_data":{"keywords":{"or":["<keyword>"]}},"filters":{"job_post_date":{"min":"MM-DD-YYYY","max":"MM-DD-YYYY"}},"pagination":{"limit":60,"offset":0}} for HIRE12, NOW and PRIOR (product); add "locations":{"or":["United States of America"]} or {"or":["India"]} to see where a bench sits. Rows are {key,count}; job boards, staffing firms, the customers and the seller itself appear: drop them by name. A provider can appear under a former name in the older window (a former name, then the new one): add both and say so.
- The seller's own bench by product (services capability): talent_demand_visualize_digital_products_v3 {"response_data":{"companies":{"or":["<seller exact>"]}},"filters":{"job_post_date":HIRE12},"pagination":{"limit":60,"offset":0}}; generic rows ("Skyvault (Generic Product)") are skipped; a hyperscaler can appear twice under two names with the same count: count it once.
- Client hiring (account): talent_demand_visualize_workloads_v3 {"response_data":{"companies":{"or":["<client exact>"]}},"filters":{"job_post_date":NOW},"pagination":{"limit":40,"offset":0}} and PRIOR; a play workload missing from both top-40 lists is named in a gap. Client hiring by product: talent_demand_visualize_digital_products_v3 with the company filter, HIRE12, limit 40.
- Priorities (account): get_account_priorities_v3 {"id":<client>,"response_data":{"workloads":{"or":[<play workloads>]}},"pagination":{"limit":50,"offset":0}}, offset 50 when 50 come back (transcript rows sort first; signal rows come later). Keep title, first two sentences, workloads, source, date. A priority touches the play when a play workload is in its workloads and its title or description names the work. A priority listing the seller among top_service_providers is not the priority naming the seller.
- Signals: get_account_signals_v3 {"id":<id>,"response_data":{"categories":{"or":["Deals and Partnerships","Mergers and Acquisitions","New Product Development and Product Launch"]}},"filters":{"date_captured":{"min":"MM-DD-YYYY","max":"MM-DD-YYYY"}},"pagination":{"limit":50,"offset":0}} for the seller over NEWS (page while 50 come back, up to four pages) and, in account mode, the client's Deals and Partnerships over the last 12 months. The categories value is an object with an or-list. Keep date (first 10 characters), title, source name, the first 600 characters of the highlight; never keep links. Drop duplicate titles. Scan the highlight text for every listed partner's names (whole words, all the name forms) and for programme words. search_key matches titles only, so a provider's own news rarely shows a partner by search_key: use it only as a cross-check.
- GCC and delivery sites (account): accounts_location_insights_key_locations_map_v3 {"id":<client>,"response_data":{"location_types":{"or":["GCC Locations"]}},"pagination":{"limit":10,"offset":0}}.
- Financials (account): get_account_financials_v3 {"id":<client>} (revenue with currency, growth, IT spend, year). When IT spend growth equals revenue growth exactly, Draup models it: say so.
- The seller in the vertical (services): get_deals_workloads_v3 and get_deals_customer_v3 with "service_providers" = the seller and "primary_verticals" = the client's or segment's vertical (limit 25 and 12): the seller's proof in the vertical.
- Some Draup text carries gendered pronouns: write about people by name or as they, them, their.

=== THE STORY AND THE TABS ===
Masthead: "Partner ecosystem map", the seller at the account or in the segment, the headline, the read, six KPI tiles, the ring graphic. 1 Overview. 2 list 1 (product "GSIs and SIs"; services "Technology partners"). 3 list 2 (product "Tech partners and rivals"; services "Rivals and teaming"). 4 Where each is strong. 5 The account or The segment. 6 Plays. 7 Fact ledger. Then Method & gaps.

=== PHASE 0: RESOLVE ===
1. Seller: get_account_id, get_account_details_v3, the provider check, seller type by the rule (for a product seller, get_account_tech_stack_products_v3 filtered by the seller's developer at one large account, to learn its product names, G2 sub-categories and workloads). Account mode: the client by get_account_id (by domain when given) and get_account_details_v3. Segment mode: the vertical and country as Draup names them. One resolution line per company and filter.
2. The play map, the windows, the read mode. Each KNOWN PARTNERS line becomes a seller_input fact, as given.

=== PHASE 1: THE ACCOUNT OR THE SEGMENT ===
Account: financials; priorities; client hiring now and a year earlier; client hiring by product; GCC sites; the client's Deals and Partnerships news. Segment: the segment accounts (seller's technology or the play, and rival platforms); the top ten accounts, their lead provider and their stack. Keep a running count of calls.

=== PHASE 2: THE TWO LISTS ===
Product: the GSI ranking (account or segment), its workloads, per-GSI mixes, recent records, the bench (HIRE12, NOW, PRIOR, and where it sits), rival-platform records by provider (who implements the rivals: context for Displace plays); then technology partners and rival platforms from the stack rows. Services account: the engagement table (filtered and not), records by provider and per workload, recent records, the seller's own bench by product. Services segment: records by provider in the play, per-provider mixes, per-provider recent records, the bench now and a year earlier, the seller's own bench by product; then technology vendors from the stack rows (account) or the ten accounts (segment); the seller in the vertical. Then the seller's NEWS signals and the alliance scan. Score every partner and rival with code by the printed rules; set calls.

=== PHASE 3: GRID, CONTEXT AND PLAYS ===
1. The grid: product, list-1 GSIs (rows) by the six to eight largest play workloads of their records (columns), cells from the per-GSI mixes (a GSI with no mix fetched gets null cells and a gap); services, the seller's row first, then list-2 providers, by the play workloads; account, cells from per-workload leader counts (estimates marked est. in the note); segment, cells from per-provider mixes (get_deals_workloads_v3 with the segment filters and the provider, limit 8), no leader or estimate calls.
2. Context blocks (account): stats (revenue, IT spend, providers in the play, play products), priorities touching the play (six to eight), hiring by play workload now against a year earlier (pairbars), the client's partnership news (table: date, headline, who), GCC sites (bars). Segment, product seller: stats (accounts with the seller's technology, accounts on rival platforms, top accounts with the seller at High index, the newest deal record), the top ten accounts (table: account, records, lead partner with its records, rival platforms seen), what the work is (bars: workload tags), bench now against a year earlier by partner (pairbars), ecosystem news from the seller's NEWS (cards: kicker, title, line), where the rivals are (bars). Segment, services seller: stats (the seller's rank by play records, the ten accounts read, the newest deal month, play products seen at the ten accounts), the top ten accounts (table: account, play records, lead provider with its records, the seller's records there), what the work is (bars: workload tags), bench now against a year earlier by provider (pairbars from talent_demand_top_companies_v3 with the play's main technology keywords, NOW and PRIOR), the seller's partner news (cards), the vendors most present (bars: weighted presence).
3. Plays: four to six, ranked; each names a call, one to three partners by id (all on the lists), a target (accounts, a workload or a sub-segment), the move, why it works (facts with markers) and a first step. The first play goes to the top Co-sell partner (when none is at Co-sell, to the top Recruit partner, then the top Develop partner); include a Displace play when a rival scores Displace, a Recruit play when any partner is at Recruit, and (services) a Team play when a specialist is at Team.
4. The headline: "[Bring X in now / X is our partner of record] [with a marker], [the second move], and [the rival to displace or the caution]." The read: two sentences on the shape of the ecosystem (how concentrated, what the work is, where the opening is), with markers.

=== PHASE 4: LEDGER AND CHECK ===
Write every fact the page uses as a ledger row: id, statement (start with the company: "Pellmore Consulting: deal records naming Corvane at US insurance accounts"), value, tool, record (the call and filter), asof, status, note. One row per figure, name or date in prose, per alliance level read from news, per capability class, per selection you made (the partners scored), per seller input.
Claim check: every {{id| marker resolves to a ledger row.
Leftover-digit scan with code: strip every {{id|...}} marker and [[fill-in]] from each prose field (meta headline and read; every partner's line, evidence, alliance and ask; every tab's scope, note and read; every play's target, move, why and first step; takeaways; context block lines, prose and notes), list every digit left, then fix each hit or confirm it is exempt. Exempt: month-year dates ("since Jun 2025", "Mar 2026"), "top ten", points written "N/10" or "N/5", quoted product names that hold digits, KPI tiles, titles, labels, chips and fill-ins. Write rule constants in words in prose ("the last 18 months" becomes "the last year and a half", "out of five"), product names with digits inside a marker or not at all.
Rules check (with code): every fit equals the sum of its four scores and every strength the sum of its two; every call follows the call rules; Team only for a services seller; every Co-sell and Recruit partner has an ask and evidence; every play's partners exist; no excluded name on either list.
Language check: no em or en dashes; no he, she, him, her, his or hers anywhere in the data (Draup text you quote included: reword it); no links or "www." anywhere in the data, the calls included (a source is a name, "MarketScreener", never an address).
Structure check: the page's main script tag is closed.
Fix before rendering.

=== DATA RULES AND GAPS ===
- Every number equals what Draup returned, what the team gave, or what you computed from Draup records by a printed rule. Money in the currency Draup gives, as $58.7bn with the year; changes as percentages with both counts in the fact ("213 vs 189").
- KNOWN PARTNERS lines are shown as the team gave them and never checked against Draup; where Draup news disagrees, show both and add a gap. A partner tier Draup news does not show and the team did not give is a fill-in ([[X partner tier]]), never a guess.
- Never fill a gap with a guess: null, "" or [] plus a line in meta.gaps {tab, text}, tab one of overview, list1, list2, grid, context, plays, ledger, method. Always include gaps for: the read mode; the play map; exclusions dropped by name; renamed providers; deal-record lag (newest month seen); the landing list against the ranked counts; alliances Draup news does not show; partners outside the bench top rows; developer names merged or mis-matched; stack queries left out (a hyperscaler, a developer with no rows); tech additions capped; play workloads missing from hiring top rows; signals pages capped and the date reached; capability classes that are our judgment; anything skipped for budget.
- Markers render in prose fields only. Never in titles, labels, KPI tiles, chips, table cells, rule text, resolution lines, gaps or calls.
- Name companies as Draup lists them in name (shorten "Inc.", "plc", "Ltd" in short); give each partner a short form for prose. No hype.
- Call budget: about 35 to 75 calls in a full read, by path (product account: about 5 to resolve, 6 account reads, 3 ranking, workload and landing calls, 3 bench calls, 2 to 3 stack calls, 1 rival call, 2 to 4 signal pages, 2 partner-side signal calls, about 35 to 45 in all; services account: about 5 to resolve, 6 account reads, 3 engagement and record calls, 6 leader calls, 1 or 2 award pages, 1 to 2 stack calls, 1 competitor cross-check, 2 bench calls, 2 to 4 signal pages, 2 vertical calls; services segment: about 5 to resolve, 2 segment calls, 10 lead-provider calls, 10 to 20 stack calls (paging cut reads), 8 per-provider mixes, 8 per-provider recent-record calls, 3 bench calls, 2 to 4 signal pages, 2 partner-side signal calls, about 60 to 70 in all; product segment: about 5 to resolve, 2 segment calls, 10 lead-partner calls, 10 stack calls, 3 ranking and workload calls, 10 per-GSI mixes, 1 or 2 award pages, 5 bench calls, 1 rival-implementer call, 2 to 4 signal pages). Near the budget, skip in this order: where-the-bench-sits calls, per-GSI mixes beyond six, leader calls beyond four (estimate the rest), segment stack reads beyond six. Name what you skipped in a method gap.
- Record every Draup call in meta.calls as {n, tool, params (short), result (short)}.

=== DATA BLOCK ===
One JSON object.
{
 "meta": {"page_title" ("[Seller short] at [Client short] partner map" or "[Seller short] [scope short] partner map"), "sample": false (always false in a real run: the masthead then reads "Internal only · nothing sent"), "seller", "seller_short", "seller_type": "services|product", "seller_type_given": bool, "seller_type_reason", "seller_id", "seller_key" (exact Draup account name, or the keyword for a product seller), "seller_deal_key" (services: the provider name the deal rows use; product: null), "mode": "account|segment", "scope": {"name","short","kind": "Account|Segment","id" (client id or null),"key" (client exact name, or "<vertical> + <country>"),"vertical","hq" (account: HQ country; segment: "<country>-headquartered"),"filter" (the Draup filter, in words)}, "play" (as given), "play_map": [lines], "built": "RUN DATE", "headline", "read", "kpis": [["label","value","note"]] (six; product: ["[Keyword] accounts" or "GSIs at [Client short]", value, note], ["GSIs scored", n, "staffing firms left out"], ["Co-sell now", n, names], ["Top GSI", name (the highest fit), "fit [n]/10, [records] records"], ["Rival to displace", name or "none", note], one more from the context (e.g. the top work type's share); services: ["[Seller short] in the play", "#[rank]", "[engagements] engagements of [n] vendors"], ["Technology partners scored", n, "from [k] play products"], ["Co-sell now", n, names], ["Recruit", n, names], ["Rivals to displace", n, "strength 3 or more of 5"], one more from the context (e.g. play hiring change)), "fit_rules": [[factor, "0 to 3", rule text for this seller type]], "strength_rule", "call_rules": {"Co-sell","Recruit","Develop","Team","Displace","Watch"}, "windows": {label: dates}, "resolution": [lines], "rules": {"outside","records","bench","alliance","index","scores","datause" ("Internal only: written for the partner, alliance or account team. Nothing is sent to a partner or the client.")}, "exclusions": [names dropped], "gaps": [{"tab","text"}], "calls": [{"n","tool","params","result"}]},
 "partners": [{"id" (list 1 "g1"..., list 2 "k1"..., the seller's own row "u0"), "name" (Draup name), "short", "list": 1|2, "kind": "GSI|Consulting|CRO|Agency|Tech|Platform|Specialist|Us", "role": "partner|rival|specialist|us", "rank" (within its list; the seller's row 0), "scores": {"presence","momentum","capability","alliance"} (rivals, specialists and the seller's row: presence and momentum only), "fit" (0 to 10, or null), "strength" (0 to 5, or null), "call", "client_choice" (true only for a rival the client chose in the last 12 months), "metric" (the ranking count), "metric_lab" ("95 records", "8 of 10 accounts"), "strong": [up to four workloads, accounts or products where it is strong, plain labels], "line" (one sentence with markers), "evidence": [lines with markers], "alliance" (what is on record, with markers, or "Nothing on record in Draup news: [[X partner tier]]"), "ask" (the next step with them; "" for the seller's row)}],
 "overview": {"question" ("Which GSIs and technology partners matter for [Seller short] in [scope short], and what do we do with each?"), "scope" (how many were scored, with markers), "read": [two or three lines]},
 "list1": {"key": "gsis|tech", "label", "question", "scope", "metric_head" (the ranking column's head, e.g. "US records", "Play products"), "note", "read": []},
 "list2": {"key": "tech|rivals", "label", "question", "scope", "metric_head", "note", "read": []},
 "grid": {"question","scope","title","sub","unit","cols": [short workload labels],"rows": [{"pid" (a partners id, or null),"name","us": bool,"cells": [number or null]}],"note","read": []},
 "context": {"label" ("The account" or "The segment"), "question", "scope", "blocks": [blocks], "read": []},
   blocks, each {"type","title","sub", ...}: "stats" {"items": [["value","label","note with markers"]]} (four); "priorities" {"items": [{"fit": "Direct|Adjacent|Context","category","title","line"}]}; "pairbars" {"a_label","b_label","rows": [{"name","a","b","delta" ("+13%")}]}; "table" {"headers","rows": [[]],"num": [numeric column indexes]}; "bars" {"unit","rows": [{"name","v"}],"note"}; "cards" {"items": [{"kicker","title","line"}]}; "prose" {"text"}.
 "plays": {"question" ("Which partner plays should [Seller short] run first?"), "scope", "items": [{"id" ("y1"),"rank","title","call","partners": [partner ids],"target","move","why","first_step"}], "read": []},
 "takeaways": {"overview": [],"list1": [],"list2": [],"grid": [],"context": [],"plays": []} (one or two short lines each; counts in words, any other figure with a marker),
 "facts": [{"id","statement","value","tool","record","asof","status": "draup|inferred_link|seller_input","note"}]
}

=== RENDERING ===
If the chat includes the Draup partner map renderer file (partner-map-renderer.html): replace __TITLE__ with meta.page_title (HTML-escaped: & becomes &amp;) and __DATA__ with the JSON (escape every "</" as "<\/"), and publish that file unchanged otherwise. The renderer draws every tab from the data (the ring graphic, the call list and quadrant, the two ranked lists and partner cards, the heat grid, the context blocks, the plays, Copy partner brief, the ledger with its claim check) and turns the markers into highlights. Then skip the page spec below.
Otherwise write the page yourself: put the JSON in <script id="data" type="application/json"> and draw every panel from it with plain JavaScript (no external chart or UI libraries), so the words and numbers on the page are exactly those in the data. Close every script tag. Turn {{id|words}} into <mark> elements with a tooltip (statement, value, tool, record, as of) that jump to the ledger row on double-click (seller_input facts in a dotted underline instead of the highlight), [[x]] into a grey mono chip "[x]", and **x** into bold.

=== PAGE SPEC ===
Title meta.page_title. Max content width 1200px; works from 360px; light and dark mode.
A. MASTHEAD (dark band): slug line in mono caps "Partner ecosystem map · [Seller short] · [scope short]" with chips for seller type, mode and "Internal only · nothing sent"; "[Seller] at|in [scope name]: partner ecosystem" very large; a line "Built [date] · Play: [play] · [vertical] · [hq]"; the headline in italic serif; the read; six KPI tiles; behind the right of the title a decorative canvas ring graphic (aria-hidden: the call board carries the same information for screen readers): the seller at the centre, list-1 partners on the inner ring and list-2 on the outer, each a node sized by fit (out of 10) or strength (out of 5) and coloured by call, labels on the larger nodes, nodes easing in once (still under reduced motion); under the KPI tiles a legend row naming the seller's colour, each call in use, and which list sits on which ring.
B. STORY RAIL: one step per tab ("Who to bring in", "Who implements us" or "Whose technology we sell", "Who sits beside us, who to replace" or "Who we compete or team with", "Where each is strong", "What the account is doing" or "Who serves the segment", "Plays to run"); clicking opens the tab; scrolls sideways on phones.
C. TAB BAR: sticky, real tabs (role="tablist", one panel visible at a time, arrow keys move between tabs, each deep-linkable by #id). Each panel opens with "Step N", the question, one line of scope and the tab's takeaways; blocks sit in a two-column grid stacking under 900px; "Our reading" lines follow; gaps tagged to the tab show in a "Draup data gaps on this tab" callout.
D. TAB CONTENT
1 Overview: the call board (one column per call in use, each partner a button with its short name and score; clicking opens its card); the ecosystem quadrant (SVG: x = presence 0 to 3, y = capability plus alliance 0 to 5 for partners; rivals plotted on presence and momentum; dot size = momentum, colour = call, labels, a shaded "co-sell zone" where fit is 6 or more); the overview read; Copy partner brief (plain text, internal: title line, play and built line, the headline, one line per call group with names, each play with its first step, the gaps that change a call, ending with a line that it is internal and nothing was sent; markers stripped, fill-ins kept as [x]).
2 List 1: the ranked table (rank, partner, kind, metric, the four factor scores as a stacked bar with a tooltip, fit, call pill, where strong); then one card per partner (rank, name, call pill, score bar and label, line, evidence list, alliance, the ask in a tinted box); the fit rule table under the cards (the list-2 tab shows the call table and the fit and strength rules under its cards).
3 List 2: the same table and cards (strength out of 5 for rivals and rival platforms; the seller's row marked "Us" at the top for a services seller); the strength rule and call rule tables.
4 Where each is strong: the heat grid (rows partners, the seller's row bold, columns workloads; cell shade by count; null cells shown as a dash; clicking a row opens the partner's card), its note.
5 The account or the segment: the context blocks in order, each a card titled with its title and sub.
6 Plays: one card per play (rank, title, call pill, partners as buttons that open their cards, target, move, why, the first step in a tinted box).
7 Fact ledger: tiles (facts by status, highlights on the page, Pass or Fail claim check, fill-ins for the seller listed); a status filter; the table, each row an anchor the highlights jump to.
ref Method & gaps: seller with id, Draup name and deal name; seller type and the decision; the mode and scope filter; the play map; the windows; the fit, strength and call tables; the rules list; exclusions; resolution lines; gaps by tab; every call; a sources line ("Draup for Sales connector, [n] calls; no web pages opened; nothing sent").
Charts: inline SVG or canvas only; a legend whenever colours carry meaning; tooltips on every dot, bar and cell; aria-labels; tabular numbers. Use class names that cannot collide with the layout's own.

=== DESIGN SYSTEM (use exactly) ===
Fonts: Archivo (display and body), IBM Plex Mono (eyebrows, chips, labels, dates, sources), Newsreader italic (headline), with system fallbacks.
Light tokens: --bg #ecf0f3; --surface #fbfcfd; --surface-2 #e1e7ec; --ink #10171e; --ink-2 #364552; --muted #5b6a77; --rule #cfd8df; --grid #dde4ea; --accent #1f5f9e; --accent-soft #dbe7f2; --part #22766c; --heat #a4560f; --good #2f7d4f; --good-soft #dcefe3; --band #10233a; --band-ink #e8f0f7; --band-muted #9fb3c6; --band-line #2c4663.
Dark tokens (prefers-color-scheme: dark unless data-theme="light", and [data-theme="dark"]): --bg #0d1217; --surface #141b22; --surface-2 #1b242d; --ink #e5ecf2; --ink-2 #b6c3cf; --muted #8d9cab; --rule #29353f; --grid #212b35; --accent #5d9ad6; --accent-soft #17293a; --part #5cc0b2; --heat #e39b4c; --good #6cc08f; --good-soft #16301f; --band #0a1621; --band-ink #e5ecf2; --band-muted #8ea3b6; --band-line #1f3349.
Calls: Co-sell --good; Recruit blue (light #2f6fd6, dark #6fa1f0); Develop orange (light #d9601f, dark #ee8a52); Team violet (light #7b52d6, dark #a98bf0); Displace red (light #c23b3b, dark #ec6f6f); Watch --muted; Us --accent. Factor colours in score bars: Presence --accent, Momentum orange, Capability blue, Alliance --good.
Fact highlight: background linear-gradient(transparent 58%, a soft amber 58%), 1.5px bottom border in amber, cursor help; seller_input facts a dotted --part underline.
Type: title clamp(1.9rem, 4.6vw, 3.4rem), weight 800, font-stretch 72%. Tab questions 1.75rem, weight 750. KPI values 1.9rem, weight 800, tabular numbers. Eyebrows and chips: mono, 0.58 to 0.72rem, uppercase, letter-spacing 0.05 to 0.09em. Body 0.95rem, line-height 1.55, prose max 70 characters wide. Call pills: mono caps with a coloured dot, rounded; cards 6 to 8px radius with 1px rules and a 4px left border in the call colour; tables with mono uppercase headers on --surface-2 and horizontal scroll on small screens; respect prefers-reduced-motion.

=== FINAL CHECK BEFORE YOU PUBLISH ===
- Seller, seller type, mode, scope filter, play map, windows and read mode are resolved and shown on Method, with the exact Draup names that returned data.
- Both lists follow the list rules; staffing firms, job boards, the client or segment's own companies and EXCLUDE names are left out and named.
- Every fit and strength recomputes from its scores, every score follows the printed rule, every call follows the call table; Team appears only for a services seller.
- Every alliance level of 1 or 2 rests on a NEWS story or a KNOWN PARTNERS line on the ledger; every unknown tier is a fill-in.
- Every Co-sell and Recruit partner has an ask and evidence; every play names partners on the lists and a first step.
- Every {{id| marker resolves; the leftover-digit scan finds nothing outside the exemptions; the claim, rules, language and structure checks pass.
- No em or en dashes, no he, she, him, her, his or hers, no links, nothing invented, and the page says internal only.
```

## Chat version for ChatGPT and Microsoft 365 Copilot

A structured answer in the chat instead of an interactive page. Replace the `[bracketed]` parts in its INPUTS block.

```text
Act as my alliances and pursuit strategist. Use Draup for Sales for every fact. Don't use outside knowledge unless I ask, and label it if you do.

INPUTS (edit these)
- Company: [Website, e.g. lamnahealthcare.com. One account only; for a whole segment, use the interactive page in Claude]
- Business function: [e.g. IT or Supply Chain]
- I sell: [software, services or both — skip if you ran the start-here prompt]
- What I sell: [One line, e.g. AI and automation platform — skip if you ran the start-here prompt]
- Partners to evaluate (optional): [e.g. Tailspin Partners, Pellmore Consulting]

STEPS
1. If Company names a segment (a vertical and a region) rather than one company, say this version maps one account at a time and ask me which account to start with. Find the company by its website (no match: retry once by name, show match and score) and confirm it's the parent, not a subsidiary or sister company. If several match, ask me. Use Draup's exact name from then on.
2. Pull priorities in [Business function]; keep up to 8 most relevant to [What I sell], newest first, with source and quarter.
3. For each priority, list up to 4 linked providers and 4 linked products, skipping subsidiaries, agencies and staffing firms.
4. Pull the provider ranking limited to [Business function] (or its main workloads) and for the whole account: "in function / total".
5. Tag each Partner (complements what I sell), Displace (does what I sell) or Neutral; for software sellers, services firms and our platforms are never Displace.
6. Compare any partners I named: engagements in [Business function] at the account, in total there, and in [Business function] across its industry.
7. People and timing: the top 3 leaders in [Business function] and the most important 90-day news item where [Company] is the actor.

OUTPUT
- Bottom line: 2 sentences — who to team with and who you'd replace.
- Recommended next step: a person from step 7 (name and title), what to do (often via the best partner's account lead), and the dated why-now (or say none).
- "Priority map": Priority (source, quarter) | Linked providers (in function / total) | Linked tech | Play | Likely owner.
- Play: Partner-led, Displacement, or Open (nothing linked, or only providers with 2 or fewer in-function engagements; editable default).
- "Best partners to call": up to 3, named partners first, with in-function engagements and why.
- Gaps: what Draup lacked; ask in discovery.
- Detail: "Who we'd displace" (up to 3, with engagements and rating) and the head-to-head table from step 6.

RULES
- Links are by workload, not confirmed: say "linked", never "used for".

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Date every fact. If Draup has no data, write "Not in Draup"; never fill gaps from memory. If a name returns nothing, retry once with Draup's spelling and say which worked.
- Quarter and year labels follow the company's fiscal calendar and can run ahead of the calendar year; say so when they do.
- Engagement counts are "active engagements (Draup-derived)", not signed contracts; never quote outsourced headcount.
- Rank providers by engagements yourself.
- News: the named company must be the actor. Drop stock chatter, charity, sponsorships, awards, political commentary, passing mentions, look-alikes and re-dated stories unless they bear on What I sell. Conflicting names or numbers: say so, repeat neither; single-source figures are unverified.
- People: full profile titles and professional information only, checked against the function; flag subsidiary or branch staff. No C-level, EVP or "Head of"? Pull the next page of 10 in the function once for Chief, EVP, CIO or "Head of" titles. Mark "verify" any C-level profile whose tenure or past employers don't fit the parent; keep it out of drafted copy. Several share a title? List them and ask. Leadership data lags about 3 months. End any list of people with one line: profiles found in the function, pages read, and how many were dropped and why.
- If [Company] sells technology or services, drop priorities, news and hiring about its own offerings before choosing an angle; never pitch it its own category.
- Rate a services rival by its share of the account's active engagements in the relevant workloads: Red 30%+ (entrenched), Amber 10–29%, Green under 10% (light; room to wedge in).
- Phone-first: bottom line and next step first; at most 2 tables up front (5 columns, 10 rows each), reference tables under "Detail"; about 450 words including tables.
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Bottom line and next step (named person, dated why-now) first. For [Company]'s top priorities, which providers and tech vendors are linked to each, with their engagements in those areas? Tag Partner, Displace or Open for [What I sell].
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer (page or chat version).

```text
Pick the best co-sell partner for the top Open priority.
```

```text
Show the buying committee for [Business function].
```

```text
Draft a note to the best partner's account lead proposing a joint session with the person in the next step.
```

## Tips for better results

- A provider linked to a priority works in the same workloads; it hasn't necessarily won that initiative. Check its in-function engagements before pitching a partnership.
- Name the partners you're weighing in KNOWN PARTNERS. The head-to-head comparison is often the most useful part of the answer.
- Open priorities with no strong incumbent are often the quickest entry.

## Related prompts

- [Partner profile](../../prompts/13-partners-and-alliances/partner-profile.md): The partner's clients by vertical and region, its practices and workloads, its skills and hiring in your technology, its alliances and leaders.
- [Co-sell target list](../../prompts/13-partners-and-alliances/cosell-targets.md): The top accounts where the partner is active and your offering fits, with the entry point for each.
- [Deal win plan](../../prompts/08-deal-strategy/win-plan.md): Deal context, incumbents and rivals, the buying committee, win themes tied to stated priorities, proof points, risks and a 30-day action plan.
- [Incumbent and competitor map](../../prompts/09-competitive-intelligence/incumbent-competitor-map.md): Each provider's share of active engagements, a vendor-by-workload heat grid, a where-to-play chart, and the platforms in use.
- [Best entry points: expand or new](../../prompts/11-account-planning/entry-points.md): The five best ways in for what you sell, each marked Expand (we already serve it) or New, with dated evidence, incumbents, any installed competitor and the likely owner.

<details>
<summary>Under the hood: Draup tools this prompt typically uses</summary>

`accounts_location_insights_key_locations_map_v3`, `accounts_partnerships_investments_v3`, `get_account_details_v3`, `get_account_financials_v3`, `get_account_id`, `get_account_priorities_v3`, `get_account_signals_v3`, `get_account_tech_stack_products_v3`, `get_deals_customer_v3`, `get_deals_landing_data`, `get_deals_service_provider_v3`, `get_deals_workloads_v3`, `get_outsourcing_engagement_details_v3`, `get_product_competitors`, `get_tech_stack_trend_v3`, `get_universe_companies_count_v3`, `talent_demand_top_companies_v3`, `talent_demand_visualize_digital_products_v3`, `talent_demand_visualize_workloads_v3`

Status: **tested live**. Prompt id: `partners-partner-map`.

</details>

---

[Back to Partners and alliances](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-team-and-stage) · [Playbooks](../../playbooks/README.md) · [Glossary](../../guides/glossary.md)
