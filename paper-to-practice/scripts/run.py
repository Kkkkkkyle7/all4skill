from runner import require, run, text, number
from validate import validate


def fields(row, names):
    return {key: text(row[key]) for key in names.split()}


def analyze(d):
    info = fields(d, 'title source coverage question method applies excludes limits')
    evidence = []
    for r in d['evidence']:
        item = fields(r, 'location kind claim')
        require(item['kind'] in ('作者研究', '引用研究', '作者观点'), '证据来源不明')
        if 'before' in r or 'after' in r:
            item.update(fields(r, 'metric unit conditions'))
            a, b = number(r['before']), number(r['after'])
            item.update(before=a, after=b, delta=round(b-a, 10))
        evidence.append(item)
    cases = [fields(c, 'scenario input steps acceptance failure') for c in d['cases']]
    return {'info': info, 'evidence': evidence, 'cases': cases}


if __name__ == '__main__':
    run(analyze, validate)
