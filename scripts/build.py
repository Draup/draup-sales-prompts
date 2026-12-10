#!/usr/bin/env python3
"""Build every human-facing file in this repo from data/*.json.

    python3 scripts/build.py            # validate + generate markdown, CSV, site, print HTML
    python3 scripts/build.py --check    # validate only (used in CI)
"""
import csv
import html
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
META = json.loads((DATA / "meta.json").read_text(encoding="utf-8"))
PROMPTS = json.loads((DATA / "prompts.json").read_text(encoding="utf-8"))
PLAYBOOKS = json.loads((DATA / "playbooks.json").read_text(encoding="utf-8")) if (DATA / "playbooks.json").exists() else []

CATS = {c["id"]: c for c in META["categories"]}
ROLES = META["roles"]
LAYERS = META["data"]
TEAMS = META.get("teams", [])
TEAM = {t["id"]: t for t in TEAMS}
STAGE = {f"{t['id']}:{s['id']}": (t, s) for t in TEAMS for s in t["stages"]}
BY_ID = {p["id"]: p for p in PROMPTS}
BY_TITLE = {p["title"].lower(): p for p in PROMPTS}


def _deid(text, own):
    def sub(m):
        pid = m.group(0).strip("`")
        if pid in BY_ID and pid != own:
            return "\u201c" + BY_ID[pid]["title"] + "\u201d"
        return m.group(0)
    return re.sub(r"`?\b(?:" + "|".join(sorted({p["category"] for p in PROMPTS}, key=len, reverse=True)) + r")-[a-z0-9-]+\b`?", sub, text)


for _p in PROMPTS:
    for _k in ("when", "outcome"):
        _p[_k] = _deid(_p.get(_k, ""), _p.get("id", ""))
    _p["tips"] = [_deid(t, _p["id"]) for t in _p.get("tips", [])]
    _p["followups"] = [_deid(t, _p["id"]) for t in _p.get("followups", [])]
REQUIRED = ["id", "category", "title", "outcome", "when", "roles", "data", "time", "inputs", "quick", "prompt", "followups", "tips", "tools", "status"]
TECH_WORDS = re.compile(r"\b(v3|payload|api|json|mcp__|response_data|get_[a-z_]+)\b", re.I)


def fail(msgs):
    print("\n".join("ERROR: " + m for m in msgs))
    sys.exit(1)


ADMIN_TOOLS = {"get_sales_landing_page_members", "user_engagement_duration", "top_visited_pages", "get_user_details",
               "get_user_custom_views", "add_new_project", "update_a_project", "update_user_projects_list", "save_search",
               "create_user_custom_views", "trending_data", "get_signals_data", "get_signals_trending_topics", "get_executives"}
PAGE_TOOLS = {"get_account_signals_v3", "get_outsourcing_engagement_details_v3", "talent_demand_visualize_job_post_ym_v3",
              "get_universe_companies_count_v3", "recruitment_get_executives", "talent_demand_visualize_digital_products_v3",
              "get_transcripts_copilot_data", "talent_demand_visualize_location_v3", "recruitment_get_executive_experience_v3",
              "recruitment_get_executive_bio_v3", "recruitment_get_executive_education_v3", "get_top_signals_v3",
              "get_account_intent_data_v3", "get_universe_suggestions_locations_v3"}
FICTIONAL_STEMS = ("contoso", "fabrikam", "northwind", "tailwind", "wideworld", "litware", "lamna", "woodgrove", "humongous",
                   "proseware", "relecloud", "consolidatedmessenger", "margies", "trey", "adatum", "coho", "adventure-works",
                   "wingtip", "tailspin", "fourthcoffee", "tessaline", "vanarsdel", "bestforyouorganics", "thephonecompany",
                   "citypowerandlight", "example")
SLUG_RE = re.compile(r"[a-z0-9-]+")
TITLE_REF = re.compile(r"\b(?:[Rr]un|[Uu]se|suggest)\s+[\"\u201c]([A-Z0-9][^\"\u201d]+)[\"\u201d]")
DOMAIN_RE = re.compile(r"\b((?:[a-z0-9-]+\.)+(?:com|net|org|io|ai|co|uk|de|in|biz|us))\b", re.I)
SECTIONS = ("INPUTS", "STEPS", "OUTPUT", "RULES")
PREVIEW_TAG = ' <span class="tag">Preview</span>'


def is_page(p):
    return p.get("format") == "page"


def fams(p):
    return p.get("data_core") or p.get("data", [])


def _strings(o):
    if isinstance(o, str):
        return [o]
    if isinstance(o, dict):
        return [x for k, v in o.items() for x in _strings(k) + _strings(v)]
    if isinstance(o, (list, tuple)):
        return [x for v in o for x in _strings(v)]
    return []


def _admin(o):
    return sorted(set(re.findall(r"[a-z_0-9]+", " ".join(_strings(o)).lower())) & ADMIN_TOOLS)


def _input_lines(text):
    m = re.search(r"(?:INPUTS \(edit these\)|=== INPUTS ===)\n(.*?)(?:\n\s*\n|\Z)", text, re.S)
    out = []
    for ln in (m.group(1).split("\n") if m else []):
        lm = re.match(r"^(?:- )?(.+?): \[(.*)\]\s*$", ln)
        if lm:
            out.append((lm.group(1), lm.group(2)))
    return out


