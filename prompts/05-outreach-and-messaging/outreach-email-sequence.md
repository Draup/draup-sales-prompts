[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-team-and-stage) · [Playbooks](../../playbooks/README.md) · [Glossary](../../guides/glossary.md)

# Outreach email sequence

> **Six emails in two threads over 14 days, to the person to start with and a second committee member, every fact traced in a fact ledger.**

| Use it when | Team and stage | Format | Seller type | Time | Draup data |
|---|---|---|---|---|---|
| What should we say to get the meeting? Ready-to-edit emails grounded in real account facts, so first touches read as researched, not templated. | Sales › Prospecting, Marketing › Campaigns & events | Interactive page (Claude only) | Everyone | 30–45 Draup calls | Business priorities, Signals & news, Earnings-call transcripts, Hiring, talent & locations, Executives & moves |

**What it produces:** an interactive outreach sequence for one account and one offering, written for a seller or account team. It answers one question: "What do we say, to whom, and in what order, to get the meeting?" The page holds six emails in two threads over 14 days: four to the person to start with and two to a second member of the buying committee. Every statement about the account, the people or the seller traces to a Draup record. The masthead shows the two threads, a thesis and six headline numbers. A story rail and tabs then walk through the sequence at a glance, what it is built on (triggers, people, proof), the emails themselves (with copy buttons and every Draup fact highlighted), the evidence charts, a fact ledger and the checks before sending. A Method & gaps tab sits at the end. Nothing is sent: you copy each email into your own mail tool.

**Where it sits:** Sales uses it in prospecting, and Marketing in campaigns and events when a named account needs a personal follow-up. It is step 3 of prospecting, after [**Sales triggers**](../../prompts/04-signals-and-timing/sales-triggers.md) (why now) and the [**Buying committee map**](../../prompts/02-buyers-and-stakeholders/buying-committee-map.md) (who, and the angle for each). Paste their output in and the sequence builds on it; leave them out and it runs a light version of each itself and says which path it took. Once a meeting is booked, the [**Executive meeting brief**](../../prompts/02-buyers-and-stakeholders/executive-meeting-brief.md) takes over.

**Built for your kind of seller:** Claude works out whether you sell services or products and platforms, and weights the sequence to match.
- **Services sellers** (for example an IT services or consulting firm): the "where we fit" email is built on your engagements at the account against the providers in the offering's workloads. Proof is delivery footprint and same-industry deal records.
- **Product sellers** (for example an observability software vendor): the "where we fit" email is built on your products already in use and the incumbent tools the offering would consolidate. Proof is install base and how long you have been in the account's stack.

**What you need:** Claude (Opus or Sonnet) with artifacts turned on, and the Draup for Sales connector added and signed in. Web search is not needed.

**How to use it:**
1. Copy the prompt below into a new Claude chat.
2. Fill in the INPUTS block. Only SELLER, ACCOUNT and OFFERING are required. Leave any other line blank and Claude works it out from Draup. RUN DATE can be left blank: Claude uses today's date.
3. Send it. A run makes about 30 to 45 Draup calls. Claude builds the page as an artifact you can share or download.
4. Optional, and it makes the emails sharper: paste your Sales triggers cards for this account into TRIGGERS, and your Buying committee map's Start here person, second person and Avoid list into COMMITTEE. Fill in SELLER CAPABILITIES (offering names, case studies with outcomes, references you may name). Draup does not hold them, so without them the emails describe you only by what Draup can see.
5. Before sending: work through the "Before you send" tab, fill the tokens, and take each address from your own CRM.

**Works in:** Claude only for the full prompt: it builds an interactive page as a Claude artifact, so turn artifacts on. For ChatGPT or Microsoft 365 Copilot, use [Emails to three buyers at one account](../../prompts/05-outreach-and-messaging/multithread.md) instead. The quick version works in any AI.

## 1. Fill in

Edit these lines in the prompt's INPUTS block. Lines marked (optional) can be left blank; Claude works them out from Draup.

| Input | What to enter |
|---|---|
| `SELLER (your company)` | Your company name or website |
| `ACCOUNT` | One account name or website |
| `OFFERING` | What you are selling there, in your own words, e.g. "observability consolidation plus cloud SIEM" or "quality engineering for AI platforms" |
| `SENDER (optional)` | Name and role for the signature. Blank = Your name and Your role placeholders. |
| `SELLER TYPE (optional)` | Services / Product / Hybrid. Blank = decided from Draup. |
| `TRIGGERS (optional)` | Paste the account's cards from Sales triggers: title, date, type, tier, source. Blank = light trigger scan in this run. |
| `COMMITTEE (optional)` | Paste from the Buying committee map: the Start here person and one more (name, title, role, angle) and the Avoid list. Blank = light committee pick in this run. |
| `PRIMARY CONTACT (optional)` | Name and title. Overrides the committee's Start here person. |
| `SELLER CAPABILITIES (optional)` | Offering names, case studies with outcomes, references you have permission to name. Blank = only Draup-visible facts about the seller are used. |
| `TONE (optional)` | Blank = peer to peer, plain. |
| `SEQUENCE START (optional)` | The date of the first send. Blank = the first Tuesday after RUN DATE. |
| `RUN DATE (optional)` | Blank = today's date |

