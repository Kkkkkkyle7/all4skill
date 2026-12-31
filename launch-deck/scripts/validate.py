from runner import require


def validate(d, timeline):
    require(len(set(title for title, _, _ in timeline)) == len(d['slides']), '标题重复或缺页')
    expected = 0
    for row, (_, start, end) in zip(d['slides'], timeline):
        require(start == expected and end-start == row['seconds'], '时间线存在缺口')
        expected = end
