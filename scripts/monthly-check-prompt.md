# Monthly health check (for maintainers)

Paste this into Claude with the Draup for Sales connector switched on, from a checkout of this repo. It re-runs the most-used prompts on live data and reports any that no longer work, for example after a change to Draup's connector.

```text
You are checking the Draup Sales Prompt Library. Read data/prompts.json and data/meta.json in this repo.
Take the most-used prompts: every id in meta.recommended and meta.featured, plus the id of each item in meta.tasks (about 16 unique ids).
For each one: fill its inputs with realistic values (large public companies by website; vary them), run the detailed prompt end to end (the "prompt" field; for a prompt with format "page", run it in Claude, and also run its "chat" field once) with Draup for Sales exactly as written, read-only, and grade it PASS, PASS WITH NITS or FAIL.
FAIL means a step cannot run as written, a number has no source, or the answer is not useful.
Never call write tools or admin tools (member lists, engagement or page-visit tools).
Report a table: prompt title | verdict | lookups used | what broke | exact old → new text for any fix.
End with the 3 fixes that matter most. Do not edit files unless I ask.
```

Run it monthly, and after any Draup connector release.
