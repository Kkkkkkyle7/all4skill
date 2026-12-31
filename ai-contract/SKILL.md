---
name: ai-contract
description: 为 AI 开工前核对动作、范围、明确授权、重试上限与验收条件；用户说限制范围、别自作主张、先检查计划时使用。
---
# 行动契约预检

1. 按本技能 references/metrics.md 和 references/example.json 分别提取用户允许的操作与助手计划。不得从计划自行推导授权。
2. 调用 `python3 -B <技能目录>/scripts/run.py -` 传 JSON，或用 demo 演示。scripts/validate.py 检查判定，templates/report.md 列出缺口。
3. 逐项说明超出范围、缺少授权或重试过多的动作。issues 非空时暂停对应计划，先删减或请求明确授权。正常退出仅说明报告生成，不是允许执行。无系统级拦截，不运行计划中的命令。
