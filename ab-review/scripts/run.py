from math import erfc, sqrt
from statistics import mean, variance
from runner import number, require, run, text
from validate import validate


def compare(rows):
    a, b = ([r['value'] for r in rows if r['group'] == g] for g in ('A', 'B'))
    out = {'n': [len(a), len(b)], 'CI95': None}
    if a and b:
        diff = mean(b) - mean(a)
        out.update(A=mean(a), B=mean(b), delta=diff, lift=diff / mean(a) if mean(a) else None)
        if min(len(a), len(b)) >= 30:
            se = sqrt(variance(a) / len(a) + variance(b) / len(b))
            if se:
                out['CI95'] = [diff - 1.96 * se, diff + 1.96 * se]
    return out


def analyze(d):
    rows, p = d['rows'], number(d['shareB'])
    require(0 < p < 1 and isinstance(rows, list) and rows, '检查预期 B 占比和样本')
    seen, parts = set(), {}
    for r in rows:
        key = text(r['id'])
        require(key not in seen and r['group'] in ('A', 'B'), '重复单位或未知分组')
        seen.add(key)
        number(r['value'])
        parts.setdefault(text(r.get('segment', '全部')), []).append(r)
    out = compare(rows)
    require(min(out['n']) > 0, '缺少实验组或对照组')
    n = len(rows)
    srm = erfc(abs(out['n'][1] - n*p) / sqrt(2*n*p*(1-p))) if n*min(p, 1-p) >= 5 else None
    out.update(metric=text(d['metric']), shareB=p, SRM_p=srm, review=srm is None or srm < 0.01)
    return {'overall': out, 'segments': {s: compare(v) for s, v in parts.items()}}


if __name__ == '__main__':
    run(analyze, validate)
