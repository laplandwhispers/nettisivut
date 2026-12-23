#!/usr/bin/env python3
"""Builds the two Design Component pages of the Lapland Whispers concept (v3).
Plain strings only: DC holes ({{ x }}) are written literally, parameters go in via .replace()."""
import json, os, sys

OUT = '/home/claude/work/canvas/project'
FRAME_VW = sys.argv[1] if len(sys.argv) > 1 else '54'

B = {  # uploaded assets
    'film': 'a520d6d8ef64aafc59fd7e5978563366', 'poster': '2c81adfdf30090d3d89af794a4f07125',
    'd_saana': 'a8b5d47e9ea9577fba5f0d234c19c010', 'm_saana': 'ded98844045875cf629167a6ca2403c3',
    'd_moon': 'eb22e4d26c698d30da5c759fe270d26d', 'm_moon': '089243f46b8d32f8ee35ae04b3c9c231',
    'd_glow': 'a9ed8f6a06b45fb96407ecee74e631b8', 'm_glow': 'c16b24e069695b8a1d91e3488a66fe95',
    'd_saanaaurora': 'df826e86bee1cfa0df145c74ea96de5e', 'm_saanaaurora': 'd205a7092c68ff3079bef3ed2efb2839',
    'd_evening': '48b1fa40a13e1d245953261d141b0cb7', 'm_evening': '9eaf541b47897fb5c9be964384e32a6e',
    'h_aurorahouse': '56deb1c707a36282e5f65d0ee4daf0c6', 'm_aurorahouse': 'f819615d15fe5c7df7ce9cf974364868',
    'h_pillars': '8e373fa7c72f0855993482adeb0bfa97', 'm_pillars': '93146ed577b19ebc0979a819b8567790',
    'hottub': '361099120d78ef83c15bba24f5e70afc', 'loft': '5d25aff54b1c4a8da41fafd80686de43',
    'bedroom': '109e7d189f537c5409764da1c5629485', 'bath': 'f36581e4498a4ef8f3a9bdfd23096663',
    'i_drone_d': '8f83ea27324223707b1e554a88035a4f', 'i_drone_m': 'e4684f62dfb188826c75a684554a4db7',
    'i_living_d': 'f0e4026b594b79c25cfdd36546a69dfa', 'i_living_m': 'e649ebcd2a6ea34ce8c8ae22e775697b',
    'i_stove': '3b2891bb246ed0c7a620fc65355052de', 'i_loft': 'd4f4acc4eb1b0dfa6a27e09f43cc73ed',
    'i_sauna': 'd1bda7e713797f89cc947b5e67cdc4ae',
    'i_night_d': '25bd9b2cb4654ab6ca165cf59a204e32', 'i_night_m': '5877997b3a7941c883712d18741956ee',
}

LIVE = 'https://www.youtube.com/@laplandwhispers/live'
SCRIM = 'linear-gradient(to top, rgba(6,10,16,0.86) 0%, rgba(6,10,16,0.56) 34%, rgba(6,10,16,0.2) 70%, rgba(6,10,16,0) 100%)'
CAP_PAD = 'clamp(88px, 10vw, 150px) var(--pad) clamp(22px, 2.4vw, 34px)'
LABEL = 'font-size: 13px; font-weight: 500; letter-spacing: 0.03em; font-variant-numeric: tabular-nums; color: var(--glow)'
BTN = 'display: inline-flex; align-items: center; justify-content: center; gap: 10px; box-sizing: border-box; min-height: 44px; padding: 0 22px; border: 1px solid rgba(244,245,246,0.62); border-radius: 0; background: transparent; color: #f4f5f6; cursor: pointer; font-family: var(--facts); font-size: 13px; font-weight: 500; letter-spacing: 0.04em; text-decoration: none'


def lockup(size='12px', color='#ffffff'):
    """The wordmark as it stands on the film's title card: two lines of widely spaced capitals."""
    one = '<span style="margin-inline-end: -0.46em">%s</span>'
    return ('<span style="display: flex; flex-direction: column; align-items: center; font-family: var(--facts); font-size: %s; font-weight: 500; line-height: 1.6; letter-spacing: 0.46em; text-transform: uppercase; color: %s">' % (size, color)
            + one % 'Lapland' + one % 'Whispers' + '</span>')

VOICE = 'font-family: var(--voice); font-weight: 300; font-size: clamp(23px, 2.4vw, 34px); line-height: 1.18; letter-spacing: -0.008em; text-wrap: balance'
VOICE_S = 'font-family: var(--voice); font-weight: 300; font-size: clamp(22px, 2vw, 29px); line-height: 1.2; letter-spacing: -0.006em; text-wrap: balance'
FACT = 'font-size: 13px; line-height: 1.5; text-wrap: balance; color: rgba(244,245,246,0.9)'
BODY = 'font-family: var(--voice); font-size: 19px; line-height: 1.6; color: #d5d8dc'
LINE = 'rgba(244,245,246,0.26)'

