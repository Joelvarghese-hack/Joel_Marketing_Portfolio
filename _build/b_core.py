"""Shared building blocks for every page: head, loader, nav, mega menu, modal, closing CTA, footer."""
import html, json, math, random

EMAIL = 'joelvoffcial101@gmail.com'
PHONE = '647-669-8325'
TEL = '+16476698325'
LINKEDIN = 'https://www.linkedin.com/in/joel-varghese-604a51184/'
FONTS = ('https://fonts.googleapis.com/css2?family=Archivo:wght@800&family=Bricolage+Grotesque:opsz,wght@12..96,400..800'
         '&family=Instrument+Serif:ital@0;1&family=Space+Mono:wght@400;700&display=swap')
LENIS = 'https://cdn.jsdelivr.net/npm/lenis@1.1.13/dist/lenis.min.js'

E = html.escape


def mark(extra=''):
    """Joel's bloom: six equal pill petals around a ring, the 120 degree petal orange.
    Six petals because each one becomes a project card in the home wheel."""
    parts = []
    for k in range(6):
        a = k * 60
        fill = ' fill="#e85526"' if a == 120 else ''
        parts.append(f'<g class="p" data-a="{a}"><rect x="-9" y="-48" width="18" height="34" rx="9" transform="rotate({a})"{fill}/></g>')
    parts.append('<circle class="hub" r="8.4" fill="none" stroke="currentColor" stroke-width="5.6"/>')
    return f'<svg viewBox="-50 -50 100 100" fill="currentColor" aria-hidden="true"{extra}>{"".join(parts)}</svg>'


def wordmark():
    return f'<span>j</span>{mark()}<span>el</span>'


FAVICON = ("data:image/svg+xml," + mark().replace('aria-hidden="true"', 'xmlns="http://www.w3.org/2000/svg"')
           .replace('fill="currentColor"', 'fill="%23161513"').replace('stroke="currentColor"', 'stroke="%23161513"').replace('#e85526', '%23e85526').replace('<', '%3C').replace('>', '%3E').replace('"', "'"))

PAGES = [  # (file, word, alt word)
    ('index.html', 'Home', 'the start'),
    ('work.html', 'Work', 'the files'),
    ('services.html', 'Services', 'the toolkit'),
    ('about.html', 'About', 'the human'),
    ('insights.html', 'Insights', 'fresh notes'),
    ('contact.html', 'Contact', 'say hi'),
]
SKILLS = [  # (slug, name, short)
    ('ux-web', 'UX & web', 'UX & web'),
    ('ads-local', 'Ads & local', 'Ads & local search'),
    ('social-content', 'Social & content', 'Social & content'),
    ('brand-partnerships', 'Partnerships', 'Brand partnerships'),
    ('ai-automation', 'AI & automation', 'AI & automation'),
]
CASES = [  # (slug, short name) — order used in menus and "next" links
    ('aura-films', 'Aura Films'),
    ('city-of-kingston', 'City of Kingston'),
    ('sandy-pines', 'Sandy Pines Wildlife'),
    ('kasador', 'Kasador × North Roast'),
    ('kingston-transit', 'Kingston Transit'),
    ('alchemist', 'Alchemist Marketing'),
]
TOOLS = ['Figma', 'Miro', 'Photoshop', 'Premiere Pro', 'Canva', 'CapCut', 'Meta Ads', 'Google Ads', 'Google Business Profile', 'Claude', 'Gemini', 'Hootsuite']

LOADER_JS = ('try{if(sessionStorage.getItem("jv:ld")||matchMedia("(prefers-reduced-motion: reduce)").matches)'
             'document.documentElement.classList.add("ld-skip");else document.documentElement.classList.add("ld-on")}catch(e){}')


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
<meta name="theme-color" content="#161513">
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
    return ('<div class="ld" aria-hidden="true"><div class="ld-bg"></div><div class="ld-mark">'
            '<span class="ld-w"><span class="ch">j</span></span>' + mark() +
            '<span class="ld-w"><span class="ch">e</span><span class="ch">l</span></span></div></div>')


def nav():
    return (f'<a class="skip" href="#main">Skip to content</a>\n'
            f'<header class="nav"><a class="brand" href="index.html" aria-label="Joel Varghese, home">{wordmark()}</a>'
            f'<a class="btn" href="#start" data-mag><span class="lbl">Start a project →</span></a>'
            f'<button class="burger" type="button" data-menu aria-expanded="false" aria-controls="menu" aria-label="Open the menu"><i></i><i></i></button></header>')


