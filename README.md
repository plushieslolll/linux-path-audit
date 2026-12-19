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

## Test

Run `python3 test_cli.py` to check the command line examples.
