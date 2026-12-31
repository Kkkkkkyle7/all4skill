# 研究证据口径

每个问题 questions 写成可判断的陈述。sources 是含 url、title、text 和 claims 的数组，允许空数组表示暂无来源。text 放实际读取的短原文快照。claims 每项提供同名 question、stance（支持、反对、背景）、原文 quote（至多 240 字）、定位 location。只归一空白，不把改写算逐字引用。URL 去片段，同一 URL 的不同段落需并入同一个 source。重复摘录按来源、问题去重。来源数量是链接数，不等于独立研究数。引用检查只能验证输入快照，不代表独立访问原站或确定因果。
