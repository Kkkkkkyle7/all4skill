from article import extract
from runner import require


def validate(d, result):
    cards = result['cards']
    require(len({c['来源'] for c in cards}) == len(d['pages']), '重复来源或缺页')
    for card, page in zip(cards, d['pages']):
        lines = list(dict.fromkeys(extract(page)[1]))
        for row in card['证据']:
            require(lines[row['段']-1].startswith(row['摘录'].removesuffix('…')), '摘录无法回查')
