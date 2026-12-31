from article import source
from runner import require


def validate(d, result):
    sources = {source(s['url']): ' '.join(s['text'].split()) for s in d['sources']}
    require(len(result['matrix']) == len(d['questions']), '缺少问题')
    for cell in result['matrix'].values():
        rows = cell['证据']
        for item in rows:
            require(item['摘录'] in sources[item['来源']], '引用不能回查')
        sides = [r['立场'] for r in rows]
        require((cell['状态'] == '存在分歧') == ('支持' in sides and '反对' in sides), '冲突状态不符')
