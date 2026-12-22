#!/usr/bin/env python3
"""Builds the site: four pages in each of five languages, plus a root page that opens the right language."""
import json
import pathlib
from i18n import T, LANGS, IEEE, AJSP

OUT = pathlib.Path(__file__).resolve().parent

ICON = ("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E%3Crect x='2' y='2' width='60' height='60' rx='18' fill='%23070b14'/%3E%3Cg transform='translate(4.5 14) scale(.75)' fill='%23eeebe6'%3E%3Cpath d='M4 8h37l-6 7H15v5.5h17l-5.5 7H15V33h23l-6 7H4Z'/%3E%3Cpath d='M45 8h25l-6 7H46c-2.5 0-4 1.1-4 3.2 0 1.8 1.4 2.7 4.2 2.7h11.2c8.8 0 13.6 3.3 13.6 9.4C71 36.7 65.8 40 57.2 40H31l6-7h20.7c2.8 0 4.2-1 4.2-2.7 0-1.6-1.4-2.4-4.4-2.4H46.2c-8.4 0-13.1-3.2-13.1-9.3C33.1 12 37.4 8 45 8Z'/%3E%3C/g%3E%3C/svg%3E")
ES = ('<path d="M4 8h37l-6 7H15v5.5h17l-5.5 7H15V33h23l-6 7H4Z"/>'
      '<path d="M45 8h25l-6 7H46c-2.5 0-4 1.1-4 3.2 0 1.8 1.4 2.7 4.2 2.7h11.2c8.8 0 13.6 3.3 13.6 9.4C71 36.7 65.8 40 57.2 40H31l6-7h20.7c2.8 0 4.2-1 4.2-2.7 0-1.6-1.4-2.4-4.4-2.4H46.2c-8.4 0-13.1-3.2-13.1-9.3C33.1 12 37.4 8 45 8Z"/>')

GH = 'https://github.com/Eiad-Soufan'
LI = 'https://www.linkedin.com/in/eiad-soufan-a11914358/'
OR = 'https://orcid.org/0009-0000-5069-9954'
WA = 'https://wa.me/60183035842'
EM = 'eiad.soufan.2@gmail.com'
EXT = 'target="_blank" rel="noopener"'
IEX = '<svg class="i ex"><use href="#i-ex"/></svg>'
IAR = '<svg class="i ar"><use href="#i-ar"/></svg>'
PAGES = [('home', 'index.html'), ('approach', 'approach.html'), ('about', 'about.html'), ('contact', 'contact.html')]
FILE = dict(PAGES)

FONTS = {
    'rtl': 'family=IBM+Plex+Sans+Arabic:wght@300;400;500;600;700&amp;family=Reem+Kufi:wght@400..700',
    'ltr': 'family=IBM+Plex+Sans:wght@400;500;600;700&amp;family=Sora:wght@400..700',
}

SEARCH = {
    'home': "The home page of a {L} personal portfolio for a senior software engineer. A living field of fine lines tangles under the pointer and straightens as you scroll, followed by key figures, stacked project cards that tint the page in each brand colour, a five-step method on a thread, and a call to talk. Deep navy with one sapphire-blue accent; available in five languages.",
    'about': "The about page of a {L} personal portfolio for a senior software engineer: introduction, six areas of expertise, a career timeline that fills as you scroll, achievement cards, degrees and peer-reviewed papers. Deep navy with a sapphire-blue accent.",
    'approach': "The method page of a {L} personal portfolio: five delivery steps on a thread that is tangled ahead of the reader and straight behind, working principles and the rhythm of collaboration. Deep navy with a sapphire-blue accent.",
    'contact': "The contact page of a {L} personal portfolio: direct channels with a copy button and a three-question message composer that opens WhatsApp with the message ready. Deep navy with a sapphire-blue accent.",
}
LNAME = {'ar': 'Arabic, right-to-left', 'en': 'English', 'ms': 'Malay', 'fr': 'French', 'de': 'German'}

HOT = """<script type="module">const h=self.claude?.hot,$=i=>document.getElementById(i),v=e=>/checkbox|radio/.test(e.type)?e.checked:e.value,was={},t={},L=new Promise(r=>addEventListener('DOMContentLoaded',r)).then(()=>document.querySelectorAll('input,textarea,select').forEach(e=>{if(/^[cr]|-o/.test(e.type)||!/[^a-z](file|select-m.*|pass(wd|words?|code|phrase|port)?|pwd|[a-z]*(secret|token)|(api|private)[\\W_]*keys?|cc(n.*)?|(credit|debit)?card(n.*)?|cv[vc]|security[\\W_]*(code|num.*)|ssn|iban|pin(code)?|t?otp|(account|routing)[\\W_]*n(um(ber)?|o)|one-time)[^a-z]/i.test(['',e.type,e.id,e.name,e.autocomplete,e.ariaLabel,e.placeholder,e.labels?.[0]?.textContent,''].join().replace(/[A-Z]+/g,c=>' '+c)))was[e.id]=v(e)}));let n=0;for(const x of['keydown','pointerdown'])addEventListener(x,e=>e.isTrusted&&(n=0),true);addEventListener('input',e=>{t[e.target.id]=1;h?.snapshot(()=>({_:Object.keys(t).filter(i=>i in was&&$(i)).map(i=>[i,was[i],v($(i))]),n:n+1}))},true);h?.ready(async d=>{await L;if((n=d.n|0)<9)d._?.forEach(([i,a,b])=>{const e=$(i),c=e&&v(e);if(e&&was[i]===a&&c!==b)if(b===!!b)e.click();else if(e.value=b,e.value!==b)e.value=c;else for(const x of['input','change'])e.dispatchEvent(new Event(x,{bubbles:true}))})})</script>"""


def ex(label, href, cls=''):
    c = f' class="{cls}"' if cls else ''
    return f'<a{c} href="{href}" {EXT}>{label}{IEX}</a>'


def btn(label, href, pri=False, arrow=False, ext=False):
    e = f' {EXT}' if ext else ''
    return f'<a class="btn{" pri" if pri else ""} mag" href="{href}"{e}><span>{label}{IAR if arrow else ""}</span></a>'


def sh(eb, h2, p=''):
    pp = f'<p class="rv">{p}</p>' if p else '<span></span>'
    return f'<div class="sh"><div><p class="eb">{eb}</p><h2 class="split">{h2}</h2></div>{pp}</div>'


