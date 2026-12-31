import argparse
import json
import sys
from pathlib import Path
from string import Template
from html import escape
from html.parser import HTMLParser

ROOT = Path(__file__).resolve().parents[1]


def require(ok, reason):
    if not ok:
        raise ValueError(reason)


def text(value, limit=500):
    require(isinstance(value, str) and 0 < len(value.strip()) <= limit and '\x00' not in value, '文本为空、过长或含空字符')
    return value.strip()


def unique(pairs):
    result = {}
    for key, value in pairs:
        require(key not in result, '重复 JSON 字段')
        result[key] = value
    return result


class Page(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids = set()
        self.targets = set()

    def handle_starttag(self, tag, attrs):
        require(tag not in ('script', 'iframe', 'object', 'embed', 'form'), '出现不支持的元素')
        for key, value in attrs:
            require(not key.startswith('on'), '不允许事件属性')
            if key == 'id':
                require(value not in self.ids, '重复页面锚点')
                self.ids.add(value)
            if key == 'href' and value.startswith('#'):
                self.targets.add(value[1:])


def run(build, validate):
    parser = argparse.ArgumentParser()
    parser.add_argument('input', help='JSON 文件、标准输入 - 或 demo')
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument('--out', type=Path, help='新建 HTML，不覆盖已有文件')
    mode.add_argument('--check', type=Path, help='复算并比对原始 HTML')
    args = parser.parse_args()
    try:
        demo = args.input == 'demo'
        path = ROOT / 'references/example.json' if demo else Path(args.input)
        raw = sys.stdin.read() if args.input == '-' else path.read_text(encoding='utf-8-sig')
        data = json.loads(raw, object_pairs_hook=unique)
        require(isinstance(data, dict), '输入须为 JSON 对象')
        result, fields = build(data)
        validate(data, result)
        source = (ROOT / 'templates/page.html').read_text(encoding='utf-8')
        page = Template(source).substitute(mode='模拟示例' if demo else '本地生成', **fields)
        check = Page()
        check.feed(page)
        check.close()
        require(check.targets <= check.ids, '页面存在无效跳转')
        if args.check:
            require(args.check.read_text(encoding='utf-8') == page, '内容与复算结果不同')
            print('复核通过')
        elif args.out:
            require(args.out.suffix.lower() == '.html', '输出须为 .html 文件')
            with args.out.open('x', encoding='utf-8') as out:
                out.write(page)
            print(args.out.resolve())
        else:
            sys.stdout.write(page)
    except (ValueError, TypeError, ArithmeticError, OSError, KeyError, IndexError, AttributeError) as exc:
        parser.error(f'输入或验收失败：{exc}')
