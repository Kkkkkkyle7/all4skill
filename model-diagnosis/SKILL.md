---
name: model-diagnosis
description: 检查预测误差、分桶校准及离在线差异。
allowed-tools: [read, "bash(python3:*)"]
when_to_use: Use when 用户说“模型诊断”“预估偏差”“离在线不一致”。
argument-hint: "<预测与标签数据> [任务类型和对照日志]"
arguments: [data, task]
---
# 模型诊断
输入：$data、$task。目标：定位误差集中的样本与环节。

脚本失败先修正输入再重跑，不编造数字。已有原始报告时在同一命令后加 `--check "<报告.md>"` 复核。保留复算命令，向用户解释结果和限制。

1. 只读指定数据，确认预测目标、模型版本、样本键、标签成熟期和权重。
   **验收**：列明缺失、重复、越界及过滤量；不把未成熟标签当负例。
2. 先读本 Skill 的 references/metrics.md 和 references/example.json，按请求和版本对齐成熟标签、预测和可选线上日志。用实际 Skill 目录替换 <目录>，执行 `python3 -B "<目录>/scripts/run.py" "<输入.json>"`；可用 `-` 从标准输入传 JSON，`demo` 仅演示。自动调用 scripts/validate.py 和 templates/report.md。只支持等权二分类和回归；增量模型需有效对照，不直接套用。
   **验收**：各桶样本数与总量一致，报告分桶边界和小样本风险。
3. 有双端日志时按同请求同版本对齐，比较特征、缺省值和预测；输出复算代码、异常排序和验证动作。
   **验收**：报告匹配率与未匹配样本；缺日志不判定离在线偏差。
