"""Shared building blocks for every page: head, loader, nav, mega menu, modal, closing CTA, footer."""
import html, json, math, random

EMAIL = 'joelvoffcial101@gmail.com'
PHONE = '647-669-8325'
TEL = '+16476698325'
LINKEDIN = 'https://www.linkedin.com/in/joel-varghese-604a51184/'
FONTS = ('https://fonts.googleapis.com/css2?family=Schibsted+Grotesk:wght@400..900'
         '&family=Newsreader:ital,opsz,wght@0,6..72,400;1,6..72,300..700&family=IBM+Plex+Mono:wght@400;500;700&display=swap')
LENIS = 'https://cdn.jsdelivr.net/npm/lenis@1.1.13/dist/lenis.min.js'

E = html.escape


# ---- the compass "o": a rose with a buoy-orange north needle, sized to the real "o" of Schibsted Grotesk 800 ----
RING_W = 16.5


def _P(r, deg):
    t = math.radians(deg)
    return (50 + r * math.sin(t), 50 - r * math.cos(t))


def _kite(deg, ln, hw, c1, c2, off=0.0):
    tip, l, r, o = _P(ln + off, deg), _P(hw, deg - 90), _P(hw, deg + 90), _P(off, deg)
    l = (l[0] + o[0] - 50, l[1] + o[1] - 50)
    r = (r[0] + o[0] - 50, r[1] + o[1] - 50)
    f = lambda q: f'{q[0]:.2f} {q[1]:.2f}'
    return f'<path d="M{f(o)}L{f(l)}L{f(tip)}z"{c1}/><path d="M{f(o)}L{f(r)}L{f(tip)}z"{c2}/>'


def mark(big=False, colors=None, extra=''):
    """The compass rose. Classes let CSS colour it for light and dark grounds; `colors` inlines fills (favicon).
    .cn is the needle group (it turns), .cn-n/.cn-e/.cn-s/.cn-w are the four points (they slide out on the dark screen)."""
    R = 50 - RING_W / 2 - .5
    L = 50 - RING_W - .5 - .8
    at = (lambda role: f' fill="{colors[role]}"') if colors else (lambda role: f' class="{role}"')
    ring = (f'<circle class="rg" cx="50" cy="50" r="{R:g}" fill="none" stroke-width="{RING_W:g}"'
            + (f' stroke="{colors["k2"]}"' if colors else '') + '/>')
    hi = ''
    if big:
        p1, p2 = _P(R, -62), _P(R, -18)
        hi = (f'<path class="hi" d="M{p1[0]:.2f} {p1[1]:.2f}A{R:g} {R:g} 0 0 1 {p2[0]:.2f} {p2[1]:.2f}" fill="none" '
              f'stroke-width="{RING_W * .28:.2f}" stroke-linecap="round"/>')
    diag = ''.join(_kite(d, L * .5, 3.4, at('k1'), at('k2')) for d in (45, 135, 225, 315))
    pts = (f'<g class="cn-e">{_kite(90, L * .7, 7, at("k1"), at("k2"))}</g>'
           f'<g class="cn-w">{_kite(270, L * .7, 7, at("k1"), at("k2"))}</g>'
           f'<g class="cn-s">{_kite(180, L, 9.5, at("k1"), at("k2"))}</g>'
           f'<g class="cn-n">{_kite(0, 49.4, 9.5, at("n1"), at("n2"))}</g>')
    hub = (f'<circle class="hb" cx="50" cy="50" r="3.2" stroke-width="1.44"'
           + (f' fill="{colors["hb"]}" stroke="{colors["k2"]}"' if colors else '') + '/>')
    bg = f'<circle cx="50" cy="50" r="44" fill="{colors["bg"]}"/>' if colors and colors.get('bg') else ''
    dg = f'<g class="cd">{diag}</g>' if big else ''
    return (f'<svg class="cmp{" big" if big else ""}" viewBox="0 0 100 100" aria-hidden="true"{extra}>'
            f'{bg}{ring}{hi}<g class="cn">{dg}{pts}{hub}</g></svg>')


def wordmark():
    return f'<span class="wm"><span>j</span><span class="wm-o">{mark()}</span><span>el</span></span>'