def hero(kick, h1, lead, extra='', cls='hero', cue=False):
    c = '<span class="cue" aria-hidden="true"></span>' if cue else ''
    return f'''<section class="{cls}" id="top">
 <canvas class="steel" aria-hidden="true"></canvas>
 <div class="hero-in"><div class="hero-t">
  <p class="kick hi">{kick}</p>
  <h1>{h1}</h1>
  <p class="lead hi">{lead}</p>
  {extra}
 </div></div>
 {c}
</section>'''


def band(eb, h2, p, buttons):
    return f'''<section class="sec"><div class="wrap"><div class="cb">
 <canvas class="steel" data-mode="band" aria-hidden="true"></canvas>
 <div><p class="eb">{eb}</p><h2 class="split">{h2}</h2><p class="rv">{p}</p></div>
 <div class="cta rv">{buttons}</div>
</div></div></section>'''


# ------------------------------------------------------------------ chrome shared by every page
def page(lang, key, main, extra_end=''):
    t = T[lang]
    d = dict((c, di) for c, _, di in LANGS)[lang]
    nav = ''.join(f'<a href="{FILE[k]}"{" aria-current=\"page\"" if k == key else ""}>{t["nav"][k]}</a>' for k, _ in PAGES)
    menu = [('home', 'index.html'), ('work', 'index.html#work'), ('approach', 'approach.html'), ('about', 'about.html'), ('contact', 'contact.html')]
    mnav = ''.join(f'<a href="{h}" style="--i:{i}"{" aria-current=\"page\"" if k == key else ""}>{t["nav"][k]}</a>' for i, (k, h) in enumerate(menu))
    cur = FILE[key]
    lang_links = ''.join(f'<a href="../{c}/{cur}" hreflang="{c}" lang="{c}" data-lang="{c}"{" aria-current=\"true\"" if c == lang else ""}>{n}<small>{c.upper()}</small></a>' for c, n, _ in LANGS)
    lang_pills = ''.join(f'<a href="../{c}/{cur}" hreflang="{c}" lang="{c}" data-lang="{c}"{" aria-current=\"true\"" if c == lang else ""}>{c.upper()}</a>' for c, n, _ in LANGS)
    alts = ''.join(f'<link rel="alternate" hreflang="{c}" href="../{c}/{cur}">' for c, _, _ in LANGS)
    js = json.dumps(t['js'], ensure_ascii=False)
    hot = HOT if key == 'contact' else ''
    return f'''<!DOCTYPE html>
<html lang="{lang}" dir="{d}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{t["titles"][key]}</title>
<meta name="claude:search" content="{SEARCH[key].format(L=LNAME[lang])}">
<meta name="description" content="{t["desc"][key]}">
<meta name="theme-color" content="#070b14">
<link rel="icon" href="{ICON}">
{alts}
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?{FONTS[d]}&amp;display=swap">
<link rel="stylesheet" href="../css/site.css">
</head>
<body data-page="{key}">
<svg width="0" height="0" style="position:absolute" aria-hidden="true">
 <symbol id="i-ar" viewBox="0 0 24 24"><path d="M19 12H5m6-6-6 6 6 6" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></symbol>
 <symbol id="i-ex" viewBox="0 0 24 24"><path d="M17 17 7 7m0 9V7h9" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></symbol>
 <symbol id="i-cp" viewBox="0 0 24 24"><g fill="none" stroke="currentColor" stroke-width="1.7" stroke-linejoin="round"><rect x="8" y="8" width="12" height="12" rx="2.5"/><path d="M16 8V6.5A2.5 2.5 0 0 0 13.5 4h-7A2.5 2.5 0 0 0 4 6.5v7A2.5 2.5 0 0 0 6.5 16H8"/></g></symbol>
 <symbol id="i-zm" viewBox="0 0 24 24"><path d="M4 9V4h5M20 15v5h-5M4 4l6 6m10 10-6-6" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"/></symbol>
 <symbol id="i-gl" viewBox="0 0 24 24"><g fill="none" stroke="currentColor" stroke-width="1.6"><circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c2.6 2.7 3.9 5.7 3.9 9s-1.3 6.3-3.9 9c-2.6-2.7-3.9-5.7-3.9-9S9.4 5.7 12 3Z"/></g></symbol>
</svg>
<a class="skip" href="#main">{t["skip"]}</a>
<div class="amb" aria-hidden="true"></div>
<div id="prog" aria-hidden="true"></div>

<header id="hd">
 <a class="brand" href="index.html" aria-label="{t["name"]}, {t["nav"]["home"]}">
  <svg id="esp" viewBox="2 6 72 36" aria-hidden="true">{ES}</svg>
  <span><b>{t["name"]}</b><small>{t["role"]}</small></span>
 </a>
 <nav id="nav" aria-label="{t["pages"]}">{nav}<i class="dot"></i></nav>
 <div class="lang" id="lg">
  <button id="lgb" type="button" aria-haspopup="true" aria-expanded="false" aria-controls="lgm" aria-label="{t["lang_label"]}"><svg class="i"><use href="#i-gl"/></svg><span>{lang.upper()}</span></button>
  <div id="lgm" aria-label="{t["lang_label"]}">{lang_links}</div>
 </div>
 <button id="mb" type="button" aria-label="{t["menu"]}" aria-expanded="false" aria-controls="mn"><i></i><i></i></button>
</header>
<div id="mn" aria-label="{t["menu"]}">{mnav}<div class="mn-lang" aria-label="{t["lang_label"]}">{lang_pills}</div><p>{t["loc"]}</p></div>

<main id="main">
{main}
</main>

<footer class="ft">
 <div class="wrap">
  <div class="ft-g">
   <div><b>{t["name"]}</b><p>{t["ft"]["blurb"]}</p></div>
   <nav aria-label="{t["ft"]["browse"]}"><small>{t["ft"]["browse"]}</small><a href="index.html#work">{t["nav"]["work"]}</a><a href="approach.html">{t["nav"]["approach"]}</a><a href="about.html">{t["nav"]["about"]}</a><a href="contact.html">{t["nav"]["contact"]}</a></nav>
   <div class="col"><small>{t["ft"]["direct"]}</small><a class="lt" href="mailto:{EM}">{EM}</a><a class="lt" href="{WA}" {EXT}>+60 18-303 5842</a><p class="tm">{t["loc"]}</p></div>
   <nav aria-label="{t["ft"]["platforms"]}"><small>{t["ft"]["platforms"]}</small><a href="{GH}" {EXT}>GitHub</a><a href="{LI}" {EXT}>LinkedIn</a><a href="{OR}" {EXT}>ORCID iD</a><a href="{WA}" {EXT}>WhatsApp</a></nav>
  </div>
  <div class="ft-b"><p>© 2026 {t["full"]}</p><a href="#top">{t["ft"]["top"]}</a></div>
 </div>
</footer>
{extra_end}
<script type="application/json" id="i18n">{js}</script>
<script src="../js/site.js"></script>
{hot}
</body>
</html>
'''


