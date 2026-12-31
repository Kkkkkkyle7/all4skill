import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
NAMES = '''ab-review cost-diagnosis model-diagnosis strategy-simulator paper-to-practice
ui-palette dev-radar launch-deck focus-guard idea-parking session-handoff ai-contract
ai-retrospective web-to-knowledge web-watch github-radar paper-radar research-collector'''.split()


class Skills(unittest.TestCase):
    def invoke(self, name, *args, data=None, error=False):
        cli = ROOT / name / 'scripts/run.py'
        with tempfile.TemporaryDirectory() as tmp:
            result = subprocess.run([sys.executable, '-B', str(cli), *args], input=json.dumps(data),
                                    cwd=tmp, capture_output=True, text=True, timeout=15)
        self.assertEqual(result.returncode == 0, not error, result.stderr)
        self.assertNotIn('Traceback', result.stderr)
        return result.stdout

    def test_inventory(self):
        for name in NAMES:
            with self.subTest(name=name):
                base = ROOT / name
                _, meta, body = (base / 'SKILL.md').read_text(encoding='utf-8').split('---', 2)
                self.assertIn('name: '+name, meta)
                self.assertIn('description:', meta)
                self.assertIn('scripts/run.py', body)
                self.assertTrue((base / 'scripts/validate.py').is_file())
                self.assertTrue(any((base / 'templates').iterdir()))
                self.assertTrue(json.loads((base / 'references/example.json').read_text(encoding='utf-8')))
                self.assertTrue(self.invoke(name, 'demo').strip())

    def test_conversations(self):
        self.assertIn('支线', self.invoke('focus-guard', 'demo'))
        self.assertIn('验证断网后导出', self.invoke('session-handoff', 'demo'))
        self.assertIn('缺少明确授权', self.invoke('ai-contract', 'demo'))
        self.assertIn('50.0%', self.invoke('ai-retrospective', 'demo'))
        self.invoke('ai-retrospective', '-', data={'authorized': False}, error=True)
        for name in ['focus-guard', 'session-handoff', 'idea-parking', 'ai-contract']:
            self.invoke(name, '-', data={}, error=True)

    def test_export(self):
        with tempfile.TemporaryDirectory() as tmp:
            cmd = [sys.executable, '-B', ROOT / 'export_dsh.py', tmp, *NAMES[8:]]
            subprocess.run(cmd, check=True, capture_output=True)
            self.assertNotEqual(subprocess.run(cmd, capture_output=True).returncode, 0)
            skills = Path(tmp) / '.dsh/skills'
            for name in NAMES[8:]:
                self.assertTrue(subprocess.check_output([sys.executable, '-B', skills / name / 'scripts/run.py', 'demo']))
            base = skills / 'idea-parking'
            for _ in range(2):
                subprocess.run([sys.executable, '-B', base / 'scripts/run.py', '-', '--save'],
                               input=b'{"ideas":["A", "a"]}', capture_output=True, check=True)
            self.assertEqual(json.loads((base / 'ideas.json').read_text()), ['A'])

    def test_knowledge(self):
        name = 'web-to-knowledge'
        page = {'url': 'https://example.org', 'html': '<title>手册</title><nav>跳过</nav><p>内容</p><p>内容</p>'}
        report = self.invoke(name, '-', data={'pages': [page]})
        self.assertNotIn('跳过', report)
        self.assertEqual(report.count('内容'), 1)
        self.invoke(name, '-', data={'pages': [page, page]}, error=True)

    def test_watch(self):
        name = 'web-watch'
        page = {'url': 'https://example.org', 'title': '更新', 'date': '2026-01-01', 'text': '开始\n时间 1'}
        d = {'before': page, 'after': dict(page, text='开始\n时间 2'), 'ignore_prefixes': ['时间']}
        self.assertIn('"提醒": false', self.invoke(name, '-', data=d))
        d['after']['text'] = '新增\n开始\n' + '\n'.join(map(str, range(20)))
        self.assertIn('"提醒": true', self.invoke(name, '-', data=d))
        d['after']['url'] += '/other'
        self.invoke(name, '-', data=d, error=True)

    def test_research(self):
        name = 'research-collector'
        report = self.invoke(name, 'demo')
        self.assertIn('存在分歧', report)
        self.assertIn('缺少直接证据', report)
        data = json.loads((ROOT / name / 'references/example.json').read_text(encoding='utf-8'))
        data['sources'][0]['claims'][0]['quote'] = '这不是实际摘录'
        self.invoke(name, '-', data=data, error=True)

    def test_recheck(self):
        for name in ['research-collector', 'web-watch', 'web-to-knowledge']:
            with tempfile.TemporaryDirectory() as tmp:
                p = Path(tmp) / 'report.md'
                report = self.invoke(name, 'demo')
                p.write_text(report, encoding='utf-8')
                self.invoke(name, 'demo', '--check', str(p))
                p.write_text(report + '修改', encoding='utf-8')
                self.invoke(name, 'demo', '--check', str(p), error=True)


if __name__ == '__main__':
    unittest.main()
