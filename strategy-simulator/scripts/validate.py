from math import fsum
from runner import require


def validate(d, result):
    lookup = {k: {o['action']: o for o in v if o['allowed']} for k, v in d['groups'].items()}
    minimum = sum(min((o['cost'] for o in v.values()), default=d['budget']+1) for v in lookup.values())
    points = result['frontier']
    require(bool(points) == (minimum <= d['budget']), '可行性不一致')
    for i, p in enumerate(points):
        selected = [v[p['actions'][k]] for k, v in lookup.items()]
        require(sum(o['cost'] for o in selected) == p['cost'] <= d['budget'], '预算复算失败')
        require(fsum(o['gain'] for o in selected) == p['gain'], '收益不一致')
        if i:
            require(points[i-1]['cost'] < p['cost'] and points[i-1]['gain'] < p['gain'], '存在被支配方案')
