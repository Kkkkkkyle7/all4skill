import argparse
import json
import sys
from pathlib import Path
from string import Template

ROOT = Path(__file__).resolve().parents[1]


def require(condition, message):
    if not condition:
        raise ValueError(message)


def text(value):
    require(isinstance(value, str) and value.strip(), "需要非空文本")
    return value.strip()


def texts(values):
    require(isinstance(values, list), "需要文本数组")
    return [text(v) for v in values]


def unique(pairs):
    result = dict(pairs)
    require(len(result) == len(pairs), "JSON 键重复")
    return result


def run(analyze, storage=False):
    parser = argparse.ArgumentParser()
    parser.add_argument("input", help="demo、JSON 文件或 -")
    if storage:
        parser.add_argument("--save", action="store_true", help="合并到本 Skill 的 ideas.json")
    args = parser.parse_args()
    try:
        demo = args.input == "demo"
        save = storage and args.save
        require(not (demo and save), "演示不能保存")
        path = ROOT / "references/example.json" if demo else Path(args.input)
        raw = sys.stdin.read() if args.input == "-" else path.read_text(encoding="utf-8-sig")
        data = json.loads(raw, object_pairs_hook=unique)
        require(isinstance(data, dict), "顶层必须是对象")
        template = Template((ROOT / "templates/report.md").read_text(encoding="utf-8"))
        from validate import validate
        result = analyze(data, save) if storage else analyze(data)
        validate(data, result)
        fields = {}
        for key, value in result.items():
            body = value if isinstance(value, str) else json.dumps(value, ensure_ascii=False, indent=2)
            fields[key] = "\n".join("    " + line for line in body.splitlines())
        sys.stdout.write(template.substitute(mode="模拟示例" if demo else "输入数据", **fields))
    except (ValueError, OSError, RecursionError, KeyError) as exc:
        parser.error(f"输入或校验失败：{exc}")
