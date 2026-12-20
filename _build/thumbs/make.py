"""Case thumbnails: one 1600x1000 HTML composition per case, built only from real logos, real screenshots
and real project creatives (plus one generated City Hall cover photo). Rendered to PNG by render.js."""
import os
from pathlib import Path

HERE = Path(__file__).resolve().parent
S = str(HERE / 'src')
M = str(HERE.parents[1] / 'media' / 'cases')
L = S + '/logos'
OUT = str(HERE)
FONTS = ('https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wght@12..96,400..800'
         '&family=Instrument+Serif:ital@0;1&family=Space+Mono:wght@400;700&display=swap')


def f(p):
    return 'file://' + p


NOISE = ("data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='240' height='240'><filter id='n'>"
         "<feTurbulence type='fractalNoise' baseFrequency='.85' numOctaves='3' stitchTiles='stitch'/><feColorMatrix values='0 0 0 0 .5 0 0 0 0 .5 0 0 0 0 .5 0 0 0 .9 0'/></filter>"
         "<rect width='100%' height='100%' filter='url(%23n)'/></svg>")

BASE = f'''*{{box-sizing:border-box;margin:0;padding:0}}
html,body{{width:1600px;height:1000px;overflow:hidden}}
body{{position:relative;font-family:"Bricolage Grotesque",Arial,sans-serif;-webkit-font-smoothing:antialiased}}
.grain{{position:absolute;inset:0;pointer-events:none;opacity:.16;mix-blend-mode:overlay;background-image:url("{NOISE}");z-index:50}}
.abs{{position:absolute}}
.win{{position:absolute;border-radius:16px;overflow:hidden;background:#fff;box-shadow:0 50px 90px -40px rgba(0,0,0,.6),0 18px 40px -20px rgba(0,0,0,.35),0 0 0 1px rgba(255,255,255,.07)}}
.win .bar{{height:34px;display:flex;align-items:center;gap:7px;padding:0 15px;background:#ece9e4}}
.win.dk .bar{{background:#2a2626}}
.win .bar i{{width:11px;height:11px;border-radius:50%;background:#cfc8bf}}
.win.dk .bar i{{background:#4a4444}}
.win .bar i:first-child{{background:#ff5f57}}.win .bar i:nth-child(2){{background:#febc2e}}.win .bar i:nth-child(3){{background:#28c840}}
.win .bar span{{margin-left:14px;flex:1;max-width:46%;height:20px;border-radius:6px;background:rgba(0,0,0,.07);font:700 10.5px/20px "Space Mono",monospace;color:#7b746b;padding:0 10px;letter-spacing:.03em;white-space:nowrap;overflow:hidden}}
.win.dk .bar span{{background:rgba(255,255,255,.06);color:#a49b95}}
.win img{{display:block;width:100%;height:calc(100% - 34px);object-fit:cover;object-position:top}}
.phone{{position:absolute;border-radius:54px;padding:11px;background:linear-gradient(160deg,#2b2b2e,#0c0c0e 60%);box-shadow:0 60px 90px -40px rgba(0,0,0,.75),0 0 0 2px rgba(255,255,255,.08) inset}}
.phone .scr{{position:relative;width:100%;height:100%;border-radius:44px;overflow:hidden;background:#000}}
.phone .scr img{{display:block;width:100%;height:100%;object-fit:cover;object-position:top}}
.phone .scr:after{{content:"";position:absolute;top:12px;left:50%;width:31%;height:27px;border-radius:20px;background:#000;transform:translateX(-50%)}}
.card{{position:absolute;overflow:hidden;box-shadow:0 46px 80px -34px rgba(0,0,0,.6),0 14px 30px -16px rgba(0,0,0,.35)}}
.card img{{display:block;width:100%;height:100%;object-fit:cover}}
.tile{{position:absolute;display:flex;align-items:center;justify-content:center;border-radius:22px;background:#fff;box-shadow:0 30px 60px -30px rgba(0,0,0,.45)}}
'''


