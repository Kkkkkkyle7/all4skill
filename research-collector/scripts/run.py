from article import clean, source
from runner import require, run, text
from validate import validate


def analyze(d):
    require(isinstance(d['questions'], list) and isinstance(d['sources'], list), '问题和来源需为数组')
    matrix = {text(q): {'证据': []} for q in d['questions']}
    require(matrix and len(matrix) == len(d['questions']), '问题为空或重复')
    urls, seen = set(), {}
    for s in d['sources']:
        url = source(s['url'])
        title, body = text(s['title']), clean(text(s['text']))
        require(url not in urls and isinstance(s['claims'], list), '来源重复或缺少摘录列表')
        urls.add(url)
        for claim in s['claims']:
            q, stance = text(claim['question']), claim['stance']
            quote = clean(text(claim['quote']))
            require(q in matrix and stance in ('支持', '反对', '背景'), '问题或立场不匹配')
            require(len(quote) <= 240 and quote in body, '摘录过长或原文不匹配')
            key = (q, url, quote)
            if key in seen:
                require(seen[key] == stance, '相同摘录立场冲突')
                continue
            seen[key] = stance
            matrix[q]['证据'].append({'来源': url, '标题': title, '定位': text(claim['location']), '立场': stance, '摘录': quote})
    for cell in matrix.values():
        rows = cell['证据']
        signs = {r['立场'] for r in rows} - {'背景'}
        cell['来源数'] = len({r['来源'] for r in rows})
        cell['状态'] = ['缺少直接证据', '单向证据', '存在分歧'][len(signs)]
    return {'summary': {'专题': text(d['topic']), '来源数': len(urls)}, 'matrix': matrix}


if __name__ == '__main__':
    run(analyze, validate)
