---
name: ai-retrospective
description: 用户要求复盘 AI 使用习惯、未完成任务、重试与分心原因时，汇总指定记录并提出下一次可验证的改进。
---
# 使用习惯复盘

1. 只使用用户明确指定、授权复盘的任务记录，先脱敏。依 references/metrics.md 拆分独立任务，不自动读取其他会话。按 references/example.json 填表。
2. 调用 `python3 -B <技能目录>/scripts/run.py -` 传 JSON，demo 仅演示。scripts/validate.py 核对总数，templates/report.md 展示验收、重试、原因和改进清单。
3. 给出一个有证据的主要障碍、一个下次可试的行为改变和衡量指标。说明样本范围，不把待确认当失败，不据此评价个人能力。
