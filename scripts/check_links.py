#!/usr/bin/env python3
"""Check every http(s) URL in library/*.md. Stdlib only.

Usage: python scripts/check_links.py [--json out.json]
Tries HEAD first, falls back to GET. 10s timeout, 8 workers.
"""
import glob, json, re, sys, urllib.request, urllib.error
from concurrent.futures import ThreadPoolExecutor

URL_RE = re.compile(r'\]\((https?://[^)\s]+)\)|<(https?://[^>\s]+)>')
UA = {"User-Agent": "Mozilla/5.0 (compatible; proof-of-work-link-audit/1.0)"}
TIMEOUT, WORKERS = 10, 8


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *a, **k):
        return None


def request(url, method):
    opener = urllib.request.build_opener(NoRedirect)
    req = urllib.request.Request(url, method=method, headers=UA)
    try:
        with opener.open(req, timeout=TIMEOUT) as r:
            return r.status, r.headers.get("Location")
    except urllib.error.HTTPError as e:
        return e.code, e.headers.get("Location")


def check(url):
    last = "error"
    for method in ("HEAD", "GET"):
        try:
            code, loc = request(url, method)
        except Exception as e:
            last = type(e).__name__
            continue
        if code < 400:
            return url, ("redirect" if 300 <= code < 400 else "ok"), code, loc
        last = str(code)
    return url, "broken", last, None


def main():
    urls = {}
    for path in sorted(glob.glob("library/*.md")):
        for m in URL_RE.finditer(open(path, encoding="utf-8").read()):
            u = (m.group(1) or m.group(2)).rstrip(".,;")
            urls.setdefault(u, set()).add(path.replace("\\", "/"))
    with ThreadPoolExecutor(WORKERS) as ex:
        results = list(ex.map(check, urls))
    out = [dict(url=u, status=s, code=str(c), location=l, files=sorted(urls[u]))
           for u, s, c, l in results]
    dest = sys.argv[2] if len(sys.argv) > 2 and sys.argv[1] == "--json" else "link-audit.json"
    json.dump(out, open(dest, "w"), indent=1)
    for s in ("ok", "redirect", "broken"):
        print(s, sum(1 for o in out if o["status"] == s))
    print("total", len(out))


if __name__ == "__main__":
    main()