def video(src, poster, cls='', extra=''):
    c = f' class="{cls}"' if cls else ''
    return f'<video{c} muted loop playsinline preload="none" poster="{poster}" aria-hidden="true"{extra}><source data-src="{src}" type="video/mp4"></video>'


LOON = lambda cls='': video('media/loon/loon.mp4', 'media/loon/poster.webp', cls)


def menu(current):
    links = []
    for i, (f, w, alt) in enumerate(PAGES):
        cur = ' aria-current="page"' if f == current else ''
        links.append(f'<a class="mm-link" href="{f}" style="--i:{i}"{cur}><i>{i+1:02d}</i><span class="mm-word"><b>{w}</b><em>{alt}</em></span></a>')
    svcs = ''.join(f'<a class="mm-svc" href="service-{s}.html">{E(n)}<span>↗</span></a>' for s, n, _ in SKILLS)
    mq = '<span>JOEL VARGHESE ✳ MARKETING YOU CAN SEE WORKING ✳ KINGSTON, ONTARIO ✳ </span>'
    return (f'<div class="mm" id="menu" aria-hidden="true"><div class="mm-body"><div class="mm-inner">'
            f'<nav aria-label="Pages">{"".join(links)}</nav>'
            f'<div class="mm-right"><p class="microtag">Skills</p>{svcs}'
            f'<a class="mm-pill" href="#start" data-start>Start a project <b>✳</b></a>'
            f'<p class="mm-contact">EMAIL <a href="mailto:{EMAIL}">{EMAIL}</a><br>PHONE <a href="tel:{TEL}">{PHONE}</a><br><a href="{LINKEDIN}" target="_blank" rel="noopener">LINKEDIN ↗</a></p></div>'
            f'</div><div class="mm-loon" aria-hidden="true">{LOON()}</div>'
            f'<div class="mm-mq" aria-hidden="true"><div class="mq">{mq*2}</div></div></div></div>')


def modal():
    return (f'<div class="md" aria-hidden="true" role="dialog" aria-modal="true" aria-labelledby="md-h"><div class="md-veil"></div><div class="md-box">'
            f'<button class="md-x" type="button" aria-label="Close">✕</button>'
            f'<div class="md-form"><p class="microtag">Start a project</p><h3 id="md-h">Tell me what you’re <em>building.</em></h3>'
            f'<p>A few lines is plenty: the goal, the timing, what isn’t working today. It opens as an email to me, so nothing is stored on this site.</p>'
            f'<form data-to="{EMAIL}"><input name="name" placeholder="Your name" autocomplete="name" aria-label="Your name" required>'
            f'<input name="email" type="email" placeholder="Your email" autocomplete="email" aria-label="Your email" required>'
            f'<textarea name="message" rows="4" placeholder="What are we building?" aria-label="What are we building?"></textarea>'
            f'<button class="btn" type="submit" data-busy="Opening your email…" data-done="Draft ready ✳"><span class="lbl">Send it →</span></button></form>'
            f'<p class="ok">Your email app should open with the message filled in. If it didn’t, write to {EMAIL}.</p></div>'
            f'<div class="md-art" aria-hidden="true">{LOON()}<span class="microtag">Loonie · awaiting your brief</span></div></div></div>')


def cta():
    row = '<span>joel varghese</span><span>✳</span><span>start a project</span><span>✳</span>'
    return (f'<section class="cta" data-theme="light" aria-labelledby="cta-h"><div class="cta-band" aria-hidden="true">'
            f'<div class="cta-band-row">{row*3}</div><div class="cta-band-row">{row*3}</div></div>'
            f'<div class="cta-in"><p class="cta-eb"><i></i>Ready when you are</p>'
            f'<h2 class="cta-h" id="cta-h"><span class="cta-l1">Let’s make your marketing</span><span class="cta-rot">'
            f'<span class="cta-word on">work.</span><span class="cta-word">grow.</span><span class="cta-word">stick.</span></span></h2>'
            f'<p class="cta-sub">Tell me what you’re working on. I’ll reply within one business day with a plan, not a pitch.</p>'
            f'<div class="cta-row"><a class="cta-go" href="#start" data-mag>Start a project <span class="arr">→</span></a><a class="cta-ghost" href="work.html">See the work</a></div>'
            f'<p class="cta-trust"><span>Reply in 1 business day</span><span>Kingston, Ontario</span></p></div></section>')


