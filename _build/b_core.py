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
    ('portfolio.html', 'Portfolio', 'the files'),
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
    return (f'<div class="kip{c}" data-kip aria-hidden="true">'
            '<img class="kip-a" src="media/robot/kip.webp" alt="" width="551" height="760" loading="lazy" decoding="async" draggable="false">'
            '<img class="kip-b" src="media/robot/kip-wave.webp" alt="" width="551" height="760" loading="lazy" decoding="async" draggable="false">'
            f'{kip_screen(KIP_SCREENS["a"], "a")}{kip_screen(KIP_SCREENS["b"], "b")}</div>')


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
    for i, (f, w, alt) in enumerate(PAGES):
        cur = ' aria-current="page"' if f == current else ''
        links.append(f'<a class="mm-link" href="{f}" style="--i:{i}"{cur}><i>{i+1:02d}</i><span class="mm-word"><b>{w}</b><em>{alt}</em></span></a>')
    svcs = ''.join(f'<a class="mm-svc" href="service-{s}.html">{E(n)}<span>↗</span></a>' for s, n, _ in SKILLS)
    return (f'<div class="mm" id="menu" aria-hidden="true"><div class="mm-body"><div class="mm-inner">'
            f'<nav aria-label="Pages">{"".join(links)}</nav>'
            f'<div class="mm-right"><p class="microtag">Skills</p>{svcs}'
            f'<a class="mm-pill" href="#start" data-start>Start a project <b>✳</b></a>'
            f'<p class="mm-contact">EMAIL <a href="mailto:{EMAIL}">{EMAIL}</a><br>PHONE <a href="tel:{TEL}">{PHONE}</a><br><a href="{LINKEDIN}" target="_blank" rel="noopener">LINKEDIN ↗</a></p></div>'
            f'</div><div class="mm-kip">{kip()}</div></div></div>')


def modal():
    return (f'<div class="md" aria-hidden="true" role="dialog" aria-modal="true" aria-labelledby="md-h"><div class="md-veil"></div><div class="md-box">'
            f'<button class="md-x" type="button" aria-label="Close">✕</button>'
            f'<div class="md-form"><h3 id="md-h">Tell me what you’re <em>building.</em></h3>'
            f'<p>A few lines is plenty: the goal, the timing, what isn’t working today. It opens as an email to me, so nothing is stored on this site.</p>'
            f'<form data-to="{EMAIL}"><input name="name" placeholder="Your name" autocomplete="name" aria-label="Your name" required>'
            f'<input name="email" type="email" placeholder="Your email" autocomplete="email" aria-label="Your email" required>'
            f'<textarea name="message" rows="4" placeholder="What are we building?" aria-label="What are we building?"></textarea>'
            f'<button class="btn" type="submit" data-busy="Opening your email…" data-done="Draft ready ✳"><span class="lbl">Send it →</span></button></form>'
            f'<p class="ok">Your email app should open with the message filled in. If it didn’t, write to {EMAIL}.</p></div>'
            f'<div class="md-art" aria-hidden="true">{room(sizes="(max-width: 720px) 1px, 540px")}</div></div></div>')


def cta():
    row = '<span>joel varghese</span><span>✳</span><span>start a project</span><span>✳</span>'
    return (f'<section class="cta" data-theme="light" aria-labelledby="cta-h"><div class="cta-band" aria-hidden="true">'
            f'<div class="cta-band-row">{row*3}</div><div class="cta-band-row">{row*3}</div></div>'
            f'<div class="cta-in">'
            f'<h2 class="cta-h" id="cta-h"><span class="cta-l1">Let’s make your marketing</span><span class="cta-rot">'
            f'<span class="cta-word on">work.</span><span class="cta-word">grow.</span><span class="cta-word">stick.</span></span></h2>'
            f'<p class="cta-sub">Tell me what you’re working on. I’ll reply within one business day with a plan, not a pitch.</p>'
            f'<div class="cta-row"><a class="cta-go" href="#start" data-mag>Start a project <span class="arr">→</span></a><a class="cta-ghost" href="portfolio.html">See the work</a></div>'
            f'<p class="cta-trust"><span>Reply in 1 business day</span><span>Kingston, Ontario</span></p></div></section>')


def ripples():
    # lake rings around Kip: still contour rings plus a few that keep spreading outward from his feet
    still = ''.join(f'<ellipse cx="600" cy="300" rx="{rx}" ry="{rx * .3:.1f}" style="--k:{k}"/>' for k, rx in enumerate(range(84, 1300, 92)))
    live = ''.join(f'<ellipse class="rp" cx="600" cy="300" rx="560" ry="168" style="--d:{-k * 2.25:.2f}s"/>' for k in range(4))
    return f'<svg class="ft-rings" viewBox="0 0 1200 600" preserveAspectRatio="xMidYMid meet" aria-hidden="true"><g class="still">{still}</g><g class="live">{live}</g></svg>'