def doc(name, css, body):
    html = (f'<!doctype html><html><head><meta charset="utf-8"><link rel="stylesheet" href="{FONTS}">'
            f'<style>{BASE}{css}</style></head><body>{body}<div class="grain"></div></body></html>')
    with open(f'{OUT}/{name}.html', 'w') as fh:
        fh.write(html)


def win(x, y, w, h, src, url, dark=False, extra=''):
    return (f'<div class="win{" dk" if dark else ""}" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;{extra}">'
            f'<div class="bar"><i></i><i></i><i></i><span>{url}</span></div><img src="{f(src)}"></div>')


def phone(x, y, w, src, extra=''):
    h = round(w * 844 / 390) + 22
    return f'<div class="phone" style="left:{x}px;top:{y}px;width:{w + 22}px;height:{h}px;{extra}"><div class="scr"><img src="{f(src)}"></div></div>'


def card(x, y, w, h, src, r=14, rot=0, extra=''):
    return (f'<div class="card" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;border-radius:{r}px;transform:rotate({rot}deg);{extra}">'
            f'<img src="{f(src)}"></div>')


# ------------------------------------------------------------------ Bitlane Relocations
tape_logo = f'<img src="{f(L + "/bitlane-dark.png")}" style="height:38px;filter:brightness(0) invert(1)">'
tape = ''.join(f'<span style="display:inline-flex;align-items:center;gap:26px;margin-right:26px">{tape_logo}<b style="font:800 30px/1 \'Bricolage Grotesque\';color:#fff;letter-spacing:.02em">KINGSTON · GTA · OTTAWA · MONTREAL</b></span>' for _ in range(3))
doc('bitlane', '''
body{background:#1d1919}
.glow{position:absolute;inset:0;background:radial-gradient(60% 70% at 80% 20%,rgba(254,68,54,.42),transparent 60%),radial-gradient(40% 50% at 0% 100%,rgba(254,68,54,.16),transparent 70%)}
.grid{position:absolute;inset:0;background-image:linear-gradient(rgba(255,255,255,.035) 1px,transparent 1px),linear-gradient(90deg,rgba(255,255,255,.035) 1px,transparent 1px);background-size:80px 80px;mask-image:radial-gradient(70% 80% at 60% 40%,#000,transparent)}
.tape{position:absolute;left:-60px;right:-60px;top:868px;height:70px;background:#FE4436;transform:rotate(-4deg);display:flex;align-items:center;white-space:nowrap;overflow:hidden;padding-left:40px;box-shadow:0 20px 40px -20px rgba(0,0,0,.6);z-index:20}
''', f'''<div class="glow"></div><div class="grid"></div>
<img class="abs" src="{f(L + '/bitlane-dark.png')}" style="left:84px;top:82px;width:380px">
{win(520, 132, 1000, 659, M + '/bitlane/site-hero.webp', 'joelvarghese-hack.github.io/Bitlane-Website', dark=True, extra='transform:perspective(2200px) rotateY(-9deg) rotateX(3deg);transform-origin:0 50%')}
{phone(250, 300, 300, M + '/bitlane/site-phone.webp', 'transform:rotate(-4deg);z-index:10')}
<div class="tape">{tape}</div>''')

# ------------------------------------------------------------------ Aura Films (static poster; the cards play the real video)
doc('aura', '''
body{background:#120f0d}
.bg{position:absolute;inset:-20px;background:url(%s) center/cover;filter:saturate(.9)}
.shade{position:absolute;inset:0;background:radial-gradient(60%% 62%% at 50%% 50%%,rgba(14,11,9,.62),rgba(14,11,9,.9))}
.logo{position:absolute;left:50%%;top:50%%;width:640px;transform:translate(-50%%,-52%%);filter:drop-shadow(0 10px 40px rgba(0,0,0,.6))}
''' % f(S + '/gen/aura-16.5.png'), f'''<div class="bg"></div><div class="shade"></div><img class="logo" src="{f(M + '/aura/logo-white.webp')}">''')

