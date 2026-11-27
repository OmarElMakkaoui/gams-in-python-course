#!/usr/bin/env python3
"""Build the static course site into docs/ (served by GitHub Pages).

Usage:  pip install markdown  &&  python build.py

Content lives in:
  meta.json            course title, about text, footer links
  chapters/*.md        chapter pages, using <exercise>, <codeblock>, <choice>, <slides> tags
  slides/*.md          slide decks (separated by ---, narration after "Notes:")
  exercises/*.py       exc_XX_YY.py (starting code), solution_XX_YY.py, test_XX_YY.py,
                       optional setup_XX_YY.py (hidden code run before the exercise)
  static/              copied as-is into docs/
"""
import html
import json
import re
import shutil
from pathlib import Path

import markdown

ROOT = Path(__file__).parent
OUT = ROOT / "docs"
META = json.loads((ROOT / "meta.json").read_text())

MD_EXT = ["fenced_code", "tables", "sane_lists"]


# ---------------------------------------------------------------- helpers
def protect_math(text, store):
    def keep(m):
        store.append(m.group(0))
        return "MATHPH%dX" % (len(store) - 1)
    text = re.sub(r"\$\$.+?\$\$", keep, text, flags=re.S)
    text = re.sub(r"(?<![\\$\w])\$[^$\n]+?\$", keep, text)
    return text


def md(text, inline=False):
    store = []
    text = protect_math(text, store)
    out = markdown.markdown(text, extensions=MD_EXT)
    for i, m in enumerate(store):
        out = out.replace("MATHPH%dX" % i, html.escape(m, quote=False))
    out = out.replace("<pre><code class=\"language-out\">", "<pre class=\"out\"><code>")
    if inline:
        out = re.sub(r"^<p>(.*)</p>$", r"\1", out.strip(), flags=re.S)
    return out


def front_matter(text):
    m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    if not m:
        return {}, text
    meta = {}
    key = None
    for line in m.group(1).splitlines():
        km = re.match(r"^(\w+):\s*(.*)$", line)
        if km:
            key, val = km.group(1), km.group(2).strip()
            meta[key] = val
        elif key:
            meta[key] = (meta[key] + " " + line.strip()).strip()
    for k, v in meta.items():
        if len(v) >= 2 and v[0] == v[-1] and v[0] in "'\"":
            meta[k] = v[1:-1]
        if v == "null":
            meta[k] = None
    return meta, text[m.end():]


def attrs(s):
    return dict(re.findall(r'(\w+)="([^"]*)"', s))


def read_ex(name):
    p = ROOT / "exercises" / name
    return p.read_text().rstrip() + "\n" if p.exists() else None


def raw_script(cls, code):
    if code is None:
        return ""
    code = code.replace("</script", "<\\/script")
    return '<script type="text/plain" class="%s">%s</script>' % (cls, code)


# ---------------------------------------------------------------- blocks
REF_BASE = "https://pygam.readthedocs.io/en/latest/reference/_autosummary/"
GAMTOOLS = "https://github.com/OmarElMakkaoui/gams-in-python-course/blob/main/static/assets/gamtools.py"
REFS = {
    "LinearGAM": REF_BASE + "pygam.pygam.LinearGAM.html",
    "LogisticGAM": REF_BASE + "pygam.pygam.LogisticGAM.html",
    "s": REF_BASE + "pygam.terms.s.html",
    "l": REF_BASE + "pygam.terms.l.html",
    "f": REF_BASE + "pygam.terms.f.html",
    "te": REF_BASE + "pygam.terms.te.html",
    "gridsearch": REF_BASE + "pygam.pygam.LinearGAM.html#pygam.pygam.LinearGAM.gridsearch",
    "summary": REF_BASE + "pygam.pygam.LinearGAM.html#pygam.pygam.LinearGAM.summary",
    "partial_dependence": REF_BASE + "pygam.pygam.LinearGAM.html#pygam.pygam.LinearGAM.partial_dependence",
    "generate_X_grid": REF_BASE + "pygam.pygam.LinearGAM.html#pygam.pygam.LinearGAM.generate_X_grid",
    "predict": REF_BASE + "pygam.pygam.LinearGAM.html#pygam.pygam.LinearGAM.predict",
    "predict_proba": REF_BASE + "pygam.pygam.LogisticGAM.html#pygam.pygam.LogisticGAM.predict_proba",
    "confidence_intervals": REF_BASE + "pygam.pygam.LinearGAM.html#pygam.pygam.LinearGAM.confidence_intervals",
    "statistics_": REF_BASE + "pygam.pygam.LinearGAM.html",
    "plot_gam": GAMTOOLS, "gam_check": GAMTOOLS, "concurvity": GAMTOOLS, "vis_gam": GAMTOOLS, "gam_sim": GAMTOOLS,
    "read_csv": "https://pandas.pydata.org/docs/reference/api/pandas.read_csv.html",
    "idxmin": "https://pandas.pydata.org/docs/reference/api/pandas.Series.idxmin.html",
    "astype": "https://pandas.pydata.org/docs/user_guide/categorical.html",
    "get_dummies": "https://pandas.pydata.org/docs/reference/api/pandas.get_dummies.html",
    "groupby": "https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.groupby.html",
    "scatter": "https://matplotlib.org/stable/api/_as_gen/matplotlib.pyplot.scatter.html",
    "plot": "https://matplotlib.org/stable/api/_as_gen/matplotlib.pyplot.plot.html",
    "fill_between": "https://matplotlib.org/stable/api/_as_gen/matplotlib.pyplot.fill_between.html",
    "expit": "https://docs.scipy.org/doc/scipy/reference/generated/scipy.special.expit.html",
    "allclose": "https://numpy.org/doc/stable/reference/generated/numpy.allclose.html",
    "column_stack": "https://numpy.org/doc/stable/reference/generated/numpy.column_stack.html",
    "full": "https://numpy.org/doc/stable/reference/generated/numpy.full.html",
    "coef_": REF_BASE + "pygam.pygam.LinearGAM.html",
}


