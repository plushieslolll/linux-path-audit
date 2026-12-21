# linux-path-audit

Identify repeated directories and implicit current directory entries in PATH.

Omit the argument to inspect your Linux PATH. Compares names ignoring trailing slashes without resolving symlinks or changing the environment.

## Try it

Requires Python 3.10+ with no third-party packages. Run from the downloaded repository.

```sh
python3 linux-path-audit.py /usr/bin:/bin::/usr/bin
```

```text
3 empty entry means current directory
4 duplicates 1 /usr/bin
```

## JSON Lines

Write PATH diagnostics as newline-delimited JSON for use in scripts. The default text output stays unchanged.

```sh
python3 linux-path-audit.py --jsonl /usr/bin:/bin::/usr/bin
```

First output record

```json
{"index": 3, "issue": "empty"}
```

## Test

Run `python3 test_cli.py` to check the command line examples.
