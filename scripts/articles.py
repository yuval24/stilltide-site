"""Loads and checks the articles in scripts/articles/<language>/<id>.html (same file in both sites' repos).

An article is a small file: front matter between two --- lines (plain text), then the body as simple HTML.
    slug, title, description, h1, sub, related (ids), and optionally published / updated (YYYY-MM-DD).
In the body, {{url:ID}} links to another page, {{app}} is the app card and {{tool}} the page's interactive part.
An id that exists in several languages is treated as the same page translated.
_tools.json holds the words used inside the interactive parts.
"""
import html
import json
import re
from html.parser import HTMLParser
from pathlib import Path

FOLDER = Path(__file__).resolve().parent / 'articles'
FIRST_DAY = '2026-12-26'          # default "published" date
FIELDS = ('slug', 'title', 'description', 'h1', 'sub', 'related')
TAGS = set('p h2 h3 ul ol li strong em a table thead tbody tr th td'.split())
MONTHS = {
    'en': 'January February March April May June July August September October November December',
    'es': 'enero febrero marzo abril mayo junio julio agosto septiembre octubre noviembre diciembre',
    'pt': 'janeiro fevereiro março abril maio junho julho agosto setembro outubro novembro dezembro',
    'fr': 'janvier février mars avril mai juin juillet août septembre octobre novembre décembre',
    'he': 'ינואר פברואר מרץ אפריל מאי יוני יולי אוגוסט ספטמבר אוקטובר נובמבר דצמבר',
}
WORDS = {
    'en': dict(toc='On this page', by='Published by', updated='Updated', all='All guides'),
    'es': dict(toc='En esta página', by='Publicado por', updated='Actualizado el', all='Todas las guías'),
    'pt': dict(toc='Nesta página', by='Publicado por', updated='Atualizado em', all='Todos os guias'),
    'fr': dict(toc='Sur cette page', by='Publié par', updated='Mis à jour le', all='Tous les guides'),
    'he': dict(toc='בעמוד הזה', by='פורסם על ידי', updated='עודכן ב־', all='כל המדריכים'),
}


def date_text(code, day):
    y, m, d = day.split('-')
    month = MONTHS[code].split()[int(m) - 1]
    return {'en': f'{month} {int(d)}, {y}', 'es': f'{int(d)} de {month} de {y}', 'pt': f'{int(d)} de {month} de {y}',
            'fr': f'{int(d)} {month} {y}', 'he': f'{int(d)} ב{month} {y}'}[code]


class Checker(HTMLParser):
    def __init__(self):
        super().__init__()
        self.stack, self.errors = [], []

    def handle_starttag(self, tag, attrs):
        if tag not in TAGS:
            self.errors.append(f'<{tag}> is not allowed')
        for k, v in attrs:
            if (tag, k) not in {('a', 'href'), ('a', 'dir'), ('th', 'scope'), ('p', 'class')}:
                self.errors.append(f'attribute {k} on <{tag}>')
            if k == 'href' and not re.match(r'https?://|\{\{url:|tel:|#', v or ''):
                self.errors.append(f'odd link {v}')
        self.stack.append(tag)

    def handle_endtag(self, tag):
        if not self.stack or self.stack.pop() != tag:
            self.errors.append(f'unbalanced </{tag}> at line {self.getpos()[0]}')


class Article:
    def __init__(self, code, file):
        self.code, self.id = code, file.stem
        _, front, body = file.read_text(encoding='utf-8').replace('\r\n', '\n').split('---\n', 2)
        meta = dict(x.split(':', 1) for x in front.strip().split('\n'))
        self.meta = {k.strip(): v.strip() for k, v in meta.items()}
        self.body = body.strip()
        self.problems = [f'missing {f}' for f in FIELDS if not self.meta.get(f)]
        for f in FIELDS:
            setattr(self, f, self.meta.get(f, ''))
        self.related = [x.strip() for x in self.related.split(',') if x.strip()]
        self.published = self.meta.get('published', FIRST_DAY)
        self.updated = self.meta.get('updated', self.published)
        self.check()

    def check(self):
        p = self.problems
        if not re.fullmatch(r'[a-z0-9]+(-[a-z0-9]+)*', self.slug):
            p.append('slug')
        if len(self.title) > 62:
            p.append(f'title is {len(self.title)} characters')
        if not 90 <= len(self.description) <= 160:
            p.append(f'description is {len(self.description)} characters')
        if self.body.count('{{app}}') != 1:
            p.append('needs exactly one {{app}}')
        c = Checker()
        c.feed(self.body)
        p += c.errors + (['unclosed ' + c.stack[-1]] if c.stack else [])
        if not re.findall(r'href="https?://', self.body):
            p.append('no sources')

    def toc(self):
        """Gives every h2 an id. Returns (body, [(id, heading)])."""
        items, seen = [], set()

        def add(m):
            text = re.sub(r'<[^>]+>', '', m.group(1))
            key = re.sub(r'[^a-z0-9]+', '-', html.unescape(text).lower().replace('’', '').replace("'", '')).strip('-')
            if self.code != 'en' or not key:
                key = f's{len(items) + 1}'
            while key in seen:
                key += '-2'
            seen.add(key)
            items.append((key, text))
            return f'<h2 id="{key}">{m.group(1)}</h2>'
        return re.sub(r'<h2>(.*?)</h2>', add, self.body, flags=re.S), items


def load(codes):
    """{language: {id: Article}} and {language: words for the tools}. Stops with a list if anything is wrong."""
    found, tools, problems = {}, {}, []
    for code in codes:
        found[code] = {}
        for file in sorted((FOLDER / code).glob('*.html')):
            a = Article(code, file)
            found[code][a.id] = a
            problems += [f'{code}/{a.id}: {x}' for x in a.problems]
        words = FOLDER / code / '_tools.json'
        tools[code] = json.loads(words.read_text(encoding='utf-8')) if words.exists() else {}
    for code in codes:
        problems += [f'{code}/{i}: no English version' for i in found[code] if i not in found['en']]
    if problems:
        raise SystemExit('Article problems:\n' + '\n'.join(problems))
    return found, tools
