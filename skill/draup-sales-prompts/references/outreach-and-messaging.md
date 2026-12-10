# Outreach and messaging

Research-backed emails, call scripts, LinkedIn notes and briefing notes, each grounded in dated Draup facts.

## Outreach email sequence

- **id:** `outreach-outreach-email-sequence`
- **What you get:** Six emails in two threads over 14 days, to the person to start with and a second committee member, every fact traced in a fact ledger.
- **Use it when:** What should we say to get the meeting? Ready-to-edit emails grounded in real account facts, so first touches read as researched, not templated.
- **Team and stage:** Sales › Prospecting; Marketing › Campaigns & events
- **Format:** Interactive page (Claude with artifacts)
- **Best for:** Account Executive, SDR / BDR, Presales & Solutions, Services, SI & Staffing Seller, Marketing & ABM
- **Time:** 30–45 Draup calls
- **Inputs:** fill in the INPUTS block at the top of the prompt.

### Detailed prompt (interactive page)

Run this in Claude with artifacts turned on, or where you can save a self-contained .html file. Otherwise use the chat version or the quick version.

````text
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
````

### Quick version

```text
Write a 4-touch outreach sequence from [Seller] to [Account] about [Offering]. Use Draup for Sales for every fact: one dated trigger per email, the best first contact and one more from the buying committee, and their stated priorities. Each email under 120 words, one ask, with the Draup fact it rests on. Write "Not in Draup" for gaps and never fill them from memory.
```

### Follow-ups

- Shorten every primary-thread email to under 90 words, keeping the same facts.
- Give two more subject lines for each email.
- Turn the Day 0 email into a LinkedIn connection note under 300 characters.
- Rewrite the second thread for [name, title].

### Tips

- Run Sales triggers and the Buying committee map first and paste their output into TRIGGERS and COMMITTEE; the sequence then builds on them instead of a light scan.
- Fill in SELLER CAPABILITIES; without it the emails describe you only by what Draup can see.
- Work through the Before you send tab: fill the tokens and take every address from your CRM.

## Email a newly appointed executive

- **id:** `outreach-new-executive`
- **What you get:** The newest senior appointments in your area at one account, checked against a second source, the stated priority that fits the new remit, and a 90-word first-90-days email plus a short follow-up.
- **Use it when:** A leader has just been appointed or promoted at a target account and you want to be the useful email in a crowded inbox, not another congratulations note.
- **Team and stage:** Sales › Prospecting; AM & CS › Account health
- **Format:** Chat answer (any AI)
- **Best for:** Account Executive, SDR / BDR, Account & Customer Success Manager
- **Time:** 2–4 min
- **Inputs:** Company (e.g. margiestravel.com); Function or area (e.g. Sales & Marketing); What I sell (e.g. loyalty personalisation software); Executive (optional) (e.g. the new head of loyalty); Proof point (optional) (e.g. lifted repeat bookings for Contoso Retail)

### Detailed prompt

```text
Act as my outbound copywriter for executive transitions. Use Draup for Sales for every fact. Don't use outside knowledge unless I ask, and label it if you do.

INPUTS (edit these)
- Company: [website, e.g. margiestravel.com]
- Function or area: [e.g. Sales & Marketing]
- What I sell: [one line, e.g. loyalty personalisation software — skip if you ran the start-here prompt]
- Executive (optional): [name or role, e.g. the new head of loyalty]
- Proof point (optional): [e.g. lifted repeat bookings for Contoso Retail]

STEPS
1. Find [Company] by website and confirm the parent, not a subsidiary, brand or sister company. If it doesn't resolve, retry once by name; show the match and score. Use Draup's exact name.
2. Pull 6 months of executive-movement news, newest first, 15 items. Keep corporate VP-and-above appointments in or near [Function]; drop single-site appointments (one hotel, store or plant) and board seats. Fact-check each name, title and start date. If I named an executive, find them first.
3. Pull key executives in [Function], 10 per page, up to 2 pages; flag anyone under 12 months in title as "new in role". If an appointee has no profile, say "profile not found" and rely on the announcement.
4. Rank up to 5 candidates by recency, seniority, fit and fact check; pick one.
5. Pull up to 8 [Function] priorities, newest quarter first, and choose the one closest to the new remit.

OUTPUT
- Bottom line: 2 sentences — the answer and what it means for [What I sell].
- Recommended next step: who (name and full title), what to do and why now (one dated fact); if neither, say so and name the title to look for.
- "Check before sending" (directly above the copy): single-source or disputed facts the copy leans on and any "verify" profile, with what to check; or "none".
- Email: subject (6 words max), body (90 words max): the announced remit, no congratulation clichés; the priority as a question about their first 90 days; one concrete offer; a 20-minute ask. [Proof point] only if given.
- Follow-up (day 5): 50 words max, a second fact, same ask.
- Table "New leaders" (up to 5, newest first): Date | Name | New title | Fact check | Source.
- Detail: the angle (person and priority in Draup's words, source, quarter); Gaps (to ask in discovery).

RULES
- Reference only what was announced (role, remit, start date); never time in role or career history.
- No qualifying appointment in 6 months: say so in the Bottom line's first sentence, then write to the best "new in role" profile on a priority, labelled "Built on a priority, not an announcement". Never imply newness or stretch older moves.
- Copy: one ask; no flattery, "I noticed", hype, exclamation marks or fiscal quarters; pose links to their plans as questions; cite only public sources, never Draup or how you found them.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Date every fact. If Draup has no data, write "Not in Draup"; never fill gaps from memory. If a name returns nothing, retry once with Draup's spelling and say which worked.
- News: [Company] must be the actor; drop look-alikes, sister companies, passing mentions and re-dated stories. Give source and headline.
- Fact check: tag each fact Confirmed (company announcement, filing or 2+ sources), Single source or Conflicting; keep single-source numbers and disputed names or dates out of copy.
- Quarter and year labels follow the company's fiscal calendar and can run ahead of the calendar year; say so when they do.
- If [Company] sells technology or services, drop priorities, news and hiring about its own products before choosing an angle.
- People (professional information only): check each full title against the function; flag subsidiary or branch staff and mark any C-level profile whose tenure or past employers don't fit the parent "verify" (kept out of copy). Never show or use the demographic fields (gender, ethnicity, age), emails, phones or social links some profiles carry.
- Phone-first: bottom line, next step and copy first; at most 2 tables (5 columns, 10 rows); the rest under "Detail". About 420 words including tables.
```

### Quick version

```text
Bottom line and next step first. Find the newest VP-and-above appointment in [Function or area] at [Company] in 6 months, fact-check it, match a priority, and write a 90-word email and follow-up. None? Say so, then write on a priority.
```

### Follow-ups

- Write a version for the new leader's own boss, tied to a different priority.
- Draft a LinkedIn connection note under 300 characters for the same person.
- Who else joined [Company] in [Function] in the last 6 months? Show the next 5.
- Find a second source for the appointment so I can name the start date.

### Tips

- Big brands announce many site-level appointments (hotel or store managers). Naming a corporate function such as Sales & Marketing keeps those out.
- If the new leader isn't in Draup's executive list yet, the announcement alone is enough; leadership data can lag about 3 months.
- If two outlets disagree on a title or start date, the email leaves it out and the check line tells you what to confirm.

## Email after a funding or investment

- **id:** `outreach-funding`
- **What you get:** A dated, fact-checked read of the account's latest raise or announced investment, where the money is going by function, and a 100-word email plus a LinkedIn note that ties it to one priority.
- **Use it when:** An account has just raised money or announced a big investment plan (new region, plant, capital programme) and budgets are being set.
- **Team and stage:** Sales › Prospecting; Marketing › Campaigns & events
- **Format:** Chat answer (any AI)
- **Best for:** Account Executive, SDR / BDR, Marketing & ABM
- **Time:** 2–4 min
- **Inputs:** Company (e.g. relecloud.com); Persona (e.g. VP Engineering); What I sell (e.g. cloud cost management software); Proof point (optional) (e.g. cut cloud spend for Fabrikam Foods)

### Detailed prompt

