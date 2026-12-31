# 证据卡口径

先由 Agent 读取论文，再按 example.json 组织材料。脚本不直接解析 PDF。source 填链接及版本，coverage 写实际读到的页码、缺页和截断。question、method、applies、excludes、limits 要用自己的话解释。

evidence 每条标 location（页码、图表或章节）、kind（作者研究、引用研究、作者观点）和 claim。可比数字成对提供 before、after，注明 metric、unit、conditions。百分数以 0 到 100 表示，差值按百分点解读。不同任务或预算不可合并。无数值时省略整组数值字段，不填零。

cases 至少两个场景，分别写输入、执行步骤、验收和失败条件，注明是假设还是有业务文档支持。优先选择一个日常工作和一个个人开发案例。校验通过不表示引用真实，交付前人工或 Agent 对照原文。
