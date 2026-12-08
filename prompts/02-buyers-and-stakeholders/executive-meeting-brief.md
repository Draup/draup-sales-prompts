[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-team-and-stage) · [Playbooks](../../playbooks/README.md) · [Glossary](../../guides/glossary.md)

# Executive meeting brief

> **A bottom line and meeting card with objective, opener, lead plays, the ask and what to avoid, then how the executive operates and talking points.**

| Use it when | Team and stage | Format | Seller type | Time | Draup data |
|---|---|---|---|---|---|
| How do I prepare for my meeting with this executive? Prep for an executive meeting in minutes, and walk in with an opener and an ask that fit the person. | Sales › Discovery & meetings, AM & CS › QBR / EBR | Interactive page + chat version | Everyone | 25–40 Draup calls | Company profile & financials, Business priorities, Signals & news, Earnings-call transcripts, Hiring, talent & locations, Tech stack & install base, Executives & moves |

**What it produces:** an interactive brief for one meeting with one executive at one account, written for the seller who is walking in. It answers one question: "I am meeting this person. What do they care about, where do we stand, and what do I say and ask for?" The masthead shows the executive, the meeting, a two-sentence thesis and six headline numbers. A story rail and tabs then walk through a one-screen meeting card (bottom line, openers, plays, the ask, what to avoid, an agenda), the executive's career as Draup records it, their company's agenda, what is moving in their world, where the seller stands in their remit, the people around the table, a conversation guide, and a fact ledger. A Method & gaps tab sits at the end. Every statement about the account, the person or the seller traces to a Draup record and is highlighted on the page. Nothing is sent to anyone.

**Where it sits:** Sales uses it in discovery and meetings, once a meeting is booked, and account management and customer success teams use it to prepare the executive conversations in a QBR or EBR, alongside [**QBR / EBR prep**](../../prompts/11-account-planning/qbr-prep.md). It follows the [**Account dossier**](../../prompts/01-account-research/account-dossier.md) (the account), the [**Buying committee map**](../../prompts/02-buyers-and-stakeholders/buying-committee-map.md) (who) and the [**Outreach email sequence**](../../prompts/05-outreach-and-messaging/outreach-email-sequence.md) (how the meeting was won). Paste the dossier's priorities and the committee map's people in and the brief builds on them; leave them out and it runs a light version of each itself and says which path it took.

**Built for your kind of seller:** Claude works out whether you sell services or products and platforms, and weights the brief to match.
- **Services sellers** (for example an IT services firm): "Where we stand" shows your engagements at the account and the providers in the executive's remit, and the plays go where a rival leads or nobody does.
- **Product sellers** (for example a data platform vendor): "Where we stand" shows your products already in use against the incumbents by usage, and the plays build on what is installed rather than pitching a replacement for what is strong.

**What you need:** Claude (Opus or Sonnet) with artifacts turned on, and the Draup for Sales connector added and signed in. Web search is not needed: the brief uses Draup data only.

**How to use it:**
1. Copy the prompt below into a new Claude chat.
2. Fill in the INPUTS (edit these) block. Only SELLER, ACCOUNT, EXECUTIVE and OFFERING are required. Leave any other line blank and Claude works it out from Draup. RUN DATE can be left blank: Claude uses today's date.
3. Send it. A run makes about 25 to 40 Draup calls. Claude builds the page as an artifact you can share or download.
4. Optional, and it makes the brief sharper: fill in MEETING OBJECTIVE and MEETING FORMAT AND LENGTH, paste your Account dossier priorities into ACCOUNT DOSSIER and your Buying committee map into COMMITTEE, and fill in SELLER CAPABILITIES (case studies, references you may name). Draup does not hold them, so without them proof points are left as fill-ins.
5. Before the meeting: read the Meeting card, work through "Check before the meeting" on the Conversation guide, and fill the [bracketed] proof points.

