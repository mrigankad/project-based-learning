#!/usr/bin/env python3
"""Static site builder for Proof of Work.

Usage (from anywhere):  python site/build.py
Env:
  SITE_URL   absolute site URL, used for OG tags (default https://mrigankad.github.io/proof-of-work/)
  SITE_BASE  path the site is served under, used only by 404.html (default "/")
Output: site/_site (git-ignored).  Requires: pip install markdown
"""
import html
import math
import os
import posixpath
import re
import shutil
import sys
from pathlib import Path

import markdown

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
OUT = HERE / "_site"
REPO = "mrigankad/proof-of-work"
GH = "https://github.com/" + REPO
SITE_URL = os.environ.get("SITE_URL", "https://mrigankad.github.io/proof-of-work/").rstrip("/") + "/"
SITE_BASE = "/" + os.environ.get("SITE_BASE", "/").strip("/") + "/"
SITE_BASE = SITE_BASE.replace("//", "/")
SITE_NAME = "Proof of Work"
DESC = ("A field guide to surviving the engineering market with AI everywhere. "
        "Read where hiring actually is, build real projects, and turn each one into proof that gets you hired.")

POSES = ["00-market", "01-lane", "02-agents", "03-ladder", "04-ship", "05-proof", "06-hired", "07-afloat"]
TAGLINES = {
    0: "Where hiring is, quarter by quarter",
    1: "Choose a direction and commit to it",
    2: "Build fast, review harder",
    3: "Briefs from L1 to L5",
    4: "Real users, real logs",
    5: "Turn each project into a proof card",
    6: "Outreach, loops, offers",
    7: "Habits that keep you employable",
}
LEDES = {
    0: "Before you build anything, find out where hiring actually is. This chapter gives you a map, so every project you pick later points at real demand.",
    1: "You cannot be good at everything. Pick the lane that fits your strengths and the market, and make the choice cheap to reverse.",
    2: "AI agents write plausible code fast. Your job is to direct them, check their work, and own what ships.",
    3: "Pick one rung above your highest shipped level. Each brief is a finishable project with a spec, tests and a rubric.",
    4: "Unshipped work does not count. Put it on a public URL with a README, tests, and a way to run it.",
    5: "A proof card is a one-page public record of what you built, how you verified it, and what you would do next.",
    6: "Turn your proof into conversations: outreach that gets answered, interview loops, and offers you can compare.",
    7: "Keep the momentum after the offer, or between offers, without burning out or going stale.",
}
NAV = [("The Guide", "guide/index.html", "guide"), ("Projects", "projects/index.html", "projects"),
       ("Library", "library/index.html", "library")]

LOGO_SVG = ('<svg width="{s}" height="{s}" viewBox="0 0 64 64" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">'
            '<rect width="64" height="64" rx="16" fill="#4B3BFF"/>'
            '<path d="M22 16 H15 V48 H22" fill="none" stroke="#FFFFFF" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>'
            '<path d="M42 16 H49 V48 H42" fill="none" stroke="#FFFFFF" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>'
            '<rect x="25" y="25" width="14" height="14" rx="3.5" fill="#FFFFFF"/></svg>')
TRI_SVG = ('<svg width="18" height="18" viewBox="0 0 18 18" aria-hidden="true"><path d="M9 2 L17 16 H1 Z" fill="none" stroke="#FFFFFF" '
           'stroke-width="1.8" stroke-linejoin="round"/><path d="M9 7 V11" fill="none" stroke="#FFFFFF" stroke-width="1.8" '
           'stroke-linecap="round"/><circle cx="9" cy="13.4" r="1" fill="#FFFFFF"/></svg>')
BURGER_SVG = ('<svg width="24" height="24" viewBox="0 0 24 24" aria-hidden="true"><path d="M4 8h16M4 16h16" fill="none" '
              'stroke="#14123A" stroke-width="2.2" stroke-linecap="round"/></svg>')

esc = html.escape


# ---------------------------------------------------------------- helpers
def read(p):
    return Path(p).read_text(encoding="utf-8")


def rel(frm_out, to_out):
    """Relative URL from output page `frm_out` to output path `to_out` (both posix, relative to _site)."""
    d = posixpath.dirname(frm_out) or "."
    r = posixpath.relpath(to_out, d)
    return r


def root_of(out_path):
    d = posixpath.dirname(out_path)
    return "../" * (d.count("/") + 1) if d else ""


def title_case(s):
    words = s.split()
    return " ".join(w if (i and w.lower() in ("the", "a", "of")) else w[:1].upper() + w[1:] for i, w in enumerate(words))


def strip_md(s):
    s = re.sub(r"`([^`]*)`", r"\1", s)
    s = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", s)
    return re.sub(r"\*|(?<!\w)_|_(?!\w)", "", s).strip()


EMOJI_RE = re.compile("[\U0001F300-\U0001FAFF☀-➿⭐⬆️‍]")
LVL = {"\U0001F7E2": ("1", "Beginner"), "\U0001F7E1": ("2", "Intermediate"), "\U0001F534": ("3", "Advanced")}


def clean_emoji(md_text):
    """Brand rule: no emojis. Difficulty dots become text badges; other emoji are dropped."""
    for ch, (n, name) in LVL.items():
        badge = '<span class="lvl lvl-%s">%s</span>' % (n, name)
        md_text = re.sub(re.escape(ch) + r"\s*" + name, badge, md_text)
        md_text = md_text.replace(ch, badge)
    md_text = re.sub(EMOJI_RE.pattern + r"+\s*", "", md_text)
    return md_text


def split_h1(text):
    m = re.match(r"\s*#\s+(.+?)\s*\n", text)
    if m:
        return strip_md(m.group(1)), text[m.end():]
    return "", text


def read_minutes(text):
    return max(1, math.ceil(len(re.findall(r"\w+", text)) / 220))


# ---------------------------------------------------------------- pages
class Page:
    def __init__(self, src, out, kind):
        self.src, self.out, self.kind = src, out, kind  # src: posix path rel to repo root
        raw = read(ROOT / src)
        self.title, self.body_md = split_h1(raw)
        self.raw = raw
        self.html = ""
        self.toc = []
        self.meta = {}


def gather():
    pages = []
    for p in sorted((ROOT / "guide").glob("*.md")):
        name = p.name
        if name == "README.md":
            pages.append(Page("guide/README.md", "guide/index.html", "guide-index"))
        elif re.match(r"\d\d-", name):
            pages.append(Page("guide/" + name, "guide/" + name[:-3] + ".html", "chapter"))
    for p in sorted((ROOT / "projects").glob("*.md")):
        name = p.name
        if name == "README.md":
            pages.append(Page("projects/README.md", "projects/index.html", "projects-index"))
        elif name.startswith("_"):
            pages.append(Page("projects/" + name, "projects/" + name.lstrip("_").lower()[:-3] + ".html", "template"))
        elif re.match(r"\d\d-", name):
            pages.append(Page("projects/" + name, "projects/" + name[:-3] + ".html", "brief"))
    for p in sorted((ROOT / "library").glob("*.md")):
        name = p.name
        if name == "README.md":
            pages.append(Page("library/README.md", "library/index.html", "library-index"))
        else:
            pages.append(Page("library/" + name, "library/" + name[:-3] + ".html", "library"))
    return pages


def make_md():
    return markdown.Markdown(extensions=["tables", "fenced_code", "toc", "attr_list", "sane_lists"],
                             extension_configs={"toc": {"toc_depth": "2-3", "permalink": False}})


# -------------------------------------------------------------- post-process
def rewrite_links(body, page, src2out):
    """Rewrite relative .md links to built pages; other repo files link to GitHub; fix asset paths."""
    page_dir = posixpath.dirname(page.src)

    def fix(m):
        attr, url = m.group(1), m.group(2)
        if re.match(r"^(?:[a-z][a-z0-9+.-]*:|#|//)", url, re.I):
            return m.group(0)
        path, _, frag = url.partition("#")
        frag = "#" + frag if frag else ""
        if not path:
            return m.group(0)
        target = posixpath.normpath(posixpath.join(page_dir, path))
        if target in src2out:
            return '%s="%s%s"' % (attr, rel(page.out, src2out[target]), frag)
        if target.startswith("assets/") and (ROOT / target).exists():
            return '%s="%s%s"' % (attr, rel(page.out, target), frag)
        if target.startswith(".."):
            return m.group(0)
        full = ROOT / target
        if full.is_dir():
            return '%s="%s/tree/main/%s%s"' % (attr, GH, target.strip("/"), frag)
        if full.exists():
            return '%s="%s/blob/main/%s%s"' % (attr, GH, target, frag)
        return m.group(0)

    return re.sub(r'(href|src)="([^"]*)"', fix, body)


