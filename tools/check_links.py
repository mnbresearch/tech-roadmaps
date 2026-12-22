"""Check every external link in the repository's Markdown files.

    python tools/check_links.py

Exits 1 if any link fails. Some sites block automated requests; their
links are retried with GET and a browser-like User-Agent before failing.
"""
from __future__ import annotations

import concurrent.futures as cf
import pathlib
import re
import sys
import urllib.error
import urllib.parse
import urllib.request

ROOT = pathlib.Path(__file__).resolve().parents[1]
LINK = re.compile(r"\]\((https?://[^)\s]+)\)")
SKIP = ("img.shields.io", "github.com/mnbresearch/", "mnbresearch.github.io")
UA = "Mozilla/5.0 (Macintosh; Intel Mac OS X 14_0) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124 Safari/537.36"


def check(url: str) -> tuple[str, str | None]:
    last = None
    for method in ("HEAD", "GET"):
        try:
            req = urllib.request.Request(url, method=method, headers={"User-Agent": UA})
            with urllib.request.urlopen(req, timeout=20) as r:
                if r.status < 400:
                    return url, None
                last = str(r.status)
        except urllib.error.HTTPError as e:
            if e.code in (301, 302, 303, 307, 308) and e.headers.get("Location"):
                _, err = check(urllib.parse.urljoin(url, e.headers["Location"]))
                return url, err
            last = str(e.code)
        except Exception as e:  # noqa: BLE001
            last = type(e).__name__
    return url, last


def main() -> None:
    urls: dict[str, set[str]] = {}
    for md in ROOT.rglob("*.md"):
        if ".venv" in md.parts or "node_modules" in md.parts:
            continue
        for u in LINK.findall(md.read_text(encoding="utf-8")):
            if not any(s in u for s in SKIP):
                urls.setdefault(u, set()).add(str(md.relative_to(ROOT)))
    with cf.ThreadPoolExecutor(12) as ex:
        bad = [(u, err) for u, err in ex.map(check, sorted(urls)) if err]
    for u, err in bad:
        print(f"FAIL {err:>6}  {u}  ({', '.join(sorted(urls[u]))})")
    print(f"{len(urls) - len(bad)}/{len(urls)} links OK")
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
