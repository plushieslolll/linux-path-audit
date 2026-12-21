import json
import pathlib
import subprocess
import sys
import unittest

SCRIPT = pathlib.Path(__file__).with_name('linux-path-audit.py')

class Cases(unittest.TestCase):
    def check(self, args, data, expected):
        result = subprocess.run([sys.executable, SCRIPT, *args], input=data,
                                capture_output=True, text=True)
        if expected is None:
            self.assertNotEqual(result.returncode, 0)
        else:
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertEqual(result.stdout.strip(), expected)

    def test_help(self):
        for flag in ("-h", "--help"):
            with self.subTest(flag=flag):
                result = subprocess.run(
                    [sys.executable, SCRIPT, flag], input="invalid input",
                    capture_output=True, text=True, timeout=5,
                )
                self.assertEqual(result.returncode, 0, result.stderr)
                self.assertIn(f"Usage: python3 {SCRIPT.name}", result.stdout)
                self.assertIn("Example:", result.stdout)
                self.assertEqual(result.stderr, "")

    def test_input_boundaries(self):
        self.check(['/bin:/./bin:/bin//.'], '', '2 duplicates 1 /bin\n3 duplicates 1 /bin')
        self.check(['/a:/link/../a'], '', '')

    def test_json_lines(self):
        args = ['--jsonl', '/a::/a/']
        result = subprocess.run(
            [sys.executable, SCRIPT, *args], input='',
            capture_output=True, text=True, timeout=5,
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        rows = [json.loads(line) for line in result.stdout.splitlines()]
        expected = [{'index': 2, 'issue': 'empty'},
         {'index': 3, 'issue': 'duplicate', 'path': '/a', 'first_index': 1}]
        self.assertEqual(rows, expected)

    def test_examples(self):
        self.check(['/a:/a/'], '', '2 duplicates 1 /a')
        self.check(['/a:/b'], '', '')

if __name__ == '__main__':
    unittest.main()
