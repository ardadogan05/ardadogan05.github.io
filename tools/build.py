import sys, os

out = sys.argv[1]

PROJECTS = [
    dict(name="Hardware-in-the-loop cart-pole", repo="cart-pole", start="2026-08", end="2026-08", img="cart-pole.jpg",
         img_dark="cart-pole-dark.jpg", updated="UI updated Dec 2026",
         alt="Cart-pole simulation in the browser", pos="center top",
         text="An LQR controller and Kalman filter on an ESP32, balancing a nonlinear cart-pole simulated in Python from noisy sensor readings.",
         meta="Control theory · Embedded · C++ · Python", demo="/demos/cart-pole/"),
    dict(name="Simulated robot arm", repo="SimulatedRobotArm", start="2026-06", end="2026-07", img="robot-arm.gif",
         img_dark="robot-arm-dark.gif", updated="GIFs updated Dec 2026",
         alt="Three inverse kinematics solvers moving a 3-link arm to the same target", pos="center",
         text="Analytical, numerical and neural inverse kinematics for 2- and 3-link arms, compared on accuracy, speed and reliability.",
         meta="Robotics · Neural networks · PyTorch"),
    dict(name="Football match prediction", repo="Football-prediction-model", start="2025-08", end="2026-07", img="football.png",
         img_dark="football-dark.png", updated="UI updated Dec 2026",
         alt="Match prediction dashboard", pos="center top",
         text="Poisson regression models for goals across Europe's top five leagues, with a dashboard for match forecasts.",
         meta="Machine learning · scikit-learn · Streamlit"),
]

EXPAND = '<svg viewBox="0 0 16 16"><path d="M10 2.75h3.25V6M6 13.25H2.75V10M13 3 9.25 6.75M3 13l3.75-3.75" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/></svg>'

LIGHTBOX = """<dialog class="lightbox" aria-label="Enlarged image">
  <button class="lb-close" type="button" aria-label="Close">&times;</button>
  <figure><img alt=""><figcaption></figcaption></figure>
</dialog>
<script>
(function () {
  var dlg = document.querySelector(".lightbox");
  if (!dlg || !dlg.showModal) return;
  var big = dlg.querySelector("img"), cap = dlg.querySelector("figcaption");
  document.querySelectorAll(".shot").forEach(function (btn) {
    btn.addEventListener("click", function () {
      var img = btn.querySelector("img");
      big.src = img.currentSrc || img.src;
      big.alt = img.alt;
      cap.textContent = btn.dataset.caption || "";
      dlg.showModal();
      document.documentElement.classList.add("lb-open");
    });
  });
  function close() {
    dlg.classList.add("closing");
    setTimeout(function () { dlg.classList.remove("closing"); dlg.close(); }, 160);
  }
  dlg.addEventListener("click", function (e) { if (e.target === dlg || e.target.closest(".lb-close") || e.target === big) close(); });
  dlg.addEventListener("cancel", function (e) { e.preventDefault(); close(); });
  dlg.addEventListener("close", function () { document.documentElement.classList.remove("lb-open"); });
})();
</script>"""

SITE = "https://ardadogan.me"
DEFAULT_DESC = ("Arda Dogan, Cybernetics and Robotics student at NTNU in Trondheim, Norway. "
                "Projects in control theory, robotics and machine learning, and essays.")
SITEMAP = []  # url paths, filled in by page()

PERSON_LD = """<script type="application/ld+json">
{"@context":"https://schema.org","@type":"Person","name":"Arda Dogan","url":"https://ardadogan.me/",
"image":"https://github.com/ardadogan05.png?size=400","jobTitle":"Cybernetics and Robotics student",
"alumniOf":{"@type":"CollegeOrUniversity","name":"Norwegian University of Science and Technology (NTNU)","url":"https://www.ntnu.no/"},
"address":{"@type":"PostalAddress","addressLocality":"Trondheim","addressCountry":"NO"},
"sameAs":["https://github.com/ardadogan05","https://no.linkedin.com/in/ardahdogan"]}
</script>"""

ARROW = '<svg viewBox="0 0 16 16" aria-hidden="true"><path d="M4.5 3.75h7.75v7.75M12 4 3.75 12.25" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/></svg>'


def page(name, title, body, path=None, body_class="", desc=DEFAULT_DESC, url="/", og_type="website", extra_head=""):
    SITEMAP.append(url)
    canonical = SITE + url
    import html as _h
    title_attr, desc = _h.escape(_h.unescape(title)), _h.escape(_h.unescape(desc))
    def nav(href, label, key):
        cur = ' aria-current="page"' if key == name else ''
        return f'<a href="{href}"{cur}>{label}</a>'
    html = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{canonical}">