def footer():
    pages = ''.join(f'<a href="{f}">{w}</a>' for f, w, _ in PAGES)
    cases = ''.join(f'<a class="sm" href="case-{s}.html">{E(n)}</a>' for s, n in CASES[:4])
    skills = ''.join(f'<a href="service-{s}.html">{E(n)}</a>' for s, n, _ in SKILLS)
    tools = ''.join(f'<span class="lg">{E(t)}</span>' for t in TOOLS)
    return (f'<div class="ft-wrap"><footer class="ft" data-theme="dark">'
            f'<div class="ft-top"><a class="wordmark" href="index.html" aria-label="Joel Varghese, home">{wordmark()}</a>'
            f'<div class="right"><a class="btn" href="#start" data-mag><span class="lbl">Start a project →</span></a>'
            f'<button class="ft-burger" type="button" data-menu aria-expanded="false" aria-controls="menu" aria-label="Open the menu"><i></i><i></i></button></div></div>'
            f'<div class="ft-head"><h2>Made in <em>Kingston.</em><br>Built to <span class="sig-word"><em>grow.</em>'
            f'<svg class="sig" viewBox="0 0 300 40" aria-hidden="true"><path d="M4 31 C 64 18, 168 9, 296 13 C 176 15.5, 74 22.5, 4 31 Z"/></svg></span></h2></div>'
            f'<div class="ft-cols"><div class="ft-col"><p class="label">Pages</p>{pages}<p class="label sub">Case files</p>{cases}</div>'
            f'<div class="ft-bot">{ripples()}{kip()}</div>'
            f'<div class="ft-col"><p class="label">Skills</p>{skills}<p class="label sub">Elsewhere</p>'
            f'<a class="sm" href="{LINKEDIN}" target="_blank" rel="noopener">LinkedIn ↗</a><a class="sm" href="mailto:{EMAIL}">{EMAIL}</a><a class="sm" href="tel:{TEL}">{PHONE}</a></div></div>'
            f'<div class="ft-cta"><button type="button" data-start>Start a project <span>+</span></button></div>'
            f'<div class="ft-tools" aria-label="Tools I work with"><div class="track">{tools}{tools}</div></div>'
            f'<div class="ft-bottom"><p>© <span data-year>2026</span> <b>Joel Varghese</b> · Kingston, Ontario</p>'
            f'<div class="links"><a href="privacy.html">Privacy</a><a href="terms.html">Terms</a><a href="cookies.html">Cookies</a><button type="button" data-cookie-prefs>Cookie settings</button></div></div>'
            f'</footer></div>')


def page(file, title, desc, body, extra_head='', with_cta=True):
    return (head(title, desc, extra_head) + '\n<body>\n' + loader() + '\n' + nav() + '\n' + menu(file) + '\n'
            + f'<main id="main">\n{body}\n' + (cta() if with_cta else '') + '\n</main>\n' + footer() + '\n' + modal() + '\n' + scroll_pill() + consent() + '\n</body>\n</html>\n')


def scroll_pill():
    return ('<button class="scrl" type="button" data-scrl aria-label="Scroll down"><span class="scrl-w"><span class="scrl-t">Scroll</span>'
            '<span class="scrl-t">Back up</span></span><svg viewBox="0 0 12 16" aria-hidden="true"><path d="M6 1v13M1.5 9.5 6 14l4.5-4.5"/></svg></button>')


def consent():
    # cookie choice: analytics only load after Accept, and Decline is as easy as Accept
    return ('<div class="ck" role="dialog" aria-modal="false" aria-labelledby="ck-h" aria-describedby="ck-p" hidden>'
            '<p class="ck-h" id="ck-h">Cookies, briefly</p>'
            '<p id="ck-p">I’d like to use analytics to see which pages actually help people. Nothing loads unless you say yes. '
            '<a href="cookies.html">Cookie policy</a></p>'
            '<div class="ck-row"><button type="button" class="ck-no" data-ck="no">Decline</button><button type="button" class="ck-yes" data-ck="yes">Accept</button></div></div>')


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


def faq(items, title='Fair <em>questions.</em>', light=False, eyebrow='Questions', ask=True):
    qs = []
    for i, (q, a) in enumerate(items):
        qs.append(f'<details class="fq-q"><summary><span class="fq-n">{i+1:02d}</span><span class="fq-qt">{q}</span><span class="fq-ic" aria-hidden="true"></span></summary>'
                  f'<div class="fq-a"><p>{a}</p></div></details>')
    asktxt = (f'<p class="fq-ask">Something else? <a href="#start" data-start>Ask me directly →</a></p>' if ask else '')
    return (f'<section class="fq{" light" if light else ""}" data-theme="{"light" if light else "dark"}" aria-label="Questions"><div class="fq-w">'
            f'<div class="fq-side">{eb(eyebrow)}<h2 class="fq-h2" data-split>{title}</h2>{asktxt}</div>'
            f'<div class="fq-list">{"".join(qs)}</div></div></section>')