# ------------------------------------------------------------------ City of Kingston: a "profile page" with a cover photo, the crest as the profile picture, and the prototype
doc('city-of-kingston', '''
body{background:#f3f5f8}
.cover{position:absolute;left:0;top:0;width:1600px;height:590px;background:url(%s) 50%% 62%%/cover}
.cover:after{content:"";position:absolute;inset:0;background:linear-gradient(180deg,rgba(6,20,40,.05) 40%%,rgba(6,20,40,.45))}
.av{position:absolute;left:96px;top:452px;width:270px;height:270px;border-radius:50%%;background:#fff;border:9px solid #fff;box-shadow:0 24px 50px -20px rgba(8,30,60,.5);display:flex;align-items:center;justify-content:center;z-index:5}
.av img{width:192px}
.nm{position:absolute;left:96px;top:752px;font:800 62px/1 "Bricolage Grotesque";letter-spacing:-.02em;color:#0b2342}
.sub{position:absolute;left:98px;top:828px;font:500 27px/1.2 "Bricolage Grotesque";color:#4c5d73}
.chips{position:absolute;left:96px;top:884px;display:flex;gap:12px}
.chips span{font:700 15px/1 "Space Mono";letter-spacing:.06em;color:#0054a6;background:#e3ecf7;border-radius:30px;padding:11px 18px}
''' % f(S + '/gen/city-hall.webp'), f'''<div class="cover"></div>
<div class="av"><img src="{f(L + '/cok-logo.svg')}"></div>
<div class="nm">City of Kingston</div><div class="sub">Grants portal · UX research and prototype</div>
<div class="chips"><span>FOCUS GROUP</span><span>JOURNEY MAP</span><span>10 SCREENS</span></div>
{win(740, 420, 800, 534, M + '/kingston/proto-dashboard.webp', 'student concept · grants portal', extra='z-index:6;transform:rotate(-1.5deg)')}''')

