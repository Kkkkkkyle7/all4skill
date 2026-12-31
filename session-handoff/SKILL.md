---
name: session-handoff
description: 需要断点续传、整理长对话、交给新会话或恢复未完成任务时，生成带证据和验收条件的交接快照。
---
# 断点交接

1. 仅根据可见消息和用户提供的材料，按 references/metrics.md 提取状态，参考 references/example.json。不要把计划当完成，不记录凭证。
2. 用 `python3 -B <技能目录>/scripts/run.py -` 传 JSON，或 `demo` 演示。templates/report.md 包含快照和可直接复制到新对话的开场白。要求保存时写到指定的新文件。
3. 恢复时回读授权的快照，核对产物、版本、测试和当前权限再继续。验收：下一步唯一且可检查，不重复已完成项，阻塞未解除时说明所缺条件。