# ------------------------------------------------------------------ home
PROJ = [
    dict(c='#c9a24a', mark='lawnex-mark.webp', name='LAWNEX', hrefs=['https://lawnex.app/', 'https://play.google.com/store/apps/details?id=com.lawnex.app&amp;hl=en-US', 'https://apps.apple.com/us/app/lawnex/id6771798710'],
         st=['15,000+', '200,000+'], tags=['Django', 'React', 'Flutter', 'AI / RAG'], url='lawnex.app', img='lawnex-preview.webp', w=768, h=329),
    dict(c='#b49557', mark='syrianbar-mark.webp', name='Syrian Bar', hrefs=['https://syrianbar.org.sy/'], st=['50,000+'], tags=['React.js', 'JavaScript', 'CMS'],
         url='syrianbar.org.sy', img='syrianbar-preview.webp', w=1280, h=662),
    dict(c='#34c29a', mark='ugarix-symbol.webp', name='UGARIX', hrefs=['https://ugarix.net/'], st=[], tags=['React', 'Vite', 'i18n'], url='ugarix.net', custom=True),
    dict(c='#3d63f5', mark='yallah-mark.svg', name='Yallah Baggage', hrefs=[], st=[], tags=['Node.js', 'Vue.js', 'Flutter'], url='Yallah Baggage', img='yallah-preview.webp', w=1280, h=698),
    dict(c='#e2632a', mark='arabica-mark.webp', name='Arabica', hrefs=['https://arabicarestaurant.my/'], st=['~1,000', '10K+'], tags=['Django', 'React'], url='arabicarestaurant.my', img='arabica-preview.webp', w=1280, h=698),
]


WK = {'ar': ('المشاريع', 'السابق', 'التالي'), 'en': ('Projects', 'Previous', 'Next'), 'ms': ('Projek', 'Sebelumnya', 'Seterusnya'),
      'fr': ('Projets', 'Précédent', 'Suivant'), 'de': ('Projekte', 'Zurück', 'Weiter')}


def work(lang):
    t = T[lang]
    h, lb = t['home'], t['lb']
    label, prev, nxt = WK[lang]
    cards = segs = ''
    for k, b in enumerate(PROJ):
        p = h['projects'][k]
        name = p.get('name', b['name'])
        on = k == 0
        st = ''
        if b['st']:
            st = '<div class="pj-st">' + ''.join(f'<div><b>{n}</b><span>{l}</span></div>' for n, l in zip(b['st'], p['st'])) + '</div>'
        tags = '<ul class="tags">' + ''.join(f'<li>{x}</li>' for x in b['tags']) + '</ul>'
        links = '<div class="pj-l">' + ''.join(ex(l, hr, 'lk') for l, hr in zip(p['links'], b['hrefs'])) + '</div>' if b['hrefs'] else ''
        badge = f'<span class="bd">{p["badge"]}</span>' if p.get('badge') else ''
        if b.get('custom'):
            media, zoom, zc = f'<div class="ugx"><img src="../img/ugarix-mark.webp" alt="{lb["ugarix"]}"></div>', '', ' no-zoom'
        else:
            lazy = '' if k == 0 else ' loading="lazy"'
            media = f'<img src="../img/{b["img"]}" alt="{lb["ui"]} {name}" width="{b["w"]}" height="{b["h"]}"{lazy}>'
            zoom, zc = f'<span class="zoom"><svg class="i"><use href="#i-zm"/></svg>{lb["zoom"]}</span>', ''
        cards += (f'<article class="wk-c" tabindex="0" aria-expanded="false" aria-label="{name}" data-c="{b["c"]}" style="--c:{b["c"]}">'
                  f'<div class="wk-img{zc}">{media}{zoom}</div>'
                  f'<div class="wk-body"><div class="pj-top"><img src="../img/{b["mark"]}" alt="">{p["kind"]}{badge}</div>'
                  f'<h3>{name}</h3><p class="pj-t">{p["t"]}</p><p class="pj-d">{p["d"]}</p>{st}'
                  f'<p class="pj-r"><b>{h["contrib"]}</b>{p["r"]}</p><div class="wk-foot">{tags}{links}</div></div></article>')
        segs += f'<i style="--c:{b["c"]}"></i>'
    back = '<svg class="i ar bk"><use href="#i-ar"/></svg>'
    return f'''<div class="wkw">
 <div class="wk" role="group" aria-label="{label}">{cards}</div>
 <div class="wk-nav"><button class="wk-prev" type="button" aria-label="{prev}">{back}</button><div class="wk-seg" aria-hidden="true">{segs}</div><button class="wk-next" type="button" aria-label="{nxt}">{IAR}</button></div>
</div>'''



# ------------------------------------------------------------------ home: a small sculpture behind each number
# users (globe of dots) and data (histogram) are drawn by site.js; years and papers are drawn here
def sv_years():
    import math
    rings = ''
    for i, r in enumerate((13, 24, 35, 46, 57)):
        pts = []
        for a in range(0, 361, 10):
            t = math.radians(a)
            rr = r + 1.5 * math.sin(3 * t + i) + 1.0 * math.sin(5 * t + 2 * i)
            pts.append(f'{80 + rr * math.cos(t):.1f} {80 + rr * math.sin(t):.1f}')
        rings += f'<path class="rg" d="M{"L".join(pts)}Z" pathLength="1" style="--k:{i}"/>'
    t = math.radians(-38)
    return (f'<svg viewBox="0 0 160 160" preserveAspectRatio="xMidYMid meet" focusable="false">{rings}'
            f'</svg><svg viewBox="0 0 160 160" preserveAspectRatio="xMidYMid meet" focusable="false"><g class="rg-o"><circle cx="80" cy="80" r="69"/></g>'
            f'<circle class="rg-n" cx="{80 + 57 * math.cos(t):.1f}" cy="{80 + 57 * math.sin(t):.1f}" r="3.2"/></svg>')


