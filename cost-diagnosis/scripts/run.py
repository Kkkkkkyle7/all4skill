from runner import require, run, text
from validate import validate


def analyze(d):
    rows = d['rows']
    require(isinstance(rows, list) and rows, '缺少分组')
    parts = {}
    for r in rows:
        key = text(r['segment'])
        require(key not in parts, '分组重复')
        a, b, x, y = [r[k] for k in ('n0', 'n1', 'cost0', 'cost1')]
        require(all(type(v) is int and v >= 0 for v in (a, b, x, y)), '数量与金额须用非负整数')
        require((a or not x) and (b or not y) and (a or b), '数量为零与金额不符或两期均空')
        volume = (b-a)*x/a if a and b else 0
        parts[key] = {'delta': y-x, 'volume': volume, 'price': y-x-volume if a and b else 0,
                      'new': y if not a else 0, 'lost': -x if not b else 0}
    totals = d['totals']
    require(isinstance(totals, list) and len(totals) == 2 and all(type(t) is int and t >= 0 for t in totals), '需两期账单总额')
    residual = [t - sum(r[f'cost{i}'] for r in rows) for i, t in enumerate(totals)]
    summary = {'unit': text(d['unit']), 'totals': totals, 'delta': totals[1]-totals[0], 'unmatched': residual,
               'residual_delta': residual[1]-residual[0], 'balanced': not any(residual)}
    return {'summary': summary, 'parts': dict(sorted(parts.items(), key=lambda kv: -abs(kv[1]['delta'])))}


if __name__ == '__main__':
    run(analyze, validate)
