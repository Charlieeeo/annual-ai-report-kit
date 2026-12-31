# AI Annual Report Kit · Prompt & Agent Skill

一套教你的本机 AI Agent 把本地日志整理成**个人年度 AI 使用报告**的 Prompt 与 Skill。它只提供方法、提示词、统计口径、隐私规则与验收清单，**不包含任何真实用户的年度报告、卡片、原始对话或统计数据**。

适合：想让 Claude Code、Codex、Cursor、DSH（DeepSeek Harness）、WorkBuddy、MiMo 等本机 Agent 帮自己回顾一年，又想保留隐私边界的人。

## 里面有什么

| 路径 | 用途 |
|---|---|
| [`prompts/01_本机Agent完整版.md`](prompts/01_本机Agent完整版.md) | **首选**。整段复制给能读本机文件的 Agent：盘点 → 确认隐私口径 → 只读解析与去重 → 生成报告、分享卡与卡片 |
| [`prompts/02_聊天导出轻量版.md`](prompts/02_聊天导出轻量版.md) | 只有部分聊天记录/导出文件时用；明确写「仅覆盖本次导出，不是全年总数」，不估算 |
| [`prompts/03_小红书卡片版.md`](prompts/03_小红书卡片版.md) | 把脱敏聚合数据变成约 9–10 张 1080×1440 年度手记式竖版卡片（含 1 张纯主题封面）；不绑定任何人的具体数字、标题或意象 |
| [`skills/ai-annual-report/SKILL.md`](skills/ai-annual-report/SKILL.md) | 可放进 Agent 技能目录的 Skill |
| [`skills/ai-annual-report/references/schema.md`](skills/ai-annual-report/references/schema.md) | 统计口径、去重顺序、`data/report_data.json` / `data/public_stats.json` schema 与自洽的虚构示意值 |
| [`skills/ai-annual-report/references/privacy.md`](skills/ai-annual-report/references/privacy.md) | 私密版与公开版分层、脱敏检查清单 |
| [`skills/ai-annual-report/references/design.md`](skills/ai-annual-report/references/design.md) | 报告版式、年度手记式 1080×1440 卡片（一页一场景 + 第一人称叙述 + 被点亮的数字）、1080×1920 分享卡的通用视觉规范 |
| [`docs/counting.md`](docs/counting.md) | 怎么定义对话、本人发言、来源、话题、工具调用与 token |
| [`docs/xiaohongshu-template.md`](docs/xiaohongshu-template.md) | 发布文案的通用结构（标题/正文/标签/置顶评论），所有数字留空由你的报告填入 |
| [`docs/faq.md`](docs/faq.md) | 常见问题与边界 |
| [`PRIVACY.md`](PRIVACY.md) | 隐私原则：只读本地、不上传、发布前人工确认 |
| [`scripts/check_public.py`](scripts/check_public.py) | 公开目录的通用隐私模式扫描（路径/邮箱/密钥/会话 ID；可加自己的私密词表）；Skill 目录内也自带一份副本 |

## 快速开始

### 方式 A：复制 Prompt（最推荐）

1. 打开 [`prompts/01_本机Agent完整版.md`](prompts/01_本机Agent完整版.md)，整段复制。
2. 粘贴给能读本机文件、能运行 Python/浏览器截图的 AI Agent（Claude Code、Codex、Cursor、DSH、WorkBuddy 等）。
3. 先回答它的盘点简报与隐私问题：展示名称/匿名代号、要隐藏或模糊的字段、是否需要公开版、输出目录。
4. Agent 在**新目录**里生成：
   - `report.html`：单文件离线报告（无外部脚本、字体、图片）；
   - `data/report_data.json`：聚合数据，不含原始提问；
   - `data/public_stats.json`：公开版聚合子集（若需要公开版）；
   - `share-card.png`：1080×1920 脱敏分享卡；
   - `cards/`：约 9–10 张 1080×1440 卡片（可选；1 张纯封面 + 若干内容页）；
   - 可选 `report_public.html`：匿名公开版；
   - `privacy-report.txt` 与 README：口径、限制与扫描结果。

> 还没有本机读取权限？用 [`prompts/02_聊天导出轻量版.md`](prompts/02_聊天导出轻量版.md)，或只让 Agent 用你主动提供的导出文件。

### 方式 B：装成 Agent Skill

macOS / Linux / Git Bash：

```bash
cp -r skills/ai-annual-report ~/.claude/skills/
```

Windows PowerShell：

```powershell
Copy-Item -Recurse skills/ai-annual-report "$HOME\.claude\skills\"
```

然后对 Agent 说：「用 `ai-annual-report` 给我做一份今年的 AI 年度报告」。Skill 会按 `SKILL.md` 的流程执行：先盘点，再确认隐私口径，再生成与验收；其余 Agent 可直接让其读取 `SKILL.md`。Skill 目录自带 `scripts/check_public.py`，单独安装后无需回到仓库根目录即可运行隐私扫描；仓库根目录的 `scripts/check_public.py` 也可用于扫描整个输出包。

### 方式 C：只用卡片 Prompt

