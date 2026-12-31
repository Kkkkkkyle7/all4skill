from math import fsum, sqrt
from collections import defaultdict
from runner import number, require, run, text
from validate import validate


def analyze(d):
    binary = d['task'] == 'binary'
    require(binary or d['task'] == 'regression', '仅支持二分类或回归')
    rows = d['rows']
    require(isinstance(rows, list) and rows, '缺少样本')
    seen, bins, gaps = set(), defaultdict(list), []
    for r in rows:
        key = text(r['id'])
        require(key not in seen, '样本键重复')
        seen.add(key)
        p, y = number(r['pred']), number(r['label'])
        require(not binary or (0 <= p <= 1 and y in (0, 1)), '二分类值越界')
        if r.get('online') is not None:
            online = number(r['online'])
            require(not binary or 0 <= online <= 1, '线上概率越界')
            gaps.append(abs(online-p))
    lo, hi = (0, 1) if binary else (min(r['pred'] for r in rows), max(r['pred'] for r in rows))
    width = (hi-lo)/10
    for r in rows:
        index = min(9, int((r['pred']-lo)*10/(hi-lo))) if width else 0
        bins[index].append(r)
    def avg(values):
        return fsum(values)/len(values)
    table = []
    for i, group in sorted(bins.items()):
        p, y = [avg([r[k] for r in group]) for k in ('pred', 'label')]
        table.append({'range': [lo+i*width, hi if i == 9 else lo+(i+1)*width], 'n': len(group), 'pred': p, 'label': y, 'bias': p-y})
    n = len(rows)
    mse = avg([(r['pred']-r['label'])**2 for r in rows])
    out = {'n': n, 'version': text(d['version']), 'matched': len(gaps), 'unmatched': n-len(gaps),
           'match_rate': len(gaps)/n, 'online_mae': avg(gaps) if gaps else None}
    if binary:
        out.update(Brier=mse, ECE=fsum(abs(b['bias'])*b['n'] for b in table)/n)
    else:
        out.update(MAE=avg([abs(r['pred']-r['label']) for r in rows]), RMSE=sqrt(mse))
    return {'summary': out, 'bins': sorted(table, key=lambda b: -abs(b['bias']))}


if __name__ == '__main__':
    run(analyze, validate)
