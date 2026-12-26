#!/usr/bin/env python3
"""Builds getstilltide.com: one shared template, one content file per language.

    python scripts/build.py            write the HTML files and sitemap.xml
    python scripts/build.py --check    write nothing; fail if a built file is out of date

Articles, the guides hub and the two small tools (screen time calculator, focus timer) come from
scripts/articles/<language>/<id>.html; the format is described in scripts/articles.py.

Standard library only. The output is committed, because GitHub Pages serves this repo as it is.
Never edit the built .html files by hand: edit scripts/content/<language>.py and run this again.

ADDING A LANGUAGE
  1. Copy scripts/content/en.py to scripts/content/<code>.py (es, pt, fr or he).
  2. Set LANG, translate every value in UI and PAGES (never the keys), choose a slug per page.
     Delete ENGLISH_ONLY: the privacy policy, terms and 404 page exist in English only.
  3. Run this script. It stops with a list of problems if a key, a {{token}} or a {placeholder}
     is missing or if the HTML is unbalanced. Menus, hreflang and the sitemap update themselves.

IN THE CONTENT
  {{url:ID}}          address of a page in the same language (ID is a key of PAGES or ENGLISH_ONLY)
  {{email}}           support address as a link
  {{store_button}}    App Store button in its own paragraph
  {n}, {score} ...    filled in later; keep them exactly
  "title", "description", "alt", "aria" keys and everything in "strings" are plain text.
  All other values may contain HTML (write & as &amp;).
"""
import argparse
import html
import importlib.util
import json
import re
import sys
from html.parser import HTMLParser
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.dont_write_bytecode = True
import articles as art  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
SITE = "https://getstilltide.com"
STORE = "https://apps.apple.com/app/id6852058338"
APP_ID = "6852058338"
EMAIL = "support@getstilltide.com"
ORDER = ["en", "es", "pt", "fr", "he"]          # order in the language menu
GUIDES = ["doomscrolling", "reels", "attention"]
SITEMAP = ["home", "test", *GUIDES, "about", "support", "privacy", "terms"]
TOKEN = re.compile(r"\{\{(.+?)\}\}")

# The guides hub: sections in reading order. A language shows the pages it has.
GROUPS = [["test", "screen-time-calculator", "focus-timer"],
          ["doomscrolling", "reels", "block-reels", "turn-off-shorts", "scrolling-at-night", "reduce-screen-time", "grayscale"],
          ["attention", "focus-studying", "short-attention-span"],
          ["average-attention-span", "average-screen-time", "phone-addiction", "brain-rot", "dopamine-detox"]]
HUB = {
    "en": dict(slug="guides", title="Guides to Screen Time and Focus | Stilltide", h1="Guides and free tools",
               description="Free guides and tools for less scrolling and better focus: block Reels and Shorts, cut screen time, and practise paying attention.",
               sub="Less scrolling, better focus, and the facts behind the headlines.",
               groups=["Free tools", "Scroll less", "Focus better", "Understand it"]),
    "es": dict(slug="guias", title="Guías sobre tiempo de pantalla y atención | Stilltide", h1="Guías y herramientas gratis",
               description="Guías y herramientas gratis para hacer menos scroll y concentrarte mejor: bloquear Reels y Shorts, reducir la pantalla y entrenar la atención.",
               sub="Menos scroll, más concentración y datos con sus fuentes.",
               groups=["Herramientas gratis", "Menos scroll", "Más concentración", "Para entenderlo"]),
    "pt": dict(slug="guias", title="Guias sobre tempo de tela e foco | Stilltide", h1="Guias e ferramentas grátis",
               description="Guias e ferramentas grátis para rolar menos o feed e ter mais foco: bloquear Reels e Shorts, reduzir o tempo de tela e treinar a atenção.",
               sub="Menos feed, mais foco e dados com as fontes.",
               groups=["Ferramentas grátis", "Menos feed", "Mais foco", "Para entender"]),
    "fr": dict(slug="guides", title="Guides temps d’écran et concentration | Stilltide", h1="Guides et outils gratuits",
               description="Des guides et des outils gratuits pour moins scroller et mieux te concentrer : bloquer les Reels et les Shorts, réduire ton temps d’écran.",
               sub="Moins de scroll, plus de concentration, avec les sources.",
               groups=["Outils gratuits", "Moins scroller", "Mieux se concentrer", "Comprendre"]),
    "he": dict(slug="guides", title="מדריכים לזמן מסך ולריכוז | Stilltide", h1="מדריכים וכלים בחינם",
               description="מדריכים וכלים בחינם לפחות גלילה וליותר ריכוז: איך חוסמים Reels ו־Shorts, איך מורידים את זמן המסך ואיך מאמנים את הקשב.",
               sub="פחות גלילה, יותר ריכוז, ועובדות עם מקורות.",
               groups=["כלים בחינם", "גוללים פחות", "מתרכזים יותר", "להבין מה קורה"]),
}
HUB_DATE = "2026-12-26"
# Extra links under the older guides.
NEXT = {"doomscrolling": ["scrolling-at-night", "block-reels", "screen-time-calculator"],
        "reels": ["block-reels", "turn-off-shorts", "screen-time-calculator"],
        "attention": ["focus-studying", "average-attention-span", "focus-timer"], "test": ["average-attention-span", "focus-timer"]}