<meta property="og:type" content="{og_type}">
<meta property="og:site_name" content="Arda Dogan">
<meta property="og:title" content="{title_attr}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{canonical}">
<meta property="og:image" content="{SITE}/assets/og.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<meta name="author" content="Arda Dogan">
{extra_head}
<link rel="icon" href="/favicon.ico" sizes="48x48">
<link rel="icon" href="/assets/icons/icon-192.png" type="image/png" sizes="192x192">
<link rel="icon" href="/assets/icons/icon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="/assets/icons/apple-touch-icon.png">
<link rel="manifest" href="/site.webmanifest">
<link rel="stylesheet" href="/assets/style.css">
</head>
<body class="{body_class}">
<div class="wrap">
<header>
  <div class="id">
    <img class="avatar" src="https://github.com/ardadogan05.png?size=240" alt="Arda Dogan" width="76" height="76">
    <div>
    <a class="name" href="/">Arda Dogan</a>
    <p class="role">Cybernetics and Robotics student at NTNU</p>
    </div>
  </div>
  <nav>
    {nav("/", "Projects", "index")}{nav("/essays/", "Essays", "essays")}
    <a href="https://github.com/ardadogan05" class="ext">GitHub{ARROW}</a>
    <a href="https://no.linkedin.com/in/ardahdogan" class="ext">LinkedIn{ARROW}</a>
    <a class="contact" data-u="ardahasandogan884" data-d="gmail.com" href="/#contact">Contact</a>
  </nav>
</header>
<main>
{body}
</main>
<footer>
  <span>&copy; 2026 Arda Dogan</span>
  <span><a class="contact-link" data-u="ardahasandogan884" data-d="gmail.com" href="/#contact">Email</a> &middot; <a href="https://github.com/ardadogan05">GitHub</a> &middot; <a href="https://no.linkedin.com/in/ardahdogan">LinkedIn</a></span>
</footer>
</div>
<script>
// The address is put together here rather than written in the page, to keep spam bots from harvesting it.
document.querySelectorAll("[data-u]").forEach(function (a) {{
  var m = a.dataset.u + "@" + a.dataset.d;
  a.href = "mailto:" + m;
  a.title = m;
}});
</script>
</body>
</html>
'''
    path = path or os.path.join(out, 'index.html' if name == 'index' else f'{name}/index.html')
    os.makedirs(os.path.dirname(path), exist_ok=True)
    open(path, 'w').write(html)


MONTHS = "Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split()


def fmt(ym):
    y, m = ym.split("-")
    return f"{MONTHS[int(m) - 1]} {y}"


def span(p):
    a, b = p["start"], p["end"]
    if a == b:
        return fmt(a)
    if a[:4] == b[:4]:
        return f"{MONTHS[int(a[5:]) - 1]} &ndash; {fmt(b)}"
    return f"{fmt(a)} &ndash; {fmt(b)}"


def row(p):
    url = f'https://github.com/ardadogan05/{p["repo"]}'
    date_label = span(p)
    if p.get("updated"):
        date_label = f'{date_label} &middot; {p["updated"]}'
    img_html = f'<img src="/assets/img/{p["img"]}" alt="{p["alt"]}" style="object-position:{p["pos"]}" loading="lazy">'
    if p.get("img_dark"):
        img_html = f'<picture><source srcset="/assets/img/{p["img_dark"]}" media="(prefers-color-scheme: dark)">{img_html}</picture>'
    demo = f'<a class="demo" href="{p["demo"]}" aria-label="Try demo: {p["name"]}">Try demo</a>' if p.get("demo") else ""
    return f'''  <li class="project">
    <button class="shot" type="button" aria-label="Enlarge image: {p["name"]}" data-caption="{p["name"]}">
      {img_html}
      <span class="zoom" aria-hidden="true">{EXPAND}</span>
    </button>
    <div class="project-text">
      <span class="num">{date_label}</span>
      <h2><a href="{url}">{p["name"]}</a></h2>
      <p>{p["text"]}</p>
      <span class="meta">{p["meta"]}</span>
      <div class="links">{demo}<a href="{url}" aria-label="Code: {p["name"]}">Code{ARROW}</a></div>
    </div>
  </li>'''


EXPERIENCE = [
    ("Feb 2026 &ndash; present", "Freelance maths and physics tutor", "Self-employed &middot; Part-time",
     "Tutoring upper secondary students in maths and physics, with clients I find myself."),
    ("Sep 2025 &ndash; present", "Private maths tutor", "MentorNorge AS &middot; Part-time", ""),
]

EDUCATION = [
    ("2024 &ndash; 2029", '<a class="ext-link" href="https://www.ntnu.no/studier/mttk">Cybernetics and Robotics, MSc' + ARROW + '</a>', "NTNU, Trondheim",
     "Five-year integrated master&rsquo;s programme, expected to finish in 2029"),
]


def timeline(label, items):
    rows = []
    for when, title, where, note in items:
        note_html = f'\n    <p class="note">{note}</p>' if note else ''
        rows.append(f'''<div class="edu">
  <span class="when">{when}</span>
  <div>
    <h3>{title}</h3>
    <p>{where}</p>{note_html}
  </div>