def render_refs(names):
    links = []
    for n in names.split():
        if n not in REFS:
            raise SystemExit("unknown reference %r" % n)
        links.append('<a href="%s" target="_blank" rel="noopener"><code>%s</code></a>' % (REFS[n], n))
    return '<p class="refs">Reference: %s</p>' % " ".join(links)


def render_codeblock(a, inner):
    cid = a["id"]
    src = read_ex("exc_%s.py" % cid)
    sol = read_ex("solution_%s.py" % cid)
    if src is None or sol is None:
        raise SystemExit("missing exercise files for codeblock %s" % cid)
    parts = [
        render_refs(a["refs"]) if a.get("refs") else "",
        '<div class="codeblock" data-id="%s">' % cid,
        raw_script("src", src), raw_script("solution", sol),
        raw_script("test", read_ex("test_%s.py" % cid)),
        raw_script("setup", read_ex("setup_%s.py" % cid)),
        '<div class="cell"><div class="input"><textarea spellcheck="false"></textarea></div>',
        '<div class="actions"><button class="btn run">Run Code</button>',
    ]
    if read_ex("test_%s.py" % cid):
        parts.append('<button class="btn btn-primary submit">Submit</button>')
    parts.append('<span class="kbd-hint">Shift + Enter runs the code</span></div></div>')
    parts.append('<div class="output" hidden><div class="output-inner"></div></div>')
    parts.append('<div class="hint">')
    parts.append('<div class="hint-content" hidden>%s</div>' % md(inner.strip()))
    parts.append('<div class="hint-actions">'
                 '<button class="hint-label toggle-hint">Show hints</button>'
                 '<button class="hint-label show-solution">Show solution</button>'
                 '<button class="hint-label reset">Reset</button></div></div>')
    parts.append("</div>")
    return "\n".join(parts)


def render_choice(a, inner, qid):
    opts = re.findall(r"<opt\s*([^>]*)>(.*?)</opt>", inner, re.S)
    out = ['<div class="choice" data-q="%s">' % qid]
    for i, (oa, fb) in enumerate(opts):
        o = attrs(oa)
        correct = o.get("correct") == "true"
        out.append(
            '<div class="option"><input type="radio" name="%s" id="%s-%d" value="%d"%s>'
            '<label for="%s-%d">%s</label>'
            '<div class="answer%s" hidden><strong class="answer-label">%s</strong> %s</div></div>'
            % (qid, qid, i, i, ' data-correct="1"' if correct else "", qid, i,
               md(o.get("text", ""), inline=True), " correct" if correct else "",
               feedback_label(correct, fb), md(fb.strip(), inline=True)))
    out.append('<button class="btn btn-theme check-choice">Submit</button></div>')
    return "\n".join(out)


def feedback_label(correct, fb):
    """Label shown before the feedback, unless the feedback already starts with one."""
    if correct and re.match(r"\s*(Correct|Right|Yes|Exactly)\b", fb):
        return ""
    return "Correct!" if correct else "Not quite."