def decorate(body, page):
    root = root_of(page.out)
    # Foreman's note and Watch out callouts
    def note(m):
        inner = m.group(2)
        return ('<aside class="callout note"><div class="avatar" role="img" aria-label="The Foreman"></div><div>'
                '<div class="label">Foreman\'s note</div><div class="copy">%s</div></div></aside>' % inner.strip())

    def pit(m):
        inner = m.group(2)
        return ('<aside class="callout pitfall"><div class="pose" role="img" aria-label="The Foreman looking stuck" '
                'style="background-image:url(%sassets/foreman/stuck.png)"></div><div><div class="label">%s Common pitfall</div>'
                '<div class="copy">%s</div></div></aside>' % (root, TRI_SVG, inner.strip()))

    quote = r"(?:'|&#39;|&rsquo;|’)"
    body = re.sub(r"<blockquote>\s*<p><strong>(Foreman%ss note:)</strong>\s*(.*?)</blockquote>" % quote, note, body, flags=re.S)
    body = re.sub(r"<blockquote>\s*<p><strong>(Watch out:)</strong>\s*(.*?)</blockquote>", pit, body, flags=re.S)
    # callout inner content: first paragraph lost its opening tag
    body = body.replace('<div class="copy">', '<div class="copy"><p>').replace("</p>\n</div></div></aside>", "</p></div></div></aside>")
    body = re.sub(r'(<div class="copy"><p>)(.*?)(</div></div></aside>)',
                  lambda m: m.group(1) + (m.group(2) if m.group(2).rstrip().endswith("</p>") else m.group(2) + "</p>") + m.group(3),
                  body, flags=re.S)
    # task list items
    body = re.sub(r"<li>\s*\[( |x|X)\]\s*", '<li class="task">', body)
    # wrap tables
    body = re.sub(r"<table>", '<div class="table-wrap"><table>', body)
    body = body.replace("</table>", "</table></div>")
    # first "what you'll leave with" block
    body = re.sub(r'(<h2 id="what-youll-leave-with")>(.*?</h2>\s*<ul>.*?</ul>)',
                  r'<div class="leave">\1 class="plain">\2</div>', body, count=1, flags=re.S)
    body = body.replace('<h2 id="what-youll-leave-with" class="plain">', '<h2 id="what-youll-leave-with" class="plain">')
    return body


def render(page, src2out):
    md = make_md()
    text = clean_emoji(page.body_md)
    body = md.convert(text)
    page.toc = [(t["id"], t["name"]) for t in md.toc_tokens]
    body = rewrite_links(body, page, src2out)
    body = decorate(body, page)
    page.html = body
    return body


# ---------------------------------------------------------------- templates
def head(page_out, title, desc, extra="", canonical=None, root=None, noindex=False):
    root = root_of(page_out) if root is None else root
    full_title = title if title == SITE_NAME else "%s | %s" % (title, SITE_NAME)
    url = SITE_URL + (canonical if canonical is not None else page_out)
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(full_title)}</title>
<meta name="description" content="{esc(desc, quote=True)}">{'<meta name="robots" content="noindex">' if noindex else ""}
<meta name="theme-color" content="#4B3BFF">
<link rel="icon" type="image/svg+xml" href="{root}assets/logo.svg">
<link rel="canonical" href="{esc(url)}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="{SITE_NAME}">
<meta property="og:title" content="{esc(full_title, quote=True)}">
<meta property="og:description" content="{esc(desc, quote=True)}">
<meta property="og:url" content="{esc(url)}">
<meta property="og:image" content="{SITE_URL}assets/banner.png">
<meta property="og:image:width" content="1600">
<meta property="og:image:height" content="686">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{esc(full_title, quote=True)}">
<meta name="twitter:description" content="{esc(desc, quote=True)}">
<meta name="twitter:image" content="{SITE_URL}assets/banner.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Archivo:wght@400;500;600;800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{root}static/style.css">{extra}
</head>"""


def chapter_progress_block():
    return ('<div class="progress"><div class="r"><b>Your progress</b><span data-progress-count>0 of 9</span></div>'
            '<div class="bar"><i data-progress-bar></i></div></div>')


def header(page_out, active, chapters, root=None):
    root = root_of(page_out) if root is None else root
    nav = "".join('<a href="%s%s"%s>%s</a>' % (root, href, ' aria-current="page"' if key == active else "", label)
                  for label, href, key in NAV)
    first = chapters[0].out if chapters else "guide/index.html"
    mobile = "".join('<a class="top" href="%s%s">%s</a>' % (root, href, label) for label, href, _ in NAV)
    mobile += '<div class="eyebrow">The Guide</div><div class="side-list">'
    for c in chapters:
        num, name = chapter_num_name(c)
        mobile += ('<a class="side-item" data-chap="%s" href="%s%s"><span class="n">%s</span><span>%s</span></a>'
                   % (num, root, c.out, num, esc(name)))
    mobile += ('<a class="side-item" data-chap="08" href="%slibrary/index.html"><span class="n">08</span><span>Library</span></a></div>'
               % root)
    mobile += chapter_progress_block()
    return f"""<body class="{'home' if active == 'home' else ''}">
<a class="skip" href="#main">Skip to content</a>
<header class="site-header">
  <a class="brand" href="{root}index.html">{LOGO_SVG.format(s=32)}<span>{SITE_NAME}</span></a>
  <nav class="nav" aria-label="Main">{nav}</nav>
  <div class="header-actions">
    <a class="star" href="{GH}">&#9733; Star on GitHub</a>
    <a class="btn btn-dark" href="{root}{first}">Start chapter 00</a>
    <button class="burger" type="button" aria-label="Menu" aria-expanded="false" aria-controls="mobile-menu">{BURGER_SVG}</button>
  </div>
  <div class="mobile-menu" id="mobile-menu">{mobile}</div>
</header>"""


def footer(page_out, root=None):
    root = root_of(page_out) if root is None else root
    return f"""<footer class="site-footer"><span>MIT licensed. Built in public, and pull requests are welcome.</span>
