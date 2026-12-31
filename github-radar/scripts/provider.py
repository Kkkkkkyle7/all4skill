import json
import re

NAME = 'github-radar'
HOST = 'api.github.com'
PATH = '/search/repositories'
ACCEPT = 'application/vnd.github+json'
FILTER = 'min_stars'


def query(cfg):
    stars = cfg.get(FILTER, 0)
    if type(stars) is not int or not 0 <= stars <= 100000000:
        raise ValueError('min_stars 应为 0 至 100000000 的整数')
    q = '"{topic}" in:name,description,topics pushed:{start}..{end} archived:false fork:false'.format(**cfg)
    return {'q': q + f' stars:>={stars}', 'per_page': 50, 'sort': 'updated', 'order': 'desc'}


def parse(raw):
    obj = json.loads(raw)
    if not isinstance(obj, dict) or not isinstance(obj.get('items'), list) or obj.get('incomplete_results'):
        raise ValueError('GitHub 搜索响应无效或不完整')
    return obj['items']


def record(row, cfg):
    name, stars, stamp = row['full_name'], row['stargazers_count'], row['pushed_at']
    if not re.fullmatch(r'[A-Za-z0-9-]+/[A-Za-z0-9_.-]+', name) or name.split('/')[1] in ('.', '..'):
        raise ValueError('仓库名无效')
    if type(stars) is not int or stars < 0 or any(type(row.get(k, False)) is not bool for k in ('archived', 'fork')):
        raise ValueError('仓库统计或状态无效')
    tags = row.get('topics', [])
    if not isinstance(tags, list):
        raise ValueError('topics 应为数组')
    text = '\n'.join([name, row.get('description') or '', *tags])
    passed = not (row.get('archived') or row.get('fork')) and stars >= cfg.get(FILTER, 0)
    return name.casefold(), stars, stamp, text, passed, name, 'https://github.com/' + name, f'{stars} stars'