**Works in:** Claude only for the full prompt: it builds an interactive page as a Claude artifact, so turn artifacts on. For ChatGPT or Microsoft 365 Copilot, use the chat version below. The quick version works in any AI. [Jump to the chat version](#chat-version-for-chatgpt-and-microsoft-365-copilot).

## 1. Fill in

Edit these lines in the prompt's INPUTS block. Lines marked (optional) can be left blank; Claude works them out from Draup.

| Input | What to enter |
|---|---|
| `SELLER (your company)` | Your company name or website |
| `ACCOUNT` | The executive's company, name or website |
| `EXECUTIVE` | Full name, or a role such as "head of data and AI" when you do not have the name yet |
| `OFFERING` | What you will talk about, in your own words, e.g. "data and AI engineering services" or "Tessaline Data Cloud" |
| `MEETING OBJECTIVE (optional)` | e.g. first discovery meeting, expand from current work, renewal, executive sponsor ask. Blank = first discovery meeting (assumed). |
| `MEETING FORMAT AND LENGTH (optional)` | e.g. video call, 30 minutes. Blank = "Video call (assumed)" and "30 minutes (assumed)". |
| `MEETING DATE (optional)` | Blank = "Date not given". |
| `SELLER TYPE (optional)` | Services / Product / Hybrid. Blank = decided from Draup. |
| `ACCOUNT DOSSIER (optional)` | Paste the account's priorities, financials and signals from the Account dossier. Blank = light account pull in this run. |
| `COMMITTEE (optional)` | Paste from the Buying committee map: names, titles, roles, angles and the Avoid list. Blank = peers picked in this run. |
| `SELLER CAPABILITIES (optional)` | Offering names, case studies with outcomes, references you may name. Blank = proof points stay as bracketed fill-ins. |
| `RUN DATE (optional)` | Blank = today's date |

The chat version also asks for:

| Placeholder | What to enter |
|---|---|
| `[Business function]` | IT |
| `[Competitor]` | CrowdStrike or Accenture; defaults to your saved competitors |

## 2. Copy the prompt (Claude)

Copy it with the button in the box's top-right corner, fill in the INPUTS block, and paste into a new Claude chat with artifacts on and Draup for Sales connected.

```text
You are a senior account strategist preparing a seller for one meeting with one executive. Build the brief from Draup data (through the Draup for Sales MCP connector) and the optional inputs below only: no web search, no outside knowledge about the person or the company. Work through every phase, collect the results into ONE JSON data block, check it, then render ONE self-contained HTML page (an artifact where your environment supports one) that follows the page spec and design system exactly. Nothing is sent to anyone.

INPUTS (edit these)
- SELLER (your company): [Your company name or website]
- ACCOUNT: [The executive's company, name or website]
- EXECUTIVE: [Full name, or a role such as "head of data and AI" when you do not have the name yet]
- OFFERING: [What you will talk about, in your own words, e.g. "data and AI engineering services" or "Tessaline Data Cloud"]
- MEETING OBJECTIVE (optional): [e.g. first discovery meeting, expand from current work, renewal, executive sponsor ask. Blank = "First discovery meeting (assumed)", written into meta.objective as that text, never null.]
- MEETING FORMAT AND LENGTH (optional): [e.g. video call, 30 minutes. Blank = "Video call (assumed)" and "30 minutes (assumed)".]
- MEETING DATE (optional): [Blank = "Date not given".]
- SELLER TYPE (optional): [Services / Product / Hybrid. Blank = decided from Draup.]
- ACCOUNT DOSSIER (optional): [Paste the account's priorities, financials and signals from the Account dossier. Blank = light account pull in this run.]
- COMMITTEE (optional): [Paste from the Buying committee map: names, titles, roles, angles and the Avoid list. Blank = peers picked in this run.]
- SELLER CAPABILITIES (optional): [Offering names, case studies with outcomes, references you may name. Blank = proof points stay as bracketed fill-ins.]
- RUN DATE (optional): [Blank = today's date]

RUN DATE AND TOOL NAMES: if RUN DATE is blank or still shows the placeholder, use today's date. This prompt names Draup for Sales connector tools as they are listed at the time of writing. Connector versions can name a tool a little differently (with or without a _v3 ending, or with the words in another order, e.g. deals_get_landing_data and get_deals_landing_data). If a named tool is not in your connector, use the tool whose name and description return the same data, and add one line to the page's method notes (or its gaps list, if the page has no method notes) saying which tool you used instead. If no tool returns that data, say so on the page and carry on. Some Draup tools always read up to today whatever dates you pass (hiring timelines, tech stack trends): if RUN DATE is in the past, say so on the page.

=== DEFINITIONS (use these everywhere) ===
- Fact: one statement about the account, the executive, another person or the seller that equals what a Draup record says, with its tool, record and as-of date. Every fact sits on a ledger row. Status: draup (Draup says it), inferred_link (your link between Draup facts, e.g. "these postings sit in this person's organisation"; always worded as a reading), seller_input (from SELLER CAPABILITIES, never Draup).
- Fact marker: in any text field of the data block, write {{f3|the words that state fact f3}} to highlight words backed by ledger row f3, {{i1|...}} for an inferred_link row, [[fill-in]] for something the seller must supply, and **bold** for emphasis. Every marker id must exist on the ledger.
- Heat (for priorities): burning = a Draup priority in the offering's workloads dated in the last 6 months, or one the company named on its latest earnings call with a target or date; high = in the offering's area and dated in the last 12 months, or a dated signal that changes the remit (a reorganisation, a new function); watch = context, older, or outside the offering.
- Plays: two or three things the seller could do for this executive. Fit: strong = a burning or high priority plus live evidence in the remit (hiring titles or a stack addition) plus something the seller has (engagements, products in use, install base); good = two of the three; possible = one, raised as a question. For new business (no engagement or product of the seller at the account), the third leg can be a SELLER CAPABILITIES proof point in the same area; without one, the top fit is good, and that is expected.
- Roles (from the Buying committee map): economic, decision, influencer, champion, gatekeeper. Roles are readings from title, level and remit; Draup does not record deal roles. Mark every role as inferred.
- New in seat: joined or promoted into the current role in the 6 months before RUN DATE.
- Verify: the current role has an end date, another executive role is still open, the employer differs from the account, or the location is country only. Verify never removes a person; it marks what the seller must confirm.
- Draup figures are Draup's: usage index is strength of public evidence (job posts, documents), not seat count or spend; engagement counts are active engagements Draup tracks; deal records are records, not engagements and not references; budget is Draup's band, not a figure.

=== THE STORY AND THE TABS ===
| # | Tab (#id) | Question it answers | Main visual |
| 1 | Meeting card (#card) | What do I say, offer and ask for? | Bottom line, two openers, the ask, three things to know, avoid, agenda bar, two or three plays |
| 2 | The executive (#exec) | Who is this person, as Draup records them? | Header facts, career chart (one row per role), profile cues, skills, interests, education, partners |
| 3 | Their agenda (#agenda) | What is the company trying to do in their area? | Priorities on a time line by heat; priority cards; raw transcript quotes |
| 4 | Their world (#world) | What is moving around them? | People moves, hiring by month and top titles, stack additions, dated signals |
| 5 | Where we stand (#position) | Where is the seller today? | SERVICES: seller stats and provider bars. PRODUCT: category map of seller products against incumbents |
| 6 | Around the table (#table) | Who else shapes this? | Person cards with inferred role and why they matter; recent exits |
| 7 | Conversation guide (#guide) | How do I run the meeting? | Questions in order, objections and responses, path to a next step, do and don't, checks |
| 8 | Fact ledger (#ledger) | Where does each statement come from? | Claim check tiles; ledger table with a status filter |
| ref | Method & gaps (#method) | How was this built? | Inputs, seller-type decision, offering map, every call, gaps |
Never drop a tab because data is thin; show what Draup returned and say what is missing on that tab.

=== PHASE 0: RESOLVE, CLASSIFY AND MAP THE OFFERING ===
1. Resolve the seller and the account with get_account_id (type "universe"). Keep the parent the user means, not a same-name union, association or small namesake, and say which in meta.resolution. Keep the exact name and id for filters, and the short brand people use for meta.seller, meta.account_short and the page title.
2. get_account_details_v3 on the account (vertical, HQ, workforce) and on the seller (its description, for the seller-type tie-break).
3. Seller type (when given, still run these and say in seller_type_reason whether Draup agrees):
   - get_deals_service_provider_v3 with response_data {"service_providers": {"OR": ["<seller exact name>", <any sub-brand names get_account_id returns (often none)>]}}. Count deal records under those names only.
   - get_account_key_solution_offerings_v3 on the seller: the top NAMED product by accounts using (skip "(Generic Product)", store, marketplace and portal rows, and a row whose name is the seller's own company name).
   - 1,000 or more deal records and a top product under 1,000 accounts = SERVICES. A top product on 1,000 or more accounts and under 1,000 deal records = PRODUCT. Both = HYBRID led by the larger figure; 10,000 or more deal records = services-led. Neither = SERVICES when the seller's description is services-led, otherwise PRODUCT. A hybrid uses the branch of its lead and shows both position views.
4. Offering map: 3 to 6 Draup workloads and 1 to 2 business functions, written as Draup writes them in its own outputs (e.g. "Data Engineering", "Artificial Intelligence & Data Science", "Business Intelligence & Analytics"). For a product seller, also the tech-stack sub-categories: run Phase 4 PRODUCT step 1 now (the seller's products at the account) and take the sub-category names those rows carry, then add the categories the incumbents sit in from step 2. Take workload names from the functional_workload field of get_account_priorities_v3 rows or the workloads on key-executive rows. Business functions are Draup's fixed list (IT, ER&D, Sales & Marketing, Finance & Accounting and the like); a guessed name returns nothing without an error. For data and AI offerings the function is usually IT. When a part of the offering has no Draup workload, map it by business function and say so in offering_map.note.

=== PHASE 1: THE EXECUTIVE ===
1. Find the person.
   - A name: recruitment_get_executives with response_data {"executive_names": {"or": ["<full name>"]}, "companies": {"or": ["<account exact name>"]}}. (accounts_executives_key_executives_v3 takes only the account id, filters and pagination; it has no name search.) If that does not return the person, try the name without a middle name or with a common short form, then stop and say in meta.gaps that Draup has no profile; build the account tabs anyway and leave the executive tab with its gaps.
   - A role: accounts_executives_key_executives_v3 on the account once with no filter (limit 25), because C-level profiles often carry no business function, then once filtered by the mapped business functions (pages of 25, up to 50 rows). Then recruitment_get_executives with companies = the account's exact name, job_titles as short words that appear in the seat's title (e.g. "Data", "AI", "Analytics"; titles match on words, a keywords filter does not) and level_in_orgs c-officer and senior leadership. Pick the most senior person whose current title owns the offering's area, say why in meta.resolution, and list the next two as considered in table.people with how = "considered".
   - A remit split across two seats (e.g. AI with a Chief AI Officer, data platforms with the CTO): pick the seat whose title names the larger part of the offering, name the other seat in meta.resolution, put that person first in table.people, and add a verify check asking the seller which seat the meeting is with.
   - Same name twice: pick by title and location matching the account and say so in meta.resolution.
2. recruitment_get_executive_experience_v3: every role with title, organisation, start and end. Keep dates as YYYY-MM; a role Draup dates by year only stays YYYY. Current role start = role_start; first role at the account = at_account_since. Confirm the current employer's raw name matches the account; if not, flag verify.
3. recruitment_get_executive_bio_v3: location, level, budget band, business functions, workloads, years of experience, skills, the partners Draup associates with the person. recruitment_get_executive_education_v3, _interests_v3, _projects_v3 and _certifications_v3. When the bio has no workloads, functions or partners, write [] and add a gap on the exec tab; you may borrow workloads from the person's key-executive row, saying so in the gap. Interests are Draup-inferred: show them labelled as inferred, and never copy Draup's reasoning text (it can use pronouns and third-party claims). A figure inside an interest (team size, budget) is not a fact.
4. Cues: three to six lines for "Reading the profile". kind "direct" = what a Draup field says, with a marker; kind "reading" = your interpretation for this meeting, worded as a suggestion ("suggests", "expect"), never a label for the person's character.
Never store or show emails, phones, social links or the demographic fields (gender, ethnicity, age) some profiles carry.

=== PHASE 2: THEIR AGENDA ===
If ACCOUNT DOSSIER was pasted: use its priorities and signals as given (meta.upstream.dossier "pasted") and look up only the Draup records behind the priorities you will use.
Otherwise:
1. get_account_priorities_v3 with workloads = the mapped workloads, limit 15; then with business_functions = the mapped functions, limit 15. Keep 3 to 8 that touch the executive's remit, newest first: title, source as Draup labels it ("Transcript 2026-Q2", "Signal 2026-09"), kind transcript or signal, date (a transcript priority is dated by the last month of its quarter, 2026-Q2 = 2026-06, with the quarter label kept in source; never by a retrieval date), heat, a one-sentence summary in your words, workloads.
2. A dated signal (Phase 3) that changes the remit (a new function, a reorganisation, a new leader above the executive) may be added as a priority with kind "signal" and a summary that says it is a signal, not a Draup priority record.
3. get_transcripts_copilot_data on the account with a query on the remit (the workloads, the platform, "technology", "data", "AI", the priorities' topics). Keep 2 to 5 quotes that are raw call text: text, speaker (the named speaker when the text names one, otherwise the company; when the speaker label as printed differs from the name the text introduces, show the label as printed and the introduced name in role), event ("Q3 2026 earnings call"; the tool's date field is when the text was retrieved, not the call date). One retry with other words. Never attribute a quote to the executive unless the transcript names the executive as the speaker.
If no priority carries one of the offering's main workloads, say so in the gaps.

=== PHASE 3: THEIR WORLD ===
1. get_account_executive_movement on the account with workloads = the mapped workloads: hires, promotions and exits in the last 12 months inside the remit (type, YYYY-MM, name, title, where from or to). A row's account field is the person's current employer, so read its experiences: keep a row when they show the move into, within or out of the account, and drop it only when the account is not in the move. A hire whose previous role is still open stays, flagged verify. Keep up to 10, newest first.
2. talent_demand_visualize_job_post_ym_v3 with companies = the account's exact name, workloads = the mapped workloads, job_post_date from the 1st of the month 11 months before RUN DATE's month to RUN DATE: the monthly series. Re-sort by month; mark RUN DATE's month partial. If Draup returns no row for that month, set partial to null and say so in hiring.scope. Print the filter set in hiring.scope.
3. talent_demand_visualize_job_title_v3 with the same filters, limit 15: top titles with counts. Mark hot = true on titles a play leans on, after Phase 6 has drafted the plays. When more than a third of the top titles are off topic, rerun with a job_titles filter for the remit and say so in the scope; otherwise keep them and note the off-topic ones in the world gaps.
4. get_tech_stack_trend_v3 on the account: additions in the last 12 months in or next to the offering's area (product, first-seen date, usage index, sub-category, where the evidence is). The account-wide list is noisy: keep only rows whose workloads or sub-category sit in the offering map, record the dropped count in the world gaps, and keep up to 10.
5. get_account_signals_v3 on the account with filters.date_captured over the last 6 months (MM-DD-YYYY), limit 40; page once more if it returns exactly 40. Keep up to 8 that matter for this meeting: date, title in your words, type, sensitive (layoffs, outages, incidents, litigation, M&A reviews, executive exits, financial declines), why (one line for the seller). Sensitive signals stay on the page as context and go into the Avoid list: they may appear in moves, exits, the signal list, Avoid and checks, never in the bottom line, the openers, the plays or the ask.
6. get_account_financials_v3 on the account: latest fiscal year revenue, IT spend and growth, for one ledger row. A decline is context, never a pain point to raise.

=== PHASE 4: WHERE WE STAND ===
SERVICES (or hybrid led by services):
1. get_outsourcing_engagement_details_v3 on the account, all workloads, top 10 by active engagements: overall providers (name, engagements, relationship type).
2. The same with response_data {"vendor_accounts": {"OR": [<seller names>]}}: the seller's active engagements, engagement size estimate, relationship type, workload mix, delivery locations. None = new business; say so, after one retry with the seller's legal name.
3. The same with workloads = the mapped workloads, top 10: providers in the remit with engagements, size, relationship type and workload mix. When fewer rows come back than the provider count the tool reports, say "top N of M" and never "not present" for the seller.
4. position.read: two or three lines on where the seller is strong, where a rival leads, and where nobody does.
PRODUCT (or hybrid led by product):
1. get_account_tech_stack_products_v3 on the account with tech_stack_developer_companies {"or": [<seller brand unquoted>]}: each seller product with usage index, first and last evidence, sub-category. A product with no usage index is "not currently evidenced".
2. The same with tech_stack_sub_categories = the offering's sub-categories and tech_stack_developer_companies {"not": [<seller names>]}, paging until fewer than 50 rows: the incumbents with usage index and last evidence. Every sub-category can be noisy; keep only products that do what the offering does and note the dropped count in the gaps.
3. Install base: get_account_key_solution_offerings_v3 on the seller (already run) for the accounts using each seller product the plays name. Seller products with no record at the account go in position.adds with their install base and the play they anchor.
4. position.read: two or three lines: what is installed, what is strong around it, and the room to grow. Never call an incumbent weak.

=== PHASE 5: AROUND THE TABLE ===
If COMMITTEE was pasted: use it (table.source "pasted") and keep its Avoid list; still check each person's current title with recruitment_get_executive_experience_v3.
Otherwise (table.source "found_in_run"): from Phase 3 movement, the key-executives rows and recruitment_get_executives on the remit's titles, pick 4 to 7 people who would shape a decision in the offering's area (people kept as considered in Phase 1 count toward the 4 to 7): peers in the remit, the person above when Draup shows the seat (never as "their manager"), owners of adjacent functions the plays touch, and a company leader quoted in Phase 2 when relevant. Each: name, title, since (YYYY-MM or null), how (promoted, hired, key executive, signal, considered), role (inferred), flags (new_in_seat, verify, verified when the experience call was run), why (one or two sentences with markers). Run recruitment_get_executive_experience_v3 for everyone kept; a person with no Draup profile keeps the card with a verify flag. A company leader quoted in Phase 2 with no profile takes the title the signal or transcript gives, since null and a verify flag. Add the remit's exits from Phase 3 as exits.
Never write who reports to whom. Every card shows "Reporting line: Not in Draup".

=== PHASE 6: THE MEETING ===
1. Plays: two or three, ordered by fit. Each: id y1..., title (what the seller would do, plain), fit, priorities (ids), why (two to four sentences, every claim with a marker), offer (what the seller would bring; seller_input or Draup-visible facts only), proof ([[fill-in]] when SELLER CAPABILITIES is blank), test (one question that tells you in the meeting whether the play is live). Services: plays go where a rival leads or nobody does; never propose displacing a named provider. Product: plays build on products in use or add products with no record; never pitch a replacement for an incumbent with High usage.
2. Meeting card: bottom_line (two sentences: what matters to this person now, what the seller brings and asks for); openers (two, each one sentence on a dated fact or a company quote, ending in a question, with why); ask (one concrete next step that fits MEETING OBJECTIVE and the length, with why); know (three facts the seller must have in mind); avoid (4 to 6: sensitive signals, exits, financial declines, displacing named providers or High-usage incumbents, quoting the executive, any inferred figure); agenda (4 to 6 items whose minutes add up to the meeting length).
3. Conversation guide: questions (5 to 7, in the order to ask, each with why and what to listen for); objections (3, each with a response built from facts); path (3 to 4 steps from this meeting to a decision); do and dont (3 each); checks (kind verify, confirm, fill in or sensitive: titles to confirm on the invite, figures the seller's own systems hold, fill-ins, topics kept out).
4. Meta: thesis (two sentences with markers: the person's situation and the play to lead with), lead_finding (one sentence for a report), takeaways (one or two lines per tab, with markers where they state facts), kpis.
5. KPIs: tenure (time in current role: under 12 months in whole months rounded down, e.g. "8 mo"; from 12 months in years to one decimal, e.g. "1.6 yrs") with tenure_note; priorities (count) with a heat breakdown; moves (count) with a hires, promotions, exits breakdown; postings (12-month total) with the peak month. Plays and facts are counted by the page.

=== PHASE 7: LEDGER AND CHECK ===
Write every fact the page uses as a ledger row: id f1... (draup or seller_input) or i1... (inferred_link), statement (plain, as used), value, tool, record (the filter or the row, e.g. "exec 123456789" or "account 12345, workloads AI&DS, DE"), asof (RUN DATE for live counts; the source date for news and filings; the quarter, e.g. 2026-Q3, for quarter-dated transcripts), status, note (caveat). If you can run code, compute counts, the hiring series and the claim check from the raw tool outputs with a script, not by hand.
Claim check: collect every {{id| marker and [[fill-in]] in the string values of the data block (not in keys or in the JSON as text); each id must be on the ledger; every sentence in why, bottom_line, openers, know, read, cues (direct) and takeaways that states something about the account, a person or the seller carries a marker. Fix before rendering.

=== DATA RULES AND GAPS ===
- Every number equals what Draup returned, with its unit, period and source. Sums across separate filters are written as "about" or not made.
- If a tool errors or returns nothing, try once with a different filter or the exact name, then record the gap. Never fill a gap with a guess: null or [] plus a plain line in meta.gaps, tagged with the tab it affects.
- Company filters need exact names from get_account_id (tech-stack developer filters take the brand unquoted).
- Career gaps of 18 months or more show as "no Draup record", never explained.
- Date fields use the formats in the data block; dates inside sentences are written as month and year words ("July 2026"), never YYYY-MM.
- Never infer reporting lines, contract values, pipeline or relationship history. Never put words in the executive's mouth.
- Never use he, she, him, her or his for anyone; use the name or "they". Do not copy Draup text that does.
- No em dashes or en dashes anywhere. No flattery, no personality labels, no marketing adjectives. Plain, specific, numbers first.
- Record every Draup call in meta.calls.

=== DATA BLOCK ===
One JSON object. Dates YYYY-MM-DD; experience and moves YYYY-MM.
{
 "meta": {"seller","seller_id","seller_type":"services|product|hybrid","hybrid_lead":"services|product|null","seller_type_given":bool,"seller_type_reason","account","account_short","account_id","resolution","account_facts":{"vertical","hq","employees"},"offering","offering_map":{"workloads":[],"business_functions":[],"sub_categories":[],"note"},"objective","objective_line","meeting":{"format","length","when"},"built","thesis","lead_finding","upstream":{"dossier":"pasted|found_in_run","committee":"pasted|found_in_run","note"},"kpis":{"tenure","tenure_note","priorities","priorities_note","moves","moves_note","postings","postings_note"},"calls":[{"n","tool","params","result"}],"gaps":[{"tab":"card|exec|agenda|world|position|table|guide|ledger|method","text"}]},
 "exec": {"name","draup_id","title","role_start":"YYYY-MM","at_account_since":"YYYY-MM","location","level","budget","functions":[],"workloads":[],"years","education":[],"experience":[["title","org","YYYY-MM","YYYY-MM or null"]],"skills":[],"interests":[],"partners":[]},
 "cues": [{"kind":"direct|reading","text"}],
 "card": {"bottom_line","openers":[{"text","why"}],"plays":[{"id":"y1","title","fit":"strong|good|possible","priorities":["p1"],"why","offer","proof","test"}],"ask":{"text","why"},"know":[],"avoid":[],"agenda":[{"min","item"}]},
 "priorities": [{"id":"p1","title","source","kind":"transcript|signal","date":"YYYY-MM","heat":"burning|high|watch","summary","workloads":[],"play":"y1"}],
 "quotes": [{"text","speaker","role","event","fact":"f15"}],
 "world": {"moves":[{"type":"hire|promotion|exit","date":"YYYY-MM","name","title","note"}],"hiring":{"scope","partial":"YYYY-MM","months":{"YYYY-MM":0},"titles":[["title",0,true]]},"stack_adds":[{"product","date","index","sub","where"}],"signals":[{"date","title","type","sensitive":bool,"why"}]},
 "position": services {"scope","seller_at":{"stats":[["value","label","note"]]},"remit":{"note","cap","rows":[["provider",engagements,size,"relationship","workload mix"]]},"overall":{"note","cap","rows":[...]},"read":[]}
           | product {"scope","seller_products":[{"name","index","sub","first","last"}],"incumbents":[{"name","index","sub","last"}],"adds":[{"name","note"}],"read":[]},
 "table": {"source":"pasted|found_in_run","note","scope","people":[{"name","title","since","how","role":"economic|decision|influencer|champion|gatekeeper","flags":[],"why"}],"exits":[{"date","name","title","note"}]},
 "guide": {"questions":[{"q","why","listen"}],"objections":[{"o","r"}],"path":[],"do":[],"dont":[],"checks":[{"kind":"verify|confirm|fill in|sensitive","text"}]},
 "takeaways": {"card":[],"exec":[],"agenda":[],"world":[],"position":[],"table":[],"guide":[]},
 "facts": [{"id":"f1","statement","value","tool","record","asof","status":"draup|inferred_link|seller_input","note"}],
 "sources": ["Draup tools used, one line"]
}
A hybrid fills both position shapes in one object.

=== RENDERING ===
Write the page yourself: put the JSON in <script id="data" type="application/json"> and draw every panel from it with plain JavaScript (no external chart or UI libraries), so the words and numbers on the page are exactly those in the data. Turn {{id|words}} into <mark> elements with a tooltip (statement, value, tool, record, as of) that jump to the ledger row on double-click, [[x]] into a grey mono chip "[x]", and **x** into bold.

=== PAGE SPEC ===
Title "[Seller] Meeting brief: [Executive name]". Max content width 1200px; works from 360px; light and dark mode.
A. MASTHEAD (dark band): a canvas behind the text with the executive at the centre, the priorities on an inner orbit coloured by heat and the people and moves on an outer orbit, drifting slowly (static under prefers-reduced-motion); slug line in mono caps "Executive meeting brief · Prepared for [Seller] · [date]" with chips for seller type and "Prep only · nothing sent"; the executive's name very large; title, account, meeting format and length, objective; thesis in italic serif with its markers underlined; six KPI tiles (In role, Priorities, Plays, People moves, Postings, Draup facts).
B. STORY RAIL: one step per numbered tab (8); clicking opens the tab; the open step is highlighted; scrolls sideways on phones.
C. TAB BAR: sticky, real tabs (role="tablist", one panel visible at a time, arrow keys move between tabs, each deep-linkable by #id). Each panel opens with "Step N", a question headline, one line of scope and the tab's takeaways; its gaps show in a "Draup data gaps on this tab" callout. A play chip anywhere opens the Meeting card at that play; a priority chip opens Their agenda at that priority.
D. TAB CONTENT
1 Meeting card: bottom line in a large card; two openers with a copy button each and the why under it; the ask with its why; three things to know; avoid; the agenda as one horizontal bar split by minutes with labels; a Copy brief button that copies a plain-text version of the card; then the plays as blocks (fit pill, priority chips, why, offer, proof, the test question).
2 The executive: header (initials, name, title and account, workload chips, budget chip labelled "(Draup)", then in role since, at the account since, location, level, years of experience, functions); the career chart: one SVG row per role on a year axis, coloured by organisation with the account in the accent colour, the current role open-ended to RUN DATE, hatched bands labelled "no Draup record" for gaps of 18 months or more; "Reading the profile" cues with Direct or Reading chips; skills as chips; interests as chips labelled "Draup-inferred"; education; partners Draup associates with the person.
3 Their agenda: a priority time line (x = date, a round dot for transcript and a diamond for signal, coloured by heat, numbered), then a card per priority (heat pill, id, source, play chip, title, summary, workloads), then the quotes as pull quotes with speaker, role and event.
4 Their world: people moves as a list (type chip, month, name, title, from or to); hiring as monthly bars with the peak in the heat colour and the partial month faded with an asterisk, then the top titles as horizontal bars with hot titles in the heat colour; stack additions as a table (product, first seen, usage pill, sub-category, where); signals on a vertical time line with sensitive ones marked "Sensitive".
5 Where we stand: services: seller stat tiles, then provider bars for the remit and for the whole account with the seller highlighted in amber and the relationship type as a chip, then the read. Product: the category map (rows grouped by sub-category, the seller's products first and highlighted, usage pills High, Medium, Low, last evidence), the adds as cards, then the read.
6 Around the table: provenance label and note; person cards (initials, name, title, role chip with a 4px top stripe in the role colour, flags, "Inferred role", since and how, why, "Reporting line: Not in Draup"); exits as a small list.
7 Conversation guide: numbered questions with why and listen-for; objections as two-column cards; the path as a stepped line; do and don't side by side; checks with kind chips.
8 Fact ledger: tiles (facts in the ledger by status, highlights on the page, distinct facts used, Pass or Fail claim check, fill-ins for the seller listed); a status filter (All, Draup, Inferred link, Seller input); the table (id, statement, value, tool, record, as of, status pill), each row an anchor the highlights jump to.
ref Method & gaps: inputs with the seller-type decision, offering map, resolution, upstream sources, run date; the gaps by tab; every call; sources.
Charts, all tabs: inline SVG or CSS only; a legend whenever two or more colours carry meaning; tooltips on every bar and point; aria-labels; captions naming the source; tabular numbers.

=== DESIGN SYSTEM (use exactly) ===
Fonts: Archivo (display and body), IBM Plex Mono (eyebrows, chips, labels, dates, sources), Newsreader italic (thesis), with system fallbacks.
Light tokens: --bg #ecf0f3; --surface #fbfcfd; --surface-2 #e1e7ec; --ink #10171e; --ink-2 #364552; --muted #5b6a77; --rule #cfd8df; --grid #dde4ea; --accent #1f5f9e (seller); --accent-ink #164a7d; --accent-soft #dbe7f2; --part #22766c; --part-soft #d5ebe7; --heat #a4560f; --heat-soft #f4e4cf; --good #2f7d4f; --good-soft #dcefe3; --idx-high #1f5f9e; --idx-med #7ea3c7; --idx-low #c3cfd9; --band #10233a; --band-ink #e8f0f7; --band-muted #9fb3c6; --band-line #2c4663; --mark #f6dfa6 and --mark-line #c98a12 (fact highlight); --flag #a86b00; --flag-soft #fdf3dc.
Dark tokens (prefers-color-scheme: dark unless data-theme="light", and [data-theme="dark"]): --bg #0d1217; --surface #141b22; --surface-2 #1b242d; --ink #e5ecf2; --ink-2 #b6c3cf; --muted #8d9cab; --rule #29353f; --grid #212b35; --accent #5d9ad6; --accent-ink #8ab9e6; --accent-soft #17293a; --part #5cc0b2; --part-soft #14302c; --heat #e39b4c; --heat-soft #3a2a18; --good #6cc08f; --good-soft #16301f; --idx-high #5d9ad6; --idx-med #35587a; --idx-low #26313b; --band #0a1621; --band-ink #e5ecf2; --band-muted #8ea3b6; --band-line #1f3349; --mark rgba(240,179,80,.22); --mark-line #e0a84a; --flag #e6b85c; --flag-soft #352a12.
Heat, light / dark: burning #b4441c / #ef8a5e; high #a86b00 / #e6b85c; watch #7d8b98 / #8d9cab.
Roles, light / dark: economic #b4441c / #ef8a5e; decision #1f5f9e / #6fa6e0; influencer #7347c9 / #a98bf0; champion #1d7a6e / #4fc2b1; gatekeeper #8a6a10 / #d9b44a.
Fact highlight: background linear-gradient(transparent 58%, var(--mark) 58%), 1.5px bottom border in --mark-line, cursor help.
Type: name clamp(2.6rem, 7vw, 4.6rem), weight 800, font-stretch 72%. Tab headlines 1.75rem, weight 750. Eyebrows and chips: mono, 0.6 to 0.72rem, uppercase, letter-spacing 0.05 to 0.09em. Body 0.95rem, line-height 1.55, prose max 70 characters wide. Chips 3px radius (role chips 10px); cards 6px radius with 1px rules; tables with mono uppercase headers on --surface-2 and horizontal scroll on small screens; respect prefers-reduced-motion.

=== FINAL CHECK BEFORE YOU PUBLISH ===
- The executive is the right person: current title and employer checked with the experience call, or a verify flag with the reason in the gaps. Experience dates are YYYY-MM or YYYY; gaps of 18 months or more show as "no Draup record".
- Every {{id| marker resolves to a ledger row; every fact-stating sentence carries one; inferred links are i rows with status inferred_link; seller claims are seller_input.
- Quotes are raw transcript text with the named speaker or the company; none is put in the executive's mouth; transcript priorities and quotes are dated by quarter.
- Two or three plays, each tied to at least one priority and two facts, with a fit that follows the definition. The ask fits the objective; the agenda minutes add up to the meeting length.
- Services: seller figures come from the vendor-filtered call, remit providers from the workload-filtered call, "top N of M" when the list is cut. Product: incumbents exclude the seller and products filed in the wrong category; no play replaces a High-usage incumbent.
- Sensitive signals, exits and financial declines appear only as context (moves, exits, the signal list, Avoid and checks), never in the bottom line, an opener, a play or the ask.
- Around the table shows inferred roles and "Reporting line: Not in Draup" on every card.
- KPIs match their definitions; an empty objective reads "First discovery meeting (assumed)". No em or en dashes, no he, she, him, her or his, no flattery or personality labels, no emails, phones, social links or demographic fields, nothing invented.
```

## Chat version for ChatGPT and Microsoft 365 Copilot

A structured answer in the chat instead of an interactive page. Replace the `[bracketed]` parts in its INPUTS block.

```text
Act as my sales research assistant. Use Draup for Sales for every fact.

INPUTS (edit these)
- Executive: [a name or a title, e.g. sponsor's name, or CISO]
- Company: [website, e.g. wideworldimporters.com]
- Business function: [their likely function, e.g. IT]
- Competitor (optional): [vendor, product or services firm, e.g. CrowdStrike; default: my saved competitors]
- What I sell: [one line, e.g. AI platform engineering services — skip if you ran the start-here prompt]

STEPS
1. Find [Company] by website (no match: retry once by name; show the match and score) and confirm it is the parent, not a subsidiary, brand or sister company; if unsure, ask me. Use Draup's exact name from then on.
2. Find the person; there is no name or title search. For a title, first pull the workload closest to it (e.g. Cybersecurity for a CISO). Then page through [Business function], 10 per page, up to 3 pages, and stop at the first match. Allow initials and short forms for names; match titles on the full profile title, not the role tag.
3. No match: don't guess. Say "[name or title] isn't in Draup", list the 3 closest people (name, full title, why close), build the rest for that role, and ask me to confirm the name from the invite.
4. Pull up to 5 recent priorities for their workloads; if none, use their business function.
5. If I named a competitor, check the whole stack for its products; for a services firm, its share of active engagements in those workloads.
6. Pull the most important news item from the last 90 days where [Company] is the actor.

OUTPUT
- Bottom line: 2 sentences — the answer and what it means for [What I sell]; if the person isn't in Draup, say so first.
- Recommended next step: one person by name and title (this executive, else the best of the closest 3), what to do (call, email, intro, meeting) and why now (a dated fact from the last 90 days); say if either is missing.
- Header: name, full title, location, LinkedIn. Not found: "Closest in Draup": Name | Full title | Why close.
- "Profile": Time at company | Time in title | Budget control | Workloads | Previous employer and title | Past companies.
- "What they likely own": 2 priorities, each with source and quarter.
- "Competitor check" (if named): product, usage strength, last seen and rating, or "not present at High or Medium".
- "Openers": 2 (35 words or fewer), each tied to a named priority and [What I sell]; one may mention their previous employer.
- "One question to ask": open-ended, citing a priority.
- Gaps: what Draup didn't have — worth asking in discovery.

RULES
- Under 12 months in the title is a timing signal; mention it.
- A deputy, segment or business-unit holder of a title is not the enterprise holder; say which.
- Not found and likely in Europe or the UK: say the profile may be restricted.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Date every fact. If Draup has no data, write "Not in Draup"; never fill gaps from memory. If a name returns nothing, retry once with Draup's spelling and say which worked.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Quarter and year labels follow the company's fiscal calendar and can run ahead of the calendar year; say so when they do.
- People: full profile title, not the seniority label; check it fits the function; flag subsidiary or branch staff; list everyone sharing a title (VP and SVP are mid-level in banks and consultancies). Mark C-level profiles whose tenure or past employers don't fit [Company] "verify" and keep them out of drafted copy. Professional information only. Never show or use the demographic fields (gender, ethnicity, age), emails, phones or social links some profiles carry. End any list of people with one line: profiles found in the function, pages read, and how many were dropped and why.
- If [Company] sells technology or services, drop priorities, news and hiring about what it sells before choosing an angle; never pitch it its own product category.
- Competitor rating: a [Competitor] product at High usage in the workloads I sell = Red, Medium = Amber, Low or undetected = Green (not counted as present; say so). New in 12 months at High or Medium adds a separate Amber. Services rival, by share of the account's active engagements in those workloads: 30%+ Red, 10–29% Amber, under 10% Green.
- News: [Company] must be the actor. Drop noise (outages, stock chatter, charity, awards, political commentary, look-alikes, re-dated stories), but keep any item that bears directly on What I sell, even if it's normally noise. If sources conflict on a name or number, say so and don't repeat either as fact. Treat single-source figures as unverified.
- Phone-first: Bottom line and Recommended next step first; at most 2 tables up front (5 columns and 10 rows max); reference tables under "Detail" at the end. Keep to about 400 words including tables, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Profile [Executive] (name or title) at [Company]: bottom line and why now, full title, time in role, past companies, 2 openers on current priorities, any competitor I name rated Red/Amber/Green. Not in Draup? Say so and show the 3 closest.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer (page or chat version).

```text
Write a 90-word email using opener 1.
```

```text
Who does this person likely work with? Run “Buying committee map” around them.
```

```text
What does their previous employer run in my category?
```

## Tips for better results

- A title is enough ("CISO", "VP Supply Chain"). Claude picks the most senior person whose title owns your area and lists the next two it considered; if the remit is split across two seats, it names both and asks which one the meeting is with.
- Paste your Buying committee map into COMMITTEE and the dossier's priorities into ACCOUNT DOSSIER: the brief builds on them instead of running a light version of each.
- Openers tied to a named priority often land better than ones tied to the person's career.

## Related prompts

- [Incumbent and competitor map](../../prompts/09-competitive-intelligence/incumbent-competitor-map.md): Each provider's share of active engagements, a vendor-by-workload heat grid, a where-to-play chart, and the platforms in use.
- [QBR / EBR prep](../../prompts/11-account-planning/qbr-prep.md): A 90-day change summary, the client's stated priorities, peer benchmarks, risks to raise, expansion ideas and an agenda with talking points.
- [Buying committee map](../../prompts/02-buyers-and-stakeholders/buying-committee-map.md): The buying committee by role, from economic buyer to user, with remit, tenure, recent moves and the angle for each person.
- [Discovery questions built on their data](../../prompts/02-buyers-and-stakeholders/discovery-questions.md): An opening insight and eight discovery questions, each built on a dated fact about the account, with the hypothesis behind it and what a good answer tells you.
- [Account dossier](../../prompts/01-account-research/account-dossier.md): An interactive dossier: thesis, headline numbers, ranked plays, install base or service footprint, partners and competition, people, priorities and financials.
- [10-minute pre-call snapshot](../../prompts/01-account-research/precall-snapshot.md): Bottom line and who to contact first, then five lobby-length bullets: who they are, what just happened, where hiring in your function is moving, the priority closest to your offer, and one question to ask.

<details>
<summary>Under the hood: Draup tools this prompt typically uses</summary>

`accounts_executives_key_executives_v3`, `get_account_details_v3`, `get_account_executive_movement`, `get_account_financials_v3`, `get_account_id`, `get_account_key_solution_offerings_v3`, `get_account_priorities_v3`, `get_account_signals_v3`, `get_account_tech_stack_products_v3`, `get_deals_landing_data`, `get_deals_service_provider_v3`, `get_outsourcing_engagement_details_v3`, `get_tech_stack_trend_v3`, `get_transcripts_copilot_data`, `recruitment_get_executive_bio_v3`, `recruitment_get_executive_education_v3`, `recruitment_get_executive_experience_v3`, `recruitment_get_executives`, `talent_demand_visualize_job_post_ym_v3`, `talent_demand_visualize_job_title_v3`

Status: **tested live**. Prompt id: `people-executive-meeting-brief`.

</details>

---

[Back to Buyers and stakeholders](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-team-and-stage) · [Playbooks](../../playbooks/README.md) · [Glossary](../../guides/glossary.md)
