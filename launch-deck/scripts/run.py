from runner import escape, require, run, text
from validate import validate


def build(d):
    slides = d['slides']
    require(isinstance(slides, list) and 2 <= len(slides) <= 20, '需 2–20 页')
    timeline, pages, menu = [], [], []
    cursor = 0
    for i, row in enumerate(slides, 1):
        seconds = row['seconds']
        require(type(seconds) is int and 1 <= seconds <= 120, '单页时长须为 1–120 秒')
        title = escape(text(row['title'], 64))
        body, source = escape(text(row['body'], 400)), escape(text(row['source'], 150))
        end = cursor + seconds
        timeline.append((title, cursor, end))
        prev = f'<a href="#p{i-1}">上一页</a>' if i > 1 else ''
        nxt = f'<a href="#p{i+1}">下一页 →</a>' if i < len(slides) else '<a href="#p1">回到开头</a>'
        menu.append(f'<a href="#p{i}">{i}. {title}</a>')
        pages.append(f'<section id="p{i}"><small>{i:02}/{len(slides):02} · {cursor}–{end} 秒</small><h2>{title}</h2><p>{body}</p><footer>依据：{source}</footer><nav>{prev}{nxt}<a href="#top">目录</a></nav></section>')
        cursor = end
    return timeline, {'product': escape(text(d['product'], 80)), 'audience': escape(text(d['audience'], 100)),
                      'duration': cursor, 'menu': ''.join(menu), 'pages': ''.join(pages)}


if __name__ == '__main__':
    run(build, validate)
