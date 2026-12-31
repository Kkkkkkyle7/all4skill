import re
from runner import escape, require, run, text
from validate import validate


def light(color):
    channels = [int(color[i:i+2], 16)/255 for i in (1, 3, 5)]
    linear = [x/12.92 if x <= .04045 else ((x+.055)/1.055)**2.4 for x in channels]
    return sum(a*b for a, b in zip(linear, (.2126, .7152, .0722)))


def ratio(a, b):
    low, high = sorted((light(a), light(b)))
    return (high+.05)/(low+.05)


def build(d):
    name, brand = escape(text(d['name'], 80)), text(d['brand'])
    require(re.fullmatch('#[0-9a-fA-F]{6}', brand), '品牌色应为 #RRGGBB')
    ink = max(('#000000', '#ffffff'), key=lambda c: ratio(brand, c))
    cards, css, result = [], [], []
    for label, selector, bg, fg in [('浅色', ':root', '#ffffff', '#171927'), ('深色', '[data-theme="dark"]', '#121521', '#fafaff')]:
        tokens = f'--bg:{bg}; --fg:{fg}; --brand:{brand}; --on-brand:{ink};'
        css.append(f'{selector} {{ {tokens} }}')
        a, b, c = ratio(bg, fg), ratio(brand, ink), ratio(brand, bg)
        result.append((a, b, c))
        hint = '不宜作小字' if c < 4.5 else '可作小字'
        cards.append(f'<article style="{tokens}"><small>{label}</small><h2>{name}</h2><span>开始使用</span><p>正文 {a:.3f}:1 · 按钮文字 {b:.3f}:1</p>品牌色对背景 {c:.3f}:1 · {hint}</article>')
    return result, {'name': name, 'cards': ''.join(cards), 'css': escape('\n'.join(css))}


if __name__ == '__main__':
    run(build, validate)
