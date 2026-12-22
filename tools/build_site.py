#!/usr/bin/env python3
"""Writes the live site into ../site.

The pages come from build.py. Here they get the clean addresses the site has always used
(/ar/, /ar/about/, /ar/approach/, /ar/contact/), absolute links, and what search engines and
link previews read: canonical and hreflang links, Open Graph, structured data and a sitemap.
"""
import html
import json
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import build as B  # noqa: E402
from i18n import T, LANGS  # noqa: E402

ORIGIN = 'https://eiadsoufan.netlify.app'
SITE = HERE.parent / 'site'
UPDATED = '2026-12-22'
CODES = [c for c, _, _ in LANGS]
SLUG = {'home': '', 'about': 'about/', 'approach': 'approach/', 'contact': 'contact/'}
BUILDERS = {'home': B.home, 'about': B.about, 'approach': B.approach, 'contact': B.contact}
OG_LOCALE = {'ar': 'ar_AR', 'en': 'en_US', 'ms': 'ms_MY', 'fr': 'fr_FR', 'de': 'de_DE'}

NOT_FOUND = {
    'ar': ('الصفحة غير موجودة | اياد صوفان', 'الصفحة التي تبحث عنها <span class="u">غير موجودة.</span>',
           'ربما تغيّر الرابط أو أُزيلت الصفحة. نعيدك إلى البداية.', 'العودة إلى الرئيسية'),
    'en': ('Page not found | Eiad Soufan', 'This page <span class="u">isn’t here.</span>',
           'The link may have changed, or the page was removed. We’ll take you back to the start.', 'Back to home'),
    'ms': ('Halaman tidak ditemui | Eiad Soufan', 'Halaman ini <span class="u">tiada di sini.</span>',
           'Pautan mungkin telah berubah, atau halaman telah dialih keluar. Kami bawa anda kembali ke permulaan.', 'Kembali ke laman utama'),
    'fr': ('Page introuvable | Eiad Soufan', 'Cette page <span class="u">n’existe pas.</span>',
           'Le lien a peut-être changé, ou la page a été retirée. Nous vous ramenons au début.', 'Retour à l’accueil'),
    'de': ('Seite nicht gefunden | Eiad Soufan', 'Diese Seite <span class="u">gibt es nicht.</span>',
           'Der Link hat sich vielleicht geändert, oder die Seite wurde entfernt. Wir bringen Sie zurück zum Anfang.', 'Zur Startseite'),
}


def path(lang, key):
    return f'/{lang}/{SLUG[key]}'


def x_default(key):
    return f'{ORIGIN}/' if key == 'home' else f'{ORIGIN}{path("en", key)}'


def attr(s):
    return html.escape(html.unescape(s), quote=True)


def clean(doc, lang):
    """Relative links of the generated page -> the live site's absolute, clean addresses."""
    page_re = re.compile(r'(?:\.\./)?(?:(ar|en|ms|fr|de)/)?(index|about|approach|contact)\.html(#.*)?')
    key_of = {'index': 'home', 'about': 'about', 'approach': 'approach', 'contact': 'contact'}

    def sub(m):
        name, v = m.group(1), m.group(2)
        if v.startswith(('../css/', '../js/', '../img/')):
            return f'{name}="{v[2:]}"'
        p = page_re.fullmatch(v)
        if p:
            return f'{name}="{path(p.group(1) or lang, key_of[p.group(2)])}{p.group(3) or ""}"'
        return m.group(0)

    return re.sub(r'\b(href|src)="([^"]*)"', sub, doc)


def head_extras(lang, key, title, desc, indexable=True):
    t = T[lang]
    url = f'{ORIGIN}{path(lang, key)}'
    out = []
    if indexable:
        out.append(f'<link rel="canonical" href="{url}">')
        out += [f'<link rel="alternate" hreflang="{c}" href="{ORIGIN}{path(c, key)}">' for c in CODES]
        out.append(f'<link rel="alternate" hreflang="x-default" href="{x_default(key)}">')
    else:
        out.append('<meta name="robots" content="noindex">')
    out += [
        '<link rel="icon" href="/favicon.svg" type="image/svg+xml">',
        '<link rel="apple-touch-icon" sizes="180x180" href="/apple-touch-icon.png">',
        '<link rel="manifest" href="/site.webmanifest">',
    ]
    if indexable:
        out += [
            '<meta property="og:type" content="website">',
            f'<meta property="og:site_name" content="{attr(t["full"])}">',
            f'<meta property="og:title" content="{attr(title)}">',
            f'<meta property="og:description" content="{attr(desc)}">',
            f'<meta property="og:url" content="{url}">',
            f'<meta property="og:image" content="{ORIGIN}/img/og-{lang}.jpg">',
            '<meta property="og:image:width" content="1200">',
            '<meta property="og:image:height" content="630">',
            f'<meta property="og:image:alt" content="{attr(t["full"])} — {attr(t["role"])}">',
            f'<meta property="og:locale" content="{OG_LOCALE[lang]}">',
        ]
        out += [f'<meta property="og:locale:alternate" content="{OG_LOCALE[c]}">' for c in CODES if c != lang]
        out.append('<meta name="twitter:card" content="summary_large_image">')
        ld = {
            '@context': 'https://schema.org',
            '@type': 'ProfilePage' if key in ('home', 'about') else 'WebPage',
            'url': url, 'name': html.unescape(title), 'description': html.unescape(desc), 'inLanguage': lang,
            'mainEntity': {
                '@type': 'Person', 'name': 'Eiad Soufan', 'alternateName': html.unescape(t['full']),
                'jobTitle': html.unescape(t['role']), 'url': f'{ORIGIN}/', 'image': f'{ORIGIN}/img/og-{lang}.jpg',
                'email': f'mailto:{B.EM}', 'telephone': '+60183035842',
                'address': {'@type': 'PostalAddress', 'addressLocality': 'Kuala Lumpur', 'addressCountry': 'MY'},
                'sameAs': [B.GH, B.LI, B.OR],
            },
        }
        js = json.dumps(ld, ensure_ascii=False).replace('</', '<\\/')
        out.append(f'<script type="application/ld+json">{js}</script>')
    return '\n'.join(out)


