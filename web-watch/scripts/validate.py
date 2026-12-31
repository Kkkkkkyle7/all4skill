from article import extract
from runner import require


def validate(d, result):
    prefixes = [p.strip() for p in d.get('ignore_prefixes', [])]
    old, new = [[s for s in extract(d[key])[1] if not any(s.startswith(p) for p in prefixes)] for key in ('before', 'after')]
    counts = result['summary']
    require(len(old) - counts['删除'] + counts['新增'] == len(new), '增删统计不一致')
    require(bool(result['diff']) == (old != new), '差异判断不一致')
    if not result['diff']:
        return
    rebuilt, i = [], 0
    for line in result['diff'][2:]:
        if line.startswith('@@'):
            pos = int(line.split()[1][1:].split(',')[0]) - 1
            rebuilt.extend(old[i:pos])
            i = pos
            continue
        if line[0] != '+':
            require(old[i] == line[1:], '无法回放旧段落')
            i += 1
        if line[0] != '-':
            rebuilt.append(line[1:])
    require(rebuilt + old[i:] == new, '快照重建失败')
