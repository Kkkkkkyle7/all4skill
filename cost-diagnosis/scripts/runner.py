import argparse
import json
import math
import sys
from pathlib import Path
from string import Template

ROOT = Path(__file__).resolve().parents[1]


def require(test, message):
    if not test:
        raise ValueError(message)


def number(x):
    require(type(x) in (int, float) and math.isfinite(x), '需要有限数值')
    return x


def text(x):
    require(isinstance(x, str) and x.strip(), '需要非空文本')
    return x.strip()


def unique(items):
    result = {}
    for key, value in items:
        require(key not in result, 'JSON 键重复')
        result[key] = value
    return result


def run(analyze, validate):
    parser = argparse.ArgumentParser()
    parser.add_argument('input', help='JSON 路径、- 或 demo')
    parser.add_argument('--check', type=Path, help='重新计算并核对已有报告')
    args = parser.parse_args()
    try:
        demo = args.input == 'demo'
        path = ROOT / 'references/example.json' if demo else Path(args.input)
        raw = sys.stdin.read() if args.input == '-' else path.read_text(encoding='utf-8-sig')
        data = json.loads(raw, object_pairs_hook=unique)
        require(isinstance(data, dict), '顶层须为 JSON 对象')
        result = analyze(data)
        validate(data, result)
        def render(value):
            body = json.dumps(value, ensure_ascii=False, indent=2, allow_nan=False)
            return '```json\n' + body.replace('`', '\\u0060') + '\n```'
        template = Template((ROOT / 'templates/report.md').read_text(encoding='utf-8'))
        report = template.substitute(mode='模拟示例' if demo else '输入数据', **{k: render(v) for k, v in result.items()})
        if args.check:
            require(args.check.read_text(encoding='utf-8') == report, '报告与重算结果不一致')
            print('复核通过')
        else:
            sys.stdout.write(report)
    except (ValueError, TypeError, ArithmeticError, OSError, KeyError, IndexError, AttributeError) as exc:
        parser.error(f'输入或校验失败：{exc}')
