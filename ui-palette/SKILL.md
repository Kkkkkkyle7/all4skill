---
name: ui-palette
description: 从品牌色生成可复制的 CSS 变量与明暗主题预览，检查文本对比度。
allowed-tools: [read, "bash(python3:*)"]
when_to_use: Use when 用户说“给我的产品配色”“生成暗色主题”“检查按钮文字对比度”。
argument-hint: "<产品名和品牌色>"
arguments: [brief]
---
# 产品主题预览

1. 从 $brief 提取名称和六位品牌色；参考 references/metrics.md 和 references/example.json。未指定时先说明建议配色。验收：不从任意文本生成 CSS 选择器。
2. 以本目录为根，执行 `python3 -B scripts/run.py input.json --out palette.html`。可用 `-` 传标准输入或 `demo` 体验。scripts/validate.py 通过后用 templates/page.html 渲染。使用未占用的输出路径。
3. 同输入改用 `--check palette.html` 复核，交付页面和两套 CSS，说明哪些色对不宜直接使用。验收：正文和按钮文字均达标；页面不等于全站无障碍审查。未经要求不改项目。
