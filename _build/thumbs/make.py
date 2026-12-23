"""Project thumbnails: one template for every project, so the archive reads as one system.
Colour = category. A white label (logo or name) sits top left. One straight composition sits below it. No rotation, no overlap.
Run: python3 make.py && node render.js && python3 publish.py"""
from pathlib import Path
H = Path(__file__).resolve().parent
M, L = H.parents[1] / 'media' / 'cases', H / 'src' / 'logos'
CAT = dict(smallbiz='#e1531e', civic='#2e6f7b', arts='#4a2f4f', brands='#c98a1b', nonprofit='#3f6b46', design='#1d2430')
FONT = 'https://fonts.googleapis.com/css2?family=Schibsted+Grotesk:wght@600;700&display=swap'
CSS = '''*{box-sizing:border-box;margin:0}html,body{width:1600px;height:1000px;overflow:hidden}
body{position:relative;font-family:"Schibsted Grotesk",Arial,sans-serif;background:var(--c)}
body:before{content:"";position:absolute;inset:0;background:radial-gradient(90% 80% at 50% 0,#ffffff2e,#fff0 60%),linear-gradient(#0000 55%,#0000002e)}
.lab{position:absolute;left:112px;top:72px;height:140px;padding:0 44px;border-radius:28px;background:#fff;display:flex;align-items:center;box-shadow:0 18px 40px -22px #0009}
.lab img{display:block;max-height:92px;max-width:440px}.lab{gap:26px}.lab b{font-weight:700;font-size:54px;letter-spacing:-.03em;color:#13171a;white-space:nowrap}
.art{position:absolute;top:276px;left:50%;transform:translateX(-50%);display:flex;gap:36px}
.art>*{flex:none;border-radius:22px;overflow:hidden;background:#fff;box-shadow:0 50px 80px -40px #000a,0 14px 30px -18px #0007}
.art img{display:block;width:100%;height:100%;object-fit:cover;object-position:top}
.bar{height:44px;display:flex;align-items:center;gap:10px;padding:0 20px;background:#ebe6dc}.bar i{width:14px;height:14px;border-radius:50%;background:#c9c2b4}
.map{width:1360px;height:765px;padding:70px 80px;display:flex;flex-direction:column;align-items:center;font-weight:700;font-size:40px;color:#fff}
.map .n{background:#0f5d8c;border-radius:18px;padding:22px 60px}.map .r{display:grid;grid-template-columns:repeat(3,1fr);gap:50px;width:100%;margin-top:110px;position:relative}
.map .r:before{content:"";position:absolute;left:16.6%;right:16.6%;top:-56px;height:5px;background:#c9d6dc}.map .r:after{content:"";position:absolute;left:50%;top:-110px;width:5px;height:54px;background:#c9d6dc}
.map .k{position:relative;text-align:center}.map .k:before{content:"";position:absolute;left:50%;top:-56px;width:5px;height:56px;background:#c9d6dc}
.map .k b{display:block;background:#e98a1b;border-radius:18px;padding:22px 0}.map .k span{display:block;height:44px;border-radius:12px;background:#e3ebee;margin:22px 26px 0}'''


def tile(src, w, h, pos='top'):
    return f'<div style="width:{w}px;height:{h}px"><img src="{(M / src).as_uri()}" style="object-position:{pos}"></div>'


def win(src):
    return f'<div style="width:1360px;height:894px"><div class="bar"><i></i><i></i><i></i></div><img src="{(M / src).as_uri()}" style="height:850px"></div>'