```text
Act as my outbound copywriter for growth-stage and investing accounts. Use Draup for Sales for every fact. Don't use outside knowledge unless I ask, and label it if you do.

INPUTS (edit these)
- Company: [website, e.g. relecloud.com]
- Persona: [reader, e.g. VP Engineering]
- What I sell: [one line, e.g. cloud cost management software — skip if you ran the start-here prompt]
- Proof point (optional): [e.g. cut cloud spend for Fabrikam Foods]

STEPS
1. Find [Company] by website and confirm the parent, not a subsidiary, brand or sister company. If it doesn't resolve, retry once by name; show the match and score. Use Draup's exact name. Note public or private.
2. Pull funding history: the last 3 rounds (date, USD millions, type, lead investors), or say it has none.
3. Pull 6 months of fundraise-and-investment news, newest first, 10 items. Sort each: Raised, Committed (announced spending), Reported (talks) or Invested in others. Fact-check each amount.
4. Pull 12 months of job postings by function: top 6 with trend, last 5 full months vs the 5 before.
5. Pull up to 6 priorities in [Persona]'s function, newest quarter first, and link the newest Raised or Committed event to the hiring and best-fit priority.
6. Pull the top 3 executives in [Persona]'s function and pick the likeliest contact.

OUTPUT
- Bottom line: 2 sentences — the answer and what it means for [What I sell].
- Recommended next step: who (name and full title), what to do and why now (one dated fact); if neither, say so and name the title to look for.
- "Check before sending" (directly above the copy): single-source or disputed facts the copy leans on and any "verify" profile, with what to check; or "none".
- Email: subject (6 words max), body (100 words max): the event and its date in one clause; the stated use; a question linking it to [Persona]'s priority; one concrete offer; one ask. [Proof point] only if given.
- LinkedIn note: 280 characters max.
- Table "Money events" (newest first): Date | Type | Amount | Stated use | Fact check.
- Table "Where it is going" (top 6): Function | Postings (12 months) | Last 5 vs prior 5 | Trend.
- Detail: sources and lead investors; invested-in-others items, one line each; linked priority (source, quarter); Gaps (to ask in discovery).

RULES
- Never congratulate or mention valuation; quote an amount only if Confirmed, as the source states it.
- Reported or in-talks items aren't closed: never write them as done; prefer a closed event for the hook. If the only events are investments in other companies, write from hiring and priority instead.
- Copy: one ask; no flattery, "I noticed", hype, exclamation marks or fiscal quarters; pose links to their plans as questions; cite only public sources, never Draup or how you found them.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Date every fact. If Draup has no data, write "Not in Draup"; never fill gaps from memory. If a name returns nothing, retry once with Draup's spelling and say which worked.
- News: [Company] must be the actor; drop stock chatter, charity, sponsorships, awards, political commentary, passing mentions, look-alikes, sister companies and re-dated stories; keep incidents or regulatory items bearing on What I sell. Give source and headline.
- Fact check: tag each fact Confirmed (company announcement, filing or 2+ sources), Single source or Conflicting; keep single-source numbers and disputed names or dates out of copy.
- Quarter and year labels follow the company's fiscal calendar and can run ahead of the calendar year; say so when they do.
- If [Company] sells technology or services, drop priorities, news and hiring about its own products before choosing an angle.
- People (professional information only): check each full title against the function; flag subsidiary or branch staff and mark any C-level profile whose tenure or past employers don't fit the parent "verify" (kept out of copy). Never show or use the demographic fields (gender, ethnicity, age), emails, phones or social links some profiles carry.
- Phone-first: bottom line, next step and copy first; at most 2 tables (5 columns, 10 rows); the rest under "Detail". About 420 words including tables.
```

### Quick version

```text
Bottom line and next step first (a named reader, a dated event). List [Company]'s funding and investment news from 6 months, fact-check the amounts, show where hiring is rising, and write a 100-word email to a [Persona].
```

### Follow-ups

- Write the same email for the CFO, focused on spending the new money with control.
- Which metros are getting the new hiring? Show the top 5 with postings.
- Draft a second touch for day 6 that uses the hiring trend instead of the funding.
- Find a second source for the amount so I can quote it.

### Tips

- The strongest hook is often the stated use of funds (a new region or team), not the amount.
- Corporate venture arms make many investments in other companies; those rarely mean the account itself has new budget.
- Amounts reported by one outlet, or reported differently by two, stay out of the email until you confirm them.

## Email after an acquisition

- **id:** `outreach-acquisition`
- **What you get:** The account's recent deals sorted by type and status and fact-checked, the integration work it has described in its own words, and a 100-word email to a named reader aimed at that integration problem.
- **Use it when:** An account has just closed or announced an acquisition and you want to reach the people who now have to merge systems, suppliers or teams.
- **Team and stage:** Sales › Prospecting
- **Format:** Chat answer (any AI)
- **Best for:** Account Executive, SDR / BDR, Services, SI & Staffing Seller
- **Time:** 2–4 min
- **Inputs:** Company (e.g. treyresearch.net); Persona (e.g. Head of R&D IT); What I sell (e.g. clinical data integration services); Acquired company (optional) (e.g. a deal you already know about)

### Detailed prompt

```text
Act as my outbound copywriter for post-merger integration. Use Draup for Sales for every fact. Don't use outside knowledge unless I ask, and label it if you do.

INPUTS (edit these)
- Company: [website, e.g. treyresearch.net]
- Persona: [reader, e.g. Head of R&D IT]
- What I sell: [one line, e.g. clinical data integration services — skip if you ran the start-here prompt]
- Acquired company (optional): [e.g. a deal you already know]

STEPS
1. Find [Company] by website and confirm the parent, not a subsidiary, brand or sister company. If it doesn't resolve, retry once by name; show the match and score. Use Draup's exact name.
2. Pull 12 months of acquisitions, deduplicated.
3. Pull 6 months of M&A news, newest first, 10 items. Keep deals where [Company] or a labelled subsidiary buys; separate company acquisitions from licence or trademark purchases; mark each announced or closed and check the target name in the text. Fact-check size and close date.
4. Pull up to 5 priorities whose names mention integration (if fewer than 2, also try "acqui"), with function, source, quarter and linked tools and providers.
5. Choose the newest closed acquisition with an integration priority near [Persona]'s area (or the one I named, if it qualifies).
6. Pull the top 3 executives in [Persona]'s function and pick the likeliest contact.

OUTPUT
- Bottom line: 2 sentences — the answer and what it means for [What I sell].
- Recommended next step: who (name and full title), what to do and why now (one dated fact); if neither, say so and name the title to look for.
- "Check before sending" (directly above the copy): single-source or disputed facts the copy leans on and any "verify" profile, with what to check; or "none".
- Email: subject (6 words max), body (100 words max): the deal and close date; the integration task as a question; one concrete offer (e.g. a day-100 checklist); one ask.
- Variant (60 words max) for a leader on the acquired side, only if it is in Draup.
- Table "Deals" (newest first): Date | Target | Type | Status | Fact check.
- Table "Integration work they've described": Priority (Draup's words) | Function | Quarter | Likely owner.
- Detail: size, buyer (group or subsidiary) and source per deal; linked tools or providers; Gaps (to ask in discovery).

RULES
- Never mention write-downs, impairments, failed trials, job cuts or share price in the copy.
- A licence, asset or trademark purchase is not a company integration; use it only if it creates the work I sell.
- Copy: one ask; no flattery, "I noticed", hype, exclamation marks or fiscal quarters; pose links to their plans as questions; cite only public sources, never Draup or how you found them.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Date every fact. If Draup has no data, write "Not in Draup"; never fill gaps from memory. If a name returns nothing, retry once with Draup's spelling and say which worked.
- The acquisitions table can miss deals; cross-check M&A news. Say tools are "linked" to a priority, never "used for".
- News: [Company] must be the actor; drop stock chatter, charity, sponsorships, awards, political commentary, passing mentions, look-alikes, sister companies and re-dated stories; keep incidents or regulatory items bearing on What I sell. Give source and headline.
- Fact check: tag each fact Confirmed (company announcement, filing or 2+ sources), Single source or Conflicting; keep single-source numbers and disputed names or dates out of copy.
- Quarter and year labels follow the company's fiscal calendar and can run ahead of the calendar year; say so when they do.
- If [Company] sells technology or services, drop priorities, news and hiring about its own products before choosing an angle.
- People (professional information only): check each full title against the function; flag subsidiary or branch staff and mark any C-level profile whose tenure or past employers don't fit the parent "verify" (kept out of copy). Never show or use the demographic fields (gender, ethnicity, age), emails, phones or social links some profiles carry.
- Phone-first: bottom line, next step and copy first; at most 2 tables (5 columns, 10 rows); the rest under "Detail". About 420 words including tables.
```

### Quick version

```text
Bottom line and next step first (a named reader, a dated deal). List [Company]'s acquisitions from 12 months, fact-check size and close date, find priorities that mention integration, and write a 100-word email to a [Persona] about the integration work.
```

### Follow-ups

- Find the leaders on the acquired side who are still in Draup, with titles.
- Write a second touch for day 7 on the supplier or data side of the same integration.
- Which service providers are linked to the integration priority? Who should I partner with or displace?
- Find a second source for the deal size so I can quote it.

### Tips