<span><a href="{root}guide/index.html">Guide</a><a href="{root}projects/index.html">Projects</a><a href="{root}library/index.html">Library</a><a href="{GH}">GitHub</a></span></footer>
<script src="{root}static/app.js" defer></script>
</body>
</html>"""


def chapter_num_name(c):
    m = re.match(r"(\d\d)-", posixpath.basename(c.out))
    num = m.group(1)
    name = title_case(re.sub(r"^\d+\.\s*", "", c.title))
    return num, name


def sidebar_chapters(page, chapters):
    root = root_of(page.out)
    items = ""
    for c in chapters:
        num, name = chapter_num_name(c)
        cur = ' aria-current="page"' if c.out == page.out else ""
        items += ('<a class="side-item" data-chap="%s" href="%s%s"%s><span class="n">%s</span><span>%s</span></a>'
                  % (num, root, c.out, cur, num, esc(name)))
    cur = ' aria-current="page"' if page.kind in ("library-index",) else ""
    items += ('<a class="side-item" data-chap="08" href="%slibrary/index.html"%s><span class="n">08</span><span>Library</span></a>'
              % (root, cur))
    return ('<aside class="sidebar" aria-label="Chapters"><div class="eyebrow">The guide</div>'
            '<div class="side-list">%s</div>%s</aside>' % (items, chapter_progress_block()))


def toc_html(page, extra_label="On this page"):
    if not page.toc:
        return '<aside class="toc"></aside>'
    items = "".join('<li><a href="#%s">%s</a></li>' % (esc(i), esc(strip_md(n))) for i, n in page.toc if True)
    edit = '<a class="edit" href="%s/edit/main/%s">Edit this page on GitHub</a>' % (GH, page.src)
    return '<aside class="toc" aria-label="On this page"><div class="eyebrow">%s</div><ul>%s</ul>%s</aside>' % (extra_label, items, edit)


def toc_h2_only(page):
    """Chapter TOC lists H2 only, matching the design."""
    page.toc = [(i, n) for i, n in page.toc if re.search(r'<h2[^>]*id="%s"' % re.escape(i), page.html)]


def chap_menu(page, chapters):
    """Collapsible chapter list shown on narrow screens, where the sidebar is hidden."""
    root = root_of(page.out)
    cur_num = chapter_num_name(page)[0] if page.kind == "chapter" else None
    cur_name = chapter_num_name(page)[1] if page.kind == "chapter" else "The Guide"
    items = ""
    for c in chapters:
        num, name = chapter_num_name(c)
        cur = ' aria-current="page"' if c.out == page.out else ""
        items += ('<a class="side-item" data-chap="%s" href="%s%s"%s><span class="n">%s</span><span>%s</span></a>'
                  % (num, root, c.out, cur, num, esc(name)))
    items += '<a class="side-item" data-chap="08" href="%slibrary/index.html"><span class="n">08</span><span>Library</span></a>' % root
    chev = '<svg width="18" height="18" viewBox="0 0 18 18" aria-hidden="true"><path d="M4 7 L9 12 L14 7" fill="none" stroke="#14123A" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg>'
    return ('<details class="chap-menu"><summary><span class="n">%s</span><span class="t">%s</span>%s</summary>'
            '<div class="body"><div class="side-list">%s</div>%s</div></details>'
            % (cur_num or "", esc(cur_name), chev, items, chapter_progress_block()))


def pager(page, prev, nxt, prev_arrow=False):
    root = root_of(page.out)
    p = n = ""
    if prev:
        p = '<a class="prev" href="%s%s"><small>%s</small><b>%s%s</b></a>' % (root, prev[1], esc(prev[0]), "&larr; " if prev_arrow else "", esc(prev[2]))
    if nxt:
        n = '<a class="next" href="%s%s"><small>%s</small><b>%s &rarr;</b></a>' % (root, nxt[1], esc(nxt[0]), esc(nxt[2]))
    return '<nav class="pager" aria-label="Previous and next">%s%s</nav>' % (p, n)


def mark_done(id_, label):
    return ('<label class="mark-done"><input type="checkbox" data-mark="%s"><span>%s<small>Saved in this browser only.</small></span></label>'
            % (id_, label))


# ---------------------------------------------------------------- builders
def build_chapter(page, chapters, ctx):
    num, name = chapter_num_name(page)
    idx = int(num)
    root = root_of(page.out)
    toc_h2_only(page)
    mins = read_minutes(page.body_md)
    lede = LEDES.get(idx) or first_paragraph(page.body_md)
    chapters_total = len(chapters)
    prev = ("Previous", "guide/index.html", "Start here") if idx == 0 else (
        "Previous, chapter %s" % chapter_num_name(chapters[idx - 1])[0], chapters[idx - 1].out, chapter_num_name(chapters[idx - 1])[1])
    if idx + 1 < len(chapters):
        nn, nm = chapter_num_name(chapters[idx + 1])
        nxt = ("Next, chapter %s" % nn, chapters[idx + 1].out, nm)
    else:
        nxt = ("Next", "library/index.html", "Library")
    pose = POSES[idx] if idx < len(POSES) else "foreman"
    desc = "%s. %s" % (name, lede)
    out = head(page.out, name, desc) + header(page.out, "guide", chapters)
    out += '<main id="main" class="doc">' + sidebar_chapters(page, chapters)
    out += f"""<article class="main">{chap_menu(page, chapters)}
<header class="doc-head"><div class="txt"><div class="meta"><span class="chip">Chapter {num} of {chapters_total:02d}</span><span class="t">{mins} min read</span></div>
<h1>{esc(name)}</h1><p class="lede">{esc(lede)}</p></div>
<div class="art" role="img" aria-label="The Foreman, {esc(name)} pose" style="background-image:url({root}assets/foreman/{pose}.png)"></div></header>
<div class="prose">{page.html}</div>
{mark_done(num, "Mark this chapter as done")}
{pager(page, prev, nxt)}
</article>""" + toc_html(page) + "</main>" + footer(page.out)
    write(page.out, out)


def first_paragraph(md_text):
    for block in re.split(r"\n\s*\n", md_text):
        b = block.strip()
        if b and not b.startswith(("#", ">", "-", "|", "`", "1.", "*")):
            return re.sub(r"\s+", " ", EMOJI_RE.sub("", strip_md(b)))[:220]
    return ""


def build_guide_index(page, chapters):
    root = root_of(page.out)
    toc_h2_only(page)
    pose = "foreman"
    out = head(page.out, "The Guide", first_paragraph(page.body_md)) + header(page.out, "guide", chapters)
    out += '<main id="main" class="doc">' + sidebar_chapters(page, chapters)
    first = chapters[0]
    out += f"""<article class="main">{chap_menu(page, chapters)}
