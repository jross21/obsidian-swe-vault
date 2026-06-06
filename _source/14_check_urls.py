#!/usr/bin/env python3
"""Phase G (part): verify external links in notes are live.

Scans all notes for markdown links to http(s) URLs and issues a lightweight
request to each unique URL. Reports any that don't return a 2xx/3xx status.
Read-only. Best-effort: network errors are reported, not fatal.

NOTE: requires outbound network access. If every URL reports ERR:URLError,
the environment has no direct network egress from Python (e.g. a sandbox) —
that's a false negative, not 905 dead links. Run it where Python can reach
the internet. The vault's links were sourced from live web searches.
"""
import os
import re
import sys
import urllib.request
import urllib.error
from collections import defaultdict

VAULT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EXCLUDE = {"_source", ".obsidian", ".git"}
URL_RE = re.compile(r"\]\((https?://[^)\s]+)\)")
UA = {"User-Agent": "Mozilla/5.0 (vault-link-check)"}

urls = defaultdict(list)  # url -> [files]
for root, dirs, files in os.walk(VAULT):
    dirs[:] = [d for d in dirs if d not in EXCLUDE]
    for fn in files:
        if not fn.endswith(".md"):
            continue
        path = os.path.join(root, fn)
        for u in URL_RE.findall(open(path).read()):
            urls[u].append(fn)

print(f"unique external URLs: {len(urls)}")
bad = []
for i, url in enumerate(sorted(urls), 1):
    status = None
    for method in ("HEAD", "GET"):
        try:
            req = urllib.request.Request(url, method=method, headers=UA)
            with urllib.request.urlopen(req, timeout=12) as r:
                status = r.status
            break
        except urllib.error.HTTPError as e:
            status = e.code
            if e.code in (403, 405, 429):  # try GET / treat as live-ish
                continue
            break
        except Exception as e:
            status = f"ERR:{type(e).__name__}"
            continue
    ok = isinstance(status, int) and 200 <= status < 400
    # many sites block bots with 403; treat 403 as "likely live"
    if status == 403:
        ok = True
    if not ok:
        bad.append((url, status, urls[url][0]))
    if i % 25 == 0:
        print(f"  checked {i}/{len(urls)}")

print(f"\nlikely-dead links: {len(bad)}")
for url, status, where in bad:
    print(f"  [{status}] {url}   (in {where})")

sys.exit(1 if bad else 0)