_FAV = mark(colors=dict(k1='#4a535a', k2='#13171a', n1='#e1531e', n2='#a93a14', hb='#f4f0e7', bg='#f4f0e7'))
FAVICON = ('data:image/svg+xml,' + _FAV.replace('class="cmp" ', '').replace('aria-hidden="true"', 'xmlns="http://www.w3.org/2000/svg"')
           .replace('#', '%23').replace('<', '%3C').replace('>', '%3E').replace('"', "'"))

PAGES = [  # (file, word, live count shown beside it in the menu)
    ('index.html', 'Home', 'Start here'),
    ('portfolio.html', 'Portfolio', '12 projects'),
    ('services.html', 'Services', '5 skills'),
    ('about.html', 'About', 'Kingston, ON'),
    ('insights.html', 'Insights', '7 notes'),
    ('contact.html', 'Contact', 'Replies in 1 day'),
]
SKILLS = [  # (slug, name, short)
    ('ux-web', 'UX & web', 'UX & web'),
    ('ads-local', 'Ads & local', 'Ads & local search'),
    ('social-content', 'Social & content', 'Social & content'),
    ('brand-partnerships', 'Partnerships', 'Brand partnerships'),
    ('ai-automation', 'AI & automation', 'AI & automation'),
]
CASES = [  # (slug, short name): order used in menus, "next" links and the footer
    ('aura-films', 'Aura Films'),
    ('bitlane', 'Bitlane Relocations'),
    ('city-of-kingston', 'City of Kingston'),
    ('alchemist', 'Alchemist · Au-ntourage'),
    ('sandy-pines', 'Sandy Pines Wildlife'),
    ('kasador', 'Kasador'),
    ('impact-2k26', 'IMPACT 2K26'),
    ('kingston-transit', 'Kingston Transit'),
]
TOOLS = ['Figma', 'Miro', 'Photoshop', 'Premiere Pro', 'Canva', 'CapCut', 'Meta Ads', 'Google Ads', 'Google Business Profile', 'Claude', 'Gemini', 'Hootsuite']

LOADER_JS = ('try{var d=document.documentElement;if(matchMedia("(prefers-reduced-motion: reduce)").matches)d.classList.add("ld-skip");'
             'else{d.classList.add("ld-on");if(sessionStorage.getItem("jv:ld"))d.classList.add("ld-quick")}}catch(e){}')


def head(title, desc, extra_head=''):
    return f'''<!doctype html>
<html lang="en-CA">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{E(title)}</title>
<meta name="description" content="{E(desc)}">
<meta property="og:title" content="{E(title)}">
<meta property="og:description" content="{E(desc)}">
<meta property="og:type" content="website">
<meta name="theme-color" content="#13171a">
<link rel="icon" href="{FAVICON}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="{FONTS}">
<script>{LOADER_JS}</script>
<link rel="stylesheet" href="assets/site.css">
<script defer src="{LENIS}"></script>
<script defer src="assets/site.js"></script>
{extra_head}</head>'''


def loader():
    # a roller blind with the compass on it: the needle hunts, finds north, spins, then the blind rolls up
    # and the compass rolls into the "o" of the nav wordmark
    return ('<div class="ld"><div class="ld-blind" aria-hidden="true"></div><div class="ld-bar" aria-hidden="true"><i></i></div>'
            f'<div class="ld-c" aria-hidden="true">{mark(big=True)}</div><p class="ld-cap" aria-hidden="true">Finding north</p>'
            '<button class="ld-skip" type="button">Skip the intro</button></div>')


def nav():
    return (f'<a class="skip" href="#main">Skip to content</a>\n'
            f'<header class="nav"><a class="brand" href="index.html" aria-label="Joel Varghese, home">{wordmark()}</a>'
            f'<div class="nav-r"><a class="pill pill-go" href="#start" data-mag><span class="lbl">Work with me →</span></a>'
            f'<button class="pill pill-menu" type="button" data-menu aria-expanded="false" aria-controls="menu">'
            f'<span class="lbl"><span class="pm-t">Menu</span><span class="pm-t">Close</span></span><span class="pm-d" aria-hidden="true"><i></i><i></i></span></button></div></header>')


def video(src, poster, cls='', extra=''):
    c = f' class="{cls}"' if cls else ''
    return f'<video{c} muted loop playsinline preload="none" poster="{poster}" aria-hidden="true"{extra}><source data-src="{src}" type="video/mp4"></video>'


