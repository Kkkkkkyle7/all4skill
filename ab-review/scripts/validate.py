from math import isclose, fsum
from runner import require


def validate(d, result):
    total = result['overall']
    for i, arm in enumerate(('A', 'B')):
        n = sum(s['n'][i] for s in result['segments'].values())
        values = [r['value'] for r in d['rows'] if r['group'] == arm]
        require(n == len(values) == total['n'][i], '分层人数不一致')
        require(isclose(total[arm], fsum(values) / n, abs_tol=1e-10), '均值不一致')
    require(total['A'] != 0 or total['lift'] is None, '零基线不可算提升率')