def sv_papers():
    out = ''
    for i, ang in enumerate((-15, -5, 5, 15)):
        top = i == 3
        out += (f'<g class="pp" style="--k:{i};--r:{ang}deg"><path class="pp-s" d="M46 34h54l14 14v82H46Z"/><path class="pp-c" d="M100 34v14h14"/>'
                f'<path class="pp-l{" a" if top else ""}" d="M56 54h34"/><path class="pp-l" d="M56 69h48M56 79h48M56 89h38M56 104h48M56 114h28"/></g>')
    return f'<svg viewBox="0 0 160 160" preserveAspectRatio="xMidYMid meet" focusable="false">{out}</svg>'


SV = ['<div class="sv sv-u" aria-hidden="true"></div>', '<div class="sv sv-d" aria-hidden="true"></div>',
      f'<div class="sv sv-y" aria-hidden="true">{sv_years()}</div>', f'<div class="sv sv-p" aria-hidden="true">{sv_papers()}</div>']

def home(lang):
    t, h = T[lang], T[lang]['home']
    clients = [('ugarix-mark.webp', 'Ugarix', 'wd'), ('mtn-mark.webp', 'MTN Syria', ''), ('homs-mark.webp', h['homs'], ''),
               ('lawnex-mark.webp', 'LAWNEX', ''), ('berkat-mark.webp', 'Berkat Madinah', ''), ('yallah-mark.svg', 'Yallah Baggage', ''),
               ('arabica-mark.webp', 'Arabica Restaurant', ''), ('alignerr-mark.webp', 'Alignerr', '')]
    g = ''.join(f'<span class="cl"><img{" class=" + chr(34) + c + chr(34) if c else ""} src="../img/{i}" alt="">{n}</span>' for i, n, c in clients)
    en_steps = ['Frame', 'Architect', 'Prove', 'Build', 'Evolve']
    hv = ''.join(f'<li style="--i:{i}"><span class="cg" data-s="{i}" aria-hidden="true"></span><small>{e}</small><b>{a}</b><p>{b}</p></li>'
                 for i, (e, (a, b)) in enumerate(zip(en_steps, h['steps'])))
    main = hero(t['name'], h['h1'], h['lead'],
                f'''<div class="cta hi">{btn(h["b_work"], "#work", True, True)}{btn(h["b_contact"], "contact.html")}</div>
  <div class="meta hi"><span>{t["loc"]}</span><a href="{GH}" {EXT}>GitHub{IEX}</a><a href="{LI}" {EXT}>LinkedIn{IEX}</a><a href="{OR}" {EXT}>ORCID{IEX}</a></div>''', cue=True)
    nums = ['500,000+', '2,000,000+', '5+', '4']
    stats = ''.join(f'<div class="st">{SV[i]}<b class="num" data-v="{n}">{n}</b><p>{l}</p></div>' if i < 3 else
                    f'<div class="st">{SV[i]}<b class="num" data-v="{n}">{n}</b><p><a href="about.html#research">{l}</a></p></div>'
                    for i, (n, l) in enumerate(zip(nums, h['stats'])))
    main += f'''

<section class="stats" aria-label="{h["stats_label"]}"><div class="wrap">{stats}</div></section>

<section class="cli" aria-label="{h["clients"]}">
 <p>{h["clients"]}</p>
 <div class="mq"><div class="mq-t"><div class="mq-g">{g}</div><div class="mq-g" aria-hidden="true">{g}</div></div></div>
</section>

<section class="sec" id="work"><div class="wrap">
 {sh(*h["work"])}
 {work(lang)}
</div></section>

<section class="sec tight" id="how"><div class="wrap">
 {sh(*h["how"])}
 <div class="cry"><ol class="hv">{hv}</ol></div>
 <div class="tz-f"><p>{h["how_more"][0]}</p><a class="tl-link" href="approach.html">{h["how_more"][1]}{IAR}</a></div>
</div></section>

<section class="quote" aria-label="{h["quote"][0]}"><canvas class="steel" data-mode="band" aria-hidden="true"></canvas><div class="wrap">
 <p class="eb">{h["quote"][0]}</p>
 <p class="q">{h["quote"][1]}</p>
</div></section>

{band(h["band"][0], h["band"][1], h["band"][2], btn(h["band"][3], "contact.html", True, True) + btn(h["band"][4], WA, ext=True))}'''
    end = f'<div id="lb" hidden role="dialog" aria-modal="true" aria-label="{t["lb"]["label"]}"><img id="lbi" alt=""><button id="lbc" type="button" aria-label="{t["lb"]["close"]}">×</button></div>'
    return page(lang, 'home', main, end)


# ------------------------------------------------------------------ about
PUB_LINKS = [IEEE, 'https://doi.org/10.1016/j.edumed.2023.100797', 'https://doi.org/10.5339/connect.2022.spt.3', AJSP]
PUB_YEARS = ['2026', '2023', '2022', '2020']



# ------------------------------------------------------------------ about: a drawing for each capability
# Line drawings in the site's hand: every stroke draws itself in (pathLength 1), points pop, packets travel.
import math as _m
import random as _r


def _p(d, k=0, cls='d'):
    return f'<path class="{cls}" d="{d}" pathLength="1" style="--k:{k}"/>'


def _c(x, y, r, k=0, cls='p'):
    return f'<circle class="{cls}" cx="{x:g}" cy="{y:g}" r="{r:g}" style="--k:{k}"/>'


def _rr(x, y, w, h, r):
    return (f'M{x + r:g} {y:g}H{x + w - r:g}A{r:g} {r:g} 0 0 1 {x + w:g} {y + r:g}V{y + h - r:g}A{r:g} {r:g} 0 0 1 {x + w - r:g} {y + h:g}'
            f'H{x + r:g}A{r:g} {r:g} 0 0 1 {x:g} {y + h - r:g}V{y + r:g}A{r:g} {r:g} 0 0 1 {x + r:g} {y:g}Z')


def _ring(x, y, r):
    return f'M{x - r:g} {y:g}A{r:g} {r:g} 0 1 1 {x + r:g} {y:g}A{r:g} {r:g} 0 1 1 {x - r:g} {y:g}Z'


def _pk(path, dur, begin=0.0):
    return (f'<g class="pk"><circle class="pkh" r="7"/><circle class="pkc" r="2.4"/>'
            f'<animateMotion dur="{dur}s" begin="{begin}s" repeatCount="indefinite" path="{path}"/></g>')


