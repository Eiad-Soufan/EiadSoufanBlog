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
         st=['5,000+', '200,000+'], tags=['Django', 'React', 'Flutter', 'AI / RAG'], url='lawnex.app', img='lawnex-preview.webp', w=768, h=329),
    dict(c='#34c29a', mark='ugarix-symbol.webp', name='UGARIX', hrefs=['https://ugarix.net/'], st=[], tags=['React', 'Vite', 'i18n'], url='ugarix.net', custom=True),
    dict(c='#3d63f5', mark='yallah-mark.svg', name='Yallah Baggage', hrefs=[], st=[], tags=['Node.js', 'Vue.js', 'Flutter'], url='Yallah Baggage', img='yallah-preview.webp', w=1280, h=698),
    dict(c='#e2632a', mark='arabica-mark.webp', name='Arabica', hrefs=['https://arabicarestaurant.my/'], st=['~1,000', '10K+'], tags=['Django', 'React'], url='arabicarestaurant.my', img='arabica-preview.webp', w=1280, h=698),
    dict(c='#2fa552', mark='berkat-mark.webp', name='Berkat', hrefs=['https://dates.madinah.com.my/'], st=['120K+'], tags=['React'], url='dates.madinah.com.my', img='berkat-preview.webp', w=1280, h=698),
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


