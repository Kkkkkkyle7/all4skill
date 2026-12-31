from html.parser import HTMLParser
from urllib.parse import urlsplit
from runner import require, text


def source(value):
    url = text(value).split('#', 1)[0]
    parts = urlsplit(url)
    require(parts.scheme == 'https' and parts.hostname and parts.username is None and not any(c.isspace() for c in url), '需 HTTPS 来源')
    return url


def clean(value):
    return ' '.join(value.split())


class Article(HTMLParser):
    ignore = {'script', 'style', 'nav', 'footer', 'aside', 'noscript', 'template', 'svg'}
    blocks = {'article', 'section', 'main', 'div', 'p', 'h1', 'h2', 'h3', 'li', 'br', 'tr', 'blockquote'}

    def __init__(self):
        super().__init__()
        self.skip = []
        self.heading = False
        self.title = []
        self.body = []

    def handle_starttag(self, tag, attrs):
        if tag in self.ignore:
            self.skip.append(tag)
        elif not self.skip:
            if tag == 'title':
                self.heading = True
            elif tag in self.blocks:
                self.body.append('\n')

    def handle_endtag(self, tag):
        if self.skip:
            if tag == self.skip[-1]:
                self.skip.pop()
        elif tag == 'title':
            self.heading = False
        elif tag in self.blocks:
            self.body.append('\n')

    def handle_data(self, value):
        if not self.skip:
            (self.title if self.heading else self.body).append(value)


def extract(page):
    require(isinstance(page, dict) and ('html' in page) != ('text' in page), '每页提供 html 或 text 之一')
    title = page.get('title')
    if 'html' in page:
        parser = Article()
        parser.feed(text(page['html']))
        parser.close()
        title = title or ''.join(parser.title)
        body = ''.join(parser.body)
    else:
        body = text(page['text'])
    lines = [clean(line) for line in body.splitlines() if clean(line)]
    require(lines, '未提取到正文')
    return clean(text(title)), lines
