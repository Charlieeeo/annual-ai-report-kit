---
name: ai-annual-report
description: Build a private, evidence-based annual AI usage report from local agent logs, then derive a redacted public HTML edition, 1080×1440 Xiaohongshu cards and a 1080×1920 share card. Use when the user asks for an AI year-in-review, a wrapped-style annual report, a yearly AI usage summary, or a reusable prompt to turn local Claude Code / Codex / Cursor / DSH / WorkBuddy / MiMo and similar logs into a report.
license: MIT
---

# AI Annual Report Skill

Turn a year of local AI-agent logs into a personal, offline annual report — with traceable numbers, a fixed-rule persona, privacy gates and share-ready cards.

## When to use

- The user wants a **personal year-in-review of AI usage** (not a company analytics dashboard).
- They use multiple local agents (Claude Code, Codex, Cursor, DSH/DeepSeek Harness, WorkBuddy, MiMo, QwenWork, Qoder, etc.) and want one combined report.
- They want a **public/redacted edition** or Xiaohongshu cards without leaking private data.

Do not use for: company-wide usage reporting, scraping browser history without consent, cracking encrypted databases, or judging a person's psychology.

## Non-negotiables

1. **Read-only on source logs.** Never modify, delete, rename or write back to source directories. Copy SQLite + `-wal` + `-shm` to a temp folder before querying.
2. **No silent invention.** If a source is unreadable or a field is missing, write "无法读取 / 未计入" and leave it out; never pad zeros or make up a number. Prefer not to estimate; if an estimate is unavoidable, mark it `≈` and state the basis.
3. **Privacy before rendering.** Scan first, confirm a redaction policy with the user, build a redaction map; public outputs must contain no real names, schools, employers, labs, advisors, project codes, patents/unpublished results, raw prompts, paths, emails, phones, session IDs or keys.
4. **Human confirmation for external publishing.** Do not post to social platforms, `git push`, create a public repo or release without the user's explicit approval after showing the final files and verification.
5. **Offline deliverables.** HTML/CSS/JS/fonts/images must work with `file://`; no remote scripts, fonts, trackers or images. No autoplay audio.

## Workflow

### 1. Inventory (first message)

Find installed tools and candidate log locations read-only. Report a table: tool, probable path, file count, size, readability (`readable` / `metadata-only` / `encrypted` / `not found`). Ask the user:
- display name or anonymous label;
- what to hide / blur;
- whether a public edition is needed and where to output.

Do not generate the full report until the user answers — unless they already gave all answers and explicitly said "go ahead".

### 2. Normalize and count

Follow `references/schema.md` for definitions and output shape.

- Default year: current calendar year in `Asia/Shanghai`; allow `--year`.
- Only human-authored prompts. Exclude system/developer messages, tool results, automatic summaries, task notifications, teammate messages, sub-agent tasks, and auto-review prompts.
- Dedupe identical message IDs; merge fork branches and copied long-text duplicates; keep genuine repeated short commands like "继续".
- Count: conversations, prompts, active days, longest streak, monthly, sources, topics, hourly, weekday, time blocks, prompt lengths/patterns, tool calls, assistant texts. Missing tokens are not zero.
- Derive quarterly/half-year changes only from actual monthly sums.

### 3. Privacy gate

1. Propose a redaction map: real value → public label.
2. Confirm with the user. Default public label: a user-chosen anonymous alias such as "一位 AI 使用者"; never use a real name, school, employer or project name.
3. Rebuild public outputs from sanitized data + rewritten prose — never publish the private HTML after manual "find and replace".
4. Run `python scripts/check_public.py <public-dir> --words <wordlist>` from the installed Skill root (the script is bundled at `scripts/check_public.py`; the repository root has a copy too), plus a user-specific wordlist held outside the repo; read the report before delivery.

See `references/privacy.md` for the full checklist.

### 4. Generate the report

Outputs in a new folder (e.g. `~/ai-annual-report-<year>/`):

```text
report.html                # private, single-file offline
report_public.html         # redacted public edition (optional)
data/report_data.json      # aggregate stats only, no raw prompts
share-card.png             # 1080×1920, aggregates + redacted labels only
cards/cards.html + 00..09_*.png  # 1080×1440 Xiaohongshu set (optional; 00 is the text-only cover)
privacy-report.txt         # scan summary, no sensitive values printed
README.md                  # sources, method, limits, rebuild steps
```

Report chapters (adapt if data missing):
1. Cover
2. Annual readout (totals + monthly bars)
3. Tool migration (source lanes; unreadable tools omitted and explained)
4. Numbers that moved (quarterly, attention shift, tools, H1→H2)
5. Topics (5–10 categories, one per conversation)
6. Rhythm (24h, weekday, time blocks, streaks, active calendar)
7. Annual usage manual (fixed-rule persona, not a personality test)
8. How you talk to AI (length, continue/correction/boundary; rough regex)
9. Try it yourself (Prompt / Skill)
10. Data & limits

Design: follow `references/design.md`. Use big editorial numerals, readable body sizes (min ~13–14px for meta, 15–17px body), generous whitespace, few micro-labels. If the user wants a closing letter or poem, mark it as literary writing, map every number to stats, and remove identifying details from public versions.

### 5. Make Xiaohongshu cards (optional)

If requested, build a 9–10-card 1080×1440 set as HTML and screenshot each `.card` with headless Chrome/Playwright. Follow the **annual-diary** direction in `references/design.md`: open with a text-only **theme cover** (large title + one atmospheric main visual, no statistics, year, page number or repo link; optional author-chosen public alias), then make each content card its own scene with a first-person diary line, one or two highlighted numbers and a single data-driven visual motif rather than repeated UI chrome (header labels, page numbers, footer links, glass data panels or tables). Validate each card is exactly 1080×1440, no text overflows or overlaps another block, footer/meta stays inside padding, the text-only cover contains no digits unless the author's public alias requires it, and no private tokens appear. Include `cards/render_cards.py` or equivalent script.

### 6. Verify before delivery

Run and report:
- Sum checks: monthly / hourly / weekday / sources / topics each equal total prompts; source/topic conversations equal total conversations.
- Quote check: any verbatim quote exists in the prompt corpus; public editions normally have none.
- Privacy scan: paths, emails, keys, session IDs, user-specific banned words; zero hits in public files.
- Offline Chrome QA at 1440×1000 and 390×844: console errors, page errors, external requests, horizontal overflow; light/dark toggle; copy/share buttons.
- PDF (if any): page count, no clipped gradient boxes, no blank trailing page, letter/poem on single pages.
- Cards: dimensions, overflow, visual review of every card.
- Update `privacy-report.txt` and tell the user exactly what remains unverifiable.

## References

- `references/schema.md` — data schema, counting definitions, derived metrics.
- `references/privacy.md` — redaction categories, public/private split, scanning checklist.
- `references/design.md` — visual system for offline HTML, 1080×1440 cards, 1080×1920 share card.
- `prompts/` in the source repository (not copied into the installed Skill) — copy-paste prompts for full local, light chat-export, and card-only flows.

## Boundaries

- You cannot read logs that don't exist, were deleted, live only on another machine/cloud, or are encrypted. Say so.
- Claude Code/Codex may clean old logs; report the covered period per tool, not "the whole year".
- Tool-call counts and tokens differ across tools; do not merge into a "ranking" without a caveat.
- Do not claim a "most like X" persona is scientific. Keep fixed rules transparent.
- Never present this as a platform-official report or an external benchmark.
