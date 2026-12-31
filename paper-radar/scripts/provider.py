import re
import xml.etree.ElementTree as ET

NAME = 'paper-radar'
HOST = 'export.arxiv.org'
PATH = '/api/query'
ACCEPT = 'application/atom+xml'
FILTER = 'category'
ATOM = '{http://www.w3.org/2005/Atom}'


def query(cfg):
    category = cfg.get(FILTER, '')
    if not isinstance(category, str) or not re.fullmatch(r'[A-Za-z0-9.-]{0,32}', category):
        raise ValueError('category 应为 arXiv 分类代码')
    start, end = (cfg[k].replace('-', '') for k in ('start', 'end'))
    topic = cfg['topic']
    q = f'(ti:"{topic}" OR abs:"{topic}") AND submittedDate:[{start}0000 TO {end}2359]'
    if category:
        q += ' AND cat:' + category
    return {'search_query': q, 'start': 0, 'max_results': 50, 'sortBy': 'submittedDate', 'sortOrder': 'descending'}


def parse(raw):
    if '<!DOCTYPE' in raw or '<!ENTITY' in raw:
        raise ValueError('不接受含 DTD 的响应')
    try:
        feed = ET.fromstring(raw)
    except ET.ParseError as exc:
        raise ValueError('Atom 格式错误') from exc
    if feed.tag != ATOM + 'feed':
        raise ValueError('缺少 Atom feed')
    rows = []
    for entry in feed.findall(ATOM + 'entry'):
        row = {k: ' '.join(entry.findtext(ATOM + k, '').split()) for k in ('id', 'title', 'summary', 'published')}
        row['categories'] = [node.attrib['term'] for node in entry.findall(ATOM + 'category')]
        if row['title'].casefold() == 'error':
            raise ValueError('arXiv 返回查询错误')
        rows.append(row)
    return rows


def record(row, cfg):
    match = re.fullmatch(r'(?:https?://arxiv\.org/abs/)?(\d{4}\.\d{4,5}|[A-Za-z.-]+/\d{7})(?:v(\d{1,8}))?', row['id'])
    title = row['title']
    cats = row.get('categories', [])
    if not match or not isinstance(title, str) or not title.strip() or not isinstance(cats, list):
        raise ValueError('论文编号、标题或分类无效')
    key, version = match.groups()
    text = title + '\n' + row.get('summary', '')
    passed = not cfg.get(FILTER) or cfg[FILTER] in cats
    url = 'https://arxiv.org/abs/' + row['id'].split('/abs/')[-1]
    return key, int(version or 0), row['published'], text, passed, title, url, ', '.join(cats) or '未标分类'