def _svg(vb, body):
    return f'<svg viewBox="{vb}" aria-hidden="true" focusable="false">{body}</svg>'


def art_backend():
    b = ''
    for j, y in enumerate((36, 92, 148)):
        b += _p(_rr(52, y, 166, 44, 9), j)
        b += _p(f'M120 {y + 16}h78M120 {y + 28}h52', j + 1)
    links = ['M218 58H262q8 0 8 8V194', 'M218 114H246q8 0 8 8V195', 'M218 170H230q8 0 8 8V198']
    b += ''.join(_p(d, 3 + i, 'd a') for i, d in enumerate(links))
    b += _p('M226 206a44 12 0 1 1 88 0a44 12 0 1 1 -88 0Z', 5)
    b += _p('M226 206v58c0 7 19.7 12 44 12s44-5 44-12v-58', 5) + _p('M226 235c0 7 19.7 12 44 12s44-5 44-12', 6)
    b += _p('M135 192V236', 4, 'd a')
    b += _p('M135 252L76.9 294.5M135 252V300M135 252L193.1 294.5', 6)
    for j, y in enumerate((36, 92, 148)):
        b += _c(70, y + 22, 3.2, j, 'g') + _c(82, y + 22, 3.2, j + 1) + _c(94, y + 22, 3.2, j + 2)
    b += _c(135, 244, 8, 5, 'p hot')
    for i, (x, y) in enumerate(((72, 298), (135, 306), (198, 298))):
        b += _c(x, y, 6, 7 + i)
    b += _pk(links[0], 3.4) + _pk(links[1], 2.8, -1.1) + _pk(links[2], 2.3, -.4) + _pk('M135 192V244L72 298', 3.2, -1.6)
    return _svg('0 0 340 330', b)


def art_ai():
    X, N = (40, 130, 220, 310), (3, 5, 5, 2)
    Y = [[130 + (i - (n - 1) / 2) * 44 for i in range(n)] for n in N]
    edges = ''.join(f'M{X[l]} {a:g}L{X[l + 1]} {c:g}' for l in range(3) for a in Y[l] for c in Y[l + 1])
    b = f'<path class="f" d="{edges}"/>'
    routes = [[(0, 1), (1, 1), (2, 3), (3, 0)], [(0, 2), (1, 3), (2, 1), (3, 1)]]
    paths = ['M' + 'L'.join(f'{X[l]} {Y[l][i]:g}' for l, i in h) + 'L334 130' for h in routes]
    b += ''.join(_p(d, 2 + i, 'd a') for i, d in enumerate(paths))
    hot = {li for h in routes for li in h}
    for l in range(4):
        for i, y in enumerate(Y[l]):
            b += _c(X[l], y, 6.5, l * 2 + i % 2, 'p hot' if (l, i) in hot else 'p')
    b += _p('M352 112Q354 128 370 130Q354 132 352 148Q350 132 334 130Q350 128 352 112Z', 6, 'd a')
    b += _pk(paths[0], 2.6) + _pk(paths[1], 3.2, -1.3)
    return _svg('0 0 380 260', b)


def art_web():
    b = _p(_rr(18, 10, 214, 100, 9), 0) + _p('M18 28H232', 1)
    b += _p(_rr(32, 40, 92, 9, 4.5), 2, 'd a') + _p('M32 60h118M32 70h96', 3)
    b += _p(_rr(162, 40, 56, 42, 6), 3) + _p('M166 78l14-14 10 9 8-6 16 11', 4)
    b += _p(_rr(32, 86, 44, 14, 7), 4, 'd a')
    b += _p(_rr(250, 6, 66, 108, 13), 2) + _p('M272 14h22', 3)
    b += _p(_rr(260, 26, 46, 28, 5), 4, 'd a') + _p('M260 64h46M260 73h32M260 98h46', 5)
    b += _c(30, 19, 2.4, 1) + _c(40, 19, 2.4, 2) + _c(50, 19, 2.4, 3) + _c(204, 50, 3.5, 4)
    b += '<rect class="caret" x="153" y="56" width="1.6" height="8"/><circle class="rp" cx="283" cy="84" r="10"/>'
    return _svg('0 0 340 120', b)


def art_product():
    xs = (50, 130, 210, 290)
    b = _p('M18 56H322', 0)
    b += '<path class="f dash" d="M290 74C290 110 50 110 50 74"/><path class="f" d="M45 80l5-6 5 6"/>'
    for i, x in enumerate(xs):
        b += f'<circle class="lit" cx="{x}" cy="56" r="24" style="--k:{i}"/>'
    b += '<g class="run"><circle class="pkh" cx="18" cy="56" r="7"/><circle class="pkc" cx="18" cy="56" r="2.4"/></g>'
    for i, x in enumerate(xs):
        b += _c(x, 56, 15, i + 1)
    icons = ['M50 47l8 4.5v9l-8 4.5-8-4.5v-9zM42 51.5l8 4.5 8-4.5M50 56v9', 'M123 56l5 5 9-10',
             'M210 64V48M203 55l7-7 7 7', 'M279 57h5l3-7 4 13 3-6h7']
    b += ''.join(_p(d, 2 + i, 'd a' + (' keep' if i == 1 else '')) for i, d in enumerate(icons))
    return _svg('0 0 340 120', b)


def art_lead():
    road = 'M16 96C66 96 70 40 120 40S172 92 222 92S276 30 322 30'
    b = f'<path class="f wide" d="{road}"/>' + _p(road, 0, 'd a')
    b += _p('M322 23V4l15 5-15 5', 5, 'd a')
    b += ''.join(_p(f'M{x} {y - 7}l7 7-7 7-7-7z', 1 + i, 'p') for i, (x, y) in enumerate(((16, 96), (120, 40), (222, 92), (322, 30))))
    b += _pk(road, 5.2)
    return _svg('0 0 340 120', b)