def validate():
    errs, ids = [], set()
    titles = {}
    KNOWN_TOOLS = PAGE_TOOLS | {t for q in PROMPTS for t in q.get("tools", [])}
    stages = {f"{t['id']}:{s['id']}" for t in TEAMS for s in t["stages"]}
    for p in PROMPTS:
        pid = p.get("id", "<missing id>")
        for k in REQUIRED:
            if k not in p or p[k] in ("", None):
                errs.append(f"{pid}: missing {k}")
        if pid in ids:
            errs.append(f"{pid}: duplicate id")
        ids.add(pid)
        t = (p.get("title") or "").strip().lower()
        if t:
            if t in titles:
                errs.append(f"{pid}: duplicate title (same as {titles[t]})")
            titles[t] = pid
        if p.get("chat_alt") and (p["chat_alt"] not in BY_ID or is_page(BY_ID[p["chat_alt"]]) or not is_page(p) or p.get("chat")):
            errs.append(f"{pid}: chat_alt must name an existing non-page prompt, set only on a page prompt with no chat version")
        if p.get("category") not in CATS:
            errs.append(f"{pid}: unknown category {p.get('category')}")
        elif not pid.startswith(p["category"] + "-"):
            errs.append(f"{pid}: id must start with '{p['category']}-'")
        for r in p.get("roles", []):
            if r not in ROLES:
                errs.append(f"{pid}: unknown role {r}")
        for d in p.get("data", []) + p.get("data_core", []):
            if d not in LAYERS:
                errs.append(f"{pid}: unknown data family {d}")
        if TEAMS:
            if p.get("category") != "setup" and not p.get("place"):
                errs.append(f"{pid}: no team and stage")
            for pl in p.get("place", []):
                if pl not in stages:
                    errs.append(f"{pid}: unknown team and stage {pl}")
        if p.get("solution") and p["solution"] not in META.get("solutions", []):
            errs.append(f"{pid}: unknown solution {p['solution']}")
        if p.get("format", "chat") not in ("page", "chat"):
            errs.append(f"{pid}: format must be page or chat")
        plain = ["title", "outcome", "quick"] + ([] if is_page(p) else ["prompt"]) + (["chat"] if p.get("chat") else [])
        for field in plain:
            m = TECH_WORDS.search(p.get(field, ""))
            if m:
                errs.append(f"{pid}: technical word '{m.group(0)}' in {field}")
        for field in ("prompt", "quick", "chat"):
            if "```" in p.get(field, ""):
                errs.append(f"{pid}: {field} contains a code fence")
        chat = p.get("chat") or ("" if is_page(p) else p.get("prompt", ""))
        if chat and p.get("category") != "setup":
            for hd in SECTIONS:
                if hd not in chat:
                    errs.append(f"{pid}: {'chat version' if is_page(p) else 'prompt'} missing {hd} section")
        if is_page(p):
            if "INPUTS (edit these)" not in p["prompt"] and "=== INPUTS ===" not in p["prompt"]:
                errs.append(f"{pid}: page prompt missing its INPUTS block")
            if not p.get("about"):
                errs.append(f"{pid}: page prompt missing about")
        if _admin(p):
            errs.append(f"{pid}: uses an internal admin tool {_admin(p)}")
        if not SLUG_RE.fullmatch(str(pid)):
            errs.append(f"{pid}: id must use only a-z, 0-9 and -")
        for k in ("followups", "tips", "related"):
            if k in p and not p[k]:
                errs.append(f"{pid}: empty {k} list")
        inputs = p.get("inputs", [])
        for n, i in enumerate(inputs):
            if not i.get("name") or not i.get("example"):
                errs.append(f"{pid}: input {n + 1} needs a name and an example")
            if "optional" in i.get("name", "").lower() and not re.search(r"\(optional[^)]*\)", i.get("name", ""), re.I):
                errs.append(f"{pid}: input '{i.get('name')}' says optional outside '(optional ...)'")
        form = [i for i in inputs if not i.get("chat_only")]
        names = {bname(i.get("name", "")) for i in inputs} | {a for i in inputs for a in i.get("alias", [])}
        form_names = {bname(i.get("name", "")) for i in form} | {a for i in form for a in i.get("alias", [])}
        for tok in re.findall(r"\[([^\]\n]+)\]", p.get("quick", "")):
            if tok not in form_names:
                errs.append(f"{pid}: quick blank [{tok}] matches no form input")
        body = p.get("chat") or ("" if is_page(p) else p.get("prompt", ""))
        for tok in set(re.findall(r"\[([^\]\n]+)\]", body)):
            if tok not in names and any(n != tok and n.startswith(tok) for n in names):
                errs.append(f"{pid}: chat blank [{tok}] is a cut-off input name")
        if is_page(p):
            got = [nm for nm, _ in _input_lines(p.get("prompt", ""))]
            want = [i.get("name") for i in form]
            for nm in sorted(set(got) ^ set(want)):
                errs.append(f"{pid}: page INPUTS line '{nm}' does not match the inputs list")
            if len(got) != len(set(got)):
                errs.append(f"{pid}: page INPUTS block repeats a line")
            drift = sorted(t for t in set(re.findall(r"\b[a-z][a-z0-9]*(?:_[a-z0-9]+)+\b", p.get("prompt", ""))) if t in KNOWN_TOOLS and t not in p.get("tools", []))
            if drift:
                errs.append(f"{pid}: page calls tools missing from tools {drift}")
        for i in inputs:
            if re.match(r"(Competitor|Vendor)", i.get("name", ""), re.I):
                continue
            for d in DOMAIN_RE.findall(i.get("example", "")):
                if not any(st in d.lower() for st in FICTIONAL_STEMS):
                    errs.append(f"{pid}: input '{i.get('name')}' example uses a real-looking domain {d}")
        if "exec" in p.get("data", []) + p.get("data_core", []) or "accounts_executives_key_executives_v3" in p.get("tools", []):
            running = [("prompt", p.get("prompt", ""))] + ([("chat", p["chat"])] if is_page(p) and p.get("chat") else [])
            for label, txt in running:
                if not any(w in txt.lower() for w in ("demographic", "gender or ethnicity")):
                    errs.append(f"{pid}: reads executive profiles but its {label} text has no demographic-fields rule")
        refs = ["when", "outcome", "chat"] + ([] if is_page(p) else ["prompt"])
        texts = [p.get(k, "") for k in refs] + list(p.get("tips", [])) + list(p.get("followups", []))
        for t in texts:
            for ttl in TITLE_REF.findall(t):
                if ttl.lower() not in BY_TITLE:
                    errs.append(f"{pid}: refers to a prompt title that does not exist: \u201c{ttl}\u201d")
        if p.get("status") not in ("tested", "schema-only"):
            errs.append(f"{pid}: status must be tested or schema-only")
        if p.get("seller", "both") not in META.get("sellers", {"both": 1}):
            errs.append(f"{pid}: unknown seller {p.get('seller')}")
    for p in PROMPTS:
        for r in p.get("related", []):
            if r not in BY_ID:
                errs.append(f"{p['id']}: related id '{r}' not found")
    for code, ids_ in META.get("role_start", {}).items():
        for i in ids_:
            if i not in BY_ID:
                errs.append(f"role_start {code}: '{i}' not found")
    for i in META.get("featured", []) + [t["id"] for t in META.get("tasks", [])] + [x[1] for x in META.get("ui", {}).get("intents", [])] + META.get("recommended", []):
        if i not in BY_ID:
            errs.append(f"featured, tasks, intents or recommended: '{i}' not found")
    for i in META.get("recommended", []):
        if i in BY_ID and not is_page(BY_ID[i]):
            errs.append(f"recommended: '{i}' is not an interactive page")
    if META.get("ask") and META["ask"].get("id") not in BY_ID:
        errs.append(f"ask: '{META['ask'].get('id')}' not found")
    for t in TEAMS:
        for v in [t.get("id", ""), t.get("slug", "")] + [s.get("id", "") for s in t.get("stages", [])]:
            if not SLUG_RE.fullmatch(v or ""):
                errs.append(f"team {t.get('id')}: id, slug or stage id '{v}' must use only a-z, 0-9 and -")
    examples = json.loads((DATA / "examples.json").read_text(encoding="utf-8")) if (DATA / "examples.json").exists() else {}
    for k in examples:
        if k not in BY_ID:
            errs.append(f"examples.json: '{k}' not found")
    if _admin(examples):
        errs.append(f"examples.json: mentions an internal admin tool {_admin(examples)}")
    if _admin(META):
        errs.append(f"meta.json: mentions an internal admin tool {_admin(META)}")
    for old, new in META.get("redirects", {}).items():
        if new not in BY_ID or old in BY_ID:
            errs.append(f"redirect {old} -> {new} is broken")
    for pb in PLAYBOOKS:
        for s in pb.get("steps", []):
            if s.get("prompt_id") not in BY_ID:
                errs.append(f"playbook {pb.get('id')}: prompt_id '{s.get('prompt_id')}' not found")
            for k in ("why", "what_to_look_for"):
                for ttl in TITLE_REF.findall(_deid(s.get(k, ""), "")):
                    if ttl.lower() not in BY_TITLE:
                        errs.append(f"playbook {pb.get('id')}: refers to a prompt title that does not exist: \u201c{ttl}\u201d")
        if TEAMS:
            if not pb.get("teams"):
                errs.append(f"playbook {pb.get('id')}: no teams")
            for t in pb.get("teams", []):
                if t not in TEAM:
                    errs.append(f"playbook {pb.get('id')}: unknown team '{t}'")
        if _admin(pb):
            errs.append(f"playbook {pb.get('id')}: mentions an internal admin tool {_admin(pb)}")
    if errs:
        fail(errs)
    print(f"OK: {len(PROMPTS)} prompts, {len(PLAYBOOKS)} playbooks valid")


# ---------- helpers ----------
def slug(p):
    return p["id"][len(p["category"]) + 1:]


def ppath(p):
    return f"prompts/{CATS[p['category']]['folder']}/{slug(p)}.md"


def link(p, frm=""):
    rel = "../" * frm.count("/")
    return f"[{p['title']}]({rel}{ppath(p)})"


