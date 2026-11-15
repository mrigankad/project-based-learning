#!/usr/bin/env python3
"""Check every http(s) URL in library/*.md. Stdlib only.

Usage: python scripts/check_links.py [--json out.json]
Browser-like User-Agent, follows redirects manually (records final URL and whether
every hop was permanent), HEAD then GET. 400/403/405/406/429 from known bot-blocking hosts
are reported as "blocked" (unverified), not broken. 10s timeout, 8 workers.
"""
import glob, json, re, sys, urllib.request, urllib.error
from urllib.parse import urljoin, urlparse
from concurrent.futures import ThreadPoolExecutor

URL_RE = re.compile(r'\]\((https?://[^)\s]+)\)|<(https?://[^>\s]+)>')
UA = {
    "User-Agent": ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
                   "(KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36"),
    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
    "Accept-Language": "en-US,en;q=0.9",
}
TIMEOUT, WORKERS, MAX_HOPS = 10, 8, 8
# Hosts known to answer scripts with 403/429 even when the page exists.
BLOCKING_HOSTS = ("medium.com", "leetcode.com", "docs.unrealengine.com",
                  "dev.epicgames.com", "becominghuman.ai", "towardsdatascience.com",
                  "uber.com", "linkedin.com", "arjunsreedharan.org", "hackernoon.com",
                  "w3.org", "frontendmentor.io", "figma.com", "meta.com", "oculus.com",
                  "learn.unity.com", "kodeco.com", "web.archive.org")
BLOCK_CODES = ("400", "403", "405", "406", "429")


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


def is_blocking_host(url):
    host = urlparse(url).hostname or ""
    return any(host == h or host.endswith("." + h) for h in BLOCKING_HOSTS)


def fetch(url):
    """HEAD then GET. Returns (code, location) or (error name, None)."""
    last = "error"
    for method in ("HEAD", "GET"):
        try:
            code, loc = request(url, method)
        except Exception as e:
            last = type(e).__name__
            continue
        if code < 400:
            return code, loc
        last = str(code)
    return last, None


def check(url):
    """Follow redirects manually. Returns (url, status, code, final, permanent)."""
    cur, first, permanent = url, None, True
    for _ in range(MAX_HOPS):
        code, loc = fetch(cur)
        if isinstance(code, int) and 300 <= code < 400 and loc:
            first = first or code
            permanent = permanent and code in (301, 308)
            cur = urljoin(cur, loc)
            continue
        if isinstance(code, int):
            status = "redirect" if first else "ok"
            return url, status, first or code, (cur if first else None), permanent
        if is_blocking_host(cur) and (code in BLOCK_CODES or not code.isdigit()):
            return url, "blocked", code, (cur if first else None), permanent
        return url, "broken", code, (cur if first else None), permanent
    return url, "broken", "TooManyRedirects", None, False


def main():
    urls = {}
    for path in sorted(glob.glob("library/*.md")):
        for m in URL_RE.finditer(open(path, encoding="utf-8").read()):
            u = (m.group(1) or m.group(2)).rstrip(".,;")
            urls.setdefault(u, set()).add(path.replace("\\", "/"))
    with ThreadPoolExecutor(WORKERS) as ex:
        results = list(ex.map(check, urls))
    out = [dict(url=u, status=s, code=str(c), final=f, permanent=p, files=sorted(urls[u]))
           for u, s, c, f, p in results]
    dest = sys.argv[2] if len(sys.argv) > 2 and sys.argv[1] == "--json" else "link-audit.json"
    json.dump(out, open(dest, "w"), indent=1)
    for s in ("ok", "redirect", "blocked", "broken"):
        print(s, sum(1 for o in out if o["status"] == s))
    print("total", len(out))


if __name__ == "__main__":
    main()
