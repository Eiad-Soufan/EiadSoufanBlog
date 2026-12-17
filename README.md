# Eiad Soufan — personal site

Plain HTML, CSS and JavaScript, in five languages, deployed on Netlify from `site/`.

- Arabic `/ar/` (right to left), English `/en/`, Bahasa Melayu `/ms/`, French `/fr/`, German `/de/`
- Each language has Home, About, Approach and Contact: `/ar/`, `/ar/about/`, `/ar/approach/`, `/ar/contact/`
- The front door `/` is a Netlify Edge function (`netlify/edge-functions/locale.js`): the visitor's saved
  language (cookie `eiad_locale`, set by the language switcher) wins, then the country, then the browser
  language, then English.

## Layout

```
site/                 what Netlify publishes
  css/site.css        all styles
  js/site.js          all motion and interaction (no framework, no build step)
  img/                project previews, logos, link-preview images (og-*.jpg)
  ar/ en/ ms/ fr/ de/ generated pages, one folder per language
  _redirects          old domains and old paths, localized 404 pages
tools/
  i18n.py             every word on the site, in all five languages
  build.py            the page templates
  build_site.py       writes site/<lang>/…: clean addresses, canonical and hreflang links,
                      Open Graph, structured data, sitemap.xml and the 404 pages
```

## Changing the site

Edit the copy in `tools/i18n.py` (or a template in `tools/build.py`), then regenerate the pages:

```bash
python3 tools/build_site.py
```

Styles and scripts in `site/css` and `site/js` are edited directly. Preview locally with:

```bash
python3 -m http.server 8000 --directory site
```

and open `http://localhost:8000/ar/`.

The canonical address is `https://eiadsoufan.netlify.app`. The former domains and the previous Netlify
hostname redirect to it (`site/_redirects`).