def roles_txt(p):
    return ", ".join(ROLES[r]["name"] for r in p["roles"])


def layers_txt(p):
    return ", ".join(LAYERS[d]["name"] for d in fams(p))


def write(rel, text):
    f = ROOT / rel
    f.parent.mkdir(parents=True, exist_ok=True)
    f.write_text(text.rstrip() + "\n", encoding="utf-8")


def esc_cell(s):
    return s.replace("|", "\\|").replace("\n", " ")


def in_cat(cid):
    return [p for p in PROMPTS if p["category"] == cid]


def featured():
    ids = META.get("featured") or []
    out = [BY_ID[i] for i in ids if i in BY_ID]
    if not out:
        out = [in_cat(c["id"])[0] for c in META["categories"] if in_cat(c["id"]) and c["id"] != "setup"]
    return out


START = next((p for p in PROMPTS if p["id"] == "setup-about-me"), None)
TALENT_NOTE = "> **Preview.** This prompt uses the separate **Draup for Talent** connector (pay, talent supply, hiring difficulty). It follows the documented data and was not live-tested for this release, so check results carefully."


# ---------- prompt pages ----------
ROLE_PRIMARY = {"AE": ["research", "people", "signals", "deals", "tech"], "SDR": ["signals", "outreach", "prospect", "people"],
                "AM": ["plan", "expand", "signals", "people"], "LEAD": ["leaders", "market", "plan", "prospect"],
                "MKT": ["content", "outreach", "market", "compete", "prospect"], "SE": ["tech", "plays", "research", "deals"],
                "SVC": ["services", "plays", "compete", "research", "people"], "PTN": ["partners", "services", "compete"]}

LK = META.get("links", {})


def nav(rel):
    up = "../" * rel.count("/")
    items = [("Home", f"{up}README.md"), ("Connect Draup", f"{up}guides/connect.md"), ("Use as a skill", f"{up}guides/use-as-a-skill.md"),
             ("All prompts", f"{up}README.md#find-prompts-by-team-and-stage"), ("Playbooks", f"{up}playbooks/README.md"),
             ("Glossary", f"{up}guides/glossary.md")]
    return " · ".join(f"[{t}]({u})" for t, u in items)


def place_txt(p, sep=", "):
    return sep.join(f"{STAGE[pl][0]['name']} › {STAGE[pl][1]['name']}" for pl in p.get("place", []) if pl in STAGE) or "Start here"


def format_txt(p):
    name = META.get("formats", {}).get(p.get("format", "chat"), {}).get("name", "Chat answer")
    if is_page(p):
        name += " + chat version" if p.get("chat") else " (Claude only)"
    return name


def chat_alt(p):
    a = BY_ID.get(p.get("chat_alt"))
    return a if a and not is_page(a) else None


def works_in(p, up=None):
    if not is_page(p):
        return "Claude, ChatGPT and Microsoft 365 Copilot with Draup for Sales switched on."
    alt = chat_alt(p)
    if p.get("chat"):
        chat = " For ChatGPT or Microsoft 365 Copilot, use the chat version below."
    elif alt and up is not None:
        chat = f" For ChatGPT or Microsoft 365 Copilot, use [{alt['title']}]({up}{ppath(alt)}) instead."
    elif alt:
        chat = f" For ChatGPT or Microsoft 365 Copilot, use \u201c{alt['title']}\u201d instead."
    else:
        chat = " A ChatGPT and Copilot version is not available yet."
    return "Claude only for the full prompt: it builds an interactive page as a Claude artifact, so turn artifacts on." + chat + " The quick version works in any AI."


def about_md(p, up=""):
    def sub(m):
        q = BY_TITLE.get(m.group(1).lower())
        if q and q["id"] != p["id"]:
            return f"[**{m.group(1)}**]({up}{ppath(q)})"
        return m.group(0)
    return re.sub(r"\*\*(.+?)\*\*", sub, p.get("about", ""))


def prompt_page(p):
    rel = ppath(p)
    up = "../" * rel.count("/")
    lines = [nav(rel), "", f"# {p['title']}", "", f"> **{p['outcome']}**", ""]
    lines += ["| Use it when | Team and stage | Format | Seller type | Time | Draup data |", "|---|---|---|---|---|---|",
              f"| {esc_cell(p['when'])} | {place_txt(p)} | {format_txt(p)} | {META.get('sellers', {}).get(p.get('seller', 'both'), 'Everyone')} | {p['time']} | {layers_txt(p)} |", ""]
    if p.get("solution"):
        lines += [f"**Solution area:** {p['solution']}", ""]
    if p["status"] == "schema-only":
        lines += [TALENT_NOTE, ""]
    if is_page(p):
        jump = " [Jump to the chat version](#chat-version-for-chatgpt-and-microsoft-365-copilot)." if p.get("chat") else ""
        lines += [about_md(p, up), "", f"**Works in:** {works_in(p, up)}{jump}", ""]
        lines += ["## 1. Fill in", "", "Edit these lines in the prompt's INPUTS block. Lines marked (optional) can be left blank; Claude works them out from Draup.", "",
                  "| Input | What to enter |", "|---|---|"]
        lines += [f"| `{esc_cell(i['name'])}` | {esc_cell(i['example'])} |" for i in p["inputs"] if not i.get("chat_only")]
        extra = [i for i in p["inputs"] if i.get("chat_only")]
        if extra:
            lines += ["", "The chat version also asks for:", "", "| Placeholder | What to enter |", "|---|---|"]
            lines += [f"| `[{esc_cell(bname(i['name']))}]` | {esc_cell(i['example'])} |" for i in extra]
        lines += ["", "## 2. Copy the prompt (Claude)", "", "Copy it with the button in the box's top-right corner, fill in the INPUTS block, and paste into a new Claude chat with artifacts on and Draup for Sales connected.", "",
                  "```text", p["prompt"], "```", ""]
        if p.get("chat"):
            lines += ["## Chat version for ChatGPT and Microsoft 365 Copilot", "",
                      "A structured answer in the chat instead of an interactive page. Replace the `[bracketed]` parts in its INPUTS block.", "", "```text", p["chat"], "```", ""]
    else:
        if p["category"] != "setup" and START:
            lines += [f"**Before you start:** [connect Draup for Sales]({up}guides/connect.md) in Claude, ChatGPT or Microsoft 365 Copilot, and run [{START['title']}]({up}{ppath(START)}) once in the chat so *What I sell*, territory and competitors fill in automatically.", ""]
        if p["inputs"]:
            lines += ["## 1. Fill in", "", "| Placeholder | Example |", "|---|---|"]
            lines += [f"| `[{esc_cell(i['name'])}]` | {esc_cell(i['example'])} |" for i in p["inputs"]]
            lines += [""]
        if p["id"] == "setup-claude-project":
            how = "Copy this into your Claude Project's instructions (or a ChatGPT Project's instructions) and fill in the `[bracketed]` parts once."
        else:
            how = "Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft 365 Copilot with Draup for Sales switched on."
        lines += ["## 2. Copy the detailed prompt", "", how, "", "```text", p["prompt"], "```", ""]
    lines += ["<details>", "<summary><b>In a hurry? Quick version</b></summary>", "", "```text", p["quick"], "```", "", "</details>", ""]
    if p["followups"]:
        intro = "Paste these into the same chat after the first answer (page or chat version)." if is_page(p) and p.get("chat") else "Paste these into the same chat after the first answer."
        lines += ["## 3. Keep going: follow-up prompts", "", intro, ""]
        for fu in p["followups"]:
            lines += ["```text", fu, "```", ""]
    if p["tips"]:
        lines += ["## Tips for better results", ""] + [f"- {t}" for t in p["tips"]] + [""]
    rel_links = [BY_ID[r] for r in p.get("related", []) if r in BY_ID]
    if rel_links:
        lines += ["## Related prompts", ""] + [f"- {link(r, rel)}: {r['outcome']}" for r in rel_links] + [""]
    lines += ["<details>", "<summary>Under the hood: Draup tools this prompt typically uses</summary>", "",
              ", ".join(f"`{t}`" for t in p["tools"]), "",
              f"Status: **{'tested live' if p['status']=='tested' else 'documented, not live-tested'}**. Prompt id: `{p['id']}`.", "", "</details>", "",
              "---", "", f"[Back to {CATS[p['category']]['name']}](README.md) · {nav(rel)}"]
    write(rel, "\n".join(lines))


