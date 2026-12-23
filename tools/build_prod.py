#!/usr/bin/env python3
"""Production build of laplandwhispers.com from the concept's static render.
Run build_site.py and dc2static.py first. Output: a plain static site for Cloudflare Pages."""
import json, os, re, shutil, subprocess, sys
from PIL import Image

H = '/home/claude/work/harness'
OUT = sys.argv[1] if len(sys.argv) > 1 else '/home/claude/nettisivut/laplandwhispers.com'
SITE = 'https://www.laplandwhispers.com'
B = json.load(open(H + '/blobs.json'))
ID2KEY = {v: k for k, v in B.items()}

for d in ('assets', 'fonts', 'js', 'inari', 'privacy', 'functions/api'):
    os.makedirs(f'{OUT}/{d}', exist_ok=True)

# ---------------------------------------------------------------- images
WIDTHS = {}
for key, bid in B.items():
    src = f'{H}/_blob/{bid}.jpg'
    if not os.path.exists(src):
        continue
    im = Image.open(src).convert('RGB')
    WIDTHS[key] = [im.width]
    dst = f'{OUT}/assets/{key}.webp'
    if not os.path.exists(dst) or os.path.getmtime(dst) < os.path.getmtime(src):
        im.save(dst, 'WEBP', quality=80, method=6)
    if im.width >= 2400:
        w = 1600; small = f'{OUT}/assets/{key}-{w}.webp'
        if not os.path.exists(small) or os.path.getmtime(small) < os.path.getmtime(src):
            im.resize((w, round(im.height * w / im.width)), Image.LANCZOS).save(small, 'WEBP', quality=78, method=6)
        WIDTHS[key].insert(0, w)

# social card: the film poster, 1200 x 630
og = f'{OUT}/assets/og.jpg'
if not os.path.exists(og):
    im = Image.open(f"{H}/_blob/{B['poster']}.jpg").convert('RGB')
    w, h = im.size; th = round(w * 630 / 1200); top = (h - th) // 2
    im.crop((0, top, w, top + th)).resize((1200, 630), Image.LANCZOS).save(og, 'JPEG', quality=86, progressive=True)

# ---------------------------------------------------------------- film
FULL = f"{H}/_blob/{B['film']}.mp4"
if not os.path.exists(f'{OUT}/assets/film.mp4'):
    shutil.copyfile(FULL, f'{OUT}/assets/film.mp4')
if not os.path.exists(f'{OUT}/assets/film-loop.mp4'):
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-ss', '4.92', '-to', '110.5', '-i', FULL, '-an',
                    '-vf', 'scale=1280:720:flags=lanczos', '-c:v', 'libx264', '-preset', 'slow', '-crf', '27',
                    '-pix_fmt', 'yuv420p', '-movflags', '+faststart', f'{OUT}/assets/film-loop.mp4'], check=True)

for f in os.listdir(H + '/fonts'):
    shutil.copyfile(f'{H}/fonts/{f}', f'{OUT}/fonts/{f}')