e = html.escape                                 # for plain text in text or attributes


class ContentError(Exception):
    pass


# ---------------------------------------------------------------- content

class Lang:
    def __init__(self, code, module):
        self.code = code
        self.meta = module.LANG
        self.ui = module.UI
        self.pages = module.PAGES
        self.english_only = getattr(module, "ENGLISH_ONLY", {})
        self.rtl = self.meta["dir"] == "rtl"
        self.articles, self.tools = {}, {}

    def has(self, page):
        return page in self.pages or page in self.articles or page in ("guides", "privacy", "terms")

    def label(self, page):
        """(heading, one line) of a guide, tool or article, for lists of links."""
        if page in self.articles:
            return e(self.articles[page].h1), e(self.articles[page].sub)
        p = self.pages[page]
        return p["h1"], p.get("sub") or p["lede"]

    def path(self, page):
        """Root-absolute address of a page in this language."""
        if page in ("privacy", "terms"):
            return f"/{page}.html"
        base = "/" if self.code == "en" else f"/{self.code}/"
        if page == "home":
            return base
        slug = HUB[self.code]["slug"] if page == "guides" else self.articles[page].slug if page in self.articles else self.pages[page]["slug"]
        return f"{base}{slug}.html"


def load(folder):
    langs = {}
    sys.dont_write_bytecode = True
    for file in sorted(folder.glob("*.py")):
        spec = importlib.util.spec_from_file_location(f"content_{file.stem}", file)
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        langs[file.stem] = Lang(file.stem, module)
    if "en" not in langs:
        raise ContentError("en.py is missing")
    unknown = set(langs) - set(ORDER)
    if unknown:
        raise ContentError(f"add {sorted(unknown)} to ORDER in build.py")
    return {code: langs[code] for code in ORDER if code in langs}


def compare(ref, own, where, problems):
    """The translation must have the same shape, tokens and placeholders as English."""
    if type(ref) is not type(own):
        problems.append(f"{where}: expected {type(ref).__name__}, found {type(own).__name__}")
    elif isinstance(ref, dict):
        problems += [f"{where}.{k}: missing" for k in ref if k not in own]
        problems += [f"{where}.{k}: unknown key" for k in own if k not in ref]
        for k in ref:
            if k in own:
                compare(ref[k], own[k], f"{where}.{k}", problems)
    elif isinstance(ref, list):
        if len(ref) != len(own):
            problems.append(f"{where}: expected {len(ref)} items, found {len(own)}")
        for i, (a, b) in enumerate(zip(ref, own)):
            compare(a, b, f"{where}[{i}]", problems)
    elif isinstance(ref, str):
        if ref.strip() and not own.strip():
            problems.append(f"{where}: empty")
        for rx in (TOKEN, re.compile(r"(?<!\{)\{(\w+)\}(?!\})")):
            a, b = set(rx.findall(ref)), set(rx.findall(own))
            if a != b:
                problems.append(f"{where}: placeholders differ, expected {sorted(a)}, found {sorted(b)}")


class Balance(HTMLParser):
    VOID = {"meta", "link", "img", "br", "input", "hr", "source"}

    def __init__(self):
        super().__init__()
        self.stack, self.errors = [], []

    def handle_starttag(self, tag, attrs):
        if tag not in self.VOID:
            self.stack.append((tag, self.getpos()[0]))

    def handle_startendtag(self, tag, attrs):
        pass

    def handle_endtag(self, tag):
        if self.stack and self.stack[-1][0] == tag:
            self.stack.pop()
        else:
            self.errors.append(f"line {self.getpos()[0]}: unexpected </{tag}>, open: {self.stack[-1:]}")


def check_html(name, text, problems):
    parser = Balance()
    parser.feed(text)
    if parser.errors or parser.stack:
        problems.append(f"{name}: unbalanced HTML, {(parser.errors or parser.stack)[0]}")
    if TOKEN.search(text):
        problems.append(f"{name}: unknown token {TOKEN.search(text).group(0)}")


# ---------------------------------------------------------------- shared parts