HEAD = '''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>@TITLE@</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Albert+Sans:wght@400;500&family=Newsreader:opsz,wght@6..72,200..500&display=swap">
<style>
:root{color-scheme:dark;--voice:'Newsreader','Hiragino Mincho ProN','Songti SC','AppleMyungjo','Geeza Pro',Georgia,serif;--facts:'Albert Sans','Hiragino Sans','PingFang SC','Apple SD Gothic Neo','Geeza Pro',system-ui,sans-serif;--pad:clamp(20px,4.5vw,64px);--ground:#0a0f16;--pine:#123026;--glow:#e7b98b;--frame:max(min(@VW@vw,100vh),34vw)}
@media (max-width:1100px){:root{--frame:max(min(75vw,100vh),34vw)}}
@media (max-width:720px) and (max-aspect-ratio:5/6){:root{--frame:min(160vw,92vh)}}
@supports (height:1svh){@media (max-width:720px) and (max-aspect-ratio:5/6){:root{--frame:min(160vw,92svh)}}}
body{margin:0;background:var(--ground);color:#f4f5f6;font-family:var(--facts);font-optical-sizing:auto;-webkit-font-smoothing:antialiased}
h1,h2,h3{text-wrap:balance}
p{text-wrap:pretty}
a{color:inherit;text-decoration-thickness:1px;text-underline-offset:5px}
a:hover{text-decoration-thickness:2px}
button,input,select,textarea{font:inherit;color:inherit}
:focus-visible{outline:2px solid #e8782a;outline-offset:4px}
::selection{background:#e7b98b;color:#0a0f16}
.btn{transition:background-color .25s,color .25s,border-color .25s}
.btn:hover{background:#f4f5f6!important;border-color:#f4f5f6!important;color:#0a0f16!important;text-shadow:none!important}
.btn-solid:hover{background:#e7b98b!important;border-color:#e7b98b!important}
.reel{display:flex;flex-wrap:wrap}
.reel>*{position:relative;flex:0 0 100%;min-width:0;box-sizing:border-box}
.reel>.fr{height:var(--frame);margin:0;overflow:hidden;background:var(--ground)}
.reel>.half{flex:1 0 40%}
.reel>.third{flex:1 0 30%}
.reel>.half+.half,.reel>.third+.third{border-inline-start:2px solid var(--ground)}
.reel>.dock{position:fixed;z-index:60;top:14px;inset-inline-end:var(--pad);flex:none;transition:opacity .3s}
.dock .btn{-webkit-backdrop-filter:blur(10px);backdrop-filter:blur(10px)}
@media (max-aspect-ratio:3/10){.reel>.dock{display:none}}
@media (prefers-reduced-motion:reduce){.btn,.reel>.dock{transition:none}}
.fr picture,.fr img,.fr video{display:block;width:100%;height:100%}
.fr img,.fr video{object-fit:cover}
.cap{position:absolute;left:0;right:0;bottom:0;color:#fff}
.c-label{flex:0 0 150px}
.c-voice{flex:1 1 320px;max-width:22em}
.c-fact{flex:0 1 320px;margin-inline-start:auto}
.wide{display:flex}
@media (max-width:720px){.reel>.half,.reel>.third{flex-basis:100%}.reel>.half+.half,.reel>.third+.third{border-inline-start:0}.wide{display:none}.hd-cta{padding:0 14px!important}.reel>.dock{top:auto;bottom:16px}.c-label,.c-voice,.c-fact{flex:1 1 100%;margin-inline-start:0}.brk{display:none}}
@media (min-width:721px) and (min-aspect-ratio:145/100) and (max-aspect-ratio:29/10) and (prefers-reduced-motion:no-preference){.reel>.fr{position:sticky;bottom:clamp(0px,calc(100vh - var(--frame)),14vw)}}
</style>
</helmet>
<div id="top" class="reel" style="width: 100%; background: var(--ground); color: #f4f5f6">
'''

TAIL = '''
</div>
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{"$preview":{"width":1440,"height":@H@}}'>
@SCRIPT@
</script>
</body>
</html>
'''

HEADER = '''<header style="position: absolute; z-index: 3; top: 0; left: 0; right: 0; display: flex; flex-wrap: wrap; align-items: center; gap: 6px clamp(12px, 2.4vw, 34px); padding: 14px var(--pad) 72px; background: linear-gradient(to bottom, rgba(6,10,16,0.66) 0%, rgba(6,10,16,0.5) 45%, rgba(6,10,16,0) 100%); color: #ffffff; text-shadow: 0 0 18px rgba(6,10,16,0.6)">
<a href="@HOME@" aria-label="Lapland Whispers" style="margin-inline-end: auto; padding: 8px 0; text-decoration: none">''' + lockup() + '''</a>
<nav class="wide" aria-label="Sections" style="flex-wrap: wrap; gap: 0 30px; font-size: 13.5px; letter-spacing: 0.02em">
<a href="@KILP@" style="padding: 13px 0; text-decoration: none">Kilpisjärvi</a>
<a href="@INARI@" style="padding: 13px 0; text-decoration: none">Inari</a>
<a href="''' + LIVE + '''" style="padding: 13px 0; text-decoration: none">Live</a>
</nav>
<div class="hd-lang" style="position: relative">
<button type="button" onClick="{{ lu.toggle }}" aria-expanded="{{ lu.open }}" style="min-height: 44px; padding: 0 4px; display: inline-flex; align-items: center; gap: 8px; border: 0; background: none; cursor: pointer; font-size: 13px; letter-spacing: 0.02em; color: #ffffff">
<svg aria-hidden="true" width="15" height="15" viewBox="0 0 16 16" fill="none" stroke="currentColor" style="flex: none"><circle cx="8" cy="8" r="6.5"></circle><path d="M1.5 8h13M8 1.5c2.2 2 2.2 11 0 13M8 1.5c-2.2 2-2.2 11 0 13"></path></svg>
<span style="position: absolute; width: 1px; height: 1px; overflow: hidden; clip-path: inset(50%)">Language</span>
<span>{{ lu.cur }}</span>
</button>
<div role="group" aria-label="Language" style="display: {{ lu.panel }}; position: absolute; z-index: 5; top: 100%; inset-inline-end: 0; flex-direction: column; min-width: 148px; padding: 6px 0; background: var(--pine); border: 1px solid rgba(244,245,246,0.22); text-shadow: none">
<sc-for list="{{ langs }}" as="l" hint-placeholder-count="5">
<button type="button" onClick="{{ l.pick }}" aria-pressed="{{ l.pressed }}" style="min-height: 44px; padding: 0 18px; border: 0; background: none; cursor: pointer; text-align: start; font-size: 14px; color: {{ l.color }}">{{ l.label }}</button>
</sc-for>
</div>
</div>
<a class="hd-cta btn" href="@CTA@" style="''' + BTN + '''; padding: 0 18px">{{ t.cta }}</a>
</header>
'''

DOCK = '''<div class="dock" style="visibility: {{ dock.vis }}; opacity: {{ dock.o }}">
<a class="btn" href="@CTA@" style="''' + BTN + '''; padding: 0 18px; background: var(--pine); border-color: rgba(244,245,246,0.5)">{{ t.cta }}</a>
</div>
'''

FOOTER = '''<footer style="z-index: @Z@; background: var(--pine); padding: 30px var(--pad) 46px; border-top: 1px solid ''' + LINE + '''; display: flex; flex-wrap: wrap; align-items: center; gap: 6px 36px; font-size: 13px; color: #a9adb3">
<span style="margin-inline-end: auto; padding: 8px 0">''' + lockup('12px', '#f4f5f6') + '''</span>
<span>Kilpisjärvi and Inari, Finnish Lapland</span>
<a href="mailto:bookings@laplandwhispers.com" style="padding: 12px 0">bookings@laplandwhispers.com</a>
<a href="https://www.instagram.com/laplandwhispers" style="padding: 12px 0">Instagram</a>
<a href="''' + LIVE + '''" style="padding: 12px 0">Live stream</a>
</footer>
'''


