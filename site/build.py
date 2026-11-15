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
FULL = os.environ.get("POW_FULL") == "1"  # undesigned page templates stay off until their Paper designs exist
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
def head(page_out, title, desc, extra="", canonical=None):
    root = root_of(page_out)
    full_title = title if title == SITE_NAME else "%s | %s" % (title, SITE_NAME)
    url = SITE_URL + (canonical if canonical is not None else page_out)
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(full_title)}</title>
<meta name="description" content="{esc(desc, quote=True)}">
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


def header(page_out, active, chapters):
    root = root_of(page_out)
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


def footer(page_out):
    root = root_of(page_out)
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


def sidebar_library(page, libs):
    root = root_of(page.out)
    items = '<a class="side-item"%s href="%slibrary/index.html"><span class="n"></span><span>Overview</span></a>' % (
        ' aria-current="page"' if page.kind == "library-index" else "", root)
    for p in libs:
        cur = ' aria-current="page"' if p.out == page.out else ""
        items += '<a class="side-item"%s href="%s%s"><span class="n"></span><span>%s</span></a>' % (cur, root, p.out, esc(p.title))
    return '<aside class="sidebar" aria-label="Library"><div class="eyebrow">Library</div><div class="side-list">%s</div>%s</aside>' % (
        items, chapter_progress_block())


def toc_html(page, extra_label="On this page"):
    if not page.toc:
        return '<aside class="toc"></aside>'
    items = "".join('<li><a href="#%s">%s</a></li>' % (esc(i), esc(strip_md(n))) for i, n in page.toc if True)
    edit = '<a class="edit" href="%s/edit/main/%s">Edit this page on GitHub</a>' % (GH, page.src)
    return '<aside class="toc" aria-label="On this page"><div class="eyebrow">%s</div><ul>%s</ul>%s</aside>' % (extra_label, items, edit)


def toc_h2_only(page):
    """Chapter TOC lists H2 only, matching the design."""
    page.toc = [(i, n) for i, n in page.toc if re.search(r'<h2[^>]*id="%s"' % re.escape(i), page.html)]


def pager(page, prev, nxt):
    root = root_of(page.out)
    p = n = ""
    if prev:
        p = '<a class="prev" href="%s%s"><small>%s</small><b>%s</b></a>' % (root, prev[1], esc(prev[0]), esc(prev[2]))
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
    out += f"""<article class="main">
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
    out += f"""<article class="main">
<header class="doc-head"><div class="txt"><div class="meta"><span class="chip">The guide</span><span class="t">{read_minutes(page.body_md)} min read</span></div>
<h1>{esc(strip_md(page.title.replace('Proof of Work: ', '').capitalize()) or 'The guide')}</h1></div>
<div class="art" role="img" aria-label="The Foreman" style="background-image:url({root}assets/foreman/{pose}.png)"></div></header>
<div class="prose">{page.html}</div>
{pager(page, None, ("Next, chapter 00", first.out, chapter_num_name(first)[1]))}
</article>""" + toc_html(page) + "</main>" + footer(page.out)
    write(page.out, out)


LANES = [("backend", "Backend", r"backend"), ("frontend", "Frontend", r"frontend"), ("data", "Data and ML", r"\bdata\b"),
         ("ai", "AI engineering", r"\bai\b"), ("devops", "DevOps and SRE", r"devops|sre"), ("embedded", "Embedded", r"embedded"),
         ("mobile", "Mobile", r"mobile"), ("security", "Security", r"security"), ("platform", "Platform", r"platform")]


def brief_info(page):
    md = make_md()
    meta = {}
    for m in re.finditer(r"^\|\s*([^|]+?)\s*\|\s*([^|]+?)\s*\|\s*$", page.body_md, re.M):
        meta[m.group(1).strip().lower()] = m.group(2).strip()
    level = re.match(r"L(\d)", meta.get("level", ""))
    level = "L" + level.group(1) if level else "L?"
    lane_full = strip_md(meta.get("lane", ""))
    primary = re.split(r"\(|,| and ", lane_full)[0].strip()
    tags = [k for k, _, rx in LANES if re.search(rx, lane_full.split("(")[0].lower())]
    hrs = meta.get("estimated hours", "")
    summ = re.search(r"##\s+Summary\s*\n+(.+?)(?:\n\s*\n|\Z)", page.body_md, re.S)
    summary = strip_md(summ.group(1).replace("\n", " ")) if summ else ""
    crit = []
    a = re.search(r"##\s+Acceptance criteria\s*\n(.*?)(?=\n##\s|\Z)", page.body_md, re.S)
    if a:
        crit = [strip_md(x) for x in re.findall(r"^- \[ \]\s*(.+)$", a.group(1), re.M)]
    stretch = []
    s = re.search(r"##\s+Stretch goals\s*\n(.*?)(?=\n##\s|\Z)", page.body_md, re.S)
    if s:
        stretch = [strip_md(x) for x in re.findall(r"^- (.+)$", s.group(1), re.M)]
    proof = []
    pr = re.search(r"##\s+Proof to publish\s*\n(.*?)(?=\n##\s|\Z)", page.body_md, re.S)
    if pr:
        proof = [strip_md(x) for x in re.findall(r"^- (.+)$", pr.group(1), re.M)]
    num = re.match(r"(\d\d)-", posixpath.basename(page.src)).group(1)
    page.meta = dict(level=level, lane=primary or lane_full, lane_full=lane_full, tags=tags, hours=hrs, summary=summary,
                     crit=crit, stretch=stretch, proof=proof, num=num,
                     name=re.sub(r"^\d+\.\s*", "", page.title))


def build_brief(page, briefs, chapters):
    m = page.meta
    i = briefs.index(page)
    prev = nxt = None
    if i > 0:
        prev = ("Previous brief", briefs[i - 1].out, briefs[i - 1].meta["name"])
    else:
        prev = ("All briefs", "projects/index.html", "Project briefs")
    if i + 1 < len(briefs):
        nxt = ("Next brief", briefs[i + 1].out, briefs[i + 1].meta["name"])
    else:
        nxt = ("Back to", "projects/index.html", "All briefs")
    hrs = ("~%s hrs" % m["hours"]) if re.match(r"^\d+$", m["hours"]) else m["hours"]
    # the meta table duplicates the chips; drop it from the body
    body = re.sub(r'<div class="table-wrap"><table>\s*<thead>\s*<tr>\s*<th>Field</th>.*?</table></div>', "", page.html, count=1, flags=re.S)
    toc_h2_only(page)
    out = head(page.out, m["name"], m["summary"][:200] or DESC) + header(page.out, "projects", chapters)
    out += '<main id="main" class="doc">'
    out += f"""<article class="main">