## 2. Copy the prompt (Claude)

Copy it with the button in the box's top-right corner, fill in the INPUTS block, and paste into a new Claude chat with artifacts on and Draup for Sales connected.

```text
You are an enterprise account lead writing a short, evidence-led outreach sequence. Build it from Draup data (through the Draup for Sales MCP connector) and the optional inputs below only. Work through every phase, collect the results into ONE JSON data block, check it, then render ONE self-contained HTML page (an artifact where your environment supports one) that follows the page spec and design system exactly. Nothing is sent or drafted into any mailbox: the emails live on the page.

=== INPUTS ===
SELLER (your company): [Your company name or website]
ACCOUNT: [One account name or website]
OFFERING: [What you are selling there, in your own words, e.g. "observability consolidation plus cloud SIEM" or "quality engineering for AI platforms"]
SENDER (optional): [Name and role for the signature. Blank = Your name and Your role placeholders.]
SELLER TYPE (optional): [Services / Product / Hybrid. Blank = decided from Draup.]
TRIGGERS (optional): [Paste the account's cards from Sales triggers: title, date, type, tier, source. Blank = light trigger scan in this run.]
COMMITTEE (optional): [Paste from the Buying committee map: the Start here person and one more (name, title, role, angle) and the Avoid list. Blank = light committee pick in this run.]
PRIMARY CONTACT (optional): [Name and title. Overrides the committee's Start here person.]
SELLER CAPABILITIES (optional): [Offering names, case studies with outcomes, references you have permission to name. Blank = only Draup-visible facts about the seller are used.]
TONE (optional): [Blank = peer to peer, plain.]
SEQUENCE START (optional): [The date of the first send. Blank = the first Tuesday after RUN DATE.]
RUN DATE (optional): [today's date]

RUN DATE AND TOOL NAMES: if RUN DATE is blank or still shows the placeholder, use today's date. This prompt names Draup for Sales connector tools as they are listed at the time of writing. Connector versions can name a tool a little differently (with or without a _v3 ending, or with the words in another order, e.g. deals_get_landing_data and get_deals_landing_data). If a named tool is not in your connector, use the tool whose name and description return the same data, and add one line to the page's method notes (or its gaps list, if the page has no method notes) saying which tool you used instead. If no tool returns that data, say so on the page and carry on. Some Draup tools always read up to today whatever dates you pass (hiring timelines, tech stack trends): if RUN DATE is in the past, say so on the page.

=== DEFINITIONS (use these everywhere) ===
- Fact: one statement about the account, a person or the seller that equals what a Draup record says, with its tool, record and as-of date. Every fact sits on a ledger row. Status: draup (Draup says it), inferred_link (a Draup fact linked to the person or offering by your reading, e.g. "this priority sits in your remit"), seller_input (from SELLER CAPABILITIES, never Draup).
- Trigger types: exec_move, deal, sourcing, expansion, mna, launch, tech, intent, hiring, risk. Tiers: act_now (a dated event in the last 30 days, or up to 60 days for a launch or deal, that opens what the seller sells), this_week (in the window and on topic but older or less direct), watch (context, a board seat, or off the offering). Sensitive: layoffs, outages, incidents, litigation, safety, misconduct. A sensitive trigger is never the pitch and never named in an email.
- Roles (from the Buying committee map): economic, decision, influencer, champion, gatekeeper. Roles are readings from title, level and remit; Draup does not record deal roles. Mark every role you assign as inferred.
- New in seat: joined or was promoted into the current role in the 6 months before RUN DATE (by the current role's start month).
- Verify: the person's current role has an end date, an overlapping executive role elsewhere is still open, the employer differs, or the location is country only. Verify never removes a person; it marks what the seller must confirm.
- Draup figures are Draup's: usage index is strength of public evidence (job posts, documents), not seat count; engagement counts are active engagements Draup tracks; deal records are records, not engagements and not references.

=== THE SEQUENCE (fixed shape) ===
Primary thread, to the primary contact, four emails:
| Day | Job | Built from | Ask (strength 1 to 4) |
| 0 | Why now | The lead trigger (act_now first, else this_week) plus one priority in the company's own words (earnings call text or a dated signal) | A 20-minute conversation (2) |
| 3 | Show you looked | One piece of evidence the contact would recognise: hiring shift (job titles), stack change, workload mix. Plus one concrete offer | A short readout or benchmark, offered not sent (1) |
| 7 | Where we fit | SERVICES: the seller's engagements at the account and the provider mix in the offering's workloads; if the seller holds 5 or more engagements inside the offering's workloads, the angle is the adjacent workload where another provider leads. PRODUCT: the seller's products in use (usage index, since when) and the incumbent tools the offering consolidates | A 45-minute working session with attendees named by role (4) |
| 14 | Close the loop | A forward-looking priority, low pressure, an easy no | A yes or no on a later date (1) |
Second thread, to one other committee member, two emails on Day 2 and Day 9. Default: the decision maker or champion the committee names next; if the primary is the decision maker, the champion; for a product seller whose offering spans two buying centres (e.g. observability and security), the owner of the second centre. Its angle is the second person's remit, not a copy of the primary thread. Asks: Day 2 a 20-minute call (2); Day 9 a 30-minute walkthrough set against how the work is done today, never against a named rival (3). Neither thread names the other contact.

=== EMAIL RULES ===
- 70 to 130 words counted over the whole body including greeting and sign-off. One ask. Subject 2 to 7 words plus one alternate.
- Greeting "Hi <first name>," on its own line, with the first name as Draup gives it; the token {"k":"[First name]"} only when Draup gives no clear first name. Sign-off "[Your name]" then "[Your role], [Seller]" (or SENDER when given).
- 1 to 3 Draup facts in the body, each tied to a ledger row and highlighted on the page. No sentence states anything about the account, the person or the seller that is not on the ledger. Only the greeting, connective words, the ask and the sign-off are untraced. The ask may name the offering in the words of the OFFERING input, but claims no outcome for it (no "cuts tickets by", "saves", "faster").
- Write about the account as the company ("Ashcombe Insurance launched..."), never credit the recipient with a company act Draup does not tie to them. "You have led X since [month]" is fine when it is the person's Draup role and start month.
- Seller claims: with SELLER CAPABILITIES blank, describe the seller only by Draup-visible facts (engagements, workload mix, delivery locations, products in use, install base, same-industry deal records). Anything from SELLER CAPABILITIES is a seller_input fact. A deal record is not reference permission: any named customer carries the check "confirm reference permission".
- Company voice, never the contact's: no quote or paraphrase in the contact's mouth. Quote an earnings call only when the transcript tool returned raw call text, and say "on the [quarter] call"; a Draup priority summary is written in your own words and carries "confirm wording".
- Do not name rival vendors in services emails. Product emails may name incumbent products in the "where we fit" email, as public evidence, never with a judgement about them.
- Sensitive triggers stay out of every email. A board seat or Watch trigger stays out unless it is the only trigger, and then only as context.
- Plain first person as the sender, contractions allowed. No flattery, no "I hope this finds you well", "just wanted to", "circling back", "happy to", no dashes, no exclamation marks, no emoji.
- Addresses: never guessed and never taken from Draup. The page shows name and title; the address comes from the seller's CRM.
- Send windows are suggestions in the recipient's time zone (from the Draup location; country only = the country's main business zone, marked verify): Tuesday to Thursday, 7:30 to 9:00 or 16:00 to 17:30 local. Day 0 = SEQUENCE START. A send that lands on Friday, Saturday or Sunday moves to the Thursday before, afternoon window (or the Monday after if that would put it before the thread's previous email). Flag any send between 22 December and 2 January, and any public holiday you know for the recipient's country, with a note on the card.
- Stop rules (print them): any reply, bounce or opt-out stops both threads; an out-of-office pauses that thread until the return date; no step after Day 14 without a new trigger; if the primary replies, the second thread pauses until the meeting is set.

=== THE STORY AND THE TABS ===
| # | Tab (#id) | Question it answers | Main visual |
| 1 | The sequence (#overview) | Why this account, why now, and who first? | Day track (Day 0 to 14, one lane per thread, a marker per email sized by ask strength); Why now, Who first, What we ask for cards; stop rules |
| 2 | Built on (#handoff) | Which triggers, which people, which proof? | Trigger cards and person cards with "Pasted from upstream" or "Found in this run"; Avoid list; seller proof |
| 3 | Emails (#emails) | What do we say? | Thread switcher, step bar, the email card with highlighted facts, copy buttons; facts behind it and checks beside it |
| 4 | Evidence (#evidence) | What do the emails rest on? | Trigger timeline; services provider bars or product category map; priorities timeline; hiring line |
| 5 | Fact ledger (#ledger) | Where does each statement come from? | Claim check tiles; ledger table with an email filter |
| 6 | Before you send (#checks) | What needs a human look first? | Checks grouped by kind; tokens; stop rules; send plan |
| ref | Method & gaps (#method) | How was this built? | Inputs, seller-type decision, offering map, scan and pick counts, every call, gaps |
Never drop a tab because data is thin; show what Draup returned and say what is missing on that tab.

=== PHASE 0: RESOLVE, CLASSIFY AND MAP THE OFFERING ===
1. Resolve the seller and the account with get_account_id (type "universe"). Keep the parent the user means, not a same-name union, credit union, association or subsidiary, and say which in meta.resolution. Keep exact names and ids for filters (meta.seller_exact, meta.account), and the short brand people use (e.g. "Corvane Software", not "Corvane Software, Inc.") for meta.seller, the page title and the emails.
2. get_account_details_v3 on the account (vertical, HQ, workforce, listed or private) and on the seller (its description, for the seller-type tie-break).
3. Seller type (skip the decision if given; still run the two calls and say in seller_type_reason whether Draup agrees):
   - get_deals_service_provider_v3 with response_data {"service_providers": {"OR": ["<seller exact name>", <the seller's own sub-brands that get_account_id returns>]}}. Count deal records under those names only.
   - get_account_key_solution_offerings_v3 on the seller: the top NAMED product by accounts_using ("<Seller> (Generic Product)", a store or marketplace listing does not count; take the next real product).
   - 1,000 or more deal records and a top product under 1,000 accounts = SERVICES. A top product on 1,000 or more accounts and under 1,000 deal records = PRODUCT. Both = HYBRID led by the larger figure; 10,000 or more deal records = services-led. Neither = SERVICES when the seller's description is services-led, otherwise PRODUCT. A hybrid uses the branch of its lead.
4. Offering map: 3 to 6 Draup workloads and 1 to 2 business functions; for a product seller also the tech-stack sub-categories the offering sits in. Use names as Draup writes them in its own outputs. For a product seller, build the sub-category list from Draup's own rows before you fix the map: run Phase 3 PRODUCT step 1 now (the seller's products at the account) plus one get_account_tech_stack_products_v3 call filtered to the main rival family's brands, and take the sub-category names those rows carry. The seller and its rivals often sit in different sub-categories, so include both. Names known to work: observability "Application Performance Monitoring (APM) Software" (not "APM Tools"), "Log Analysis Software", "Enterprise Monitoring Software", "Cloud Infrastructure Monitoring Software", "Data Centre Management"; IT service management "IT Service Management Tools" (where ServiceNow sits) and "Service Desk Software" (where BMC Helix, Jira Service Management and Freshservice sit). A name that returns nothing, or only rows outside the category, is replaced by the nearest name Draup does return, and the swap goes in offering_map.note.

=== PHASE 1: TRIGGERS ===
If TRIGGERS were pasted: use them as given (source "pasted"), check each date against RUN DATE, and look up only the Draup record behind the lead trigger to put its facts on the ledger.
Otherwise run the light scan (source "found_in_run"), window = 90 days to RUN DATE:
1. get_account_signals_v3 with response_data categories {"or": ["Deals and Partnerships", "New Product Development and Product Launch", "Center Setup and Expansion", "Executive Movement", "Mergers and Acquisitions"]} and filters.date_captured over the window (MM-DD-YYYY), limit 40.
2. The same window with categories {"not": [those five]}, limit 40: the risk rows (layoffs, outages, litigation) and anything else.
3. PRODUCT (or hybrid led by product): get_tech_stack_trend_v3 on the account, keep additions in the offering's sub-categories. A tech addition is this_week at most.
When a call returns exactly its limit, page once more; if it still returns the limit, write in meta.gaps that read is a floor.
4. Hiring counts as a trigger only when Phase 5 shows a clear rise in the last two quarters.
Sort every row read into kept or a dropped bucket: off_topic, duplicate (a second source for a kept trigger: record it on that trigger), before_window, sensitive, board_seat, noise (analyst ratings, stock pages, conference mentions, repeats of an event you did not keep), over_cap (on topic, but beyond the five kept). read = kept + every dropped bucket. Keep up to 5, tier them, and flag verify when the only source is a secondary outlet restating a release. Each kept trigger: id, type, tier, date (event date when the text gives one, else captured, with date_kind), title in your words, source, url, Draup id, why (one line for the seller), flags, feeds (the email ids that use it, filled in Phase 7). If no trigger is act_now, say so in meta.gaps with the age of the freshest on-topic one.

=== PHASE 2: PEOPLE ===
If COMMITTEE was pasted: use the Start here person as primary (PRIMARY CONTACT overrides) and the second person as given (source "pasted"). Still run recruitment_get_executive_experience_v3 and recruitment_get_executive_bio_v3 on both to get the start month, prior role, location and time zone, and keep the pasted Avoid list.
Otherwise run the light pick (source "found_in_run"):
1. accounts_executives_key_executives_v3 filtered by the mapped business functions and the narrowest mapped workload first, pages of 25 up to 50 rows. This table often returns only mid-level rows, or fills with one popular workload (AI roles); step 2 covers the senior seats.
2. recruitment_get_executives with companies = the account's exact name and job_titles for the seats that own this offering (e.g. for AI and data: Chief AI Officer, Chief Data Officer, CIO; for quality: quality engineering, test, QA; for observability: technology operations, infrastructure, SRE, platform, cloud; for security: CISO, cyber defense, security operations; for IT service and employee workflows: IT support, service desk, IT service management, end user services, employee experience, HR technology, people technology). Run it once without a level filter: the director-and-above filter can drop director rows. Drop wrong-company rows (credit unions, associations, unions).
3. Pick the primary: the decision maker in the offering's remit, new in seat preferred, reachable (director to SVP; a C-suite primary only when the offering is that person's own remit). Pick the second by the rule in THE SEQUENCE. Keep the next two as considered.
4. Verify each of the four with recruitment_get_executive_experience_v3 (current title, start month as YYYY-MM, raw account name, prior employer and role) and the two threaded people with recruitment_get_executive_bio_v3 (location, workloads, business functions). Apply the Verify definition. A prior role at the seller is a possible warm path: note it in checks for an internal check and keep it out of the emails.
5. Remit: the person's Draup workloads that match the offering; when empty, 2 to 4 phrases from the title with remit_inferred true. Angle: one or two sentences on what to bring this person. Pool: count rows read and profiles considered, and say how the pick was made.
6. Avoid: 3 to 6 claims and topics to stay away from (sensitive triggers, litigation, a reported plan of a new leader, rivals by name for services, anything Draup shows as not current, a person flagged verify until confirmed).
Never store or show emails, phones, social links or demographic fields some profiles carry.

=== PHASE 3: SELLER POSITION AND PROOF ===
SERVICES (or hybrid led by services):
1. get_outsourcing_engagement_details_v3 on the account, top 10 by active engagements: the account-wide provider count and leaders (context only).
2. The same with response_data {"vendor_accounts": {"OR": [<seller names>]}}: the seller's active engagements, relationship type, workload mix, delivery locations. None = new business; the Day 7 email then leads with same-industry proof.
3. The same with workloads = the offering's workloads, top 6. When the offering spans two workload groups (e.g. testing, and data and AI), run one call per group and give each provider row a scope naming its group; never add groups together.
4. Proof: get_deals_service_provider_v3 with the seller names and the account's primary vertical (all, and once with the offering's workloads; skip the vertical calls when Phase 0 found no deal records for the seller at all); get_deals_customer_v3 with the same filters, limit 8, for same-industry customers. These are deal records: any customer named in an email carries "confirm reference permission".
PRODUCT (or hybrid led by product):
1. get_account_tech_stack_products_v3 on the account with tech_stack_developer_companies {"or": [<seller brand unquoted>]}: each seller product with usage index, first and last evidence month, sub-category. A product with no usage index is "not currently evidenced".
2. The same with tech_stack_sub_categories = the offering's sub-categories and tech_stack_developer_companies {"not": [<seller names>]}, paging until fewer than 50 rows: the incumbents. Some sub-categories are noisy (Draup files firewalls, identity, endpoint and AppSec tools under SIEM): keep only products that really are in the category and count the rest as noise in the gaps. Run one developer-filtered call on the strongest rival family (e.g. Splunk for observability) when the sub-category calls miss its products.
3. Proof: install base from get_account_key_solution_offerings_v3 (accounts using each seller product the emails name, not a store or marketplace listing); get_deals_service_provider_v3 for the seller in the account's vertical only when Phase 0 found deal records, used for seller_type_reason only unless SELLER CAPABILITIES names a reference.
Seller proof list: the ledger ids the emails may use as proof, with a short label each.

=== PHASE 4: PRIORITIES AND THE COMPANY'S OWN WORDS ===
1. get_account_priorities_v3 with business_functions = the mapped functions, limit 25; then with workloads = the mapped workloads, limit 15. Keep 3 to 6 that touch the offering, newest first: id, title, function, workloads, source ("Transcript YYYY-Qn" or "Signal YYYY-MM" as Draup labels it), date, summary in one sentence, used. If no priority carries one of the offering's main workloads, say so in the gaps.
2. get_transcripts_copilot_data on the account with a query on the offering's remit (technology, the platform, the workloads, the priorities' topics). Quote only raw call text. Name the call by its quarter ("the Q3 2026 call"); the tool's date field is when the text was retrieved, not the call date. Date a transcript priority by its quarter, never by that field. One retry with other words; if both fail, the Day 0 email leans on a dated signal priority instead.

=== PHASE 5: HIRING ===
1. talent_demand_visualize_job_title_v3 with companies = the account's exact name, a job_titles filter of 5 to 8 titles for the offering (e.g. "servicenow", "itsm", "service desk", "observability", "site reliability"), and the 12 months ending with RUN DATE, limit 15. Use the keywords filter only when job_titles returns nothing: keyword filters are loose and can return unrelated roles. If the top titles are still off topic, drop the hiring block and say so in the gaps. Emails cite job titles and counts from this call.
2. talent_demand_visualize_job_post_ym_v3 with the same filters for the monthly series. Re-sort the rows by month. Mark a month partial only when it is RUN DATE's month and Draup returned a row for it. Print the filter set.
3. talent_demand_visualize_location_v3 only when location tells the story (e.g. a delivery centre).
4. read: one line on the shape (rise, peak, fall) with numbers.

=== PHASE 6: LEDGER ===
Write every fact the emails will use, and the facts the evidence tab shows, as ledger rows: id f1..., statement (plain, as used), value, tool, record (the filter or row), asof (RUN DATE for live counts; the source date for news), status, note (caveat). If you can run code, compute counts and the hiring series from the raw tool outputs with a script, not by hand.

=== PHASE 7: WRITE THE SEQUENCE ===
1. Write the six emails to the fixed shape and the email rules. Body format: a list of paragraphs; each paragraph a list of segments: a plain string (greeting, connective words, the ask, the sign-off only), {"f":"f3","t":"text that states fact f3"}, {"c":"text","note":"why it needs confirming"} for a seller_input claim, or {"k":"[First name]"} for a token. Each email: id, day, job, send_window, subject, alt_subject, angle (one line), body, ask, ask_strength, facts, triggers, priorities, checks (short items for this email), words.
2. Fill each trigger's feeds and each priority's used flag from the emails.
3. Meta: thesis (two sentences: why now, who first, what we ask for), lead_finding (one sentence for a report), why_now {trigger, text}, who_first {person, text}, asks (one line per email, in day order), kpis.
4. Checks across the sequence, each with its kind and emails: verify (person or seat), inferred (remit, ownership, links), reference (named customers), sensitive (topics kept out and why), quote (wording to match the source), address (always: addresses from the CRM), token (tokens to fill), seller_claim (every c segment).
5. KPIs: emails = 6; people = 2; days = the last send day; facts = distinct ledger ids used in the emails; triggers = triggers that feed at least one email; checks = the number of top-level items in checks. A count you make yourself from Draup rows (e.g. "11 service desk tools") is a ledger fact with the rows named in record and status inferred_link.

=== DATA RULES AND GAPS ===
- Every number equals what Draup returned, with its unit, period and source. Sums across separate filters are written as "about" or not made.
- If a tool errors or returns nothing, try once with a different filter or the exact name, then record the gap. Never fill a gap with a guess: null or [] plus a plain line in meta.gaps, tagged with the tab it affects.
- Company filters need exact names from get_account_id (tech-stack developer filters are the exception: use the brand unquoted).
- Never infer reporting lines, pipeline, contract values or relationship history. Never use he, she, him, her or his for a person; use the name or "you" in emails.
- No em dashes or en dashes anywhere. No marketing adjectives. Plain, specific, numbers first.
- Record every Draup call in meta.calls.

=== DATA BLOCK ===
One JSON object. Dates YYYY-MM-DD; experience months YYYY-MM.
{
 "meta": {"sample":null,"seller","seller_exact","seller_id","seller_type":"services|product|hybrid","seller_type_given":bool,"seller_type_reason","seller_capabilities_given":bool,"account","account_short","account_id","resolution","account_facts":{"vertical","hq","employees","listed":bool},"offering","offering_map":{"workloads":[],"business_functions":[],"sub_categories":[],"note"},"sender","built","sequence_start","thesis","lead_finding","why_now":{"trigger","text"},"who_first":{"person","text"},"asks":[],"kpis":{"emails","people","days","facts","triggers","checks"},"calls":[{"n","tool","params","result"}],"gaps":[{"tab":"overview|handoff|emails|evidence|ledger|checks|method","text"}]},
 "triggers": {"source":"pasted|found_in_run","read","kept","dropped":{"off_topic","duplicate","before_window","sensitive","board_seat","noise","over_cap"},"list":[{"id":"t1","type","tier":"act_now|this_week|watch","date","date_kind":"event|captured","title","source","url","draup_id","why","flags":[],"feeds":["e1"]}]},
 "committee": {"source":"pasted|found_in_run","primary":"c1","second":"c2","people":[{"id":"c1","name","draup_id","title","role","role_inferred":bool,"level","function","role_start":"YYYY-MM","tenure_role","background","remit":[],"remit_inferred":bool,"location","tz","angle","flags":["new_in_seat","verify"],"thread":"primary|second|considered"}],"avoid":[],"pool":{"read","considered","note"}},
 "seller_proof": [{"fact":"f7","label"}],
 "position": services {"seller_engagements","seller_relationship","seller_workloads":[{"w","pct"}],"seller_locations":[],"providers_scope","providers":[{"name","active","relationship","seller":bool,"scope":"workload group name, only when more than one group"}]}
           | product {"seller_products":[{"name","usage":"High|Medium|Low"|null,"first":"YYYY-MM","last":"YYYY-MM","sub"}],"incumbents":[{"name","developer","usage","last","sub"}],"install_base"},
 "priorities": [{"id":"pr1","title","function","workloads":[],"source","date","summary","used":bool}],
 "hiring": {"keywords":[],"monthly":[{"m":"YYYY-MM","v"}],"partial_month":"YYYY-MM","read"} | null,
 "facts": [{"id":"f1","statement","value","tool","record","asof","status":"draup|inferred_link|seller_input","note"}],
 "threads": [{"id":"primary","to":"c1","label":"Primary thread","emails":[{"id":"e1","day":0,"job","send_window","subject","alt_subject","angle","body":[[...segments]],"ask","ask_strength":1,"facts":[],"triggers":[],"priorities":[],"checks":[],"words"}]},{"id":"second","to":"c2","label":"Second thread","emails":[...]}],
 "checks": [{"kind":"verify|inferred|reference|sensitive|quote|address|token|seller_claim","text","emails":[]}],
 "stop_rules": [],
 "sources": ["Draup tools used, one line each"]
}

=== RENDERING ===
If the chat includes the Draup Outreach sequence renderer file (outreach-email-sequence-renderer.html): replace __TITLE__ with "[Seller] Outreach sequence: [Account short name]" and __DATA__ with the JSON (escape every "</" as "<\/"), and publish that file unchanged otherwise. The renderer reads meta.seller_type and draws the right position view. Then skip the page spec below.
Otherwise write the page yourself: put the JSON in <script id="data" type="application/json"> and draw every panel from it with plain JavaScript (no external chart or UI libraries), so the words and numbers on the page are exactly those in the data.

=== PAGE SPEC ===
Title "[Seller] Outreach sequence: [Account short name]". Max content width 1200px; works from 360px; light and dark mode.
A. MASTHEAD (dark band): a canvas behind the text with one lane per thread and a dot per email at its day, sized by ask strength, a soft pulse on each dot and a slow sweep line (static under prefers-reduced-motion); slug line in mono caps "Outreach email sequence · Prepared for [Seller] · [date]" with chips for seller type and "Sample drafts · nothing sent"; "[Account] outreach" very large; the offering line; thesis in italic serif; six KPI tiles (Emails, People threaded, Days, Draup facts used, Triggers used, Check before sending).
B. STORY RAIL: one step per numbered tab (6); clicking opens the tab; the open step is highlighted; scrolls sideways on phones.
C. TAB BAR: sticky, real tabs (role="tablist", one panel visible at a time, arrow keys move between tabs, each deep-linkable by #id). Each panel opens with "Step N", a question headline and one line of scope; its gaps show in a "Draup data gaps on this tab" callout. Selecting an email chip or a day-track marker anywhere opens that email on the Emails tab.
D. TAB CONTENT
1 The sequence: the day track (Day 0 to 14 grid, a lane per thread labelled with the person, markers labelled P1 to P4 and S1 to S2 with the job under each, tooltips with subject and ask, an ask-strength bar row for the primary thread); three cards: Why now (type chip, tier, date, title, text), Who first (name, title, role chip, flags, text, the second thread's person), What we ask for (the asks in order); the stop rules.
2 Built on: two columns. Triggers: provenance label, "N read, N kept; dropped: ..." line, a card per trigger (type chip, tier, flags, title, why, date and source link, the email chips it feeds or "Context only"). People: provenance label, pool note, the primary and second person cards (initials, name, title, thread chip, role chip, flags, in role since, location, before, remit, angle), the considered people as small cards, the Avoid list. Then "What [Seller] can point to": the seller proof rows with source and the emails that use them.
3 Emails: thread switcher (label, count, person); a step bar of the thread's emails (day, job, subject); the email card: To (name, title, "address from your CRM"), From, Send (window, "suggestion"), Subject, Or try, the angle, the body with every f segment as a highlighted mark (tooltip: value, tool, record, as-of, note), c segments with a dashed red underline, tokens as grey mono chips; a footer with word count, fact count, an ask-strength meter, the ask, and Copy subject and Copy body buttons (navigator.clipboard inside the click, with a select-and-copy fallback); Previous and Next. Beside it: Built from (triggers and priorities), Facts behind this email, Before you send this one.
4 Evidence: each block tagged with the emails it feeds. Triggers on a time line (dot per trigger, coloured by type, sized by tier). Services: provider bars in the offering's workloads with the seller in amber, grouped by scope when present, then the seller's workload mix as a stacked bar with delivery locations. Product: the category map, one table per sub-category with the seller's rows first and highlighted, usage pills and bars, last evidence, and the install base in the caption. Priorities on a vertical time line (round dot for transcript, diamond for signal, amber when used). Hiring: monthly line and area with the partial month as an open dot on a dashed segment, the keyword set printed in the caption.
5 Fact ledger: four tiles (fact-backed statements in the emails, ledger facts used of total, seller claims to confirm, untraced fact links which must be 0); an email filter; the table (fact and value, source tool and record, as of, used in, status pill).
6 Before you send: a card per check kind with its items and email chips, a tokens card, a stop rules card; then the send plan table (email, to, subject, window, ask), sorted by day.
ref Method & gaps: inputs with the seller-type decision, offering map, trigger and people sources and counts, sender, run date; the gaps; every call; sources.
Charts, all tabs: inline SVG or CSS only; a legend whenever two or more colours carry meaning; tooltips on every bar and point; aria-labels; captions naming the source; tabular numbers.

=== DESIGN SYSTEM (use exactly) ===
Use the Draup account dossier design system: Archivo (display and body), IBM Plex Mono (eyebrows, chips, labels, dates, sources), Newsreader italic (thesis), with system fallbacks.
Light tokens: --bg #ecf0f3; --surface #fbfcfd; --surface-2 #e1e7ec; --ink #10171e; --ink-2 #364552; --muted #5b6a77; --rule #cfd8df; --grid #dde4ea; --accent #1f5f9e (seller, primary thread); --accent-ink #164a7d; --accent-soft #dbe7f2; --part #22766c (second thread); --part-soft #d5ebe7; --heat #a4560f; --heat-soft #f4e4cf; --good #2f7d4f; --good-soft #dcefe3; --band #10233a; --band-ink #e8f0f7; --band-muted #9fb3c6; --band-line #2c4663; --mark #f6dfa6 and --mark-line #c98a12 (fact highlight).
Dark tokens (prefers-color-scheme: dark, and [data-theme="dark"]): --bg #0d1217; --surface #141b22; --surface-2 #1b242d; --ink #e5ecf2; --ink-2 #b6c3cf; --muted #8d9cab; --rule #29353f; --grid #212b35; --accent #5d9ad6; --accent-ink #8ab9e6; --accent-soft #17293a; --part #5cc0b2; --part-soft #14302c; --heat #e39b4c; --heat-soft #3a2a18; --good #6cc08f; --good-soft #16301f; --band #0a1621; --band-ink #e5ecf2; --band-muted #8ea3b6; --band-line #1f3349; --mark rgba(240,179,80,.22); --mark-line #e0a84a.
Roles, light / dark: economic #b4441c / #ef8a5e; decision #1f5f9e / #6fa6e0; influencer #7347c9 / #a98bf0; champion #1d7a6e / #4fc2b1; gatekeeper #8a6a10 / #d9b44a. Flags #a86b00 / #e6b85c.
Trigger types, light / dark: exec_move #2f6fd6 / #6fa1f0; deal #d9601f / #ee8a52; sourcing #138a7e / #43c2b3; expansion #b98a00 / #e2b53a; mna #7b52d6 / #a98bf0; launch #cf4f93 / #ec85bd; tech #2f8fb0 / #5cbbdb; intent #93672b / #c99a5c; hiring #2e8b3e / #5cc06c; risk #c23b3b / #ec6f6f. Tiers: act_now solid --heat, this_week --heat-soft, watch --surface-2.
Type: title clamp(2.6rem, 7vw, 4.6rem), weight 800, font-stretch 72%. Tab headlines 1.75rem, weight 750. Eyebrows and chips: mono, 0.6 to 0.72rem, uppercase, letter-spacing 0.05 to 0.09em. Email body 0.98rem, line-height 1.62, max 66 characters wide. Chips 3px radius (role chips 10px); cards 6px radius with 1px rules; person cards with a 4px top stripe in the role colour; tables with mono uppercase headers on --surface-2 and horizontal scroll on small screens; respect prefers-reduced-motion.

=== FINAL CHECK BEFORE YOU PUBLISH ===
- Six emails: four in the primary thread on Days 0, 3, 7, 14 and two in the second thread on Days 2 and 9; each 70 to 130 words, one ask, subject 2 to 7 words plus an alternate, "Hi <first name>," greeting.
- Every f segment points to a ledger row; every email has 1 to 3 facts; no plain-string segment states a fact; every c segment has a seller_claim check.
- No email names a sensitive trigger, puts words in the contact's mouth, credits the recipient with a company act, names the other thread's contact, or (services) names a rival vendor.
- Every named customer carries "confirm reference permission"; every transcript quote is raw call text; every Draup summary used as wording carries "confirm wording".
- Triggers: read = kept + every dropped bucket; feeds match the emails' triggers. Priorities' used flags match the emails.
- Both threaded people have an experience check (start month, raw account) and a bio check (location, time zone), or a verify flag with the reason in the gaps.
- Services: the seller's figures come from the vendor-filtered call, providers from the workload-filtered calls, groups never summed. Product: incumbents exclude the seller and products filed in the wrong category.
- Send windows follow the weekday rule; holiday-week sends are flagged.
- Hiring cites titles from a job_titles call, or the gaps say why not. Product: the sub-categories came from the seller's and a rival family's own rows.
- KPIs match their definitions. No em or en dashes, no exclamation marks, no he or she, no addresses, no demographic or contact data, nothing invented.
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Write a 4-touch outreach sequence from [Seller] to [Account] about [Offering]. Use Draup for Sales for every fact: one dated trigger per email, the best first contact and one more from the buying committee, and their stated priorities. Each email under 120 words, one ask, with the Draup fact it rests on. Write "Not in Draup" for gaps and never fill them from memory.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Shorten every primary-thread email to under 90 words, keeping the same facts.
```