def header(home, kilp, inari, cta):
    return HEADER.replace('@HOME@', home).replace('@KILP@', kilp).replace('@INARI@', inari).replace('@CTA@', cta)


def pic(desktop, mobile, alt, pos='50% 50%'):
    img = '<img src="/_blob/%s" alt="%s" style="object-position: %s">' % (B[desktop], alt, pos)
    if not mobile:
        return img
    return '<picture><source media="(max-width: 720px) and (max-aspect-ratio: 5/6)" srcSet="/_blob/%s">%s</picture>' % (B[mobile], img)


def cap_row(label, voice, fact):
    """Caption across a full frame: label | sentence | fact."""
    return ('<figcaption class="cap" style="padding: ' + CAP_PAD + '; background: ' + SCRIM + '; display: flex; flex-wrap: wrap; align-items: baseline; gap: 8px 48px">\n'
            '<span class="c-label" style="' + LABEL + '">' + label + '</span>\n'
            '<span class="c-voice" style="' + VOICE + '">' + voice + '</span>\n'
            '<span class="c-fact" style="' + FACT + '">' + fact + '</span>\n'
            '</figcaption>')


def cap_col(label, voice, fact, vlines=2, flines=1):
    """Caption inside a half or third panel. vlines/flines reserve lines so neighbours line up."""
    return ('<figcaption class="cap" style="padding: ' + CAP_PAD + '; background: ' + SCRIM + '; display: flex; flex-direction: column; gap: 8px">\n'
            '<span style="' + LABEL + '">' + label + '</span>\n'
            '<span style="max-width: 19em; min-height: %.1fem; ' % (1.2 * vlines) + VOICE_S + '">' + voice + '</span>\n'
            '<span style="min-height: %.1fem; ' % (1.5 * flines) + FACT + '">' + fact + '</span>\n'
            '</figcaption>')


def frame(cls, picture, caption, id_=''):
    return '<figure class="%s"%s style="z-index: @Z@">\n%s\n%s\n</figure>\n' % (cls, (' id="%s"' % id_) if id_ else '', picture, caption)


def spec(dt, dd, last=False):
    border = 'border-top: 1px solid ' + LINE + (('; border-bottom: 1px solid ' + LINE) if last else '')
    return ('<div style="display: flex; justify-content: space-between; align-items: baseline; gap: 24px; padding: 11px 0; ' + border + '">'
            '<dt style="font-size: 13.5px; color: #a9adb3">' + dt + '</dt>'
            '<dd style="margin: 0; text-align: end; text-wrap: balance; font-family: var(--voice); font-size: 19px">' + dd + '</dd></div>')


def field(id_, label, kind='text', auto='', options=None, wide=False):
    st = 'min-height: 44px; padding: 6px 0 8px; border: 0; border-bottom: 1px solid rgba(244,245,246,0.55); border-radius: 0; background: transparent; color: #f4f5f6; font-family: var(--voice); font-size: 19px'
    ac = (' autocomplete="%s"' % auto) if auto else ''
    if options:
        ctl = '<select id="%s" style="%s">%s</select>' % (id_, st, ''.join('<option>%s</option>' % o for o in options))
    elif kind == 'area':
        ctl = '<textarea id="%s" rows="3" style="%s; resize: vertical; line-height: 1.4"></textarea>' % (id_, st)
    else:
        ctl = '<input id="%s" type="%s"%s style="%s">' % (id_, kind, ac, st)
    col = 'grid-column: 1 / -1; ' if wide else ''
    return '<div style="%sdisplay: flex; flex-direction: column; gap: 2px"><label for="%s" style="font-size: 13px; color: #a9adb3">%s</label>%s</div>' % (col, id_, label, ctl)


SEND = '<button type="button" class="btn btn-solid" style="grid-column: 1 / -1; justify-self: start; margin-top: 6px; ' + BTN + '; min-height: 52px; padding: 0 34px; border-color: #f4f5f6; background: #f4f5f6; color: #0a0f16">@TEXT@</button>'

FOCUS_BODY = '''const t = e && e.target; if (!t || !t.closest || !t.matches || !t.matches(':focus-visible')) return;
    const fr = t.closest('.fr'); if (!fr || getComputedStyle(fr).position !== 'sticky') return;
    const reel = fr.parentElement; const rw = reel.clientWidth || 1;
    let rows = 0; let base = reel.getBoundingClientRect().top + window.scrollY; let el = fr.previousElementSibling;
    while (el) {
      if (el.classList.contains('fr')) { rows += el.offsetWidth / rw; el = el.previousElementSibling; }
      else { base = el.getBoundingClientRect().bottom + window.scrollY; break; }
    }
    const top = base + Math.floor(rows + 0.01) * fr.offsetHeight;
    if (Math.abs(window.scrollY - top) > 4) window.scrollTo(0, top);'''

LANG_JS = '''    const labels = [['en', 'EN', 'English'], ['ja', '日本語', '日本語'], ['zh', '中文', '中文'], ['ko', '한국어', '한국어'], ['ar', 'العربية', 'العربية']];
    const codes = { en: 'en', ja: 'ja', zh: 'zh-Hans', ko: 'ko', ar: 'ar' };
    let curLabel = 'EN';
    const langs = labels.map(function (row) {
      const id = row[0];
      if (cur === id) curLabel = row[1];
      return {
        label: row[2],
        pressed: cur === id ? 'true' : 'false',
        color: cur === id ? '#ffffff' : 'rgba(255,255,255,0.72)',
        pick: function () { self.setState({ lang: id, langOpen: false }); }
      };
    });
    const lu = {
      cur: curLabel,
      open: st.langOpen ? 'true' : 'false',
      panel: st.langOpen ? 'flex' : 'none',
      toggle: function () { self.setState({ langOpen: !(self.state || {}).langOpen }); }
    };'''

# ------------------------------------------------------------------ HOME
home = HEAD.replace('@TITLE@', 'Lapland Whispers home page').replace('@VW@', FRAME_VW)