# ---------------------------------------------------------------- shared pieces
LE = 'U+0100-02BA,U+02BD-02C5,U+02C7-02CC,U+02CE-02D7,U+02DD-02FF,U+0304,U+0308,U+0329,U+1D00-1DBF,U+1E00-1E9F,U+1EF2-1EFF,U+2020,U+20A0-20AB,U+20AD-20C0,U+2113,U+2C60-2C7F,U+A720-A7FF'
LA = 'U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+0304,U+0308,U+0329,U+2000-206F,U+20AC,U+2122,U+2191,U+2193,U+2212,U+2215,U+FEFF,U+FFFD'
FONTS = f'''@font-face{{font-family:'Newsreader';src:url('/fonts/newsreader-latin-standard-normal.woff2') format('woff2');font-weight:200 800;font-style:normal;font-display:swap;unicode-range:{LA}}}
@font-face{{font-family:'Newsreader';src:url('/fonts/newsreader-latin-ext-standard-normal.woff2') format('woff2');font-weight:200 800;font-style:normal;font-display:swap;unicode-range:{LE}}}
@font-face{{font-family:'Albert Sans';src:url('/fonts/albert-sans-latin-wght-normal.woff2') format('woff2');font-weight:100 900;font-style:normal;font-display:swap;unicode-range:{LA}}}
@font-face{{font-family:'Albert Sans';src:url('/fonts/albert-sans-latin-ext-wght-normal.woff2') format('woff2');font-weight:100 900;font-style:normal;font-display:swap;unicode-range:{LE}}}
'''
EXTRA_CSS = '''html{scroll-behavior:smooth}
@media (prefers-reduced-motion:reduce){html{scroll-behavior:auto}}
.hd-lang{display:none}
.sounding>*:not(video):not(.mute){display:none!important}
.sounding>video{object-fit:contain!important}
.mute{position:absolute;z-index:3;top:18px;inset-inline-end:var(--pad)}
.hp{position:absolute;left:-9999px;width:1px;height:1px;overflow:hidden}
.note{grid-column:1/-1;margin:0;font-size:13px;line-height:1.5;color:#a9adb3}
.status{grid-column:1/-1;margin:0;font-family:var(--voice);font-size:19px;line-height:1.5}
.status:empty{display:none}
form[aria-busy="true"] button{opacity:.6;pointer-events:none}
select option{color:#0a0f16}
.doc{max-width:42em;margin:0 auto;padding:clamp(120px,14vw,180px) var(--pad) 80px;font-family:var(--voice);font-size:19px;line-height:1.6;color:#d5d8dc}
.doc h1{margin:0 0 .6em;font-weight:300;font-size:clamp(36px,4.4vw,60px);line-height:1.05;letter-spacing:-.016em;color:#f4f5f6}
.doc h2{margin:2em 0 .4em;font-family:var(--facts);font-size:13px;font-weight:500;letter-spacing:.03em;color:var(--glow)}
.doc p,.doc ul{margin:0 0 1em}
.doc ul{padding-inline-start:1.2em}
'''
PRIVACY_LINK = '<a href="/privacy/" style="padding: 12px 0">Privacy</a>\n</footer>'


