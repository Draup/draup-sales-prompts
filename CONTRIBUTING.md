# Contributing

Thanks for helping make the library better. You don't need to be technical to contribute: a well-described idea in an issue is useful on its own.

## Ways to help

- **Suggest a prompt.** Open an issue with the *New prompt* template: the sales job, the team and stage it's for, and an example of a great answer.
- **Report a weak result.** Open an issue with the *Prompt feedback* template: which prompt, what you asked, what came back, and what you expected. Don't include confidential customer data.
- **Improve a prompt yourself.** Edit `data/prompts.json` and open a pull request (below).

## How prompts are written

Every prompt follows the same anatomy so business users always know what to expect:

| Field | What it is |
|---|---|
| `id` | `<category>-<short-name>`, stable once published |
| `title` | Short and plain, ideally 6 words or fewer |
| `outcome` | One sentence: what the user walks away with |
| `when` | One sentence: the moment to use it |
| `category` | The sales job it belongs to (ids from `meta.json` under `categories`) |
| `roles` | Roles shown under *Best for* (ids from `meta.json` under `roles`; which team sees it comes from `place`) |
| `data`, `time` | Which Draup data it uses, rough run time |
| `data_core` | Page prompts only: the main Draup data families it draws on |
| `place` | Team and stage, e.g. `s:prospecting` (team ids and stages are in `meta.json` under `teams`) |
| `format` | `page` for an interactive page built in Claude; leave out for a chat prompt. A page prompt keeps its own INPUTS block and can add a `chat` version (INPUTS / STEPS / OUTPUT / RULES) for ChatGPT and Copilot |
| `inputs` | The placeholders. Each has `name` and `example`, plus optional `label`, `alias` (other [Bracket] names it fills), `chat_only` and `multiline` (shows a multi-line text box on the site). `chat_only` marks an input used only by the ChatGPT / Copilot (`chat`) version; on a page prompt it has no line in the INPUTS block. For a page prompt, every other input's `name` must match its INPUTS line exactly, e.g. `SELLER (your company)`. `example` is the form hint: start from the text inside that line's brackets. You may reword it in plain language and drop internal wording such as phase numbers or field names, but keep the same default and don't contradict the line. |
| `prompt` | Chat prompt: **INPUTS / STEPS / OUTPUT / RULES / STANDARD RULES**. OUTPUT opens with a *Bottom line* and closes with *Recommended next step* and *Gaps*. Page prompt: the full page brief with its own `INPUTS (edit these)` block. |
| `about` | Page prompts only: a short Markdown explainer of what the page shows |
| `chat` | Page prompts only: the ChatGPT and Copilot version, with INPUTS / STEPS / OUTPUT / RULES |
| `quick` | A version of 40 words or fewer |
| `followups` | 2–4 prompts to continue in the same chat |
| `related` | Ids of related prompts |
| `tips` | 1–3 plain-language tips |
| `tools` | The Draup tools it typically uses (shown only in the "under the hood" section) |
| `status` | `tested` once you have run it against live Draup data on at least two public companies. Draup for Talent prompts that haven't been run live use `schema-only` and show as Preview. New Draup for Sales prompts are merged once tested. |
| `seller` | `software`, `services` or `both` |
| `motion` | Any of `new-logo`, `expand`, `renew`, `displace`, `partner` |
| `solution` | Optional solution area, spelled exactly as one of the names listed in `meta.json` under `solutions`, e.g. `Generative AI` |

Writing rules:
- Business language only, no tool names, in titles, outcomes, quick versions, chat prompts and the `chat` version of page prompts. Interactive page prompts may name connector tools in `prompt`.
- Square-bracket placeholders with an inline example: `[Company website or name, e.g. adventure-works.com]`.
- Spell out the output: table columns, top N, sort order, date window, units.
- Include the guardrails: date every number, write "Not in Draup" instead of guessing, and narrow big queries.
- Test on at least two public companies before marking a prompt `tested`.

## Making a change

```bash
git clone https://github.com/Draup/draup-sales-prompts
cd draup-sales-prompts
# edit data/prompts.json (or data/playbooks.json)
python3 scripts/build.py        # validates and regenerates every page
git checkout -b improve-<prompt-id>
git add -A
git commit -m "Improve <prompt-id>: <what changed>"
```

Needs Python 3.9 or newer. `python3 scripts/build.py --check` validates without writing files.

If you rename a published `id`, merge it into another prompt, or replace it, add `"old-id": "new-id"` under `redirects` in `data/meta.json` so existing links keep working. The new id must exist, and the old id must no longer be in `data/prompts.json` (`scripts/build.py` checks both).

Then open a pull request describing what you changed and how you tested it. Don't edit generated files by hand: `README.md`, `guides/data-guide.md`, `llms.txt`, `.claude-plugin/marketplace.json`, `assets/banner.svg`, everything under `prompts/`, `teams/`, `playbooks/`, `docs/`, `skill/`, `plugins/` and `dist/`, and `data/prompts.csv` are rebuilt from the JSON and `templates/`. PDFs are rebuilt by maintainers with `scripts/build_pdfs.sh`.

By contributing you agree your contribution is licensed under CC BY 4.0 (prompts and docs) or MIT (code in `scripts/`, `templates/` and the website).