home += '''
<!-- FILM -->
<section class="fr" aria-label="Film" style="z-index: @Z@">
<video ref="{{ setFilm }}" data-film="1" src="/_blob/''' + B['film'] + '''" poster="/_blob/''' + B['poster'] + '''" preload="metadata" muted="{{ filmMuted }}" loop="{{ filmMuted }}" controls="{{ filmSound }}" autoPlay="{{ filmAuto }}" playsInline="{{ yes }}" aria-label="Lapland Whispers film. Saana fell and the far north of Lapland through one year." style="object-fit: {{ filmFit }}; background: #000000"></video>
<sc-if value="{{ filmQuiet }}" hint-placeholder-val="{{ true }}">
''' + header('#top', '#house', 'Inari.dc.html', '#enquire') + '''<div class="cap" style="padding: clamp(96px, 12vw, 180px) var(--pad) clamp(26px, 3vw, 44px); background: ''' + SCRIM + '''; display: flex; flex-wrap: wrap; align-items: flex-end; justify-content: space-between; gap: 18px 64px">
<div dir="{{ dir }}" lang="{{ lang }}" style="flex: 1 1 560px; min-width: 0; display: flex; flex-direction: column; gap: 16px">
<h1 style="margin: 0; font-family: var(--voice); font-weight: 300; font-size: clamp(40px, 5.6vw, 86px); line-height: 1; letter-spacing: -0.02em">{{ t.h1 }}</h1>
<p style="margin: 0; max-width: 46ch; font-family: var(--voice); font-size: clamp(17px, 1.45vw, 21px); line-height: 1.5; color: rgba(255,255,255,0.92)">{{ t.sub }}</p>
</div>
<div style="flex: 0 1 250px; display: flex; flex-direction: column; align-items: flex-start; gap: 12px; padding-bottom: 4px">
<button type="button" class="btn" onClick="{{ toggleSound }}" style="''' + BTN + '''">
<svg aria-hidden="true" width="9" height="11" viewBox="0 0 9 11" fill="currentColor" style="flex: none"><path d="M0 0l9 5.5-9 5.5z"></path></svg>{{ t.film }}</button>
<p style="margin: 0; font-size: 13px; line-height: 1.5; color: rgba(255,255,255,0.86)">Lapland through one year. 2 min 2 s.</p>
</div>
</div>
</sc-if>
<sc-if value="{{ filmSound }}" hint-placeholder-val="{{ false }}">
<button type="button" class="btn" onClick="{{ toggleSound }}" style="position: absolute; z-index: 3; top: 18px; inset-inline-end: var(--pad); ''' + BTN + '''; padding: 0 18px; background: rgba(6,10,16,0.6)">{{ t.mute }}</button>
</sc-if>
</section>

<!-- THE QUESTION -->
<section style="z-index: @Z@; background: var(--pine); padding: clamp(72px, 7vw, 104px) var(--pad) clamp(64px, 6vw, 88px)">
<h2 style="margin: 0; font-family: var(--voice); font-weight: 250; font-size: min(92px, max(6vw, min(9.7vw, 40px))); line-height: 1; letter-spacing: -0.024em">Do you want to just visit Lapland, <br class="brk">or immerse yourself in it?</h2>
<div style="margin-top: clamp(36px, 3.8vw, 56px); margin-inline-start: auto; max-width: 800px; display: grid; grid-template-columns: repeat(auto-fit, minmax(min(280px, 100%), 1fr)); gap: 20px 48px">
<p style="margin: 0; ''' + BODY + '''">Most travellers meet Lapland in Rovaniemi or Levi: Santa Claus Village, resort streets, an aurora hunt by coach. That Lapland is real, and it is good at what it does.</p>
<p style="margin: 0; ''' + BODY + '''">Ours starts further north, where the forest gives way to open fell. One house, nobody else in it, and a day with nothing on it but the light.</p>
</div>
</section>

<!-- ONE DAY IN DECEMBER -->
'''

home += frame('fr', pic('d_saana', 'm_saana', 'Saana fell in deep blue twilight, its summit just catching pink light', '50% 60%'),
              cap_row('09:39', 'First colour on Saana. The sun itself will not rise today.', 'Saana, 1,029 m, from above the village. 14 December 2026.'))

home += frame('fr half', pic('d_moon', 'm_moon', 'A thin crescent moon in a rose and violet sky above the frozen lake and the fells'),
              cap_col('14:58', 'A thin moon over the frozen lake.', '14 December 2026.', 1, 1))
home += frame('fr half', pic('d_glow', 'm_glow', 'Saana glowing pink in the last light above the lit windows of Kilpisjärvi village'),
              cap_col('14:59', 'The last colour leaves Saana.', 'Kilpisjärvi village below. 14 December 2026.', 1, 1))

home += '''<figure class="fr" style="z-index: @Z@">
''' + pic('d_saanaaurora', 'm_saanaaurora', 'A green band of northern lights over snow-covered Saana, the village lights at its foot', '50% 42%') + '''
<figcaption class="cap" style="padding: ''' + CAP_PAD + '''; background: ''' + SCRIM + '''; display: flex; flex-wrap: wrap; align-items: flex-end; justify-content: space-between; gap: 14px 64px">
<p style="margin: 0; flex: 1 1 480px; max-width: 13em; text-wrap: balance; font-family: var(--voice); font-weight: 250; font-size: clamp(36px, 4.8vw, 72px); line-height: 1.02; letter-spacing: -0.022em">By three in the afternoon it is night.</p>
<div style="flex: 0 1 320px; display: flex; flex-direction: column; gap: 4px; padding-bottom: 4px; ''' + FACT + '''">
<span>Northern lights over Saana and the village. 18 December 2026.</span>
<a href="''' + LIVE + '''" style="align-self: flex-start; display: inline-flex; align-items: center; gap: 9px; padding: 10px 0; font-size: 14px; font-weight: 500; color: #ffffff"><span aria-hidden="true" style="flex: none; width: 8px; height: 8px; border-radius: 50%; background: #e8782a"></span>See tonight's sky, live from the house</a>
</div>
</figcaption>
</figure>
'''

home += frame('fr', pic('d_evening', 'm_evening', 'The kitchen island and leather chairs at night, a fire burning in the hanging fireplace', '50% 64%'),
              cap_row('Evening', 'Light the fire. There is nowhere you need to be.', 'Kitchen and living room. 17 December 2026.'))