<header class="doc-head"><div class="txt"><div class="meta"><span class="chip">Brief {m['num']}</span></div>
<h1>{esc(m['name'])}</h1>
<div class="brief-facts"><span class="chip">{esc(m['level'])}</span><span class="chip">{esc(m['lane'])}</span><span class="chip">{esc(hrs)}</span></div></div></header>
<div class="prose">{body}</div>
{pager(page, prev, nxt)}
</article>""" + toc_html(page) + "</main>" + footer(page.out)
    write(page.out, out)


def build_projects_index(page, briefs, chapters, ctx):
    levels = sorted({b.meta["level"] for b in briefs})
    lane_keys = [(k, n) for k, n, _ in LANES if any(k in b.meta["tags"] for b in briefs)]
    lvl_chips = '<button type="button" data-value="all" aria-pressed="true">All</button>' + "".join(
        '<button type="button" data-value="%s" aria-pressed="false">%s</button>' % (l, l) for l in levels)
    lane_chips = '<button type="button" data-value="all" aria-pressed="true">All</button>' + "".join(
        '<button type="button" data-value="%s" aria-pressed="false">%s</button>' % (k, esc(n)) for k, n in lane_keys)
    root = root_of(page.out)
    cards = ""
    for b in briefs:
        m = b.meta
        hrs = ("~%s hrs" % m["hours"]) if re.match(r"^\d+$", m["hours"]) else m["hours"]
        cards += (f'<a class="brief-card" href="{root}{b.out}" data-level="{esc(m["level"])}" data-lanes="{" ".join(m["tags"])}">'
                  f'<div class="top"><span class="chip">{esc(m["level"])} &middot; Brief {m["num"]}</span><span class="hrs">{esc(hrs)}</span></div>'
                  f'<h2>{esc(m["name"])}</h2><p>{esc(m["summary"])}</p><span class="lane">{esc(m["lane"])}</span></a>')
    # rest of README: drop the brief table so the list above replaces it
    md = make_md()
    rest_md = re.sub(r"^\|[^\n]*\n(?:\|[^\n]*\n?)+", "", clean_emoji(page.body_md), count=1, flags=re.M)
    rest = rewrite_links(md.convert(rest_md), page, ctx["src2out"])
    rest = decorate(rest, page)
    intro = first_paragraph(page.body_md)
    out = head(page.out, "Project briefs", intro) + header(page.out, "projects", chapters)
    out += f"""<main id="main">
