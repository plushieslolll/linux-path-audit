#!/usr/bin/env python3
"""Identify repeated directories and implicit current directory entries in PATH"""
import json
import sys
import os

jsonl = sys.argv[1:2] == ['--jsonl']
if jsonl:
    del sys.argv[1]

if sys.argv[1:] in (["-h"], ["--help"]):
    print("Usage: python3 linux-path-audit.py [--jsonl] [SEARCH_PATH]")
    print(__doc__)
    print('Use --jsonl first for one JSON object per result.')
    print('Omit the argument to inspect your Linux PATH. Compares names ignoring trailing slashes without resolving symlinks or changing the environment.')
    print('Example: python3 linux-path-audit.py /usr/bin:/bin::/usr/bin')
    sys.exit(0)

if len(sys.argv) == 3 and sys.argv[1] == "--":
    del sys.argv[1]

seen = {}
for n, item in enumerate((sys.argv[1] if len(sys.argv)>1 else os.environ.get('PATH','')).split(':'),1):
    if not item:
        if jsonl:
            print(json.dumps({
                'index': n,
                'issue': 'empty',
            }, allow_nan=False))
        else:
            print(n,'empty entry means current directory')
    # Do not collapse .. because a preceding component could be a symlink.
    parts = [part for part in item.split('/') if part not in ('', '.')]
    prefix = '/' if item.startswith('/') else ''
    key = prefix + '/'.join(parts) or '.'
    if key in seen:
        if jsonl:
            print(json.dumps({
                'index': n,
                'issue': 'duplicate',
                'path': key,
                'first_index': seen[key],
            }, allow_nan=False))
        else:
            print(n,'duplicates',seen[key],key)
    seen.setdefault(key,n)