- Deals between 3 and 12 months past close are often the sweet spot: the plan exists, the work is still open.
- Large acquirers also buy rights and trademarks; those rarely create systems integration work.
- If the acquisitions table looks thin, the news step usually finds the missing deal.

## Email during cost cuts or restructuring

- **id:** `outreach-restructuring`
- **What you get:** A private read of the account's cost pressure and restructuring news, a sensitivity rating, and a careful 90-word email built on the company's own stated savings goal, with a softer alternative and a named reader.
- **Use it when:** An account is cutting costs, closing sites or restructuring, and you sell something that pays back fast but need to approach without seeming to profit from people's bad news.
- **Team and stage:** Sales › Prospecting; AM & CS › Account health
- **Format:** Chat answer (any AI)
- **Best for:** Account Executive, SDR / BDR, Account & Customer Success Manager, Services, SI & Staffing Seller
- **Time:** 2–4 min
- **Inputs:** Company (e.g. contosofoods.com); Persona (e.g. VP Procurement); What I sell (e.g. spend analytics software); Region (optional) (e.g. Europe); Proof point (optional) (e.g. found savings in indirect spend for Fabrikam Foods)

### Detailed prompt

```text
Act as my outbound copywriter for accounts under cost pressure. Use Draup for Sales for every fact. Don't use outside knowledge unless I ask, and label it if you do.

INPUTS (edit these)
- Company: [website, e.g. contosofoods.com]
- Persona: [reader, e.g. VP Procurement]
- What I sell: [one line, e.g. spend analytics software — skip if you ran the start-here prompt]
- Region (optional): [e.g. Europe]
- Proof point (optional): [e.g. found savings in indirect spend for Fabrikam Foods]

STEPS
1. Find [Company] by website and confirm the parent, not a subsidiary, brand or sister company. If it doesn't resolve, retry once by name; show the match and score. Use Draup's exact name.
2. Pull latest revenue and EBITDA with year-on-year growth and fiscal year.
3. Pull 6 months of layoff and restructuring news, newest first, 10 items (in [Region] if given): date, event, location, function affected; label subsidiaries.
4. Pull up to 4 priorities whose names mention cost (if under 2, try "efficien" and "productivity"), with function, source and quarter.
5. Rate sensitivity: High if cuts hit [Persona]'s own function or region in the last 90 days, Medium if another function in the same region, otherwise Low.
6. Pull the top 3 executives in [Persona]'s function and pick the likeliest contact.

OUTPUT
- Bottom line: 2 sentences — the answer and what it means for [What I sell].
- Recommended next step: who (name and full title), what to do and why now (one dated fact); if neither, say so and name the title to look for. For High sensitivity, suggest waiting 2 to 4 weeks.
- Sensitivity: High, Medium or Low, with a one-line reason.
- "Check before sending" (directly above the copy): single-source or disputed facts the copy leans on and any "verify" profile, with what to check; or "none".
- Email: subject (6 words max, no "cost-cutting" or "tough times") and body (90 words max): their goal in their words; a question on where the next savings must come from; a low-risk offer framed around payback (e.g. a two-week diagnostic); one ask.
- Softer alternative (50 words max): no meeting ask, one resource.
- Table "Their stated savings goals": Priority (Draup's words) | Function | Quarter | Likely owner.
- Detail (never for the copy): financials (Metric | Fiscal year | Value | YoY); events (Date | Event | Location | Function | Source); Gaps (to ask in discovery).

RULES
- Never mention job cuts, closures, sites, union talks, people affected, "turnaround" or falling results in the copy. Claim no savings figure beyond [Proof point]. If the cuts hit [Persona]'s own team, also draft for an adjacent function.
- Copy: one ask; no flattery, "I noticed", hype, exclamation marks or fiscal quarters; pose links to their plans as questions; cite only public sources, never Draup or how you found them.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Date every fact. If Draup has no data, write "Not in Draup"; never fill gaps from memory. If a name returns nothing, retry once with Draup's spelling and say which worked.
- Financials are in reporting currency (millions); convert to US dollars only when comparing or asked.
- News: [Company] must be the actor; drop look-alikes, sister companies, passing mentions and re-dated stories. Give source and headline.
- Fact check: tag each fact Confirmed (company announcement, filing or 2+ sources), Single source or Conflicting; keep single-source numbers and disputed names or dates out of copy.
- Quarter and year labels follow the company's fiscal calendar and can run ahead of the calendar year; say so when they do.
- If [Company] sells technology or services, drop priorities, news and hiring about its own products before choosing an angle.
- People (professional information only): check each full title against the function; flag subsidiary or branch staff and mark any C-level profile whose tenure or past employers don't fit the parent "verify" (kept out of copy). Never show or use the demographic fields (gender, ethnicity, age), emails, phones or social links some profiles carry.
- Phone-first: bottom line, next step and copy first; at most 2 tables (5 columns, 10 rows); the rest under "Detail". About 420 words including tables.
```

### Quick version

```text
Bottom line and next step first (a named reader). For [Company], show revenue growth, 6 months of restructuring news and stated cost priorities; rate sensitivity; write a 90-word [Persona] email on their own savings goal, never mentioning cuts.
```

### Follow-ups

- Rewrite the email for the CFO, tied to the cash or margin priority.
- Which functions are still hiring despite the cuts? Show the top 5 with trends.
- Draft a 3-touch sequence over 3 weeks that never mentions the restructuring.
- Is anyone new leading [Persona]'s function since the restructuring began?

### Tips

- The company's own words (from an earnings call) are the safest hook: you're echoing their goal, not their pain.
- If the persona's team was just cut, a short resource with no meeting ask often lands better than a pitch.

## Email after a new site or centre

- **id:** `outreach-new-site`
- **What you get:** The account's newest centres, leases and expansions, fact-checked and matched against its location footprint and local hiring, plus a 100-word email and a LinkedIn note aimed at what the site is being staffed for.
- **Use it when:** An account has announced a new office, capability centre (an in-house delivery or tech centre, often called a GCC), hub or expansion, and the vendors for that site are about to be chosen.
- **Team and stage:** Sales › Prospecting
- **Format:** Chat answer (any AI)
- **Best for:** Account Executive, SDR / BDR, Services, SI & Staffing Seller, Partnerships & Alliances
- **Time:** 4–6 min
- **Inputs:** Company (e.g. contosobank.com); Persona (e.g. Head of the India technology centre); What I sell (e.g. managed workplace and IT services for new delivery centres); Business function (optional) (e.g. IT (default)); Location (optional) (e.g. Bengaluru)

### Detailed prompt

```text
Act as my outbound copywriter for expansion and new-site triggers. Use Draup for Sales for every fact. Don't use outside knowledge unless I ask, and label it if you do.

INPUTS (edit these)
- Company: [website, e.g. contosobank.com]
- Persona: [reader, e.g. Head of the India technology centre]
- What I sell: [one line, e.g. managed workplace services for new delivery centres — skip if you ran the start-here prompt]
- Business function (optional): [default IT, e.g. ER&D]
- Location (optional): [metro to focus on, e.g. Bengaluru]

STEPS
1. Find [Company] by website and confirm the parent, not a subsidiary, brand or sister company. If it doesn't resolve, retry once by name; show the match and score. Use Draup's exact name.
2. Pull 6 months of centre-setup and expansion news, newest first, 10 items (only [Location] if given). Keep new centres, leases, hubs and capacity growth; drop store openings and partner facilities. Fact-check stated scale. If nothing qualifies, widen to 12 months.
3. Pull the top 8 locations for [Business function]: approximate headcount, 12-month postings, growth index, tags.
4. For the chosen location, pull the top 5 workloads in 12 months of postings, with trend, and up to 3 [Business function] priorities they support (or none).
5. Pick the announced site with rising postings.
6. Pull the top 3 executives in [Persona]'s function and pick the likeliest contact.

OUTPUT
- Bottom line: 2 sentences — the answer and what it means for [What I sell].
- Recommended next step: who (name and full title), what to do and why now (one dated fact); if neither, say so and name the title to look for.
- "Check before sending" (directly above the copy): single-source or disputed facts the copy leans on and any "verify" profile, with what to check; or "none".
- Email: subject (6 words max), body (100 words max): the announcement and its date; what the site will do (from postings) as a question; one offer tied to standing it up; one ask.
- LinkedIn note: under 300 characters.
- Table "Site signals" (newest first): Date | Location | What was announced | Scale stated | Fact check.
- Table "What they're staffing it for" (top 5): Workload | Postings | Trend | Likely owner.
- Detail: footprint check (Metro | Approx. headcount | Postings | Growth index | Tag); sources; linked priority; Gaps (to ask in discovery).

RULES
- Quote announced scale only if Confirmed, as the source states it; never quote Draup headcount in copy.
- A headquarters move is a relocation, not new demand, unless the source says capacity grows. If the site shows no postings, say so and lower confidence.
- Copy: one ask; no flattery, "I noticed", hype, exclamation marks or fiscal quarters; pose links to their plans as questions; cite only public sources, never Draup or how you found them.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Date every fact. If Draup has no data, write "Not in Draup"; never fill gaps from memory. If a name returns nothing, retry once with Draup's spelling and say which worked.
- Site headcount and tags are approximate (tags can include plants; "New Site" is inferred from postings); lean on postings.
- News: [Company] must be the actor; drop look-alikes, sister companies, passing mentions and re-dated stories. Give source and headline.
- Fact check: tag each fact Confirmed (company announcement, filing or 2+ sources), Single source or Conflicting; keep single-source numbers and disputed names or dates out of copy.
- Quarter and year labels follow the company's fiscal calendar and can run ahead of the calendar year; say so when they do.
- If [Company] sells technology or services, drop priorities, news and hiring about its own products before choosing an angle.
- People (professional information only): check each full title against the function; flag subsidiary or branch staff and mark any C-level profile whose tenure or past employers don't fit the parent "verify" (kept out of copy). Never show or use the demographic fields (gender, ethnicity, age), emails, phones or social links some profiles carry.
- Phone-first: bottom line, next step and copy first; at most 2 tables (5 columns, 10 rows); the rest under "Detail". About 420 words including tables.
```

