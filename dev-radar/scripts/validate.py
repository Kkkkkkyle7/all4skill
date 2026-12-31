from runner import require


def validate(d, rows):
    require(len({r[2] for r in rows}) == len(rows) <= d['limit'], '重复链接或条数超限')
    for i, row in enumerate(rows):
        require(d['start'] <= row[1] <= d['end'], '日期越界')
        content = (row[4]+' '+row[5]).casefold()
        score = sum(w for k, w in d['keywords'].items() if k.strip().casefold() in content)
        require(row[0] == score > 0, '权重复算失败')
        require(not i or rows[i-1][:2] >= row[:2], '排序不一致')