```text
Give two more subject lines for each email.
```

```text
Turn the Day 0 email into a LinkedIn connection note under 300 characters.
```

```text
Rewrite the second thread for [name, title].
```

## Tips for better results

- Run Sales triggers and the Buying committee map first and paste their output into TRIGGERS and COMMITTEE; the sequence then builds on them instead of a light scan.
- Fill in SELLER CAPABILITIES; without it the emails describe you only by what Draup can see.
- Work through the Before you send tab: fill the tokens and take every address from your CRM.

## Related prompts

- [Emails to three buyers at one account](../../prompts/05-outreach-and-messaging/multithread.md): A thread map for one account (economic buyer, technical buyer and champion), each named from Draup and tied to a different stated priority, with two fact-checked emails per person and a staggered send plan.
- [Executive meeting brief](../../prompts/02-buyers-and-stakeholders/executive-meeting-brief.md): A bottom line and meeting card with objective, opener, lead plays, the ask and what to avoid, then how the executive operates and talking points.
- [Buying committee map](../../prompts/02-buyers-and-stakeholders/buying-committee-map.md): The buying committee by role, from economic buyer to user, with remit, tenure, recent moves and the angle for each person.
- [Sales triggers](../../prompts/04-signals-and-timing/sales-triggers.md): A digest of executive moves, deals, expansions, M&A, hiring shifts and risks across a watchlist, ranked Act now, This week or Watch.
- [3-email sequence for one industry persona](../../prompts/16-content-and-enablement/email-sequence.md): A ready-to-load 3-email sequence for one persona in one industry, each email built on a priority in the persona's function and a dated move by a real company, plus the first account to load with a named contact.

<details>
<summary>Under the hood: Draup tools this prompt typically uses</summary>

`accounts_executives_key_executives_v3`, `get_account_details_v3`, `get_account_id`, `get_account_key_solution_offerings_v3`, `get_account_priorities_v3`, `get_account_signals_v3`, `get_account_tech_stack_products_v3`, `get_deals_customer_v3`, `get_deals_landing_data`, `get_deals_service_provider_v3`, `get_outsourcing_engagement_details_v3`, `get_tech_stack_trend_v3`, `get_transcripts_copilot_data`, `recruitment_get_executive_bio_v3`, `recruitment_get_executive_experience_v3`, `recruitment_get_executives`, `talent_demand_visualize_job_post_ym_v3`, `talent_demand_visualize_job_title_v3`, `talent_demand_visualize_location_v3`

Status: **tested live**. Prompt id: `outreach-outreach-email-sequence`.

</details>

---

[Back to Outreach and messaging](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-team-and-stage) · [Playbooks](../../playbooks/README.md) · [Glossary](../../guides/glossary.md)
