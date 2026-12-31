from datetime import date
from difflib import unified_diff
from article import extract, source
from runner import require, run, text
from validate import validate


def analyze(d):
    old, new = d['before'], d['after']
    url = source(old['url'])
    require(url == source(new['url']), '来源不同')
    require(date.fromisoformat(old['date']) <= date.fromisoformat(new['date']), '日期倒置')
    require(all(isinstance(d.get(k, []), list) for k in ('ignore_prefixes', 'keywords')), '过滤条件需为数组')
    prefixes = tuple(text(p) for p in d.get('ignore_prefixes', []))
    keywords = [text(w).casefold() for w in d.get('keywords', [])]
    a, b = [[s for s in extract(page)[1] if not s.startswith(prefixes)] for page in (old, new)]
    require(a and b and max(len(a), len(b)) <= 10000, '快照为空或超过一万段')
    diff = list(unified_diff(a, b, fromfile=old['date'], tofile=new['date'], lineterm=''))
    edits = [s for s in diff[2:] if s.startswith(('+', '-'))]
    hits = sorted({k for k in keywords if any(k in line.casefold() for line in edits)})
    summary = {'来源': url, '区间': [old['date'], new['date']], '新增': sum(s.startswith('+') for s in edits),
               '删除': sum(s.startswith('-') for s in edits), '命中': hits, '提醒': bool(edits and (not keywords or hits))}
    return {'summary': summary, 'diff': diff}


if __name__ == '__main__':
    run(analyze, validate)