def art_research():
    f = lambda x: 210 - 150 * (1 - _m.exp(-(x - 40) / 95))  # noqa: E731
    xs = list(range(40, 353, 8))
    curve = 'M' + 'L'.join(f'{x} {f(x):.1f}' for x in xs)
    band = ('M' + 'L'.join(f'{x} {f(x) - 16:.1f}' for x in xs) + 'L' + 'L'.join(f'{x} {f(x) + 16:.1f}' for x in reversed(xs)) + 'Z')
    ticks = ''.join(f'M{x} 222v5' for x in range(92, 353, 52)) + ''.join(f'M35 {y}h5' for y in range(66, 222, 52))
    b = f'<path class="f" d="{ticks}"/><path class="bd" d="{band}"/>'
    b += _p('M40 26V222H354', 0) + _p(curve, 2, 'd a')
    hx = 250
    hy = round(f(hx), 1)
    b += f'<path class="f dash" d="M{hx} {hy}V222M{hx} {hy}H40"/>'
    rnd = _r.Random(7)
    for i, x in enumerate(range(56, 345, 14)):
        b += _c(x, round(f(x) + rnd.uniform(-20, 20), 1), 2.6, i % 8, 'p s')
    b += _p(_ring(hx, hy, 9), 6, 'd a') + _c(hx, hy, 3.4, 7, 'g')
    b += _pk(curve, 4.6)
    return _svg('0 0 380 260', b)


# visual order of the bento (reading order), and where each one sits
CAP_ART = [('ai', 1, art_ai(), ' w'), ('be', 0, art_backend(), ''), ('we', 2, art_web(), ''),
           ('pr', 3, art_product(), ''), ('le', 4, art_lead(), ''), ('rs', 5, art_research(), ' w')]


def bento(caps):
    out = ''
    for i, (kid, src, svg, w) in enumerate(CAP_ART):
        ti, p, tg = caps[src]
        tags = ''.join(f'<li style="--t:{j}">{x}</li>' for j, x in enumerate(tg))
        out += (f'<article class="bx bx-{kid}{w} spot" style="--i:{i}"><span class="bx-ring" aria-hidden="true"></span>'
                f'<div class="bx-art">{svg}</div>'
                f'<div class="bx-tx"><span class="bx-n">0{i + 1}</span><h3>{ti}</h3><p>{p}</p><ul class="tags">{tags}</ul></div></article>')
    return f'<div class="bento">{out}</div>'


def about(lang):
    t, a = T[lang], T[lang]['about']
    def role(job):
        when, where, title, org, now, items = job
        nowb = f'<span class="now">{a["now"]}</span>' if now else ''
        return (f'<div class="role"><p class="when">{when}</p><p class="where">{where}</p><h3>{title}</h3>'
                f'<p class="org"><span class="lt">{org}</span>{nowb}</p><ul>{"".join(f"<li>{x}</li>" for x in items)}</ul></div>')
    chron = a['jobs'][::-1]
    climb = ''.join(f'<div class="stn{" top" if s == 2 else ""}" style="--s:{s}">{"".join(role(j) for j in st)}</div>'
                    for s, st in enumerate((chron[:1], chron[1:2], chron[2:])))
    (s1, b1, p1), (s2, b2, p2), (s3, b3, p3) = a['hl']
    # honours: each wears an emblem engraved in fine lines (drawn by site.js): a guilloche seal, a 97-tick dial, a laurel wreath
    b2c = b2.replace('97', '<span class="cu" data-to="97">97</span>', 1)
    hl = (f'<a class="hn hn-seal" href="{IEEE}" {EXT} style="--i:0"><span class="hn-em" data-em="seal" aria-hidden="true"></span>'
          f'<small><span class="lt">{s1}</span></small><b>{b1}</b><p>{p1}</p><span class="go" aria-hidden="true">{IEX}</span></a>'
          f'<div class="hn hn-dial" style="--i:1"><span class="hn-em" data-em="dial" aria-hidden="true"></span><small>{s2}</small><b class="lt">{b2c}</b><p>{p2}</p></div>'
          f'<div class="hn hn-laurel" style="--i:2"><span class="hn-em" data-em="laurel" aria-hidden="true"></span><small>{s3}</small><b>{b3}</b><p>{p3}</p></div>')
    # degrees: one line of study, oldest first; the degree in progress keeps a pulse
    degs = ''
    for k, (when, title, school, topic) in enumerate(a['degrees'][::-1]):
        tp = f'<p class="tp">{a["topic"]} <em>{topic}</em></p>' if topic else ''
        cur = ' cur' if k == len(a['degrees']) - 1 else ''
        yr, _, note = when.partition(' · ')
        nt = f'<p class="nt">{note}</p>' if note else ''
        degs += (f'<li class="ac-s{cur}" style="--k:{k}"><span class="ac-y">{yr}</span><i class="ac-n" aria-hidden="true"></i>'
                 f'<h4>{title}</h4><p class="sc">{school}</p>{nt}{tp}</li>')
    # publications: the years roll like odometers; a highlighter runs under the title you point at
    pubs = ''
    for k, ((src, title, sm), yr, href) in enumerate(zip(a['pubs'], PUB_YEARS, PUB_LINKS)):
        smh = f'<span class="sum">{sm}</span>' if sm else ''
        pubs += (f'<li class="pub" style="--k:{k}"><a href="{href}" {EXT}><span class="yr num" data-v="{yr}">{yr}</span>'
                 f'<span><em>{src}</em><b><span class="hlt">{title}</span></b>{smh}</span><span class="go" aria-hidden="true">{IEX}</span></a></li>')
    facts = ''.join(f'<div><small>{k}</small><b>{v}</b></div>' for k, v in a['facts'])
    main = hero(a['kick'], a['h1'], a['lead'], f'<div class="facts3 hi">{facts}</div>', cls='hero ph') + f'''

<section class="sec" id="craft"><div class="wrap">
 {sh(*a["craft"])}
 {bento(a["caps"])}
</div></section>

<section class="sec tight" id="journey"><div class="wrap">
 {sh(*a["journey"])}
 <div class="climb"><svg class="cl-svg" aria-hidden="true" focusable="false"></svg>{climb}</div>
</div></section>

<section class="sec tight" id="research"><div class="wrap">
 {sh(*a["research"])}
 <div class="hl">{hl}</div>
 <ol class="acad">{degs}</ol>
 <div class="sub">
  {sh(*a["pubs_h"])}
  <ul class="pubs">{pubs}</ul>
 </div>
</div></section>

{band(a["band"][0], a["band"][1], a["band"][2], btn(a["band"][3], "contact.html", True, True) + btn("LinkedIn", LI, ext=True))}'''
    return page(lang, 'about', main)



# ------------------------------------------------------------------ approach: a small story for each principle, from the wrong way to the right one
# .bf is the "before" (it fades), .af the "after" (it draws in); see the principles block in site.css
def _pp(d, k=0, cls='d af'):
    return f'<path class="{cls}" d="{d}" pathLength="1" style="--k:{k}"/>'