def home(lang):
    t, h = T[lang], T[lang]['home']
    clients = [('ugarix-mark.webp', 'Ugarix', 'wd'), ('mtn-mark.webp', 'MTN Syria', ''), ('homs-mark.webp', h['homs'], ''),
               ('lawnex-mark.webp', 'LAWNEX', ''), ('berkat-mark.webp', 'Berkat Madinah', ''), ('yallah-mark.svg', 'Yallah Baggage', ''),
               ('arabica-mark.webp', 'Arabica Restaurant', ''), ('alignerr-mark.webp', 'Alignerr', '')]
    g = ''.join(f'<span class="cl"><img{" class=" + chr(34) + c + chr(34) if c else ""} src="../img/{i}" alt="">{n}</span>' for i, n, c in clients)
    en_steps = ['Frame', 'Architect', 'Prove', 'Build', 'Evolve']
    hv = ''.join(f'<li><small>{e}</small><b>{a}</b><p>{b}</p></li>' for e, (a, b) in zip(en_steps, h['steps']))
    main = hero(t['name'], h['h1'], h['lead'],
                f'''<div class="cta hi">{btn(h["b_work"], "#work", True, True)}{btn(h["b_contact"], "contact.html")}</div>
  <div class="meta hi"><span>{t["loc"]}</span><a href="{GH}" {EXT}>GitHub{IEX}</a><a href="{LI}" {EXT}>LinkedIn{IEX}</a><a href="{OR}" {EXT}>ORCID{IEX}</a></div>''', cue=True)
    nums = ['500,000+', '2,000,000+', '5+', '4']
    stats = ''.join(f'<div class="st"><b class="num" data-v="{n}">{n}</b><p>{l}</p></div>' if i < 3 else
                    f'<div class="st"><b class="num" data-v="{n}">{n}</b><p><a href="about.html#research">{l}</a></p></div>'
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
 <div class="hz"><svg aria-hidden="true"></svg><ol class="hv">{hv}</ol></div>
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


def about(lang):
    t, a = T[lang], T[lang]['about']
    caps = ''.join(f'<div class="card cap spot rv" style="--d:{(i % 3) * .08:.2f}s"><h3>{ti}</h3><p>{p}</p><ul class="tags">{"".join(f"<li>{x}</li>" for x in tg)}</ul></div>'
                   for i, (ti, p, tg) in enumerate(a['caps']))
    jobs = ''
    for when, where, title, org, now, items in a['jobs']:
        nowb = f'<span class="now">{a["now"]}</span>' if now else ''
        jobs += (f'<div class="job"><div><p class="when">{when}</p><p class="where">{where}</p></div><div><h3>{title}</h3>'
                 f'<p class="org"><span class="lt">{org}</span>{nowb}</p><ul>{"".join(f"<li>{x}</li>" for x in items)}</ul></div></div>')
    (s1, b1, p1), (s2, b2, p2), (s3, b3, p3) = a['hl']
    hl = (f'<a class="card spot rv hl-f" href="{IEEE}" {EXT}><canvas class="steel" data-mode="band" aria-hidden="true"></canvas>'
          f'<small><span class="lt">{s1}</span></small><b>{b1}</b><p>{p1}</p><span class="go" aria-hidden="true">{IEX}</span></a>'
          f'<div class="card spot rv" style="--d:.08s"><small>{s2}</small><b class="lt">{b2}</b><p>{p2}</p></div>'
          f'<div class="card spot rv" style="--d:.16s"><small>{s3}</small><b>{b3}</b><p>{p3}</p></div>')
    degs = ''
    for when, title, school, topic in a['degrees']:
        tp = f'<p>{a["topic"]} <em>{topic}</em></p>' if topic else ''
        degs += f'<div><small>{when}</small><div><h4>{title}</h4><p>{school}</p>{tp}</div></div>'
    pubs = ''
    for (src, title, sm), yr, href in zip(a['pubs'], PUB_YEARS, PUB_LINKS):
        smh = f'<span class="sum">{sm}</span>' if sm else ''
        pubs += f'<li class="pub rv"><a href="{href}" {EXT}><span class="yr">{yr}</span><span><em>{src}</em><b>{title}</b>{smh}</span><span class="go" aria-hidden="true">{IEX}</span></a></li>'
    facts = ''.join(f'<div><small>{k}</small><b>{v}</b></div>' for k, v in a['facts'])
    main = hero(a['kick'], a['h1'], a['lead'], f'<div class="facts3 hi">{facts}</div>', cls='hero ph') + f'''

<section class="sec" id="craft"><div class="wrap">
 {sh(*a["craft"])}
 <div class="caps">{caps}</div>
</div></section>

<section class="sec tight" id="journey"><div class="wrap">
 {sh(*a["journey"])}
 <div class="tl"><i class="f" aria-hidden="true"></i>{jobs}</div>
</div></section>

<section class="sec tight" id="research"><div class="wrap">
 {sh(*a["research"])}
 <div class="hl">{hl}</div>
 <div class="deg rv">{degs}</div>
 <div class="sub">
  {sh(*a["pubs_h"])}
  <ul class="pubs">{pubs}</ul>
 </div>
</div></section>

{band(a["band"][0], a["band"][1], a["band"][2], btn(a["band"][3], "contact.html", True, True) + btn("LinkedIn", LI, ext=True))}'''
    return page(lang, 'about', main)


# ------------------------------------------------------------------ approach
def approach(lang):
    t, p = T[lang], T[lang]['approach']
    en_steps = ['Frame', 'Architect', 'Prove', 'Build', 'Evolve']
    steps = ''.join(f'<li class="step"><small class="en">{e}</small><h3 class="verb">{ti}</h3><p>{d}</p><ul>{"".join(f"<li>{x}</li>" for x in ul)}</ul><p class="out"><b>{p["out"]}</b>{o}</p></li>'
                    for e, (ti, d, ul, o) in zip(en_steps, p['steps']))
    princ = ''.join(f'<div class="card spot rv" style="--d:{i * .08:.2f}s"><h4>{ti}</h4><p>{d}</p></div>' for i, (ti, d) in enumerate(p['princ']))
    rh = ''.join(f'<div class="rv" style="--d:{i * .1:.1f}s"><small>{s}</small><h4>{h}</h4><p>{d}</p></div>' for i, (s, h, d) in enumerate(p['rhythm']))
    main = hero(p['kick'], p['h1'], p['lead'], f'<p class="loop hi">{p["loop"]}</p>', cls='hero ph') + f'''

<section class="sec" id="steps"><div class="wrap">
 {sh(*p["steps_h"])}
 <div class="flow"><div class="rail" aria-hidden="true"><svg id="thread"></svg></div><ol class="steps">{steps}</ol></div>
</div></section>

<section class="sec tight" id="principles"><div class="wrap">
 {sh(*p["princ_h"])}
 <div class="grid4">{princ}</div>
</div></section>

<section class="sec tight" id="rhythm"><div class="wrap">
 {sh(*p["rhythm_h"])}
 <div class="rh">{rh}</div>
</div></section>

{band(p["band"][0], p["band"][1], p["band"][2], btn(p["band"][3], "contact.html", True, True) + btn(t["nav"]["about"], "about.html"))}'''
    return page(lang, 'approach', main)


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
  <ul class="ch">
   <li><div><small>{c["email"]}</small><a class="lt" href="mailto:{EM}">{EM}</a></div>
    <button class="btn sm mag" type="button" data-copy="{EM}"><span><svg class="i cp"><use href="#i-cp"/></svg>{ck}<span class="lbl">{c["copy"]}</span></span></button></li>
   <li><div><small>WhatsApp</small><a class="lt" href="{WA}" {EXT}>+60 18-303 5842</a></div></li>
   <li><div><small>LinkedIn</small><a href="{LI}" {EXT}>{c["profile"]}</a></div></li>
   <li><div><small>GitHub</small><a class="lt" href="{GH}" {EXT}>Eiad-Soufan</a></div></li>
   <li><div><small>ORCID</small><a class="lt" href="{OR}" {EXT}>0009-0000-5069-9954</a></div></li>
  </ul>
  <p class="ct-n"><b>{t["loc"]}</b></p>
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
