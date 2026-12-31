---
name: launch-deck
description: 将功能清单、README 或发布说明生成可翻页、可打印的离线产品演示。
allowed-tools: [read, "bash(python3:*)"]
when_to_use: Use when 用户说“做个产品演示”“把更新记录做成发布页”“准备独立开发展示”。
argument-hint: "<产品材料> [目标受众]"
arguments: [source, audience]
---
# 产品演示

1. 只读用户指定的 $source，针对 $audience 选取一个痛点、操作过程、可验证结果和下一步。按 references/metrics.md 与 references/example.json 整理分镜；每页保留出处。验收：没有虚构性能或用户数据。
2. 在本目录运行 `python3 -B scripts/run.py input.json --out launch.html`，可用 `-` 读标准输入或 `demo` 体验。scripts/validate.py 检查分镜，templates/page.html 生成本地演示。使用未占用路径。
3. 改用 `--check launch.html` 验证原页。交付链接、演示时长和仍待核实的卖点。验收：翻页、目录和打印预览可用；未实际打开时标明只做结构检查。不自动发布。