# Kip, the TV-head robot. Screen boxes are % of each pose image (left, top, width, height, tilt in degrees).
KIP_SCREENS = {'a': (18.83, 18.43, 41.75, 28.25, .7), 'b': (20.97, 18.29, 42.69, 28.53, 3.5)}
ROOM_SCREEN = (50.36, 52.38, 20.91, 14.52, 0)


def kip_screen(box, pose=''):
    x, y, w, h, r = box
    p = f' data-pose="{pose}"' if pose else ''
    return (f'<span class="kip-scr"{p} style="left:{x}%;top:{y}%;width:{w}%;height:{h}%;transform:rotate({r}deg)">'
            '<span class="kip-face"><i class="kip-eye"></i><i class="kip-eye"></i></span></span>')


def kip(cls=''):
    # standalone Kip: idle and waving poses stacked, glowing eyes drawn on the screen so they can follow the cursor
    c = f' {cls}' if cls else ''
    # the pad stays put; the body (.kip-bod) is what hops, spins and tips over
    return (f'<div class="kip{c}" data-kip aria-hidden="true"><i class="kip-pad"></i><div class="kip-bod">'
            '<img class="kip-a" src="media/robot/kip.webp" alt="" width="551" height="760" loading="lazy" decoding="async" draggable="false">'
            '<img class="kip-b" src="media/robot/kip-wave.webp" alt="" width="551" height="760" loading="lazy" decoding="async" draggable="false">'
            f'{kip_screen(KIP_SCREENS["a"], "a")}{kip_screen(KIP_SCREENS["b"], "b")}'
            '<i class="kip-spin"></i><i class="kip-ant"></i></div></div>')


def room(cls='', lazy=True, sizes='(max-width: 860px) 100vw, 50vw'):
    # Kip at Joel's desk at night, City Hall across the harbour; eyes are live on the robot's screen
    c = f' {cls}' if cls else ''
    l = ' loading="lazy"' if lazy else ''
    return (f'<div class="room{c}" data-kip>'
            f'<img src="media/contact/room-1400.webp" srcset="media/contact/room-800.webp 800w, media/contact/room-1400.webp 1400w" sizes="{sizes}" '
            f'alt="Kip the robot sitting on a desk by a window, Kingston City Hall lit up across the harbour at night" width="1400" height="1751"{l} decoding="async" draggable="false">'
            f'{kip_screen(ROOM_SCREEN)}</div>')


def menu(current):
    links = []
    for i, (f, w, cnt) in enumerate(PAGES):
        cur = ' aria-current="page"' if f == current else ''
        links.append(f'<a class="mm-link" href="{f}" style="--i:{i}"{cur}><span class="mm-word"><b>{w}</b><em>{w}</em></span>'
                     f'<small class="mm-n">{E(cnt)}</small></a>')
    svcs = ''.join(f'<a class="mm-svc" href="service-{s}.html"><i>{k + 1}</i>{E(n)}<span>↗</span></a>' for k, (s, n, _) in enumerate(SKILLS))
    # data-lenis-prevent: smooth scroll is paused while the menu is open, so let the menu scroll natively on small screens
    return (f'<div class="mm" id="menu" aria-hidden="true"><div class="mm-body" data-lenis-prevent><div class="mm-inner">'
            f'<nav aria-label="Pages">{"".join(links)}</nav>'
            f'<div class="mm-right"><p class="mm-h">Services</p>{svcs}'
            f'<a class="mm-pill" href="#start" data-start>Work with me <b>→</b></a>'
            f'<p class="mm-contact"><a href="mailto:{EMAIL}">{EMAIL}</a><a href="tel:{TEL}">{PHONE}</a><a href="{LINKEDIN}" target="_blank" rel="noopener">LinkedIn ↗</a></p></div>'
            f'</div><div class="mm-kip">{kip()}</div></div></div>')


