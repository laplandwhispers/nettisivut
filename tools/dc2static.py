#!/usr/bin/env python3
"""Local stand-in for the Design Component runtime: turns a .dc.html into plain HTML so it can be
looked at in a normal browser at any window size. Not the real viewer."""
import json, os, re, shutil, sys
H='/home/claude/work/harness'; P='/home/claude/work/canvas/project'
B=json.load(open(H+'/blobs.json'))
UP='/home/claude/work/v3/up/'; W2='/home/claude/work/web2/'; W3='/home/claude/work/web3/'
LOCAL={'film':W3+'film2.mp4','poster':W3+'filmposter2.jpg','d_saana':UP+'d_saana0939.jpg','m_saana':UP+'m_saana0939.jpg','d_moon':UP+'d_moon.jpg','m_moon':UP+'m_moon.jpg','d_glow':UP+'d_glow.jpg','m_glow':UP+'m_glow.jpg','d_saanaaurora':UP+'k_saanaaurora_d.jpg','m_saanaaurora':UP+'k_saanaaurora_p.jpg','d_evening':UP+'d_evening.jpg','m_evening':UP+'m_evening.jpg','h_aurorahouse':UP+'k_aurorahouse_h2.jpg','m_aurorahouse':UP+'m_aurora.jpg','h_pillars':UP+'k_pillars_h.jpg','m_pillars':UP+'k_pillars_p.jpg','hottub':W2+'hottub.jpg','loft':W2+'loft.jpg','bedroom':W2+'bedroom.jpg','bath':W2+'bath.jpg','i_drone_d':UP+'i_drone_d2.jpg','i_drone_m':UP+'i_drone_m.jpg','i_living_d':UP+'i_living_d.jpg','i_living_m':UP+'i_living_m.jpg','i_stove':UP+'i_stove_p.jpg','i_loft':UP+'i_loft20_p.jpg','i_sauna':UP+'i_sauna_p.jpg','i_night_d':UP+'i_saunanight_d.jpg','i_night_m':UP+'i_saunanight_m.jpg'}
ext={}
for k,i in B.items():
    e=os.path.splitext(LOCAL[k])[1]; ext[i]=e
    dst=f'{H}/_blob/{i}{e}'
    if not os.path.exists(dst) or os.path.getsize(dst)!=os.path.getsize(LOCAL[k]): shutil.copyfile(LOCAL[k],dst)
FONT='''<style>
@font-face{font-family:'Newsreader';src:url('/fonts/newsreader-latin-standard-normal.woff2') format('woff2');font-weight:200 800;font-style:normal;unicode-range:U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+2000-206F,U+2074,U+20AC,U+2122,U+2191,U+2193,U+2212,U+2215,U+FEFF,U+FFFD}
@font-face{font-family:'Albert Sans';src:url('/fonts/albert-sans-latin-wght-normal.woff2') format('woff2');font-weight:100 900;font-style:normal;unicode-range:U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+2000-206F,U+2074,U+20AC,U+2122,U+2191,U+2193,U+2212,U+2215,U+FEFF,U+FFFD}
</style>'''
LANGS=[('English',True),('日本語',False),('中文',False),('한국어',False),('العربية',False)]
DOCK=bool(os.environ.get('LW_DOCK')); LOPEN=bool(os.environ.get('LW_LANG'))
COMMON={'lu.cur':'EN','lu.open':'true' if LOPEN else 'false','lu.panel':'flex' if LOPEN else 'none','dock.vis':'visible' if DOCK else 'hidden','dock.o':'1' if DOCK else '0'}
VALS={'Main':{'t.h1':'The quiet side of Lapland.','t.sub':'Two private houses in the far north of Finland. No resort, no queues, no tour buses. A fell, a frozen lake and the sky.','t.film':'Watch the film with sound','t.mute':'Sound off','t.cta':'Request dates','dir':'ltr','lang':'en','filmFit':'cover','filmQuiet':True,'filmSound':False},
      'Inari':{'t.kicker':'The second house','t.h1':'Inari','t.sub':'An off-grid A-frame alone in old forest, on the shore of a lake. No neighbours, no mains power, no road in winter.','t.cta':'Propose a project','dir':'ltr','lang':'en'}}
def convert(name):
    s=open(f'{P}/{name}.dc.html').read(); v=dict(VALS[name]); v.update(COMMON)
    helmet=re.search(r'<helmet>(.*?)</helmet>',s,re.S).group(1)
    helmet=re.sub(r'<link rel="stylesheet" href="https://fonts.googleapis.com[^>]*>',FONT,helmet)
    body=s[s.index('</helmet>')+9:s.index('</x-dc>')]
    def sc_if(m):
        return m.group(2) if v.get(m.group(1)) else ''
    body=re.sub(r'<sc-if value="\{\{ (\w+) \}\}"[^>]*>(.*?)</sc-if>',sc_if,body,flags=re.S)
    def sc_for(m):
        out=''
        for label,on in LANGS:
            t=m.group(1)
            for k,val in {'l.pick':'','l.pressed':'true' if on else 'false','l.color':'#ffffff' if on else 'rgba(255,255,255,0.74)','l.deco':'underline' if on else 'none','l.label':label}.items():
                t=t.replace('{{ %s }}'%k,val)
            out+=t
        return out
    body=re.sub(r'<sc-for[^>]*>(.*?)</sc-for>',sc_for,body,flags=re.S)
    body=re.sub(r' (ref|onClick)="[^"]*"','',body)
    body=body.replace(' muted="{{ filmMuted }}"',' muted').replace(' loop="{{ filmMuted }}"',' loop').replace(' controls="{{ filmSound }}"','').replace(' autoPlay="{{ filmAuto }}"',' autoplay').replace(' playsInline="{{ yes }}"',' playsinline').replace('srcSet=','srcset=')
    for k,val in v.items():
        if isinstance(val,str): body=body.replace('{{ %s }}'%k,val)
    left=re.findall(r'\{\{[^}]*\}\}',body)
    if left: print('UNRESOLVED HOLES',name,set(left))
    body=re.sub(r'/_blob/([0-9a-f]{32})',lambda m:'/_blob/'+m.group(1)+ext.get(m.group(1),''),body)
    body=body.replace('Inari.dc.html','Inari.html').replace('Main.dc.html','Main.html')
    import importlib.util
    src=open('/home/claude/scripts/build_site.py').read()
    fb=src[src.index("FOCUS_BODY = '''")+len("FOCUS_BODY = '''"):]; fb=fb[:fb.index("'''")]
    FOCUSJS='<script>document.addEventListener("focusin",function(e){'+fb+'});</script>'
    body+=FOCUSJS
    html='<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>%s</title>%s</head><body>%s</body></html>'%(name,helmet,body)
    open(f'{H}/{name}.html','w').write(html); print('static',name,len(html))
for n in ('Main','Inari'): convert(n)