<header class="doc-head"><div class="txt"><div class="meta"><span class="chip">The guide</span><span class="t">{read_minutes(page.body_md)} min read</span></div>
<h1>{esc(strip_md(page.title.replace('Proof of Work: ', '').capitalize()) or 'The guide')}</h1></div>
<div class="art" role="img" aria-label="The Foreman" style="background-image:url({root}assets/foreman/{pose}.png)"></div></header>
<div class="prose">{page.html}</div>
{pager(page, None, ("Next, chapter 00", first.out, chapter_num_name(first)[1]))}
</article>""" + toc_html(page) + "</main>" + footer(page.out)
    write(page.out, out)


# ---------------------------------------------------------------- shared helpers for designed pages
CTX = {}
CHECK_SVG = ('<svg width="22" height="22" viewBox="0 0 22 22" aria-hidden="true"><circle cx="11" cy="11" r="11" fill="#4B3BFF"/>'
             '<path d="M6 11.5 L9.5 15 L16 7.5" fill="none" stroke="#FFFFFF" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/></svg>')
ARROW = "&rarr;"


def inline(md_text, page=None):
    """Render a short markdown fragment as inline HTML (no wrapping paragraph)."""
    h = make_md().convert(md_text.strip())
    h = re.sub(r"^<p>(.*)</p>$", r"\1", h.strip(), flags=re.S)
    if page is not None:
        h = rewrite_links(h, page, CTX["src2out"])
    return h


def slug(s):
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")


def split_sections(md_text):
    """Split markdown into (preamble, [(heading, body_md), ...]) on level-2 headings, ignoring fenced code."""
    pre, secs, cur, fence = [], [], None, False
    for line in md_text.split("\n"):
        if line.strip().startswith("```"):
            fence = not fence
        m = None if fence else re.match(r"##\s+(.+?)\s*$", line)
        if m:
            cur = [strip_md(m.group(1)), []]
            secs.append(cur)
        elif cur is None:
            pre.append(line)
        else:
            cur[1].append(line)
    return "\n".join(pre), [(h, "\n".join(b).strip("\n")) for h, b in secs]


def list_items(md_text, task=False):
    pat = r"^[-*]\s+\[[ xX]\]\s+(.+)$" if task else r"^[-*]\s+(.+)$"
    return re.findall(pat, md_text, re.M)


def first_sentence(s):
    return re.split(r"(?<=[.!?])\s+", s.strip(), maxsplit=1)[0]


def hours_label(h):
    m = re.match(r"(\d+(?:\.\d+)?|N)\b", h or "")
    return ("%s hrs" % m.group(1)) if m else (h or "")


# ---------------------------------------------------------------- projects: data
LANES = [("ai", "AI engineering", r"\bai\b"), ("backend", "Backend and platform", r"backend|platform"),
         ("frontend", "Frontend and mobile", r"frontend|mobile"), ("data", "Data and ML", r"\bdata\b|\bml\b"),
         ("devops", "DevOps and SRE", r"devops|sre"), ("embedded", "Embedded", r"embedded"), ("security", "Security", r"security")]
LANE_LABEL = {k: n for k, n, _ in LANES}


def parse_meta(pre):
    meta = {}
    for m in re.finditer(r"^\|\s*([^|]+?)\s*\|\s*([^|]+?)\s*\|\s*$", pre, re.M):
        meta[m.group(1).strip().lower()] = m.group(2).strip()
    return meta


def parse_milestones(md_text):
    out = []
    for line in md_text.split("\n"):
        m = re.match(r"^\d+\.\s+(.*)$", line.strip())
        if not m:
            continue
        body = m.group(1)
        t = re.match(r"\*\*(.+?)\s*\((?:about\s+)?([\d.]+(?:\s*(?:-|to)\s*[\d.]+)?)\s*hours?\)\s*[.:]?\*\*\s*[.:]?\s*(.*)$", body)
        if t:
            out.append((strip_md(t.group(1)), t.group(2), t.group(3)))
            continue
        t = re.match(r"\*\*(.+?)\*\*\s*[.:]?\s*(.*)$", body)
        out.append((strip_md(t.group(1)), "", t.group(2)) if t else (strip_md(body), "", ""))
    return out


def brief_info(page):
    pre, secs = split_sections(page.body_md)
    meta = parse_meta(pre)
    sec = {h.lower(): b for h, b in secs}
    level = re.match(r"L(\d)", meta.get("level", ""))
    level = "L" + level.group(1) if level else "L?"
    lane_full = strip_md(meta.get("lane", ""))
    lane = re.sub(r"\s*\(.*$", "", lane_full).strip()
    found = []
    for k, _, rx in LANES:
        m = re.search(rx, lane.lower())
        if m:
            found.append((m.start(), k))
    tags = [k for _, k in sorted(found)]
    summary_md = " ".join(sec.get("summary", "").split())
    h1 = re.sub(r"^(\d+|NN)\.\s*", "", page.title)
    m = re.match(r"(\d\d)-", posixpath.basename(page.src))
    card = CTX.get("readme", {}).get(m.group(1) if m else "", None)
    name = card[0] if card else h1
    short = re.sub(r"^(Build an?|Capstone:)\s+", "", name)
    short = short[:1].upper() + short[1:]
    page.meta = dict(
        level=level, lane=lane or lane_full, tags=tags, hours=meta.get("estimated hours", ""), prereq=meta.get("prerequisites", ""),
        h1=h1, card_lane=(card[1] if card else ""), summary=strip_md(summary_md), summary_md=summary_md, sec=sec, secs=secs, num=m.group(1) if m else "NN",
        name=name, short=short, capstone=name.lower().startswith("capstone"),
        crit=[strip_md(x) for x in list_items(sec.get("acceptance criteria", ""), task=True)],
        proof=[strip_md(x) for x in list_items(sec.get("proof to publish", ""))],
        learn=list_items(sec.get("what you'll learn", "")),
        stretch=[strip_md(x) for x in list_items(sec.get("stretch goals", ""))],
    )


def card_title(name):
    """Short title for a card: drop a trailing qualifier so titles stay on one or two lines."""
    if name.lower().startswith("capstone"):
        return re.split(r"\s+with\s+", name)[0]
    if ":" in name:
        return name.split(":")[0]
    if len(name) > 36:
        head_ = name.split(" with ")[0]
        if head_ != name and len(head_) >= 16:
            return head_
    return name


def lvl_class(level, capstone=False):
    return "lv-cap" if capstone else "lv" + level[1:]


# ---------------------------------------------------------------- brief page
def proof_labels(items):
    out = []
    for it in items[:3]:
        t = re.split(r"[,:;]| across | with | and | of | that | for | in ", strip_md(it), maxsplit=1)[0]
        words = [w for w in t.split() if w.lower() not in ("the", "a", "an", "your", "most")][:3]
        out.append(" ".join(words).capitalize() if words else it[:20])
    return out


def tile_lists(html_):
    """Ordered lists of short items become a two-column tile grid (bucket lists in a spec)."""
    def fix(mm):
        items = re.findall(r"<li>(.*?)</li>", mm.group(0), flags=re.S)
        if len(items) >= 4 and all(len(re.sub(r"<[^>]+>", "", i)) <= 60 for i in items):
            return '<ol class="tiles">%s</ol>' % "".join("<li><b>%d</b><span>%s</span></li>" % (k + 1, i.strip()) for k, i in enumerate(items))
        return mm.group(0)
    return re.sub(r"<ol>.*?</ol>", fix, html_, flags=re.S)


def build_brief(page, briefs, chapters, template=False):
    m = page.meta
    root = root_of(page.out)
    hrs = hours_label(m["hours"])
    toc = []
    sections_html = ""
    n = 0
    for h, body in m["secs"]:
        key = h.lower()
        sid = slug(h)
        if key == "summary":
            continue
        toc.append((sid, h))
        if key == "what you'll learn":
            items = "".join("<li>%s<span>%s</span></li>" % (CHECK_SVG, inline(x, page)) for x in m["learn"])
            sections_html += '<section class="b-learn" id="%s"><h2>%s</h2><ul>%s</ul></section>' % (sid, esc(h), items)
            continue
        if key == "proof to publish":
            labels = proof_labels(m["proof"])
            items = "".join("<li>%s<span>%s</span></li>" % (CHECK_SVG, inline(x, page)) for x in m["proof"])
            tiles = "".join('<div class="t"><small>%s</small><i></i></div>' % esc(l) for l in labels)
            hm = re.match(r"\d+", m["hours"] or "")
            part = ("Part of the %s hours" % hm.group(0)) if hm else ""
            tpl = "%sprojects/template.html" % root
            sections_html += f"""<section class="b-proof" id="{sid}"><div class="top"><span class="chip chip-solid">Proof to publish</span><span class="part">{esc(part)}</span></div>
