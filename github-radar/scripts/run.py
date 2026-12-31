import argparse
import http.client
import json
import re
import sys
from datetime import date, datetime, timezone
from pathlib import Path
from string import Template
from urllib.parse import urlencode

import provider

ROOT = Path(__file__).resolve().parents[1]
CAP = 2 * 1024 * 1024


def bounded(stream):
    data = stream.read(CAP + 1)
    if len(data) > CAP:
        raise ValueError('输入或响应超过 2 MiB')
    return data.decode('utf-8')


def fetch(params):
    conn = http.client.HTTPSConnection(provider.HOST, timeout=10)
    try:
        conn.request('GET', provider.PATH + '?' + urlencode(params), headers={
            'User-Agent': provider.NAME + '/1.0', 'Accept': provider.ACCEPT})
        response = conn.getresponse()
        if response.status != 200:
            raise ValueError('API 返回 HTTP %d' % response.status)
        return bounded(response)
    finally:
        conn.close()


def day(value):
    if not isinstance(value, str) or not re.fullmatch(r'\d{4}-\d{2}-\d{2}', value):
        raise ValueError('日期需为 YYYY-MM-DD')
    return date.fromisoformat(value)


def utc(value):
    if not isinstance(value, str) or 'T' not in value:
        raise ValueError('缺少时间戳')
    t = datetime.fromisoformat(value.replace('Z', '+00:00'))
    if t.tzinfo is None:
        raise ValueError('时间戳必须包含时区')
    return t.astimezone(timezone.utc)


def escape(text):
    return re.sub(r'([\\`*_{}\[\]()<>|&!#~])', r'\\\1', ' '.join(text.split())[:180])


def report(cfg, live=False):
    if not isinstance(cfg, dict) or set(cfg) - {'start', 'end', 'topic', 'items', 'limit', provider.FILTER}:
        raise ValueError('需要 JSON 对象，请核对字段')
    start, end = day(cfg.get('start')), day(cfg.get('end'))
    topic = cfg.get('topic')
    limit = cfg.get('limit', 10)
    if start > end or type(limit) is not int or not 1 <= limit <= 50:
        raise ValueError('日期倒置或 limit 不是 1 至 50 的整数')
    if not isinstance(topic, str) or not re.fullmatch(r'[\w][\w .+#-]{0,59}', topic) or topic != topic.strip():
        raise ValueError('topic 需为 1 至 60 字的普通主题词')
    params = provider.query(cfg)
    rows = provider.parse(fetch(params)) if live else cfg.get('items')
    if not isinstance(rows, list) or len(rows) > (50 if live else 1000):
        raise ValueError('需要限量的 items 数组')
    unique = {}
    for row in rows:
        if not isinstance(row, dict):
            raise ValueError('记录应为对象')
        key, rank, stamp, text, passed, title, url, detail = provider.record(row, cfg)
        when = utc(stamp)
        if key not in unique or rank > unique[key][0]:
            unique[key] = (rank, when, text, passed, title, url, detail)
    matches = []
    for _, when, text, passed, title, url, detail in unique.values():
        if passed and start <= when.date() <= end and topic.casefold() in text.casefold():
            matches.append((when, f'- {when.date()} [{escape(title)}]({url}) · {escape(detail)}'))
    matches.sort(reverse=True)
    template = Template((ROOT / 'templates/report.md').read_text(encoding='utf-8'))
    return template.substitute(mode='实时 API 首屏' if live else '离线输入', topic=escape(topic),
                               start=start, end=end, total=len(rows), unique=len(unique),
                               hits=len(matches), shown=min(limit, len(matches)),
                               entries='\n'.join(line for _, line in matches[:limit]) or '无匹配记录。')


def main():
    parser = argparse.ArgumentParser(allow_abbrev=False)
    parser.add_argument('input', help='demo、JSON 文件或 -')
    parser.add_argument('--live', action='store_true', help='显式查询官方 API')
    args = parser.parse_args()
    if args.input == 'demo' and args.live:
        parser.error('demo 仅离线运行')
    try:
        if args.input == '-':
            raw = bounded(sys.stdin.buffer)
        else:
            path = ROOT / ('references/example.json' if args.input == 'demo' else args.input)
            with path.open('rb') as stream:
                raw = bounded(stream)
        print(report(json.loads(raw), args.live), end='')
    except (ValueError, OSError, KeyError, TypeError, OverflowError, RecursionError, http.client.HTTPException) as exc:
        parser.error(str(exc))


if __name__ == '__main__':
    main()
