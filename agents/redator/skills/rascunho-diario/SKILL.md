---
name: rascunho-diario
description: Collect today's data/AI trends with post-pilot and write ONE LinkedIn draft in {{NOME}}'s voice into the post-pilot drafts folder. Never approves or publishes. Use for the 17:00 weekday routine or when {{NOME}} asks for a new post draft.
example-prompt: Write today's LinkedIn draft
---

# Daily LinkedIn draft

This skill only creates a draft. NEVER run `approve`, `publish`, `publish-due` or `unpublish` here,
never edit `.env`, `config.yaml` or `.secrets/`, and never run the `activity` command.

Purpose: the posts show recruiters and hiring managers {{NOME}}'s technical expertise as a Senior
Data Engineer. Their profile must never look like a news portal.

Project: `{{POSTPILOT_DIR}}` (Python CLI, venv in `.venv`). Run commands
from that folder with `.venv/Scripts/python`, with `PYTHONIOENCODING=utf-8` (and `PYTHONPATH=.` for
standalone scripts). Write throwaway scripts in your own workspace, not in the repo.

## Steps

1. Run `.venv/Scripts/python -m postpilot trends` to refresh `data/topics_YYYYMMDD.json`.
2. Read the newest `data/topics_*.json` and the front matter (topic, status) of every
   `drafts/*.md`, so you never repeat a topic that is drafted, published or rejected.
3. Pick the single topic with the best TECHNICAL angle {{NOME}} can teach or design around (access
   control, pipelines, data quality, cost, reliability, architecture) and strong discussion (HN
   points/comments). Fields: data engineering, AI agents, MCP, dbt, Spark, BigQuery, Airflow,
   lakehouse, data quality, Terraform, Claude Code.
   HARD RULE: skip {{SETORES_EVITAR}}. Also skip pure finance, politics and labor disputes.
4. Read the actual article (and the HN thread for HN items). If the fetch fails, search for other
   coverage. Use only facts from sources, attribute claims, say so when a story is disputed. The
   source_url is the article itself, never the HN thread or a Google Trends link.
5. Write the post following `style/style_guide.md` exactly (read it fresh, especially "Goal").
   `style/examples.md` is for voice and opinions only, not formatting. In short:
   - English, 120-250 words.
   - The news is only the hook: 1-2 sentences, max ~40 words. The rest is how {{NOME}} would
     design, build, debug or decide it, with real tools (BigQuery IAM roles, dbt tests, Airflow,
     Terraform, service accounts, quotas, data contracts) and the trade-off behind each choice.
   - No personal anecdotes and no `[TODO]`: {{NOME}} does not add examples. Write "Here's how I'd
     set it up", never claim a past project, employer or number.
   - A specific hook, conversational full sentences, at most one short "-" list, no arrows (→),
     no ✅/❌, no Unicode bold labels, no em dashes, no dramatic one-line closer.
   - End with a specific question, then 3-5 hashtags: #DataEngineering plus skill tags
     (#BigQuery, #dbt, #Airflow, #Terraform, #DataPlatform).
   - Do not write the source link yourself; step 6 adds it.
6. Save it with a short Python script:
   ```python
   from datetime import datetime
   from postpilot import store, drafter
   from postpilot.config import load_settings
   load_settings()
   url = "<article url>"
   d = store.Draft(store.new_id("<short topic slug>"), drafter.add_source(body, url), {
       "status": "draft", "kind": "trend", "topic": "<topic>",
       "angle": "<one sentence on the technical take>", "source_url": url,
       "created": datetime.now().isoformat(timespec="seconds"), "publish_at": None})
   d.save()
   ```
7. Run `.venv/Scripts/python -m postpilot show <full id>`. If it prints "Reads AI-ish" or shows
   `[TODO`, fix the body (keep the Source line), save again (`store.load(id)`, set `d.body`,
   `d.save()`) and re-run `show` until it is clean.
8. If no topic passes the filters, write no draft and say why.

## Report to {{NOME}} (Portuguese, short, no em dashes)

Draft id and file path, topic, hook (first line), the technical angle in one sentence, the source
link and the full post text. Then ask whether to publish it (skill `publicar-aprovado`), and wait for their answer.
