#!/usr/bin/env python3
"""Print a GitHub URL that opens the web editor with a new file already filled in.

Usage: prefill_url.py OWNER REPO PATH [--branch main] [--source LOCAL_FILE]

PATH is the path inside the repo (for example .github/workflows/ci.yml).
The content is read from LOCAL_FILE, or from PATH relative to the current folder.
"""
import argparse
import sys
import urllib.parse
from pathlib import Path

MAX_URL = 8000  # browsers and GitHub start refusing far longer URLs


def build(owner: str, repo: str, path: str, content: str, branch: str = "main") -> str:
    return (f"https://github.com/{owner}/{repo}/new/{branch}?filename={urllib.parse.quote(path)}"
            f"&value={urllib.parse.quote(content)}")


def main(argv=None) -> int:
    p = argparse.ArgumentParser()
    p.add_argument("owner")
    p.add_argument("repo")
    p.add_argument("path")
    p.add_argument("--branch", default="main")
    p.add_argument("--source")
    a = p.parse_args(argv)
    content = Path(a.source or a.path).read_text(encoding="utf-8")
    url = build(a.owner, a.repo, a.path, content, a.branch)
    if len(url) > MAX_URL:
        print(f"URL is {len(url)} chars. Too long for one prefill: split the file or upload it renamed.",
              file=sys.stderr)
        return 1
    print(url)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
