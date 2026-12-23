#!/usr/bin/env python3
"""Rakentaa kieliversiot englanninkielisistä sivuista.

    python3 tools/build_i18n.py

Lähteenä ovat laplandwhispers.com/{index,inari/index,privacy/index}.html. Skripti lisää niihin
kielivalikon ja hreflang-linkit ja kirjoittaa käännetyt sivut kansioihin fi, ja, zh, ko ja ar.
Käännökset: tools/translations.py. Ajo pysähtyy, jos jokin teksti on kääntämättä. Skriptin voi ajaa uudelleen.
"""
import html, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from translations import KEEP, ORDER, T

ROOT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'laplandwhispers.com')
SITE = 'https://www.laplandwhispers.com'
PAGES = ('/', '/inari/', '/privacy/')
LANGS = {  # folder -> (html lang, own name, short label, og locale)
    'en': ('en', 'English', 'EN', 'en_GB'), 'fi': ('fi', 'Suomi', 'FI', 'fi_FI'),
    'ja': ('ja', '日本語', '日本語', 'ja_JP'), 'zh': ('zh-Hans', '中文', '中文', 'zh_CN'),
    'ko': ('ko', '한국어', '한국어', 'ko_KR'), 'ar': ('ar', 'العربية', 'العربية', 'ar_AR'),
}
ATTRS = ('alt', 'aria-label')
missing, used = set(), set()


def url(lang, path):
    return path if lang == 'en' else f'/{lang}{path}'


def tr(text, lang, tag=''):
    key = re.sub(r'\s+', ' ', html.unescape(text)).strip()
    if lang == 'en' or not key or key in ('\xa0',):
        return text
    for k in (f'{tag}|{key}', key):
        if k in T:
            used.add(k)
            out = html.escape(T[k][ORDER.index(lang)], quote=False)
            lead = text[:len(text) - len(text.lstrip())]
            return lead + out + text[len(text.rstrip()):]
    if key not in KEEP:
        missing.add(f'{tag}|{key}')
    return text


def menu(lang, path):
    name = {'en': 'Language'}.get(lang) or T['Language'][ORDER.index(lang)]
    items = '\n'.join(
        f'<a href="{url(l, path)}" lang="{v[0]}" hreflang="{v[0]}"{" aria-current=%strue%s" % (chr(34), chr(34)) if l == lang else ""}>{v[1]}</a>'
        for l, v in LANGS.items())
    return f'''<details class="hd-lang">
<summary aria-label="{name}: {LANGS[lang][1]}">
<svg aria-hidden="true" width="15" height="15" viewBox="0 0 16 16" fill="none" stroke="currentColor" style="flex: none"><circle cx="8" cy="8" r="6.5"></circle><path d="M1.5 8h13M8 1.5c2.2 2 2.2 11 0 13M8 1.5c-2.2 2-2.2 11 0 13"></path></svg>
<span>{LANGS[lang][2]}</span>
</summary>
<div class="langs">
{items}
</div>
</details>'''


def base(path):
    """English page with the shared parts (menu, alternates, stylesheet) brought up to date."""
    s = open(f'{ROOT}{path}index.html', encoding='utf-8').read()
    s = re.sub(r'<div class="hd-lang".*?</div>\s*</div>', '@MENU@', s, count=1, flags=re.S)
    s = re.sub(r'<details class="hd-lang".*?</details>', '@MENU@', s, count=1, flags=re.S)
    assert '@MENU@' in s, path
    s = s.replace('.hd-lang{display:none}\n', '')
    s = re.sub(r'<link rel="alternate"[^>]*>\n|<meta property="og:locale"[^>]*>\n|<link rel="stylesheet" href="/css/lang.css">\n', '', s)
    # what is sent stays in English whatever the page language
    s = re.sub(r'<option>([^<]+)</option>', r'<option value="\1">\1</option>', s)
    return s