已经有脱敏后的 `data/public_stats.json`（字段见 `skills/ai-annual-report/references/schema.md`）？把数据与 [`prompts/03_小红书卡片版.md`](prompts/03_小红书卡片版.md) 一起给 Agent，生成约 9–10 张 1080×1440 卡片与 `cards.html`。

## 一份好的年度报告应该包含什么

不是把所有数字堆在一起，而是按人的注意力组织：

1. **封面**：一句核心判断 + 年度主数字 + 12 个月信号线。
2. **年度读数**：独立对话、本人发言、活跃日、峰值月、最长连续、工具调用；每个数字给定义。
3. **工具迁移**：来源时间线与每个工具的使用量；读不到的工具明确写出来，不计入、不估算。
4. **数字里的变化**：季度/半年趋势、注意力从哪迁到哪、工具数量变化；有数据才写，不预设「一路增长」。
5. **年度话题分布**：5–10 类话题的排行与占比；每段对话一个主话题。
6. **时间节奏**：24 小时、星期、时段、连续活跃天数、活跃日历。
7. **年度使用说明书**：固定规则给出一个轻称号与 4 个维度；不是心理测试，每条可追溯到数据。
8. **我怎么和 AI 说话**：短继续、纠偏、边界词、发言长度等；标明是正则粗筛。
9. **你也可以做一份**：Prompt 使用步骤与仓库链接。
10. **数据与边界**：口径、排除项、未知项、隐私声明。

如果想加信或诗作为情绪结尾，请明确它们是文学写作而非新数据源；公开版必须去掉可识别身份与具体项目/私人细节。小红书卡片建议约 9–10 张：1 张**纯主题封面**（只放大字标题与主视觉，不放统计数字、年份、页码；可署用户选择的公开昵称）+ 开篇/年度读数、工具迁移、变化、话题、时钟、使用说明书、说话方式、行动指引等内容页；按你的真实数据取舍，不要为了凑页数编模块。

## 三条底线

1. **只读本地**：不修改原始日志；SQLite 先复制 db/wal/shm 再查；不破解加密数据库、不启动安装器、不读密钥/凭据、不抓取云端账号。
2. **不编数**：读不到就写读不到；缺字段不补零，优先不估算；确需估算时必须标 `≈` 并写明估算依据。不同平台的 token/工具调用口径不混排。
3. **隐私分层**：私人完整版可留原话；公开版从 `data/public_stats.json` + 重写文案重新生成，不含真实姓名、学校、单位、老师/同事、项目代号、专利/未发表结果、原始提问、路径、邮箱/手机号、会话 ID、密钥。发布或 `git push` 之前由你自己确认。

## 视觉与写作风格（参考）

- 冷蓝玻璃、编辑式大数字、足够的留白、正文 15–18px；避免 8–10px 微字和堆满小标签。详见 `skills/ai-annual-report/references/design.md`。
- 第一人称、克制、具体；标题给判断，副标题给数字；少用「震撼/颠覆/神器/作为 AI/希望能帮到你」。
- 设计系统可由你更换；不要复制未授权的品牌 logo、字体、图片或音乐；使用开源字体请附许可（例如 Noto Sans SC 的 OFL 1.1）。

## 目录

```text
annual-ai-report-kit/
├─ README.md
├─ LICENSE                    # MIT
├─ NOTICE.md
├─ PRIVACY.md
├─ prompts/
│  ├─ 01_本机Agent完整版.md
│  ├─ 02_聊天导出轻量版.md
│  └─ 03_小红书卡片版.md
├─ skills/ai-annual-report/
│  ├─ SKILL.md
│  └─ references/{schema.md,privacy.md,design.md}
├─ docs/{counting.md,faq.md,xiaohongshu-template.md}
└─ scripts/check_public.py
```

## English quick start

This repository is a **Prompt + Agent Skill kit**, not a sample annual report. It contains no real user's report, cards, logs or statistics.

1. Copy [`prompts/01_本机Agent完整版.md`](prompts/01_本机Agent完整版.md) to a local coding agent (Claude Code, Codex, Cursor, DSH, WorkBuddy…). It inventories readable tools, asks your privacy preferences, parses logs read-only, deduplicates human messages, and generates an offline HTML report, a 1080×1920 share card and optional 1080×1440 cards.
2. Or install `skills/ai-annual-report/` as an Agent Skill.
3. If you only have a chat export, use [`prompts/02_聊天导出轻量版.md`](prompts/02_聊天导出轻量版.md) — it states what is actually covered and never claims a full-year total.

Core rules: read-only local logs, never invent or estimate missing data, separate private and public editions, confirm before publishing. See [`docs/faq.md`](docs/faq.md) and [`PRIVACY.md`](PRIVACY.md).

## License

MIT — see [`LICENSE`](LICENSE). Third-party names (Claude Code, Codex, Cursor, DeepSeek Harness/DSH, WorkBuddy, ZCode, QwenWork, Qoder, MiMo Desktop, etc.) are trademarks of their respective owners. This is an independent personal project and is not affiliated with or endorsed by them.
