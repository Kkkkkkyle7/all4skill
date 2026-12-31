---
name: focus-guard
description: 在对话出现顺便做、另一个独立交付、主线跑偏或用户要求梳理分支时，判断是否应另开会话，保留恢复点。
---
# 主线守卫

1. 从当前可见对话提取最近明确的主目标、未验收项、这次的新话题。依 references/metrics.md 判断关系，给出一句依据，不把澄清问题当跑题。
2. 参照 references/example.json，调用 `python3 -B <技能目录>/scripts/run.py -`，标准输入传 JSON，或用 demo 演示。资源按技能目录定位。模板在 templates/report.md。
3. 支线仅提醒一次：“主线还差 X；建议把 Y 暂存或另开，返回时从 Z 继续。”附分支开场白。已明确转向则尊重决定，关系不清先确认。验收：保留主线下一步，不自动新建、修改会话或启动后台监听。