<h2>Publish a proof card, not just a repo</h2>
<div class="cols"><ul>{items}</ul>
<div class="pcard"><div class="r">{LOGO_SVG.format(s=32)}<span class="tag">Proof card</span></div><b>{esc(m['name'])}</b>
<div class="tiles">{tiles}</div><p>{esc(m['level'])} &middot; {esc(m['lane'])}</p></div></div>
<div class="foot"><span>Fill the card with your own numbers, then link it from your portfolio</span><a class="btn btn-dark" href="{tpl}">Open template</a></div></section>"""
            continue
        n += 1
        head_ = '<div class="num">%02d</div><h2>%s</h2>' % (n, esc(h))
        if key == "milestones":
            ms = parse_milestones(body)
            rows = ""
            for i, (nm, hr, desc) in enumerate(ms):
                last = i == len(ms) - 1
                pill = '<span class="hr">%s HRS</span>' % esc(hr) if hr else ""
                rows += ('<li><div class="rail"><span class="dot%s">%d</span>%s</div><div class="txt"><div class="r"><b>%s</b>%s</div><p>%s</p></div></li>'
                         % (" last" if last else "", i + 1, "" if last else "<i></i>", esc(nm), pill, inline(desc[:1].upper() + desc[1:], page) if desc else ""))
            sections_html += '<section class="b-sec" id="%s">%s<ol class="miles">%s</ol></section>' % (sid, head_, rows)
        elif key == "acceptance criteria":
            intro = "" if re.match(r"\s*[-*]\s+\[", body) else re.split(r"\n\s*[-*]\s+\[", body, maxsplit=1)[0].strip()
            rows = ""
            for i, c in enumerate(list_items(body, task=True)):
                rows += ('<li><label><input type="checkbox" data-crit="%d"><span class="box"></span><span class="t">%s</span></label></li>'
                         % (i, inline(c, page)))
            sections_html += ('<section class="b-sec" id="%s">%s%s<ul class="crit" data-brief="%s">%s</ul></section>'
                              % (sid, head_, ("<p>%s</p>" % inline(intro, page)) if intro else "", esc(m["num"]), rows))
        elif key == "stretch goals":
            rows = "".join('<li><span class="ring"></span><span>%s</span></li>' % inline(x, page) for x in list_items(body))
            sections_html += '<section class="b-sec" id="%s">%s<ul class="stretch-list">%s</ul></section>' % (sid, head_, rows)
        elif key == "rubric":
            intro = "" if body.lstrip().startswith("|") else re.split(r"\n\s*\|", body, maxsplit=1)[0].strip()
            tbl = [l for l in body.split("\n") if l.strip().startswith("|")]
            cells = [[c.strip() for c in l.strip().strip("|").split("|")] for l in tbl if not re.match(r"^\|[\s:|-]+\|$", l.strip())]
            thead = "".join("<th%s>%s</th>" % (' class="solid"' if c.lower() == "solid" else "", esc(c)) for c in cells[0]) if cells else ""
            trs = ""
            for r in cells[1:]:
                tds = ""
                for j, c in enumerate(r):
                    cls = ' class="solid"' if j < len(cells[0]) and cells[0][j].lower() == "solid" else ""
                    tds += ('<th scope="row">%s</th>' % inline(c, page)) if j == 0 else '<td%s data-l="%s">%s</td>' % (cls, esc(cells[0][j]) if j < len(cells[0]) else "", inline(c, page))
                trs += "<tr>%s</tr>" % tds
            sections_html += ('<section class="b-sec" id="%s">%s%s<div class="rubric"><table><thead><tr>%s</tr></thead><tbody>%s</tbody></table></div></section>'
                              % (sid, head_, ("<p>%s</p>" % inline(intro, page)) if intro else "", thead, trs))
        else:
            body_html = decorate(rewrite_links(make_md().convert(clean_emoji(body)), page, CTX["src2out"]), page)
            sections_html += '<section class="b-sec" id="%s">%s<div class="prose">%s</div></section>' % (sid, head_, tile_lists(body_html))
    # sidebar: briefs in the same lane, ordered by level then number
    primary = m["tags"][0] if m["tags"] else None
    if template or primary is None:
        eyebrow, side_items = "Project briefs", ""
    else:
        eyebrow = LANE_LABEL[primary] + " briefs"
        peers = sorted([b for b in briefs if primary in b.meta["tags"]], key=lambda b: (b.meta["level"], b.meta["num"]))
        side_items = "".join('<a class="side-item"%s href="%s%s"><span class="n">%s</span><span>%s</span></a>'
                             % (' aria-current="page"' if b.out == page.out else "", root, b.out, b.meta["num"], esc(b.meta["short"]))
                             for b in peers)
    side = ('<aside class="sidebar brief-side" aria-label="Briefs in this lane"><div class="eyebrow">%s</div><div class="side-list">%s</div>'
            '<div class="all"><a href="%sprojects/index.html">&larr; All %d briefs</a></div></aside>' % (esc(eyebrow), side_items, root, len(briefs)))
    prev = nxt = None
    if not template:
        i = briefs.index(page)
        if i > 0:
            p = briefs[i - 1]
            prev = ("Previous, brief %s" % p.meta["num"], p.out, p.meta["name"])
        if i + 1 < len(briefs):
            q = briefs[i + 1]
            nxt = ("Next, brief %s" % q.meta["num"], q.out, q.meta["name"])
    pg = pager(page, prev, nxt, prev_arrow=True) if (prev or nxt) else ""
    toc_items = "".join('<li><a href="#%s">%s</a></li>' % (i, esc(t)) for i, t in toc)
    ncrit = len(m["crit"])
    progress = ""
    if ncrit:
        progress = (f'<div class="b-progress"><div class="r"><b>Your progress</b><span data-crit-count>0 of {ncrit}</span></div>'
                    f'<div class="bar"><i data-crit-bar></i></div><p>Criteria checked in this browser</p>'
                    f'<button class="btn btn-dark" type="button" data-crit-all>Mark complete</button></div>')
    tocs = ('<aside class="toc" aria-label="On this page"><div class="grp"><div class="eyebrow">On this page</div><ul>%s</ul></div>%s'
            '<a class="edit" href="%s/edit/main/%s">Edit this brief on GitHub</a></aside>' % (toc_items, progress, GH, page.src))
    chip = "Template" if template else "Brief %s &middot; %s" % (m["num"], esc(m["level"]))
    facts = ('<span class="chip chip-light">%s</span><span class="chip chip-light">%s</span>' % (esc(m["lane"]), esc(hrs))) if m["lane"] else ""
    prereq = ('<p class="prereq"><b>Prerequisites:</b> %s</p>' % inline(m["prereq"], page)) if m["prereq"] and not template else ""
    out = head(page.out, m["h1"], (m["summary"] or DESC)[:200]) + header(page.out, "projects", chapters)
    out += '<main id="main" class="doc brief">' + side + f"""<article class="main">
<header class="doc-head"><div class="txt"><div class="meta"><span class="chip chip-solid">{chip}</span>{facts}</div>
<h1>{esc(m['h1'])}</h1><p class="lede">{inline(m['summary_md'], page)}</p>{prereq}</div>
<div class="art" role="img" aria-label="The Foreman" style="background-image:url({root}assets/foreman/02-agents.png)"></div></header>
{sections_html}{pg}
</article>""" + tocs + "</main>" + footer(page.out)
    write(page.out, out)


# ---------------------------------------------------------------- projects index
def ladder_rows():
    txt = read(ROOT / "guide" / "03-project-ladder.md")
    rows = []
    for m in re.finditer(r"^\|\s*(L\d)\s*\|\s*([^|]+?)\s*\|\s*([^|]+?)\s*\|\s*([^|]+?)\s*\|\s*$", txt, re.M):
        d = re.sub(r"^You can\s+", "", m.group(3).strip())
        rows.append((m.group(1), m.group(2), d[:1].upper() + d[1:].rstrip(".") + ".", m.group(4)))
    return rows


def build_projects_index(page, briefs, chapters):
    root = root_of(page.out)
    levels = sorted({b.meta["level"] for b in briefs})
    lane_keys = [(k, nm) for k, nm, _ in LANES if any(k in b.meta["tags"] for b in briefs)]
    lvl_chips = '<button type="button" data-value="all" aria-pressed="true">All levels</button>' + "".join(
        '<button type="button" data-value="%s" aria-pressed="false">%s &middot; %d</button>'
        % (l, l, sum(1 for b in briefs if b.meta["level"] == l)) for l in levels)
    lane_chips = '<button type="button" data-value="all" aria-pressed="true">All lanes</button>' + "".join(
        '<button type="button" data-value="%s" aria-pressed="false">%s</button>' % (k, esc(nm)) for k, nm in lane_keys)
    cards = ""
    for b in briefs:
        m = b.meta
        pill = "L5 CAPSTONE" if m["capstone"] else m["level"]
        cards += (f'<a class="brief-card{" cap" if m["capstone"] else ""}" href="{root}{b.out}" data-level="{esc(m["level"])}" data-lanes="{" ".join(m["tags"])}">'
                  f'<div class="top"><span class="no">{m["num"]}</span><span class="pill {lvl_class(m["level"], m["capstone"])}">{esc(pill)}</span></div>'
                  f'<h2>{esc(card_title(m["name"]))}</h2><p>{esc(first_sentence(m["summary"]))}</p>'
                  f'<div class="foot"><span class="lane">{esc(m["card_lane"] or m["lane"])}</span><span class="hrs">{esc(hours_label(m["hours"]))}</span></div></a>')
    rungs = "".join(f'<div class="rung"><span class="l">{esc(l)}</span><b>{esc(nm)}</b><p>{esc(d)}</p><span class="h">{esc(h)}</span></div>'
                    for l, nm, d, h in ladder_rows())
    intro = ("Every brief has a spec, milestones, acceptance criteria and a rubric. Start one rung above your highest shipped level, "
             "and finish it with a proof card you can link anywhere.")
    out = head(page.out, "Project briefs", intro) + header(page.out, "projects", chapters)
    out += f"""<main id="main" class="projects">
