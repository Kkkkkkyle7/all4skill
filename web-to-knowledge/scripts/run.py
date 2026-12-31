from article import extract, source
from runner import require, run, text
from validate import validate


def analyze(d):
    pages, words = d['pages'], d.get('keywords', [])
    require(isinstance(pages, list) and 1 <= len(pages) <= 30 and isinstance(words, list), '检查页面数量和关键词')
    terms = set(text(w).casefold() for w in words)
    cards = []
    for page in pages:
        title, lines = extract(page)
        lines = list(dict.fromkeys(lines))
        matches = []
        for i, line in enumerate(lines, 1):
            hits = sorted(word for word in terms if word in line.casefold())
            if hits or not terms:
                matches.append({'段': i, '命中': hits, '摘录': line[:280] + ('…' if len(line)>280 else '')})
        matches.sort(key=lambda x: -len(x['命中']))
        cards.append({'标题': title, '来源': source(page['url']), '日期': text(page.get('date', '未知')), '段数': len(lines), '证据': matches[:3]})
    return {'cards': cards}


if __name__ == '__main__':
    run(analyze, validate)
