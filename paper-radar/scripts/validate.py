import io
import json
import sys
import unittest
from unittest.mock import patch
from urllib.parse import unquote_plus

import run

API = '''<feed xmlns="http://www.w3.org/2005/Atom"><entry>
<id>http://arxiv.org/abs/2601.00001v2</id><title>Chart design</title>
<category term="cs.HC"/><published>2026-01-31T23:59:59Z</published>
</entry></feed>'''
EXPECTED = 'https://arxiv.org/abs/2601.00001v2'
WINDOW = 'submittedDate:[202601010000 TO 202601312359]'
BAD = ['<feed>', '<html/>', '<!DOCTYPE feed><feed/>']


class Checks(unittest.TestCase):
    def setUp(self):
        self.cfg = json.loads((run.ROOT / 'references/example.json').read_text(encoding='utf-8'))
        mock = patch('http.client.HTTPSConnection')
        self.https = mock.start()
        self.addCleanup(mock.stop)

    def cli(self, *args):
        with patch.object(sys, 'argv', ['run.py', *args]), patch('sys.stdout', new_callable=io.StringIO) as out:
            run.main()
            return out.getvalue()

    def test_offline(self):
        demo = self.cli('demo')
        self.assertIn('候选 4 · 去重后 3 · 命中 1 · 展示 1', demo)
        self.assertEqual(demo, self.cli('references/example.json'))
        with patch('sys.stdin') as stdin:
            stdin.buffer = io.BytesIO(json.dumps(self.cfg).encode())
            self.assertEqual(demo, self.cli('-'))
        self.https.assert_not_called()

    def test_invalid(self):
        for args in [('demo', '--live'), ('references/example.json', '--liv'), ('missing.json',)]:
            with patch('sys.stderr', io.StringIO()), self.assertRaises(SystemExit) as error:
                self.cli(*args)
            self.assertEqual(error.exception.code, 2)
        for change in [dict(start='2026-02-01'), dict(limit=True), dict(topic=''), dict(items=None), dict(live=True)]:
            with self.assertRaises(ValueError):
                run.report({**self.cfg, **change})
        with self.assertRaises(ValueError):
            run.bounded(io.BytesIO(b'x' * (run.CAP + 1)))
        self.https.assert_not_called()

    def test_api(self):
        conn = self.https.return_value
        response = conn.getresponse.return_value
        response.status = 200
        response.read.return_value = API.encode()
        self.assertIn(EXPECTED, self.cli('references/example.json', '--live'))
        self.https.assert_called_once_with(run.provider.HOST, timeout=10)
        query = unquote_plus(conn.request.call_args.args[1])
        self.assertTrue(query.startswith(run.provider.PATH + '?'))
        self.assertIn(WINDOW, query)
        self.assertIn('chart', query)
        for raw in BAD:
            with self.assertRaises(ValueError):
                run.provider.parse(raw)
        response.status = 302
        with self.assertRaises(ValueError):
            run.report(self.cfg, True)
        self.assertEqual(conn.request.call_count, 2)


if __name__ == '__main__':
    unittest.main()