def topo():
    rnd = random.Random(7)
    paths = []
    for k in range(16):
        y0 = 30 + k * 50
        ph = [rnd.uniform(0, 6.28) for _ in range(3)]
        pts = []
        for i in range(0, 25):
            x = -60 + i * 55
            y = y0 + 22 * math.sin(i * .45 + ph[0]) + 12 * math.sin(i * .9 + ph[1]) + 6 * math.sin(i * 1.7 + ph[2])
            pts.append((x, y))
        d = f'M{pts[0][0]:.0f} {pts[0][1]:.0f}'
        for a, b in zip(pts, pts[1:]):
            d += f' Q{a[0]:.0f} {a[1]:.0f} {(a[0]+b[0])/2:.0f} {(a[1]+b[1])/2:.0f}'
        paths.append(f'<path d="{d}"/>')
    return f'<svg class="ft-topo" viewBox="0 0 1200 800" preserveAspectRatio="xMidYMid slice" aria-hidden="true">{"".join(paths)}</svg>'


def footer():
    pages = ''.join(f'<a href="{f}">{w}</a>' for f, w, _ in PAGES)
    cases = ''.join(f'<a class="sm" href="case-{s}.html">{E(n)}</a>' for s, n in CASES[:4])
    skills = ''.join(f'<a href="service-{s}.html">{E(n)}</a>' for s, n, _ in SKILLS)
    tools = ''.join(f'<span class="lg">{E(t)}</span>' for t in TOOLS)
    return (f'<div class="ft-wrap"><footer class="ft" data-theme="dark">{topo()}'
            f'<div class="ft-top"><a class="wordmark" href="index.html" aria-label="Joel Varghese, home">{wordmark()}</a>'
            f'<div class="right"><a class="btn" href="#start" data-mag><span class="lbl">Start a project →</span></a>'
            f'<button class="ft-burger" type="button" data-menu aria-expanded="false" aria-controls="menu" aria-label="Open the menu"><i></i><i></i></button></div></div>'
            f'<div class="ft-head"><h2>Made in <em>Kingston.</em><br>Built to <span class="sig-word"><em>grow.</em>'
            f'<svg class="sig" viewBox="0 0 300 60" aria-hidden="true"><path pathLength="1" d="M8 38 C 62 14, 118 54, 168 30 S 252 16, 288 32"/><circle cx="288" cy="32"/></svg></span></h2></div>'
            f'<div class="ft-cols"><div class="ft-col"><p class="label">Pages</p>{pages}<p class="label sub">Case files</p>{cases}</div>'
            f'<div class="ft-loon" aria-hidden="true">{LOON()}</div>'
            f'<div class="ft-col"><p class="label">Skills</p>{skills}<p class="label sub">Elsewhere</p>'
            f'<a class="sm" href="{LINKEDIN}" target="_blank" rel="noopener">LinkedIn ↗</a><a class="sm" href="mailto:{EMAIL}">{EMAIL}</a><a class="sm" href="tel:{TEL}">{PHONE}</a></div></div>'
            f'<div class="ft-cta"><button type="button" data-start>Start a project <span>+</span></button></div>'
            f'<div class="ft-tools" aria-label="Tools I work with"><div class="track">{tools}{tools}</div></div>'
            f'<div class="ft-bottom"><p>© <span data-year>2026</span> <b>Joel Varghese</b> · Kingston, Ontario</p>'
            f'<div class="links"><a href="privacy.html">Privacy</a><a href="contact.html">Contact</a><a href="{LINKEDIN}" target="_blank" rel="noopener">LinkedIn</a></div></div>'
            f'</footer></div>')


def page(file, title, desc, body, extra_head='', with_cta=True):
    return (head(title, desc, extra_head) + '\n<body>\n' + loader() + '\n' + nav() + '\n' + menu(file) + '\n'
            + f'<main id="main">\n{body}\n' + (cta() if with_cta else '') + '\n</main>\n' + footer() + '\n' + modal() + '\n</body>\n</html>\n')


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
    return f'<p class="eb"{" data-rv" if rv else ""}><i aria-hidden="true"></i>{text}</p>'


def faq(items, title='Fair <em>questions.</em>', light=False, eyebrow='Questions', ask=True):
    qs = []
    for i, (q, a) in enumerate(items):
        qs.append(f'<details class="fq-q"><summary><span class="fq-n">{i+1:02d}</span><span class="fq-qt">{q}</span><span class="fq-ic" aria-hidden="true"></span></summary>'
                  f'<div class="fq-a"><p>{a}</p></div></details>')
    asktxt = (f'<p class="fq-ask">Something else? <a href="#start" data-start>Ask me directly →</a></p>' if ask else '')
    return (f'<section class="fq{" light" if light else ""}" data-theme="{"light" if light else "dark"}" aria-label="Questions"><div class="fq-w">'
            f'<div class="fq-side">{eb(eyebrow)}<h2 class="fq-h2" data-split>{title}</h2>{asktxt}</div>'
            f'<div class="fq-list">{"".join(qs)}</div></div></section>')