def bname(n):
    return re.sub(r"\s*\(optional[^)]*\)", "", n, flags=re.I).strip()


def category_page(c):
    ps = in_cat(c["id"])
    rel = f"prompts/{c['folder']}/README.md"
    lines = [nav(rel), "", f"# {c['name']}", "", c["desc"], "", f"{len(ps)} prompts. Open one for its detailed prompt, quick version and follow-ups.", "",
             "| Prompt | What you get | Team and stage | Format |", "|---|---|---|---|"]
    for p in ps:
        tag = " *(Preview: Talent connector)*" if p["status"] == "schema-only" else ""
        lines.append(f"| [**{p['title']}**]({slug(p)}.md){tag} | {esc_cell(p['outcome'])} | {place_txt(p)} | {format_txt(p)} |")
    lines += ["", "---", "", nav(rel)]
    write(rel, "\n".join(lines))


def in_stage(pl):
    ps = [p for p in PROMPTS if pl in p.get("place", [])]
    return sorted(ps, key=lambda p: (not is_page(p), (p.get("place") or [None])[0] != pl))


def team_prompts(tid):
    seen, out = set(), []
    for st in TEAM[tid]["stages"]:
        for p in in_stage(f"{tid}:{st['id']}"):
            if p["id"] not in seen:
                seen.add(p["id"])
                out.append(p)
    return out


def team_pbs(tid):
    return [pb for pb in PLAYBOOKS if tid in pb.get("teams", [])]


def team_names(ids):
    return ", ".join(TEAM[i]["name"] for i in ids if i in TEAM)


def team_page(t):
    rel = f"teams/{t['slug']}.md"
    n = len(team_prompts(t["id"]))
    lines = [nav(rel), "", f"# Prompts for {t['name']}", "", f"**For:** {t['who']}.", "", f"> {t['q']}", "",
             f"{n} prompts across {len(t['stages'])} stages. Prompts marked **Interactive page** build a page in Claude; the rest give a chat answer in any AI.", ""]
    if START:
        lines += [f"**First:** [connect Draup for Sales](../guides/connect.md), then run {link(START, rel)} once per chat so every answer is tailored to what you sell.", ""]
    lines += ["| Stage | What it's for | Prompts |", "|---|---|---|"]
    lines += [f"| [{st['name']}](#{anchor(st['name'])}) | {st['desc']} | {len(in_stage(t['id'] + ':' + st['id']))} |" for st in t["stages"]] + [""]
    if META.get("trust_notes"):
        lines += ["> **Before you trust a number**"] + [f"> - {x}" for x in META["trust_notes"]] + [""]
    for st in t["stages"]:
        ps = in_stage(f"{t['id']}:{st['id']}")
        main = [p for p in ps if is_page(p) or not p.get("solution")]
        sol = [p for p in ps if p.get("solution") and not is_page(p)]
        lines += [f"## {st['name']}", "", st["desc"] + "."]
        if main:
            lines += ["", "| Prompt | What you get | Format | Time |", "|---|---|---|---|"]
            lines += [f"| {link(p, rel)}{' *(Preview: Talent connector)*' if p['status'] == 'schema-only' else ''} | {esc_cell(p['outcome'])} | {format_txt(p)} | {p['time']} |" for p in main]
        lines += [""]
        if sol:
            lines += ["<details>", f"<summary><b>By solution area ({len(sol)} prompt{'s' if len(sol) != 1 else ''})</b></summary>", "", "| Solution area | Prompt | Time |", "|---|---|---|"]
            lines += [f"| {esc_cell(p['solution'])} | {link(p, rel)}{' *(Preview: Talent connector)*' if p['status'] == 'schema-only' else ''} | {p['time']} |" for p in sol] + ["", "</details>", ""]
    pbs = team_pbs(t["id"])
    if pbs:
        lines += ["## Playbooks for you", ""] + [f"- [**{pb['title']}**](../playbooks/{pb['id']}.md): {pb['goal']}" for pb in pbs] + [""]
    if (ROOT / "pdf" / "teams" / f"{t['slug']}.pdf").exists():
        lines += [f"Prefer paper? [Download the {t['name']} cheat sheet (PDF)](../pdf/teams/{t['slug']}.pdf).", ""]
    lines += ["---", "", nav(rel)]
    write(rel, "\n".join(lines))


def anchor(name):
    return re.sub(r"[^a-z0-9 -]", "", name.lower()).replace(" ", "-")


def playbook_pages():
    if not PLAYBOOKS:
        return
    idx = [nav("playbooks/README.md"), "", "# Playbooks", "", "Playbooks chain several prompts into one complete workflow for sales, marketing, account and partner teams. Run the steps in one chat so each answer builds on the last.", "",
           "| Playbook | Goal | For | Time |", "|---|---|---|---|"]
    for pb in PLAYBOOKS:
        idx.append(f"| [**{pb['title']}**]({pb['id']}.md) | {esc_cell(pb['goal'])} | {team_names(pb.get('teams', []))} | {pb.get('time','')} |")
        rel = f"playbooks/{pb['id']}.md"
        lines = [nav(rel), "", f"# {pb['title']}", "", f"> **Goal:** {pb['goal']}", "",
                 f"**For:** {team_names(pb.get('teams', []))} · **Time:** {pb.get('time','')} · **Steps:** {len(pb['steps'])}", ""]
        if START:
            has_page = any(is_page(BY_ID[s["prompt_id"]]) for s in pb["steps"])
            lines += [f"**Step 0.** [Connect Draup for Sales](../guides/connect.md) and run {link(START, rel)} so your assistant knows what you sell. Then run the steps below in the same chat." + (" Interactive pages are long; if a page step runs out of room, start a new Claude chat and give it the same company and the earlier results." if has_page else ""), ""]
        for n, s in enumerate(pb["steps"], 1):
            p = BY_ID[s["prompt_id"]]
            lines += [f"## Step {n}. {p['title']}", ""]
            if is_page(p):
                alt = "use the quick version below or the chat version in the full prompt" if p.get("chat") else "use the quick version below"
                lines += [f"*Interactive page in Claude ({p['time']}). In ChatGPT or Microsoft 365 Copilot, {alt}.*", ""]
            lines += [s.get("why", ""), "", f"**Look for:** {s.get('what_to_look_for','')}", "",
                      f"Open the full prompt: {link(p, rel)}", "", "Quick version for any AI:" if is_page(p) else "Quick version:", "", "```text", p["quick"], "```", ""]
        lines += ["## What you finish with", "", pb.get("finish", ""), "", "---", "", nav(rel)]
        write(rel, "\n".join(lines))
    idx += ["", "---", "", nav("playbooks/README.md")]
    write("playbooks/README.md", "\n".join(idx))


# ---------- landing page ----------
def badge(label, msg, color, url=None, logo=None):
    q = lambda s: s.replace("-", "--").replace("_", "__").replace(" ", "%20").replace("&", "%26")
    img = f"https://img.shields.io/badge/{q(label)}-{q(msg)}-{color}" + (f"?logo={logo}" if logo else "")
    tag = f'<img src="{img}" alt="{label}: {msg}">'
    return f'<a href="{url}">{tag}</a>' if url else tag