def modal():
    return (f'<div class="md" aria-hidden="true" role="dialog" aria-modal="true" aria-labelledby="md-h"><div class="md-veil"></div><div class="md-box" data-lenis-prevent>'
            f'<button class="md-x" type="button" aria-label="Close">✕</button>'
            f'<div class="md-form"><h3 id="md-h">What are you <em>working on?</em></h3>'
            f'<p>A few lines is plenty: the goal, the timing, what isn’t working today. It opens as an email to me, so nothing is stored on this site.</p>'
            f'<form data-to="{EMAIL}"><input name="name" placeholder="Your name" autocomplete="name" aria-label="Your name" required>'
            f'<input name="email" type="email" placeholder="Your email" autocomplete="email" aria-label="Your email" required>'
            f'<textarea name="message" rows="4" placeholder="What do you need help with?" aria-label="What do you need help with?"></textarea>'
            f'<button class="btn" type="submit" data-busy="Opening your email…" data-done="Draft ready ✓"><span class="lbl">Send it →</span></button></form>'
            f'<p class="ok">Your email app should open with the message filled in. If it didn’t, write to {EMAIL}.</p></div>'
            f'<div class="md-art" aria-hidden="true">{room(sizes="(max-width: 720px) 1px, 540px")}</div></div></div>')


CONTOURS = ('<svg class="cta-map" viewBox="0 0 1200 520" preserveAspectRatio="xMidYMid slice" aria-hidden="true">'
            '<path d="M-20 92C150 40 300 118 470 88S760 22 930 70 1130 128 1230 96"/><path d="M-20 128C160 82 310 150 480 122S770 62 940 104 1140 160 1230 132"/>'
            '<path d="M-20 400C170 430 330 368 520 392S820 456 1000 420 1170 386 1230 404"/><path d="M-20 438C180 462 340 404 530 428S830 490 1010 456 1180 424 1230 442"/>'
            '<ellipse cx="150" cy="300" rx="120" ry="58"/><ellipse cx="150" cy="300" rx="78" ry="34"/>'
            '<ellipse cx="1060" cy="282" rx="128" ry="62"/><ellipse cx="1060" cy="282" rx="86" ry="38"/><ellipse cx="1060" cy="282" rx="42" ry="16"/></svg>')
PIN = ('<svg class="cta-pin" viewBox="0 0 32 44" aria-hidden="true"><path d="M16 1C7.7 1 1 7.6 1 15.8 1 27 16 43 16 43S31 27 31 15.8C31 7.6 24.3 1 16 1Z"/>'
       '<circle cx="16" cy="15.5" r="6.2"/><circle class="in" cx="16" cy="15.5" r="2.6"/></svg>')


def cta():
    return (f'<section class="cta" data-theme="light" aria-labelledby="cta-h"><div class="cta-card">{CONTOURS}'
            f'<div class="cta-in"><h2 class="cta-h" id="cta-h" data-rv>Let’s put your business on the <em>map.{PIN}</em></h2>'
            f'<p class="cta-sub" data-rv>Tell me where you are and what you need. You’ll hear back by the next business day, with honest next steps.</p>'
            f'<div class="cta-row" data-rv><a class="cta-go" href="#start" data-mag><span class="lbl">Work with me <span class="arr">→</span></span></a>'
            f'<a class="cta-ghost" href="portfolio.html">See my portfolio</a></div>'
            f'<p class="cta-trust" data-rv><i aria-hidden="true"></i>Kingston, Ontario · Replies by the next business day</p></div></div></section>')


def footer():
    pages = ''.join(f'<a href="{f}">{w}</a>' for f, w, _ in PAGES)
    cases = ''.join(f'<a href="case-{s}.html">{E(n)}</a>' for s, n in CASES[:4])
    return (f'<div class="ft-wrap"><footer class="ft" data-theme="dark">'
            f'<div class="ft-main"><div class="ft-lead"><a class="ft-wm" href="index.html" aria-label="Joel Varghese, home">{wordmark()}</a>'
            f'<p class="ft-h">Based in Kingston, working across <em>Ontario.</em></p>'
            f'<a class="pill pill-go ft-go" href="#start" data-mag><span class="lbl">Work with me →</span></a></div>'
            f'<nav class="ft-col" aria-label="Pages"><p class="ft-l">Pages</p>{pages}</nav>'
            f'<nav class="ft-col" aria-label="Case files"><p class="ft-l">Case files</p>{cases}</nav>'
            f'<div class="ft-col"><p class="ft-l">Elsewhere</p><a href="{LINKEDIN}" target="_blank" rel="noopener">LinkedIn ↗</a>'
            f'<a href="mailto:{EMAIL}">{EMAIL.replace("@", "<wbr>@")}</a><a href="tel:{TEL}">{PHONE}</a></div>'
            f'<div class="ft-kip"><p class="ft-say">Thanks for scrolling this far. <a href="#start" data-start>Say hi?</a></p>{kip("ft-k")}</div></div>'
            f'<div class="ft-bottom"><p>© <span data-year>2026</span> Joel Varghese. Original words, design and art. Please don’t copy.</p>'
            f'<div class="links"><a href="privacy.html">Privacy</a><a href="terms.html">Terms</a><a href="cookies.html">Cookies</a><button type="button" data-cookie-prefs>Cookie settings</button></div></div>'
            f'</footer></div>')