home += frame('fr half', pic('h_aurorahouse', 'm_aurorahouse', 'The house lit from within at night, bands of northern lights and a bright star above it, frosted birches beside it'),
              cap_col('Night', 'Some nights, this. Nobody can promise it, and we won\'t.', '17 December 2026. On dark, cloudless nights the aurora shows at Kilpisjärvi about three nights in four. Source: Finnish Meteorological Institute.', 2, 2))
home += frame('fr half', pic('h_pillars', 'm_pillars', 'Columns of light rising into a starry sky behind the lit house, frost-covered birches on both sides'),
              cap_col('Cold nights', 'Light pillars. Ice crystals in the air stand the village lights on end.', 'Behind the house. 14 December 2026.', 2, 2))

home += '''
<!-- THE HOUSE -->
<section id="house" style="z-index: @Z@; background: var(--pine); padding: clamp(64px, 6.4vw, 92px) var(--pad); display: flex; flex-wrap: wrap; align-items: flex-start; gap: 44px clamp(32px, 6vw, 96px)">
<div style="flex: 4 1 320px; min-width: 0; max-width: 460px; display: flex; flex-direction: column; gap: 18px">
<h2 style="margin: 0; font-family: var(--voice); font-weight: 300; font-size: clamp(32px, 3.4vw, 50px); line-height: 1.05; letter-spacing: -0.014em">The house under Saana</h2>
<p style="margin: 0; max-width: 38ch; ''' + BODY + '''">A newly built log villa. Dark timber outside, stone and a fire inside, glass on the side that faces Saana. The village is minutes away.</p>
<dl style="margin: 4px 0 0">
''' + spec('Guests', 'Six') + '\n' + spec('Bedrooms', 'Two, and a sleeping loft') + '\n' + spec('Size', '91 m² on two floors') + '\n' + spec('Outside', 'Hot tub, glazed terraces') + '\n' + spec('Inside', 'Fireplace, kitchen', True) + '''
</dl>
<a class="btn" href="#enquire" style="align-self: flex-start; margin-top: 8px; ''' + BTN + '''">{{ t.cta }}</a>
</div>
<div style="flex: 9 1 480px; min-width: 0; display: grid; grid-template-columns: repeat(auto-fit, minmax(min(280px, 100%), 1fr)); gap: 22px clamp(14px, 1.8vw, 22px)">
<figure style="margin: 0; display: flex; flex-direction: column; gap: 9px">
<img src="/_blob/''' + B['hottub'] + '''" alt="The outdoor hot tub on its deck in blue dusk, Saana fell pink beyond the birches" style="display: block; width: 100%; aspect-ratio: 3 / 2; object-fit: cover">
<figcaption style="font-size: 13px; color: #a9adb3">Hot tub, facing Saana</figcaption>
</figure>
<figure style="margin: 0; display: flex; flex-direction: column; gap: 9px">
<img src="/_blob/''' + B['loft'] + '''" alt="Bed under the timber gable of the sleeping loft" style="display: block; width: 100%; aspect-ratio: 3 / 2; object-fit: cover">
<figcaption style="font-size: 13px; color: #a9adb3">Sleeping loft</figcaption>
</figure>
<figure style="margin: 0; display: flex; flex-direction: column; gap: 9px">
<img src="/_blob/''' + B['bedroom'] + '''" alt="Bedroom with a floor-to-ceiling window onto the snow" style="display: block; width: 100%; aspect-ratio: 3 / 2; object-fit: cover">
<figcaption style="font-size: 13px; color: #a9adb3">Bedroom</figcaption>
</figure>
<figure style="margin: 0; display: flex; flex-direction: column; gap: 9px">
<img src="/_blob/''' + B['bath'] + '''" alt="Bathroom in dark stone with a lit mirror" style="display: block; width: 100%; aspect-ratio: 3 / 2; object-fit: cover; object-position: 50% 38%">
<figcaption style="font-size: 13px; color: #a9adb3">Bathroom</figcaption>
</figure>
</div>
</section>

<!-- THE SECOND HOUSE -->
<figure class="fr" style="z-index: @Z@">
''' + pic('i_drone_d', 'i_drone_m', 'From the air at dusk: a lit A-frame cabin and its sauna cabin alone in snow-covered forest, smoke rising from the chimney', '50% 100%') + '''
<figcaption class="cap" style="padding: ''' + CAP_PAD + '''; background: ''' + SCRIM + '''; display: flex; flex-wrap: wrap; align-items: flex-end; justify-content: space-between; gap: 12px 64px">
<div style="flex: 1 1 380px; min-width: 0; display: flex; flex-direction: column; gap: 6px">
<span style="''' + LABEL + '''">The second house</span>
<h2 style="margin: 0; font-family: var(--voice); font-weight: 250; font-size: clamp(60px, 7.6vw, 116px); line-height: 0.92; letter-spacing: -0.03em">Inari</h2>
</div>
<div style="flex: 0 1 400px; display: flex; flex-direction: column; gap: 6px">
<p style="margin: 0; font-family: var(--voice); font-size: clamp(18px, 1.4vw, 20px); line-height: 1.5">An off-grid A-frame alone in old forest, on the shore of a lake. We open it two or three times a year.</p>
<a class="btn" href="Inari.dc.html" style="align-self: flex-start; margin-top: 8px; ''' + BTN + '''">See the second house</a>
</div>
</figcaption>
</figure>

<!-- CREDITS -->
<section style="z-index: @Z@; background: var(--pine); padding: clamp(64px, 6.4vw, 92px) var(--pad) clamp(56px, 6vw, 84px)">
<div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(min(420px, 100%), 1fr)); gap: 44px clamp(40px, 6vw, 96px)">
<div style="display: flex; flex-direction: column; gap: 14px">
<h2 style="margin: 0; ''' + LABEL + '''">A private house</h2>
<p style="margin: 0; max-width: 24em; font-family: var(--voice); font-weight: 300; font-size: clamp(23px, 2.1vw, 30px); line-height: 1.2; letter-spacing: -0.008em">This is a private house, not a hotel. There is no reception, no butler and no chef. There is a key, a warm house and a host who answers personally.</p>
<p style="margin: 0; max-width: 46ch; font-family: var(--voice); font-size: 18px; line-height: 1.55; color: #d5d8dc">If you want a concierge on call, we are the wrong place, and we would rather say so now.</p>
</div>
<div style="display: flex; flex-direction: column; gap: 14px">
<h2 style="margin: 0; ''' + LABEL + '''">Getting here</h2>
<dl style="margin: 0">
''' + spec('Fly to', 'Tromsø, Norway') + '\n' + spec('By road', 'Two to two and a half hours') + '\n' + spec('Border', 'Inside Schengen. Carry ID.') + '\n' + spec('Transfer', 'Rental car or pre-booked taxi', True) + '''
</dl>
</div>
</div>
<div id="enquire" style="margin-top: clamp(52px, 5.4vw, 78px); border-top: 1px solid ''' + LINE + '''; padding-top: clamp(40px, 4vw, 58px); display: flex; flex-wrap: wrap; gap: 36px clamp(40px, 6vw, 96px)">
<div style="flex: 1 1 340px; min-width: 0; display: flex; flex-direction: column; gap: 16px">
<h2 style="margin: 0; font-family: var(--voice); font-weight: 300; font-size: clamp(32px, 3.4vw, 50px); line-height: 1.05; letter-spacing: -0.014em">Request your dates</h2>
<p style="margin: 0; max-width: 38ch; ''' + BODY + '''">Tell us when you would like to come and who is travelling. We reply personally with availability and a price for your dates.</p>
<p style="margin: 0; font-size: 13.5px; line-height: 1.5; color: #a9adb3">Or write to <a href="mailto:bookings@laplandwhispers.com" style="color: #f4f5f6">bookings@laplandwhispers.com</a></p>
</div>
<form style="flex: 1 1 420px; min-width: 0; display: grid; grid-template-columns: repeat(auto-fit, minmax(min(200px, 100%), 1fr)); align-content: start; gap: 24px 28px">
''' + field('f-name', 'Name', 'text', 'name') + '\n' + field('f-email', 'Email', 'email', 'email') + '\n' + field('f-house', 'House', options=['Kilpisjärvi', 'Inari, by arrangement']) + '\n' + field('f-guests', 'Guests', options=['2', '3', '4', '5', '6']) + '\n' + field('f-dates', 'Preferred dates') + '\n' + field('f-country', 'Country', 'text', 'country-name') + '\n' + SEND.replace('@TEXT@', 'Send request') + '''
</form>
</div>
</section>

''' + DOCK.replace('@CTA@', '#enquire') + FOOTER

