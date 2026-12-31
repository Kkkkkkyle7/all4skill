import argparse
from pathlib import Path
import re
import shutil


def main():
    parser = argparse.ArgumentParser(description='将所选 Skill 导出到新项目的 .dsh/skills，不覆盖同名目录')
    parser.add_argument('project', type=Path)
    parser.add_argument('skills', nargs='+', help='空格分隔的 Skill 名称')
    args = parser.parse_args()
    root = Path(__file__).resolve().parent
    target = args.project.expanduser().resolve() / '.dsh' / 'skills'
    if not target.parent.parent.is_dir() or target.parent.is_symlink() or target.is_symlink():
        parser.error('请选择已有项目，目标目录不能为软链接')
    plan = []
    for name in dict.fromkeys(args.skills):
        if not re.fullmatch('[a-z0-9]+(?:-[a-z0-9]+)*', name):
            parser.error('无效名称')
        base = root / name
        dest = target / name
        if not (base / 'SKILL.md').is_file() or base.is_symlink() or dest.exists() or dest.is_symlink():
            parser.error(f'源无效或目标已存在：{name}')
        paths = [Path('SKILL.md')]
        for part in ('scripts', 'templates', 'references'):
            folder = base / part
            if folder.is_symlink() or not folder.is_dir():
                parser.error(f'缺少有效资源：{part}')
            for item in sorted(folder.iterdir()):
                if item.is_file() and item.suffix in ('.py', '.md', '.html', '.json') and '.local.' not in item.name:
                    paths.append(item.relative_to(base))
        if any((base / p).is_symlink() for p in paths):
            parser.error('不能导出软链接')
        plan.append((base, dest, paths))
    for base, dest, paths in plan:
        dest.mkdir(parents=True, exist_ok=False)
        for path in paths:
            (dest / path).parent.mkdir(exist_ok=True)
            shutil.copyfile(base / path, dest / path)
        print(dest)


if __name__ == '__main__':
    main()