<section class="p-hero"><div class="txt"><div class="meta"><span class="chip">The project ladder</span><span class="t">{len(briefs)} briefs &middot; {levels[0]} to {levels[-1]}</span></div>
<h1>Pick a brief.<br>Ship the proof.</h1><p>{esc(intro)}</p></div>
<div class="art" role="img" aria-label="The Foreman climbing a tower of blocks" style="background-image:url({root}assets/foreman/03-ladder.png)"></div></section>
<section class="filters" aria-label="Filter briefs">
<div class="filter-row"><span class="k">Level</span><div class="chips lvl-chips" data-filter="level">{lvl_chips}</div></div>
<div class="filter-row"><span class="k">Lane</span><div class="chips lane-chips" data-filter="lane">{lane_chips}</div></div></section>
<section class="brief-list" id="brief-list">{cards}</section>
<p class="empty" id="brief-empty" hidden>No briefs match that combination yet.</p>
<section class="levels"><div class="lh"><div><span class="eyebrow">How levels work</span><h2>One rung at a time. Never two.</h2></div>
<p>Pick one rung above your last shipped project, and multiply the hour estimate by 1.5 before you commit.</p></div><div class="rungs">{rungs}</div></section>
<section class="missing"><div class="l"><div class="art" role="img" aria-label="The Foreman reading" style="background-image:url({root}assets/foreman/08-library.png)"></div>
<div><h2>Missing a brief you wish existed?</h2><p>Briefs are original, concrete and finishable in the stated hours. Start from the template and open a pull request.</p></div></div>
<div class="r"><a class="lnk" href="{root}projects/template.html">Read the template</a><a class="btn btn-dark btn-lg" href="{GH}/blob/main/CONTRIBUTING.md">Write a brief {ARROW}</a></div></section></main>""" + footer(page.out)
    write(page.out, out)


# ---------------------------------------------------------------- library data
SHORT = {"Artificial Intelligence & Machine Learning": "AI & Machine Learning", "Computer Science Fundamentals": "CS Fundamentals",
         "Data Science, Analytics & Big Data": "Data Science & Big Data", "DevOps, Cloud & Site Reliability": "DevOps, Cloud & SRE",
         "IoT, Embedded Systems & Robotics": "IoT & Robotics"}
DIFF = {"\U0001F7E2": ("1", "Beginner"), "\U0001F7E1": ("2", "Intermediate"), "\U0001F534": ("3", "Advanced")}
NUM_WORDS = {10: "Ten", 12: "Twelve", 15: "Fifteen", 16: "Sixteen", 18: "Eighteen", 19: "Nineteen", 20: "Twenty", 21: "Twenty-one",
             22: "Twenty-two", 24: "Twenty-four", 25: "Twenty-five"}


def split_row(line):
    return [c.strip() for c in line.strip().strip("|").split("|")]


def split_tags(s):
    out, depth, cur = [], 0, ""
    for ch in strip_md(s):
        depth += ch == "("
        depth -= ch == ")"
        if ch == "," and depth <= 0:
            out.append(cur.strip())
            cur = ""
        else:
            cur += ch
    if cur.strip():
        out.append(cur.strip())
    return out


def parse_library(page):
    """Parse a library markdown file into groups of table rows (plus lede, ethics notice and counts)."""
    groups, cur = [], None
    lede = ethics = ""
    for line in page.body_md.split("\n"):
        s = line.strip()
        mh = re.match(r"###\s+(.+)$", s)
        ms = re.match(r"<summary>(.*)</summary>", s)
        if mh or ms:
            title = strip_md(re.sub(r"<[^>]+>", "", (mh or ms).group(1)))
            cur = dict(title=EMOJI_RE.sub("", title).strip(), header=None, rows=[], note="")
            groups.append(cur)
            continue
        if s.startswith("|"):
            if cur is None:
                cur = dict(title="", header=None, rows=[], note="")
                groups.append(cur)
            if re.match(r"^[\s:|-]+$", s):
                continue
            cells = split_row(s)
            if cur["header"] is None:
                cur["header"] = cells
            else:
                cur["rows"].append(cells)
            continue
        mk = re.match(r"\*\*Key Technologies:\*\*\s*(.+)$", s)
        if mk and cur is not None:
            cur["note"] = mk.group(1)
            continue
        if s.startswith(">"):
            t = s.lstrip("> ").strip()
            if "Ethics Notice" in t:
                ethics = strip_md(EMOJI_RE.sub("", re.sub(r"^\*\*.*?Ethics Notice:\*\*\s*", "", t))).strip()
            elif not t.startswith("Legend") and not lede:
                lede = strip_md(t)
            continue
        if s and not s.startswith(("#", "<")) and cur is None and not lede:
            lede = strip_md(s)
    groups = [g for g in groups if g["header"]]
    count = 0
    for g in groups:
        di = next((i for i, h in enumerate(g["header"]) if h.lower() == "difficulty"), None)
        g["count"] = sum(1 for r in g["rows"] if di is not None and len(r) > di and any(e in r[di] for e in DIFF))
        count += g["count"]
    return dict(groups=groups, count=count, lede=lede, ethics=ethics)


def parse_audit():
    t = read(ROOT / "library" / "LINK-AUDIT.md")
    a = {}
    for m in re.finditer(r"^\|\s*([^|]+?)\s*\|\s*(\d+)\s*\|\s*$", t, re.M):
        a[m.group(1).lower()] = int(m.group(2))

    def get(prefix):
        return next((v for k, v in a.items() if k.startswith(prefix)), 0)
    d = re.search(r"on (\d{4}-\d{2}-\d{2})", t)
    return dict(ok=get("ok"), redirected=get("redirected"), blocked=get("blocked"), broken=get("broken"),
                unique=get("unique"), entries=get("project entries"), date=d.group(1) if d else "")


def lib_cell(page, header, cell):
    h = header.lower()
    if h == "difficulty":
        for e, (n, name) in DIFF.items():
            if e in cell:
                return '<span class="pill dl-%s">%s</span>' % (n, name)
        return esc(cell)
    if h in ("stack", "language"):
        return '<span class="tags">%s</span>' % "".join('<span class="tag">%s</span>' % esc(t) for t in split_tags(cell))
    h_ = inline(cell, page)
    return re.sub(r'<a href="(https?://[^"]*)"', r'<a href="\1" target="_blank" rel="noopener"', h_)


def lib_table(page, g):
    hd = g["header"]
    kinds = []
    for h in hd:
        k = h.lower()
        kinds.append("diff" if k == "difficulty" else "order" if k == "order" else "proj" if k in ("project", "tutorial") else
                     "learn" if k.startswith("what you") else "tag" if k in ("stack", "language") else "text")
    auto = "tag" if "stack" in [h.lower() for h in hd] else "learn" if "learn" in kinds else "proj"
    widths = []
    for k in kinds:
        if k == "diff":
            widths.append("136px")
        elif k == "order":
            widths.append("84px")
        elif k == "text" or (k == "tag" and auto != "tag"):
            widths.append("210px")
        elif k == "proj" and auto != "proj":
            widths.append("360px")
        elif k == "learn" and auto != "learn":
            widths.append("270px")
        else:
            widths.append("")
    col = "".join('<col style="width:%s">' % w if w else "<col>" for w in widths)
    th = "".join("<th>%s</th>" % esc(h) for h in hd)
    body = ""
    for r in g["rows"]:
        r = (r + [""] * len(hd))[:len(hd)]
        body += "<tr>%s</tr>" % "".join('<td class="c-%s" data-label="%s">%s</td>' % (k, esc(h), lib_cell(page, h, c)) for h, k, c in zip(hd, kinds, r))
    return '<div class="lib-wrap"><table class="lib-table"><colgroup>%s</colgroup><thead><tr>%s</tr></thead><tbody>%s</tbody></table></div>' % (col, th, body)


def lib_sidebar(page, domains):
    root = root_of(page.out)
    items = ""
    for d in domains:
        cur = ' aria-current="page"' if d["out"] == page.out else ""
        items += ('<a class="side-item"%s href="%s%s"><span class="nm">%s</span><span class="n">%d</span></a>'
                  % (cur, root, d["out"], esc(SHORT.get(d["title"], d["title"])), d["count"]))
    au = CTX["audit"]
    return ('<aside class="sidebar lib-side" aria-label="Library domains"><div class="eyebrow">Library domains</div><div class="side-list">%s</div>'
            '<div class="more"><a href="%slibrary/index.html">Library overview %s</a><a href="%slibrary/learning-paths.html">Learning paths %s</a></div>'
            '<div class="lh"><b>Link health</b><p>%d broken of %d URLs. See <a href="%s/blob/main/library/LINK-AUDIT.md">LINK-AUDIT.md</a>.</p></div></aside>'
            % (items, root, ARROW, root, ARROW, au["broken"], au["unique"], GH))


def build_library_page(page, chapters, domains):
    root = root_of(page.out)
    lp = CTX["lib"][page.src]
    is_lp = page.src.endswith("learning-paths.md")
    ngroups = len(lp["groups"])
    if is_lp:
        label, meta = "Learning paths", "%d paths" % ngroups
        lede = strip_md(re.sub(r"<[^>]+>.*", "", page.body_md.strip().split("\n\n")[0]))
    else:
        label = "Library domain"
        meta = "%d projects in %d group%s" % (lp["count"], ngroups, "" if ngroups == 1 else "s")
        lede = lp["lede"] or "%d tutorials, rated from Beginner to Advanced. Pick a group, then climb the difficulty." % lp["count"]
    ethics = ('<div class="ethics"><span class="pill-dark">Ethics</span><p>%s</p></div>' % esc(lp["ethics"])) if lp["ethics"] else ""
    secs = ""
    for i, g in enumerate(lp["groups"]):
        if is_lp:
            eb = "%02d &middot; %d STEPS" % (i + 1, len(g["rows"]))
        else:
            eb = "%02d &middot; %d PROJECT%s" % (i + 1, g["count"], "" if g["count"] == 1 else "S")
        head_ = ('<div class="eyebrow">%s</div><h2>%s</h2>' % (eb, esc(g["title"]))) if g["title"] else ""
        note = ('<p class="tech"><b>Key technologies:</b> %s</p>' % esc(strip_md(g["note"]))) if g["note"] else ""
        gid = ' id="%s"' % slug(g["title"]) if g["title"] else ""
        secs += '<section class="lib-group%s"%s>%s%s%s</section>' % ("" if g["title"] else " bare", gid, head_, lib_table(page, g), note)
    pg = ""
    if not is_lp:
        idx = next((k for k, d in enumerate(domains) if d["out"] == page.out), None)
        if idx is not None:
            p = domains[idx - 1] if idx > 0 else None
            q = domains[idx + 1] if idx + 1 < len(domains) else None
            pg = '<nav class="pager" aria-label="Previous and next domain">'
            if p:
                pg += '<a class="prev" href="%s%s"><small>Previous domain</small><b>%s</b></a>' % (root, p["out"], esc(SHORT.get(p["title"], p["title"])))
            if q:
                pg += '<a class="next" href="%s%s"><small>Next domain</small><b>%s %s</b></a>' % (root, q["out"], esc(SHORT.get(q["title"], q["title"])), ARROW)
            pg += "</nav>"
    out = head(page.out, page.title, lede[:200] or DESC) + header(page.out, "library", chapters)
    out += '<main id="main" class="doc lib-doc">' + lib_sidebar(page, domains) + f"""<article class="main">
