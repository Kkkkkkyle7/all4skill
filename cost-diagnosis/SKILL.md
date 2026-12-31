---
name: cost-diagnosis
description: 对比两期激励成本，量化变化来源并核对残差。
allowed-tools: [read, "bash(python3:*)"]
when_to_use: Use when 用户说“成本异常”“排查超发”。
argument-hint: "<两期数据> [归因口径]"
arguments: [data, scope]
---
# 成本诊断
输入：$data、$scope。目标：解释成本差额，不把相关性当因果。

脚本失败先修正输入再重跑，不编造数字。已有原始报告时在同一命令后加 `--check "<报告.md>"` 复核。保留复算命令，向用户解释结果和限制。

1. 只读指定数据，核对周期、币种、结算延迟、去重键和归因粒度。
   **验收**：口径不一致先列差异；仅设备总成本时不拆到任务。
2. 先读本 Skill 的 references/metrics.md 和 references/example.json，按互斥分组准备两期账单与明细。用实际 Skill 目录替换 <目录>，执行 `python3 -B "<目录>/scripts/run.py" "<输入.json>"`；可用 `-` 从标准输入传 JSON，`demo` 仅演示。自动调用 scripts/validate.py 和 templates/report.md，拆分数量、单价、新增、退出。
   **验收**：各项加残差等于总差额，残差独立列出，不强行分摊。
3. 输出贡献排序、复算代码和优先排查项。
   **验收**：每个疑似原因都有验证方法，未验证不定性。