def page(file, title, desc, body, extra_head='', with_cta=True):
    return (head(title, desc, extra_head) + '\n<body>\n' + loader() + '\n' + nav() + '\n' + menu(file) + '\n'
            + f'<main id="main">\n{body}\n' + (cta() if with_cta else '') + '\n</main>\n' + footer() + '\n' + modal() + '\n' + scroll_pill() + consent() + '\n</body>\n</html>\n')


def scroll_pill():
    # a slowly turning badge: "Scroll · All aboard" on the way down, "Back to the top" once you are past halfway
    ring = lambda txt, cls: (f'<text class="{cls}"><textPath href="#scrl-p" startOffset="0">{txt}</textPath></text>')
    return ('<button class="scrl" type="button" data-scrl aria-label="Scroll down"><svg class="scrl-ring" viewBox="0 0 100 100" aria-hidden="true">'
            '<defs><path id="scrl-p" d="M50 50m-37 0a37 37 0 1 1 74 0a37 37 0 1 1-74 0"/></defs>'
            + ring('SCROLL · ALL ABOARD · SCROLL · ALL ABOARD ·', 'dn') + ring('BACK TO THE TOP · BACK TO THE TOP ·', 'upt') +
            '</svg><svg class="scrl-a" viewBox="0 0 12 16" aria-hidden="true"><path d="M6 1v13M1.5 9.5 6 14l4.5-4.5"/></svg></button>')


def consent():
    # cookie choice: analytics only load after Yes, and No is as easy as Yes
    return ('<div class="ck" role="dialog" aria-modal="false" aria-labelledby="ck-p" hidden>'
            '<p id="ck-p">A quick note on cookies: analytics only, and only if you say yes. <a href="cookies.html">Cookie policy</a></p>'
            '<div class="ck-row"><button type="button" class="ck-no" data-ck="no">No thanks</button><button type="button" class="ck-yes" data-ck="yes">Yes</button></div></div>')


def img(src, alt, w, h, cls='', lazy=True, extra=''):
    c = f' class="{cls}"' if cls else ''
    l = ' loading="lazy" decoding="async"' if lazy else ' decoding="async"'
    return f'<img{c} src="{src}" alt="{E(alt)}" width="{w}" height="{h}"{l}{extra}>'


def sk(src, alt, w, h, cls='', lazy=True):
    """Image wrapped in the skeleton shimmer that hands off to the picture."""
    c = f' {cls}' if cls else ''
    return f'<span class="sk{c}">{img(src, alt, w, h, lazy=lazy)}</span>'


ARROW = '<svg viewBox="0 0 24 24" width="16" height="16" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>'
ARROW_UR = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M7 17 17 7M8 7h9v9"/></svg>'
SEARCH = '<svg viewBox="0 0 24 24" width="17" height="17" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><circle cx="11" cy="11" r="6.5"/><path d="m20 20-4.2-4.2"/></svg>'


def eb(text, rv=True):
    # eyebrow labels were removed site-wide on request; kept as a no-op so callers stay simple
    return ''


def faq(items, title='Good to <em>know.</em>', light=False, eyebrow='Questions', ask=True):
    qs = []
    for i, (q, a) in enumerate(items):
        qs.append(f'<details class="fq-q"><summary><span class="fq-n">{i+1:02d}</span><span class="fq-qt">{q}</span><span class="fq-ic" aria-hidden="true"></span></summary>'
                  f'<div class="fq-a"><p>{a}</p></div></details>')
    asktxt = (f'<p class="fq-ask">Something else? <a href="#start" data-start>Ask me directly →</a></p>' if ask else '')
    return (f'<section class="fq{" light" if light else ""}" data-theme="{"light" if light else "dark"}" aria-label="Questions"><div class="fq-w">'
            f'<div class="fq-side">{eb(eyebrow)}<h2 class="fq-h2" data-split>{title}</h2>{asktxt}</div>'
            f'<div class="fq-list">{"".join(qs)}</div></div></section>')
