import sys
sys.dont_write_bytecode = True
import json
import unicodedata
from pathlib import Path
from tempfile import NamedTemporaryFile
from runner import ROOT, run, require, texts


def normalize(value):
    return ' '.join(unicodedata.normalize('NFKC', value).casefold().split())


def analyze(data, save=False):
    incoming = texts(data['ideas'])
    require(incoming, 'ideas 不能为空')
    path = ROOT / 'ideas.json'
    existing = []
    if save:
        require(not path.is_symlink(), '拒绝使用链接作为存储')
        if path.exists():
            require(path.is_file(), '存储必须是文件')
            existing = texts(json.loads(path.read_text(encoding='utf-8')))
    unique = {}
    for value in existing:
        unique.setdefault(normalize(value), value)
    added, duplicates = [], []
    for value in incoming:
        key = normalize(value)
        if key in unique:
            duplicates.append(dict(input=value, matched=unique[key]))
        else:
            unique[key] = value
            added.append(value)
    if save and added:
        body = json.dumps(list(unique.values()), ensure_ascii=False, indent=2) + '\n'
        with NamedTemporaryFile(dir=ROOT, delete=False) as tmp:
            staging = Path(tmp.name)
            try:
                tmp.write(body.encode('utf-8'))
                tmp.close()
                staging.replace(path)
            finally:
                staging.unlink(missing_ok=True)
    return dict(storage='已合并到 ideas.json' if save else '仅本次，未读写存储',
                added=added, duplicates=duplicates, total=len(unique))


if __name__ == '__main__':
    run(analyze, storage=True)
