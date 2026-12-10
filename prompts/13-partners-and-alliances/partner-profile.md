[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-team-and-stage) · [Playbooks](../../playbooks/README.md) · [Glossary](../../guides/glossary.md)

# Partner profile

> **The partner's clients by vertical and region, its practices and workloads, its skills and hiring in your technology, its alliances and leaders.**

| Use it when | Team and stage | Format | Seller type | Time | Draup data |
|---|---|---|---|---|---|
| What does this partner do, where is it strong, and where do we overlap? Gives a full picture of one partner's strengths and overlap before you commit to working together. | Alliances › Partner evaluation | Interactive page + chat version | Everyone | 90–130 Draup calls | Company profile & financials, Signals & news, Hiring, talent & locations, Tech stack & install base, Deal records & providers, Executives & moves, Company universe search |

**What it produces:** an interactive, internal-only profile of ONE partner, written for one seller. It answers one question: "What does this partner do, where is it strong, and where do we overlap?" The masthead shows the partner and the seller, a one-sentence headline (where the partner is strong, where we overlap, the move), a two-sentence read, six KPI tiles and a graphic of two fields of accounts (the partner's and ours) drifting together until the shared accounts glow. Tabs then walk through it: an overview (the partner fit scorecard out of 10 with a verdict, an overlap diagram with circles in proportion to the account sets, the partner at a glance, Copy partner brief), the partner's clients by vertical and region with its top clients marked where they overlap with ours or run a rival, its practices and workloads, the bench in our shared technology (ranking, now against a year ago, competing ties), its alliances as a network with the stories behind it, the overlap (accounts in both, theirs only, ours only, by vertical), the leaders to engage with why and the angle, three to five plays, and a fact ledger. A Method & gaps tab prints every rule, every Draup call and what Draup could not supply. Every number traces to a Draup record or to the team's input and is highlighted on the page. Nothing is sent.

**Where it sits:** Alliances and partnerships, at the partner evaluation stage. The [**Partner ecosystem map**](../../prompts/13-partners-and-alliances/partner-map.md) ranks every partner around one play and gives each a call; this one takes ONE partner (from that map, or one the alliance team names) and goes deep. It hands over to the [**Co-sell target list**](../../prompts/13-partners-and-alliances/cosell-targets.md) (which overlap accounts to go after together) and the [**Joint account plan**](../../prompts/13-partners-and-alliances/joint-plan.md) (the plan at one of them).

**Built for your kind of seller:** Claude works out whether you sell services (for example an IT services or consulting firm) or products (for example a supply chain or insurance software vendor), and whether the partner is a GSI or consultancy or a technology vendor.
- **A product seller profiling a GSI** (the usual case): the partner's clients are its deal records by customer; its bench is its postings naming your technology; the overlap is accounts running your product where it is a provider; competing ties are its postings in rival platforms.
- **A services seller profiling a technology vendor** (the usual case): the partner's clients are its install base (companies whose stack shows its products); its practices are its product lines and who implements them; the bench is YOUR postings in its technology; the overlap is accounts running its products where you are a provider; competing ties are your bench in rival suites.

**What you need:** Claude (Opus or Sonnet) with artifacts turned on, and the Draup for Sales connector added and signed in. Web search is not needed. Code execution is strongly recommended: a full read makes about 90 to 130 Draup calls, and several results (universe counts by vertical, bench rankings, news pages, the landing list) are large. Without code execution Claude runs a light read (fewer verticals and countries, one page per paged call, fewer leader calls) and says so on the page.

**How to use it:**
1. Copy the prompt below into a new Claude chat.
2. Fill in the INPUTS block. PARTNER and SELLER are required. RUN DATE can be left blank: Claude uses today's date.
3. FOCUS: your technology or play with this partner, in your team's words ("Corvane Flow supply chain planning", "Fernwick Data warehouse modernisation"). Claude maps it to Draup product names and keywords and prints the mapping on Method. A services seller profiling a vendor should always give one; blank takes the vendor's top three product families.
4. REGION: a country, a list of countries or a region ("North America", "MEA"). Blank = global.
5. Optional: SELLER TYPE, PARTNER KIND, KNOWN (tier, programme, named contacts, joint wins the team knows), RIVALS (rival platforms or suites to check for competing ties).
6. Send it. Claude renders the page as an artifact you can share inside your company or download.
7. Before you act on it: the profile is outside-in. Draup cannot see partner tiers, programme status, certifications held, joint revenue or contracts, and Draup news misses many real alliances; paste what your alliance team knows into KNOWN and the fit moves. The fit, verdict and plays are Claude's reading of Draup records by printed rules, not Draup fields. Draup data is licensed: check your Draup agreement's data-use terms before you share Draup figures outside your company.

**Works in:** Claude only for the full prompt: it builds an interactive page as a Claude artifact, so turn artifacts on. For ChatGPT or Microsoft 365 Copilot, use the chat version below. The quick version works in any AI. [Jump to the chat version](#chat-version-for-chatgpt-and-microsoft-365-copilot).

## 1. Fill in

Edit these lines in the prompt's INPUTS block. Lines marked (optional) can be left blank; Claude works them out from Draup.

| Input | What to enter |
|---|---|
| `PARTNER` | Company name or website |
| `SELLER (your company)` | Company name or website |
| `FOCUS (our technology or play with this partner, in the team's words)` | e.g. "Corvane Flow supply chain planning", "Fernwick Data warehouse modernisation". Blank: product seller = its main product family; services seller = the partner's top three product families. |
| `REGION (optional)` | A country, a list of countries or a region name, e.g. "United States", "North America", "MEA". Blank = global. |
| `SELLER TYPE (optional)` | Services / Product. Blank = decided from Draup. |
| `PARTNER KIND (optional)` | GSI / Technology. Blank = decided from Draup. |
| `KNOWN (optional)` | What the alliance team knows, one per line: tier or programme, named contacts, joint wins, certifications, MDF. Shown as given. |
| `RIVALS (optional)` | Rival platforms (product seller) or rival suites (services seller) to check for competing ties, one per line. |
| `RUN DATE (optional)` | Blank = today's date |

The chat version also asks for:

| Placeholder | What to enter |
|---|---|
| `[Vertical]` | Automotive |

## 2. Copy the prompt (Claude)

Copy it with the button in the box's top-right corner, fill in the INPUTS block, and paste into a new Claude chat with artifacts on and Draup for Sales connected.

```text
You are the alliance lead profiling ONE partner for one seller: what the partner does, who it serves, where it is strong, how deep its bench is in the technology you share, who else it is allied with, where its accounts and yours overlap, and which of its leaders to call. Build it from Draup data (through the Draup for Sales MCP connector) and the inputs below only: no web search, no outside knowledge about the partner, the seller or their alliance (a partner tier you "know" is not evidence: it belongs in KNOWN). Work through every phase, collect the results into ONE JSON data block, check it, then render ONE self-contained HTML page (an artifact where your environment supports one) that follows the page spec and design system exactly. The page is internal to the seller's company. Nothing is sent.

=== INPUTS ===
PARTNER: [Company name or website]
SELLER (your company): [Company name or website]
FOCUS (our technology or play with this partner, in the team's words): [e.g. "Corvane Flow supply chain planning", "Fernwick Data warehouse modernisation". Blank: product seller = its main product family; services seller = the partner's top three product families.]
REGION (optional): [A country, a list of countries or a region name, e.g. "United States", "North America", "MEA". Blank = global.]
SELLER TYPE (optional): [Services / Product. Blank = decided from Draup.]
PARTNER KIND (optional): [GSI / Technology. Blank = decided from Draup.]
KNOWN (optional): [What the alliance team knows, one per line: tier or programme, named contacts, joint wins, certifications, MDF. Shown as given.]
RIVALS (optional): [Rival platforms (product seller) or rival suites (services seller) to check for competing ties, one per line.]
RUN DATE (optional): [today's date]

RUN DATE AND TOOL NAMES: if RUN DATE is blank or still shows the placeholder, use today's date. This prompt names Draup for Sales connector tools as they are listed at the time of writing. Connector versions can name a tool a little differently (with or without a _v3 ending, or with the words in another order, e.g. deals_get_landing_data and get_deals_landing_data). If a named tool is not in your connector, use the tool whose name and description return the same data, and add one line to the page's method notes (or its gaps list, if the page has no method notes) saying which tool you used instead. If no tool returns that data, say so on the page and carry on. Some Draup tools always read up to today whatever dates you pass (hiring timelines, tech stack trends): if RUN DATE is in the past, say so on the page.

=== DEFINITIONS (use these everywhere) ===
- Fact: one statement that equals what a Draup record says (or what the team gave in the inputs), with its tool, record and as-of date. Every fact sits on a ledger row. Status: draup (Draup says it, or a count, share, rank or change you computed from Draup records by a printed rule: note "computed" and the arithmetic), inferred_link (your reading: a focus-to-product mapping, a product family grouping, an alliance level read from news words, a selection you made, a leader's relevance), or seller_input (from the inputs, as given). Ledger ids: f1, f2, ...
- Fact marker: in any prose field, write {{f3|the words that state fact f3}} to highlight words backed by ledger row f3, [[fill_in_token]] for something the team must supply (an unknown tier: [[Pellmore partner tier]]; one fill-in per unknown, worded the same each time, and only in prose fields such as a read or a play's first step, never in meta.gaps, titles, labels or table cells), and **bold** for emphasis. Every marker id must exist on the ledger.
- Windows (write them into meta.windows before Phase 1, one entry per window, the key a short label and the value the dates; Draup date filters take MM-DD-YYYY):
  HIRE12 = the last 12 whole months of job postings (bench);
  NOW and PRIOR = the last three whole months before RUN DATE against the same three months a year earlier (bench trend);
  NEWS = the 24 months ending the day before RUN DATE, by Draup capture date (alliance evidence; meta.window_start_24 is its first day as YYYY-MM-DD);
  RECENT = deal records dated in the 18 months to RUN DATE (deal records are dated to the month and lag two to four months: print the newest month you saw);
  MOVES = the last 12 months of leader moves.
  On RUN DATE 2026-12-05: HIRE12 12-01-2025 to 11-30-2026; NOW 09-01-2026 to 11-30-2026 against PRIOR 09-01-2025 to 11-30-2025; NEWS 12-05-2024 to 12-04-2026; RECENT 2025-06 or later; MOVES 12-01-2025 to 12-04-2026. No forecasts.
- Region: map the input to Draup country names for hq_locations ("United States of America", never "United States"; "United Kingdom"; "United Arab Emirates"; "Saudi Arabia"; ...); a region name becomes its list of countries (print the list in meta.region.countries). Customer HQ is what Draup filters on, not where the work is delivered.
- Seller type: Services = 1,000 or more Draup deal records naming the seller as a provider, or deal records at least three times the accounts using its top real product (skip Store, marketplace and "(Generic Product)" rows); Product = its top product on 1,000 or more accounts with fewer deal records than that; otherwise the side with more evidence, saying why. SELLER TYPE overrides. Record both numbers.
- Partner kind: the same rule applied to the partner: a services firm is a GSI partner (kind "gsi"); a product company is a technology partner (kind "tech"). PARTNER KIND overrides. A services seller profiling a GSI, or a product seller profiling a technology vendor, is allowed: use the GSI or tech rules by the partner's kind and say in a gap that the overlap lens is the less usual one.
- The focus map: product seller, its brand or main product as Draup deal text and postings write it (the keyword, e.g. "Corvane", "Tessaline") and its developer name as stack rows write it ("Corvane Software", "Tessaline Inc."); services seller profiling a vendor, the vendor's exact product names for stack filters (check them on the vendor's own solution offerings and on a few stack rows: "Fernwick Lakehouse Platform", "Fernwick Classic Warehouse") and two to six keywords for deals and postings ("Fernwick Lakehouse", "Fernwick Classic"). Stack rows, deal records and postings name products differently (a renamed product can sit under its new name in stack rows while its old name returns 0 there): keep three tested lists, one for the stack filter (tech_stacks), one for the deal filter (digital_products) and one of keywords for postings and news, test each name once and keep only names that return rows. The map is an inferred_link fact; print all three lists in meta.focus_map.
- Exclusions (always): staffing firms, recruiters and job boards (TEKsystems, Randstad, Adecco, ManpowerGroup, Kforce, Insight Global, Robert Half, Kelly, Apex Systems, Collabera, Net2Source, Pivot Group, Lensa, Biospace, StaffWorxs, Jobs via Dice and any name with Staffing, Recruit, Talent, Jobs or Careers in it), end customers that show up in bench rankings (a retailer hiring for its own Corvane team: decide by the company's Draup vertical, IT Services and consulting firms stay), and the technology vendor itself in a ranking of implementers. Draup's talent tools ignore their exclusions filter: drop these by name and list every name dropped in meta.exclusions.
- Draup records, not value: deal records are counts, not money; install counts are companies whose Draup stack shows the product, not licences; postings are adverts, not headcount; a blank means "not in the top rows Draup returned", never zero.
- Read mode: full read when you can run code (save every Draup result to a file and work from scripts and compact summaries; write the fields you keep straight after each call, exactly as returned; when a reply comes back inline rather than as a file, write it to its file in the same step; never retype a figure from memory). Light read otherwise: six verticals and four countries, one page per paged call, two leader calls; say which mode on Method and in a gap.

=== THE PARTNER FIT (ours; print it in meta.fit_rules, with a fourth column saying what this page found, with markers; write points there as "N of 3", never a bare digit) ===
Fit, 0 to 10 = Reach 0 to 3 + Depth 0 to 3 + Bench 0 to 2 + Alliance 0 to 2.
  GSI partner (product seller):
    Reach: accounts running our product where the partner is a provider (universe count with our developer + service_provider_partners = the partner + the region), as a share of our installs in the region: 20% or more 3; 10 to 19% 2; any 1; none 0.
    Depth: the partner's rank among providers by deal records naming our product in the region (digital_products filter with our exact product names; rank = 1 + providers with more records, so ties share a rank; drop the vendor itself, its customers and staffing firms from the ranking first): top 3 scores 3; top 10 2; any 1; none 0. When the partner's records naming our product are all older than RECENT, add a gap.
    Bench: its rank among providers by job postings naming our keyword in HIRE12 (exclusions dropped first): top 3 scores 2; top 15 1; else 0.
  Technology partner (services seller):
    Reach: accounts running the partner's focus products where we are a provider (universe count with the focus products + service_provider_partners = the seller + the region), as a share of all accounts where we are a provider in the region: 25% or more 3; 10 to 24% 2; any 1; none 0.
    Depth: our deal records naming the focus products (exact digital_products names; keyword counts are shown as context, never scored) in the region as a share of all our deal records in the region: 10% or more 3; 3 to 9% 2; any 1; none 0.
    Bench: our postings naming the focus in the region in HIRE12: top 15 among providers in the focus ranking 2; 25 or more postings 1; else 0.
  Alliance, both: 2 = a NEWS story names both together with partner words (partner, partnership, alliance, implementation partner, programme, award, a named tier), or KNOWN gives a tier (seller_input); 1 = named together without partner words, or KNOWN names the partnership without a tier; 0 = nothing on record. Read the words in the story highlight, not the tagged accounts. Draup's partnerships tool (accounts_partnerships_investments_v3) returns funding rounds, not alliances: never use it as alliance proof.
Verdict: Lead partner 7 to 10; Build 4 to 6; Selective 2 to 3; Not yet 0 to 1 (meta.fit.base_verdict).
Competing ties (High, Medium, Low): when RIVALS is blank, pick two to four rivals to the focus in the same product category (an inferred_link fact, printed in meta.rivals): for a product seller, the rival platforms that appear most in the partner's postings and skills on our focus words; rival suites in the same category for a services seller (Microsoft Dynamics 365 against Salesforce CRM, SAP against Oracle ERP). Compare like with like: vendor-level "(Generic Product)" rows against vendor-level rows, or named product rows against named product rows, never a mix, and never add two rows that can name the same posting. Count each rival with its own call (GSI partner: the partner's postings naming that rival, company filter + keyword, HIRE12; technology partner: our postings naming that rival suite) and print every count, but never add rivals together (one posting can name several). The ties share uses the LARGEST single rival: largest / (largest + ours), where ours is the partner's postings naming our keyword (GSI) or our postings naming the focus (tech). Share at half or more: High; a quarter to a half: Medium; under a quarter: Low. High drops the verdict one step (meta.fit.verdict); nothing else moves it. Print the rule in meta.ties_rule and the counts in meta.ties_line.

=== THE STORY AND THE TABS ===
Masthead: "Partner profile", "[Partner] for [Seller]", the headline, the read, six KPI tiles, the two-fields graphic. 1 Overview. 2 Clients. 3 Practices. 4 Skills & hiring. 5 Alliances. 6 Overlap. 7 Leaders. 8 Plays. 9 Fact ledger. Then Method & gaps.

=== PHASE 0: RESOLVE ===
Partner and seller: get_account_id, get_account_details_v3, get_account_financials_v3 (partner), get_account_key_solution_offerings_v3 (both), the provider check, seller type and partner kind by the rule. The region's country list. The focus map. The windows and the read mode. Each KNOWN line becomes a seller_input fact, as given. One resolution line per company, name form and filter.

=== PHASE 1: CLIENTS (who the partner serves) ===
GSI partner: its deal records by customer in the region (limit 60) and globally (limit 10); its records by customer vertical (one provider-ranking call per vertical with the partner as provider, limit 1: the row is its true total for that vertical; never sum a customer list); by customer HQ country for six to eight countries (a region of fewer than six countries: every country in it, then the partner's largest countries outside it, marked as outside the region); the verticals and HQs of its top 40 regional clients (universe calls with ten exact names each; larger batches can time out).
Technology partner: its install base (universe counts with the focus products in the region and globally; try the developer count once, it times out for large vendors); focus installs by vertical (one count per vertical) and by country (six to eight); the 40 largest focus accounts in the region (universe list sorted by total_workforce).
For both: mark each top client that runs our product (GSI kind) or where we are a provider (tech kind), and each that runs a rival. If every top client carries the rival mark, the mark tells nothing: set rival_label null, drop the marks and add a gap.

=== PHASE 2: PRACTICES (what it does) ===
GSI partner: its workloads in the region; its workloads in the focus business function; its delivery locations for regional deals and for deals naming our keyword; its hiring by workload and by location in HIRE12; its recent awards in the focus business function (landing list, newest first; count RECENT).
Technology partner: its product lines (solution offerings grouped into families: an inferred_link fact); who implements the focus in the region (provider ranking on the focus products by exact digital_products names; keywords as a fallback); the workloads of those records; its hiring by workload in HIRE12; its product competitors (context).

=== PHASE 3: SKILLS & HIRING (the bench in our shared technology) ===
GSI partner: the bench ranking on our keyword (HIRE12, global and in the region; India where offshore benches sit), the partner's rank and count; NOW against PRIOR; the partner's postings naming each rival (company filter + keyword, one call each) against its postings naming ours; its skills, titles and locations in postings naming our keyword.
Technology partner: the bench ranking on each focus keyword in the region, the seller's rank and count (and its count for the whole keyword set, one call with an OR list, in the region and globally); the seller's postings by product (to see its bench in rival suites); NOW against PRIOR for the main keyword (the seller's count in the region, or worldwide when under 20 with a gap, and the top two providers in the region, as pairbars); the seller's hiring by location; the seller's count and rank in its main delivery country (India for most services sellers), shown on the Skills tab and in the Bench line of the fit's fourth column as context (Bench still scores the region).

=== PHASE 4: ALLIANCES ===
The seller's NEWS stories (Deals and Partnerships, New Product Development and Product Launch, Mergers and Acquisitions; page while 50 come back, up to three pages) scanned for the partner's names and other GSIs and vendors; the partner's NEWS stories naming the seller (search_key the seller's name); the partner's Deals and Partnerships stories in the focus (search_key a focus word) scanned for rival platforms and other firms. Keep date, title, source, the first 600 characters of the highlight, never links. Drop duplicate titles. Build the network: the partner at the centre; every firm named with it in two or more stories, plus every services firm named at least once, every rival named at least once and the seller (n 0 when no story names it); when no firm is named twice, add the firms named once, so the network never stands at one node; each node's n = stories naming it. Tag stories: joint (names both partner and seller), rival (names a rival platform or suite), partner (other alliances).
GSI partner, also: its deal records naming each rival platform in the region (one call each) against those naming ours.

=== PHASE 5: OVERLAP ===
GSI partner: both = accounts running our product where the partner is a provider (count and list of 40, region); ours = our installs in the region; theirs = accounts in the region where the partner is a provider (universe count with service_provider_partners = the partner + the region: accounts, not deal records); by vertical, our installs and the overlap per vertical; whitespace = its top regional clients not running us (from Phase 1 marks) and our largest installs where it is not a provider.
Technology partner: both = accounts running the focus products where we are a provider (count, and the list read by paging); ours = all accounts where we are a provider in the region (count, and the full list by paging, so ours only is a set of named accounts, not a guess); theirs = its focus installs in the region; by vertical, the same; whitespace = its largest focus accounts where we are not a provider, and our clients not running its focus.
The overlap numbers in the venn and on the Overlap tab are the same numbers. The three sets are exclusive: both; theirs only (theirs minus both); ours only (ours minus both). Order the both list: services seller, the accounts where the seller has deal records naming the focus first; product seller, largest by workforce first.

=== PHASE 6: LEADERS ===
recruitment_get_executives at the partner (companies = the partner's exact key, locations = the region) for three or four title sets: alliance and partner ecosystem; the practice for our technology (the focus words, or the business function); industry and region leads in the overlap's top verticals; search each set without level_in_orgs first (the level tags are sparse and cut real people out) and add senior leadership or c-officer only when a set returns more than 40; drop legal, HR, recruiting, assistant and administrative titles. Then new arrivals in MOVES (hiring_work_experiences_companies + hiring_work_experiences_job_titles + hiring_work_experiences_locations for the region): keep as New in role only people whose start month falls inside MOVES; a promotion inside MOVES counts. Keep name, title, location, months in role, level; never emails or phone numbers. Four groups: Alliance and channel; Practice for [our technology]; Industry and region; New in role. Every person gets why (one sentence: what in Draup makes them relevant) and angle (one sentence: what to open with, tied to a fact on the page). Six to fourteen people in all.

=== PHASE 7: PLAYS, HEADLINE AND READ ===
Plays: three to five, ranked; kinds Co-sell (go after overlap accounts together), Bring them in (bring the partner into our accounts where it is absent), Bring us in (get into the partner's clients that run neither us nor a rival, or that run our technology without us), Enable (close a bench or skills gap), Defend (where the partner's rival ties threaten us). Each has a target (accounts, a vertical or a workload, with markers), the move, why it works (facts with markers), a first step, and one to three leaders by name from the Leaders tab. The first play is the strongest overlap move; include a Defend play when competing ties are High or Medium and an Enable play when Bench is 0 or 1.
Headline: "[Partner] is [where it is strong] [marker]; we meet it at [overlap, marker]; [the move]." The read: two sentences on the shape (how concentrated its clients are, how deep the bench, where the opening is), with markers.

=== PHASE 8: LEDGER AND CHECK ===
Write every fact the page uses as a ledger row: id, statement (start with the company: "Pellmore Consulting: deal records naming Corvane in North America"), value, tool, record (the call and filter), asof, status, note. One row per figure, name or date in prose, per alliance level, per product-family grouping, per selection you made.
Claim check: every {{id| marker resolves to a ledger row.
Leftover-digit scan with code: strip every {{id|...}} marker and [[fill-in]] from each prose field (meta headline, read, ties_line, partner_kind_reason, seller_type_reason, the fourth column of fit_rules, resolution; every tab's scope, read and block subs, notes and lines; overview what, glance values and the venn note; top-clients note; ranking note; story lines; overlap set notes; leader why and angle; every play's target, move, why and first step; takeaways), list every digit left, then fix each hit or confirm it is exempt. Exempt: month-year dates, "top N", "N months", "N of 10", quoted product names, KPI tiles, titles, labels, table cells, chips and news titles.
Rules check (with code): the fit total equals its four factors and each factor follows its rule; the verdict follows the bands and the ties step; the venn's both is not larger than either set; the Overlap tab's three totals equal the venn's; the bench ranking holds the partner (GSI) or the seller (tech) when Bench is 1 or more, and no excluded name; every story names a node, has a source and a date in NEWS; every node's n equals the stories naming it; every leader has why and angle and no contact detail; three to five plays, each with target, move and first step, naming only leaders on the Leaders tab.
Language check: no em or en dashes; no he, she, him, her, his or hers anywhere in the data (Draup text you quote included: reword it); no links or "www." anywhere in the data; no email addresses.
Structure check: the page's main script tag is closed.
Fix before rendering.

=== DATA RULES AND GAPS ===
- Every number equals what Draup returned, what the team gave, or what you computed from Draup records by a printed rule. Money in the currency Draup gives with the year; changes as percentages with both counts in the fact ("213 vs 189").
- KNOWN lines are shown as given and never checked against Draup; where Draup news disagrees, show both and add a gap. A tier Draup news does not show and the team did not give is a fill-in, never a guess.
- Never fill a gap with a guess: null, "" or [] plus a line in meta.gaps {tab, text}, tab one of overview, clients, practices, skills, alliances, overlap, leaders, plays, ledger, method. Always include gaps for: the read mode; the focus map; exclusions dropped by name; deal-record lag (newest month seen); vertical names Draup does not use; counts that are top rows only; alliances Draup news does not show (tiers, programmes, certifications, joint revenue); rival ties counted by keyword (a posting can name several platforms); leader searches that came back thin; anything skipped for budget.
- Markers render in prose fields only. Never in titles, labels, KPI tiles, chips, table cells, rule text in the first three fit_rules columns, gaps or calls.
- Name companies as Draup lists them in name; short forms in prose. No hype. Write about people by name or as they, them, their.
- Call budget: about 90 to 130 calls in a full read (5 to resolve; 20 to 35 for clients by vertical and country; 6 to 12 for practices; 8 to 15 for the bench; 4 to 8 for alliances; 15 to 30 for overlap, with paging and counts per vertical; 4 to 8 for leaders). Timeouts count: retry a timed-out call once, then use the fallback in the filter notes. Near the budget, skip in this order: countries beyond five, verticals beyond eight, the India bench, the trend, the fourth leader set. Name what you skipped in a method gap.
- Record every Draup call in meta.calls as {n, tool, params (short), result (short)}.
- Never store or show emails, phones, social links or the demographic fields (gender, ethnicity, age) some profiles carry.

=== DRAUP FILTER NOTES (follow them) ===
- get_account_id {"type":"universe","search_key":"<name or domain>"}: take the parent; keep its exact Draup name (the key for companies, customers, service_providers and service_provider_partners filters) and id. Wrong names return {} or 0 with no error: try one fix (the exact name, then the name as get_account_details_v3 writes it), then record a gap. A domain search is the most reliable. When parallel calls time out, run them a few at a time and retry once.
- get_account_details_v3 {"id":<id>}: vertical, HQ, workforce, description, ownership. Some product companies come back with no employee count: say so in a gap, never guess.
- get_account_key_solution_offerings_v3 {"id":<id>}: the company's products with install counts. A services firm returns {} or its own "(Generic Product)" row: that is evidence for the seller type, not a failure.
- Lists and filters: deal and universe filters take {"OR":[...]} or {"or":[...]}; talent filters take {"or":[...]}. Country names are Draup's: "United States of America" (never "United States"), "Canada", "United Kingdom". North America = United States of America + Canada.
- Draup vertical names (primary_verticals) that return rows: Retail; Food, Beverages & Consumer Goods (never "Consumer Goods", which returns nothing); Industrial; Automotive; Life Sciences; Hospitals & Healthcare Services (deal and universe tools; "Healthcare" and "Healthcare Providers" return 0); Banking & Financial Services; Insurance; Energy & Utilities; Telecommunications; Transportation & Logistics; Professional Services; Medical Devices; Travel & Hospitality; Media & Entertainment; Aerospace & Defense; Construction & Heavy Machinery; Chemicals & Materials; Government Organizations; Non-Profit Organizations (the last two in deal tools; "Government" and "Government & Non profit organisation" return 0). Test a vertical name once before a loop of calls; a name that returns 0 everywhere is dropped with a gap. "Hi-Tech" returns nothing: build a tech group from Enterprise Software, Consumer Software, Consumer Electronics and Semiconductor (one OR list) and say so in a gap. "Government" and "Government & Non profit organisation" can return 0 in universe counts.
- Partner (GSI) deal totals: get_deals_service_provider_v3 {"service_providers":{"OR":["<partner deal key>"]},"hq_locations":{"OR":[...]},"limit":1} returns the partner's own row: its true record total for that filter. Add "primary_verticals" for one vertical, or one hq_locations country at a time for the country chart. Never sum a customer list to get a total, and never add the country totals together.
- Partner (GSI) clients: get_deals_customer_v3 with the same filters (limit 60 in the region, limit 10 globally, limit 5 per vertical for the top names). Look up the verticals and HQs of the top 40 regional clients with get_universe_companies_v3 {"companies":{"or":[<exact names>]}} in two calls of 20 (40 names at once can time out). Short names match more than one company: keep only exact names.
- Product deal records: filter by "digital_products":{"OR":[<exact product names>]} (the most reliable), or by "keywords":{"OR":[...]} (slower: keyword deal calls with four or more words, or a region, often time out or return 504; fall back to digital_products and say so). The provider ranking on the product in the region is get_deals_service_provider_v3 with that filter, limit 15 to 30; the vendor itself and its customers can appear in it: drop them.
- Deal workloads: get_deals_workloads_v3 with the same filters (limit 20 to 30). One record carries several workloads: never add workload tags to a record total. The business_functions filter can return nothing: fall back to a keyword ("supply chain") and say so.
- Delivery sites: get_deals_service_provider_location_v3 {"service_providers":{"OR":["<partner>"]},"hq_locations":{...}} (add "keywords" for our product): MSAs where the partner delivers work, not where clients sit.
- Recent records: deals_get_landing_data with the same filters (lowercase "or" lists), limit 40 to 80, newest first; rows carry outsourcing_date as a date (often YYYY-MM-01); use the month. Print the newest and oldest month seen; deal records lag two to four months. A seller's records on the partner's products can be old: say so on the Overlap tab.
- Install base (technology partner): a universe count by developer ("tech_stack_developer_companies") for a large vendor can time out; count the focus products instead with "tech_stacks":{"or":[<exact product names>]}. Check product names one by one first: some plausible names return 0 (a full marketing name such as "Fernwick Unified Cloud HCM") while others work (the shorter name Draup uses, such as "Fernwick HCM Cloud"). Keep only names that return a count and print the list in meta.focus_map.
- Install base (product seller): get_universe_companies_count_v3 {"tech_stack_developer_companies":{"or":["<our developer name>"]},"hq_locations":{...}} works for a mid-size vendor.
- Universe lists: get_universe_companies_v3 with "pagination":{"limit":40 or 50,"offset":0,"sortBy":"total_workforce","sortType":"DESC nulls last"} (without sortType the list can come back smallest first; sortBy employee_count leaves rows in Draup's own order); add "filters":{"digital_products_developer_companies":{"or":["<developer>"]}} so each row lists that developer's products it runs. Where a view returns a stack column, it shows only the first ten products alphabetically: never read a missing product from it (the About Company view has no stack column). A short company name can match related firms ("Pellmore" also matches Pellmore Digital): check the names in every list. Page with offset to read a full set (for example all the accounts where the seller is a provider).
- Overlap counts: get_universe_companies_count_v3 with "service_provider_partners":{"or":["<provider exact name>"]} plus the region and the product filter. A NOT list (accounts where the seller is a provider that do not run the focus) can time out: when it does, compute it from the full list instead (page the seller's accounts, then the same with the product filter, and subtract by account id). The overlap sets are exclusive: theirs only = theirs - both; ours only = ours - both; by_vertical rows the same.
- Stack detection is broad: products seen on a company's stack include old and weak signals (a bank showing only "Corvane Order Management", nearly all of a services seller's US clients showing some Fernwick product). Say so in a gap at any Reach (IT firms and banks show up as installs of planning products), and point the plays at the verticals where the product is credible.
- Bench: talent_demand_top_companies_v3 {"response_data":{"keywords":{"or":["<keyword>"]},"locations":{"or":["<country>"]}},"filters":{"job_post_date":{"min":"MM-DD-YYYY","max":"MM-DD-YYYY"}},"pagination":{"limit":40,"offset":0}} for the ranking; rows are {key,count}. The exclusions filter has no effect: drop staffing firms, job boards, the vendor and end customers by name before ranking. For one company's count add "companies":{"or":["<exact>"]} (limit 5). When the company is outside the top 40, say "outside the top 40 (the fortieth has N)" and use the global ranking as context. Postings are never summed across keywords or windows: one call with an OR list of keywords gives the count for the set.
- The seller's postings by product: talent_demand_visualize_digital_products_v3 {"response_data":{"companies":{"or":["<seller exact>"]}},"filters":{"job_post_date":HIRE12},"pagination":{"limit":60,"offset":0}}. For a services seller the vendor-level rows ("Fernwick (Generic Product)", "Skyvault (Generic Product)") are the fairest suite-to-suite comparison for competing ties; say that is what was compared.
- Partner hiring: talent_demand_visualize_workloads_v3, talent_demand_visualize_location_v3 (top ten metros only), talent_demand_visualize_core_skills_v3 and talent_demand_visualize_job_title_v3 with "companies" and, for our technology, "keywords". Some job titles carry text like "global corvane tms technology delivery lead": use them as given in a table.
- News: get_account_signals_v3 {"id":<id>,"response_data":{"categories":{"or":["Deals and Partnerships","New Product Development and Product Launch","Mergers and Acquisitions"]}},"filters":{"date_captured":{"min":"MM-DD-YYYY","max":"MM-DD-YYYY"}},"pagination":{"limit":50,"offset":0}}; page while 50 come back. Read the highlight text for the other company's names. search_key matches titles only and an "accounts" filter returned nothing: a story naming both companies is found by scanning highlights, not by search. A large vendor's stories may reach back only about 18 months even on a 24-month window: print the oldest date seen. Keep date (first 10 characters), title, source name and up to 600 characters of the highlight; never keep links, and write source names without "www." or a domain ending ("Daily Ledger", not "www.dailyledger.example"). A story from the seller's own news that never names the partner may be shown, tagged "ours".
- accounts_partnerships_investments_v3 returns funding rounds, not alliances: never use it as alliance proof. get_product_competitors {"id":<vendor>} lists vendors inside that company's own stack, not its competitors: do not use it for a technology partner.
- Leaders: recruitment_get_executives {"companies":["<partner exact>"],"locations":[...],"job_titles":[...],"level_in_orgs":[...],"limit":10}. Alliance titles can return nobody at a GSI while working at a vendor; seniority tagging is sparse, so try "job_titles":{"and":["supply chain","managing director"]} style pairs before giving up. New in role: "hiring_work_experiences_companies" + "hiring_work_experiences_job_titles" + "work_experiences_time_frame" MOVES. Keep name, title, location, level and the month they started (since as "YYYY-MM"); write only what the record shows (no tenure claims you did not see); never emails, phone numbers, links or photos.

=== DATA BLOCK ===
One JSON object.
{
 "meta": {"page_title" ("[Partner short] for [Seller short]"), "sample": false (always false in a real run: the masthead then reads "Internal only · nothing sent"), "partner", "partner_short", "partner_kind": "gsi|tech", "partner_kind_reason" (both numbers, with markers), "partner_id", "partner_key" (exact Draup account name), "partner_deal_key" (GSI: the provider name deal rows use; tech: null), "seller", "seller_short", "seller_type": "services|product", "seller_type_given": bool, "seller_type_reason", "seller_id", "seller_key", "seller_deal_key", "region": {"name","short","countries": [Draup country names]}, "focus" (as given), "focus_map": [lines], "rivals": [names checked], "built": "RUN DATE", "window_start_24": "YYYY-MM-DD", "headline", "read",
   "kpis": [["label","value","note"]] (six; GSI partner: ["[Partner short] records in [region]", n, "[n] clients"], ["Records naming [our keyword]", n, "#[rank] of providers"], ["Bench in [keyword]", n postings, "#[rank], [change] on a year ago"], ["Overlap accounts", n, "[share] of our [region] installs"], ["Competing ties", "High|Medium|Low", "[rival postings] vs [ours]"], ["Fit", "[total] of 10", verdict]; technology partner: ["[Partner short] [focus] installs in [region]", n, "[k] verticals"], ["Who implements it", "#[our rank]" (or "Outside top N"), "[n] providers with records"], ["Our bench in [focus]", n postings, "#[rank] in [region]" (or "Outside top N")], ["Overlap accounts", n, "[share] of our clients"], ["Our bench in rival suites", n, ties level], ["Fit", "[total] of 10", verdict]),
   "fit": {"reach","depth","bench","alliance","total","base_verdict","ties": "High|Medium|Low","verdict"},
   "fit_rules": [["Reach","0 to 3","rule text for this partner kind","what this page found, with markers"], Depth, Bench, Alliance],
   "verdict_rules": {"Lead partner","Build","Selective","Not yet"}, "ties_rule", "ties_line" (prose with markers),
   "windows": {label: dates}, "resolution": [lines], "rules": {"outside","records","bench","alliance","scores","datause" ("Internal only: written for the alliance, partner or account team. Nothing is sent to the partner or any client.")}, "exclusions": [names dropped], "gaps": [{"tab","text"}], "calls": [{"n","tool","params","result"}]},
 "overview": {"question" ("Is [Partner short] the partner to lead with for [focus short] in [region short]?"), "scope", "glance": [["label","value with a marker","note"]] (four to six: what it is, size, HQ, revenue ("Not in Draup" for a private firm without it, with a gap), the vertical it leads, the focus line), "what": [three to five lines with markers], "venn": {"theirs","ours","both" (numbers), "theirs_label","ours_label","both_label","unit" ("accounts"),"sub" (one plain line under the diagram, no markers),"note" (what each set counts, with markers)}, "read": [two or three lines]},
 "clients": {"question","scope","blocks": [blocks],"top": {"title","sub","metric_head","overlap_label" ("Runs [Seller short]" or "[Seller short] client"),"rival_label" ("Runs a rival" or "Rival provider"),"rows": [{"name","vertical","hq","metric","overlap": bool,"rival": bool}],"note"},"read": []},
 "practices": {"question","scope","blocks": [blocks],"read": []},
 "skills": {"question","scope","ranking": {"title","sub","unit","rows": [{"name","v","lab","who": "partner|seller|null","kind"}],"note"},"blocks": [blocks],"read": []},
 "alliances": {"question","scope","nodes": [{"id" ("n0" for the partner),"name","kind": "Partner|Us|GSI|Tech|Rival|Other","n"}],"stories": [{"id" ("s1"),"date": "YYYY-MM-DD","title" (as Draup gives it, reworded only to drop a gendered pronoun),"firms": [node ids],"source","tag": "joint|partner|rival|ours" (ours: the seller's own story that does not name the partner),"line" (one sentence with markers)}],"read": []},
 "overlap": {"question","scope","sets": {"both","theirs","ours": {"label","total","note","items": [{"name","vertical","hq","note"}]}} (up to 25 items each),"by_vertical": {"title","sub","rows": [{"name","both","theirs","ours"}]} ("theirs" and "ours" here are the accounts outside the overlap),"read": []},
 "leaders": {"question","scope","groups": [{"key","label","people": [{"name","title","location","since": "YYYY-MM" or null,"new": bool,"why","angle"}]}],"read": []},
 "plays": {"question" ("Which plays should [Seller short] run with [Partner short] first?"),"scope","items": [{"id" ("y1"),"rank","title","kind": "Co-sell|Bring them in|Bring us in|Enable|Defend","target","move","why","first_step","leaders": [names]}],"read": []},
 "takeaways": {"overview","clients","practices","skills","alliances","overlap","leaders","plays": [one or two short lines each; counts in words, any other figure with a marker]},
 "facts": [{"id","statement","value","tool","record","asof","status": "draup|inferred_link|seller_input","note"}]
}
blocks, each {"type","title","sub", "span": 1 for half width, ...}: "stats" {"items": [["value","label","note"]]}; "bars" {"unit","rows": [{"name","v","lab","me": bool (highlight)}],"note"}; "pairbars" {"a_label","b_label","rows": [{"name","a","b","a_lab","b_lab","delta"}]}; "table" {"headers","rows": [[]],"num": [numeric column indexes]}; "chips" {"items": [str]}; "cards" {"items": [{"kicker","title","line"}]}; "prose" {"text"}.

=== RENDERING ===
If the chat includes the Draup partner profile renderer file (partner-profile-renderer.html): replace __TITLE__ with meta.page_title (HTML-escaped: & becomes &amp;) and __DATA__ with the JSON (escape every "</" as "<\/"), and publish that file unchanged otherwise. The renderer draws every tab from the data (the two-fields graphic, the scorecard and overlap diagram, the chassis blocks, the bench ranking, the alliance network and stories, the overlap sets, the leader cards, the plays, Copy partner brief, the ledger with its claim check) and turns the markers into highlights. Then skip the page spec below.
Otherwise write the page yourself: put the JSON in <script id="data" type="application/json"> and draw every panel from it with plain JavaScript (no external chart or UI libraries), so the words and numbers on the page are exactly those in the data. Close every script tag. Turn {{id|words}} into <mark> elements with a tooltip (statement, value, tool, record, as of) that jump to the ledger row on double-click (seller_input facts in a dotted underline instead of the highlight), [[x]] into a grey mono chip "[x]", and **x** into bold.

=== PAGE SPEC ===
Title meta.page_title. Max content width 1200px; works from 360px; light and dark mode.
A. MASTHEAD (dark band): slug line in mono caps "Partner profile · [Partner short] · for [Seller short]" with chips for the partner kind ("GSI partner" or "Technology partner"), the region and "Internal only · nothing sent"; "[Partner] for [Seller]" very large; a line "Built [date] · [seller type] · Focus: [focus] · [verdict pill] [total] of 10 fit"; the headline in italic serif; the read; six KPI tiles; beside the title a canvas graphic: two fields of small dots, the partner's accounts and ours, drawn in circles sized by the two set counts, easing together once so the overlap dots (in proportion to the overlap count) gather and glow where the fields meet; still under reduced motion.
B. STORY RAIL: one step per tab ("Is this the partner", "Who it serves", "What it does", "Its bench in our technology" or "Our bench in its technology", "Who it allies with", "Where we overlap", "Who to call", "Plays to run"); clicking opens the tab; scrolls sideways on phones.
C. TAB BAR: sticky, real tabs (role="tablist", one panel visible at a time, arrow keys move between tabs, each deep-linkable by #id). Each panel opens with "Step N", the question, one line of scope and the tab's takeaways; blocks sit in a two-column grid stacking under 900px; "What it means" lines follow; gaps tagged to the tab show in a "Draup data gaps on this tab" callout.
D. TAB CONTENT
1 Overview: the fit scorecard (a ring showing the total out of 10 with the verdict pill and a Competing ties line; beside it one row per factor: name, points, a segmented track filled to the score in the factor colour, and the fourth fit_rules column as the evidence line; a last row for competing ties); the overlap diagram (SVG: two circles with areas in proportion to theirs and ours, placed so the lens area is in proportion to both; counts and labels in each; the overlap count under the lens; tooltips; clicking opens Overlap; a minimum radius keeps a tiny set readable and the caption says so); the partner at a glance (four to six label, value, note cells); what the partner does (three to five lines); the read; Copy partner brief (plain text, internal: title line, focus and built line, the headline, the fit line, the overlap line, up to eight overlap accounts, the leaders with their angle, each play with its target and first step, ending with a line that it is internal and nothing was sent; markers stripped, fill-ins kept as [x]).
2 Clients: the chassis blocks (bars by vertical with the overlap verticals marked, bars by country with the region marked, stats), then the top-clients table (rank, client, vertical, HQ, records or size, marks: a green "[overlap label]" pill and a red "[rival label]" pill).
3 Practices: the chassis blocks (workloads as pairbars all against focus or region, delivery locations or product lines as bars, recent awards or implementers as a table or bars).
4 Skills & hiring: the bench ranking (rank, name with "partner" or "us" tag, a bar, the count; the partner's or seller's row in its colour, the rest muted; tooltips with the kind); then the chassis blocks (now against a year ago as pairbars, competing ties as bars, skills as chips or bars, titles and locations as bars).
5 Alliances: the network (SVG: the partner at the centre, every node on a ring around it, circle area by stories, colour by kind (Us, GSI, Tech, Rival, Other), line width by stories; labels; clicking a node filters the story list to stories naming it, clicking the centre clears; keyboard Enter does the same); the story list (date, tag pill: With us, Partner alliance, Rival tie; source; title; one line; firm chips that also filter).
6 Overlap: stacked bars by vertical (both, theirs only, ours only, absolute widths, the overlap count at the right); a vertical filter; three columns (in both, theirs not ours, ours not theirs), each with its total, note and the account list (name, vertical, HQ, note).
7 Leaders: a group filter; one card per person (name, "New in role" pill, title, location and since, Why, Angle in a tinted box).
8 Plays: one card per play (rank, title, kind pill coloured by kind, target, move, why, the first step in a tinted box, leader chips that open the leader's card).
9 Fact ledger: tiles (facts by status, highlights on the page, Pass or Fail claim check, fill-ins listed); a status filter; the table, each row an anchor the highlights jump to.
ref Method & gaps: partner and seller with id, Draup name and deal name; partner kind and seller type with the decision; region and its countries; focus and its map; rivals checked; exclusions; windows; resolution lines; the fit table (factor, points scored of the maximum, the rule, what this page found); the verdict and ties rules; the rules list; gaps; every call; a sources line ("Draup for Sales connector, [n] calls; no web pages opened; nothing sent").
Charts: inline SVG or canvas only; a legend whenever colours carry meaning; tooltips on every dot, bar and node; aria-labels; tabular numbers. Use class names that cannot collide with the layout's own.

=== DESIGN SYSTEM (use exactly) ===
Fonts: Archivo (display and body), IBM Plex Mono (eyebrows, chips, labels, dates, sources), Newsreader italic (headline), with system fallbacks.
Light tokens: --bg #ecf0f3; --surface #fbfcfd; --surface-2 #e1e7ec; --ink #10171e; --ink-2 #364552; --muted #5b6a77; --rule #cfd8df; --grid #dde4ea; --accent #1f5f9e; --accent-soft #dbe7f2; --part #22766c; --heat #a4560f; --good #2f7d4f; --good-soft #dcefe3; --band #10233a; --band-ink #e8f0f7; --band-muted #9fb3c6; --band-line #2c4663.
Dark tokens (prefers-color-scheme: dark unless data-theme="light", and [data-theme="dark"]): --bg #0d1217; --surface #141b22; --surface-2 #1b242d; --ink #e5ecf2; --ink-2 #b6c3cf; --muted #8d9cab; --rule #29353f; --grid #212b35; --accent #5d9ad6; --accent-soft #17293a; --part #5cc0b2; --heat #e39b4c; --good #6cc08f; --good-soft #16301f; --band #0a1621; --band-ink #e5ecf2; --band-muted #8ea3b6; --band-line #1f3349.
Verdicts: Lead partner --good; Build blue (light #2f6fd6, dark #6fa1f0); Selective orange (light #d9601f, dark #ee8a52); Not yet --muted. Competing ties: High red (light #c23b3b, dark #ec6f6f), Medium orange, Low --good. Play kinds: Co-sell --good; Bring them in blue; Bring us in --accent; Enable violet (light #7b52d6, dark #a98bf0); Defend red. Factor colours: Reach --accent, Depth blue, Bench orange, Alliance --good. The partner's circle, node and bench bar use --band-ink on the band and a slate blue on the page; ours use --accent.
Fact highlight: background linear-gradient(transparent 58%, a soft amber 58%), 1.5px bottom border in amber, cursor help; seller_input facts a dotted --part underline.
Type: title clamp(1.9rem, 4.6vw, 3.4rem), weight 800, font-stretch 72%. Tab questions 1.75rem, weight 750. KPI values 1.9rem, weight 800, tabular numbers. Eyebrows and chips: mono, 0.58 to 0.72rem, uppercase, letter-spacing 0.05 to 0.09em. Body 0.95rem, line-height 1.55, prose max 70 characters wide. Pills: mono caps with a coloured dot, rounded; cards 6 to 8px radius with 1px rules and a 4px left border in the kind colour; tables with mono uppercase headers on --surface-2 and horizontal scroll on small screens; respect prefers-reduced-motion.

=== FINAL CHECK BEFORE YOU PUBLISH ===
- Partner, seller, partner kind, seller type, region and its countries, focus map, windows and read mode are resolved and shown on Method, with the exact Draup names that returned data.
- The bench ranking leaves out staffing firms, job boards, end customers and the vendor itself, and names them.
- The fit recomputes from its four factors, every factor follows its printed rule with the evidence on the page, the verdict follows the bands and the ties step.
- The venn and the Overlap tab use the same three numbers, and both is never larger than either set.
- Every alliance level of 1 or 2 rests on a NEWS story or a KNOWN line on the ledger; every unknown tier is a fill-in.
- Every leader has why and angle and no contact detail; every play has a target, a move, a first step and leaders from the Leaders tab.
- Every {{id| marker resolves; the leftover-digit scan finds nothing outside the exemptions; the claim, rules, language and structure checks pass.
- No em or en dashes, no he, she, him, her, his or hers, no links, no email addresses, nothing invented, and the page says internal only.

```

## Chat version for ChatGPT and Microsoft 365 Copilot

A structured answer in the chat instead of an interactive page. Replace the `[bracketed]` parts in its INPUTS block.

```text
Act as my partner due-diligence analyst. Use Draup for Sales for every fact. No outside knowledge unless I ask, labelled.

INPUTS (edit these)
- Partner: [Website of the services firm, e.g. tailspinpartners.com]
- Vertical: [Draup industry where we'd work together, e.g. Automotive]
- Country: [Customer HQ country in full, e.g. Germany]
- What I sell: [One line, e.g. software-defined vehicle testing platform; skip if saved in setup]

STEPS
1. Find the partner by website and confirm the parent, not a regional unit.
2. Pull its customer summary: active customers, engagements and top 3 customers overall.
3. Pull 12 months of monthly postings. A month that more than doubles and stays there is a "step change" (possibly wider data coverage, not demand).
4. Pull headcount growth over Draup's latest 12-month workforce window (it ends about 3 months ago; say the dates).
5. Search 12 months of deals, partnerships and M&A news where [Partner] is the actor (review 15+ items, keep up to 8), and pull 12 months of acquisitions; say if the acquisitions list looks incomplete.
6. For customers with primary industry [Vertical] and HQ in [Country]: pull [Partner]'s top 10 customers by engagements, and its delivery locations (top 8, with the share delivered in [Country]).
7. People and timing: page through [Partner]'s Sales & Marketing executives (10 a page, up to 3; no vertical filter, as services firms are tagged IT Services) and keep 3 whose titles name [Vertical], a sector, alliances or partnerships; if none, say so and give the closest title. Then pull its most important news item from the last 90 days (client wins, acquisitions, alliances; rankings and awards aren't a why-now).

OUTPUT
- Bottom line: 2 sentences — the verdict and what it means for [What I sell].
- Recommended next step: a person from step 7 (name and title), what to do, and the dated why-now; if none, say so.
- "Scorecard": Signal | Evidence (dated) | Score from −1 to +1. Defaults (editable): Hiring +1 above +10%, −1 below −10%, else 0 (a step change scores 0 with a note); Headcount +1 above +3%, −1 below 0%; New client wins in 12 months +1 for 3 or more, −1 for none; Acquisitions +1 if any adds a capability close to [What I sell]; Segment footprint +1 if 5+ customers in the segment have 10+ engagements, −1 if fewer than 2.
- Verdict: Rising (+2 or more), Steady (−1 to +1), Slowing (−2 or less).
- "Wins and moves": Date | Event | Counterparty | Why it matters for us.
- Gaps: what Draup didn't have — worth asking the partner.
- Detail: footprint in [Vertical], [Country] (Customer | Engagements); delivery hubs with onshore share; 3 "what this means for us" bullets tied to numbers.

RULES
- Engagement data lags announcements: if news shows a big new win where engagements are low, say so.
- Sports, sponsorship and stadium "partnerships" are not client wins.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Date every fact. If Draup has no data, write "Not in Draup"; never fill gaps from memory. If a name returns nothing, retry once with Draup's spelling and say which worked.
- Engagements are "active engagements (Draup-derived)", not contracts; never quote outsourced headcount.
- Postings are openings, not hires; skip the partial first and last months and compare the last 5 full months with the 5 before.
- News: the company must be the actor; drop stock chatter, politics, charity, awards, passing mentions, look-alikes, sister companies and re-dated stories; keep anything bearing on What I sell. Conflicting sources: say so; single-source figures are unverified.
- People: full profile titles that fit the function; flag subsidiary or branch staff and mark C-level profiles that don't fit the parent (tenure, past employers) "verify", out of copy. No economic buyer? Check the next page of 10 for Chief, EVP, CIO or "Head of". Data lags about 3 months; professional information only. Never show or use the demographic fields (gender, ethnicity, age), emails, phones or social links some profiles carry. End any list of people with one line: profiles found in the function, pages read, and how many were dropped and why.
- Phone-first: bottom line and next step first; up front at most 2 tables (5 columns, 10 rows), the rest under "Detail"; about 450 words including tables, then offer more.
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Bottom line and next step (named partner leader, dated why-now) first. Is [Partner] rising, steady or slowing? Score its hiring trend, headcount growth, client wins and acquisitions in 12 months, and its footprint in its main vertical (region: [Country]).
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer (page or chat version).

```text
Run the same check on [second partner] and put the two scorecards side by side.
```

```text
Which of [Partner]'s [Vertical] customers in [Country] run our technology or a rival's?
```

```text
Draft three questions for our partner review that test the weakest signal.
```

## Tips for better results

- Ask the partner about anything scored 0 with a note; a step change in postings or a fresh big win is a good conversation opener.
- Momentum in your segment matters more than company-wide growth. A firm can be growing overall and flat in your industry.

## Related prompts

- [Co-sell target list](../../prompts/13-partners-and-alliances/cosell-targets.md): The top accounts where the partner is active and your offering fits, with the entry point for each.
- [Joint account plan](../../prompts/13-partners-and-alliances/joint-plan.md): Joint plays, sponsors on both sides, the executives to reach, milestones and owners.
- [Compare candidate partners head to head](../../prompts/13-partners-and-alliances/compare-candidates.md): A weighted scorecard comparing 2–3 candidate partners in one industry and country on workload depth, technology experience, customer breadth, onshore delivery and momentum, with a pick, each candidate's main risk and who to call at the pick.
- [Profile a services firm, rival or partner](../../prompts/10-outsourcing-and-services/competitor-profile.md): A services firm's size, top customers, workloads and delivery hubs in your segment, ending in how to out-position it (rival) or where to team with it (partner), and a named person to act on.
- [Are they hiring more than usual?](../../prompts/04-signals-and-timing/hiring-spike.md): A plain-English verdict on whether job postings in the function you sell into are running above or below normal, which workloads drive it, whether it's seasonal, and who to call.
- [Openings from their recent acquisitions](../../prompts/01-account-research/acquisitions.md): The top 3 integration openings from the account's acquisitions in the last 3 years, who likely owns each, and an optional read of its strategic investments.

<details>
<summary>Under the hood: Draup tools this prompt typically uses</summary>

`accounts_partnerships_investments_v3`, `get_account_details_v3`, `get_account_financials_v3`, `get_account_id`, `get_account_key_solution_offerings_v3`, `get_account_signals_v3`, `get_deals_customer_v3`, `get_deals_landing_data`, `get_deals_service_provider_location_v3`, `get_deals_service_provider_v3`, `get_deals_workloads_v3`, `get_product_competitors`, `get_universe_companies_count_v3`, `get_universe_companies_v3`, `recruitment_get_executives`, `talent_demand_top_companies_v3`, `talent_demand_visualize_core_skills_v3`, `talent_demand_visualize_digital_products_v3`, `talent_demand_visualize_job_title_v3`, `talent_demand_visualize_location_v3`, `talent_demand_visualize_workloads_v3`

Status: **tested live**. Prompt id: `partners-partner-profile`.

</details>

---

[Back to Partners and alliances](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-team-and-stage) · [Playbooks](../../playbooks/README.md) · [Glossary](../../guides/glossary.md)