HOME_JS = '''class Component extends DCLogic {
  film() {
    return this._film || document.querySelector('video[data-film]');
  }
  still() {
    return !!(window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches);
  }
  seekLoop() {
    const v = this.film(); if (!v) return;
    try { if (v.currentTime < 4.9 || v.currentTime >= 110.5) v.currentTime = 4.92; } catch (e) {}
  }
  playMuted() {
    const v = this.film(); if (!v) return;
    v.muted = true; v.loop = true; v.controls = false; v.playsInline = true; v.setAttribute('playsinline', '');
    this.seekLoop();
    if (!this.still()) { const p = v.play(); if (p && p.catch) p.catch(function () {}); }
  }
  startFilm() {
    const v = this.film(); if (!v || v._lwReady) return;
    v._lwReady = true;
    const self = this;
    v.addEventListener('ended', function () { self.setState({ sound: false }); self.playMuted(); });
    v.addEventListener('loadedmetadata', function () { if (!(self.state || {}).sound) self.seekLoop(); });
    v.addEventListener('timeupdate', function () { if (!(self.state || {}).sound && v.currentTime >= 110.5) v.currentTime = 4.92; });
    this.playMuted();
  }
  focusFrame(e) {
    ''' + FOCUS_BODY + '''
  }
  componentDidMount() {
    this.startFilm();
    const self = this;
    this._onFocus = function (e) { self.focusFrame(e); };
    document.addEventListener('focusin', this._onFocus);
    // the film is the first frame of the stack: rest it once the next section has covered it
    this._onScroll = function () {
      if (self._raf) return;
      self._raf = requestAnimationFrame(function () {
        self._raf = 0;
        const hero = document.querySelector('.reel > .fr');
        const docked = window.scrollY > (hero ? hero.offsetHeight - 96 : 600);
        if (docked !== !!(self.state || {}).docked) self.setState({ docked: docked });
        const v = self.film(); if (!v || (self.state || {}).sound) return;
        const fr = v.closest('.fr'); const next = fr && fr.nextElementSibling;
        const covered = !!next && next.getBoundingClientRect().top <= 1;
        if (covered && !v.paused) { v.pause(); }
        else if (!covered && v.paused && !self.still()) { const p = v.play(); if (p && p.catch) p.catch(function () {}); }
      });
    };
    window.addEventListener('scroll', this._onScroll, { passive: true });
  }
  componentWillUnmount() {
    if (this._onScroll) window.removeEventListener('scroll', this._onScroll);
    if (this._onFocus) document.removeEventListener('focusin', this._onFocus);
    if (this._raf) cancelAnimationFrame(this._raf);
  }
  renderVals() {
    const self = this;
    const st = this.state || {};
    if (!this._h) {
      this._h = {
        setFilm: function (el) {
          if (!el) return;
          self._film = el;
          self.startFilm();
        },
        toggleSound: function () {
          const v = self.film();
          const on = !(self.state || {}).sound;
          if (v && on) {
            v.currentTime = 0; v.muted = false; v.loop = false; v.controls = true;
            const p = v.play(); if (p && p.catch) p.catch(function () {});
          } else if (v) {
            self.playMuted();
          }
          self.setState({ sound: on });
        }
      };
    }
    const T = {
      en: { h1: 'The quiet side of Lapland.', sub: 'Two private houses in the far north of Finland. No resort, no queues, no tour buses. A fell, a frozen lake and the sky.', film: 'Watch the film with sound', mute: 'Sound off', cta: 'Request dates' },
      ja: { h1: 'ラップランドの、静かな側へ。', sub: 'フィンランド最北の地に佇む、二つのプライベートハウス。リゾートも、行列も、観光バスもありません。あるのは丘と凍った湖、そして空だけ。', film: '音声つきでフィルムを見る', mute: '音声を消す', cta: '日程を問い合わせる' },
      zh: { h1: '拉普兰安静的一面。', sub: '芬兰极北的两座私人度假屋。没有度假村，没有排队，没有旅游大巴。只有山丘、冰湖和天空。', film: '有声观看影片', mute: '静音', cta: '咨询日期' },
      ko: { h1: '라플란드의 고요한 쪽.', sub: '핀란드 최북단의 프라이빗 하우스 두 채. 리조트도, 줄도, 관광버스도 없습니다. 언덕과 얼어붙은 호수, 그리고 하늘뿐입니다.', film: '소리와 함께 필름 보기', mute: '소리 끄기', cta: '일정 문의하기' },
      ar: { h1: 'الجانب الهادئ من لابلاند.', sub: 'منزلان خاصان في أقصى شمال فنلندا. لا منتجعات، لا طوابير، لا حافلات سياحية. جبل وبحيرة متجمدة وسماء.', film: 'شاهد الفيلم بالصوت', mute: 'كتم الصوت', cta: 'اطلب تواريخك' }
    };
    const cur = st.lang || 'en';
''' + LANG_JS + '''
    return {
      t: T[cur],
      lang: codes[cur],
      dir: cur === 'ar' ? 'rtl' : 'ltr',
      filmMuted: !st.sound,
      filmSound: !!st.sound,
      filmQuiet: !st.sound,
      filmFit: st.sound ? 'contain' : 'cover',
      filmAuto: !this.still(),
      yes: true,
      setFilm: this._h.setFilm,
      toggleSound: this._h.toggleSound,
      langs: langs,
      lu: lu,
      dock: { vis: st.docked ? 'visible' : 'hidden', o: st.docked ? '1' : '0' }
    };
  }
}'''