</div>''')
    return f'<section>\n<h2 class="label">{label}</h2>\n' + "\n".join(rows) + '\n</section>\n'


EDU = timeline("Education", EDUCATION) + timeline("Experience", EXPERIENCE)

page("index", "Arda Dogan · Cybernetics and Robotics student at NTNU", extra_head=PERSON_LD, body=
     '<section>\n<h2 class="label">Projects</h2>\n<ul class="projects">\n' + "\n".join(row(p) for p in sorted(PROJECTS, key=lambda p: (p["end"], p["start"]), reverse=True)) + '\n</ul>\n</section>\n' + EDU + LIGHTBOX)

# ---------------------------------------------------------------------------
# Essays
#
# Each essay is a Markdown-like text file in tools/essays/<slug>.md, rendered
# to /essays/<slug>/. Only files listed in that folder are published, so keep
# drafts OUT of the repository (GitHub Pages serves every file in it).
# See tools/essay-template.md for the format.
# ---------------------------------------------------------------------------
import re, json, html as _html
from datetime import date as _date

ESSAY_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "essays")


def inline(t):
    t = _html.escape(t, quote=False)
    t = re.sub(r"\[\^(\w+)\]", lambda m: f'<sup class="fn-ref"><a href="#fn-{m[1]}" id="ref-{m[1]}">{m[1]}</a></sup>', t)
    t = re.sub(r"\[([^\]]+)\]\(([^)\s]+)\)", r'<a href="\2">\1</a>', t)
    t = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", t)
    t = re.sub(r"(?<!\*)\*(?!\s)(.+?)(?<!\s)\*", r"<em>\1</em>", t)
    t = re.sub(r"`([^`]+)`", r"<code>\1</code>", t)
    return t.replace("--", "&ndash;")


def parse_essay(text):
    meta, body = {}, text
    if text.startswith("---"):
        head, body = text[3:].split("\n---", 1)
        for line in head.strip().splitlines():
            k, _, v = line.partition(":")
            meta[k.strip()] = v.strip()
    notes, blocks = {}, []
    for chunk in re.split(r"\n\s*\n", body.strip()):
        m = re.match(r"\[\^(\w+)\]:\s*(.*)", chunk, re.S)
        if m:
            notes[m[1]] = inline(" ".join(m[2].split()))
        else:
            blocks.append(chunk.strip())
    toc, parts, n = [], [], 0
    for b in blocks:
        if b.startswith("## "):
            title = b[3:].strip()
            numbered = not title.endswith("{-}")
            title = title.removesuffix("{-}").strip()
            slug = re.sub(r"[^a-z0-9]+", "-", title.lower()).strip("-")
            num = ""
            if numbered:
                n += 1
                num = f"{n}."
            toc.append((slug, num, inline(title)))
            numhtml = f'<span class="sec-num">{num}</span> ' if num else ""
            parts.append(f'<h2 id="{slug}">{numhtml}{inline(title)}</h2>')
        elif re.fullmatch(r'!\[[^\]]*\]\([^)\s]+(?:\s+"[^"]*")?\)', b):
            m = re.fullmatch(r'!\[([^\]]*)\]\(([^)\s]+)(?:\s+"([^"]*)")?\)', b)
            cap = f"<figcaption>{inline(m[3])}</figcaption>" if m[3] else ""
            parts.append(f'<figure><img src="{_html.escape(m[2])}" alt="{_html.escape(m[1])}" loading="lazy">{cap}</figure>')
        elif b.startswith("> "):
            parts.append("<blockquote><p>" + inline(" ".join(l[2:] for l in b.splitlines())) + "</p></blockquote>")
        elif re.match(r"^(- |\d+\. )", b):
            tag = "ol" if b[0].isdigit() else "ul"
            items = re.split(r"\n(?=- |\d+\. )", b)
            lis = "".join("<li>" + inline(" ".join(re.sub(r"^(- |\d+\. )", "", it).split())) + "</li>" for it in items)
            parts.append(f"<{tag}>{lis}</{tag}>")
        else:
            parts.append("<p>" + inline(" ".join(b.split())) + "</p>")
    return meta, toc, "\n".join(parts), notes


def nice_date(iso):
    d = _date.fromisoformat(iso)
    # Visible date is month and year (Arda's choice). Search engines get the full date
    # from <time datetime>, article:published_time and the Article JSON-LD.
    return f"{['January','February','March','April','May','June','July','August','September','October','November','December'][d.month-1]} {d.year}"


def parse_topics(raw):
    return [t.strip() for t in re.split(r"[·,]", raw or "") if t.strip()]


def essay_html(meta, toc, body, notes, toggle="", note=""):
    words = len(re.sub(r"<[^>]+>", " ", body).split())
    mins = max(1, round(words / 230))
    toc_html = "".join(f'<li><a href="#{s}"><span class="sec-num">{num}</span>{t}</a></li>' for s, num, t in toc)
    notes_html = ""
    if notes:
        items = "".join(f'<li id="fn-{k}"><span class="fn-num">{k}</span><p>{v} <a class="fn-back" href="#ref-{k}" aria-label="Back to text">&#8617;</a></p></li>' for k, v in notes.items())
        notes_html = f'<section class="footnotes" aria-label="Footnotes"><h2 class="label">Notes</h2><ol>{items}</ol></section>'
    sub = f'<p class="essay-sub">{inline(meta["subtitle"])}</p>' if meta.get("subtitle") else ""
    contents = f'''<aside class="toc"><details open><summary>Contents</summary><ol>{toc_html}</ol></details></aside>''' if toc else ""
    lang = f' lang="{_html.escape(meta["lang"])}"' if meta.get("lang") else ""
    # Optional note after the essay ("postscript:" in the header), set apart from the essay text
    postscript = f'<aside class="postscript"><p>{inline(meta["postscript"])}</p></aside>' if meta.get("postscript") else ""
    return f'''<article class="essay"{lang}>
