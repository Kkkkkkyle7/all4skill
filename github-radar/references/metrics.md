# 查询与计数

UTF-8 JSON 对象：必填 start、end（YYYY-MM-DD，UTC 闭区间）、topic（1–60 字，字母、数字或下划线开头，可含空格及 .+#-）。可选 min_stars（整数，默认 0）、limit（展示 1–50，默认 10）。离线 items 最多 1000 条，字段见示例；pushed_at 需带时区。缺省 fork、archived 视为 false。

按 full_name 忽略大小写合并，保留 stars 较高者，同值取首条。排除 fork 和归档，复核最新推送日、最低 stars、名称/描述/topics 中不区分大小写的连续主题词；按推送时间倒序截断。并非统计区间内的所有提交。

实时仅 GET https://api.github.com/search/repositories ，按 updated 倒序取首屏至多 50 条。服务端分词和本地匹配可能不同。无凭证，不跟随跳转、不重试，套接字超时 10 秒；输入和响应各最多 2 MiB。错误退出码 2。
