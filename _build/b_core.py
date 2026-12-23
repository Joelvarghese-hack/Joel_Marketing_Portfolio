"""Shared building blocks for every page: head, loader, nav, mega menu, modal, closing CTA, footer."""
import html, json, math, random

EMAIL = 'joelvoffcial101@gmail.com'
PHONE = '647-669-8325'
TEL = '+16476698325'
LINKEDIN = 'https://www.linkedin.com/in/joel-varghese-604a51184/'
INSTAGRAM = 'https://www.instagram.com/joelvarghese007/'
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


_FAV = mark(colors=dict(k1='#3b6b8e', k2='#0b2438', n1='#e1531e', n2='#a93a14', hb='#f4f0e7', bg='#f4f0e7'))
FAVICON = ('data:image/svg+xml,' + _FAV.replace('class="cmp" ', '').replace('aria-hidden="true"', 'xmlns="http://www.w3.org/2000/svg"')
           .replace('#', '%23').replace('<', '%3C').replace('>', '%3E').replace('"', "'"))

PAGES = [  # (file, word, live count shown beside it in the menu)
    ('index.html', 'Home', 'Start here'),
    ('portfolio.html', 'Portfolio', '22 projects'),
    ('skills.html', 'Skills', '6 skills'),
    ('about.html', 'About', 'Kingston, ON'),
    ('insights.html', 'Insights', '7 notes'),
    ('contact.html', 'Contact', 'Replies in 1 day'),
]
SKILLS = [  # (slug, name, short)
    ('ux-web', 'UX & web', 'UX & web'),
    ('design-brand', 'Design & brand', 'Design & brand'),
    ('social-content', 'Social & content', 'Social & content'),
    ('influencer', 'Influencer marketing', 'Influencer marketing'),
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
    ('design', 'Design work'),
    ('nightwood-theatre', 'Nightwood Theatre'),
    ('kingston-transit', 'Kingston Transit'),
]
TOOLS = ['Figma', 'Miro', 'Photoshop', 'Premiere Pro', 'Canva', 'CapCut', 'Claude', 'Claude Code', 'Gemini', 'Hootsuite']