def banner():
    tpl = (ROOT / "templates" / "banner.svg").read_text(encoding="utf-8")
    (ROOT / "assets" / "banner.svg").write_text(tpl.replace("{{N}}", str(len(PROMPTS))).replace("{{PB}}", str(len(PLAYBOOKS))), encoding="utf-8")


def readme():
    banner()
    n = len(PROMPTS)
    tested = sum(p["status"] == "tested" for p in PROMPTS)
    L = ['<p align="center"><img src="assets/banner.svg" alt="Draup Sales Prompt Library: ask Draup the questions that move deals" width="100%"></p>', ""]
    L += ['<p align="center">' + " ".join([
        badge("Claude", "Draup for Sales connector", "D97757", LK.get("claude"), "claude"),
        badge("ChatGPT", "Draup for Sales plugin", "10A37F", LK.get("chatgpt"), "openai"),
        badge("Microsoft 365 Copilot & Teams", "Draup for Sales agent", "4B53BC", LK.get("teams")),
        badge("prompts", str(n), "0b7476"), badge("playbooks", str(len(PLAYBOOKS)), "0b7476"),
        badge("license", "CC BY 4.0", "555", "LICENSE")]) + "</p>", ""]
    L += [f'<p align="center"><b>{META["tagline"]}</b></p>', "", f'<p align="center"><a href="{META["pages"]}"><b>Open the interactive library &rarr;</b></a></p>', ""]
    L += ['<p align="center">' + " · ".join([
        f'<a href="{LK.get("claude")}"><b>Add to Claude</b></a>', f'<a href="{LK.get("chatgpt")}"><b>Add to ChatGPT</b></a>', f'<a href="{LK.get("teams")}"><b>Add to Teams &amp; Copilot</b></a>', '<a href="guides/use-as-a-skill.md">Use as a skill</a>',
        '<a href="guides/connect.md#option-4-any-mcp-client-custom-connector">Other MCP clients</a>',
        f'<a href="{META["pages"]}">Interactive library</a>', '<a href="#download-the-guides">PDF guides</a>']) + "</p>", ""]
    L += ["## Start in 3 steps", "",
          "**1. Connect Draup to your AI.** About two minutes. You need a Draup account with Draup for Sales access.", "",
          "| You use | Do this |", "|---|---|",
          f"| **Claude** | [Add Draup for Sales from Claude's directory]({LK.get('claude')}), click **Connect** and sign in with your Draup account. |",
          f"| **ChatGPT** | [Add the Draup for Sales plugin]({LK.get('chatgpt')}) and sign in with your Draup account. |",
          f"| **Microsoft 365 Copilot or Teams** | [Get the Draup for Sales agent]({LK.get('teams')}) from the Microsoft Marketplace (your admin may need to approve it). |",
          "| **Claude Code, Cursor, VS Code or your own agent** | Add Draup as a custom MCP connector: [step-by-step setup](guides/connect.md#option-4-any-mcp-client-custom-connector). |", "",
          "> **Want your AI to pick the prompt for you?** Add the whole library as a skill. [See below](#use-the-whole-library-as-a-skill).", ""]
    if START:
        L += [f"**2. Tell your assistant about you, once.** Paste [{START['title']}]({ppath(START)}) at the top of a new chat with your role, offering, territory and competitors. In Claude you can save it in a Project so it's always on.", ""]
    L += [f"**3. Pick a task and fill in the boxes.** In the [interactive library]({META['pages']}), choose a task, type your details into the form and press **Copy prompt**; it remembers your details for next time. Then paste into your AI. Prefer GitHub? Open any prompt below and replace the `[brackets]`. No prompt fits? Use [Ask Draup anything](prompts/00-start-here/ask-anything.md).", "",
          "> Every answer opens with a two-line **bottom line** and closes with a **recommended next step** (who to contact, what to do, why now) and the **gaps** worth asking about in discovery.", ""]
    L += ["<details>", "<summary><b>How it works</b></summary>", "", "```mermaid", "flowchart LR",
          '    A["1. You paste a prompt<br/>and fill in the account"] --> B["2. Claude, ChatGPT or Copilot<br/>plans the research"]',
          '    B --> C["3. Draup for Sales<br/>returns live Draup data"]',
          '    C --> D["4. You get a decision-ready answer:<br/>bottom line, tables,<br/>next step, gaps"]', "```", "", "</details>", ""]
    L += ["## What you can do with it", "",
          "| Job | What you get |", "|---|---|",
          "| **Walk into every meeting prepared** | A one-page brief on any account in two minutes: size, money, priorities and recent moves. |",
          "| **Find the right people** | The buying committee, new leaders, and warm paths in through your existing customers. |",
          "| **Reach out at the right moment** | Hiring spikes, new tools, news and leadership changes, with dates so you know how fresh each one is. |",
          "| **Build better target lists** | Lists sized to your ICP, accounts using a competitor, companies hiring for what you sell. |",
          "| **Win services deals** | The incumbent providers, how deep they go, and where the wedge is. |",
          "| **Plan and grow accounts** | Account plans, risk checks, QBR prep and territory tiers backed by data. |",
          "| **Market and partner with data** | Market scans, lookalike lists, ABM clusters, event audiences, partner maps and joint account plans. |", ""]
    pages = [p for p in PROMPTS if is_page(p)]
    L += ["## Find prompts by team and stage", "",
          f"Prompts are grouped the way teams work: four teams, each with its own stages. Every stage starts with an **interactive page** for Claude, followed by quicker chat prompts that work in any AI. The [interactive library]({META['pages']}) has the same view with filters for format, seller type, Draup data and solution area.", ""]
    for t in TEAMS:
        L += [f"### [{t['name']}](teams/{t['slug']}.md)", "", f"*{t['who']}.* {t['q']}", "", "| Stage | What it's for | Start with | Prompts |", "|---|---|---|---|"]
        for st in t["stages"]:
            ps = in_stage(f"{t['id']}:{st['id']}")
            first = ", ".join(link(p) for p in ps if is_page(p)) or (link(ps[0]) if ps else "")
            L.append(f"| [**{st['name']}**](teams/{t['slug']}.md#{anchor(st['name'])}) | {st['desc']} | {first} | {len(ps)} |")
        L += [""]
    L += ["<details>", f"<summary><b>The {len(pages)} interactive pages for Claude</b></summary>", "",
          "Each one builds a shareable page as a Claude artifact from live Draup data: tabs, charts, a fact ledger and a method-and-gaps note. They need Claude with artifacts turned on. Most also come with a chat version for ChatGPT and Microsoft 365 Copilot.", "",
          "| Prompt | Team and stage | What you get |", "|---|---|---|"]
    L += [f"| {link(p)} | {place_txt(p, '; ')} | {esc_cell(p['outcome'])} |" for p in pages] + ["", "</details>", ""]
    L += ["<details>", f"<summary><b>{len(featured())} good prompts to start with</b></summary>", "", "| Prompt | What you get | Time |", "|---|---|---|"]
    L += [f"| {link(p)} | {esc_cell(p['outcome'])} | {p['time']} |" for p in featured()] + ["", "</details>", ""]
    L += ["<details>", "<summary><b>Browse by topic folder</b></summary>", "", "| Topic | What it covers | Prompts |", "|---|---|---|"]
    L += [f"| [**{c['name']}**](prompts/{c['folder']}/README.md) | {c['desc']} | {len(in_cat(c['id']))} |" for c in META["categories"] if in_cat(c["id"])] + ["", "</details>", ""]
    if PLAYBOOKS:
        L += ["## Playbooks: complete workflows", "", "Each playbook chains prompts into one end-to-end job. Run the steps in one chat.", "",
              "| Playbook | Goal | Time |", "|---|---|---|"]
        L += [f"| [**{pb['title']}**](playbooks/{pb['id']}.md) | {esc_cell(pb['goal'])} | {pb.get('time','')} |" for pb in PLAYBOOKS] + [""]
    L += ["## Use the whole library as a skill", "",
          "Give your AI all the prompts at once. Then ask in plain words (\"prep me for my call with Best For You Organics\") and it picks the right prompt, fills it in and follows it.", "",
          "| You use | Do this |", "|---|---|",
          "| **Claude** | Download the [skill zip](dist/draup-sales-prompts-skill.zip), then in Claude go to *Customize → Skills → + → Upload a skill*. |",
          "| **Claude Code** | `/plugin marketplace add Draup/draup-sales-prompts` then `/plugin install draup-sales@draup-sales-prompts` (also connects Draup). |",
          "| **ChatGPT** | Create a Project or custom GPT, upload [the one-file library](dist/draup-sales-prompts-all.md), and paste the [ready-made instructions](guides/use-as-a-skill.md#chatgpt-project-or-custom-gpt). |",
          f"| **Any AI that can browse** | Paste: *\"Use the Draup Sales Prompt Library at {LK.get('llms')} for my request.\"* |", "",
          "Step-by-step for each option, plus Claude Projects and Microsoft Copilot: [Use the library as a skill](guides/use-as-a-skill.md).", ""]
    L += ["## Download the guides", "", "Printable PDFs for sharing and offline reading:", "",
          "| Guide | What's inside |", "|---|---|",
          "| [**Quick-start guide**](pdf/draup-sales-prompts-quick-start.pdf) | How to connect, the start-here prompt, the 12 most useful quick prompts, and tips. |",
          "| [**Full prompt catalogue**](pdf/draup-sales-prompts-catalogue.pdf) | Every prompt by team and stage, with inputs, follow-ups and tips. Interactive pages are summarised; copy them online. |",
          "| [**Playbooks**](pdf/draup-sales-prompts-playbooks.pdf) | Step-by-step workflows for common sales jobs. |",
          "| [**Brief for your IT team**](pdf/draup-for-sales-connector-it-brief.pdf) | One page to share when IT blocks external connectors: what the connector can reach, the reviews it has passed and the controls admins keep. Also for [Draup for Talent](https://github.com/Draup/draup-talent-prompts/raw/main/pdf/draup-for-talent-connector-it-brief.pdf). |",
          "| **Team cheat sheets** | Each team's stages with their quick prompts: " + " · ".join(f"[{t['name']}](pdf/teams/{t['slug']}.pdf)" for t in TEAMS) + " |",
          "| [**Skill for Claude (zip)**](dist/draup-sales-prompts-skill.zip) · [**One-file library**](dist/draup-sales-prompts-all.md) | Use the whole library as a skill in Claude, ChatGPT or any AI. |", ""]
    L += ["## How every prompt is built", "",
          "There are two formats. **Interactive pages** are long Claude prompts that work through phases, collect every fact into one checked data block with its source, and render a page: tabs, charts, a fact ledger and a method-and-gaps tab. **Chat prompts** give a structured answer in any AI. Both are written to get a decision-ready answer, not a data dump. A chat prompt has four parts:", "",
          "| Part | What it does |", "|---|---|",
          "| **Inputs** | The few things you fill in, each with an example. |",
          "| **Steps** | Exactly which Draup data to pull, in what order, and how to narrow it. |",
          "| **Output** | The tables and sections you get back, with columns, top N and units spelled out. |",
          "| **Rules** | Guardrails that keep answers honest: every number is dated, and missing data says \"Not in Draup\" instead of a guess. |", "",
          f"{tested} of {n} prompts were tested live against Draup data on public companies. The other {n - tested} use the Draup for Talent connector and are marked *Preview*.", ""]
    L += ["## The data behind the prompts", "", "<details>", "<summary>What Draup data the prompts use</summary>", "", "| Draup data | What's in it |", "|---|---|"]
    L += [f"| **{v['name']}** | {v['desc']} |" for v in LAYERS.values()] + ["", "</details>", "",
          "How to read each data type: [Data guide](guides/data-guide.md) · Terms explained: [Glossary](guides/glossary.md) · Connection details: [Draup's MCP documentation](" + LK.get("mcp_docs", "") + ")", ""]
    L += ["## Good to know", "",
          "- **Your access applies.** Draup for Sales is read-only and shows what your Draup subscription covers.",
          "- **Before you trust a number:**"] + [f"  - {t}" for t in META.get("trust_notes", [])] + [
          "- **Keep customer data private.** Don't paste confidential CRM or customer data into prompts unless your company's AI policy allows it.",
          "- **Tested in Claude.** The prompts were tested in Claude. Chat prompts are written in plain language so they work with the ChatGPT plugin and Microsoft 365 Copilot too; interactive pages need Claude with artifacts turned on.", ""]
    L += ["## Help and contributing", "",
          f"- **Connection or access questions:** see [Connect Draup to your AI](guides/connect.md#troubleshooting) or email {LK.get('support', '')}.",
          "- **A prompt that could be better, or a new idea:** open an issue, or see [CONTRIBUTING.md](CONTRIBUTING.md) to submit a change.", ""]
    L += ["## License", "", "Prompts and guides: [Creative Commons Attribution 4.0](LICENSE). Code: [MIT](LICENSE-CODE). \"Draup\" is a trademark of Draup, Inc.; \"Claude\" is a trademark of Anthropic and \"ChatGPT\" of OpenAI. These licenses grant no trademark rights.", "",
          "Free to use, share and adapt, including at work, as long as you credit *\"Draup Sales Prompt Library by Draup, Inc.\"* and link back here. Data returned by Draup for Sales stays governed by your Draup agreement. Details: [NOTICE](NOTICE).", "",
          f"*Version {META['version']} · updated {META['updated']}*"]
    write("README.md", "\n".join(L))


