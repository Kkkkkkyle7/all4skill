---
name: strategy-simulator
description: 离线比较预算约束下的出价策略，生成成本收益曲线。
allowed-tools: [read, "bash(python3:*)"]
when_to_use: Use when 用户说“策略回放”“降预算怎么调出价”。
argument-hint: "<历史数据或响应曲线> <预算和约束>"
arguments: [data, constraints]
---
# 策略仿真
输入：$data、$constraints。目标：筛选值得线上验证的候选方案。

脚本失败先修正输入再重跑，不编造数字。已有原始报告时在同一命令后加 `--check "<报告.md>"` 复核。保留复算命令，向用户解释结果和限制。

1. 只读指定数据，确认基线、目标、预算单位、可选动作、响应估计依据和覆盖范围。
   **验收**：缺反事实依据时仅做明确假设下的敏感性分析；无假设则请求补充。
2. 先读本 Skill 的 references/metrics.md 和 references/example.json，按支持域整理各群可选动作。用实际 Skill 目录替换 <目录>，执行 `python3 -B "<目录>/scripts/run.py" "<输入.json>"`；可用 `-` 从标准输入传 JSON，`demo` 仅演示。自动调用 scripts/validate.py 和 templates/report.md。对照实际基线，缺少观测时明确写无法核验。
   **验收**：独立重算候选成本，报告基线误差、覆盖率和不可行情况。
3. 返回成本收益曲线或坐标表、候选参数、复算代码与 A/B 验证方案。
   **验收**：标明外推风险和假设，不承诺线上收益，不改配置。