LOADER_JS = ('try{var d=document.documentElement;if(matchMedia("(prefers-reduced-motion: reduce)").matches)d.classList.add("ld-none");'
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
<meta name="theme-color" content="#0b2438">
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
            f'<header class="nav"><div class="nav-b" aria-hidden="true"><i></i><i></i><i></i><i></i></div><a class="brand" href="index.html" aria-label="Joel Varghese, home">{wordmark()}</a>'
            f'<div class="nav-r"><a class="pill pill-go" href="#start" data-mag><span class="lbl">Let’s talk →</span></a>'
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
            '<img class="kip-b kip-arm" src="media/robot/kip-wave-arm.webp" alt="" width="551" height="760" loading="lazy" decoding="async" draggable="false">'
            '<img class="kip-b" src="media/robot/kip-wave-body.webp" alt="" width="551" height="760" loading="lazy" decoding="async" draggable="false">'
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
    svcs = ''.join(f'<a class="mm-svc" href="skill-{s}.html"><i>{k + 1}</i>{E(n)}<span>↗</span></a>' for k, (s, n, _) in enumerate(SKILLS))
    # data-lenis-prevent: smooth scroll is paused while the menu is open, so let the menu scroll natively on small screens
    return (f'<div class="mm" id="menu" aria-hidden="true"><div class="mm-body" data-lenis-prevent><div class="mm-inner">'
            f'<nav aria-label="Pages">{"".join(links)}</nav>'
            f'<div class="mm-right"><p class="mm-h">Skills</p>{svcs}'
            f'<a class="mm-pill" href="#start" data-start>Let’s talk <b>→</b></a>'
            f'<p class="mm-contact"><a href="mailto:{EMAIL}">{EMAIL}</a><a href="tel:{TEL}">{PHONE}</a><a href="{LINKEDIN}" target="_blank" rel="noopener">LinkedIn ↗</a><a href="{INSTAGRAM}" target="_blank" rel="noopener">Instagram ↗</a></p></div>'
            f'</div><div class="mm-kip">{kip()}</div></div></div>')


ICONS = dict(
    mail='<path d="M3.5 5.5h17a1.5 1.5 0 0 1 1.5 1.5v10a1.5 1.5 0 0 1-1.5 1.5h-17A1.5 1.5 0 0 1 2 17V7a1.5 1.5 0 0 1 1.5-1.5Z"/><path d="m2.6 6.6 9.4 7 9.4-7"/>',
    phone='<path d="M6.2 2.8 9 2.5l2 4.9-2.3 1.9a13.6 13.6 0 0 0 6 6l1.9-2.3 4.9 2-.3 2.8a3 3 0 0 1-3 2.7A15.6 15.6 0 0 1 3.500 5.800a3 3 0 0 1 2.700-3Z"/>',
    linkedin='<path class="f" d="M4.980 3.500A2.480 2.480 0 1 1 5 8.460 2.480 2.480 0 0 1 4.980 3.500ZM2.800 9.900h4.350V21.500H2.800ZM9.700 9.900h4.170v1.600h.06c.58-1.100 2-2.050 4.120-2.050 4.400 0 5.150 2.700 5.150 6.300v5.750h-4.350v-5.100c0-1.220 0-2.800-1.750-2.800s-2.050 1.330-2.050 2.700v5.200H9.700Z"/>',
    instagram='<rect x="2.800" y="2.800" width="18.400" height="18.400" rx="5.200"/><circle cx="12" cy="12" r="4.300"/><circle class="f" cx="17.200" cy="6.800" r="1.250"/>')


def icon(k):
    return f'<svg class="ic" viewBox="0 0 24 24" aria-hidden="true">{ICONS[k]}</svg>'


def reach(cls=''):
    """Email in large, then phone, LinkedIn and Instagram, each with its icon."""
    way = lambda k, href, a, b, out: (f'<li><a class="rc-a" href="{href}"{" target=\"_blank\" rel=\"noopener\"" if out else ""}><span class="rc-i">{icon(k)}</span>'
                                      f'<span><b>{a}</b><small>{b}</small></span></a></li>')
    return (f'<div class="rc {cls}"><a class="rc-mail" href="mailto:{EMAIL}"><span class="rc-i">{icon("mail")}</span><span class="rc-t">{EMAIL.replace("@", "<wbr>@")}</span></a><ul>'
            + way('phone', f'tel:{TEL}', PHONE, 'Call or text', 0) + way('linkedin', LINKEDIN, 'LinkedIn', 'joel-varghese', 1)
            + way('instagram', INSTAGRAM, 'Instagram', '@joelvarghese007', 1) + '</ul></div>')


def modal():
    return (f'<div class="md" aria-hidden="true" role="dialog" aria-modal="true" aria-labelledby="md-h"><div class="md-veil"></div><div class="md-box" data-lenis-prevent>'
            f'<button class="md-x" type="button" aria-label="Close">✕</button>'
            f'<div class="md-form"><h3 id="md-h">Come and <em>say hello.</em></h3>'
            f'<p>Tell me about the team, the role or something you saw here. I read every message myself.</p>{reach("rc-s")}</div>'
            f'<div class="md-art" aria-hidden="true">{room(sizes="(max-width: 720px) 1px, 540px")}</div></div></div>')


WALL = '<img class="cta-wall" src="media/wall/limestone.webp" alt="" width="1800" height="1012" loading="lazy" decoding="async">'
PIN = ('<svg class="cta-pin" viewBox="0 0 32 44" aria-hidden="true"><path d="M16 1C7.7 1 1 7.6 1 15.8 1 27 16 43 16 43S31 27 31 15.8C31 7.6 24.3 1 16 1Z"/>'
       '<circle cx="16" cy="15.5" r="6.2"/><circle class="in" cx="16" cy="15.5" r="2.6"/></svg>')


def cta():
    return (f'<section class="cta" data-theme="light" aria-labelledby="cta-h"><div class="cta-card">{WALL}'
            f'<div class="cta-in"><h2 class="cta-h" id="cta-h" data-rv>Put me on your <em>map.{PIN}</em></h2>'
            f'<p class="cta-sub" data-rv>If you’re hiring for marketing, content, design or UX, I’d like to hear about the team and the work.</p>'
            f'<div class="cta-row" data-rv><a class="cta-go" href="#start" data-mag><span class="lbl">Let’s talk <span class="arr">→</span></span></a>'
            f'<a class="cta-ghost" href="portfolio.html">See my portfolio</a></div>'
            f'<p class="cta-trust" data-rv><i aria-hidden="true"></i>Kingston, Ontario · Replies by the next business day</p></div></div></section>')


def footer():
    pages = ''.join(f'<a href="{f}">{w}</a>' for f, w, _ in PAGES)
    cases = ''.join(f'<a href="case-{s}.html">{E(n)}</a>' for s, n in CASES[:4])
    return (f'<div class="ft-wrap"><footer class="ft" data-theme="dark">'
            f'<div class="ft-main"><div class="ft-lead"><a class="ft-wm" href="index.html" aria-label="Joel Varghese, home">{wordmark()}</a>'
            f'<p class="ft-h">Based in Kingston, working across <em>Ontario.</em></p>'
            f'<a class="pill pill-go ft-go" href="#start" data-mag><span class="lbl">Let’s talk →</span></a></div>'
            f'<nav class="ft-col" aria-label="Pages"><p class="ft-l">Pages</p>{pages}</nav>'
            f'<nav class="ft-col" aria-label="Case files"><p class="ft-l">Case files</p>{cases}</nav>'
            f'<div class="ft-col"><p class="ft-l">Elsewhere</p><a href="{LINKEDIN}" target="_blank" rel="noopener">LinkedIn ↗</a><a href="{INSTAGRAM}" target="_blank" rel="noopener">Instagram ↗</a>'
            f'<a href="mailto:{EMAIL}">{EMAIL.replace("@", "<wbr>@")}</a><a href="tel:{TEL}">{PHONE}</a></div>'
            f'<div class="ft-kip"><p class="ft-say">Thanks for scrolling this far. <a href="#start" data-start>Say hi?</a></p>{kip("ft-k")}</div></div>'
            f'<div class="ft-bottom"><p>© <span data-year>2026</span> Joel Varghese</p>'
            f'<div class="links"><a href="terms.html">Terms &amp; conditions</a><a href="privacy.html">Privacy policy</a></div></div>'
            f'</footer></div>')


def page(file, title, desc, body, extra_head='', with_cta=True):
    return (head(title, desc, extra_head) + '\n<body>\n' + loader() + '\n' + nav() + '\n' + menu(file) + '\n'
            + f'<main id="main">\n{body}\n' + (cta() if with_cta else '') + '\n</main>\n' + footer() + '\n' + modal() + '\n' + scroll_pill() + '\n</body>\n</html>\n')


def scroll_pill():
    # one fixed button: scrolls down a screen, then back to the top once you are past halfway
    return ('<button class="scrl" type="button" data-scrl aria-label="Scroll down"><svg class="scrl-a" viewBox="0 0 12 16" aria-hidden="true">'
            '<path d="M6 1v13M1.5 9.5 6 14l4.5-4.5"/></svg></button>')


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