def finish(doc, lang, key, indexable=True):
    doc = clean(doc, lang)
    doc = re.sub(r'<meta name="claude:search"[^>]*>\n', '', doc)
    doc = re.sub(r'<link rel="icon" href="data:[^"]*">\n', '', doc)
    doc = re.sub(r'<link rel="alternate" hreflang="[^"]+" href="[^"]*">', '', doc)
    doc = re.sub(r'<script type="module">const h=self\.claude\?\.hot.*?</script>\n?', '', doc, flags=re.S)
    title = re.search(r'<title>(.*?)</title>', doc).group(1)
    desc = re.search(r'<meta name="description" content="([^"]*)">', doc).group(1)
    anchor = '<meta name="theme-color" content="#070b14">'
    doc = doc.replace(anchor, anchor + '\n' + head_extras(lang, key, title, desc, indexable), 1)
    doc = re.sub(r'\n{2,}(?=<link rel="preconnect")', '\n', doc)
    return doc


def not_found(lang):
    title, h1, lead, back = NOT_FOUND[lang]
    main = B.hero('404', h1, lead, f'<div class="cta hi">{B.btn(back, "index.html", True, True)}</div>')
    doc = B.page(lang, 'home', main)
    doc = re.sub(r'<title>.*?</title>', f'<title>{title}</title>', doc, count=1)
    doc = re.sub(r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{attr(re.sub("<[^>]+>", "", h1))}">', doc, count=1)
    doc = doc.replace(' aria-current="page"', '').replace('<body data-page="home">', '<body data-page="nf">')
    return finish(doc, lang, 'home', indexable=False)


def front_door():
    """Served only where the language gateway (netlify/edge-functions/locale.js) is not running."""
    links = ''.join(f'<a href="/{c}/" hreflang="{c}" lang="{c}">{n}</a>' for c, n, _ in LANGS)
    codes = json.dumps(CODES)
    return f'''<!DOCTYPE html>
<html lang="ar" dir="rtl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>اياد صوفان · Eiad Soufan</title>
<meta name="description" content="اياد صوفان · Eiad Soufan — Senior Software Engineer, Kuala Lumpur.">
<meta name="theme-color" content="#070b14">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="canonical" href="{ORIGIN}/">
{''.join(f'<link rel="alternate" hreflang="{c}" href="{ORIGIN}/{c}/">' for c in CODES)}<link rel="alternate" hreflang="x-default" href="{ORIGIN}/">
<script>(function(){{var L={codes},s=null;try{{s=(document.cookie.match(/(?:^|; )eiad_locale=([a-z]+)/)||[])[1]||localStorage.getItem('es-lang')}}catch(e){{}}if(L.indexOf(s)<0){{s=((navigator.language||'')+'').slice(0,2).toLowerCase();if(L.indexOf(s)<0)s='en'}}location.replace('/'+s+'/'+location.hash)}})()</script>
<style>body{{margin:0;min-height:100vh;display:grid;place-items:center;background:#070b14;color:#e9eef7;font:16px/1.6 system-ui,sans-serif}}nav{{display:flex;flex-wrap:wrap;gap:10px;justify-content:center;padding:24px}}a{{color:inherit;text-decoration:none;padding:12px 18px;border:1px solid rgba(233,238,247,.17);border-radius:999px}}</style>
</head>
<body><nav>{links}</nav></body>
</html>
'''


def sitemap():
    rows = []
    for key in SLUG:
        alts = ''.join(f'\n    <xhtml:link rel="alternate" hreflang="{c}" href="{ORIGIN}{path(c, key)}"/>' for c in CODES)
        alts += f'\n    <xhtml:link rel="alternate" hreflang="x-default" href="{x_default(key)}"/>'
        for c in CODES:
            rows.append(f'  <url>\n    <loc>{ORIGIN}{path(c, key)}</loc>\n    <lastmod>{UPDATED}</lastmod>{alts}\n  </url>')
    return ('<?xml version="1.0" encoding="UTF-8"?>\n'
            '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n'
            + '\n'.join(rows) + '\n</urlset>\n')


if __name__ == '__main__':
    for c in CODES:
        for key, fn in BUILDERS.items():
            out = SITE / c / SLUG[key] / 'index.html'
            out.parent.mkdir(parents=True, exist_ok=True)
            out.write_text(finish(fn(c), c, key), encoding='utf-8')
        (SITE / c / '404.html').write_text(not_found(c), encoding='utf-8')
        print(c, 'ok')
    (SITE / '404.html').write_text(not_found('en'), encoding='utf-8')
    (SITE / 'index.html').write_text(front_door(), encoding='utf-8')
    (SITE / 'sitemap.xml').write_text(sitemap(), encoding='utf-8')
    print('front door, 404 pages and sitemap ok')