def head(title, desc, path, preload=''):
    url = SITE + path
    ld = {"@context": "https://schema.org", "@type": "Organization", "name": "Lapland Whispers", "url": SITE + "/",
          "email": "bookings@laplandwhispers.com", "sameAs": ["https://www.instagram.com/laplandwhispers", "https://www.youtube.com/@laplandwhispers"]}
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{url}">
<meta name="theme-color" content="#0a0f16">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Lapland Whispers">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}/assets/og.jpg">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="preload" href="/fonts/newsreader-latin-standard-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="/fonts/albert-sans-latin-wght-normal.woff2" as="font" type="font/woff2" crossorigin>
{preload}<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
'''


def images(body, first_eager=False):
    seen = [0]

    def img(m):
        key = ID2KEY[m.group(1)]; rest = m.group(2); seen[0] += 1
        ws = WIDTHS[key]
        srcset = ''
        if len(ws) > 1:
            srcset = ' srcset="/assets/%s-%d.webp %dw, /assets/%s.webp %dw" sizes="100vw"' % (key, ws[0], ws[0], key, ws[1])
        load = ' fetchpriority="high"' if (first_eager and seen[0] == 1) else ' loading="lazy" decoding="async"'
        return '<img src="/assets/%s.webp"%s%s%s>' % (key, srcset, load, rest)
    body = re.sub(r'<img src="/_blob/([0-9a-f]{32})\.jpg"([^>]*)>', img, body)
    body = re.sub(r'srcset="/_blob/([0-9a-f]{32})\.jpg"', lambda m: 'srcset="/assets/%s.webp"' % ID2KEY[m.group(1)], body)
    return body


def form(body, kind, fields, button):
    """Turns the concept's form into a working one."""
    a = body.index('<form'); b = body.index('</form>', a)
    f = body[a:b]
    f = f.replace('<form ', '<form data-enquiry="%s" method="post" action="/api/enquiry" novalidate ' % kind, 1)
    for fid, name, req in fields:
        f = re.sub(r'(<(?:input|select|textarea) id="%s")' % fid, r'\1 name="%s"%s' % (name, ' required' if req else ''), f)
    f = f.replace('<button type="button" class="btn btn-solid"', '<div class="hp" aria-hidden="true"><label>Leave this empty<input type="text" name="website" tabindex="-1" autocomplete="off"></label></div>\n'
                  '<p class="note">We use these details only to answer you. <a href="/privacy/">Privacy notice</a></p>\n'
                  '<button type="submit" class="btn btn-solid"', 1)
    f += '<p class="status" role="status" aria-live="polite"></p>\n'
    assert button in f
    return body[:a] + f + body[b:]


def page(name):
    s = open(f'{H}/{name}.html', encoding='utf-8').read()
    css = re.search(r'<style>\n:root.*?</style>', s, re.S).group(0)[7:-8]
    body = s[s.index('<body>') + 6:s.index('<script>document.addEventListener("focusin"')]
    return css, body


def finish(headhtml, css, body):
    return (headhtml + '<style>\n' + FONTS + css + EXTRA_CSS + '</style>\n</head>\n<body>\n' + body.strip()
            + '\n<script src="/js/site.js" defer></script>\n</body>\n</html>\n')


# ---------------------------------------------------------------- home
css, body = page('Main')
body = body.replace('src="/_blob/%s.mp4"' % B['film'], 'src="/assets/film-loop.mp4" data-full="/assets/film.mp4"')
body = body.replace('poster="/_blob/%s.jpg"' % B['poster'], 'poster="/assets/poster.webp"')
body = images(body)
assert '>Getting here<' in body
body = re.sub(r'<(\w+)( [^>]*)?>Getting here<', lambda m: '<%s id="getting-here"%s>Getting here<' % (m.group(1), m.group(2) or ''), body, 1)
body = body.replace('href="Inari.html"', 'href="/inari/"').replace(PRIVACY_LINK.split('\n')[1], PRIVACY_LINK)
body = form(body, 'kilpisjarvi', [('f-name', 'name', 1), ('f-email', 'email', 1), ('f-house', 'house', 0), ('f-guests', 'guests', 0), ('f-dates', 'dates', 0), ('f-country', 'country', 0)], 'Send request')
assert '/_blob/' not in body, re.findall(r'/_blob/\S+', body)[:3]
home = finish(head('Lapland Whispers – Private log villa in Kilpisjärvi, Finnish Lapland',
                   'A private log villa for six under Saana fell in Kilpisjärvi, two to two and a half hours from Tromsø, and an off-grid A-frame by a lake in Inari. No resort, no queues, no tour buses.',
                   '/', '<link rel="preload" as="image" href="/assets/poster.webp">\n'), css, body)
open(f'{OUT}/index.html', 'w', encoding='utf-8').write(home)

# ---------------------------------------------------------------- inari
css, body = page('Inari')
body = images(body, first_eager=True)
body = body.replace('href="Main.html"', 'href="/"').replace(PRIVACY_LINK.split('\n')[1], PRIVACY_LINK)
body = form(body, 'inari', [('a-name', 'name', 1), ('a-email', 'email', 1), ('a-when', 'dates', 0), ('a-people', 'guests', 0), ('a-what', 'message', 1)], 'Send proposal')
assert '/_blob/' not in body
inari = finish(head('Inari – an off-grid A-frame for projects | Lapland Whispers',
                    'An off-grid A-frame cabin alone in old forest by a lake in Inari, Finnish Lapland. Wood stove, solar power, sauna cabin on the shore. Hosted for two or three projects a year.',
                    '/inari/'), css, body)
open(f'{OUT}/inari/index.html', 'w', encoding='utf-8').write(inari)

# ---------------------------------------------------------------- privacy, 404
hdr = re.search(r'<header.*?</header>', body, re.S).group(0).replace('position: absolute', 'position: absolute').replace('href="#top"', 'href="/inari/"')
ftr = re.search(r'<footer.*?</footer>', body, re.S).group(0)
PRIV = '''<main class="doc">
<h1>Privacy notice</h1>
<p>This notice explains what happens to the details you send us through this website. Updated 23 December 2026.</p>
<h2>Who is responsible</h2>
<p>Acar Concepts Oy (business ID 3610072-4), Kouvola, Finland, operates Lapland Whispers and is the controller of your personal data. Contact: <a href="mailto:bookings@laplandwhispers.com">bookings@laplandwhispers.com</a>.</p>
<h2>What we collect and why</h2>
<p>When you send a request or a project proposal we receive what you type into the form: your name, email address, country, dates, group size and message. We also note the country the form was sent from. We use it to answer you and, if you book, to arrange your stay. The legal basis is taking steps at your request before entering into a contract.</p>
<h2>How long we keep it</h2>
<p>Requests that do not lead to a booking are deleted within 24 months. Booking records are kept for as long as Finnish accounting law requires.</p>
<h2>Who processes it</h2>
<p>The website and its form run on Cloudflare, and our email is hosted by Zoner in Finland. They process data on our behalf. Cloudflare may process data outside the EU under the EU standard contractual clauses. We do not sell your details or use them for advertising.</p>
<h2>Cookies and analytics</h2>
<p>This website sets no cookies and uses no advertising trackers.</p>
<h2>Your rights</h2>
<p>You can ask us for a copy of your data, ask us to correct or delete it, or object to its use, by writing to the address above. You may also complain to the Office of the Data Protection Ombudsman in Finland (tietosuoja.fi).</p>
</main>
'''
shell_open = '<div id="top" class="reel" style="width: 100%; background: var(--pine); color: #f4f5f6; display: block; position: relative">\n'
doc_hdr = hdr.replace('background: linear-gradient(to bottom, rgba(6,10,16,0.66) 0%, rgba(6,10,16,0.5) 45%, rgba(6,10,16,0) 100%)', 'background: none')
doc_hdr = doc_hdr.replace('href="#apply"', 'href="/#enquire"').replace('>Propose a project<', '>Request dates<')
open(f'{OUT}/privacy/index.html', 'w', encoding='utf-8').write(
    finish(head('Privacy notice | Lapland Whispers', 'How Lapland Whispers handles the details you send through this website.', '/privacy/'), css, shell_open + doc_hdr + PRIV + ftr + '\n</div>'))
NF = '''<main class="doc">
<h1>This page doesn't exist. Saana is still there.</h1>
<p><a href="/">Kilpisjärvi</a> · <a href="/inari/">Inari</a> · <a href="/#enquire">Request dates</a></p>
</main>
'''.replace(' · ', ' &nbsp; ')
open(f'{OUT}/404.html', 'w', encoding='utf-8').write(
    finish(head('Page not found | Lapland Whispers', 'This page does not exist.', '/404').replace('<link rel="canonical" href="%s/404">\n' % SITE, '<meta name="robots" content="noindex">\n'), css, shell_open + doc_hdr + NF + ftr + '\n</div>'))

# poster
Image.open(f"{H}/_blob/{B['poster']}.jpg").convert('RGB').save(f'{OUT}/assets/poster.webp', 'WEBP', quality=80, method=6)

# ---------------------------------------------------------------- site files
open(f'{OUT}/favicon.svg', 'w').write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" fill="#123026"/><path d="M8 46 22 24l8 11 7-9 19 20z" fill="#f4f5f6"/></svg>\n')
open(f'{OUT}/robots.txt', 'w').write(f'User-agent: *\nAllow: /\nSitemap: {SITE}/sitemap.xml\n')
open(f'{OUT}/sitemap.xml', 'w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
                                      + ''.join(f'<url><loc>{SITE}{p}</loc></url>\n' for p in ('/', '/inari/', '/privacy/')) + '</urlset>\n')
open(f'{OUT}/_headers', 'w').write('''https://:project.pages.dev/*
  X-Robots-Tag: noindex

/*
  X-Content-Type-Options: nosniff
  Referrer-Policy: strict-origin-when-cross-origin
  X-Frame-Options: SAMEORIGIN

/fonts/*
  Cache-Control: public, max-age=31536000, immutable

/assets/*
  Cache-Control: public, max-age=2592000
''')
open(f'{OUT}/_redirects', 'w').write('''/kilpisjarvi / 301
/saapuminen /#getting-here 301
/contact /#enquire 301
/tietosuoja /privacy/ 301
/cart / 301
/book-a-room / 301
''')
print('built', OUT)
for root, _, files in os.walk(OUT):
    for f in sorted(files):
        p = os.path.join(root, f)
        if os.path.getsize(p) > 600_000: print(' ', p[len(OUT):], os.path.getsize(p) // 1024, 'kB')