# ------------------------------------------------------------------ Kingston Transit: the logo plus a route-map drawing of a site map re-sorted by rider task
routes = '''<svg class="abs" style="inset:0" width="1600" height="1000" viewBox="0 0 1600 1000" fill="none" stroke-linecap="round" stroke-linejoin="round">
<path d="M-40 760H420l120-120H980l140 140H1700" stroke="rgba(255,255,255,.16)" stroke-width="26"/>
<path d="M-40 880H260l140-140h360l90 90H1700" stroke="rgba(255,255,255,.1)" stroke-width="18"/>
<path d="M620 -40V240l-110 110V1040" stroke="rgba(246,139,17,.55)" stroke-width="22"/>
<g fill="#fff" stroke="#0a6f99" stroke-width="7"><circle cx="420" cy="760" r="17"/><circle cx="760" cy="640" r="17"/><circle cx="980" cy="640" r="17"/><circle cx="1120" cy="780" r="17"/><circle cx="510" cy="560" r="17"/><circle cx="510" cy="760" r="17"/></g>
</svg>'''
tree = '''<svg viewBox="0 0 640 440" width="640" height="440" fill="none" stroke-linecap="round" stroke-linejoin="round">
<rect x="250" y="20" width="140" height="56" rx="14" fill="#0098C9"/><text x="320" y="56" text-anchor="middle" font-family="Bricolage Grotesque" font-weight="800" font-size="22" fill="#fff">Home</text>
<path d="M320 76v40H110v42M320 116v42M320 116h210v42" stroke="#0098C9" stroke-width="4"/>
<g font-family="Bricolage Grotesque" font-weight="800" font-size="20" fill="#fff" text-anchor="middle">
<rect x="30" y="158" width="160" height="58" rx="14" fill="#F68B11"/><text x="110" y="194">Rider task</text>
<rect x="240" y="158" width="160" height="58" rx="14" fill="#F68B11"/><text x="320" y="194">Rider task</text>
<rect x="450" y="158" width="160" height="58" rx="14" fill="#F68B11"/><text x="530" y="194">Rider task</text></g>
<g stroke="#9fb7c4" stroke-width="3">
<path d="M110 216v34H62v30M110 250v30M110 250h48v30"/><path d="M320 216v34h-48v30M320 250v30M320 250h48v30"/><path d="M530 216v34h-48v30M530 250v30M530 250h48v30"/></g>
<g fill="#e7f3f9" stroke="#9fb7c4" stroke-width="2.5">
<rect x="40" y="280" width="44" height="30" rx="7"/><rect x="88" y="280" width="44" height="30" rx="7"/><rect x="136" y="280" width="44" height="30" rx="7"/>
<rect x="250" y="280" width="44" height="30" rx="7"/><rect x="298" y="280" width="44" height="30" rx="7"/><rect x="346" y="280" width="44" height="30" rx="7"/>
<rect x="460" y="280" width="44" height="30" rx="7"/><rect x="508" y="280" width="44" height="30" rx="7"/><rect x="556" y="280" width="44" height="30" rx="7"/></g>
<text x="320" y="392" text-anchor="middle" font-family="Space Mono" font-weight="700" font-size="17" letter-spacing="2" fill="#6a8797">SITE MAP · GROUPED BY RIDER TASK</text>
</svg>'''
doc('kingston-transit', '''
body{background:linear-gradient(135deg,#065f86 0%,#0a86b8 48%,#14a9d6 100%)}
.panel{position:absolute;left:790px;top:180px;width:720px;height:560px;border-radius:26px;background:#fff;box-shadow:0 50px 90px -40px rgba(0,30,50,.6);display:flex;align-items:center;justify-content:center;transform:rotate(1.5deg)}
''', f'''{routes}
<div class="tile" style="left:86px;top:96px;width:600px;height:220px;padding:36px 44px"><img src="{f(L + '/kt-stacked.svg')}" style="width:100%;height:100%;object-fit:contain"></div>
<div class="abs" style="left:92px;top:350px;font:800 58px/1.05 'Bricolage Grotesque';letter-spacing:-.02em;color:#fff;width:640px">A site map sorted by<br><span style="font:400 66px/1 'Instrument Serif';font-style:italic;color:#ffd29a">what riders do.</span></div>
<div class="panel">{tree}</div>''')

# ------------------------------------------------------------------ Sandy Pines Wildlife Centre: the logo and a fan of the real campaign posts
doc('sandy-pines', '''
body{background:radial-gradient(70% 80% at 70% 30%,#ffa159,#ee7a2a 55%,#d9601a)}
.leaf{position:absolute;inset:0;background:radial-gradient(40% 40% at 10% 90%,rgba(255,255,255,.18),transparent 70%)}
''', f'''<div class="leaf"></div>
<div class="tile" style="left:86px;top:86px;width:430px;height:170px;padding:26px 30px"><img src="{f(M + '/sandy-pines/logo-spwc.webp')}" style="width:100%"></div>
{card(560, 250, 380, 380, M + '/sandy-pines/post-1.webp', 16, -11, 'z-index:1')}
{card(790, 190, 380, 475, M + '/sandy-pines/post-5.webp', 16, -3, 'z-index:2')}
{card(1030, 220, 380, 380, M + '/sandy-pines/post-2.webp', 16, 6, 'z-index:3')}
{card(1210, 360, 330, 412, M + '/sandy-pines/post-9.webp', 16, 13, 'z-index:4')}
{card(150, 430, 360, 450, M + '/sandy-pines/post-7.webp', 16, -6, 'z-index:2')}''')