def build(s, lang, path):
    code, _, _, locale = LANGS[lang]
    alts = ''.join(f'<link rel="alternate" hreflang="{v[0]}" href="{SITE}{url(l, path)}">\n' for l, v in LANGS.items())
    alts += f'<link rel="alternate" hreflang="x-default" href="{SITE}{path}">\n<meta property="og:locale" content="{locale}">\n'
    s = re.sub(r'(<link rel="canonical"[^>]*>\n)', lambda m: m.group(1) + alts, s, count=1)
    s = s.replace('</head>', '<link rel="stylesheet" href="/css/lang.css">\n</head>', 1)
    if lang != 'en':
        s = s.replace('<html lang="en">', f'<html lang="{code}"{" dir=%srtl%s" % (chr(34), chr(34)) if lang == "ar" else ""}>', 1)
        s = s.replace(' dir="ltr" lang="en"', '')
        s = s.replace(f'{SITE}{path}">\n<link rel="alternate"', f'{SITE}{url(lang, path)}">\n<link rel="alternate"', 1)
        s = s.replace(f'og:url" content="{SITE}{path}"', f'og:url" content="{SITE}{url(lang, path)}"', 1)
        for p in PAGES[1:]:
            s = s.replace(f'href="{p}"', f'href="{url(lang, p)}"')
        s = re.sub(r'href="/(#[^"]*)?"', lambda m: f'href="/{lang}/{m.group(1) or ""}"', s)
        s = translate(s, lang)
    return s.replace('@MENU@', menu(lang, path), 1)


def translate(s, lang):
    parts = re.split(r'(<(?:style|script)\b.*?</(?:style|script)>|<!--.*?-->|<[^>]+>)', s, flags=re.S)
    tag = ''
    for i, p in enumerate(parts):
        if i % 2 == 0:
            if p != '@MENU@' and '@MENU@' not in p:
                parts[i] = tr(p, lang, tag)
            continue
        m = re.match(r'<(\w+)', p)
        if not m or p.startswith(('<style', '<script')):
            continue
        tag = m.group(1)
        for a in ATTRS:
            p = re.sub(r'(\s%s=")([^"]*)(")' % a, lambda k: k.group(1) + tr(k.group(2), lang, a).replace('"', '&quot;') + k.group(3), p)
        if tag == 'meta' and re.search(r'(name="description"|property="og:(title|description)")', p):
            p = re.sub(r'(content=")([^"]*)(")', lambda k: k.group(1) + tr(k.group(2), lang).replace('"', '&quot;') + k.group(3), p)
        parts[i] = p
    return ''.join(parts)


for path in PAGES:
    src = base(path)
    for lang in LANGS:
        out = f'{ROOT}{url(lang, path)}index.html'
        os.makedirs(os.path.dirname(out), exist_ok=True)
        open(out, 'w', encoding='utf-8').write(build(src, lang, path))

# 404 is English; its menu leads to the front page of each language
p = f'{ROOT}/404.html'
s = open(p, encoding='utf-8').read()
s = re.sub(r'<div class="hd-lang".*?</div>\s*</div>|<details class="hd-lang".*?</details>', lambda m: menu('en', '/'), s, count=1, flags=re.S)
s = s.replace('.hd-lang{display:none}\n', '')
if '/css/lang.css' not in s:
    s = s.replace('</head>', '<link rel="stylesheet" href="/css/lang.css">\n</head>', 1)
open(p, 'w', encoding='utf-8').write(s)

with open(f'{ROOT}/sitemap.xml', 'w', encoding='utf-8') as f:
    f.write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n')
    for path in PAGES:
        links = ''.join(f'<xhtml:link rel="alternate" hreflang="{v[0]}" href="{SITE}{url(l, path)}"/>' for l, v in LANGS.items())
        for lang in LANGS:
            f.write(f'<url><loc>{SITE}{url(lang, path)}</loc>{links}</url>\n')
    f.write('</urlset>\n')

if missing:
    sys.exit('KÄÄNTÄMÄTTÄ:\n' + '\n'.join(sorted(missing)))
unused = set(T) - used
print('valmis:', len(PAGES) * len(LANGS), 'sivua', '| käyttämättä:', sorted(unused) or '-')