class Site:
    def __init__(self, langs):
        self.langs = langs
        self.en = langs["en"]

    def fill(self, L, text):
        def sub(m):
            key = m.group(1)
            if key == "email":
                return f'<a href="mailto:{EMAIL}" dir="ltr">{EMAIL}</a>'
            if key == "store_button":
                return self.store_button(L)
            if key.startswith("url:"):
                page = key[4:]
                if L.has(page):
                    return L.path(page)
            return m.group(0)
        return TOKEN.sub(sub, text)

    def store_button(self, L):
        note = L.ui["app_language_note"]
        after = f'\n<p class="fine">{note}</p>' if note else ""
        return f'<p><a class="btn" href="{STORE}">{L.ui["get_store_long"]}</a></p>{after}'

    def page_data(self, L, page):
        if page == "guides":
            return {**HUB[L.code], "date": HUB_DATE}
        if page in L.articles:
            a = L.articles[page]
            return {"title": f"{a.title} | Stilltide", "description": a.description, "h1": e(a.h1), "date": a.updated}
        return L.english_only[page] if page in L.english_only else L.pages[page]

    def languages(self, page):
        """The languages that have this page."""
        return [l for l in self.langs.values() if l.has(page)]

    def alternates(self, page):
        """[(hreflang, url)] for a page that exists in more than one language."""
        if len(self.languages(page)) < 2 or page in self.en.english_only:
            return []
        rows = [(l.meta["hreflang"], SITE + l.path(page)) for l in self.languages(page)]
        return rows + [("x-default", SITE + self.en.path(page))]

    def menu_items(self, page, current):
        items = []
        for l in self.langs.values():
            target = "home" if page in self.en.english_only or not l.has(page) else page
            here = ' aria-current="true"' if l is current else ""
            items.append(f'<a href="{l.path(target)}" lang="{l.meta["lang"]}" hreflang="{l.meta["hreflang"]}"'
                         f'{here}>{l.meta["name"]}</a>')
        return items

    def head(self, L, page, og_title, og_type="website", graph=None):
        p = self.page_data(L, page)
        url = SITE + L.path(page)
        title, desc = e(p["title"]), e(p["description"])
        font = "rubik-hebrew.woff2" if L.rtl else "bricolage.woff2"
        alt = "".join(f'<link rel="alternate" hreflang="{h}" href="{u}">\n' for h, u in self.alternates(page))
        locales = f'<meta property="og:locale" content="{L.meta["og_locale"]}">'
        if alt:
            locales += "".join(f'<meta property="og:locale:alternate" content="{l.meta["og_locale"]}">'
                               for l in self.languages(page) if l is not L)
        ld = ""
        if graph:
            data = json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False,
                              separators=(",", ":")).replace("</", "<\\/")
            ld = f'<script type="application/ld+json">{data}</script>\n'
        rtl = ' dir="rtl"' if L.rtl else ""
        return f'''<!DOCTYPE html>
<html lang="{L.meta["lang"]}"{rtl}>
<head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{url}">
{alt}<meta property="og:type" content="{og_type}"><meta property="og:site_name" content="Stilltide"><meta property="og:url" content="{url}">
{locales}
<meta property="og:title" content="{e(og_title)}"><meta property="og:description" content="{desc}">
<meta property="og:image" content="{SITE}/og.jpg"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta property="og:image:alt" content="{e(L.ui["og_image_alt"])}">
<meta name="twitter:card" content="summary_large_image">
<meta name="apple-itunes-app" content="app-id={APP_ID}">
<meta name="theme-color" content="#0A0F1E">
<link rel="icon" type="image/png" href="/favicon.png"><link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="preload" href="/{font}" as="font" type="font/woff2" crossorigin><link rel="stylesheet" href="/style.css">
{ld}</head>
'''

    def header(self, L, page):
        ui, home = L.ui, L.path("home")
        if page == "home":
            links = [("#how", ui["how"]), ("#guides", ui["guides"]), ("#questions", ui["questions"]),
                     (L.path("test"), ui["test"])]
        else:
            links = [(home, ui["home"]), (L.path("guides"), ui["guides"]), (L.path("test"), ui["test"])]
        nav = "".join(f'<a class="plain" href="{u}"{self.here(L, page, u)}>{t}</a>' for u, t in links)
        lang = ""
        if len(self.langs) > 1:
            items = "".join(f"<li>{a}</li>" for a in self.menu_items(page, L))
            lang = (f'<details class="lang"><summary><span class="sr">{ui["language"]}: </span>'
                    f'<span class="long">{L.meta["name"]}</span><span class="short" aria-hidden="true">{L.code.upper()}</span>'
                    f'</summary><ul>{items}</ul></details>')
        cls = "top" if page == "home" else "top legal-top"
        return f'''<body>
<a class="skip" href="#main">{ui["skip"]}</a>
<header class="{cls}"><div class="wrap">
  <a class="brand" href="{home}"><img src="/logo.png" alt="" width="36" height="36">Stilltide</a>
  <nav aria-label="{e(ui["nav_main"])}">{nav}{lang}<a class="btn small" href="{STORE}">{ui["get_app"]}</a></nav>
</div></header>
'''

    def here(self, L, page, url):
        return ' aria-current="page"' if L.path(page) == url else ""

    def footer(self, L, page, scripts=()):
        ui = L.ui
        links = [(L.path("test"), L.pages["test"]["h1"])]
        links += [(L.path(g), L.pages[g]["h1"]) for g in GUIDES]
        links += [(L.path("guides"), art.WORDS[L.code]["all"])]
        links += [(L.path("about"), ui["about"]), (L.path("privacy"), ui["privacy"]),
                  (L.path("terms"), ui["terms"]), (L.path("support"), ui["support"])]
        nav = "".join(f'<a href="{u}"{self.here(L, page, u)}>{t}</a>' for u, t in links)
        lang = ""
        if len(self.langs) > 1:
            lang = f'\n  <nav class="langs" aria-label="{e(ui["language"])}">{"".join(self.menu_items(page, L))}</nav>'
            scripts = ("menu.js", *scripts)
        js = "".join(f'<script src="/{s}" defer></script>\n' for s in scripts)
        return f'''
<footer><div class="wrap">
  <span>© 2026 Shakamize LTD</span>
  <nav aria-label="{e(ui["nav_footer"])}">{nav}</nav>{lang}
</div></footer>
{js}</body>
</html>
'''

    # ------------------------------------------------------------ structured data

    ORG = {"@type": "Organization", "@id": f"{SITE}/#org", "name": "Shakamize LTD", "url": f"{SITE}/",
           "logo": f"{SITE}/logo.png", "email": EMAIL}
    ORG_REF = {"@id": f"{SITE}/#org"}

    def crumbs(self, L, page):
        inside = page in GUIDES or page in L.articles
        return {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Stilltide", "item": SITE + L.path("home")},
            *([{"@type": "ListItem", "position": 2, "name": HUB[L.code]["h1"], "item": SITE + L.path("guides")}] if inside else []),
            {"@type": "ListItem", "position": 3 if inside else 2, "name": html.unescape(self.page_data(L, page)["h1"]), "item": SITE + L.path(page)}]}

    # ------------------------------------------------------------ pages

    def home(self, L):
        p, ui = L.pages["home"], L.ui
        url = SITE + L.path("home")
        if L.code == "en":
            site = {"@type": "WebSite", "@id": f"{SITE}/#website", "url": url, "name": "Stilltide",
                    "inLanguage": "en", "publisher": self.ORG_REF}
        else:
            site = {"@type": "WebPage", "@id": f"{url}#page", "url": url, "name": p["title"],
                    "description": p["description"], "inLanguage": L.meta["lang"],
                    "isPartOf": {"@id": f"{SITE}/#website"}, "about": {"@id": f"{SITE}/#app"}}
        app = {"@type": "MobileApplication", "@id": f"{SITE}/#app", "name": "Stilltide", "url": f"{SITE}/",
               "operatingSystem": "iOS 16 or later", "applicationCategory": "HealthApplication", "inLanguage": "en",
               "description": p["app_description"], "image": f"{SITE}/logo.png",
               "screenshot": [f"{SITE}/screen-{s}.webp" for s in ("proof", "test", "shields", "train", "home")],
               "installUrl": STORE, "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"},
               "publisher": self.ORG_REF}

        shots = ["test", "shields", "train", "proof"]
        steps = "\n".join(f'''        <li data-screen="/screen-{s}.webp" data-alt="{e(st["alt"])}">
          <h3>{st["title"]}</h3>
          <p>{st["text"]}</p>
          <img class="shot" src="/screen-{s}.webp" alt="" loading="lazy" width="900" height="1951">
        </li>''' for s, st in zip(shots, p["steps"]))
        tick = ('<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true">'
                '<path d="M5 12l4.5 4.5L19 7"/></svg>')
        quiet = "\n".join(f'        <li>{tick}<span>{q["title"]}<small>{q["text"]}</small></span></li>' for q in p["private"])
        guides = "\n".join(f'      <li><a href="{L.path(g)}">{L.pages[g]["h1"]}</a><p>{L.pages[g]["sub"]}</p></li>' for g in GUIDES)
        faq = "\n".join(f'      <details><summary>{q["q"]}</summary><p>{q["a"]}</p></details>' for q in p["faq"])
        bars = "".join(f'<div{" class=" + chr(34) + "now" + chr(34) if m == 35 else ""} style="--h:{h}%"><span>{m}</span></div>'
                       for m, h in zip((75, 60, 50, 35, 25, 20, 15, 10), ("100", "80", "66.6", "46.6", "33.3", "26.6", "20", "13.3")))
        moon = (lambda x: f"{1 - x:g}") if L.rtl else (lambda x: f"{x:g}")
        note = f' {ui["app_language_note"]}' if ui["app_language_note"] else ""

        return self.head(L, "home", p["og_title"], graph=[self.ORG, site, app]) + self.header(L, "home") + f'''
<main id="main">
<section class="hero" aria-labelledby="hero-h">
  <canvas data-tide data-horizon="0.76" data-moon="{moon(0.6)}" data-moonup="90" aria-hidden="true"></canvas>
  <div class="wrap">
    <div>
      <h1 id="hero-h">{p["h1"]}</h1>
      <p class="lede">{p["lede"]}</p>
      <div class="ctas"><a class="btn" href="{STORE}">{ui["get_store"]}</a><a class="alt" href="{L.path("test")}">{p["hero_test_link"]}</a></div>
      <p class="meta">{p["hero_meta"]}{note}</p>
    </div>
    <figure class="shown"><div class="phone"><img src="/screen-proof.webp" alt="{e(p["hero_alt"])}" width="900" height="1951" fetchpriority="high"></div><figcaption>{p["hero_caption"]}</figcaption></figure>
  </div>
</section>

<section class="how" id="how" aria-labelledby="how-h">
  <div class="wrap">
    <h2 id="how-h">{p["how_h"]}</h2>
    <p class="intro">{p["how_intro"]}</p>
    <div class="how-grid">
      <div class="stick"><div class="phone"><img src="/screen-test.webp" alt="{e(p["steps"][0]["alt"])}" width="900" height="1951" loading="lazy"></div></div>
      <ol class="steps">
{steps}
      </ol>
    </div>
  </div>
</section>

<section class="stair" aria-labelledby="stair-h">
  <div class="wrap stair-row">
    <div>
      <h2 class="section-h" id="stair-h">{p["stair_h"]}</h2>
      <p>{p["stair_text"]}</p>
    </div>
    <div>
      <div class="bars" role="img" aria-label="{e(p["stair_aria"])}">
        {bars}
      </div>
      <div class="bars-caption"><span>{p["stair_first"]}</span><span>{p["stair_unit"]}</span><span>{p["stair_last"]}</span></div>
    </div>
  </div>
</section>

<section aria-labelledby="quiet-h">
  <div class="wrap">
    <div class="quiet">
      <h2 class="section-h" id="quiet-h">{p["private_h"]}</h2>
      <ul>
{quiet}
      </ul>
    </div>
  </div>
</section>

<section class="guides" id="guides" aria-labelledby="guides-h">
  <div class="wrap">
    <h2 class="section-h" id="guides-h">{ui["guides"]}</h2>
    <ul>
{guides}
    </ul>
    <p class="all"><a href="{L.path("guides")}">{art.WORDS[L.code]["all"]}</a></p>
  </div>
</section>

<section class="faq" id="questions" aria-labelledby="faq-h">
  <div class="wrap faq-grid">
    <h2 class="section-h" id="faq-h">{ui["questions"]}</h2>
    <div>
{faq}
    </div>
  </div>
</section>

<section class="still" aria-labelledby="still-h">
  <canvas data-tide data-horizon="0.68" data-moon="0.5" data-moonup="60" data-bias="0.15" aria-hidden="true"></canvas>
  <div class="inner">
    <h2 id="still-h">{p["still_h"]}</h2>
    <p>{p["still_text"]}</p>
    <a class="btn" href="{STORE}">{ui["get_store_long"]}</a>
  </div>
</section>
</main>
''' + self.footer(L, "home", ["tide.js"])

    def date_line(self, L, p):
        when = f'<time datetime="{p["date"]}">{p["date_text"]}</time>'
        return L.ui["updated"].replace("{date}", when)

    def keep_reading(self, L, page):
        items = [g for g in GUIDES if g != page]
        if page != "test":
            items.append("test")
        items = [i for i in NEXT.get(page, []) if L.has(i)] + items
        return self.reading_list(L, items)

    def reading_list(self, L, items):
        links = "".join(f'<li><a href="{L.path(i)}">{L.label(i)[0]}</a></li>' for i in items)
        return (f'<h2>{L.ui["keep_reading"]}</h2>\n<ul>{links}</ul>\n'
                f'<p><a href="{L.path("guides")}">{art.WORDS[L.code]["all"]}</a></p>')

    def hub(self, L):
        t = HUB[L.code]
        url = SITE + L.path("guides")
        groups = [(name, [i for i in ids if L.has(i)]) for name, ids in zip(t["groups"], GROUPS)]
        rows = "".join(f'\n<section><h2>{e(name)}</h2><ul>' + "".join(
            f'<li><a href="{L.path(i)}">{L.label(i)[0]}</a><p>{L.label(i)[1]}</p></li>' for i in ids) + "</ul></section>" for name, ids in groups if ids)
        page = {"@type": "CollectionPage", "name": t["h1"], "url": url, "description": t["description"], "inLanguage": L.meta["lang"],
                "publisher": self.ORG_REF, "mainEntity": {"@type": "ItemList", "itemListElement": [
                    {"@type": "ListItem", "position": n, "url": SITE + L.path(i)} for n, i in enumerate((i for _, ids in groups for i in ids), 1)]}}
        return self.head(L, "guides", t["h1"], graph=[self.ORG, page, self.crumbs(L, "guides")]) + self.header(L, "guides") + f'''<main id="main" class="legal hub">
<h1>{e(t["h1"])}</h1>
<p class="updated">{e(t["sub"])}</p>{rows}
</main>''' + self.footer(L, "guides")

    def calculator(self, L):
        t = L.tools["calculator"]
        strings = json.dumps(t["strings"], ensure_ascii=False).replace("</", "<\\/")
        return f'''<section class="stage tool" id="calc" aria-label="{e(t["aria"])}" data-lang="{L.meta["lang"]}">
<form autocomplete="off">
  <div class="slide"><label for="c-hours">{e(t["daily"])}</label><output id="o-hours" for="c-hours"></output><input id="c-hours" type="range" min="15" max="720" step="15" value="240"></div>
  <div class="slide"><label for="c-age">{e(t["age"])}</label><output id="o-age" for="c-age"></output><input id="c-age" type="range" min="10" max="79" step="1" value="25"></div>
  <div class="slide"><label for="c-cut">{e(t["cut"])}</label><output id="o-cut" for="c-cut"></output><input id="c-cut" type="range" min="15" max="240" step="15" value="60"></div>
</form>
<div class="tank"><span class="water"></span><p><span class="label">{e(t["year"])}</span> <span class="big" data-out="days"></span> <span class="label">{e(t["days"])}</span></p></div>
<dl>
  <div><dt>{e(t["week"])}</dt><dd data-out="week"></dd></div>
  <div><dt>{e(t["awake"])}<small>{e(t["awake_note"])}</small></dt><dd data-out="awake"></dd></div>
  <div><dt>{e(t["life"])}<small>{e(t["life_note"])}</small></dt><dd data-out="life"></dd></div>
  <div><dt>{e(t["back"])}</dt><dd data-out="back"></dd></div>
</dl>
<p class="fine">{e(t["private"])}</p>
<noscript><p>{e(t["noscript"])}</p></noscript>
<script type="application/json">{strings}</script>
</section>'''

    def timer(self, L):
        t = L.tools["timer"]
        strings = json.dumps(t["strings"], ensure_ascii=False).replace("</", "<\\/")
        picks = "".join(f'<label><input type="radio" name="len" value="{m}"{" checked" if m == 5 else ""}><span>{m}</span></label>' for m in (2, 3, 5, 8, 10, 15, 25, 45))
        return f'''<section class="stage tool" id="timer" aria-label="{e(t["aria"])}">
<fieldset class="picks"><legend>{e(t["pick"])}</legend>{picks}</fieldset>
<div class="tank"><span class="water"></span><p><span class="big" data-out="time" role="timer">5:00</span> <span class="label" data-out="note"></span></p></div>
<div class="row"><button type="button" class="btn" data-do="start">{e(t["start"])}</button><button type="button" class="btn ghost" data-do="reset" hidden>{e(t["reset"])}</button></div>
<label class="pick"><input type="checkbox" data-in="sound" checked> {e(t["sound"])}</label>
<p class="say" role="status" aria-live="polite"></p>
<noscript><p>{e(t["noscript"])}</p></noscript>
<script type="application/json">{strings}</script>
</section>'''

    def article(self, L, page):
        a = L.articles[page]
        url = SITE + L.path(page)
        w = art.WORDS[L.code]
        body, heads = a.toc()
        t = L.tools["card"]
        note = f' {L.ui["app_language_note"]}' if L.ui["app_language_note"] else ""
        card = (f'<aside class="note card"><h2>{e(t["title"])}</h2><p>{e(t["text"])}{note}</p>'
                f'<p><a class="btn" href="{STORE}">{L.ui["get_store_long"]}</a></p></aside>')
        body = body.replace("{{app}}", card)
        kind = {"@type": "Article", "headline": a.h1, "description": a.description, "mainEntityOfPage": url, "image": f"{SITE}/og.jpg",
                "datePublished": a.published, "dateModified": a.updated, "inLanguage": L.meta["lang"],
                "author": self.ORG_REF, "publisher": self.ORG_REF}
        scripts = []
        tool = {"screen-time-calculator": self.calculator, "focus-timer": self.timer}.get(page)
        if tool:
            body = body.replace("{{tool}}", tool(L))
            scripts = [f"{page}.js"]
            kind = {"@type": "WebApplication", "name": a.h1, "url": url, "description": a.description, "applicationCategory": "UtilitiesApplication",
                    "operatingSystem": "Any", "browserRequirements": "Requires JavaScript", "isAccessibleForFree": True, "inLanguage": L.meta["lang"],
                    "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"}, "publisher": self.ORG_REF}
        body = body.replace("<table>", '<div class="scroll" tabindex="0"><table>').replace("</table>", "</table></div>")
        toc = "".join(f'<li><a href="#{i}">{x}</a></li>' for i, x in heads)
        day = f'<time datetime="{a.updated}">{art.date_text(L.code, a.updated)}</time>'
        missing = [i for i in a.related if not L.has(i)]
        if missing:
            raise ContentError(f"{L.code}/{page}: related pages missing: {missing}")
        contents = f'<details class="toc"><summary>{e(w["toc"])}</summary><ul>{toc}</ul></details>\n'
        return self.head(L, page, a.h1, "website" if tool else "article", [self.ORG, kind, self.crumbs(L, page)]) + self.header(L, page) + f'''<main id="main" class="legal">
<article>
<h1>{e(a.h1)}</h1>
<p class="updated">{e(a.sub)}<br>{e(w["by"])} <a href="{L.path("about")}">Shakamize LTD</a>. {e(w["updated"])}{"" if L.code == "he" else " "}{day}.</p>
{"" if tool else contents}{body}

{self.reading_list(L, a.related)}
</article>
</main>''' + self.footer(L, page, scripts)

    def guide(self, L, page):
        p = L.pages[page]
        url = SITE + L.path(page)
        name = html.unescape(p["h1"])
        article = {"@type": "Article", "headline": name, "description": p["description"], "mainEntityOfPage": url,
                   "image": f"{SITE}/og.jpg", "datePublished": p["published"], "dateModified": p["date"],
                   "inLanguage": L.meta["lang"], "author": self.ORG_REF, "publisher": self.ORG_REF}
        return self.head(L, page, name, "article", [self.ORG, article, self.crumbs(L, page)]) + self.header(L, page) + f'''<main id="main" class="legal">
<article>
<h1>{p["h1"]}</h1>
<p class="updated">{p["sub"]} {self.date_line(L, p)}</p>
{p["body"].strip()}

{self.keep_reading(L, page)}
</article>
</main>''' + self.footer(L, page)

    def simple(self, L, page):
        p = self.page_data(L, page)
        graph = None
        if page == "about":
            graph = [self.ORG, {"@type": "AboutPage", "url": SITE + L.path(page), "name": html.unescape(p["h1"]),
                                "description": p["description"], "inLanguage": L.meta["lang"], "about": self.ORG_REF},
                     self.crumbs(L, page)]
        sub = f'<p class="updated">{p["sub"]}</p>\n' if "sub" in p else ""
        return self.head(L, page, p["title"], graph=graph) + self.header(L, page) + f'''<main id="main" class="legal">
<h1>{p["h1"]}</h1>
{sub}{p["body"].strip()}
</main>''' + self.footer(L, page)

    def test(self, L):
        p = L.pages["test"]
        t = p["stage"]
        url = SITE + L.path("test")
        web = {"@type": "WebApplication", "@id": f"{url}#test", "name": html.unescape(p["h1"]), "url": url,
               "description": p["description"], "applicationCategory": "UtilitiesApplication", "operatingSystem": "Any",
               "browserRequirements": "Requires JavaScript", "isAccessibleForFree": True, "inLanguage": L.meta["lang"],
               "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"}, "publisher": self.ORG_REF}
        strings = json.dumps(p["strings"], ensure_ascii=False, indent=1).replace("</", "<\\/")
        left = '<svg class="arrow" viewBox="0 0 24 24" aria-hidden="true"><path d="M19 12H5M11 6l-6 6 6 6"/></svg>'
        right = left.replace("M19 12H5M11 6l-6 6 6 6", "M5 12h14M13 6l6 6-6 6")
        pause = f'<button type="button" class="quiet-btn" data-do="pause">{t["pause"]}</button>'
        stop = f'<button type="button" class="quiet-btn leave" data-do="stop">{t["stop"]}</button>'
        return self.head(L, "test", html.unescape(p["h1"]), graph=[self.ORG, web, self.crumbs(L, "test")]) + self.header(L, "test") + f'''<main id="main" class="legal test-page">
<h1>{p["h1"]}</h1>
<p class="test-lede">{p["lede"]}</p>

<section class="stage" id="stage" data-url="{url}" aria-label="{e(t["aria"])}">
<noscript><style>.scr{{display:none}}</style><p>{t["noscript"]}</p></noscript>
<div class="scr" data-screen="start">
  <p class="part">{t["part1"]}</p>
  <h2 tabindex="-1">{t["numbers_h"]}</h2>
  <p>{t["numbers_text"]}</p>
  <p class="keys">{t["numbers_keys"]}</p>
  <div class="row"><button type="button" class="btn" data-do="practise-numbers">{t["practise"]}</button><button type="button" class="btn ghost" data-do="numbers">{t["skip_practice"]}</button></div>
</div>
<div class="scr" data-screen="ready" hidden>
  <h2 tabindex="-1">{t["ready_h"]}</h2>
  <p data-out="ready"></p>
  <div class="row"><button type="button" class="btn" data-do="go">{t["go"]}</button><button type="button" class="btn ghost" data-do="again">{t["practise_again"]}</button></div>
  {stop}
</div>
<div class="scr task" data-screen="numbers" hidden>
  <p class="ask">{t["numbers_ask"]}</p>
  <button type="button" class="circle" aria-label="{e(t["circle_aria"])}"><span class="water"></span><span class="digit" aria-hidden="true"></span></button>
  <p class="hint" data-out="hint"></p>
  <p class="count"><span data-out="count"></span>{pause}</p>
</div>
<div class="scr" data-screen="arrows-intro" hidden>
  <p class="part">{t["part2"]}</p>
  <h2 tabindex="-1">{t["arrows_h"]}</h2>
  <p>{t["arrows_text"]}</p>
  <div class="arrows example" dir="ltr" role="img" aria-label="{e(t["example_aria"])}">{right}{right}{left}{right}{right}</div>
  <p class="fine">{t["example_text"]}</p>
  <p class="keys">{t["arrows_keys"]}</p>
  <div class="row"><button type="button" class="btn" data-do="practise-arrows">{t["practise"]}</button><button type="button" class="btn ghost" data-do="arrows">{t["skip_practice"]}</button></div>
  {stop}
</div>
<div class="scr task" data-screen="arrows" hidden>
  <p class="ask" tabindex="-1">{t["arrows_ask"]}</p>
  <div class="arrows" dir="ltr" data-out="arrows" aria-hidden="true">{left * 5}</div>
  <p class="hint" data-out="hint"></p>
  <p class="count"><span data-out="count"></span>{pause}</p>
  <div class="sides" dir="ltr"><button type="button" data-side="left">{left}<span>{t["left"]}</span></button><button type="button" data-side="right"><span>{t["right"]}</span>{right}</button></div>
</div>
<div class="scr" data-screen="paused" hidden>
  <h2 tabindex="-1">{t["paused_h"]}</h2>
  <p>{t["paused_text"]}</p>
  <div class="row"><button type="button" class="btn" data-do="resume">{t["resume"]}</button><button type="button" class="btn ghost" data-do="stop">{t["stop"]}</button></div>
</div>
<div class="scr" data-screen="invalid" hidden>
  <h2 tabindex="-1">{t["invalid_h"]}</h2>
  <p>{t["invalid_text"]}</p>
  <div class="row"><button type="button" class="btn" data-do="retry">{t["retry"]}</button></div>
</div>
<div class="scr result" data-screen="result" hidden>
  <div class="tank"><span class="water"></span><h2 tabindex="-1"><span class="label">{t["result_label"]}</span> <span class="big" data-out="score"></span> <span class="label">{t["result_outof"]}</span></h2></div>
  <dl>
    <div><dt>{t["focus"]}<small data-out="focus-note"></small></dt><dd data-out="focus"></dd></div>
    <div><dt>{t["impulse"]}<small data-out="impulse-note"></small></dt><dd data-out="impulse"></dd></div>
  </dl>
  <p>{t["result_text"]}</p>
  <div class="row"><button type="button" class="btn" data-do="retry">{t["retry"]}</button><button type="button" class="btn ghost" data-do="share">{t["share"]}</button></div>
  <label class="pick"><input type="checkbox" data-in="with-score"> {t["share_score"]}</label>
  <input class="copy" data-out="copy" readonly hidden aria-label="{e(t["copy_aria"])}">
</div>
<p class="say" role="status" aria-live="polite"></p>
</section>
<script type="application/json" id="test-strings">
{strings}
</script>

{p["body"].strip()}

{self.keep_reading(L, "test")}
</main>''' + self.footer(L, "test", ["attention-test.js"])

    def not_found(self):
        p = self.en.english_only["404"]
        links = "".join(f'<li><a href="{self.en.path(g)}">{self.en.pages[g]["h1"]}</a></li>' for g in GUIDES)
        langs = f'\n<p class="langs">{" ".join(self.menu_items("home", None))}</p>' if len(self.langs) > 1 else ""
        return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(p["title"])}</title>
