---
name: ab-review
description: 复盘 A/B 实验，核对分流、指标、分层与推全依据。
allowed-tools: [read, "bash(python3:*)"]
when_to_use: Use when 用户说“实验复盘”“这个实验能推全吗”。
argument-hint: "<实验数据> [实验设计与指标]"
arguments: [data, design]
---
# A/B 实验复盘
输入：$data、$design。目标：给出可复算的实验决策依据。

脚本失败先修正输入再重跑，不编造数字。已有原始报告时在同一命令后加 `--check "<报告.md>"` 复核。保留复算命令，向用户解释结果和限制。

1. 只读指定数据，核对随机化单位、预期分流、时间窗、主指标和护栏。仅有 ID 且无法取数时请求导出。
   **验收**：列明口径、重复入组和缺失项。
2. 先读本 Skill 的 references/metrics.md 和 references/example.json，把脱敏数据映射成示例结构。用实际 Skill 目录替换 <目录>，执行 `python3 -B "<目录>/scripts/run.py" "<输入.json>"`；可用 `-` 从标准输入传 JSON，`demo` 仅演示。自动调用 scripts/validate.py 和 templates/report.md。只处理独立单位均值，不把汇总人数当样本。
   **验收**：分层与总体对账，零基线不算相对变化，探索性比较单列。
3. 输出指标表、可复算代码和建议，不操作线上实验。
   **验收**：区分显著性、业务收益和护栏；分流异常未解释或证据不足时不建议推全。
