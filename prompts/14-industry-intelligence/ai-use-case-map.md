[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-team-and-stage) · [Playbooks](../../playbooks/README.md) · [Glossary](../../guides/glossary.md)

# AI and emerging use-case map

> **Use cases ranked by hiring and investment momentum, timed as now, next or later, with the leading accounts and the skills behind each.**

| Use it when | Team and stage | Format | Seller type | Time | Draup data |
|---|---|---|---|---|---|
| Which AI and emerging use cases is this industry investing in, and who leads? Shows which AI bets an industry is actually funding, so your message rides real momentum. | Marketing › Market research | Interactive page (Claude only) | Everyone | 45–70 Draup calls | Business priorities, Hiring, talent & locations, Company universe search |

**Solution area:** Generative AI

**What it produces:** an interactive use-case map for your company in one industry and one region, for one technology theme (AI by default; intelligent automation, cloud, data, cybersecurity or your own words also work). It answers one question: "Which AI and emerging use cases is this industry investing in, and who leads?" The masthead shows the seller, the theme, the vertical and the region, a two-sentence thesis, six headline numbers and a now / next / later graphic. Tabs then walk through a map on a page (the use-case groups on a now, next, later board, the three groups to lead with, your position, a Do not list and a Copy map button), use cases ranked, who leads, now / next / later timing, the skills and products behind the theme, where you fit, plays for marketing and sales, and a fact ledger. A Method & gaps tab sits at the end and says how the theme was read, which accounts and job words were used, and every Draup call. Every number traces to a Draup record and is highlighted on the page. Nothing is sent to anyone.

**Where it sits:** Marketing, Market research, after the [**Market opportunity scan**](../../prompts/14-industry-intelligence/market-scan.md). The scan sizes a whole market; this map takes one theme inside one vertical and region and asks which concrete use cases the leading companies are putting money and people behind. It is what a marketer runs before a campaign, a point of view, an event theme or a solution offer. Its named accounts hand over to the [**Account dossier**](../../prompts/01-account-research/account-dossier.md) and the [**Outreach email sequence**](../../prompts/05-outreach-and-messaging/outreach-email-sequence.md).

**Built for your kind of seller:** Claude works out whether you sell services (for example an IT services firm) or products (for example an automation or data platform vendor), and reads your fit to match.
- **Services sellers:** fit comes from the priorities where Draup names you as a service provider and from your outsourcing deal records with the leading accounts. Rivals are the providers Draup names most often on the theme's priorities.
- **Product sellers:** fit comes from the priorities where Draup links your products, and from which leading accounts run you. Rivals are the competing products, with job postings that name you and them.

**What you need:** Claude (Opus or Sonnet) with artifacts turned on, and the Draup for Sales connector added and signed in. Web search is not needed: the map uses Draup data only.

**How to use it:**
1. Copy the prompt below into a new Claude chat.
2. Fill in the INPUTS block. SELLER, VERTICAL and REGION are required. THEME defaults to AI. Leave any other line blank and Claude works it out from Draup; leave RUN DATE blank and Claude uses today's date.
3. Send it. A run makes about 45 to 70 Draup calls. Draup's account priorities are long records (a call for 8 of them returns about 25 to 35KB), so a run reads up to 8 theme-named priorities at each of 12 leading accounts. Use ACCOUNTS 8 if your Claude plan has a small context window, and raise it to 20 only if it has a large one. Claude builds the page as an artifact you can share or download.
4. Optional, and it makes the plays sharper: a FOCUS (the offer you want to sell into these use cases, for example "AI engineering services" or "agentic automation platform").
5. Before you use it: read the map, check the Method & gaps tab, and treat the groups, timing, fit and plays as Claude's reading of the data, marked as such. A stated use case is intent in a company's earnings call or news, not spend or a live deployment.

**Works in:** Claude only for the full prompt: it builds an interactive page as a Claude artifact, so turn artifacts on. A ChatGPT and Copilot version is not available yet. The quick version works in any AI.

## 1. Fill in

Edit these lines in the prompt's INPUTS block. Lines marked (optional) can be left blank; Claude works them out from Draup.

| Input | What to enter |
|---|---|
| `SELLER (your company)` | Your company name or website |
| `VERTICAL (one)` | Industry in your own words, e.g. "Banking" or "Insurance" |
| `REGION` | A country, a list of countries, or a named region such as Europe, North America, DACH, Nordics, UK and Ireland, APAC, Middle East |
| `THEME (optional)` | AI (default), intelligent automation, cloud, data, cybersecurity, IoT and edge, or your own words |
| `FOCUS (optional)` | The offer you want to sell into these use cases. Blank = the seller's main offering as Draup shows it. |
| `SELLER TYPE (optional)` | Services / Product. Blank = decided from Draup. |
| `ACCOUNTS (optional)` | How many leading accounts to read, 8 to 20. Blank = 12. |
| `RUN DATE (optional)` | Today's date. Blank = today's date. |

## 2. Copy the prompt (Claude)

Copy it with the button in the box's top-right corner, fill in the INPUTS block, and paste into a new Claude chat with artifacts on and Draup for Sales connected.