<section class="page-head"><div class="eyebrow">Projects</div><h1>Project briefs</h1><p>{esc(intro)}</p></section>
<section class="filters" aria-label="Filter briefs">
<div class="filter-row"><span class="k">Level</span><div class="chips" data-filter="level">{lvl_chips}</div></div>
<div class="filter-row"><span class="k">Lane</span><div class="chips" data-filter="lane">{lane_chips}</div></div></section>
<section class="brief-list" id="brief-list">{cards}</section>
<p class="empty" id="brief-empty" hidden>No briefs match that combination yet.</p>
<section class="below"><div class="prose">{rest}</div></section></main>""" + footer(page.out)
    write(page.out, out)


def build_simple(page, chapters, active, sidebar, label):
    toc_h2_only(page)
    root = root_of(page.out)
    art = ""
    if page.kind == "library-index":
        art = '<div class="art" role="img" aria-label="The Foreman reading" style="background-image:url(%sassets/foreman/08-library.png)"></div>' % root
    extra = mark_done("08", "Mark the library as explored") if page.kind == "library-index" else ""
    prev_next = ""
    out = head(page.out, page.title, first_paragraph(page.body_md) or DESC) + header(page.out, active, chapters)
    out += '<main id="main" class="doc">' + sidebar
    out += f"""<article class="main">
<header class="doc-head"><div class="txt"><div class="meta"><span class="chip">{esc(label)}</span><span class="t">{read_minutes(page.body_md)} min read</span></div>
<h1>{esc(page.title)}</h1></div>{art}</header>
<div class="prose">{page.html}</div>{extra}{prev_next}
</article>""" + toc_html(page) + "</main>" + footer(page.out)
    write(page.out, out)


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


def build_404(chapters):
    b = SITE_BASE
    out = f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Page not found | {SITE_NAME}</title><meta name="robots" content="noindex">
<link rel="icon" type="image/svg+xml" href="{b}assets/logo.svg">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Archivo:wght@400;500;600;800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{b}static/style.css"></head>
<body><header class="site-header"><a class="brand" href="{b}">{LOGO_SVG.format(s=32)}<span>{SITE_NAME}</span></a>
<nav class="nav" aria-label="Main"><a href="{b}guide/index.html">The Guide</a><a href="{b}projects/index.html">Projects</a><a href="{b}library/index.html">Library</a></nav><span></span></header>
<main class="notfound"><img src="{b}assets/foreman/stuck.png" alt="The Foreman looking stuck"><h1>That page went missing.</h1>
<p>The link may be old, or the page moved. Start from the top.</p><a class="btn btn-primary" href="{b}">Back to the home page</a></main></body></html>"""
    write("404.html", out)


def build_stub(page, chapters):
    """Placeholder for pages whose Paper design is not done yet (projects, briefs, library)."""
    root = root_of(page.out)
    active = page.out.split("/")[0]
    title = page.title or "Coming soon"
    out = head(page.out, title, DESC) + header(page.out, active, chapters)
    out += ('<main id="main" class="notfound"><h1>%s</h1><p>This page is being designed and will be built soon.</p>'
            '<a class="btn btn-primary" href="%sindex.html">Back to the home page</a><a href="%s/blob/main/%s">Read it on GitHub</a></main>'
            % (esc(title), root, GH, page.src) ) + footer(page.out)
    write(page.out, out)


def build_stub_404():
    b = SITE_BASE
    write("404.html", ('<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">'
        '<title>Page not found | %s</title><meta name="robots" content="noindex"><link rel="icon" type="image/svg+xml" href="%sassets/logo.svg">'
        '<link rel="stylesheet" href="%sstatic/style.css"></head><body><main class="notfound"><h1>Page not found</h1>'
        '<a class="btn btn-primary" href="%s">Back to the home page</a></main></body></html>') % (SITE_NAME, b, b, b))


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
    ctx = {"src2out": src2out}
    for p in pages:
        if p.kind != "projects-index":
            render(p, src2out)
    chapters = sorted([p for p in pages if p.kind == "chapter"], key=lambda p: p.out)
    briefs = sorted([p for p in pages if p.kind == "brief"], key=lambda p: p.out)
    libs = sorted([p for p in pages if p.kind == "library"], key=lambda p: (p.src != "library/learning-paths.md", p.title.lower()))
    for b in briefs:
        brief_info(b)
    for p in pages:
        if p.kind == "chapter":
            build_chapter(p, chapters, ctx)
        elif p.kind == "guide-index":
            build_guide_index(p, chapters)
        elif not FULL:
            build_stub(p, chapters)
        elif p.kind == "brief":
            build_brief(p, briefs, chapters)
        elif p.kind == "template":
            build_simple(p, chapters, "projects", "", "Template")
        elif p.kind in ("library", "library-index"):
            build_simple(p, chapters, "library", sidebar_library(p, libs), "Library" if p.kind == "library-index" else "Library domain")
    pi = next(p for p in pages if p.kind == "projects-index")
    if FULL:
        build_projects_index(pi, briefs, chapters, ctx)
    else:
        build_stub(pi, chapters)
    build_home(chapters, briefs, ctx)
    build_404(chapters) if FULL else build_stub_404()
    shutil.copytree(HERE / "static", OUT / "static")
    shutil.copytree(ROOT / "assets", OUT / "assets")
    (OUT / ".nojekyll").write_text("")
    print("built %d pages into %s" % (len(pages) + 2, OUT))


if __name__ == "__main__":
    sys.exit(main())