# ------------------------------------------------------------------ Kasador x North Roast, by Nova Solutions
doc('kasador', '''
body{background:#f4f1ea}
.p1{position:absolute;left:1180px;top:-120px;width:420px;height:760px;background:#f26b6b;transform:skewX(-22deg);opacity:.92}
.p2{position:absolute;left:1360px;top:300px;width:420px;height:820px;background:#59b7ea;transform:skewX(-22deg);opacity:.92}
.p3{position:absolute;left:-200px;top:780px;width:520px;height:400px;background:#59b7ea;transform:skewX(-22deg);opacity:.25}
.x{position:absolute;left:96px;top:244px;font:400 64px/1 "Instrument Serif";color:#8b8478}
''', f'''<div class="p1"></div><div class="p2"></div><div class="p3"></div>
<img class="abs" src="{f(M + '/kasador/logo.png')}" style="left:92px;top:170px;width:440px">
<div class="x" style="top:262px">×</div>
<img class="abs" src="{f(L + '/nova-logo.png')}" style="left:150px;top:262px;width:300px">
<div class="abs" style="left:96px;top:420px;font:800 40px/1.1 'Bricolage Grotesque';letter-spacing:-.01em;color:#1a1714;width:420px">A marketing plan for a <span style="font:400 46px/1 'Instrument Serif';font-style:italic">Kingston band.</span></div>
<div class="abs" style="left:98px;top:540px;font:700 16px/1.6 'Space Mono';letter-spacing:.08em;color:#6f685c">NOVA SOLUTIONS · 2025</div>
{card(640, 230, 760, 428, M + '/kasador/nova-research.webp', 14, 4, 'z-index:2')}
{card(520, 470, 700, 394, M + '/kasador/nova-intro.webp', 14, -3, 'z-index:3')}''')

# ------------------------------------------------------------------ Alchemist / Au-ntourage, Mumbai
doc('alchemist', '''
body{background:#0d0a08}
.glow{position:absolute;inset:0;background:radial-gradient(50% 60% at 78% 30%,rgba(255,150,40,.32),transparent 70%),radial-gradient(40% 50% at 10% 90%,rgba(255,120,30,.12),transparent 70%)}
.lt{position:absolute;left:80px;top:78px;width:520px;height:330px;border-radius:24px;background:#fbf8f2;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:26px;padding:30px;box-shadow:0 30px 60px -30px rgba(0,0,0,.6)}
.lt img{display:block}
.lt hr{width:70%;border:0;border-top:2px solid #e9dcc5}
''', f'''<div class="glow"></div>
{card(660, 90, 880, 495, M + '/alchemist/live-1.webp', 22, 0, 'z-index:1')}
<div class="lt"><img src="{f(L + '/alchemist.png')}" style="width:330px"><hr><img src="{f(L + '/auntourage.png')}" style="width:300px"></div>
{card(90, 520, 520, 292, M + '/alchemist/anoushka-cover.webp', 12, -5, 'z-index:3')}
{card(520, 610, 520, 292, M + '/alchemist/dtf-cover.webp', 12, 2, 'z-index:4')}
{card(980, 560, 520, 292, M + '/alchemist/coolberg-cover.webp', 12, 6, 'z-index:5')}''')

# ------------------------------------------------------------------ IMPACT 2K26, Canada Spiritual Group
doc('impact', '''
body{background:radial-gradient(80% 90% at 70% 20%,#5c1209,#250605 60%,#120303)}
.glow{position:absolute;inset:0;background:radial-gradient(40% 40% at 50% 60%,rgba(255,140,40,.22),transparent 70%)}
''', f'''<div class="glow"></div>
{card(90, 80, 760, 428, M + '/impact/speaker-2.webp', 16, -2, 'z-index:1;opacity:.95')}
{card(760, 60, 760, 428, M + '/impact/speaker-4.webp', 16, 3, 'z-index:1;opacity:.95')}
{card(250, 420, 360, 450, M + '/impact/worship.webp', 14, -8, 'z-index:3')}
{card(620, 380, 380, 475, M + '/impact/uncompromised.webp', 14, 0, 'z-index:4')}
{card(1010, 430, 360, 450, M + '/impact/recap-1.webp', 14, 8, 'z-index:3')}''')
print('wrote', sorted(os.listdir(OUT)))