<div class="essay-main">
<div class="essay-head">
  <a class="back" href="/essays/">&larr; Essays</a>
  <h1>{inline(meta.get("title", "Untitled"))}</h1>
  {sub}
  <p class="essay-meta"><time datetime="{meta["date"]}">{nice_date(meta["date"])}</time> &middot; {mins} min read</p>
  {toggle}{note}
</div>
{contents}
<div class="prose">
{body}
</div>
{postscript}
{notes_html}
</div>
</article>'''


ESSAYS = []

# Language names for the translation toggle
LANG_NAMES = {"no": "Norsk", "nb": "Norsk", "nn": "Norsk", "en": "English"}
# Text shown on a translated version, written in the translation's language
# {by} is the model that wrote the translation, from "translator:" in the translation's header.
TRANSLATED_NOTE = {
    "en": "Translated from Norwegian by {by}. The Norwegian text is the original.",
    "no": "Oversatt fra engelsk av {by}. Den engelske teksten er originalen.",
}

TOGGLE_JS = """<script>
(function () {
  var versions = document.querySelectorAll("[data-version]");
  function show(v) {
    versions.forEach(function (el) { el.hidden = el.dataset.version !== v; });
    document.querySelectorAll(".lang-toggle button").forEach(function (b) {
      b.setAttribute("aria-pressed", b.dataset.show === v ? "true" : "false");
    });
    var title = document.querySelector("[data-version='" + v + "'] h1");
    if (title) document.title = title.textContent + " \u00b7 Arda Dogan";
  }
  document.querySelectorAll(".lang-toggle button").forEach(function (b) {
    b.addEventListener("click", function () {
      show(b.dataset.show);
      history.replaceState(null, "", b.dataset.show === "translated" ? "#translated" : location.pathname);
    });
  });
  if (location.hash === "#translated") show("translated");
})();
</script>"""


def lang_toggle(orig_lang, tr_lang):
    o, t = LANG_NAMES.get(orig_lang, orig_lang), LANG_NAMES.get(tr_lang, tr_lang)
    return (f'<div class="lang-toggle" role="group" aria-label="Language">'
            f'<button type="button" data-show="original" aria-pressed="true">{o}<span> &middot; original</span></button>'
            f'<button type="button" data-show="translated" aria-pressed="false">{t}<span> &middot; translated</span></button></div>')


def prefix_ids(h, pre):
    # keep anchors unique when two versions share one page
    return re.sub(r'(id="|href="#)', lambda m: m[1] + pre, h)


if os.path.isdir(ESSAY_DIR):
    files = sorted(os.listdir(ESSAY_DIR))
    for f in files:
        # originals are <slug>.md; translations are <slug>.<lang>.md
        if not f.endswith(".md") or re.search(r"\.[a-z]{2}\.md$", f):
            continue
        slug = f[:-3]
        meta, toc, body, notes = parse_essay(open(os.path.join(ESSAY_DIR, f)).read())
        orig_lang = meta.get("lang", "en")
        tr_file = next((x for x in files if re.fullmatch(re.escape(slug) + r"\.([a-z]{2})\.md", x)), None)
        if tr_file:
            tr_lang = tr_file[len(slug) + 1:-3]
            tmeta, ttoc, tbody, tnotes = parse_essay(open(os.path.join(ESSAY_DIR, tr_file)).read())
            tmeta.setdefault("date", meta["date"])
            tmeta["lang"] = tr_lang
            toggle = lang_toggle(orig_lang, tr_lang)
            by = _html.escape(tmeta.get("translator", "AI"))
            note = f'<p class="tr-note">{TRANSLATED_NOTE.get(tr_lang, "Translated by {by}.").format(by=by)}</p>'
            content = (f'<div data-version="original">{essay_html(meta, toc, body, notes, toggle)}</div>\n'
                       f'<div data-version="translated" hidden>{prefix_ids(essay_html(tmeta, ttoc, tbody, tnotes, toggle, note), "t-")}</div>\n'
                       + TOGGLE_JS)
            meta["translated"] = LANG_NAMES.get(tr_lang, tr_lang)
        else:
            content = essay_html(meta, toc, body, notes)
        ESSAYS.append((slug, meta))
        plain = re.sub(r"<[^>]+>", " ", body)
        excerpt = meta.get("description") or meta.get("subtitle") or " ".join(plain.split()[:30]) + "…"
        topics = parse_topics(meta.get("topics"))
        ld = {
            "@context": "https://schema.org", "@type": "Article",
            "headline": _html.unescape(meta.get("title", slug)), "datePublished": meta["date"], "dateModified": meta.get("updated", meta["date"]),
            "inLanguage": orig_lang,
            "author": {"@type": "Person", "name": "Arda Dogan", "url": SITE + "/"},
            "image": SITE + "/assets/og.png", "url": f"{SITE}/essays/{slug}/"}
        if topics:
            ld["keywords"] = topics
        article_ld = '<script type="application/ld+json">' + json.dumps(ld) + '</script>'
        page("essays", f'{_html.unescape(meta.get("title", slug))} · Arda Dogan', content,
             path=os.path.join(out, "essays", slug, "index.html"), body_class="reading",
             desc=_html.unescape(re.sub(r"<[^>]+>", "", excerpt)), url=f"/essays/{slug}/", og_type="article",
             extra_head=article_ld + f'\n<meta property="article:published_time" content="{meta["date"]}">')

ESSAYS.sort(key=lambda e: e[1]["date"], reverse=True)


def essay_row(slug, m):
    sub = f'<p>{inline(m["subtitle"])}</p>' if m.get("subtitle") else ""
    topics = parse_topics(m.get("topics"))
    meta_html = f'<span class="meta">{" &middot; ".join(inline(t) for t in topics)}</span>' if topics else ""
    also = f'<span class="also">Also in {m["translated"]}</span>' if m.get("translated") else ""
    return f'''  <li><a class="essay-row" href="/essays/{slug}/">
    <div><h2>{inline(m["title"])}</h2>{sub}{meta_html}</div>
    <time datetime="{m["date"]}">{nice_date(m["date"])}{also}</time>
  </a></li>'''


if ESSAYS:
    rows = "\n".join(essay_row(slug, m) for slug, m in ESSAYS)
    essays_body = f'<section>\n<h2 class="label">Essays</h2>\n<ul class="essay-list">\n{rows}\n</ul>\n</section>'
else:
    essays_body = '<section>\n<h2 class="label">Essays</h2>\n<p class="empty">Nothing published yet. Writing is on the way.</p>\n</section>'

page("essays", "Essays · Arda Dogan", essays_body, url="/essays/",
     desc="Essays by Arda Dogan, Cybernetics and Robotics student at NTNU.")

# Demo pages (demos/<name>/) are written by hand, not generated, so list them here
SITEMAP += [p["demo"] for p in PROJECTS if p.get("demo")]

# Sitemap and robots.txt for search engines
urls = "\n".join(f"  <url><loc>{SITE}{u}</loc></url>" for u in dict.fromkeys(SITEMAP))
open(os.path.join(out, "sitemap.xml"), "w").write(
    f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{urls}\n</urlset>\n')
open(os.path.join(out, "robots.txt"), "w").write(f"User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n")
