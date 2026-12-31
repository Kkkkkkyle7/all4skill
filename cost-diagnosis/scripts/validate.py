from math import isclose
from runner import require


def validate(d, result):
    total = result['summary']['residual_delta']
    for r in d['rows']:
        p = result['parts'][r['segment'].strip()]
        value = sum(p[k] for k in ('volume', 'price', 'new', 'lost'))
        require(isclose(value, r['cost1'] - r['cost0'], rel_tol=0, abs_tol=1e-5), '拆解不平')
        if r['n0'] and r['n1']:
            require(isclose(p['price'], r['cost1'] - r['n1']*r['cost0']/r['n0'], abs_tol=1e-5), '单价贡献错误')
        total += p['delta']
    require(total + d['totals'][0] == d['totals'][1], '账单总额不平')