def _star(x, y, r, cls, k=0, extra=''):
    return (f'<g transform="translate({x:g} {y:g})"><path class="{cls}" style="--k:{k}{extra}" '
            f'd="M0 {-r:g}Q{r * .18:g} {-r * .18:g} {r:g} 0Q{r * .18:g} {r * .18:g} 0 {r:g}Q{-r * .18:g} {r * .18:g} {-r:g} 0Q{-r * .18:g} {-r * .18:g} 0 {-r:g}Z"/></g>')


def princ_systems():
    # a screen floats alone and wobbles; a system is built beneath it and it comes to rest on it
    b = _pp('M36 92H204', 0) + _pp('M50 70V92M96 70V92M144 70V92M190 70V92', 1) + _pp('M50 70H190', 2) + _pp('M120 52V70', 3, 'd a af')
    b += ''.join(f'<circle class="p af" cx="{x}" cy="70" r="4.5" style="--k:{i + 2}"/>' for i, x in enumerate((50, 96, 144, 190)))
    b += (f'<g class="scr"><path class="d" d="{_rr(86, 8, 68, 44, 6)}"/><path class="d f2" d="M96 20h30M96 29h48M96 38h38"/>'
          f'<path class="d a" d="M112 52h16"/></g>')
    return b


def princ_clarity():
    # a showy tangle with sparkles gives way to three plain steps joined by arrows
    b = ('<path class="d bf" d="M40 52C64 10 94 92 118 46S164 14 150 60 92 84 110 34 184 30 200 58 150 86 126 64"/>'
         + _star(56, 20, 6, 'sp bf') + _star(176, 24, 5, 'sp bf', 1) + _star(196, 80, 6, 'sp bf', 2) + _star(70, 84, 4.5, 'sp bf', 3))
    b += _pp(_rr(16, 36, 46, 28, 7), 0) + _pp(_rr(97, 36, 46, 28, 7), 1) + _pp(_rr(178, 36, 46, 28, 7), 2, 'd a af')
    b += _pp('M64 50H92M86 45l6 5-6 5', 1) + _pp('M145 50H173M167 45l6 5-6 5', 2)
    b += _pp('M27 50h24M108 50h24M189 50h24', 3, 'd f2 af')
    return b


def princ_ai():
    # glitter everywhere becomes one deliberate step in the work
    pts = ((26, 18), (62, 86), (92, 24), (150, 88), (182, 20), (214, 74), (40, 60), (200, 44), (128, 16))
    b = ''.join(_star(x, y, 5, 'sp bf', i, f';--dx:{120 - x}px;--dy:{60 - y}px') for i, (x, y) in enumerate(pts))
    b += _pp('M20 60H220', 0)
    b += ''.join(f'<circle class="p af" cx="{x}" cy="60" r="5" style="--k:{i + 1}"/>' for i, x in enumerate((30, 75, 165, 210)))
    b += _star(120, 60, 13, 'st af', 4)
    return b


def princ_ops():
    # a design on its own; then the loop it lives in: deploy, monitor, recover, and a pulse that keeps going round
    b = _pp(_rr(92, 31, 56, 38, 6), 0, 'd') + '<path class="d f2" d="M100 43h40M100 51h40M100 59h22"/>'
    b += _pp('M20 50a100 40 0 1 0 200 0a100 40 0 1 0 -200 0', 0, 'd a af')
    for i, (x, y, icon) in enumerate(((20, 50, 'M20 55V45M16 49l4-4 4 4'), (120, 10, 'M113 11h3l2-4 3 7 2-3h3'),
                                      (220, 50, 'M224 47a5 5 0 1 0 1 4M224 43v4h-4'))):
        b += f'<circle class="p af" cx="{x}" cy="{y}" r="9" style="--k:{i + 2}"/>' + _pp(icon, i + 3, 'd a af')
    b += '<g transform="translate(120 50)"><g class="ox"><g class="oy"><circle class="pl" r="3"/></g></g></g>'
    return b


PRINC_ART = [princ_systems(), princ_clarity(), princ_ai(), princ_ops()]

# ------------------------------------------------------------------ approach
def approach(lang):
    t, p = T[lang], T[lang]['approach']
    en_steps = ['Frame', 'Architect', 'Prove', 'Build', 'Evolve']
    steps = ''.join(f'<li class="step"><small class="en">{e}</small><h3 class="verb">{ti}</h3><p>{d}</p><ul>{"".join(f"<li>{x}</li>" for x in ul)}</ul><p class="out"><b>{p["out"]}</b>{o}</p></li>'
                    for e, (ti, d, ul, o) in zip(en_steps, p['steps']))
    princ = ''.join(f'<article class="vow" style="--i:{i}"><div class="vow-l" aria-hidden="true"><svg viewBox="0 0 240 100" focusable="false">{PRINC_ART[i]}</svg></div>'
                    f'<span class="vow-n">0{i + 1}</span><h4>{ti}</h4><p>{d}</p></article>' for i, (ti, d) in enumerate(p['princ']))
    rh = ''.join(f'<div class="gb-s" style="--i:{i}"><i class="gb-n" aria-hidden="true"></i><small>{s}</small><h4>{h}</h4><p>{d}</p></div>'
                 for i, (s, h, d) in enumerate(p['rhythm']))
    veil = ('<div class="gb-veil" aria-hidden="true"><svg viewBox="0 0 64 64" focusable="false"><path d="M32 6 56 19v26L32 58 8 45V19Z"/>'
            '<path d="M8 19l24 13 24-13M32 32v26"/></svg></div>')
    main = hero(p['kick'], p['h1'], p['lead'], f'<p class="loop hi">{p["loop"]}</p>', cls='hero ph') + f'''

<section class="sec" id="steps"><div class="wrap">
 {sh(*p["steps_h"])}
 <div class="flow"><div class="rail" aria-hidden="true"><svg id="thread"></svg></div><ol class="steps">{steps}</ol><div class="xstage" aria-hidden="true"><canvas></canvas><div class="xs-cap"><b class="xs-n">01</b><span class="xs-t"></span></div></div></div>
</div></section>

<section class="sec tight" id="principles"><div class="wrap">
 {sh(*p["princ_h"])}
 <div class="vows">{princ}</div>
</div></section>

<section class="sec tight" id="rhythm"><div class="wrap">
 {sh(*p["rhythm_h"])}
 <div class="gbox"><svg class="gb-loop" aria-hidden="true" focusable="false"></svg>{rh}{veil}</div>
</div></section>

{band(p["band"][0], p["band"][1], p["band"][2], btn(p["band"][3], "contact.html", True, True) + btn(t["nav"]["about"], "about.html"))}'''
    return page(lang, 'approach', main)


