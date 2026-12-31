from datetime import date
from urllib.parse import urlsplit, parse_qsl, urlencode
from runner import escape, require, run, text
from validate import validate


def day(value):
    require(date.fromisoformat(value).isoformat() == value, '日期需 YYYY-MM-DD')
    return value


def normalize(url):
    require(not any(c.isspace() or ord(c) < 32 for c in url) and '\\' not in url, '链接格式错误')
    parts = urlsplit(url)
    require(parts.scheme == 'https' and parts.hostname and parts.username is None, '需要 HTTPS 公开链接')
    args = [(k, v) for k, v in parse_qsl(parts.query, keep_blank_values=True) if not k.lower().startswith('utm_')]
    return parts._replace(fragment='', netloc=parts.netloc.lower(), query=urlencode(args)).geturl()


def build(d):
    start, end, limit = day(d['start']), day(d['end']), d['limit']
    require(start <= end and type(limit) is int and 1 <= limit <= 100, '检查日期和条数')
    require(isinstance(d['items'], list) and isinstance(d['keywords'], dict), '检查列表与关键词')
    weights = {text(k, 80).casefold(): v for k, v in d['keywords'].items()}
    require(weights and len(weights) == len(d['keywords']) and all(type(v) is int and v > 0 for v in weights.values()), '关键词重复或权重无效')
    ranked = []
    for item in d['items']:
        stamp = day(item['date'])
        title, summary = text(item['title']), text(item['summary'], 2000)
        url = text(item['url'], 3000)
        key = normalize(url)
        haystack = (title+' '+summary).casefold()
        hits = [k for k in weights if k in haystack]
        if hits and start <= stamp <= end:
            ranked.append((sum(weights[k] for k in hits), stamp, key, url, title, summary, hits))
    ranked.sort(key=lambda r: r[:2], reverse=True)
    unique = {}
    for row in ranked:
        unique.setdefault(row[2], row)
    selected = list(unique.values())[:limit]
    cards = []
    for score, stamp, _, url, title, summary, hits in selected:
        cards.append(f'<article><small>{stamp} · {score} 分 · {escape(" / ".join(hits))}</small><h2><a rel="noreferrer" href="{escape(url)}">{escape(title)}</a></h2><p>{escape(summary)}</p></article>')
    stats = f'{start} 至 {end} · 输入 {len(d["items"])} · 命中 {len(ranked)} · 去重后 {len(unique)} · 展示 {len(cards)}'
    return selected, {'stats': stats, 'cards': ''.join(cards) or '<p>无匹配条目，可扩大日期范围或调整关键词。</p>'}


if __name__ == '__main__':
    run(build, validate)