```text
You are a market strategist building an AI and emerging use-case map for the SELLER: which use cases of one THEME the leading companies in one VERTICAL and REGION are investing in, when each is likely to buy, who leads, and where the seller fits. Build it from Draup data (through the Draup for Sales MCP connector) and the inputs below only: no web search, no outside knowledge about the seller, the market or rivals. Work through every phase, collect the results into ONE JSON data block, check it, then render ONE self-contained HTML page (an artifact where your environment supports one) that follows the page spec and design system exactly. Nothing is sent to anyone.

=== INPUTS ===
SELLER (your company): [Your company name or website]
VERTICAL (one): [Industry in your own words, e.g. "Banking" or "Insurance"]
REGION: [A country, a list of countries, or a named region such as Europe, North America, DACH, Nordics, UK and Ireland, APAC, Middle East]
THEME (optional): [AI (default), intelligent automation, cloud, data, cybersecurity, IoT and edge, or your own words]
FOCUS (optional): [The offer you want to sell into these use cases. Blank = the seller's main offering as Draup shows it.]
SELLER TYPE (optional): [Services / Product. Blank = decided from Draup.]
ACCOUNTS (optional): [How many leading accounts to read, 8 to 20. Blank = 12.]
RUN DATE (optional): [today's date]

RUN DATE AND TOOL NAMES: if RUN DATE is blank or still shows the placeholder, use today's date. This prompt names Draup for Sales connector tools as they are listed at the time of writing. Connector versions can name a tool a little differently (with or without a _v3 ending, or with the words in another order, e.g. deals_get_landing_data and get_deals_landing_data). If a named tool is not in your connector, use the tool whose name and description return the same data, and add one line to the page's method notes (or its gaps list, if the page has no method notes) saying which tool you used instead. If no tool returns that data, say so on the page and carry on. Some Draup tools always read up to today whatever dates you pass (hiring timelines, tech stack trends): if RUN DATE is in the past, say so on the page.

=== DEFINITIONS (use these everywhere) ===
- Fact: one statement that equals what a Draup record says, with its tool, record and as-of date. Every fact sits on a ledger row. Status: draup (Draup says it) or inferred_link (your reading, or a number you computed from Draup facts, e.g. a count of accounts, a ratio, a growth rate between two windows; always worded as a reading; provider and product links on priorities are inferred_link too, because Draup infers them from deal and workload data). Ledger ids: f1, f2, ...
- Fact marker: in any prose field of the data block, write {{f3|the words that state fact f3}} to highlight words backed by ledger row f3, [[fill_in_token]] (lowercase, spaces allowed) for something the seller must supply, and **bold** for emphasis. Every marker id must exist on the ledger.
- Theme: map THEME to (a) Draup technology areas for the priority filter, (b) posting keywords, (c) name words that count in a priority name and (d) two search words for get_account_priorities_v3 (search_key matches part of a name, case-insensitive). Use these lists; for any other theme, build all four the same way and say so.
  AI: areas Artificial Intelligence, Generative AI, Machine Learning, Natural Language Processing, Deep Learning, Computer Vision; keywords "artificial intelligence", "machine learning", "generative ai", "genai", "large language model", "llm", "ai agent", "agentic", "deep learning", "nlp", "computer vision", "ai engineer", "prompt engineering"; name words AI, GenAI, generative, agentic, agent, machine learning, LLM, intelligent, predictive, copilot, chatbot; search words "AI", then "generative".
  Intelligent automation: areas Robotic Process Automation, Artificial Intelligence, Generative AI, Optical Character Recognition, Natural Language Processing; keywords "rpa", "robotic process automation", "intelligent automation", "process automation", "workflow automation", "intelligent document processing", "agentic", "ai agent", "uipath", "automation anywhere", "blue prism", "power automate"; name words automate, automation, automated, AI, agentic, intelligent, straight-through, digital workflow; search words "automat", then "AI".
  Data and analytics: areas Big Data, Analytics, Business Intelligence, Data Management, Machine Learning; keywords "data engineer", "data engineering", "data platform", "data lake", "data warehouse", "lakehouse", "analytics", "business intelligence", "data governance", "data science", "databricks", "snowflake", "power bi", "tableau"; name words data, analytics, analytical, insight, insights, business intelligence, BI, reporting, dashboard, data-driven, machine learning, predictive; search words "data", then "analytic". AI words count only when THEME names AI too ("data and AI"); otherwise a priority named only for AI is not stated for this theme.
  Cloud: areas Cloud, Cloud Computing, Container Technology, Edge Computing; keywords "cloud engineer", "cloud architect", "aws", "azure", "google cloud", "kubernetes", "cloud migration", "devops", "terraform", "multi-cloud"; name words cloud, hybrid cloud, multi-cloud, SaaS, migration, migrate, modernization, modernisation, platform; search words "cloud", then "moderni".
  Cybersecurity: areas Cybersecurity; keywords "cybersecurity", "information security", "security engineer", "soc analyst", "zero trust", "identity and access", "iam", "siem", "threat", "vulnerability"; name words cyber, cybersecurity, security, secure, zero trust, identity, threat, resilience; search words "secur", then "cyber".
  IoT and edge: areas Internet of Things, Edge Computing, Embedded Systems; keywords "iot", "internet of things", "edge computing", "embedded", "connected devices", "telematics", "digital twin", "scada"; name words IoT, connected, edge, sensor, smart, digital twin, telematics; search words "IoT", then "connected".
  Write all four lists into meta.theme and the Method tab.
- Stated: an account states a use-case group when one of its Draup priorities has a theme name word AND one of the group's job words in its priority_name. Match whole words, case-insensitive, singular or plural (service matches Services; risk matches Risks). The description alone does not count. The same account with the same or near-same name ("Cut IT Costs", "Reduce IT Costs") counts once, keeping the newest source. A stated priority that matches no group goes on a "Stated, not grouped" list (Use cases ranked tab) and still counts toward the accounts that state the theme. This is evidence of stated intent from an earnings call (Transcript) or news (Signal), with its quarter or month: never call it spend, adoption, a contract or a live deployment. A priority can count in more than one group.
- Group: 8 to 12 use-case groups, each a job the theme does in this vertical, with 3 to 12 job words fixed BEFORE you count (no tuning after). Never use generic words that fit every priority as job words: support, IT, products, growth, digital, transformation, business, strategy, solutions. Start from these families and keep those that fit, adding the vertical's own jobs: engineering and platforms (engineer, developer, software, code, SDLC, platform, modernization, cloud, data platform, infrastructure, AI adoption, enterprise AI); customer service (service, contact center, call center, assistant, chatbot, conversational, self-service, complaint); operations and finance (operations, operational, back-office, accounting, close, reconciliation, straight-through); risk, compliance and governance (risk, compliance, regulatory, governance, model risk, cyber, resilience); fraud and security (fraud, financial crime, AML, KYC, identity, scam); marketing, sales and personalisation (marketing, personalization, personalisation, cross-sell, customer experience, engagement, acquisition, next best); workforce and HR (workforce, talent, skills, employee, reskill, upskill, HR; reskilling counts here only, never in another group); documents and knowledge (document, contract, legal, paperwork, knowledge); and per vertical, e.g. banking: credit, lending, underwriting, mortgage; payments, cards, commerce; wealth, advisor, trading, portfolio. Insurance: underwriting, pricing; claims, first notice; distribution, broker, agent, policy. Healthcare: clinical, patient, care, diagnosis; revenue cycle, billing. Manufacturing: quality, maintenance, production, supply chain, factory. Retail: merchandising, store, inventory, demand. Telecom: network, RAN, 5G, fibre, fiber; field, site, energy; BSS, OSS, billing; B2B, enterprise, monetisation, monetization. Energy and utilities: grid, asset, outage, meter, generation, trading. Each group gets key (short slug), name (plain words), short (22 characters or fewer, for the matrix header) and line (one sentence on the job it does).
- Set aside before grouping, and show on the Use cases ranked tab: priorities about financing, building, selling or powering AI infrastructure as a line of business (data centres, GPUs, energy and power for AI, AI infrastructure funds; banks financing the AI boom and telcos selling AI infrastructure are not buying AI use cases; when Draup names the seller on such a priority, show that on the set-aside row). Networks built to carry AI traffic stay in the network group; priorities about sourcing, procuring or choosing vendors and partners (a buying signal: list them on Who leads, never as a use case); job cuts, reorganisation and restructuring (never a group, never a hook; reskilling and upskilling are not restructuring and stay in workforce).
- Region: a list of countries, because Draup's location filters take countries. Write them as Draup does: "United States of America" (never "United States"), "United Kingdom", "Czechia", "United Arab Emirates". Named regions, unless the seller lists countries: North America = United States of America, Canada; Europe = Germany, France, United Kingdom, Italy, Spain, Netherlands, Sweden, Switzerland, Belgium, Poland; DACH = Germany, Austria, Switzerland; Nordics = Sweden, Denmark, Norway, Finland; UK and Ireland = United Kingdom, Ireland; APAC = Japan, Australia, Singapore, India, South Korea, China; Middle East = United Arab Emirates, Saudi Arabia, Qatar, Israel. At most fifteen countries. Talent tools take the same country names; for the US use "united states of america" in talent locations.
- Vertical: one Draup primary vertical name (e.g. "Banking & Financial Services", "Insurance", "Hospitals & Healthcare Services", "Automotive", "Industrial", "Energy & Utilities", "Retail", "Telecommunications"). Plain words such as "Healthcare" or "BFSI" return 0. Show the seller's words beside the Draup name on the Method tab.
- Windows: whole calendar months. LAST12 = the 1st of the month 12 months before RUN DATE's month to the last day of the month before RUN DATE (RUN DATE 2026-12-04 gives 12-01-2025 to 11-30-2026); PRIOR12 = the 12 months before that; LAST24 = PRIOR12 start to LAST12 end; LAST6 = the last 6 months of LAST12; PRIOR6 = the 6 months before LAST6. SIGNALS = date_captured from RUN DATE minus one year plus one day to RUN DATE. Write them as MM-DD-YYYY. Recent = a source in the two most recent quarters before RUN DATE (from RUN DATE 2026-12-04: 2026-Q3, 2026-Q4, or a month from July 2026). A Transcript priority's source is its quarter, a Signal priority's its month; a fiscal quarter later than RUN DATE's calendar quarter (e.g. 2027-Q2) counts as recent and is shown as Draup gives it. Test every threshold on the unrounded number. Draup growth percentages are used as given. No forecasts.
- Theme accounts: the accounts read with at least one stated theme priority (grouped or not). Timing is measured against them, because with 8 to 20 accounts read a share of all accounts hides the leaders.
- Timing (ours, printed on the page): Now = stated by at least 40% of theme accounts and by at least 3 accounts, and the group's postings change -5% or better over 12 months (or "small base"); Next = the same share but postings fell more than 5%, or stated by 3 or more accounts with at least 2 recent, or stated by 2 or more accounts while the group's postings rose 25% or more; Later = anything thinner. timing_why says which test applied, with the numbers (e.g. "Stated by 5 of 9 theme accounts (56%), postings +12%"). share in the data block is n_accounts divided by theme accounts.
- Fit (ours): services, Direct = Draup names the seller in top_service_providers on stated priorities in the group at 2 or more accounts (or at the only account, when one account states it); Adjacent = named at one account of several, or not named but the seller has deal records with an account that states the group; Gap = neither. Product, Direct = one of the seller's products is in top_tech_stack on a stated priority in the group; Adjacent = no such link, but at least one account stating the group runs the seller (an install, not a link to the use case); Gap = neither. fit_why gives the accounts and counts.
- Counts: accounts, priorities, deal records, installs and job postings are counts, never contract value, market share or spend. Postings per group are keyword proxies: say so.
- Sensitive signal: layoffs, job cuts, restructuring, breaches, lawsuits, penalties, liability, executive exits. Never a hook or a play trigger; where one shapes a play, it sits under avoid.
- Play: one group times one offer. Format: point of view, event, offer or campaign. Confidence (ours, rule printed): High = a now or next group, Direct fit, and an entry account where Draup names the seller (services) or links the seller's product (product) on that account's own stated priority in the group; Medium = two of the three; Low = one. An entry account that only has deal records with the seller, or only runs the seller, does not meet the third test.

=== THE STORY AND THE TABS ===
| # | Tab (#id) | Question | Main visual |
| 1 | Map on a page (#map) | Which [theme] use cases are [vertical] companies in [region] investing in? | Now / next / later board, three groups to lead with, position, Do not, Copy map |
| 2 | Use cases ranked (#ranked) | Which use cases lead? | Ranking table and bubble chart (drawn from groups), set-aside table |
| 3 | Who leads (#leaders) | Which firms lead each use case? | Account by group matrix, top hiring bars, most groups bars, sourcing table, leaders per group |
| 4 | Now, next, later (#timing) | When is each use case likely to buy? | The rule, per-group evidence, monthly postings |
| 5 | Skills & products (#skills) | What does it take? | Skills and products in postings (pairbars), job titles, products linked to priorities, growing stack |
| 6 | Where we fit (#fit) | Where does the seller fit? | Footing stats, fit by group table, rival bars, seller-linked priorities |
| 7 | Plays (#plays) | What should the seller run, ranked? | One card per play |
| 8 | Fact ledger (#ledger) | Can I trust it? | Claim check and every fact |
| ref | Method & gaps (#method) | How was it built? | Inputs, theme mapping, accounts, job words, rules, gaps, calls |
Never drop a tab. A tab with thin data keeps its place and says what Draup did not return.

=== PHASE 0: RESOLVE ===
1. get_account_id {"type":"universe","search_key":"<seller>"}; keep the id and the exact name (confirm with get_account_details_v3 {"id":<id>} when the name differs beyond a legal suffix).
2. Seller type: get_deals_service_provider_v3 {"response_data":{"service_providers":{"OR":["<seller exact name>"]}},"pagination":{"limit":5,"offset":0}} (a contains match: use only the row whose name equals the seller's; an empty object means 0) and get_account_key_solution_offerings_v3 {"id":<seller id>} (products with accounts_using; skip "(Generic Product)" rows and names that plainly belong to someone else). Services = 1,000 or more deal records, or deal records at least five times the top product's accounts; Product = the top product on 1,000 or more accounts and fewer than 1,000 deal records; otherwise the larger side, said so. A SELLER TYPE input overrides (seller_type_given true); record both numbers in meta.seller_type_reason with markers.
3. Vertical and region: turn REGION into countries, then get_universe_companies_count_v3 {"view_name":"About Company","pagination":{"limit":10,"offset":0},"response_data":{"primary_verticals":{"or":["<V>"]},"hq_locations":{"or":[<all countries>]}}} gives the market count and tests the vertical name. When it returns 0, run build_company_filters_v3 {"current_input":"<the seller's words for the vertical>"} once and test the Draup name it suggests, then check countries one by one and fix spellings.
4. Theme and windows: write the theme's technology areas, posting keywords and name words, and the windows (DEFINITIONS), into meta.resolution before any other call.
5. Groups: write the 8 to 12 groups with their job words into meta.grouping (one paragraph) and the Method tab before reading any priority.

=== PHASE 1: THE LEADING ACCOUNTS AND THEIR STATED PRIORITIES ===
1. get_universe_companies_v3 {"view_name":"About Company","pagination":{"limit":<ACCOUNTS + 5>,"offset":0,"sortBy":"it_spend","sortType":"DESC nulls last"},"response_data":{"primary_verticals":{"or":["<V>"]},"hq_locations":{"or":[<countries>]}}}. Keep account_id, account_name, hq_country, total_workforce, revenue, it_spend. Leave out rows that cannot be right and say so in a gap: IT spend above $0.15m per employee, IT spend above half of revenue, or a description plainly outside the vertical. Flag (do not drop) firms whose IT spend rank rests on gross trading or pass-through revenue. When a parent and its own subsidiary both appear, read the one headquartered in the region (the parent when both are) and say so. Leave out suppliers to the vertical whose description says they sell to it (e.g. a network equipment maker listed under Telecommunications). Read the first ACCOUNTS that remain, in IT spend order.
2. For each account: get_account_priorities_v3 {"id":<id>,"search_key":"<the theme's first search word>","pagination":{"limit":8,"offset":0},"response_data":{"technology_areas":{"or":[<theme technology areas>]}}}. When fewer than 4 of the priorities returned have a theme name word as a whole word, make one more call with the theme's second search word and limit 6. Never use a two-letter search word other than the theme's own first word: search_key "AI" also matches maintain, retail and sustain, and as a second word it mostly returns that noise. Keep only priorities with a theme name word as a whole word. Each call returns about 25 to 35KB: right after each call, write one compact line per kept priority (account, priority_name, source quarter or month, business_function, the first three top_tech_stack names, the first three top_service_providers names, the first two applicable_usecases) and work from those lines; never copy descriptions forward. An account with no theme-named priority is a finding: record it, and it is not a theme account.
3. Count, with a script when you can: for each group, the accounts stating it (with each account's newest source and number of stated priorities), stated priorities, recent accounts, newest and oldest source, the products and providers named most often on its stated priorities, and up to four example priorities (exact names). Also count accounts with at least one theme-named priority, and the set-aside priorities by reason.
4. Draup's applicable_usecases on those priorities are broad: list the use cases named under each group's priorities as context only, never count them. A use case is off-industry when its name names another industry's work (e.g. "Patient Intake" on a telecom priority, "Claims" on a bank priority); list those as loose mappings (usecase, times seen, an account and priority).

=== PHASE 2: HIRING MOMENTUM PER GROUP ===
1. Theme total: talent_demand_visualize_job_post_ym_v3 {"response_data":{"primary_verticals":{"or":["<V>"]},"locations":{"or":[<countries>]},"keywords":{"or":[<theme posting keywords>]}},"filters":{"job_post_date":{"min":"<LAST24 start>","max":"<LAST12 end>"}}}. Keys come as "MM-YYYY" in count order: re-sort by month, write "YYYY-MM", and sum LAST12, PRIOR12, LAST6, PRIOR6. Once more with no keywords for LAST12 only: all postings, so the theme's share can be shown.
2. Per group: the same call with "keywords":{"and":["<one defining job word>"],"or":[<theme posting keywords>]} (postings must contain the and-word and at least one or-word). If one group's LAST12 is more than half the theme total, narrow it once with a more specific and-word and say so; keep the narrower word only if it still has 100 or more postings in both windows, otherwise keep the first word. Below 100 postings in either window, write "small base" in chg12 and chg6 instead of a growth rate (the renderer then draws the group at 0 on the bubble chart and timing uses the account tests only). Months with no postings are left out of the result: fill them with 0. Record the and-word on each group.

=== PHASE 3: SIGNALS (examples, not counts) ===
For up to six groups (the next groups first, then the largest now groups): get_signal_news_v3 {"filters":{"date_captured":{"min":"<SIGNALS start>","max":"<RUN DATE>"}},"response_data":{"rephrased_query":{"or":["<three to six plain words, e.g. AI claims automation insurers>"]},"verticals":{"or":["<V>"]},"accounts":{"or":[<the account names read, exactly as the universe returned them>]}},"is_alerts":true}. Long queries time out: keep them short, retry once shorter, then record the gap. File each row under the group its title describes, which may not be the group you searched for. Keep only rows that name a leading account read, drop sensitive titles (job cuts, liability, penalties, hacks, warnings, lawsuits), at most five per group: {date, title, accounts}. Results are relevance-ranked and capped at 20, and their locations are not limited to the region: say so.

=== PHASE 4: SKILLS AND PRODUCTS ===
With the Phase 2 theme filters (vertical, countries, theme keywords in "or"): talent_demand_visualize_core_skills_v3 and talent_demand_visualize_digital_products_v3, limit 30, once for LAST12 and once for PRIOR12 (an item in one window's top 30 only is "new in top 30" or "left the top 30", never drawn as a pair with a zero); leave out "(Generic Product)" rows and merge duplicate product names; talent_demand_visualize_job_title_v3 limit 15 for LAST12; talent_demand_top_companies_v3 limit 15 for LAST12 (keep every row; mark which are leading accounts; staffing firms may appear: say so). Then ecosystem_get_vertical_techstack_growing {"analysis_entity":"<V>"} (global): keep the theme's, data and automation products only, and say how many were left out. Its counts carry no unit in the result: label them "Draup growth count" and do not call them companies or installs.

=== PHASE 5: THE SELLER'S FIT ===
Services:
1. From Phase 1: every stated priority where the seller is in top_service_providers {account, priority, groups}.
2. get_deals_customer_v3 {"response_data":{"service_providers":{"OR":["<seller exact name>"]},"primary_verticals":{"OR":["<V>"]},"hq_locations":{"OR":[<countries>]}},"pagination":{"limit":100,"offset":0}}: the seller's customers {key, count}; mark which are accounts read.
3. get_deals_workloads_v3 with the same filters, limit 15: the seller's workloads there.
4. get_deals_service_provider_v3 with the vertical and countries, limit 25: the leading providers and the seller's rank ("below 25th (row 25 holds N)" when absent; its count is in the Phase 0 call scoped to the vertical and countries if you add them, one call).
5. Rivals (meta.firms r1 to r3): the three providers other than the seller named most often in top_service_providers on stated priorities, with the number of priorities and accounts. Leave out staffing, recruitment and audit-only names, and an account's own units (a telco's IT arm named on its parent's priorities), and say so.
Product:
1. get_tech_stack_product_data {"id":<the id of the seller's top product from get_account_key_solution_offerings_v3>} gives its developer name (created_by) and category. From Phase 1: every stated priority where one of the seller's products is in top_tech_stack {account, priority, product, groups}. Rivals: the three products in the same category named most often in top_tech_stack on stated priorities (check a candidate's category with get_tech_stack_product_data when its id is known); when fewer than three qualify, use the ones that do and say so.
2. Which accounts read run the seller: get_universe_companies_v3 (Phase 1 step 1 shape) with "tech_stack_developer_companies":{"or":["<seller developer, as get_tech_stack_product_data shows it>"]}, limit 30; and the count in the region with get_universe_companies_count_v3 and the same filter.
3. Postings naming the seller and each rival in the vertical and region: talent_demand_visualize_job_post_ym_v3 with "keywords":{"or":["<full product or brand name>"]} over LAST24, one call each; below 100 in either window, "small base".
Both: meta.position {line (one or two sentences with markers: services, at how many accounts Draup names the seller on a stated priority, its deal records with the accounts read, and how often the rivals are named; product, which groups link the seller's products, which leading accounts run it and which do not), rule (one sentence: what the position is read from, and that links are Draup inferences, not contracts)}.

=== PHASE 6: THE MAP, THE PLAYS AND THE READS ===
1. Per group: timing and timing_why (DEFINITIONS), fit and fit_why, fact (the ledger row for its account count), postings.fact (the ledger row for its postings). Rank groups by accounts stating it, then stated priorities, then postings change.
2. map: scope (one line), thesis (two sentences with markers: what the industry is putting the theme into now and where it is heading next; where the seller fits), lead (three {group key, why with markers}: the groups to lead with, best timing and fit first), avoid (three or four lines: always "do not present a stated use case as spend or a contract" and "do not use job-cut or restructuring stories as hooks"; plus any trap the data shows, such as a widely mapped but rarely stated group).
3. plays.items: three to five {rank, group (key), title (under 60 characters), format, timing, conf, fit (copied from the group), message (one or two sentences), proof (two or three lines with markers, plus [[fill-ins]] for what only the seller can show, e.g. [[reference customer]]), accounts (two to four {name, why}: why quotes the account's stated priority name exactly in double quotes, and says whether the seller works there)}. Never name people. plays.rule: the confidence rule. plays.avoid: two or three lines.
4. Tab blocks (block types under DATA BLOCK): ranked: a table "Stated, not grouped" (account, priority, source) when any, and a table of priorities set aside (account, priority, reason); leaders: bars of top hiring companies, bars of accounts by groups stated, a table of sourcing priorities (account, priority, source) when any, a leaders block of the leading accounts per group; timing: a series block of the theme's monthly postings (LAST12 months); skills: pairbars of skills, pairbars of products in postings, bars of job titles, bars of products linked to stated priorities, bars of the growing stack; fit: a stats block of the seller's footing (four tiles), a table "Fit by group" (group, fit, stated priorities naming the seller, seller clients or runners stating it, timing), bars of rivals named on stated priorities (firm keys, seller row me), and a table of the stated priorities that name the seller. Each tab: question, scope, read (two or three lines with markers, our reading), used_text (the tools it rests on).
5. leaders.matrix: accounts (names in IT spend order), cells {account: {group key: {"n": stated priorities, "s": newest source, "r": true when recent}}}, recent_label ("July 2026 or later" style), seller_clients (services: accounts read with seller deal records; product: accounts read that run the seller), seller_label (one line saying what the dot marks).
6. meta.kpis (six [label, value, note]; note the order differs from stats items, which are [value, label, note]): leading accounts read; theme accounts (accounts stating the theme); use-case groups (note "N now, N next, N later"); theme postings LAST12 (note the change); theme share of all postings; the seller's footing (accounts where Draup links the seller to a stated priority). takeaways: one or two lines per tab (map, ranked, leaders, timing, skills, fit, plays), with markers.

=== PHASE 7: LEDGER AND CHECK ===
Write every fact the page uses as a ledger row: id, statement, value, tool, record (the filter, e.g. "Insurance, 15 countries, search_key AI, limit 10"), asof (RUN DATE for live counts), status, note (e.g. "Our count of accounts", "Keyword proxy", "Global"). If you can run code, compute counts, ratios, growth and the checks from the raw outputs with a script, not by hand.
Claim check: every {{id| marker resolves to a ledger row; every sentence in thesis, position.line, reads, lead why, play proof and takeaways that holds a digit or a percentage has it inside a marker (strip markers and look for leftover digits). Digits inside a name are exempt (5G, B2B, S/4HANA, a fiscal quarter such as 2026-Q3), and so is window wording ("12 months", "last 6 months"). timing_why and fit_why restate the group's own counts and need no markers. Advice is exempt: avoid lines, play messages and play titles carry no unmarked digits. Quote check: every quoted priority in plays accounts' why matches a priority_name you read, character for character. Fix before rendering.

=== DATA RULES AND GAPS ===
- Every number equals what Draup returned, with its unit and period. Universe revenue and IT spend are USD millions.
- If a tool errors or returns nothing, try once with a different filter or spelling, then record the gap. Never fill a gap with a guess: null or [] plus a line in meta.gaps {tab, text} tagged with the tab it affects (map, ranked, leaders, timing, skills, fit, plays, ledger, method). Always include gaps for: the number of priorities read per account (search_key and limit), applicable_usecases being broad, postings being keyword proxies, signals being relevance-ranked and global, vertical trends and growing stacks being global, provider and product links being Draup inferences, installs not being licences (product), and IT spend being a Draup model.
- Markers render in prose fields: thesis, position.line, read, why, proof, sub, note, takeaways, timing_why, fit_why, table cells and stat notes. Never put a marker in titles, labels, KPI tiles, group names, resolution lines, gaps or calls.
- No people. Never use he, she, him, her or his. No em or en dashes. No flattery or marketing adjectives. Plain, specific, numbers first.
- Call budget: about 45 to 70. Near the budget, skip in this order: signals beyond three groups, job titles, the growing stack, rival postings beyond two, then second search-word calls for accounts that already have 3 or more theme priorities. Name what you skipped in a method gap.
- Record every Draup call in meta.calls as {n, tool, params (short), result (short)}.

=== DATA BLOCK ===
One JSON object.
{
 "meta": {"sample": null, "seller", "seller_id", "seller_type": "services|product", "seller_type_given": bool, "seller_type_reason", "verticals": [{"name" (Draup name), "short" (lower case words, e.g. "insurance"), "given"}], "region" (as given), "region_short" (as it reads in a sentence, e.g. "the US", "Europe"), "countries": [], "theme": {"name", "short" (e.g. "AI", "Intelligent automation"), "tech_areas": [], "keywords": []}, "built": "RUN DATE", "windows": {"last12","prior12","last6","prior6","signals"} (each "Dec 2025 to Nov 2026" style), "thesis" (= map.thesis), "position": {"line","rule"}, "kpis": [["label","value","note"]], "firms": [{"key":"s|r1|r2|r3","name","short","id"}], "accounts_read": n, "theme_accounts": n (accounts read with at least one stated theme priority; the page counts shares against it), "accounts_line" (one line: which accounts were read), "reach_line" (one line under the title: accounts read, priority source span, postings windows), "grouping" (one paragraph: how priorities were read, set aside and grouped, with the job words file in words), "fit_rule" (one line), "resolution": [lines], "calls": [{"n","tool","params","result"}], "gaps": [{"tab","text"}]},
 "groups": [{"key","name","short","line","n_accounts","share" (0 to 1 of theme accounts),"n_priorities","recent_accounts","newest","oldest","accounts":[{"name","src","n"}],"examples":[{"account","name","src"}],"products":[["name",n]],"providers":[["name",n]],"usecases":["Draup use case names, context only"],"postings":{"months":["YYYY-MM"],"series":[n],"last12","prior12","chg12" ("+31%" or "small base"),"last6","prior6","chg6","keywords":{"and":[],"or":["the theme keywords on Method"]},"fact"},"signals":{"n","rows":[{"date","title","accounts":[]}]},"seller_linked":[{"account","name","src"}],"seller_clients":[],"timing":"now|next|later","timing_why","fit":"Direct|Adjacent|Gap","fit_why","fact"}] (ordered by rank),
 "loose": [{"usecase","n","account","priority"}],
 "map": {"scope","thesis","lead":[{"group","why"}],"avoid":[]},
 "ranked" | "leaders" | "timing" | "skills" | "fit": {"question","scope","blocks":[block],"read":[],"used_text"}, with "leaders" adding "matrix" (Phase 6 step 5) and "timing" adding "rule": [["Now","line"],["Next","line"],["Later","line"]],
 "plays": {"question","scope","rule","items":[{"rank","group","title","format","timing","conf","fit","message","proof":[],"accounts":[{"name","why"}]}],"avoid":[],"used_text"},
 "takeaways": {"map":[],"ranked":[],"leaders":[],"timing":[],"skills":[],"fit":[],"plays":[]},
 "facts": [{"id","statement","value","tool","record","asof","status":"draup|inferred_link","note"}],
 "sources": ["one line: the Draup connector and call count, and that no web pages were opened and nothing was sent"]
}
Every block has "type", "title", optional "sub", optional "note", optional "span" (1 = half width) and optional "empty" (the line shown when the block has no rows, e.g. "Draup returned no sourcing priorities for these accounts"). Ledger status may also be "seller_input" for a fact only the seller can supply (shown as a chip, not a highlight). Types:
- stats: "items" [["value","label","note"]] (four tiles).
- bars: "unit", "rows" [{"name","v","lab" (optional),"sub" (optional),"firm" (key, optional),"me" (bool, optional)}].
- pairbars: "a_label", "b_label", "rows" [{"name","a","b","delta" ("+18%", "new in top 30" or "left the top 30"),"a_lab" or "b_lab" ("not in top 30") when a side is missing, with that side's number set to 0}].
- table: "headers" [], "rows" [[cells]], "num" [indexes of right-aligned columns], optional "me_rows" [indexes].
- leaders: "rows" [{"workload" (holds the group name; the key is shared with other library pages),"leaders":[["account",n]]}].
- series: "months" ["YYYY-MM"], "series" [n], "unit", "partial": false.
- chips: "items" [["text","tone"]] (tone acc|good|heat|part|line).
- prose: "text".

=== RENDERING ===
If the chat includes the Draup use-case map renderer file (ai-use-case-map-renderer.html): replace __TITLE__ with "[Seller] [theme in lower case unless an acronym] use-case map: [Draup vertical], [region]" (HTML-escaped: & becomes &amp;) and __DATA__ with the JSON (escape every "</" as "<\/"), and publish that file unchanged otherwise. The renderer draws every tab from the data (the board, the ranking table, the bubble chart, the matrix and the timing evidence come from groups), turns the markers into highlights and checks them on the ledger tab. Then skip the page spec below.
Otherwise write the page yourself: put the JSON in <script id="data" type="application/json"> and draw every panel from it with plain JavaScript (no external chart or UI libraries), so the words and numbers on the page are exactly those in the data. Turn {{id|words}} into <mark> elements with a tooltip (statement, value, tool, record, as of) that jump to the ledger row on double-click, [[x]] into a grey mono chip "[x]", and **x** into bold.

=== PAGE SPEC ===
Title "[Seller] [theme] use-case map: [vertical], [region]". Max content width 1200px; works from 360px; light and dark mode.
A. MASTHEAD (dark band): slug line in mono caps "AI and emerging use-case map · Prepared for [Seller] · [date]" with chips for seller type and "Prep only · nothing sent"; "[Theme] use cases in [vertical], [region]" very large; the reach line; the thesis in italic serif with its markers underlined; six KPI tiles; beside the title a horizon graphic: three columns NOW, NEXT, LATER, each group a dot sized by accounts stating it and coloured by its column (now teal, next amber, later grey), the two largest dots in each column labelled with their short names.
B. STORY RAIL: one step per tab; scrolls sideways on phones.
C. TAB BAR: sticky, real tabs (role="tablist", one panel visible at a time, arrow keys move between tabs, each deep-linkable by #id). Each panel opens with "Step N", the question headline, one line of scope and the tab's takeaways; blocks sit in a two-column grid (span 1 = half width, one column under 900px); "Our reading" lines follow; gaps show in a "Draup data gaps on this tab" callout; it ends with a mono line "Draup data used: [used_text]".
D. TAB CONTENT
1 Map on a page: the position line in a card with the rule beneath; three columns Now, Next, Later with one card per group (name, a bar of the share of accounts stating it, "N of M accounts · postings +X%", a fit chip); the three groups to lead with and why; the thesis; Do not; a Copy map button that copies a plain-text version (thesis, position, groups by column with accounts, postings change and fit, lead groups, Do not).
2 Use cases ranked: a table of every group (rank, group, accounts stating it and share of theme accounts, stated priorities, newest source, postings LAST12 and change, signals, timing, fit) with each row opening a detail (line, example priorities, products and providers linked, Draup use cases mapped as context, signals, timing_why, fit_why); a bubble chart (x = share of accounts stating it, y = postings change, size = postings LAST12, colour = fit); then the blocks; then the loose mappings table.
3 Who leads: the matrix first (rows = accounts in IT spend order, columns = groups by short name, a filled dot for a recent source and a hollow dot for older only, a "·" after accounts in seller_clients, a groups count column, tooltips with the count and newest source), then the blocks.
4 Now, next, later: the rule as three labelled lines; per group a row with its share of accounts, postings change 12m and 6m, newest source and timing_why, grouped by column; then the blocks; signals rows under the groups that have them.
5 to 6: the blocks in order. 7 Plays: the rule; one card per play (rank, title, format tag, timing tag, confidence pill, group and fit; the message; proof; entry accounts with their reasons); Do not under them.
8 Fact ledger: tiles (facts by status, highlights on the page, distinct facts used, Pass or Fail claim check, fill-ins listed); a status filter; the table, each row an anchor the highlights jump to.
ref Method & gaps: seller with id; seller type and the decision; vertical with the seller's words; region and countries; theme with technology areas, posting keywords and name words; accounts read; grouping and job words; timing rule; fit rule; resolution lines; gaps by tab; every call; sources.
Charts: inline SVG or CSS only; a legend whenever colours carry meaning; tooltips on every bar and dot; aria-labels; tabular numbers.

=== DESIGN SYSTEM (use exactly) ===
Fonts: Archivo (display and body), IBM Plex Mono (eyebrows, chips, labels, dates, sources), Newsreader italic (thesis), with system fallbacks.
Light tokens: --bg #ecf0f3; --surface #fbfcfd; --surface-2 #e1e7ec; --ink #10171e; --ink-2 #364552; --muted #5b6a77; --rule #cfd8df; --grid #dde4ea; --accent #1f5f9e; --accent-ink #164a7d; --accent-soft #dbe7f2; --good #2f7d4f; --good-soft #dcefe3; --heat #a4560f; --heat-soft #f4e4cf; --band #10233a; --band-ink #e8f0f7; --band-muted #9fb3c6; --band-line #2c4663; --mark #f6dfa6 and --mark-line #c98a12 (fact highlight); --risk #c23b3b; firm colours --f0 #22766c (seller, teal) with --f0-soft #d5ebe7, --f1 #b4561a with --f1-soft #f6e2d2, --f2 #7347c9 with --f2-soft #e9e1f7, --f3 #8a6a10 with --f3-soft #f3ead0.
Dark tokens (prefers-color-scheme: dark unless data-theme="light", and [data-theme="dark"]): --bg #0d1217; --surface #141b22; --surface-2 #1b242d; --ink #e5ecf2; --ink-2 #b6c3cf; --muted #8d9cab; --rule #29353f; --grid #212b35; --accent #5d9ad6; --accent-ink #8ab9e6; --accent-soft #17293a; --good #6cc08f; --good-soft #16301f; --heat #e39b4c; --heat-soft #3a2a18; --band #0a1621; --band-ink #e5ecf2; --band-muted #8ea3b6; --band-line #1f3349; --mark rgba(240,179,80,.22); --mark-line #e0a84a; --risk #ec6f6f; --f0 #5cc0b2 with --f0-soft #14302c; --f1 #e39b4c with --f1-soft #3a2a18; --f2 #a88ae8 with --f2-soft #2a2140; --f3 #d0b04e with --f3-soft #332a10.
Timing tags: Now solid --good with --surface text; Next --accent-ink on --accent-soft; Later --ink-2 on --surface-2 with a 1px dashed --muted border. Fit chips: Direct --f0 on --f0-soft; Adjacent --accent-ink on --accent-soft; Gap --muted with a 1px --rule border. Confidence pills as timing tags (High, Medium, Low).
Fact highlight: background linear-gradient(transparent 58%, var(--mark) 58%), 1.5px bottom border in --mark-line, cursor help.
Type: title clamp(2.4rem, 6.6vw, 4.4rem), weight 800, font-stretch 72%. Tab headlines 1.75rem, weight 750. Eyebrows and chips: mono, 0.58 to 0.72rem, uppercase, letter-spacing 0.05 to 0.09em. Body 0.95rem, line-height 1.55, prose max 70 characters wide. Chips 3px radius; pills 10px; cards 6px radius with 1px rules; tables with mono uppercase headers on --surface-2 and horizontal scroll on small screens; respect prefers-reduced-motion.

=== FINAL CHECK BEFORE YOU PUBLISH ===
- Seller, vertical and countries resolved, with spellings that returned data; windows written before any talent call.
- Groups and job words were fixed before counting; stated means a theme word and a job word in the priority name (whole words, plurals match, no generic job words); duplicates merged; unmatched stated priorities listed.
- Set-aside priorities (AI infrastructure financing, sourcing, restructuring) are listed, not counted.
- Draup use-case mappings are shown as context only.
- Every group has timing (against theme accounts) and fit that follow the printed rules, with the numbers in timing_why and fit_why; growth rates only where both windows have 100 or more postings.
- Counts are called accounts, priorities, records, installs or postings, never spend, value or share of wallet; postings per group are called keyword proxies.
- Every play quotes real priority names, follows the confidence rule and is marked as our reading.
- No people, no sensitive signal used as a hook.
- Every {{id| marker resolves; every number-stating sentence carries one; the claim and quote checks pass.
- No em or en dashes, no he, she, him, her or his, nothing invented.
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Map the AI use cases in [Vertical] in [Region] for [Seller]. Use Draup for Sales for every fact: stated priorities, hiring for AI skills and signals at the leading accounts. Give a table of use cases (now, next, later) with the accounts investing in each and the evidence date, then the three use cases where we fit best. Write "Not in Draup" for gaps.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Turn the top use-case group into a one-page point of view with three proof points from the ledger.
```

