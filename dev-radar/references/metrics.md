# 兴趣筛选口径

方向参考 [Thysrael/Horizon](https://github.com/Thysrael/Horizon)，2026-12-31 见 [GitHub 周榜](https://github.com/trending?since=weekly)，不代表该项目在 12 月新建。脚本仅处理输入快照，既不联网也不自动同步。

start、end 和 date 使用 YYYY-MM-DD，首尾均计入。统一时区和日期含义（创建或发布）。keywords 是关键词到正整数权重的映射；标题和简介不区分大小写，子串命中每词只计一次，零分排除。limit 取 1–100。按得分、日期降序；同分同日保留输入顺序。只接受 HTTPS，按去掉片段和跟踪参数的 URL 合并，保留最高排名；其余查询参数参与区分。链接仅做格式检查，不保证目标可信。标明候选来源限制，星数快照不代表增长。
