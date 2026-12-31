# 数据 Schema 与统计口径

> 下面的 JSON 数值与标签全部是**格式示意用的虚构占位值**，不是任何真实用户的数据。它们已按本文的校验规则对齐，方便你检查解析器与求和逻辑；请全部替换为你自己统计出的值。

## 目录结构建议

```text
data/
├─ raw/                      # 仅本机私密工作区；不提交、不进入公开版；用完按需删除
├─ report_data.json          # 聚合统计 + 脱敏短标题；可复现报告（固定路径）
├─ public_stats.json         # 可公开的聚合子集（无原始提问/项目名/路径）
├─ redaction_map.json        # 私密；真实值 → 公开标签；不要提交
└─ validation_report.json    # 求和、隐私、浏览器检查摘要
```

## `report_data.json` 最小 schema（虚构示意值，非真实数据）

```jsonc
{
  "meta": {
    "year": 2026,
    "timezone": "Asia/Shanghai",
    "first_prompt_local": "2026-01-01 09:00",
    "last_prompt_local": "2026-12-20 21:00",
    "snapshot_note": "只读本机日志；当前会话与往年消息已排除",
    "privacy": "private"
  },
  "headline": {
    "conversations": 42,
    "prompts": 512,
    "active_days": 76,
    "longest_streak": 9,
    "longest_streak_start": "2026-03-01",
    "longest_streak_end": "2026-03-09",
    "monthly_peak_prompts_value": 88,
    "monthly_peak_prompts_month": "2026-11",
    "monthly_peak_conversations_value": 6,
    "tool_calls": 1200,
    "assistant_texts": 480,
    // 日志未提供 token 字段时用 null（或省略），不要补 0
    "output_tokens_logged": null
  },
  "sources": [
    {"key": "tool-a", "name": "Tool A", "conversations": 30, "prompts": 380, "first": "2026-01-01", "last": "2026-12-20", "share_prompts": 0.742, "color": "#2b5f9e"},
    {"key": "tool-b", "name": "Tool B", "conversations": 12, "prompts": 132, "first": "2026-08-01", "last": "2026-12-10", "share_prompts": 0.258, "color": "#5c6bc0"}
  ],
  "topics": [
    {"key": "research", "name": "科研与学习", "prompts": 310, "conversations": 25, "share_prompts": 0.605, "share_conversations": 0.595, "color": "#2b5f9e"},
    {"key": "tools", "name": "工具与工作流", "prompts": 132, "conversations": 11, "share_prompts": 0.258, "share_conversations": 0.262, "color": "#3f7fc4"},
    {"key": "life", "name": "生活与自我", "prompts": 70, "conversations": 6, "share_prompts": 0.137, "share_conversations": 0.143, "color": "#9a6a83"}
  ],
  "monthly": [
    {"month": "2026-01", "prompts": 32, "conversations": 4, "active_days": 5, "topics": {"research": 20, "tools": 8, "life": 4}},
    {"month": "2026-02", "prompts": 28, "conversations": 3, "active_days": 4, "topics": {"research": 18, "tools": 7, "life": 3}},
    {"month": "2026-03", "prompts": 40, "conversations": 4, "active_days": 6, "topics": {"research": 26, "tools": 10, "life": 4}},
    {"month": "2026-04", "prompts": 34, "conversations": 3, "active_days": 5, "topics": {"research": 21, "tools": 9, "life": 4}},
    {"month": "2026-05", "prompts": 36, "conversations": 4, "active_days": 6, "topics": {"research": 22, "tools": 9, "life": 5}},
    {"month": "2026-06", "prompts": 30, "conversations": 3, "active_days": 5, "topics": {"research": 18, "tools": 8, "life": 4}},
    {"month": "2026-07", "prompts": 38, "conversations": 3, "active_days": 4, "topics": {"research": 24, "tools": 10, "life": 4}},
    {"month": "2026-08", "prompts": 44, "conversations": 3, "active_days": 7, "topics": {"research": 26, "tools": 12, "life": 6}},
    {"month": "2026-09", "prompts": 48, "conversations": 3, "active_days": 7, "topics": {"research": 28, "tools": 13, "life": 7}},
    {"month": "2026-10", "prompts": 54, "conversations": 3, "active_days": 8, "topics": {"research": 32, "tools": 15, "life": 7}},
    {"month": "2026-11", "prompts": 88, "conversations": 6, "active_days": 12, "topics": {"research": 50, "tools": 22, "life": 16}},
    {"month": "2026-12", "prompts": 40, "conversations": 3, "active_days": 7, "topics": {"research": 25, "tools": 9, "life": 6}}
  ],
  "hourly": [22, 12, 6, 2, 3, 5, 8, 18, 26, 38, 42, 24, 32, 24, 36, 24, 38, 22, 26, 30, 28, 22, 14, 10],
  "weekday": [80, 95, 76, 88, 82, 42, 49],
  "time_blocks": {"morning": 156, "afternoon": 176, "evening": 130, "late_night": 50},
  "persona": {
    "title": "上午 · 多窗口 · 深挖者",
    "rule": "主时段取 24 小时峰值；单窗口 / 多窗口取可读来源数；深挖者取对话数排名第一的话题类型",
    "tagline": "上午是你的主场，也愿意在一个话题上往深处走。",
    "items": [
      {"label": "主时段", "value": "10:00 上午峰值", "note": "上午 06–12 点占 30%，周二的发言最多"},
      {"label": "节奏", "value": "76 天 · 最长 9 天", "note": "12 个月都有记录"},
      {"label": "协作", "value": "2 个可读来源", "note": "Tool A 74%、Tool B 26% 的发言"},
      {"label": "注意力", "value": "科研与学习为主", "note": "科研与学习 310 条、工具与工作流 132 条"}
    ]
  },
  "lexical": {"continue": 18, "continue_exact": 16, "correction": 14, "boundary": 96, "thanks": 22, "direct_address": 188},
  "length": {"median": 64, "mean": 210.5, "p90": 380, "max": 3200, "over_800": 16, "over_3000": 2, "le_10": 44},
  // daily 仅示意字段形状；实际输出覆盖全年 365 天，按天计数之和应等于年度总发言
  "daily": {"2026-01-01": 3, "2026-01-02": 0}
}
```