def data_guide():
    L = ["# Data guide", "", "What each kind of Draup data contains, and how to read it so your answers are accurate.", ""]
    used = set()
    for k, v in LAYERS.items():
        ps = [p for p in PROMPTS if k in fams(p)]
        cand = sorted((p for p in ps if p["category"] != "setup"), key=lambda p: len(p["data"]))
        ex = [p for p in cand if p["id"] not in used][:4]
        ex += [p for p in cand if p not in ex][:4 - len(ex)]
        used |= {p["id"] for p in ex}
        L += [f"## {v['name']}", "", v["desc"], "", f"Used by {len(ps)} prompts, for example: " + ", ".join(link(p, 'guides/x') for p in ex) + ".", ""]
    L += [(ROOT / "templates" / "data-guide-reading.md").read_text(encoding="utf-8") if (ROOT / "templates" / "data-guide-reading.md").exists() else ""]
    write("guides/data-guide.md", "\n".join(L))


def export_csv():
    f = ROOT / "data" / "prompts.csv"
    with f.open("w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        w.writerow(["id", "team_and_stage", "format", "category", "title", "outcome", "when", "roles", "seller", "solution", "data", "time", "inputs", "quick_prompt", "detailed_prompt", "any_ai_prompt", "followups", "tips", "status"])
        for p in PROMPTS:
            w.writerow([p["id"], place_txt(p, "; "), format_txt(p), CATS[p["category"]]["name"], p["title"], p["outcome"], p["when"], roles_txt(p), p.get("seller", "both"), p.get("solution", ""), layers_txt(p), p["time"], " || ".join(f"{i.get('label') or i['name']}: {i['example']}" for i in p["inputs"]), p["quick"], p["prompt"], p.get("chat") or ("" if is_page(p) else p["prompt"]), " || ".join(p["followups"]), " || ".join(p["tips"]), p["status"]])


def site():
    tpl = (ROOT / "templates" / "site.html").read_text(encoding="utf-8")
    for key, fname in (("SVG_DRAUP", "draup-logo.svg"), ("SVG_CLAUDE", "claude.svg"), ("SVG_OPENAI", "openai.svg"), ("SVG_GITHUB", "github.svg"), ("SVG_TEAMS", "teams.svg"), ("SVG_COPILOT", "copilot.svg")):
        f = ROOT / "assets" / fname
        if not f.exists():
            tpl = tpl.replace("{{" + key + "}}", "")
            continue
        svg = f.read_text(encoding="utf-8")
        svg = re.sub(r"<title>.*?</title>", "", svg)
        if key != "SVG_DRAUP":
            svg = svg.replace("<svg ", '<svg aria-hidden="true" focusable="false" ', 1).replace('role="img" ', "")
        tpl = tpl.replace("{{" + key + "}}", svg)
    tpl = tpl.replace('<span class="ico"></span>', "")
    ex = json.loads((DATA / "examples.json").read_text(encoding="utf-8")) if (DATA / "examples.json").exists() else {}
    core = set(META.get("featured", [])) | {i for v in META.get("role_start", {}).values() for i in v} | {t["id"] for t in META.get("tasks", [])} | {p["id"] for p in PROMPTS if is_page(p)}
    out = []
    for p in PROMPTS:
        q = {k: v for k, v in p.items() if k not in ("tools", "merged_from", "chat_inputs")}
        if not TEAMS:
            prim = [r for r in p["roles"] if p["category"] in ROLE_PRIMARY.get(r, []) or p["id"] in META.get("role_start", {}).get(r, [])]
            q["primary"] = prim or p["roles"][:2]
        q["core"] = p["id"] in core
        if p["id"] in ex:
            q["example"] = ex[p["id"]]
        out.append(q)
    payload = {"meta": META, "prompts": out, "playbooks": PLAYBOOKS}
    js = json.dumps(payload, ensure_ascii=False).replace("</", "<\\/")
    write("docs/index.html", tpl.replace("/*__DATA__*/null", js))
    write("docs/.nojekyll", "")


# ---------- print HTML for PDFs ----------
PRINT_CSS = (ROOT / "templates" / "print.css").read_text(encoding="utf-8") if (ROOT / "templates" / "print.css").exists() else ""


def h(s):
    return html.escape(s)


def pre(s):
    t = h(s)
    t = re.sub(r"\[([^\]\n]+)\]", r'<mark>[\1]</mark>', t)
    return f"<pre>{t}</pre>"


def online(p):
    return f"{META['pages']}#p-{p['id']}"


def print_doc(title, body, sub=""):
    return f"""<!doctype html><html><head><meta charset="utf-8"><title>{h(title)}</title><style>{PRINT_CSS}</style></head><body>
<header class="cover"><div class="eyebrow">Draup Sales Prompt Library</div><h1>{h(title)}</h1><p>{h(sub)}</p><p class="ver">Version {META['version']} · {META['updated']} · <a href="{META['pages']}">{h(META['pages'])}</a></p></header>
{body}</body></html>"""


def md_html(t):
    out, ul = [], False
    for line in t.split("\n"):
        x = h(line.strip())
        x = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", x)
        if re.match(r"^(- |\d+\. )", line.strip()):
            if not ul:
                out.append("<ul>")
                ul = True
            out.append("<li>" + re.sub(r"^(- |\d+\. )", "", x) + "</li>")
            continue
        if ul:
            out.append("</ul>")
            ul = False
        if x:
            out.append(f"<p>{x}</p>")
    if ul:
        out.append("</ul>")
    return "".join(out)


def print_prompt(p, full=True):
    b = [f"<article class='prompt' id='p-{p['id']}'><h3>{h(p['title'])}</h3><p class='outcome'>{h(p['outcome'])}</p>",
         f"<p class='meta'><b>Use it when:</b> {h(p['when'])} <b>Team and stage:</b> {h(place_txt(p))} <b>Format:</b> {h(format_txt(p))} <b>Time:</b> {h(p['time'])} <b>Online:</b> <a href='{online(p)}'>open and copy</a></p>"]
    if p["status"] == "schema-only":
        b.append("<p class='note'>Preview: needs the Draup for Talent connector. Documented, not live-tested.</p>")
    if full and is_page(p):
        b.append(md_html(p.get("about", "")))
        b.append(f"<p class='note'><b>Works in:</b> {h(works_in(p))} The full prompt is long, so it is not printed here: <a href='{online(p)}'>copy it from the interactive library</a>.</p>")
        b.append("<h4>Inputs</h4><ul>" + "".join(f"<li><b>{h(i['name'])}:</b> {h(i['example'])}</li>" for i in p["inputs"] if not i.get("chat_only")) + "</ul>")
        if p.get("chat"):
            b.append("<h4>Chat version (ChatGPT and Copilot)</h4>" + pre(p["chat"]))
        b.append("<h4>Quick version</h4>" + pre(p["quick"]))
    elif full:
        b.append("<h4>Detailed prompt</h4>" + pre(p["prompt"]))
        b.append("<h4>Quick version</h4>" + pre(p["quick"]))
    else:
        b.append(pre(p["quick"]))
    if full:
        if p["followups"]:
            b.append("<h4>Follow-ups</h4><ul>" + "".join(f"<li>{h(x)}</li>" for x in p["followups"]) + "</ul>")
        if p["tips"]:
            b.append("<h4>Tips</h4><ul>" + "".join(f"<li>{h(t)}</li>" for t in p["tips"]) + "</ul>")
    b.append("</article>")
    return "".join(b)


SETUP_BOX = """<div class='box accent'><h3>Set up once (5 minutes)</h3><ol class='tight'>
<li><b>Connect Draup:</b> Claude: claude.ai/directory/draup-for-sales · ChatGPT: Plugins, search "Draup for Sales" · Microsoft 365 Copilot &amp; Teams: get the Draup for Sales agent from Microsoft Marketplace.</li>
<li><b>Tell your AI about you:</b> paste the "Tell your AI about you" prompt from the library once per chat.</li>
<li><b>Run a prompt:</b> copy the detailed version from <a href='{pages}'>the interactive library</a> (link on each prompt below), fill the [brackets], send.</li></ol></div>"""


def print_html():
    out = ROOT / "build" / "print"
    import shutil
    shutil.rmtree(out, ignore_errors=True)
    out.mkdir(parents=True, exist_ok=True)
    setup = in_cat("setup")
    # catalogue: by team and stage, each prompt printed once
    toc = "<section class='toc'><h2>Contents</h2><ol>" + (f"<li><a href='#cat-setup'>Start here</a> <span>({len(setup)})</span></li>" if setup else "")
    toc += "".join(f"<li><a href='#team-{t['id']}'>{h(t['name'])}</a> <span>({len(team_prompts(t['id']))})</span><ol>" + "".join(
        f"<li><a href='#st-{t['id']}-{st['id']}'>{h(st['name'])}</a></li>" for st in t["stages"]) + "</ol></li>" for t in TEAMS) + "</ol>"
    toc += f"<p class='desc'>Each prompt is printed once, under its first team and stage; other stages link to it. Every prompt links to its page in the <a href='{META['pages']}'>interactive library</a>, where you can copy it in one click.</p></section>"
    body, done = [toc], set()
    if setup:
        body.append("<section class='cat' id='cat-setup'><h2>Start here</h2>" + "".join(print_prompt(p) for p in setup) + "</section>")
        done |= {p["id"] for p in setup}
    for t in TEAMS:
        body.append(f"<section class='cat' id='team-{t['id']}'><h2>{h(t['name'])}</h2><p class='desc'>{h(t['who'])}. {h(t['q'])}</p></section>")
        for st in t["stages"]:
            ps = in_stage(f"{t['id']}:{st['id']}")
            new = [p for p in ps if p["id"] not in done]
            body.append(f"<section class='cat' id='st-{t['id']}-{st['id']}'><h2>{h(t['name'])} · {h(st['name'])}</h2><p class='desc'>{h(st['desc'])}.</p>"
                        + "<ul class='mini'>" + "".join(f"<li><a href='#p-{p['id']}'>{h(p['title'])}</a>{' (interactive page)' if is_page(p) else ''}</li>" for p in ps) + "</ul>"
                        + "".join(print_prompt(p) for p in new) + "</section>")
            done |= {p["id"] for p in new}
    (out / "catalogue.html").write_text(encoding="utf-8", data=print_doc("Full prompt catalogue", "".join(body), f"{len(PROMPTS)} prompts for Claude, ChatGPT and Microsoft 365 Copilot with Draup for Sales, by team and stage."))
    # playbooks
    if PLAYBOOKS:
        idx = "<section class='toc'><h2>Playbooks in this guide</h2><table><tr><th>Playbook</th><th>For</th><th>Time</th></tr>" + "".join(
            f"<tr><td><a href='#pb-{pb['id']}'>{h(pb['title'])}</a></td><td>{h(team_names(pb.get('teams', [])))}</td><td>{h(pb.get('time',''))}</td></tr>" for pb in PLAYBOOKS) + "</table>"
        idx += "<p class='desc'>Run the steps in one chat so each answer builds on the last. Quick versions are printed here; open each step's detailed version online for the full output.</p></section>"
        pb_body = [idx]
        for pb in PLAYBOOKS:
            steps = "".join(
                f"<li><b>{h(BY_ID[s['prompt_id']]['title'])}</b>"
                + (f" <span class='t'>Interactive page · {h(BY_ID[s['prompt_id']]['time'])}</span>" if is_page(BY_ID[s['prompt_id']]) else "")
                + f" · <a href='{online(BY_ID[s['prompt_id']])}'>detailed version</a><br>{h(s.get('why',''))}<br><i>Look for:</i> {h(s.get('what_to_look_for',''))}"
                + ("<br><b>Quick version for any AI:</b>" if is_page(BY_ID[s['prompt_id']]) else "")
                + f"{pre(BY_ID[s['prompt_id']]['quick'])}</li>"
                for s in pb["steps"])
            pb_body.append(f"<section class='pb' id='pb-{pb['id']}'><h2>{h(pb['title'])}</h2><p class='desc'>{h(pb['goal'])}</p><p class='meta'><b>For:</b> {h(team_names(pb.get('teams', [])))} <b>Time:</b> {h(pb.get('time',''))}</p><ol class='steps'>{steps}</ol><p><b>You finish with:</b> {h(pb.get('finish',''))}</p></section>")
        (out / "playbooks.html").write_text(encoding="utf-8", data=print_doc("Playbooks", "".join(pb_body), "Step-by-step workflows that chain several prompts, for sales, marketing, account and partner teams."))
    # team sheets
    (out / "teams").mkdir(exist_ok=True)
    for t in TEAMS:
        parts = [SETUP_BOX.format(pages=META["pages"])]
        for st in t["stages"]:
            ps = in_stage(f"{t['id']}:{st['id']}")
            pg = [p for p in ps if is_page(p)]
            rest = [p for p in ps if not is_page(p)]
            parts.append(f"<section class='grp'><h2>{h(st['name'])}</h2><p class='desc'>{h(st['desc'])}.</p>")
            parts += [f"<div class='q big'><h3>{h(p['title'])} <span class='t'>Interactive page · {h(p['time'])}</span> · <a href='{online(p)}'>copy it online</a></h3><p class='outcome'>{h(p['outcome'])}</p><p class='desc'><b>Quick version for any AI:</b></p>{pre(p['quick'])}</div>" for p in pg]
            if rest:
                rows = "".join(f"<tr><td><a href='{online(p)}'>{h(p['title'])}</a>{PREVIEW_TAG if p['status'] == 'schema-only' else ''}</td><td>{h(p['outcome'])}</td><td class='nowrap'>{h(p['time'])}</td></tr>" for p in rest)
                parts.append(f"<h3 class='grp-h'>More for this stage</h3><table class='compact'>{rows}</table>")
            parts.append("</section>")
        if META.get("trust_notes"):
            parts.append("<div class='box'><h3>Before you trust a number</h3><ul>" + "".join(f"<li>{h(x)}</li>" for x in META["trust_notes"]) + "</ul></div>")
        (out / "teams" / f"{t['slug']}.html").write_text(encoding="utf-8", data=print_doc(f"Cheat sheet: {t['name']}", "".join(parts), f"{t['who']}. {t['q']}"))
    # quick start
    qs = (ROOT / "templates" / "quick-start.html").read_text(encoding="utf-8") if (ROOT / "templates" / "quick-start.html").exists() else ""
    if qs:
        def top_q(p):
            pg = is_page(p)
            t = f"Interactive page in Claude · {p['time']}" if pg else p["time"]
            label = "<p class='desc'><b>Quick version for any AI:</b></p>" if pg else ""
            more = ("Page prompt and chat version online" if p.get("chat") else "Page prompt online") if pg else "Detailed version online"
            return f"<div class='q'><h3>{h(p['title'])} <span class='t'>{h(t)}</span></h3><p class='outcome'>{h(p['outcome'])}</p>{label}{pre(p['quick'])}<p class='lnk'><a href='{online(p)}'>{more}</a></p></div>"
        top = "".join(top_q(p) for p in featured()[:12])
        def team_start(tid):
            pg = [p for p in team_prompts(tid) if is_page(p)]
            own = [p for p in pg if (p.get('place') or [''])[0].startswith(tid + ':')]
            return (own + [p for p in pg if p not in own])[:3]
        rows = "".join(f"<tr><td><b>{h(t['name'])}</b></td><td>" + " · ".join(f"<a href='{online(p)}'>{h(p['title'])}</a>" for p in team_start(t['id'])) + "</td></tr>" for t in TEAMS)
        role_tbl = f"<table><tr><th>Your team</th><th>Start with</th></tr>{rows}</table>"
        trust = "<ul>" + "".join(f"<li>{h(x)}</li>" for x in META.get("trust_notes", [])) + "</ul>"
        qs = (qs.replace("{{START_PROMPT}}", pre(START["prompt"]) if START else "").replace("{{TOP_PROMPTS}}", top)
                .replace("{{ROLE_START}}", role_tbl).replace("{{TRUST}}", trust).replace("{{PAGES}}", META["pages"])
                .replace("{{SKILL_ZIP}}", META.get("links", {}).get("skill_zip", "")).replace("{{TEAMS}}", META.get("links", {}).get("teams", "")))
        (out / "quick-start.html").write_text(encoding="utf-8", data=print_doc("Quick-start guide", qs, "Useful answers from Draup in Claude, ChatGPT or Microsoft 365 Copilot, in five minutes."))


def clean():
    import shutil
    for d in ("prompts", "roles", "teams", "playbooks"):
        shutil.rmtree(ROOT / d, ignore_errors=True)


def main():
    validate()
    if "--check" in sys.argv:
        return
    clean()
    for p in PROMPTS:
        prompt_page(p)
    for c in META["categories"]:
        if in_cat(c["id"]):
            category_page(c)
    for t in TEAMS:
        team_page(t)
    playbook_pages()
    readme()
    data_guide()
    export_csv()
    if (ROOT / "templates" / "site.html").exists():
        site()
    print_html()
    sys.path.insert(0, str(ROOT / "scripts"))
    import skill
    skill.build(ROOT, META, PROMPTS, PLAYBOOKS, CATS, BY_ID)
    print("Built README, prompt pages, teams, playbooks, CSV, site and print HTML.")


if __name__ == "__main__":
    main()