CI = {'mail': '<rect x="3" y="5" width="18" height="14" rx="3"/><path d="m4 7 8 6 8-6"/>', 'wa': '<path d="M20 11.5a8.5 8.5 0 0 1-12.4 7.6L3.5 20.5l1.3-4A8.5 8.5 0 1 1 20 11.5Z"/><path d="M9 9.2c.4 2 2.6 4.4 5.4 5.4"/>', 'li': '<rect x="3" y="3" width="18" height="18" rx="4"/><path d="M8 10.5V16M8 7.6v.1M12 16v-5.5M12 13a2.5 2.5 0 0 1 5 0v3"/>', 'gh': '<path d="m8 8-4 4 4 4M16 8l4 4-4 4M13.5 6l-3 12"/>', 'or': '<circle cx="12" cy="12" r="9"/><path d="M9 10v6M9 7.6v.1M12.5 10v6h1a3 3 0 0 0 0-6Z"/>', 'pin': '<path d="M12 21s-6.5-5.6-6.5-10.5a6.5 6.5 0 1 1 13 0C18.5 15.4 12 21 12 21Z"/><circle cx="12" cy="10.5" r="2.3"/>'}


def ci(k):
    return f'<span class="ci" aria-hidden="true"><svg viewBox="0 0 24 24">{CI[k]}</svg></span>'


# ------------------------------------------------------------------ contact
def contact(lang):
    t, c = T[lang], T[lang]['contact']
    ids = ['c-ctx', 'c-con', 'c-out']
    fields = ''.join(f'<div class="fld"><label for="{i}"><i></i><b>{l}</b><span>{h}</span></label><textarea id="{i}" rows="2" placeholder="{ph}"></textarea></div>'
                     for i, (l, h, ph) in zip(ids, c['fields']))
    ck = '<svg class="ck" viewBox="0 0 24 24"><path d="m5 12.5 4.5 4.5L19 7.5"/></svg>'
    main = hero(c['kick'], c['h1'], c['lead'], cls='hero ph sm') + f'''

<section class="sec tight" id="write"><div class="wrap ct">
 <div class="rv">
  <div class="vc"><div class="vc-card">
  <div class="vc-top"><svg class="vc-m" viewBox="2 6 72 36" aria-hidden="true">{ES}</svg><div><b>{t["name"]}</b><small>{t["role"]}</small></div></div>
  <ul class="ch">
   <li>{ci("mail")}<div><small>{c["email"]}</small><a class="lt" href="mailto:{EM}">{EM}</a></div>
    <button class="btn sm mag" type="button" data-copy="{EM}"><span><svg class="i cp"><use href="#i-cp"/></svg>{ck}<span class="lbl">{c["copy"]}</span></span></button></li>
   <li>{ci("wa")}<div><small>WhatsApp</small><a class="lt" href="{WA}" {EXT}>+60 18-303 5842</a></div></li>
   <li>{ci("li")}<div><small>LinkedIn</small><a href="{LI}" {EXT}>{c["profile"]}</a></div></li>
   <li>{ci("gh")}<div><small>GitHub</small><a class="lt" href="{GH}" {EXT}>Eiad-Soufan</a></div></li>
   <li>{ci("or")}<div><small>ORCID</small><a class="lt" href="{OR}" {EXT}>0009-0000-5069-9954</a></div></li>
  </ul>
  <p class="ct-n">{ci("pin")}<b>{t["loc"]}</b></p>
  </div></div>
 </div>
 <form class="cmp rv" id="cmp" novalidate>
  <h3>{c["cmp_h"]}</h3>
  <p>{c["cmp_p"]}</p>
  {fields}
  <div class="cmp-a">
   <a id="wa" class="btn pri mag" href="{WA}" {EXT}><span>{c["wa"]}{IAR}</span></a>
   <button id="cpm" class="btn mag" type="button"><span><svg class="i cp"><use href="#i-cp"/></svg>{ck}<span class="lbl">{c["copy_msg"]}</span></span></button>
  </div>
  <small class="n" id="cmpn">{t["js"]["note"]}</small>
 </form>
</div></section>'''
    return page(lang, 'contact', main)


# ------------------------------------------------------------------ root: open the visitor's language
def root():
    links = ''.join(f'<a href="{c}/index.html" hreflang="{c}" lang="{c}">{n}</a>' for c, n, _ in LANGS)
    codes = json.dumps([c for c, _, _ in LANGS])
    return f'''<!DOCTYPE html>
<html lang="ar" dir="rtl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>اياد صوفان · Eiad Soufan</title>
<meta name="claude:search" content="Entry page of a five-language personal portfolio for a senior software engineer. It opens the visitor's last chosen language, Arabic by default, and lists Arabic, English, Malay, French and German as links. Deep navy.">
<meta name="description" content="اياد صوفان · Eiad Soufan — Senior Software Engineer, Kuala Lumpur.">
<meta name="theme-color" content="#070b14">
<link rel="icon" href="{ICON}">
{''.join(f'<link rel="alternate" hreflang="{c}" href="{c}/index.html">' for c, _, _ in LANGS)}
<script>(function(){{var L={codes},s=null;try{{s=localStorage.getItem('es-lang')}}catch(e){{}}location.replace((L.indexOf(s)>-1?s:'ar')+'/index.html'+location.hash)}})()</script>
<style>body{{margin:0;min-height:100vh;display:grid;place-items:center;background:#070b14;color:#e9eef7;font:16px/1.6 system-ui,sans-serif}}nav{{display:flex;flex-wrap:wrap;gap:10px;justify-content:center;padding:24px}}a{{color:inherit;text-decoration:none;padding:12px 18px;border:1px solid rgba(233,238,247,.17);border-radius:999px}}</style>
</head>
<body><nav>{links}</nav></body>
</html>
'''


if __name__ == '__main__':
    for c, _, _ in LANGS:
        (OUT / c).mkdir(exist_ok=True)
        for key, fn in (('index.html', home), ('about.html', about), ('approach.html', approach), ('contact.html', contact)):
            html = fn(c)
            (OUT / c / key).write_text(html, encoding='utf-8')
        print(c, 'ok')
    (OUT / 'index.html').write_text(root(), encoding='utf-8')
    print('root ok')