- `hourly` 长度固定 24（0–23 点），合计 512；峰值在索引 10（10:00，42 条），与 `persona` 的「上午峰值」一致。
- `time_blocks` 由 `hourly` 分组求和：深夜 00–06 为 `22+12+6+2+3+5=50`，上午 06–12 为 `8+18+26+38+42+24=156`，下午 12–18 为 `32+24+36+24+38+22=176`，晚间 18–24 为 `26+30+28+22+14+10=130`；四项合计 512，等于 `headline.prompts`。
- `weekday` 长度固定 7（周一–周日），合计 512；最大值为周二 95 条。
- `monthly` 固定 12 个月：`prompts` 合计 512，`active_days` 合计 76，`topics` 每月三项之和等于当月 `prompts`，全年三项分别合计 310 / 132 / 70；当月对话数在真实数据中可能因跨月对话而不能直接相加（示例恰好无跨月重复）。
- `headline` 与分项一致：`prompts` 512 等于各来源、各话题、各月、小时、星期、时段之和；`conversations` 42 等于来源对话数（30+12）与话题对话数（25+11+6）之和；峰值月为 2026-11（88 条、6 段对话），`active_days` 76 与月度合计一致，`longest_streak` 9 与 2026-03-01 至 2026-03-09 一致。
- 来源占比四舍五入到三位小数（380/512=0.742、132/512=0.258）；话题占比同理；`persona` 的「2 个可读来源」对应 `sources` 长度 2，称号中的「多窗口」由该规则得出。
- `daily` 实际应覆盖目标年份每一天；按天计数之和等于年度总发言。未提供 token 字段时写 `null` 或省略，不补 0。
- `public_stats.json`：只保留 `meta(year, timezone, privacy=public)`、`headline` 聚合数、`sources` 工具名/聚合数/首末月份、`topics` 脱敏类别名/聚合数、`monthly`、`hourly`、`weekday`、`time_blocks`、`persona`、`daily`、`lexical`/`length`。不得含原始提问、项目名、会话 ID、路径、真实身份。

## 计数定义（务必写进报告）

| 概念 | 定义 |
|---|---|
| 独立对话 | 年内至少一条去重后本人发言的对话簇；共享历史 ≥3 条长提示且占较短会话 ≥60% 的 Fork/分支/续谈合并；子 Agent 独立会话不计入本人对话；跨月对话只算一个年度对话。 |
| 本人发言 | 用户真正输入的文本。排除系统/开发者消息、工具调用及结果、自动标题/摘要、任务通知、队友消息、子 Agent 派活、自动 Review 提示。 |
| 来源 | 记录来源的工具；同一平台的不同工作区可合并为一条（并注明），不同历史归档工具可按原工具分别保留并注明导入关系。 |
| 话题 | 每段对话只归一个主话题；编辑式分类不是唯一答案；建议 5–10 类。 |
| 工具调用 | 各平台日志里的 tool/function call 事件；统计范围（主会话/顶层会话）必须写明；不同平台类型不同，不做效率排名。 |
| Token | 只汇总原生日志里可读的字段；缺失不补零；估算标 `≈`；含推理/工具轮次，不是账单或用户写作字数。 |
| 年度使用说明书 | 固定规则（例如主时段=小时峰值、协作=可读来源数、称号=某话题对话数排名）；不是心理测试；每个标签能追溯到数据。 |

## 去重顺序（推荐）

1. 只保留目标年份内、角色为用户的原始消息。
2. 剥掉自动包装（如用户消息标签、系统提醒、桌面发送标记、附件元数据等），空文本丢弃。
3. 相同 message id 去重（跨 Fork/复制保留最早）。
4. 同会话 120 秒内相同长文本重发去重；同簇重复长文去重（保留最早）。
5. 识别共享历史的分支/Fork：把副本并入主对话；Fork 中新增的提问只保留新增部分，不能整份丢弃也不能重复计数。
6. 短句（如「继续」）不要跨会话全局合并；只去除同一毫秒的完全重复。
7. 统计后做求和校验；不一致时先修口径/去重，不要硬改数字对齐。

## 派生指标

- 季度：Q1=1–3 月当月发言之和，Q2=4–6，Q3=7–9，Q4=10–12；报告里写「季度本人发言条数」，并说明是按月相加，不是独立对话数。
- 增长与倍数：`Q4/Q1 - 1` 为年初到年末的增长百分比；`Q4/Q2` 为倍数；只有 Q4 对 Q3 才称「环比」。四舍五入前后口径一致。
- 占比：发言占比=该来源/话题发言÷总发言；对话占比=该来源/话题对话÷总对话。
- 活跃日历：一天有 ≥1 条本人发言即活跃日；派生比例要注明分母（如「活跃日 / 全年天数」）。
- 词法：大小写归一后正则粗筛；「短继续」只含极短指令（如 继续 / 继续任务 / 继续，汇报进度），长句中带「继续」另计；样本量小时不要做心理学解释。