<meta name="robots" content="noindex"><meta name="theme-color" content="#0A0F1E">
<link rel="icon" type="image/png" href="/favicon.png"><link rel="stylesheet" href="/style.css">
</head>
<body>
<main class="legal"><h1>{p["h1"]}</h1>{p["body"]}
<ul>{links}</ul>{langs}</main>
</body>
</html>
'''

    def sitemap(self):
        rows = []
        for page in [*SITEMAP[:5], "guides", *self.en.articles, *SITEMAP[5:]]:
            alt = "".join(f'<xhtml:link rel="alternate" hreflang="{h}" href="{u}"/>' for h, u in self.alternates(page))
            for L in ([self.en] if page in self.en.english_only else self.languages(page)):
                p = self.page_data(L, page)
                rows.append(f'  <url><loc>{SITE}{L.path(page)}</loc><lastmod>{p["date"]}</lastmod>{alt}</url>')
        ns = ' xmlns:xhtml="http://www.w3.org/1999/xhtml"' if len(self.langs) > 1 else ""
        return ('<?xml version="1.0" encoding="UTF-8"?>\n'
                f'<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"{ns}>\n' + "\n".join(rows) + "\n</urlset>\n")

    def build(self):
        out = {}
        for L in self.langs.values():
            for page in [*L.pages, "guides", *L.articles]:
                make = {"guides": lambda: self.hub(L), "home": lambda: self.home(L), "test": lambda: self.test(L)}.get(page)
                text = make() if make else self.article(L, page) if page in L.articles else self.guide(L, page) if page in GUIDES else self.simple(L, page)
                name = L.path(page).lstrip("/")
                if not name or name.endswith("/"):
                    name += "index.html"
                if name in out:
                    raise ContentError(f"{name}: two pages share this address")
                out[name] = self.fill(L, text)
        for page in ("privacy", "terms"):
            out[f"{page}.html"] = self.fill(self.en, self.simple(self.en, page))
        out["404.html"] = self.fill(self.en, self.not_found())
        return out


def main():
    ap = argparse.ArgumentParser(description="Build getstilltide.com")
    ap.add_argument("--check", action="store_true", help="write nothing; fail if a built file is out of date")
    ap.add_argument("--content", type=Path, default=ROOT / "scripts" / "content")
    ap.add_argument("--out", type=Path, default=ROOT)
    args = ap.parse_args()

    langs = load(args.content)
    en, problems = langs["en"], []
    for code, L in langs.items():
        if code != "en":
            compare(en.meta, L.meta, f"{code}.LANG", problems)
            compare(en.ui, L.ui, f"{code}.UI", problems)
            compare(en.pages, L.pages, f"{code}.PAGES", problems)
            if not L.ui.get("app_language_note"):
                problems.append(f"{code}.UI.app_language_note: say here that the app itself is in English")
        for page, p in L.pages.items():
            if "slug" in p and not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", p["slug"]):
                problems.append(f"{code}.PAGES.{page}.slug: use a-z, 0-9 and single hyphens only")
    if problems:
        raise ContentError("\n".join(problems))

    found, tools = art.load(list(langs))
    for code, L in langs.items():
        L.articles, L.tools = found[code], tools[code]
        compare(tools["en"], L.tools, f"{code}/_tools.json", problems)
    if problems:
        raise ContentError("\n".join(problems))

    site = Site(langs)
    files = site.build()
    for name, text in files.items():
        check_html(name, text, problems)
    if problems:
        raise ContentError("\n".join(problems))
    files["sitemap.xml"] = site.sitemap()

    changed = []
    for name, text in files.items():
        target, data = args.out / name, text.encode("utf-8")
        if not target.exists() or target.read_bytes() != data:
            changed.append(name)
            if not args.check:
                target.parent.mkdir(parents=True, exist_ok=True)
                target.write_bytes(data)
    for code in ORDER[1:]:
        for old in (args.out / code).glob("*.html"):
            if f"{code}/{old.name}" not in files:
                print(f"left over, no longer built: {code}/{old.name}")
    print(f"{len(files)} files, {len(langs)} language(s): {', '.join(langs)}. "
          f"{'Out of date' if args.check else 'Written'}: {', '.join(changed) or 'none'}")
    return 1 if args.check and changed else 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except ContentError as err:
        sys.exit(f"Content problems:\n{err}")
