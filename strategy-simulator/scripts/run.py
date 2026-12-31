from itertools import product
from math import prod, fsum
from runner import number, require, run, text
from validate import validate


def analyze(d):
    groups, budget = d['groups'], d['budget']
    require(type(budget) is int and budget >= 0 and isinstance(groups, dict) and groups, '检查预算和分群')
    require(d['basis'] in ('scenario', 'estimated'), '注明估计依据')
    choices, base = [], []
    for name, options in groups.items():
        text(name)
        require(isinstance(options, list) and options, '分群缺选项')
        ids = set()
        for o in options:
            key = text(o['action'])
            require(key not in ids and key == o['action'], '动作名重复或有首尾空格')
            ids.add(key)
            require(type(o['cost']) is int and o['cost'] >= 0 and type(o['allowed']) is bool, '成本或护栏无效')
            number(o['gain'])
        base.append(options[0])
        choices.append([o for o in options if o['allowed']])
    size = prod(map(len, choices))
    require(size <= 100000, '组合超过十万，请缩小候选集')
    def score(combo):
        return {'cost': sum(o['cost'] for o in combo), 'gain': fsum(o['gain'] for o in combo),
                'actions': dict(zip(groups, [o['action'] for o in combo]))}
    best = {}
    for combo in product(*choices):
        row = score(combo)
        c = row['cost']
        if c <= budget and (c not in best or best[c]['gain'] < row['gain']):
            best[c] = row
    frontier = []
    for c in sorted(best):
        if not frontier or best[c]['gain'] > frontier[-1]['gain']:
            frontier.append(best[c])
    return {'baseline': score(base), 'summary': {'basis': d['basis'], 'budget': budget, 'searched': size,
            'candidate': frontier[-1] if frontier else None}, 'frontier': frontier}


if __name__ == '__main__':
    run(analyze, validate)