<header class="doc-head"><div class="txt"><div class="meta"><span class="chip">{label}</span><span class="t">{esc(meta)}</span></div>
<h1>{esc(page.title)}</h1><p class="lede">{esc(lede)}</p></div>
<div class="art" role="img" aria-label="The Foreman reading" style="background-image:url({root}assets/foreman/08-library.png)"></div></header>
{ethics}{secs}{pg}
</article></main>""" + footer(page.out)
    write(page.out, out)


def build_library_index(page, chapters, domains):
    root = root_of(page.out)
    au = CTX["audit"]
    total = sum(d["count"] for d in domains)
    top = max(d["count"] for d in domains) or 1
    cards = "".join(
        f'<a class="dcard" href="{root}{d["out"]}"><div><b class="n">{d["count"]}</b><span class="t">{esc(d["title"])}</span></div>'
        f'<div class="bar"><i style="width:{max(round(d["count"] / top * 100), 3)}%"></i></div></a>' for d in domains)
    nd = len(domains)
    nw = NUM_WORDS.get(nd, str(nd))
    lpg = CTX["lib"]["library/learning-paths.md"]["groups"]
    feat = next((g for g in lpg if "cyber" in g["title"].lower()), lpg[0])
    others = [g for g in lpg if g is not feat]
    di = feat["header"].index("Difficulty")
    pi = feat["header"].index("Project")
    steps = ""
    for i, r in enumerate(feat["rows"]):
        n, name = next(((a, b) for e, (a, b) in DIFF.items() if e in r[di]), ("1", r[di]))
        steps += f'<li><span class="o">{i + 1:02d}</span><span class="p">{esc(strip_md(r[pi]))}</span><span class="d"><span class="fp fp-{n}">{name}</span></span></li>'
    lp_url = root + "library/learning-paths.html"
    rows = "".join(f'<a class="lrow" href="{lp_url}#{slug(g["title"])}"><div><b>{esc(g["title"])}</b><p>{esc(", ".join(split_tags(g["note"])[:6]))}</p></div><span>{len(g["rows"])} steps</span></a>' for g in others)
    tot = max(au["unique"], 1)
    segs = [("ok", au["ok"], "OK"), ("red", au["redirected"], "Redirected"), ("blk", au["blocked"], "Blocked, unverified")]
    bar = "".join(f'<i class="s-{k}" style="width:{v / tot * 100:.2f}%" title="{v} {lbl}"></i>' for k, v, lbl in segs if v)
    chk = CHECK_SVG.replace('width="22" height="22"', 'width="20" height="20"')
    out = head(page.out, "The Library", "%d curated project tutorials across %d domains, with difficulty ratings and learning paths." % (total, nd)) + header(page.out, "library", chapters)
    out += f"""<main id="main" class="library">
<section class="l-hero"><div class="txt"><span class="chip">Chapter 08 &middot; The Library</span>
<h1>{total} projects.<br>Pick one. Build it.</h1>
<p>A curated set of project-based tutorials, sorted by domain. Every entry has a difficulty rating, what you will learn, and the stack you will use. Have a target role? Start with a learning path.</p>
<div class="cta-row"><a class="btn btn-primary btn-md" href="{lp_url}">Follow a learning path {ARROW}</a><a class="lnk" href="#domains">Browse {nd} domains</a></div></div>
<div class="art" role="img" aria-label="The Foreman reading on a stack of books" style="background-image:url({root}assets/foreman/08-library.png)"></div></section>
<section class="l-domains" id="domains"><div class="hd"><h2>{nw} domains, one library.</h2><p>Counts are table rows with a tutorial link. Bars compare each domain to the largest.</p></div>
<div class="dgrid">{cards}</div></section>
<section class="l-paths" id="paths"><div class="hd"><div><span class="eyebrow">Learning paths</span><h2>Know the role? Follow the order.</h2></div>
<p>Each path takes you from a first win to a portfolio piece, in eight steps or fewer.</p></div>
<div class="pcols"><div class="feat"><div class="r"><h3>{esc(feat['title'])}</h3><span>{len(feat['rows'])} steps</span></div><ol>{steps}</ol>
<p>Key technologies: {esc(strip_md(feat['note']))}</p></div><div class="lrows">{rows}</div></div></section>
<section class="l-health"><div class="txt"><span class="eyebrow">Link health</span><h2>We count the broken ones too.</h2>
<p>Every link in the library is checked by script. Nothing is hidden or quietly removed, and the full list of dead links is public so you can help fix them.</p></div>
<div class="hcard"><div class="r"><span class="hp">{chk}<b>Link health: {au['broken']} broken</b></span><span class="dt">Audited {esc(au['date'])}</span></div>
<div class="stats"><div><b>{au['ok']}</b><span>OK</span></div><div><b class="ind">{au['redirected']}</b><span>Redirected</span></div><div><b>{au['broken']}</b><span>Broken</span></div><div><b>{au['unique']}</b><span>Unique URLs</span></div></div>
<div class="hbar" role="img" aria-label="{au['ok']} OK, {au['redirected']} redirected, {au['blocked']} blocked and unverified, {au['broken']} broken">{bar}</div>
<div class="ft"><span>403 and 406 are often bot blocking. Check them in a browser first.</span><a class="btn btn-dark" href="{GH}/blob/main/library/LINK-AUDIT.md">Read LINK-AUDIT.md {ARROW}</a></div></div></section>
<section class="cta"><div class="cta-l"><div class="cta-art" role="img" aria-label="The Foreman reading on a stack of books"></div><div><h2>The market moves. The proof stays.</h2><p>MIT licensed. Built in public, and pull requests are welcome.</p></div></div>
<a class="btn btn-xl" href="{root}{chapters[0].out}">Start chapter 00 {ARROW}</a></section></main>""" + footer(page.out)
    write(page.out, out)


# ---------------------------------------------------------------- 404
def build_404(chapters):
    b = SITE_BASE
    out = head("404.html", "Page not found", "That page went missing.", root=b, noindex=True) + header("404.html", "", chapters, root=b)
    out += f"""<main id="main" class="nf"><div class="txt"><span class="chip">Error 404</span>