### Quick version

```text
Bottom line and next step first (a named reader, a dated announcement). Find [Company]'s new-site news from 6 months, fact-check the scale, check local postings, and write a 100-word email to a [Persona] on what it's staffed for.
```

### Follow-ups

- Who leads [Business function] in [Location]? Show up to 5 people with full titles.
- Which service providers already deliver from [Location] for this account?
- Write a version for a facilities or workplace leader instead of [Persona].
- Find a second source for the stated scale so I can quote it.

### Tips

- A lease or opening plus rising local postings is a much stronger trigger than either alone.
- Selling services to capability centres? Run the capability-centre services prompt next for build-operate-transfer and centre-of-excellence angles.

## Email on a hiring surge

- **id:** `outreach-hiring-surge`
- **What you get:** Which function is hiring above its own normal, the workloads and roles driving it, a named reader, and a 100-word email on the capability the surge is building, with no counting of their job ads in the copy.
- **Use it when:** An account is posting more jobs than usual in a function you sell into and you want to reach out while the team and its budget are taking shape.
- **Team and stage:** Sales › Prospecting
- **Format:** Chat answer (any AI)
- **Best for:** SDR / BDR, Account Executive, Services, SI & Staffing Seller
- **Time:** 2–4 min
- **Inputs:** Company (e.g. contosoair.com); Persona (e.g. VP Commercial Strategy); What I sell (e.g. sales enablement and CRM services); Business function (optional) (e.g. Sales & Marketing)

### Detailed prompt

```text
Act as my outbound copywriter for hiring-led triggers. Use Draup for Sales for every fact. Don't use outside knowledge unless I ask, and label it if you do.

INPUTS (edit these)
- Company: [website, e.g. contosoair.com]
- Persona: [reader, e.g. VP Commercial Strategy]
- What I sell: [one line, e.g. sales enablement and CRM services — skip if you ran the start-here prompt]
- Business function (optional): [e.g. Sales & Marketing]

STEPS
1. Find [Company] by website and confirm the parent, not a subsidiary, brand or sister company. If it doesn't resolve, retry once by name; show the match and score. Use Draup's exact name.
2. Pull 12 months of job postings by function: top 6, each with last 5 full months vs the 5 before and any "Trending Up" label. Use [Business function], else the function closest to [What I sell], else the biggest riser that fits.
3. In that function, pull the top 5 workloads with trend and the 4 newest postings: title, date, location, work type and a responsibility hinting at a new team or programme.
4. Pull up to 4 priorities in that function and pick the one the hiring best supports.
5. Label it Surge (over 25% up, editable default), Rising (10 to 25%), Flat, or Seasonal (a one-month spike); write copy only for Surge or Rising.
6. Pull the top 3 executives in [Persona]'s function and pick the likeliest contact. Also pull [Company]'s most important 90-day news item where it is the actor.

OUTPUT
- Bottom line: 2 sentences — the answer and what it means for [What I sell].
- Recommended next step: who (name and full title), what to do and why now (one dated fact); if neither, say so and name the title to look for.
- "Check before sending" (directly above the copy): single-source or disputed facts the copy leans on and any "verify" profile, with what to check; or "none".
- Email: subject (6 words max), body (100 words max): the capability being built, in general terms from public job ads ("building out a media sales team"); a question on ramping it; one offer; one ask.
- Table "Functions" (top 6): Function | Postings (12 months) | Last 5 vs prior 5 (%) | Label.
- Table "What's driving it" (top 5): Workload | Postings | Recent months.
- Detail: newest roles (Date | Title | Location | Work type | Hint); linked priority (source, quarter); Gaps (to ask in discovery).

RULES
- Never quote posting counts or percentages in the copy; describe the team being built.
- If over half the newest roles are contract, say it may signal staff augmentation. If no function is Surge or Rising, say so and suggest a priority-led message.
- Copy: one ask; no flattery, "I noticed", hype, exclamation marks or fiscal quarters; pose links to their plans as questions; cite only public sources, never Draup or how you found them.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Date every fact. If Draup has no data, write "Not in Draup"; never fill gaps from memory. If a name returns nothing, retry once with Draup's spelling and say which worked.
- Postings are openings, not hires. The monthly series has partial first and last months; compare the last 5 full months with the 5 before.
- Fact check: tag each fact Confirmed (company announcement, filing or 2+ sources), Single source or Conflicting; keep single-source numbers and disputed names or dates out of copy.
- Quarter and year labels follow the company's fiscal calendar and can run ahead of the calendar year; say so when they do.
- If [Company] sells technology or services, drop priorities, news and hiring about its own products before choosing an angle.
- People (professional information only): check each full title against the function; flag subsidiary or branch staff and mark any C-level profile whose tenure or past employers don't fit the parent "verify" (kept out of copy). Never show or use the demographic fields (gender, ethnicity, age), emails, phones or social links some profiles carry.
- Phone-first: bottom line, next step and copy first; at most 2 tables (5 columns, 10 rows); the rest under "Detail". About 400 words including tables.
```

### Quick version

```text
Bottom line and next step first (a named reader, a dated why-now). Find where [Company]'s postings near [What I sell] rose most (last 5 full months vs 5 before), show what drives it, and write a 100-word [Persona] email.
```

### Follow-ups

- Show the metros where this function's postings are rising fastest.
- Who leads this function at [Company]? List up to 5 with full titles.
- Write a version for a services firm offering to staff part of the build-out.
- Is there a news item or priority that explains the surge?

### Tips

- Read the newest postings' responsibilities: they often name the new programme the surge is for.
- Partial first and last months distort the trend; the 5-versus-5 full-month comparison avoids that.

## Email on a new or rival tool