# ------------------------------------------------------------------ INARI
inari = HEAD.replace('@TITLE@', 'Inari, the second house').replace('@VW@', FRAME_VW)

inari += '''
<!-- ARRIVAL -->
<section class="fr" aria-label="Inari" style="z-index: @Z@">
''' + pic('i_drone_d', 'i_drone_m', 'From the air at dusk: a lit A-frame cabin and its sauna cabin alone in snow-covered forest, smoke rising from the chimney', '50% 100%') + '''
''' + header('Main.dc.html', 'Main.dc.html', '#top', '#apply') + '''<div class="cap" style="padding: clamp(96px, 12vw, 180px) var(--pad) clamp(26px, 3vw, 44px); background: ''' + SCRIM + '''; display: flex; flex-wrap: wrap; align-items: flex-end; justify-content: space-between; gap: 14px 64px">
<div dir="{{ dir }}" lang="{{ lang }}" style="flex: 1 1 380px; min-width: 0; display: flex; flex-direction: column; gap: 6px">
<span style="''' + LABEL + '''">{{ t.kicker }}</span>
<h1 style="margin: 0; font-family: var(--voice); font-weight: 250; font-size: clamp(64px, 8.2vw, 124px); line-height: 0.92; letter-spacing: -0.03em">{{ t.h1 }}</h1>
</div>
<p dir="{{ dir }}" lang="{{ lang }}" style="margin: 0; flex: 0 1 430px; padding-bottom: 8px; font-family: var(--voice); font-size: clamp(18px, 1.45vw, 21px); line-height: 1.5; color: rgba(255,255,255,0.94)">{{ t.sub }}</p>
</div>
</section>

<!-- WHAT IT IS -->
<section style="z-index: @Z@; background: var(--pine); padding: clamp(72px, 7vw, 104px) var(--pad) clamp(64px, 6vw, 88px); display: flex; flex-wrap: wrap; align-items: flex-start; gap: 32px clamp(40px, 6vw, 96px)">
<h2 style="margin: 0; flex: 3 1 420px; min-width: 0; max-width: 15em; font-family: var(--voice); font-weight: 250; font-size: clamp(34px, 4.4vw, 66px); line-height: 1.03; letter-spacing: -0.02em">Here you make the day yourself: wood in the stove, sun on the panels, water from the well.</h2>
<div style="flex: 2 1 320px; min-width: 0; max-width: 460px; display: flex; flex-direction: column; gap: 16px; padding-top: 10px">
<p style="margin: 0; ''' + BODY + '''">The cabin stands on its own shore, with no neighbours and no mains electricity. It is not rented by the night.</p>
<p style="margin: 0; ''' + BODY + '''">Each year we host two or three projects here: shoots, workshops, small retreats. People for whom the silence is part of the work.</p>
<a class="btn" href="#apply" style="align-self: flex-start; margin-top: 8px; ''' + BTN + '''">{{ t.cta }}</a>
</div>
</section>

'''

inari += frame('fr', pic('i_living_d', 'i_living_m', 'The living room in daylight: pale timber walls, a white sofa, a sheepskin chair and tall windows onto the snow', '50% 58%'),
               cap_row('Inside', 'One large room for living and cooking. Daylight does the rest.', 'Living room.'))

inari += frame('fr third', pic('i_stove', None, 'A white wood-burning range against dark red tiles, firewood stacked beside it'),
               cap_col('Heat', 'The wood stove heats the house and cooks the dinner.', 'Kitchen.', 3, 1))
inari += frame('fr third', pic('i_loft', None, 'A bed under the roof, facing a picture window full of snow-covered pines'),
               cap_col('Sleep', 'A loft with a double bed. A separate bedroom with another.', 'Under the roof.', 3, 1))
inari += frame('fr third', pic('i_sauna', None, 'Inside the dark timber sauna: a wood stove with a fire in it, and a window onto the frozen lake'),
               cap_col('Sauna', 'The sauna has its own cabin by the shore, with room upstairs for two.', 'Sauna cabin, looking at the lake.', 3, 1))

inari += frame('fr', pic('i_night_d', 'i_night_m', 'The sauna cabin at night among frost-covered trees, fire glowing in its window and sparks rising from the chimney', '50% 50%'),
               cap_row('After dark', 'The sauna, lit. Everything else is forest.', 'Sauna cabin.'))

