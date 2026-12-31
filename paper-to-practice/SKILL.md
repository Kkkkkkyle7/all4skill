---
name: paper-to-practice
description: 精读论文，结合指定业务资料提炼适用条件、方法和实验案例。
allowed-tools: [read, fetch, docs_read, "bash(python3:*)"]
when_to_use: Use when 用户说“论文精读”“这篇论文怎么用到业务”。
argument-hint: "<论文链接或文件> [业务背景或文档]"
arguments: [paper, context]
---
# 从论文到实践
输入：$paper、$context。目标：交付有出处、可试验的中文精读稿。

脚本失败先修正输入再重跑，不编造数字。已有原始报告时在同一命令后加 `--check "<报告.md>"` 复核。保留复算命令，向用户解释结果和限制。

1. 读取论文及指定资料，核对版本、目录和实际覆盖范围。
   **验收**：标记缺页和截断；未读正文不得据目录补写结论。
2. 先读本 Skill 的 references/metrics.md 和 references/example.json，基于已读正文生成证据卡和两项应用方案。用实际 Skill 目录替换 <目录>，执行 `python3 -B "<目录>/scripts/run.py" "<证据卡.json>"`；可用 `-` 从标准输入传 JSON，`demo` 仅演示。自动调用 scripts/validate.py 和 templates/report.md。逐条对照原文，不能把结构通过当作引用已核实。
   **验收**：数字可定位至页码或图表，区分引用研究、作者实验与个人推断。
3. 输出通俗解释、适用与不适用场景、操作步骤和至少两个案例，优先结合指定业务。
   **验收**：每例有输入、执行方法、验收指标和失败条件；无业务材料则标为假设。默认只给草稿，云文档写入另需明确授权和工具。
