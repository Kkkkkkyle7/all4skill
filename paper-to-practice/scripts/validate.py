from math import isclose
from runner import require


def validate(d, result):
    require(result['evidence'], '缺少原文证据')
    require(len({c['scenario'] for c in result['cases']}) >= 2, '至少两个不同场景')
    for e in result['evidence']:
        if 'delta' in e:
            require(isclose(e['delta'] + e['before'], e['after'], abs_tol=1e-9), '差值复核失败')
