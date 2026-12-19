#!/usr/bin/env python3
"""Identify repeated directories and implicit current directory entries in PATH"""
import sys
import os
seen = {}
for n, item in enumerate((sys.argv[1] if len(sys.argv)>1 else os.environ.get('PATH','')).split(':'),1):
    if not item:
        print(n,'empty entry means current directory')
    key = item.rstrip('/') or ('/' if item else '.')
    if key in seen:
        print(n,'duplicates',seen[key],key)
    seen.setdefault(key,n)