```text
For the three leading accounts on the top use case, who owns it? Find executives tagged to its workloads, with full titles.
```

```text
Draft a 90-word email to the lead account on the top use case, citing its dated evidence.
```

## Tips for better results

- A stated use case is intent from earnings calls and news, not spend or a live deployment. Check the evidence date before building a campaign on it.
- Set THEME to cybersecurity, data, cloud or your own words to run the same map for another technology.
- Add a FOCUS (the offer you want to sell) to make the fit and plays sharper, and read the Method & gaps tab before sharing the page.

## Related prompts

- [Find accounts ripe for generative AI](../../prompts/07-solution-plays/genai-targets.md): A ranked list of companies in your industry and territory most ready to buy generative AI, scored 0–10 and ranked on hiring per 1,000 staff, with a named person to call at the top 3 and a dated why-now.
- [Market opportunity scan](../../prompts/14-industry-intelligence/market-scan.md): IT and R&D spend, top outsourced workloads, leading vendors, top hiring accounts, growing tech and trends, ending in where to play.
- [Account dossier](../../prompts/01-account-research/account-dossier.md): An interactive dossier: thesis, headline numbers, ranked plays, install base or service footprint, partners and competition, people, priorities and financials.
- [Outreach email sequence](../../prompts/05-outreach-and-messaging/outreach-email-sequence.md): Six emails in two threads over 14 days, to the person to start with and a second committee member, every fact traced in a fact ledger.
- [Thought leadership data pack](../../prompts/16-content-and-enablement/thought-leadership.md): Headline statistics, trend charts, lines from earnings calls, named examples and a suggested outline for a white paper, blog or webinar.

<details>
<summary>Under the hood: Draup tools this prompt typically uses</summary>

`build_company_filters_v3`, `ecosystem_get_vertical_techstack_growing`, `get_account_details_v3`, `get_account_id`, `get_account_key_solution_offerings_v3`, `get_account_priorities_v3`, `get_deals_customer_v3`, `get_deals_landing_data`, `get_deals_service_provider_v3`, `get_deals_workloads_v3`, `get_signal_news_v3`, `get_tech_stack_product_data`, `get_universe_companies_count_v3`, `get_universe_companies_v3`, `talent_demand_top_companies_v3`, `talent_demand_visualize_core_skills_v3`, `talent_demand_visualize_digital_products_v3`, `talent_demand_visualize_job_post_ym_v3`, `talent_demand_visualize_job_title_v3`

Status: **tested live**. Prompt id: `market-ai-use-case-map`.

</details>

---

[Back to Industry and market intelligence](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-team-and-stage) · [Playbooks](../../playbooks/README.md) · [Glossary](../../guides/glossary.md)