def render_slides(a):
    src = (ROOT / "slides" / (a["source"] + ".md")).read_text()
    _, body = front_matter(src)
    slides = [s.strip() for s in re.split(r"\n---\n", "\n" + body) if s.strip()]
    out = ['<div class="deck">', '<div class="deck-main"><div class="deck-slides">']
    for i, s in enumerate(slides):
        content, _, notes = s.partition("\nNotes:")
        if content.startswith("Notes:"):
            content, notes = "", content[6:]
        first = " slide-title" if i == 0 else ""
        out.append('<section class="slide%s"%s><div class="slide-body">%s</div>'
                   '<aside class="notes">%s</aside></section>'
                   % (first, "" if i == 0 else " hidden", md(content), md(notes.strip())))
    out.append('</div><div class="deck-nav"><button class="deck-prev" aria-label="Previous slide">&#8592;</button>'
               '<span class="deck-count">1 / %d</span>'
               '<button class="deck-next" aria-label="Next slide">&#8594;</button></div></div>' % len(slides))
    out.append('<div class="deck-notes"></div></div>')
    return "\n".join(out)


def render_exercise(chapter_id, a, inner):
    eid = a["id"]
    slides = a.get("type") == "slides"
    blocks = []

    def ph(h):
        blocks.append(h)
        return "\n\nBLOCKPH%dX\n\n" % (len(blocks) - 1)

    qn = [0]

    def choice(m):
        qn[0] += 1
        return ph(render_choice(attrs(m.group(1)), m.group(2), "q%s-%s-%d" % (chapter_id, eid, qn[0])))

    inner = re.sub(r"<codeblock\s*([^>]*)>(.*?)</codeblock>", lambda m: ph(render_codeblock(attrs(m.group(1)), m.group(2))), inner, flags=re.S)
    inner = re.sub(r"<choice\s*([^>]*)>(.*?)</choice>", choice, inner, flags=re.S)
    inner = re.sub(r"<slides\s*([^>]*)>\s*</slides>", lambda m: ph(render_slides(attrs(m.group(1)))), inner, flags=re.S)
    body = md(inner)
    for i, b in enumerate(blocks):
        body = body.replace("<p>BLOCKPH%dX</p>" % i, b).replace("BLOCKPH%dX" % i, b)
    icon = '<span class="slides-icon" title="Slides">&#9635;</span>' if slides else ""
    return (
        '<section class="exercise%s" id="%s" data-key="c%s-e%s">\n'
        '<h2 class="ex-title"><span class="ex-id">%s</span><span class="ex-title-text">%s</span>%s</h2>\n'
        '<div class="ex-content">\n%s\n<div class="ex-footer"><button class="btn btn-theme complete">'
        '<span class="complete-label">Mark as completed</span></button></div>\n</div>\n</section>'
        % (" wide" if slides else "", eid, chapter_id, eid, eid, html.escape(a.get("title", "")), icon, body)
    )


# ---------------------------------------------------------------- pages
def page(title, body, description=""):
    fonts = META["fonts"]
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(description)}">
<link rel="icon" href="assets/icon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?{fonts}&display=swap" rel="stylesheet">
<script>try{{var t=localStorage.getItem("gams-in-python:theme");if(t)document.documentElement.setAttribute("data-theme",t)}}catch(e){{}}</script>
<link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/codemirror/5.65.16/codemirror.min.css">
<link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/KaTeX/0.16.9/katex.min.css">
<link rel="stylesheet" href="assets/course.css">
</head>
<body>
<a class="logo-small" href="./" title="Back to the course overview">{LOGO_SMALL}</a>
<div class="topbar"><button class="theme-toggle" type="button">Dark</button></div>
<main class="content">
{body}
</main>
{footer()}
<script src="https://cdnjs.cloudflare.com/ajax/libs/codemirror/5.65.16/codemirror.min.js"></script>
<script src="https://cdnjs.cloudflare.com/ajax/libs/codemirror/5.65.16/mode/python/python.min.js"></script>
<script src="https://cdnjs.cloudflare.com/ajax/libs/highlight.js/11.9.0/highlight.min.js"></script>
<script src="https://cdnjs.cloudflare.com/ajax/libs/KaTeX/0.16.9/katex.min.js"></script>
<script src="https://cdnjs.cloudflare.com/ajax/libs/KaTeX/0.16.9/contrib/auto-render.min.js"></script>
<script src="assets/course.js"></script>
</body>
</html>
"""


LOGO_SMALL = ('<svg class="logo-wiggle" viewBox="0 0 60 40" width="60" height="40" aria-hidden="true">'
              '<path d="M3 30 C 12 30, 14 8, 24 8 S 36 32, 44 26 S 54 10, 57 10" fill="none" '
              'stroke="currentColor" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/></svg>')


def footer():
    links = " ".join('<li class="footer-link"><a href="%s">%s</a></li>' % (l["url"], html.escape(l["text"]))
                     for l in META["footerLinks"])
    return f"""<footer class="footer">