slide = lambda s, pos='top': tile(s, 1360, 765, pos)
slides = lambda *s: ''.join(tile(x, 1120, 630) for x in s)          # centre slide in full, neighbours run off the edge
posters = lambda *s: ''.join(tile(x, 540, 675) for x in s)          # 4:5
squares = lambda *s: ''.join(tile(x, 640, 640) for x in s)
AN, SPW, IMP, DS = 'alchemist/', 'sandy-pines/', 'impact/', 'design/'
sitemap = '<div class="map"><div class="n">Home</div><div class="r">' + '<div class="k"><b>Rider task</b><span></span><span></span><span></span></div>' * 3 + '</div></div>'
T = {  # key: (category, logo file or name, art)
    'aura-films': ('smallbiz', (L / 'aura-logo-black.webp', 'Aura Films'), win('aura/site-home.webp')),
    'bitlane': ('smallbiz', L / 'bitlane-logo-light.webp', win('bitlane/site-hero.webp')),
    'city-of-kingston': ('civic', (L / 'cok-logo.svg', 'City of Kingston'), win('kingston/proto-dashboard.webp')),
    'kingston-transit': ('civic', (L / 'kt-colour.svg', 'Kingston Transit'), sitemap),
    'kasador': ('arts', M / 'kasador' / 'logo.png', slides('kasador/nova-research.webp', 'kasador/nova-intro.webp', 'kasador/nova-process.webp')),
    'alchemist': ('arts', L / 'alchemist.png', slides(AN + 'dtf-cover.webp', AN + 'anoushka-stage.webp', AN + 'coolberg-cover.webp')),
    'anoushka': ('arts', 'Anoushka Shankar', slide(AN + 'anoushka-stage.webp')),
    'dtf': ('arts', 'Delhi Theatre Festival', slide(AN + 'dtf-elements.webp')),
    'soul-strings': ('arts', 'Soul Strings', slide(AN + 'soul-amaan.webp')),
    'legacy': ('arts', 'Lighting up the Legacy', slide(AN + 'legacy-cover.webp')),
    'folk': ('arts', 'Folk music research', slide(AN + 'folk-mame.webp')),
    'coolberg': ('brands', 'Coolberg', squares(AN + 'coolberg-xmas.webp', AN + 'coolberg-1.webp', AN + 'coolberg-2.webp')),
    'karcher': ('brands', 'Kärcher', slide(AN + 'karcher-goals.webp')),
    'sandy-pines': ('nonprofit', M / 'sandy-pines' / 'logo-spwc.webp', squares(SPW + 'post-2.webp', SPW + 'post-1.webp', SPW + 'post-3.webp')),
    'design': ('design', 'Design work', posters(IMP + 'worship.webp', DS + 'fender-poster.webp', IMP + 'uncompromised.webp')),
    'impact': ('design', 'IMPACT 2K26', posters(IMP + 'strings-coffee.webp', IMP + 'worship.webp', IMP + 'uncompromised.webp')),
    'sunday': ('design', 'Sunday Service', slides(DS + 'sunday-1.webp', DS + 'sunday-2.webp', DS + 'sunday-3.webp')),
    'fender': ('design', 'Fender', slide(DS + 'fender-poster-crop.webp', 'center')),
    'logos': ('design', 'Logos', ''.join(tile(DS + f'mark-{x}.webp', 700, 525) for x in ('nova', 'aura', 'joel'))),
    'brand-kit': ('design', 'Brand kit', slides(DS + 'kit-1.webp', DS + 'kit-6.webp', DS + 'kit-4.webp')),
    'church': ('design', 'Prayer meetings', posters(DS + 'church-2.webp', DS + 'church-1.webp')),
    'invites': ('design', 'Save the date', posters(DS + 'invite-1.webp', DS + 'invite-2.webp', DS + 'invite-4.webp')),
    'dmc': ('design', 'DMC T-shirt', slide('extras/dmc-thumb.webp', 'center')),
    'aeternum': ('design', 'Aeternum', slides(DS + 'aeternum-1.webp', DS + 'aeternum-2.webp', DS + 'aeternum-4.webp')),
    'nightwood': ('arts', 'Nightwood Theatre', win('nightwood/wire-show.webp')),
    'pitch-night': ('design', 'Innovate for Impact', squares('pitch-night/email.webp', 'pitch-night/linkedin.webp', 'pitch-night/instagram.webp')),
    'posters': ('design', 'Two posters', tile(DS + 'health-poster.webp', 560, 746) + tile(DS + 'brew-display.webp', 900, 600)),
}
for k, (cat, lab, art) in T.items():
    logo, name = lab if isinstance(lab, tuple) else (None, lab) if isinstance(lab, str) else (lab, '')
    lb = (f'<img src="{Path(logo).as_uri()}">' if logo else '') + (f'<b>{name}</b>' if name else '')
    (H / f'{k}.html').write_text(f'<!doctype html><meta charset="utf-8"><link rel="stylesheet" href="{FONT}"><style>:root{{--c:{CAT[cat]}}}{CSS}</style><div class="lab">{lb}</div><div class="art">{art}</div>', encoding='utf-8')
