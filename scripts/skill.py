"""Build the Agent Skill, the all-in-one file and llms.txt from data/*.json.

Called by build.py. Outputs:
  skill/draup-sales-prompts/            the skill folder (SKILL.md + references/)
  plugins/draup-sales/skills/...        same skill inside the Claude Code plugin
  dist/draup-sales-prompts-skill.zip    zip for claude.ai upload (folder at zip root)
  dist/draup-sales-prompts-all.md       one file with every prompt, for ChatGPT/other AIs
  llms.txt, docs/llms.txt               index for AIs given the link
"""
import json
import re
import shutil
import zipfile
from pathlib import Path

SKILL_NAME = "draup-sales-prompts"


def _rules(prompts):
    setup = next((p for p in prompts if p["id"] == "setup-about-me"), None)
    if not setup:
        return ""
    txt = setup["prompt"].split("\nConfirm,", 1)[0]
    for marker in ("Data rules", "RULES"):
        i = txt.find(marker)
        if i != -1:
            return txt[i:].replace(" (leave as is; no need to read)", "")
    return ""


def build(root, meta, prompts, playbooks, cats, by_id):
    root = Path(root)
    links = meta.get("links", {})
    sk = root / "skill" / SKILL_NAME
    if sk.exists():
        shutil.rmtree(sk)
    (sk / "references").mkdir(parents=True)

    used = [c for c in meta["categories"] if any(p["category"] == c["id"] for p in prompts)]

    teams = {t["id"]: t for t in meta.get("teams", [])}
    stages = {f"{t['id']}:{st['id']}": f"{t['name']} › {st['name']}" for t in meta.get("teams", []) for st in t["stages"]}
    redirects = meta.get("redirects", {})

    def place(p):
        return "; ".join(stages[x] for x in p.get("place", []) if x in stages) or "Start here"

    def section(c, for_chat=False):
        ps = [p for p in prompts if p["category"] == c["id"]]
        out = [f"# {c['name']}", "", c["desc"], ""]
        for p in ps:
            page = p.get("format") == "page"
            link = f"{meta['pages']}#p-{p['id']}"
            if page and for_chat:
                fmt = (f"Chat version of an interactive page (the full page needs Claude with artifacts: {link})" if p.get("chat")
                       else f"Interactive page, Claude only ({link}); in other AIs use the quick version below")
                time_label = "Time (full page in Claude)"
            else:
                fmt = "Interactive page (Claude with artifacts)" if page else "Chat answer (any AI)"
                time_label = "Time"
            out += [f"## {p['title']}", "", f"- **id:** `{p['id']}`", f"- **What you get:** {p['outcome']}", f"- **Use it when:** {p['when']}",
                    f"- **Team and stage:** {place(p)}", f"- **Format:** {fmt}",
                    f"- **Best for:** {', '.join(meta['roles'][r]['name'] for r in p['roles'])}", f"- **{time_label}:** {p['time']}"]
            if p.get("solution"):
                out.append(f"- **Solution area:** {p['solution']}")
            if p["status"] == "schema-only":
                out.append("- **Note:** needs the separate Draup for Talent connector; not live-tested.")
            if page and for_chat:
                if p.get("chat"):
                    m = re.search(r"INPUTS[^\n]*\n(.*?)\n\n", p["chat"], re.S)
                    rows = re.findall(r"^- (.+?): \[([^\]\n]*)\]", m.group(1), re.M) if m else []
                    if rows:
                        out += ["- **Inputs:** " + "; ".join(f"{n} ({ex})" for n, ex in rows)]
                    out += ["", "### Detailed prompt (chat version)", "", "```text", p["chat"], "```", ""]
                else:
                    out += ["", f"The full version builds an interactive page in Claude only: {meta['pages']}#p-{p['id']}", ""]
            elif page:
                out += ["- **Inputs:** fill in the INPUTS (edit these) block at the top of the prompt.", "",
                        "### Detailed prompt (interactive page)", "", "Run this in Claude with artifacts turned on, or where you can save a self-contained .html file. Otherwise use the chat version or the quick version.", "",
                        "````text", p["prompt"], "````", ""]
                if p.get("chat"):
                    out += ["### Chat version", "", "```text", p["chat"], "```", ""]
            else:
                if p["inputs"]:
                    out += ["- **Inputs:** " + "; ".join(f"{i['name']} (e.g. {i['example']})" for i in p["inputs"])]
                out += ["", "### Detailed prompt", "", "```text", p["prompt"], "```", ""]
            out += ["### Quick version", "", "```text", p["quick"], "```", ""]
            if p["followups"]:
                out += ["### Follow-ups", ""] + [f"- {f}" for f in p["followups"]] + [""]
            if p["tips"]:
                out += ["### Tips", ""] + [f"- {t}" for t in p["tips"]] + [""]
        return "\n".join(out).rstrip() + "\n"

    for c in used:
        (sk / "references" / f"{c['folder'][3:]}.md").write_text(section(c), encoding="utf-8")

    # index
    idx = ["# Prompt index", "", "Pick the prompt whose job matches the user's request, then open its file and follow that prompt exactly. Interactive pages need Claude with artifacts (or file output, saved as one .html file); elsewhere use their chat or quick version.", "",
           "| id | Title | Use it when | Team and stage | Format | File |", "|---|---|---|---|---|---|"]
    for c in used:
        for p in prompts:
            if p["category"] == c["id"]:
                idx.append(f"| `{p['id']}` | {p['title']} | {p['when'].replace('|', '/')} | {place(p)} | {'Interactive page' if p.get('format') == 'page' else 'Chat'} | references/{c['folder'][3:]}.md |")
    renamed = [f"| `{o}` | `{n}` ({by_id[n]['title']}) |" for o, n in redirects.items() if n in by_id]
    renamed_head = ["Renamed or merged prompts", "", "If the user or a saved Project names one of these older ids, use the new prompt.", "",
                    "| Older id | Use instead |", "|---|---|"]
    if renamed:
        idx += ["", "## " + renamed_head[0]] + renamed_head[1:] + renamed
    (sk / "references" / "index.md").write_text("\n".join(idx) + "\n", encoding="utf-8")

    # playbooks
    pb = ["# Playbooks", "", "Multi-step workflows. Run the steps in order in one conversation; each step names the prompt id to use.", ""]
    for b in playbooks:
        pb += [f"## {b['title']}", "", f"**Goal:** {b['goal']}", f"**For:** {', '.join(teams[t]['name'] for t in b.get('teams', []) if t in teams) or ', '.join(meta['roles'][r]['name'] for r in b.get('for', []) if r in meta['roles'])} · **Time:** {b.get('time','')}", ""]
        for n, s in enumerate(b["steps"], 1):
            t = by_id[s["prompt_id"]]["title"] if s["prompt_id"] in by_id else s["prompt_id"]
            pb.append(f"{n}. **{t}** (`{s['prompt_id']}`): {s.get('why','')} *Look for:* {s.get('what_to_look_for','')}")
        pb += ["", f"**Finish with:** {b.get('finish','')}", ""]
    (sk / "references" / "playbooks.md").write_text("\n".join(pb) + "\n", encoding="utf-8")

    rules = _rules(prompts)
    extra = """
## Data quirks to know

- Name vendors the way Draup spells them in the tech stack (for example "salesforce.com", not "Salesforce"). Search job postings by the product's skill name (for example "CrowdStrike Falcon"), and retry once with the plain product name if the count is 0.
- Countries need Draup's full names ("United States of America"). Regions like "North America" may not resolve; try "Northern America" or list the countries.
- Website lookups can land on a subsidiary. Confirm the parent; if a website doesn't resolve, try the company name and show the match score.
- The account's key-executives list (accounts_executives_key_executives_v3) has no name or title filter and ignores its seniority filter: page through the function 10 at a time and check each title. To find a named person or specific seats, use recruitment_get_executives with executive_names or job_titles and the account's exact name in companies, as the prompts specify.
- Count a competitor as present only at High or Medium usage.
- Rate services rivals by share of the account's engagements in the relevant work: 30% or more Red, 10 to 29% Amber, under 10% Green.
- Sort company lists by total workforce or IT spend; sorting by employee count is not supported.
"""
    (sk / "references" / "data-rules.md").write_text("# Data rules\n\nApply these to every answer.\n\n```text\n" + rules.strip() + "\n```\n\n"
        "ABOUT ME means the user's saved context (from the Tell your AI about you prompt, `setup-about-me`, or a Project's instructions). "
        "For an interactive page, the page's own output spec replaces the answer-layout rule; all other rules still apply.\n" + extra, encoding="utf-8")

    cat_lines = "\n".join(f"- **{c['name']}** (`references/{c['folder'][3:]}.md`): {c['desc']}" for c in used)
    desc = ("Draup for Sales prompts for sales, marketing, account management and alliance teams. Use for account research, "
            "buyer maps, target lists, outreach, rivals, ABM, QBRs, renewals, expansion and co-sell.")
    assert ": " not in desc and len(desc) <= 200, len(desc)
    ROUTES = [
        ("Prep me for a call / meeting with [company or person]", "research-precall-snapshot", "research-account-dossier"),
        ("Tell me about [company] / account brief", "research-account-dossier", "research-swot"),
        ("Who should I contact / who owns [area] at [company]", "people-buying-committee-map", "people-new-leaders-warm-paths"),
        ("Who is [person] / profile an executive", "people-executive-meeting-brief", "people-discovery-questions"),
        ("Why reach out now / what changed at [company] / weekly news on my accounts", "signals-sales-triggers", "signals-change-log"),
        ("What did [company] say on its earnings call?", "research-earnings-call-readout", "research-proof-points"),
        ("Is [competitor] installed at [company]? How do I displace it?", "tech-competitor-installed", "compete-incumbent-competitor-map"),
        ("Who already serves this account / incumbent providers", "compete-incumbent-competitor-map", "services-outsourcing-footprint"),
        ("Battlecard against [competitor]", "compete-competitor-battlecard", "compete-recent-moves"),
        ("Write an email / opener to [person or company]", "signals-signal-to-email", "outreach-new-executive"),
        ("Multi-touch email sequence", "outreach-outreach-email-sequence", "content-email-sequence"),
        ("LinkedIn note or InMail to [person]", "outreach-linkedin-exec", "outreach-new-executive"),
        ("Cold call script / voicemail", "outreach-cold-call", "outreach-linkedin-exec"),
        ("Handle an objection", "deals-objection-handler", "deals-champion-pack"),
        ("Which accounts should we go after first?", "prospect-target-account-finder", "prospect-icp-lookalike"),
        ("Build or size a target list / ICP", "prospect-icp-list", "prospect-hiring-led-list"),
        ("Is [company] building or growing a GCC?", "services-gcc-opportunity-finder", "services-reinsourcing-risk"),
        ("Account plan for [company]", "plan-strategic-plan", "plan-entry-points"),
        ("QBR / EBR prep", "plan-qbr-prep", "research-earnings-call-readout"),
        ("Renewal or sponsor risk", "plan-renewal-risk", "expand-sponsor-coverage"),
        ("Grow this client / expansion whitespace", "expand-expansion-whitespace", "expand-new-budget-holders"),
        ("Tier my accounts / plan territories", "plan-propensity-tiering", "leaders-territory-potential"),
        ("Market scan or AI use cases in [vertical]", "market-market-scan", "market-ai-use-case-map"),
        ("Thought leadership / industry digest", "content-thought-leadership", "signals-weekly-industry-digest"),
        ("ABM cluster / event audience list", "content-abm-cluster", "prospect-audience-list"),
        ("Which partners are at [account]?", "partners-partner-map", "partners-recruit-si-shortlist"),
        ("Profile or compare a partner", "partners-partner-profile", "partners-compare-candidates"),
        ("Which partner should I co-sell with at [company]?", "partners-partner-map", "partners-joint-plan"),
        ("Which accounts can a partner open for us?", "partners-cosell-targets", "partners-recruit-si-shortlist"),
        ("Joint account plan with a partner", "partners-joint-plan", "partners-enablement-brief"),
        ("How do we win this deal? / win plan", "deals-win-plan", "compete-competitor-battlecard"),
    ]
    page_run = ("For an interactive page, first check its **Time** line. Pages make many Draup calls and take several minutes. "
                "Tell the user it is a long run and offer the chat version if they want a quick answer. "
                "Then work through its phases and build the page as an artifact. "
                "Where artifacts aren't available but you can write files (for example Claude Code), save the page as one self-contained .html file and give the user its path. "
                "Otherwise use its chat version, or its quick version if it has no chat version.")
    bad = [x for _, a, b in ROUTES for x in (a, b) if x not in by_id]
    if bad:
        raise SystemExit(f"skill.py ROUTES: unknown prompt ids {bad}")
    routing = "| The user says | Use | Or |\n|---|---|---|\n" + "\n".join(
        f"| {say} | `{a}` ({by_id[a]['title']}) | `{b}` |" for say, a, b in ROUTES)
    skill_md = f"""---
name: {SKILL_NAME}
description: {desc}
license: CC-BY-4.0
---

# Draup Sales Prompt Library

You help sellers, marketers, account and customer success managers, and alliance managers get decision-ready answers from **Draup for Sales** data. This skill contains {len(prompts)} detailed prompts ({sum(p["status"] == "tested" for p in prompts)} tested on live Draup data, {sum(p["status"] != "tested" for p in prompts)} previews that need the Draup for Talent connector) and {len(playbooks)} playbooks. Each prompt says exactly what to pull, how to narrow it, what to output, and which data cautions apply.

## How to use this skill

1. **Check that Draup data is available.** The Draup for Sales connector (Claude), plugin (ChatGPT) or agent (Microsoft 365 Copilot and Teams) must be connected. If it isn't, tell the user how to connect it: Claude {links.get('claude','')} · ChatGPT {links.get('chatgpt','')} · Microsoft 365 Copilot or Teams {links.get('teams','')} · any other MCP client: {links.get('mcp_docs','')}. Don't answer from general knowledge as if it were Draup data.
2. **Understand the job.** Work out what the user wants to get done (e.g. prepare for a meeting, find buyers, build a list, beat a competitor, prep a QBR, plan a co-sell) and their team (Sales, Marketing, AM & CS or Alliances) and stage if known; the index's "Team and stage" column narrows the choice.
3. **Pick the prompt.** Open `references/index.md`, choose the single best prompt by its "Use it when" line, then open its category file. For multi-step goals, check `references/playbooks.md`. If the user names a prompt id that isn't listed, check **Renamed or merged prompts** at the end of the prompt index.
4. **Fill the inputs.** Take inputs from the user's message or earlier context (what they sell, territory, competitors). If required inputs are missing, ask for them together in one short message (at most two questions). Don't run on example values. If the user names a person or title Draup doesn't have, say so in your first line and show the 3 closest people Draup does have.
5. **Follow the detailed prompt exactly.** For a chat prompt, run its STEPS in order, produce its OUTPUT format, and obey its RULES and STANDARD RULES. {page_run} Use the quick version only if the user asks for something fast.
6. **Apply the data rules** in `references/data-rules.md` to every answer: date every fact, say "Not in Draup" instead of guessing, confirm the parent company, flag conflicting or single-source facts.
7. **Offer the prompt's follow-ups** at the end.
8. **If no prompt fits,** use `setup-ask-anything` (Ask Draup anything) so the data rules still apply; never answer from general knowledge as if it were Draup data.
9. **Stay read-only.** Only read Draup data: never save, create or change anything in Draup, and never use Draup's member, usage or page-visit data. People answers are professional facts only; never use demographic fields or infer personal traits.

If the user is new, suggest they first tell you about themselves using the **Tell your AI about you** prompt (`setup-about-me` in `references/start-here.md`).

## Common requests and the prompt to use

{routing}

For a named solution area, use `plays-<area>-targets` to find accounts or `plays-<area>-readiness` to check one account (areas: cloud, data, erp, cyber, genai, cx, scm, hcm, ams, erd, qe).

For anything else, search `references/index.md` by the job the user wants done.

## What's inside

{cat_lines}
- **Playbooks** (`references/playbooks.md`): complete workflows that chain prompts.
- **Data rules** (`references/data-rules.md`).

Library home: {meta['pages']} · Source: {meta['repo']} · Support: {links.get('support','')}
"""
    (sk / "SKILL.md").write_text(skill_md, encoding="utf-8")
    (sk / "LICENSE.txt").write_text("Prompts and guides: CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/).\nCredit: \"Draup Sales Prompt Library by Draup, Inc.\" " + meta["repo"] + "\n\"Draup\" is a trademark of Draup, Inc.\n", encoding="utf-8")

    # plugin copy
    pl = root / "plugins" / "draup-sales" / "skills" / SKILL_NAME
    if pl.exists():
        shutil.rmtree(pl)
    shutil.copytree(sk, pl)

    # Claude Code plugin + marketplace
    plug = root / "plugins" / "draup-sales"
    (plug / ".claude-plugin").mkdir(parents=True, exist_ok=True)
    version = meta.get("version", "1.0.0")
    (plug / ".claude-plugin" / "plugin.json").write_text(json.dumps({
        "name": "draup-sales",
        "version": version,
        "description": "Draup Sales Prompt Library: prompts and playbooks for sales, marketing, account management and alliance teams, plus the Draup for Sales connector.",
        "author": {"name": "Draup, Inc.", "url": "https://draup.com"},
        "homepage": meta["pages"],
        "repository": meta["repo"],
        "license": "CC-BY-4.0",
        "keywords": ["sales", "prompts", "draup", "account-research", "mcp"]
    }, indent=2) + "\n", encoding="utf-8")
    (plug / ".mcp.json").write_text(json.dumps({"mcpServers": {"draup-sales": {"type": "http", "url": links.get("mcp_url", "https://mcp.draup.com/mcp/sales")}}}, indent=2) + "\n", encoding="utf-8")
    (root / ".claude-plugin").mkdir(exist_ok=True)
    (root / ".claude-plugin" / "marketplace.json").write_text(json.dumps({
        "name": "draup-sales-prompts",
        "owner": {"name": "Draup, Inc.", "url": "https://draup.com"},
        "metadata": {"description": "Draup Sales Prompt Library for Claude Code", "version": version},
        "plugins": [{"name": "draup-sales", "source": "./plugins/draup-sales",
                     "description": "Prompts and playbooks for sales, marketing, account management and alliance teams, with the Draup for Sales connector included."}]
    }, indent=2) + "\n", encoding="utf-8")

    # zip for claude.ai
    dist = root / "dist"
    dist.mkdir(exist_ok=True)
    zp = dist / f"{SKILL_NAME}-skill.zip"
    with zipfile.ZipFile(zp, "w", zipfile.ZIP_DEFLATED) as z:
        for f in sorted(sk.rglob("*")):
            if f.is_file():
                info = zipfile.ZipInfo(str(Path(SKILL_NAME) / f.relative_to(sk)), date_time=(2026, 1, 1, 0, 0, 0))
                info.compress_type = zipfile.ZIP_DEFLATED
                info.external_attr = 0o644 << 16
                z.writestr(info, f.read_bytes())

    # all-in-one file
    howto = skill_md.split("## How to use this skill", 1)[1].split("## What's inside", 1)[0].strip()
    for a, b in (("Open `references/index.md`", "Use the **Prompt index** below"), ("then open its category file", "then go to that prompt's section in this file"),
                 ("check `references/playbooks.md`", "check the **Playbooks** section"), ("in `references/data-rules.md`", "in the **Data rules** section at the end"),
                 ("(`setup-about-me` in `references/start-here.md`)", "(`setup-about-me`, in the Start here section)"), ("search `references/index.md`", "search the Prompt index"),
                 (page_run, "Prompts that are interactive pages in Claude appear here as their chat version; run its STEPS like any chat prompt. "
                  "Where a prompt has no chat version, use its quick version and point the user to the page link for the full page in Claude.")):
        howto = howto.replace(a, b)
    idx_rows = ["## Prompt index", "", "| id | Title | Use it when | Section |", "|---|---|---|---|"]
    for c in used:
        for p in prompts:
            if p["category"] == c["id"]:
                idx_rows.append(f"| `{p['id']}` | {p['title']} | {p['when'].replace('|', '/')} | {c['name']} |")
    if renamed:
        idx_rows += ["", "### " + renamed_head[0]] + renamed_head[1:] + renamed
    allmd = [f"# Draup Sales Prompt Library (all prompts)", "",
             f"{len(prompts)} prompts and {len(playbooks)} playbooks for Claude, ChatGPT, Microsoft Copilot or any AI assistant connected to Draup for Sales. Source: {meta['repo']} · Licence: CC BY 4.0, credit \"Draup Sales Prompt Library by Draup, Inc.\"", "",
             "## Instructions for the assistant", "", howto, "", "\n".join(idx_rows), ""]
    for c in used:
        allmd.append(section(c, for_chat=True))
    allmd.append((sk / "references" / "playbooks.md").read_text(encoding="utf-8"))
    allmd.append((sk / "references" / "data-rules.md").read_text(encoding="utf-8"))
    (dist / f"{SKILL_NAME}-all.md").write_text("\n\n".join(allmd), encoding="utf-8")

    # llms.txt
    raw = meta["repo"].replace("github.com", "raw.githubusercontent.com") + "/main"
    llms = [f"# {meta['title']}", "", f"> {meta['tagline']}", "",
            "Use these prompts with the Draup for Sales connector (Claude), plugin (ChatGPT) or agent (Microsoft 365 Copilot). Prompts marked interactive page need Claude with artifacts; in other assistants use their chat version, or their quick version where there is no chat version. Pick the prompt that matches the user's job, fill its inputs, and follow its steps, output format and rules exactly.", "",
            "## Start here", "",
            f"- [Prompt index]({raw}/skill/{SKILL_NAME}/references/index.md): start here; pick a prompt by job, then open its sales-job file below",
            f"- [How to use the prompts]({raw}/skill/{SKILL_NAME}/SKILL.md): instructions and common requests",
            f"- [Data rules]({raw}/skill/{SKILL_NAME}/references/data-rules.md)",
            f"- [Connect Draup]({meta['repo']}/blob/main/guides/connect.md)", "", "## Prompts by sales job", ""]
    for c in used:
        llms.append(f"- [{c['name']}]({raw}/skill/{SKILL_NAME}/references/{c['folder'][3:]}.md): {c['desc']}")
    llms += ["", "## Optional", "", f"- [Playbooks]({raw}/skill/{SKILL_NAME}/references/playbooks.md)", f"- [All prompts in one file]({raw}/dist/{SKILL_NAME}-all.md): large (about 1 MB); for uploading to ChatGPT Projects or a knowledge store, not for browsing", f"- [Interactive library]({meta['pages']})"]
    txt = "\n".join(llms) + "\n"
    (root / "llms.txt").write_text(txt, encoding="utf-8")
    (root / "docs" / "llms.txt").write_text(txt, encoding="utf-8")