<h1>Page not<br><span>found.</span></h1>
<p>Foreman checked every drawer and this page is not in any of them. It may have moved, or the link may be old. Nothing is broken on your side.</p>
<div class="cta-row"><a class="btn btn-primary btn-md" href="{b}index.html">Back to home {ARROW}</a><a class="btn btn-outline btn-md" href="{b}{chapters[0].out}">Start chapter 00</a></div>
<small>Found a dead link? <a href="{GH}/issues">Tell us on GitHub</a> and we will fix it.</small></div>
<div class="art" role="img" aria-label="The Foreman looking stuck" style="background-image:url({b}assets/foreman/stuck.png)"></div></main>""" + footer("404.html", root=b)
    write("404.html", out)


def build_home(chapters, briefs, ctx):
    root = ""
    stops = ""
    for c in chapters:
        num, name = chapter_num_name(c)
        i = int(num)
        pose = POSES[i] if i < len(POSES) else "foreman"
        stops += (f'<a class="stop" data-chap="{num}" href="{c.out}"><div class="stop-art" role="img" aria-label="{esc(name)} pose" '
                  f'style="background-image:url(assets/foreman/{pose}.png)"></div><span class="num">{num}</span>'
                  f'<span class="t">{esc(name)}</span><span class="d">{esc(TAGLINES.get(i, ""))}</span></a>')
    n_briefs = len(briefs)
    stops += ('<a class="stop stop-wide" data-chap="08" href="library/index.html"><div class="stop-art" role="img" aria-label="Library pose" '
              'style="background-image:url(assets/foreman/08-library.png)"></div><div class="stop-txt"><span class="num">08</span>'
              '<span class="t">The Library</span><span class="d">Hundreds of curated project tutorials by domain, with difficulty ratings and learning paths</span></div></a>')
    demo = next((b for b in briefs if "support-agent" in b.src), briefs[0] if briefs else None)
    demo_html = ""
    if demo:
        m = demo.meta
        hrs = ("~%s HRS" % m["hours"]) if re.match(r"^\d+$", m["hours"]) else m["hours"].upper()
        crit = "".join("<li><span>%s</span></li>" % esc(c) for c in m["crit"][:3])
        if m["stretch"]:
            crit += '<li class="stretch"><span>Stretch: %s</span></li>' % esc(m["stretch"][0])
        proof = ("Proof: " + " &middot; ".join(esc(p.split(",")[0].lower() if i else p.split(",")[0]) for i, p in enumerate(m["proof"][:3]))) if m["proof"] else "Proof card included"
        demo_html = f"""<div class="brief-demo"><div class="row"><span class="chip">{esc(m['level'])} &middot; {esc(m['lane'].upper())} &middot; {esc(hrs)}</span>
<span class="count">Brief {m['num']} of {n_briefs:02d}</span></div><h3>{esc(m['name'])}</h3><ul>{crit}</ul>
<div class="foot"><span>{proof}</span><a class="btn btn-sm" href="{demo.out}">Open brief</a></div></div>"""
    desc = DESC
    out = head("index.html", SITE_NAME, desc, canonical="") + header("index.html", "home", chapters)
    out += f"""<main id="main">
<section class="hero"><div class="hero-copy"><span class="pill">FREE &middot; OPEN SOURCE &middot; UPDATED EVERY QUARTER</span>
<h1>Don't tell them.<span>Show the work.</span></h1>
<p class="lede">{esc(DESC.split('. ', 1)[0])}. Read where hiring actually is, build {n_briefs} real projects, and turn each one into proof that gets you hired.</p>
<div class="hero-cta"><a class="btn btn-primary" href="{chapters[0].out}">Start with the market &rarr;</a><a class="btn btn-ghost" href="projects/index.html">Browse the projects</a></div></div>
<div class="hero-art" role="img" aria-label="The Foreman giving a thumbs up"></div></section>
<section class="section"><div class="section-head"><h2>The route, in eight stops.</h2><p>Roughly 6 months part-time &middot; 30-day emergency track for the recently laid off</p></div>
<div class="route">{stops}</div><a class="link-arrow" href="guide/index.html">See all 8 chapters &rarr;</a></section>
<section class="band"><div class="band-copy"><span class="eyebrow">NOT JUST LINKS</span><h2>Every project is a real brief.</h2>
<p>Each brief comes with a spec, tests that tell you when you're done, and a rubric a hiring manager would actually use. The finished project ends with a proof card you can link anywhere.</p></div>{demo_html}</section>
<section class="cta"><div class="cta-l"><div class="cta-art" role="img" aria-label="The Foreman reading on a stack of books"></div><div><h2>The market moves. The proof stays.</h2><p>MIT licensed. Built in public, and pull requests are welcome.</p></div></div>
<a class="btn btn-xl" href="{chapters[0].out}">Start chapter 00 &rarr;</a></section></main>""" + footer("index.html")
    write("index.html", out)


def write(out_path, content):
    p = OUT / out_path
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(content, encoding="utf-8")


# ---------------------------------------------------------------- main
def main():
    OUT.mkdir(parents=True, exist_ok=True)
    for child in OUT.iterdir():  # clear contents (not the dir itself, which a running server may hold open)
        shutil.rmtree(child) if child.is_dir() else child.unlink()
    pages = gather()
    src2out = {p.src: p.out for p in pages}
    ctx = CTX
    ctx["src2out"] = src2out
    ctx["audit"] = parse_audit()
    for p in pages:
        if p.kind != "projects-index":
            render(p, src2out)
    chapters = sorted([p for p in pages if p.kind == "chapter"], key=lambda p: p.out)
    briefs = sorted([p for p in pages if p.kind == "brief"], key=lambda p: p.out)
    libpages = [p for p in pages if p.kind in ("library", "library-index")]
    ctx["lib"] = {p.src: parse_library(p) for p in libpages if p.kind == "library"}
    readme = read(ROOT / "library" / "README.md")
    order = re.findall(r"\]\(([a-z0-9-]+\.md)\)", readme)
    domains = []
    for f in order:
        p = next((x for x in libpages if x.src == "library/" + f and x.kind == "library"), None)
        if p and not f.startswith(("learning-paths", "LINK")):
            domains.append(dict(title=p.title, out=p.out, count=ctx["lib"][p.src]["count"], src=p.src))
    ctx["readme"] = {}
    for mm in re.finditer(r"^\|\s*(\d\d)\s*\|\s*\[([^\]]+)\]\([^)]*\)\s*\|\s*L\d\s*\|\s*([^|]+?)\s*\|", read(ROOT / "projects" / "README.md"), re.M):
        ctx["readme"][mm.group(1)] = (mm.group(2), mm.group(3))
    for b in briefs:
        brief_info(b)
    tpl = next((p for p in pages if p.kind == "template"), None)
    if tpl:
        brief_info(tpl)
    for p in pages:
        if p.kind == "chapter":
            build_chapter(p, chapters, ctx)
        elif p.kind == "guide-index":
            build_guide_index(p, chapters)
        elif p.kind == "brief":
            build_brief(p, briefs, chapters)
        elif p.kind == "template":
            build_brief(p, briefs, chapters, template=True)
        elif p.kind == "library":
            if p.src.endswith("LINK-AUDIT.md"):
                continue
            build_library_page(p, chapters, domains)
        elif p.kind == "library-index":
            build_library_index(p, chapters, domains)
    pi = next(p for p in pages if p.kind == "projects-index")
    build_projects_index(pi, briefs, chapters)
    build_home(chapters, briefs, ctx)
    build_404(chapters)
    shutil.copytree(HERE / "static", OUT / "static")
    shutil.copytree(ROOT / "assets", OUT / "assets")
    (OUT / ".nojekyll").write_text("")
    total = sum(d["count"] for d in domains)
    print("built pages into %s; library entries %d (LINK-AUDIT says %d); briefs %d" % (OUT, total, ctx["audit"]["entries"], len(briefs)))


if __name__ == "__main__":
    sys.exit(main())
