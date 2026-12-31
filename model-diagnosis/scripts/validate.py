from math import fsum, isclose
from runner import require


def validate(d, result):
    bins, out = result['bins'], result['summary']
    require(sum(b['n'] for b in bins) == out['n'] == len(d['rows']), '桶人数不一致')
    for k in ('pred', 'label'):
        require(isclose(fsum(b['n']*b[k] for b in bins), fsum(r[k] for r in d['rows']), abs_tol=1e-8), '桶汇总不一致')
    if d['task'] == 'binary':
        require(0 <= out['Brier'] <= 1 and 0 <= out['ECE'] <= 1, '指标越界')
    else:
        require(out['MAE'] <= out['RMSE'] + 1e-10, '误差关系异常')