<div class="footer-content">
<section class="footer-section"><h2 class="footer-title">About this course</h2>{META['description']}</section>
<section class="footer-section"><h2 class="footer-title">Credits</h2>{META['bio']}</section>
<ul class="footer-links">{links}</ul>
</div>
</footer>"""


def build():
    if OUT.exists():
        shutil.rmtree(OUT)
    shutil.copytree(ROOT / "static", OUT)
    (OUT / ".nojekyll").write_text("")

    chapters = []
    for p in sorted((ROOT / "chapters").glob("chapter*.md"), key=lambda p: int(re.findall(r"\d+", p.stem)[0])):
        meta, body = front_matter(p.read_text())
        chapters.append((p.stem, meta, body))

    published = [c for c in chapters if not c[1].get("locked")]
    cards = []
    for slug, meta, body in chapters:
        cid = meta["id"]
        n_ex = len(re.findall(r"<exercise\s", body))
        if meta.get("locked"):
            cards.append(
                '<div class="chapter-card locked" aria-disabled="true">'
                '<h2 class="chapter-title">%s<span class="badge">Under construction</span></h2>'
                '<p class="chapter-desc">This chapter is not released yet. Come back soon!</p></div>'
                % html.escape(meta["title"]))
            continue
        k = [c[0] for c in published].index(slug)
        prev_slug = published[k - 1][0] if k > 0 else None
        next_slug = published[k + 1][0] if k + 1 < len(published) else None
        exs = [render_exercise(cid, attrs(m.group(1)), m.group(2))
               for m in re.finditer(r"<exercise\s*([^>]*)>(.*?)</exercise>", body, re.S)]
        nav = '<nav class="pagination">'
        nav += ('<a class="btn btn-theme" href="%s.html">&#8592; Previous chapter</a>' % prev_slug
                if prev_slug else '<a class="btn btn-theme" href="./">&#8592; All chapters</a>')
        nav += ('<a class="btn btn-theme" href="%s.html">Next chapter &#8594;</a>' % next_slug
                if next_slug else '<a class="btn btn-theme" href="./">All chapters</a>')
        nav += "</nav>"
        body_html = (
            '<header class="header"><a class="back-link" href="./">&#8592; All chapters</a>'
            '<h1 class="title">%s</h1><div class="chapter-desc-top">%s</div></header>\n'
            '<div class="chapter" data-chapter="%s">\n%s\n</div>\n%s'
            % (html.escape(meta["title"]), md(meta.get("description", "")), cid, "\n".join(exs), nav))
        (OUT / (slug + ".html")).write_text(page("%s | %s" % (meta["title"], META["title"]), body_html, meta.get("description", "")))
        cards.append(
            '<a class="chapter-card" href="%s.html" data-chapter="%s" data-count="%d">'
            '<h2 class="chapter-title">%s</h2><p class="chapter-desc">%s</p>'
            '<span class="chapter-progress"></span></a>'
            % (slug, cid, n_ex, html.escape(meta["title"]), html.escape(meta.get("description", ""))))

    index = f"""<div class="hero">
<div class="logo">{LOGO_SMALL.replace('width="60" height="40"', 'width="150" height="100"')}
<h1 class="logo-title">{html.escape(META['title'])} <a class="byline-inline" href="{META['authorUrl']}" target="_blank" rel="noopener">by {html.escape(META['author'])}</a></h1>
<p class="profile-links">{' &middot; '.join('<a href="%s" target="_blank" rel="noopener">%s</a>' % (l['url'], html.escape(l['text'])) for l in META['profiles'])}</p></div>
<p class="subtitle">{html.escape(META['slogan'])}</p>
</div>
<div class="introduction">{META['intro']}</div>
{''.join(cards)}"""
    (OUT / "index.html").write_text(page(META["title"], index.replace('class="logo-small"', ""), META.get("summary", "")).replace(
        '<a class="logo-small" href="./" title="Back to the course overview">', '<a class="logo-small hidden-home" href="./">'))
    print("built %d chapters into %s" % (len(chapters), OUT))


if __name__ == "__main__":
    build()