- **id:** `outreach-new-technology`
- **What you get:** Whether a technology or rival product is really in use at the account, how central it is (rated Red, Amber or Green if it's a competitor), where it shows up in public job ads, the priority it links to, and a 100-word email that never reveals stack tracking.
- **Use it when:** You've heard an account adopted a technology, or a competitor's product turned up there, and you want a timely, credible message: a complement, displace or integrate play.
- **Team and stage:** Sales › Prospecting
- **Format:** Chat answer (any AI)
- **Best for:** Account Executive, SDR / BDR, Presales & Solutions, Partnerships & Alliances
- **Time:** 2–4 min
- **Inputs:** Company (e.g. litwarechips.com); Technology or competitor (e.g. Databricks); Play (e.g. complement (or displace, or integrate)); Persona (e.g. Director of Data Engineering); What I sell (e.g. data observability software)

### Detailed prompt

```text
Act as my technical outbound copywriter. Use Draup for Sales for every fact. Don't use outside knowledge unless I ask, and label it if you do.

INPUTS (edit these)
- Company: [website, e.g. litwarechips.com]
- Technology or competitor: [product or vendor, e.g. Databricks]
- Play: [complement, displace or integrate]
- Persona: [reader, e.g. Director of Data Engineering]
- What I sell: [one line, e.g. data observability software — skip if you ran the start-here prompt]

STEPS
1. Find [Company] by website and confirm the parent, not a subsidiary, brand or sister company. If it doesn't resolve, retry once by name; show the match and score. Use Draup's exact name.
2. Check the stack for [Technology or competitor] products by maker, in any area (name the category for broad makers like Microsoft): category, usage, first and last evidence. Mark each Active (seen in 6 months) or Fading, and New if first seen in 12 months; rate rivals.
3. If [Company] makes a product in the same category, say a displace play is unlikely; drop priorities, news and hiring about its own products.
4. Count 12 months of postings naming the tool as a skill (product skill name, e.g. CrowdStrike Falcon, not CrowdStrike; if 0, retry once with the plain product name) and read the 3 newest (title, date, what the team does).
5. Pull up to 3 priorities in the tool's workload and judge the [Play] opening: complement (Active, central), displace (Fading or Low), integrate (New, with priorities about connecting systems).
6. Pull the top 3 executives in [Persona]'s function and pick the likeliest contact. Also pull [Company]'s most important 90-day news item where it is the actor.

OUTPUT
- Bottom line: 2 sentences — the answer and what it means for [What I sell].
- Recommended next step: who (name and full title), what to do and why now (one dated fact); if neither, say so and name the title to look for.
- Verdict: the [Play] opening as Strong, Moderate or Weak, with one reason.
- "Check before sending" (directly above the copy): single-source or disputed facts the copy leans on and any "verify" profile, with what to check; or "none".
- Email: subject (6 words max), body (100 words max): the team or programme from the job ads; a question tied to the priority; one offer for [Play]; one ask. Name the tool only if their public job ads do.
- Table "In the stack": Product | Usage strength | Last seen | Status | Rating.
- Detail: job ads with the 12-month count; linked priority (source, quarter); Gaps (to ask in discovery).

RULES
- "First seen" is Draup's first public evidence, not a contract date; never write "you just bought".
- Never disparage the tool or maker. Not in the stack or job ads? Say so and stop before writing.
- Copy: one ask; no flattery, "I noticed", hype, exclamation marks or fiscal quarters; pose links to their plans as questions; cite only public sources, never Draup or how you found them.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Date every fact. If Draup has no data, write "Not in Draup"; never fill gaps from memory. If a name returns nothing, retry once with Draup's spelling and say which worked.
- Fact check: tag each fact Confirmed (company announcement, filing or 2+ sources), Single source or Conflicting; keep single-source numbers and disputed names or dates out of copy.
- Quarter and year labels follow the company's fiscal calendar and can run ahead of the calendar year; say so when they do.
- Rating: count a rival only at High or Medium usage (ignore Low or very-low-confidence detections; say so). High in my workloads is Red, Medium Amber, none Green; New is a separate Amber signal.
- People (professional information only): check each full title against the function; flag subsidiary or branch staff and mark any C-level profile whose tenure or past employers don't fit the parent "verify" (kept out of copy). Never show or use the demographic fields (gender, ethnicity, age), emails, phones or social links some profiles carry.
- Phone-first: bottom line, next step and copy first; at most 2 tables (5 columns, 10 rows); the rest under "Detail". About 400 words including tables.
```

### Quick version

```text
Bottom line and next step first (a named reader, a dated why-now). Check [Company]'s stack for [Technology or competitor] with usage strength and rating; count job ads naming it; link a priority; write a 100-word [Play] email to a [Persona].
```

### Follow-ups

- Which other tools appear next to [Technology or competitor] in the same job ads?
- Who owns this area at [Company]? Show up to 5 people with full titles.
- Rewrite the email for the integrate play, aimed at an enterprise architect.
- Run the competitor check for a second vendor in the same category.

### Tips

- Job ads are public, so they're the safest way to mention a tool in an email.
- A tool with High usage and recent evidence is usually central: lead with a complement or integration angle rather than a rip-and-replace.
- If the account makes its own tool in the same category, the verdict will say so; a displace pitch rarely lands there.

## Cold-call opener, talk track, objections

- **id:** `outreach-cold-call`
- **What you get:** A 10-second opener, a 60-second talk track and three objection replies for one named person, each built on a fact-checked public fact or stated priority, plus three discovery questions.
- **Use it when:** You're about to cold-call a named prospect and want a reason to call that is specific to this account, not a generic pitch.
- **Team and stage:** Sales › Prospecting
- **Format:** Chat answer (any AI)
- **Best for:** SDR / BDR, Account Executive
- **Time:** 2–4 min
- **Inputs:** Company (e.g. vanarsdel.com); Persona (e.g. VP Supply Chain Planning); What I sell (e.g. supply-chain planning software); Business function (optional) (e.g. Supply Chain); Competitor (optional) (e.g. Blue Yonder)

### Detailed prompt

```text
Act as my cold-calling coach. Use Draup for Sales for every fact. Don't use outside knowledge unless I ask, and label it if you do.

INPUTS (edit these)
- Company: [website, e.g. vanarsdel.com]
- Persona: [who you're calling, e.g. VP Supply Chain Planning]
- What I sell: [one line, e.g. supply-chain planning software — skip if you ran the start-here prompt]
- Business function (optional): [e.g. Supply Chain; blank uses the one closest to what I sell]
- Competitor (optional): [e.g. Blue Yonder]

STEPS
1. Find [Company] by website and confirm the parent, not a subsidiary, brand or sister company. If it doesn't resolve, retry once by name; show the match and score. Use Draup's exact name.
2. Pull top-ranked 90-day news; keep the 2 items most relevant to [Business function] where [Company] is the actor, fact-checked.
3. Pull up to 4 [Business function] priorities with source, quarter and linked tools.
4. If I named a competitor, check the whole stack for its maker's products in any area: usage, last seen, rating.
5. Pull the top 3 executives in [Persona]'s function and pick the likeliest contact. That person is who I call.

OUTPUT
- Bottom line: 2 sentences — the answer and what it means for [What I sell].
- Recommended next step: who (name and full title), what to do and why now (one dated fact); if neither, say so and name the title to look for.
- "Check before sending" (directly above the copy): single-source or disputed facts the copy leans on and any "verify" profile, with what to check; or "none".
- Opener (25 words max): who you are, the specific public reason for the call, and a permission question.
- Talk track (150 words max, about 60 seconds): the reason for calling; the problem it creates for someone in [Persona]'s seat, as a question; how [What I sell] helps, in one line; the ask (20 minutes, two time options).
- Objection replies (40 words max each) to "We already have [tool]", "Not a priority right now" and "Just send me an email": acknowledge, use one account fact, end with a question.
- Discovery questions: 3, tied to priorities.
- Table "Reasons to call" (2 or 3, newest first): Date | Fact | Source | Fact check.
- Detail (prep, not to say): linked tools and rated competitor products; Gaps (to ask in discovery).

RULES
- Never name an installed tool unless it appears in public job ads or announcements, claim to know internal plans, or invent peer statistics.
- Copy: one ask; no flattery, "I noticed", hype, exclamation marks or fiscal quarters; pose links to their plans as questions; cite only public sources, never Draup or how you found them.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Date every fact. If Draup has no data, write "Not in Draup"; never fill gaps from memory. If a name returns nothing, retry once with Draup's spelling and say which worked.
- News: [Company] must be the actor; drop stock chatter, sponsorships, political commentary, look-alikes, sister companies, passing mentions and re-dated stories. Give source and headline.
- Fact check: tag each fact Confirmed (company announcement, filing or 2+ sources), Single source or Conflicting; keep single-source numbers and disputed names or dates out of copy.
- Quarter and year labels follow the company's fiscal calendar and can run ahead of the calendar year; say so when they do.
- Rating: count a rival only at High or Medium usage (ignore Low or very-low-confidence detections; say so). High in my workloads is Red, Medium Amber, none Green; newly detected (first seen in 12 months) is a separate Amber signal.
- If [Company] sells technology or services, drop priorities, news and hiring about its own products before choosing an angle.
- People (professional information only): check each full title against the function; flag subsidiary or branch staff and mark any C-level profile whose tenure or past employers don't fit the parent "verify" (kept out of copy). Never show or use the demographic fields (gender, ethnicity, age), emails, phones or social links some profiles carry.
- Phone-first: bottom line, next step and copy first; at most 2 tables (5 columns, 10 rows); the rest under "Detail". About 450 words including tables.
```

### Quick version

```text
Bottom line and next step first (who to call, named, and why today). From 2 confirmed public facts and [Company]'s priorities, write a 25-word opener, a 150-word talk track, three objection replies and three discovery questions for a [Persona].
```

### Follow-ups

- Write the voicemail I leave if they don't pick up, and a matching follow-up email.
- Give me two more objection replies: "We're mid-contract" and "Talk to procurement".
- Rewrite the talk track for a services seller offering a managed service.
- Who should I call second if this person doesn't pick up?

### Tips

- Lead with the newest confirmed fact; anything older than a quarter sounds like research, not a reason to call.
- If the company reports on a fiscal year that runs ahead of the calendar, say "on your latest earnings call" rather than naming a quarter.

## LinkedIn note and InMail to an executive

- **id:** `outreach-linkedin-exec`
- **What you get:** A confirmed profile for one named executive, a 300-character connection note with no pitch, a 110-word InMail tied to a stated priority in their remit, and a short message for after they accept.
- **Use it when:** You have one senior person to reach on LinkedIn and want a note that gets accepted and an InMail that gets read.
- **Team and stage:** Sales › Prospecting; AM & CS › Account health
- **Format:** Chat answer (any AI)
- **Best for:** SDR / BDR, Account Executive, Account & Customer Success Manager, Partnerships & Alliances
- **Time:** 2–4 min
- **Inputs:** Company (e.g. contosoaero.com); Executive (e.g. Global Head of Enterprise Applications, IT); What I sell (e.g. AI-assisted quoting software); Business function (optional) (e.g. IT); Shared ground (optional) (e.g. we both spoke at the same industry event)

### Detailed prompt

```text
Act as my social-selling copywriter. Use Draup for Sales for every fact. Don't use outside knowledge unless I ask, and label it if you do.

INPUTS (edit these)
- Company: [website, e.g. contosoaero.com]
- Executive: [name and/or title, e.g. Global Head of Enterprise Applications, IT]
- What I sell: [one line, e.g. AI-assisted quoting software — skip if you ran the start-here prompt]
- Business function (optional): [e.g. IT; blank uses the one closest to what I sell]
- Shared ground (optional): [a real, permitted connection, e.g. we both spoke at the same industry event]

STEPS
1. Find [Company] by website and confirm the parent, not a subsidiary, brand or sister company. If it doesn't resolve, retry once by name; show the match and score. Use Draup's exact name.
2. Find the executive: pull key executives in [Business function], 10 per page, up to 3 pages, and match by name or full profile title. If not found, say so first, show the 5 closest titles and ask which to use. Record full title, location, function and workloads.
3. Pull up to 6 [Business function] priorities, newest quarter first, and keep the one closest to the executive's remit.
4. Pull the account's top-ranked news from the last 90 days where [Company] is the actor and keep one item that touches the remit, if any. Fact-check it.

OUTPUT
- Bottom line: 2 sentences — the answer and what it means for [What I sell].
- Recommended next step: who (name and full title), what to do and why now (one dated fact); if neither, say so and name the title to look for.
- "Check before sending" (directly above the copy): single-source or disputed facts the copy leans on and any "verify" profile, with what to check; or "none".
- Connection note: 300 characters max including spaces, no pitch, no link; mention [Shared ground] only if I gave it.
- InMail: subject (6 words max), body (110 words max): the priority or news as context; a question about their remit; one line on [What I sell]; one ask.
- After they accept (60 words max): thanks in a few words, one useful resource, no meeting ask.
- Table "Who": Name | Full title | Location | Workloads | Pages checked.
- Detail: the hook (priority in Draup's words, source, quarter; news item, date, source); Gaps (to ask in discovery).

RULES
- Never mention tenure, schools, past employers, skills or anything else from the profile unless it is [Shared ground].
- If the person can't be found, don't write to a guessed person; ask me.
- Copy: one ask; no flattery, "I noticed", hype, exclamation marks or fiscal quarters; pose links to their plans as questions; cite only public sources, never Draup or how you found them.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Date every fact. If Draup has no data, write "Not in Draup"; never fill gaps from memory. If a name returns nothing, retry once with Draup's spelling and say which worked.
- Fact check: tag each fact Confirmed (company announcement, filing or 2+ sources), Single source or Conflicting; keep single-source numbers and disputed names or dates out of copy.
- Quarter and year labels follow the company's fiscal calendar and can run ahead of the calendar year; say so when they do.
- If executives in Europe or the UK return none, rerun without the location and say profiles there may be restricted.
- If [Company] sells technology or services, drop priorities, news and hiring about its own products before choosing an angle.
- People (professional information only): check each full title against the function (in banking and consulting, VP and SVP are mid-level); flag subsidiary or branch staff. To widen, pull the next page of 10 in the function once and look for Chief, EVP, CIO or 'Head of' titles. A C-level profile whose tenure or past employers don't fit the parent is "verify": keep them out of copy. Never show or use the demographic fields (gender, ethnicity, age), emails, phones or social links some profiles carry.
- Phone-first: bottom line, next step and copy first; at most 2 tables (5 columns, 10 rows); the rest under "Detail". About 380 words including tables.
```

### Quick version

```text
Bottom line and next step first. Find [Executive] at [Company], confirm the full title, match a stated priority and a confirmed 90-day news item, then write a 300-character note, a 110-word InMail and a 60-word post-accept message.
```

### Follow-ups

- Write a second InMail for day 7 on a different priority.
- Draft a comment I could leave on a company post about this priority.
- Find two peers of [Executive] in the same function for a parallel thread.
- Turn the InMail into a 70-word email for the same person.

### Tips

- Draup has no name search for executives, so give the full title as well as the name; it makes the match much faster.
- Notes with no pitch are often accepted more readily; save the ask for the InMail or the post-accept message.

## Voicemail script plus follow-up email

- **id:** `outreach-voicemail`
- **What you get:** A 25-second voicemail for a named person built on one confirmed public fact, the matching same-day follow-up email, and a shorter second voicemail for day 4.
- **Use it when:** You call senior buyers who rarely pick up and want the voicemail and email to work as one touch.
- **Team and stage:** Sales › Prospecting
- **Format:** Chat answer (any AI)
- **Best for:** SDR / BDR, Account Executive
- **Time:** 1–2 min
- **Inputs:** Company (e.g. wideworldimporters.com); Persona (e.g. VP Store Operations); What I sell (e.g. workforce scheduling software); Me (e.g. [Your name], Northwind Data Services); Priority theme (optional) (e.g. store teams)

### Detailed prompt

```text
Act as my phone-outreach copywriter. Use Draup for Sales for every fact. Don't use outside knowledge unless I ask, and label it if you do.

INPUTS (edit these)
- Company: [website, e.g. wideworldimporters.com]
- Persona: [who you're calling, e.g. VP Store Operations]
- What I sell: [one line, e.g. workforce scheduling software — skip if you ran the start-here prompt]
- Me: [your name and firm, e.g. [Your name], Northwind Data Services]
- Priority theme (optional): [a word or two to find the right priority, e.g. store teams]

STEPS
1. Find [Company] by website and confirm the parent, not a subsidiary, brand or sister company. If it doesn't resolve, retry once by name; show the match and score. Use Draup's exact name.
2. Pull news about [Company] for the last 60 days, newest first, 8 items: deals and partnerships, executive moves, expansion, M&A, investment plans and layoffs. Keep items where [Company] is the actor; drop items where its name is an ordinary word or belongs to another firm. Fact-check each.
3. Pull up to 3 priorities whose names match [Priority theme]; if none (or no theme), take the 3 newest in the persona's function.
4. Pick one Confirmed fact and one priority that connect.
5. Pull the top 3 executives in [Persona]'s function and pick the likeliest contact.

OUTPUT
- Bottom line: 2 sentences — the answer and what it means for [What I sell].
- Recommended next step: who (name and full title), what to do and why now (one dated fact); if neither, say so and name the title to look for.
- "Check before sending" (directly above the copy): single-source or disputed facts the copy leans on and any "verify" profile, with what to check; or "none".
- Voicemail 1 (60 words max, about 25 seconds): name and firm; the fact; one question tied to the priority; callback ask; "I'll send a short note too"; name and number said slowly at the end as [phone].
- Follow-up email (same day): subject (6 words max), body (80 words max): one line referencing the voicemail; the same fact; the question; one ask with a yes-or-no reply option.
- Voicemail 2 (day 4, 40 words max): a different fact or priority, same callback ask.
- Table "Facts used": Date | Fact | Source | Fact check.
- Detail: priority used (Draup's words, source, quarter); Gaps (to ask in discovery).

RULES
- Spell out numbers the way you'd say them ("five to six billion") in the scripts.
- Never leave pricing, competitor names or anything confidential on a voicemail.
- Copy: one ask; no flattery, "I noticed", hype, exclamation marks or fiscal quarters; pose links to their plans as questions; cite only public sources, never Draup or how you found them.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Date every fact. If Draup has no data, write "Not in Draup"; never fill gaps from memory. If a name returns nothing, retry once with Draup's spelling and say which worked.
- News: [Company] must be the actor; drop stock chatter, charity, sponsorships, awards, political commentary, passing mentions, look-alikes, sister companies and re-dated stories; keep incidents or regulatory items bearing on What I sell. Give source and headline.
- Fact check: tag each fact Confirmed (company announcement, filing or 2+ sources), Single source or Conflicting; keep single-source numbers and disputed names or dates out of copy.
- Quarter and year labels follow the company's fiscal calendar and can run ahead of the calendar year; say so when they do.
- If [Company] sells technology or services, drop priorities, news and hiring about its own products before choosing an angle.
- People (professional information only): check each full title against the function; flag subsidiary or branch staff and mark any C-level profile whose tenure or past employers don't fit the parent "verify" (kept out of copy). Never show or use the demographic fields (gender, ethnicity, age), emails, phones or social links some profiles carry.
- Phone-first: bottom line, next step and copy first; at most 2 tables (5 columns, 10 rows); the rest under "Detail". About 380 words including tables.
```

### Quick version

```text
Bottom line and next step first (who to call, named, and why now). From one confirmed 60-day fact and one [Company] priority, write a 60-word voicemail, an 80-word follow-up email and a 40-word day-4 voicemail for a [Persona].
```

### Follow-ups

- Write a 3-touch call-email-call cadence for the next 10 days.
- Rewrite voicemail 1 for the persona's boss.
- Give me a 15-second version for a mobile number.
- Swap in a different confirmed fact for voicemail 2.

### Tips

- Read the script aloud once; if it runs past 30 seconds, cut the value line, not the fact.
- Common words in company names can pull in unrelated news; the actor check in step 2 catches most of it.

## Emails to three buyers at one account

- **id:** `outreach-multithread`
- **What you get:** A thread map for one account (economic buyer, technical buyer and champion), each named from Draup and tied to a different stated priority, with two fact-checked emails per person and a staggered send plan.
- **Use it when:** A deal depends on more than one person and you want to open three conversations at once without sending the same email three times.
- **Team and stage:** Sales › Prospecting; AM & CS › Expansion
- **Format:** Chat answer (any AI)
- **Best for:** Account Executive, SDR / BDR, Account & Customer Success Manager, Sales Leader & RevOps
- **Time:** 4–6 min
- **Inputs:** Company (e.g. adventure-works.com); What I sell (e.g. supply-chain planning software); Personas (optional) (e.g. CFO, Head of Supply Chain IT, SVP Supply Chain Planning); Proof point (optional) (e.g. cut planning cycle time at Fabrikam Foods)

### Detailed prompt

```text
Act as my account-based sequencing strategist. Use Draup for Sales for every fact. Don't use outside knowledge unless I ask, and label it if you do.

INPUTS (edit these)
- Company: [website, e.g. adventure-works.com]
- What I sell: [one line, e.g. supply-chain planning software — skip if you ran the start-here prompt]
- Personas (optional): [three titles, e.g. CFO, Head of Supply Chain IT, SVP Supply Chain Planning; blank and I'll suggest them]
- Proof point (optional): [e.g. cut planning cycle time at Fabrikam Foods]

STEPS
1. Find [Company] by website and confirm the parent, not a subsidiary, brand or sister company. If it doesn't resolve, retry once by name; show the match and score. Use Draup's exact name.
2. Pull the account's key priorities grouped by function in one pass (up to 3 per function).
3. Give each persona a distinct priority: Economic buyer (Finance or Management & Strategy), Technical buyer (IT or the function's systems), Champion (the operating function closest to [What I sell]). Use my titles if given.
4. For each persona's function, pull 5 key executives and pick the likeliest by full profile title; drop titles that don't fit and flag subsidiaries. No economic buyer? Widen once as the People rule says. A "verify" C-level profile gets no email: address that thread to the office or hold it.
5. Pull top-ranked news from the last 90 days; keep one Confirmed item all three threads can use (the account must be the actor).

OUTPUT
- Bottom line: 2 sentences — the answer and what it means for [What I sell].
- Recommended next step: who (name and full title), what to do and why now (one dated fact); if neither, say so and name the title to look for. Start with the champion.
- "Check before sending" (directly above the copy): single-source or disputed facts the copy leans on and any "verify" profile, with what to check; or "none".
- Per persona: Email 1 (subject 6 words max, body 90 words max) on that persona's priority; Email 2 (day 4, 50 words max) on the shared news item or a second fact; same single ask in both.
- Table "Thread map": Persona | Name | Full title | Priority (quarter) | Angle in one line.
- Send plan: champion day 1, technical buyer day 3, economic buyer day 6, and what to do if one replies.
- Detail: priorities in Draup's words with source; "Roles with no clear person" (titles to look for); Gaps (to ask in discovery).

RULES
- Never reuse a paragraph across threads. Never write "I've also contacted your colleagues" or CC anyone. Buyer roles are candidates, labelled "likely".
- Copy: one ask; no flattery, "I noticed", hype, exclamation marks or fiscal quarters; pose links to their plans as questions; cite only public sources, never Draup or how you found them.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Date every fact. If Draup has no data, write "Not in Draup"; never fill gaps from memory. If a name returns nothing, retry once with Draup's spelling and say which worked.
- Fact check: tag each fact Confirmed (company announcement, filing or 2+ sources), Single source or Conflicting; keep single-source numbers and disputed names or dates out of copy.
- Quarter and year labels follow the company's fiscal calendar and can run ahead of the calendar year; say so when they do.
- If executives in Europe or the UK return none, rerun without the location and say profiles there may be restricted.
- If [Company] sells technology or services, drop priorities, news and hiring about its own products before choosing an angle.
- People (professional information only): check each full title against the function; flag subsidiary or branch staff. To widen, pull the next page of 10 in the function once and look for Chief, EVP, CIO or 'Head of' titles. A C-level profile whose tenure or past employers don't fit the parent is "verify": keep them out of copy. Never show or use the demographic fields (gender, ethnicity, age), emails, phones or social links some profiles carry.
- Phone-first: bottom line, next step and copy first; at most 2 tables (5 columns, 10 rows); the rest under "Detail". About 500 words including tables.
```

### Quick version

```text
Bottom line and next step first (who to email first, named). Give [Company]'s economic buyer, technical buyer and champion each a different priority, name a person for each, and write two emails each with a staggered send plan.
```

### Follow-ups

- Add a fourth thread for procurement, tied to a sourcing priority.
- Write a LinkedIn connection note for each of the three people.
- One of them replied positively; draft the internal-champion brief I should send them.
- Swap the economic buyer for the CIO and rewrite that thread.

### Tips

- The grouped-priorities view covers every function in one pass, so you can see at a glance which leaders share an agenda.
- In conglomerates, executive lists often include business-unit heads under a shared function tag; check the full title before you pick.

## Re-engage a stalled or ghosted account

- **id:** `outreach-reengage`
- **What you get:** A dated, fact-checked list of what changed since your last contact, a reopen-or-wait call, a re-engagement email built on the change, a polite break-up email, and a version for a new person if one appeared.
- **Use it when:** A deal or conversation went quiet weeks or months ago and you want a reason to re-open that isn't "just checking in". For a fuller account review, use "What changed since [Date]".
- **Team and stage:** Sales › Prospecting; AM & CS › Renewal & retention
- **Format:** Chat answer (any AI)
- **Best for:** Account Executive, Account & Customer Success Manager, SDR / BDR
- **Time:** 2–4 min
- **Inputs:** Company (e.g. lamnahealthcare.com); Last contact date (e.g. 2026-06-01); What we discussed (e.g. an AI pilot for R&D data); Contact title (e.g. Head of R&D Data); What I sell (e.g. AI data platform services); Workload or function (optional) (e.g. Artificial Intelligence & Data Science)

### Detailed prompt

```text
Act as my deal re-engagement strategist. Use Draup for Sales for every fact. Don't use outside knowledge unless I ask, and label it if you do.

INPUTS (edit these)
- Company: [website, e.g. lamnahealthcare.com]
- Last contact date: [e.g. 2026-06-01]
- What we discussed: [one line, e.g. an AI pilot for R&D data]
- Contact title: [e.g. Head of R&D Data]
- What I sell: [one line, e.g. AI data platform services — skip if you ran the start-here prompt]
- Workload or function (optional): [e.g. Artificial Intelligence & Data Science; blank uses the one closest to what I sell]

STEPS
1. Find [Company] by website and confirm the parent, not a subsidiary, brand or sister company. If it doesn't resolve, retry once by name; show the match and score. Use Draup's exact name.
2. Pull news since [Last contact date], newest first, 10 items: executive moves, M&A, partnerships, expansion, layoffs. Flag leadership changes in or above [Contact title]'s area. Fact-check each.
3. Pull up to 3 priorities in [Workload or function]; mark those sourced after [Last contact date].
4. Compare average monthly postings in [Workload or function], full months before vs after [Last contact date].
5. Pull the top 3 executives in the function now and check whether [Contact title] is still there.
6. Pick the one or two changes most relevant to [What we discussed] and decide: Reopen now (a change touches the topic), Reopen via new person (a new leader owns it), or Wait (nothing material; set a date).

OUTPUT
- Bottom line: 2 sentences — the answer and what it means for [What I sell]. Start with the verdict and one dated reason.
- Recommended next step: who (name and full title), what to do and why now (one dated fact); if neither, say so and name the title to look for.
- "Check before sending" (directly above the copy): single-source or disputed facts the copy leans on and any "verify" profile, with what to check; or "none".
- Re-engagement email: subject (6 words max), body (90 words max): the change; one clause recalling [What we discussed]; a question on whether it changes their thinking; one small ask.
- Break-up email (60 words max): a polite close that asks permission ("shall I close this out for now?").
- New-person version (70 words max), only if a new leader appeared.
- Table "What changed" (newest first): Date | Change | Type | Relevance | Fact check.
- Detail: sources; hiring before and after; Gaps (to ask in discovery).

RULES
- No guilt or pressure: never "I've tried several times", "just checking in" or "did you get my email".
- Pose hiring shifts as a question, never a claim, and without counts.
- Copy: one ask; no flattery, "I noticed", hype, exclamation marks or fiscal quarters; pose links to their plans as questions; cite only public sources, never Draup or how you found them.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Date every fact. If Draup has no data, write "Not in Draup"; never fill gaps from memory. If a name returns nothing, retry once with Draup's spelling and say which worked.
- Hiring and news data cover 12 months; if my date is older, say so.
- News: [Company] must be the actor; drop stock chatter, charity, sponsorships, awards, political commentary, passing mentions, look-alikes, sister companies and re-dated stories; keep incidents or regulatory items bearing on What I sell. Give source and headline.
- Fact check: tag each fact Confirmed (company announcement, filing or 2+ sources), Single source or Conflicting; keep single-source numbers and disputed names or dates out of copy.
- If [Company] sells technology or services, drop priorities, news and hiring about its own products before choosing an angle.
- People (professional information only): check each full title against the function; flag subsidiary or branch staff and mark any C-level profile whose tenure or past employers don't fit the parent "verify" (kept out of copy). Never show or use the demographic fields (gender, ethnicity, age), emails, phones or social links some profiles carry.
- Phone-first: bottom line, next step and copy first; at most 2 tables (5 columns, 10 rows); the rest under "Detail". About 420 words including tables.
```

### Quick version

```text
Bottom line first (reopen now, reopen via a new person, or wait) and the next step with a named person. List confirmed changes at [Company] since [Last contact date], then write a 90-word re-engagement email and a 60-word break-up email.
```

### Follow-ups

- Write a LinkedIn message for the new leader instead of an email.
- If they reply "not now", draft a 2-line response and a reminder for 90 days.
- Run the same check for my other stalled accounts: [websites].
- Find a second source for the top change so I can name it in the email.

### Tips

- The break-up email works best after one re-engagement attempt; send it about a week later.
- A new leader in the buyer's chain is often the strongest reason to reopen, and a reason to write to both people.

## One-page brief before a C-level meeting

- **id:** `outreach-exec-briefing`
- **What you get:** A one-page, send-ahead briefing note for a C-level meeting (what you understand they're working on, what you'll bring, a 30-minute agenda and two questions), built only on confirmed facts, with a cover email and a private prep sheet of sensitivities.
- **Use it when:** You have a meeting booked with a C-level executive and want to send a short note 24 to 48 hours ahead that shows you've done the work.
- **Team and stage:** Sales › Discovery & meetings; AM & CS › QBR / EBR
- **Format:** Chat answer (any AI)
- **Best for:** Account Executive, Account & Customer Success Manager, Sales Leader & RevOps, Services, SI & Staffing Seller
- **Time:** 2–4 min
- **Inputs:** Company (e.g. contosoconsumer.com); Executive title (e.g. Chief Digital and Marketing Officer); Meeting purpose (e.g. first meeting on creator-marketing measurement); What I sell (e.g. marketing mix and attribution analytics); Business function (optional) (e.g. Sales & Marketing); Proof point (optional) (e.g. improved media ROI for Contoso Retail)

### Detailed prompt

```text
Act as my executive-briefing writer. Use Draup for Sales for every fact. Don't use outside knowledge unless I ask, and label it if you do.

INPUTS (edit these)
- Company: [website, e.g. contosoconsumer.com]
- Executive title: [e.g. Chief Digital and Marketing Officer]
- Meeting purpose: [one line, e.g. first meeting on creator-marketing measurement]
- What I sell: [one line, e.g. marketing mix and attribution analytics — skip if you ran the start-here prompt]
- Business function (optional): [e.g. Sales & Marketing; blank uses the executive's function]
- Proof point (optional): [e.g. improved media ROI for Contoso Retail]

STEPS
1. Find [Company] by website and confirm the parent, not a subsidiary, brand or sister company. If it doesn't resolve, retry once by name; show the match and score. Use Draup's exact name.
2. Pull latest revenue and EBITDA with year-on-year growth and fiscal year.
3. Pull 90 days of news, newest first, 15 items: deals, executive moves, M&A, investment, expansion, layoffs. Check each item matches its category; set aside divestments, cuts and disputes as sensitivities; fact-check the rest.
4. Pull up to 4 [Business function] priorities, newest quarter first.
5. Pull one page of 10 executives in the function and confirm who holds [Executive title]; if no one does, say so in the Bottom line and use the closest C-level title.
6. Choose the 3 Confirmed points most relevant to [Meeting purpose] and build the note.

OUTPUT
- Bottom line: 2 sentences — the answer and what it means for [What I sell].
- Recommended next step: who (name and full title), what to do and why now (one dated fact); if neither, say so and name the title to look for.
- "Check before sending" (directly above the copy): single-source or disputed facts the copy leans on and any "verify" profile, with what to check; or "none".
- Briefing note (350 words max), ready to send: title line; "Why we're meeting" (1 sentence); "What we understand you're working on" (3 bullets, each with a public source and date); "What we'll bring" (3 bullets, no claims beyond [Proof point]); "Proposed agenda" (30 minutes, 3 items with minutes); "Two questions we'd value your view on".
- Cover email: 60 words max, one ask (confirm the agenda or add to it).
- Detail (prep, not to send): financials (Metric | Fiscal year | Value in reporting currency | YoY); dated, sourced news; "Don't raise unless they do" (sensitive items, why); Gaps (to ask in discovery).

RULES
- Use financials only as private context; never describe results as weak or declining in the note.
- Quote priorities in the company's own words where possible, never Draup's summaries as quotes.
- Copy: one ask; no flattery, "I noticed", hype, exclamation marks or fiscal quarters; pose links to their plans as questions; cite only public sources, never Draup or how you found them.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Date every fact. If Draup has no data, write "Not in Draup"; never fill gaps from memory. If a name returns nothing, retry once with Draup's spelling and say which worked.
- News: [Company] must be the actor; drop stock chatter, charity, sponsorships, awards, political commentary, passing mentions, look-alikes, sister companies and re-dated stories; keep incidents or regulatory items bearing on What I sell. Give source and headline.
- Fact check: tag each fact Confirmed (company announcement, filing or 2+ sources), Single source or Conflicting; keep single-source numbers and disputed names or dates out of copy.
- Quarter and year labels follow the company's fiscal calendar and can run ahead of the calendar year; say so when they do.
- If [Company] sells technology or services, drop priorities, news and hiring about its own products before choosing an angle.
- People (professional information only): check each full title against the function; flag subsidiary or branch staff and mark any C-level profile whose tenure or past employers don't fit the parent "verify" (kept out of copy). Never show or use the demographic fields (gender, ethnicity, age), emails, phones or social links some profiles carry.
- Phone-first: bottom line, next step and copy first; at most 2 tables (5 columns, 10 rows); the rest under "Detail". About 500 words including tables.
```

### Quick version

```text
Bottom line and next step first. Build a send-ahead one-page note for a [Executive title] at [Company]: 3 confirmed, dated things they're working on, what we'll bring, a 30-minute agenda, two questions, a 60-word cover email and private sensitivities.
```

### Follow-ups

- Turn the note into a 3-slide opening deck for the meeting.
- Write the follow-up email I'll send after the meeting, leaving blanks for what they said.
- Add a short section on what two peers are doing on the same priority.
- Who else from their team should I invite, by name and title?

### Tips

- Send the note 24 to 48 hours ahead; it often gets forwarded to the people the executive wants in the room.
- Keep the sensitivities list handy: a divestment or reorganisation is often on the executive's mind even if it's not on your agenda.