inari += '''
<!-- HONESTLY -->
<section style="z-index: @Z@; background: var(--pine); padding: clamp(64px, 6.4vw, 92px) var(--pad) clamp(56px, 6vw, 84px)">
<div style="display: flex; flex-wrap: wrap; align-items: flex-start; gap: 36px clamp(40px, 6vw, 96px)">
<div style="flex: 2 1 320px; min-width: 0; display: flex; flex-direction: column; gap: 14px">
<h2 style="margin: 0; ''' + LABEL + '''">Before you ask</h2>
<p style="margin: 0; max-width: 20em; font-family: var(--voice); font-weight: 300; font-size: clamp(23px, 2.1vw, 30px); line-height: 1.2; letter-spacing: -0.008em">This house asks something of you. Know what it is before you come.</p>
</div>
<dl style="flex: 3 1 460px; min-width: 0; margin: 0">
''' + spec('Heat', 'A wood stove. You keep it going.') + '\n' + spec('Power', 'Solar panels and a battery bank') + '\n' + spec('Water', 'From the well. By hand in winter.') + '\n' + spec('Beds', 'Three double beds') + '\n' + spec('Road', 'Unmaintained. Snowmobile in winter.', True) + '''
</dl>
</div>
<div id="apply" style="margin-top: clamp(52px, 5.4vw, 78px); border-top: 1px solid ''' + LINE + '''; padding-top: clamp(40px, 4vw, 58px); display: flex; flex-wrap: wrap; gap: 36px clamp(40px, 6vw, 96px)">
<div style="flex: 1 1 340px; min-width: 0; display: flex; flex-direction: column; gap: 16px">
<h2 style="margin: 0; font-family: var(--voice); font-weight: 300; font-size: clamp(32px, 3.4vw, 50px); line-height: 1.05; letter-spacing: -0.014em">Propose a project</h2>
<p style="margin: 0; max-width: 38ch; ''' + BODY + '''">Tell us what you would do here, when, and with how many people. We read every proposal ourselves and answer personally.</p>
<p style="margin: 0; font-size: 13.5px; line-height: 1.5; color: #a9adb3">Or write to <a href="mailto:bookings@laplandwhispers.com" style="color: #f4f5f6">bookings@laplandwhispers.com</a></p>
</div>
<form style="flex: 1 1 420px; min-width: 0; display: grid; grid-template-columns: repeat(auto-fit, minmax(min(200px, 100%), 1fr)); align-content: start; gap: 24px 28px">
''' + field('a-name', 'Name', 'text', 'name') + '\n' + field('a-email', 'Email', 'email', 'email') + '\n' + field('a-when', 'When') + '\n' + field('a-people', 'How many people') + '\n' + field('a-what', 'What do you have in mind?', 'area', wide=True) + '\n' + SEND.replace('@TEXT@', 'Send proposal') + '''
</form>
</div>
</section>

''' + DOCK.replace('@CTA@', '#apply') + FOOTER

INARI_JS = '''class Component extends DCLogic {
  focusFrame(e) {
    ''' + FOCUS_BODY + '''
  }
  componentDidMount() {
    const self = this;
    this._onFocus = function (e) { self.focusFrame(e); };
    document.addEventListener('focusin', this._onFocus);
    this._onScroll = function () {
      if (self._raf) return;
      self._raf = requestAnimationFrame(function () {
        self._raf = 0;
        const hero = document.querySelector('.reel > .fr');
        const docked = window.scrollY > (hero ? hero.offsetHeight - 96 : 600);
        if (docked !== !!(self.state || {}).docked) self.setState({ docked: docked });
      });
    };
    window.addEventListener('scroll', this._onScroll, { passive: true });
  }
  componentWillUnmount() {
    if (this._onFocus) document.removeEventListener('focusin', this._onFocus);
    if (this._onScroll) window.removeEventListener('scroll', this._onScroll);
    if (this._raf) cancelAnimationFrame(this._raf);
  }
  renderVals() {
    const self = this;
    const st = this.state || {};
    const T = {
      en: { kicker: 'The second house', h1: 'Inari', sub: 'An off-grid A-frame alone in old forest, on the shore of a lake. No neighbours, no mains power, no road in winter.', cta: 'Propose a project' },
      ja: { kicker: '二つ目の家', h1: 'イナリ', sub: '古い森の中、湖のほとりにぽつんと建つオフグリッドのAフレーム。隣人も、電力網も、冬の道もありません。', cta: '企画を提案する' },
      zh: { kicker: '第二座房子', h1: '伊纳里', sub: '古老森林中、湖岸边独自伫立的离网A字形木屋。没有邻居，没有电网，冬天也没有路。', cta: '提出您的计划' },
      ko: { kicker: '두 번째 집', h1: '이나리', sub: '오래된 숲속 호숫가에 홀로 선 오프그리드 A프레임. 이웃도, 전력망도, 겨울 길도 없습니다.', cta: '프로젝트 제안하기' },
      ar: { kicker: 'المنزل الثاني', h1: 'إيناري', sub: 'كوخ بهيئة حرف A خارج الشبكة، وحيدًا في غابة عتيقة على ضفة بحيرة. لا جيران، ولا كهرباء عامة، ولا طريق في الشتاء.', cta: 'اقترح مشروعًا' }
    };
    const cur = st.lang || 'en';
''' + LANG_JS + '''
    return { t: T[cur], lang: codes[cur], dir: cur === 'ar' ? 'rtl' : 'ltr', langs: langs, lu: lu, dock: { vis: st.docked ? 'visible' : 'hidden', o: st.docked ? '1' : '0' } };
  }
}'''


def finish(body, script, h):
    n = body.count('@Z@')
    for i in range(n):
        body = body.replace('@Z@', str(n - i), 1)
    return body + TAIL.replace('@H@', str(h)).replace('@SCRIPT@', script)


heights = {'Main.dc.html': 8000, 'Inari.dc.html': 4600}
hp = '/home/claude/work/harness/heights.json'
if os.path.exists(hp):
    heights.update(json.load(open(hp)))

os.makedirs(OUT, exist_ok=True)
open(os.path.join(OUT, 'Main.dc.html'), 'w').write(finish(home, HOME_JS, heights['Main.dc.html']))
open(os.path.join(OUT, 'Inari.dc.html'), 'w').write(finish(inari, INARI_JS, heights['Inari.dc.html']))
os.makedirs('/home/claude/work/harness', exist_ok=True)
json.dump(B, open('/home/claude/work/harness/blobs.json', 'w'), indent=1)
print('built', {k: len(open(os.path.join(OUT, k)).read()) for k in heights}, 'frame', FRAME_VW + 'vw', heights)
