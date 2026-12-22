"""Home page: ferry-window hero with a departures board -> five-skill deck -> recent work -> ferry ride -> FAQ -> notes."""
import json
from b_core import E, mark, eb, img, sk, faq, ARROW, page

WHEEL = [
    dict(title='Aura Films', ind='Small businesses', res='Live client · ads, website & content', href='case-aura-films.html', img='media/cases/aura/thumb.webp'),
    dict(title='Bitlane Relocations', ind='Small businesses', res='Client website · design & build', href='case-bitlane.html', img='media/cases/bitlane/thumb.webp'),
    dict(title='City of Kingston grants portal', ind='Civic & transit', res='UX research & prototype · college project', href='case-city-of-kingston.html', img='media/cases/kingston/thumb.webp'),
    dict(title='Alchemist · Au-ntourage', ind='Music & arts', res='Sponsorship decks & brand pitches · Mumbai', href='case-alchemist.html', img='media/cases/alchemist/thumb.webp'),
    dict(title='Sandy Pines Wildlife Centre', ind='Nonprofits', res='Spring fundraiser plan · college project', href='case-sandy-pines.html', img='media/cases/sandy-pines/thumb.webp'),
    dict(title='Kasador', ind='Music & arts', res='Band marketing plan · college project', href='case-kasador.html', img='media/cases/kasador/thumb.webp'),
]

DECK = [
    dict(slug='ux-web', name='UX & web', img='media/svc/ux.webp', alt='Painted desk by a limestone window, a laptop open on a wireframe and sticky notes on the glass',
         q='Your website looks fine, but people can’t find what they came for.', hd='Pages people can actually <em>use.</em>',
         d='Research first, then wireframes, then the build. Every page gets one job and a way to check it’s doing it.',
         chips=['User interviews', 'Journey maps', 'Wireframes in Figma', 'Usability checks']),
    dict(slug='ads-local', name='Ads & local', img='media/svc/ads.webp', alt='Painted street corner at dusk with a glowing map pin over a small shop',
         q='You’re paying for ads but can’t tell what they’re bringing in.', hd='Ads that answer to a <em>number.</em>',
         d='Meta and Google campaigns with a hard budget cap, a daily spend check and a plain read-out of what moved.',
         chips=['Meta Ads', 'Google Search ads', 'Local SEO', 'Budget guardrails']),
    dict(slug='social-content', name='Social & content', img='media/svc/social.webp', alt='Painted desk with a phone on a stand, printed posters and a coffee',
         q='Your feed goes quiet for weeks, then everything posts at once.', hd='Posts that sound like <em>you.</em>',
         d='A calendar you can keep, with posters, silent reels and captions written in your voice.',
         chips=['Content calendars', 'Reels & posters', 'Copywriting', 'Canva + CapCut']),
    dict(slug='brand-partnerships', name='Partnerships', img='media/svc/brand.webp', alt='Painted table with two coffee cups, a pitch deck and swatches',
         q='You want to team up with another brand but don’t know how to pitch it.', hd='Two brands, one <em>story.</em>',
         d='Audience research, a fair deal framework and a pitch deck that shows both sides what they get.',
         chips=['Audience research', 'Pitch decks', 'Deal frameworks', 'Launch plans']),
    dict(slug='ai-automation', name='AI & automation', img='media/svc/ai.webp', alt='Painted night desk with two monitors and a small robot waving between them',
         q='The same small marketing tasks eat your week.', hd='Busywork that runs <em>itself.</em>',
         d='Prompt workflows, reports and spend alerts that turn hours of checking into minutes of review.',
         chips=['Prompt workflows', 'Reporting', 'Spend alerts', 'AI search setup']),
]

WORK = [  # home "recent work" chrome-tab cards
    dict(href='case-aura-films.html', url='itsaurafilms.com', img='media/cases/aura/hero.webp', vid='media/cases/aura/hero.mp4', logo='media/cases/aura/logo-white.webp', alt='The Aura Films photo reel with the studio logo',
         tag='Live client', title='Aura Films', desc='Ads, website and social for a Kingston photography studio, run on a fixed budget with a daily spend check.'),
    dict(href='case-bitlane.html', url='bitlane · preview', img='media/cases/bitlane/thumb.webp', alt='The Bitlane Relocations website on a laptop and a phone',
         tag='Client website', title='Bitlane Relocations', desc='A dark, premium website for a Kingston moving company, designed and built with AI-assisted coding.'),
    dict(href='case-city-of-kingston.html', url='student concept · grants portal', img='media/cases/kingston/thumb.webp', alt='Kingston City Hall with the City crest and the grants portal prototype',
         tag='UX research · college', title='City of Kingston', desc='A focus group, an 11-phase journey map and a 10-screen prototype for a grants process spread across five tools.'),
    dict(href='case-alchemist.html', url='case file · agency work', img='media/cases/alchemist/thumb.webp', alt='Alchemist and Au-ntourage logos with sponsorship proposal covers',
         tag='Agency · Mumbai', title='Alchemist · Au-ntourage', desc='Sponsorship decks for the Anoushka Shankar India Tour 2024 and the Delhi Theatre Festival, plus brand pitches.'),
]

ART = {
    'discover': '<path d="M6 72h308"/><path d="M26 72V50h24v22M38 50v-7M31 43h14l-7-8z"/><path d="M72 72V54c0-10 8-18 18-18s18 8 18 18v18M90 36v-7M86 29h8"/><path d="M62 72V58h10M108 58h10v14"/><path d="M140 72V46h20v26M146 52h8M146 60h8"/><circle cx="236" cy="40" r="16"/><path d="m248 52 18 18"/><path d="M228 40h16" opacity=".5"/>',
    'design': '<path d="M6 72h308"/><rect x="40" y="14" width="120" height="54" rx="5"/><path d="M40 24h120M50 34h44M50 42h70M50 50h30"/><rect x="110" y="32" width="38" height="26" rx="3" opacity=".6"/><path d="m214 66 46-46 8 8-46 46-12 4z"/><path d="m252 28 8 8"/>',
    'build': '<path d="M6 72h308"/><rect x="40" y="48" width="40" height="24"/><rect x="80" y="48" width="40" height="24"/><rect x="60" y="24" width="40" height="24"/><path d="M200 72V14h4M204 14h70l-12 8M232 14v22"/><rect x="224" y="36" width="16" height="12"/><path d="M188 72h30"/>',
    'launch': '<path d="M6 66c14-6 26 6 40 0s26 6 40 0 26 6 40 0 26 6 40 0 26 6 40 0 26 6 40 0 26 6 40 0"/><path d="M80 58h150l-16 10H96z"/><rect x="118" y="40" width="58" height="18" rx="3"/><path d="M128 46h8M144 46h8M160 46h8M196 40V22l20 6-20 6"/>',
    'grow': '<path d="M6 72h308"/><path d="M30 64 86 48l40 10 56-28 48 6 54-26"/><circle cx="86" cy="48" r="3.5"/><circle cx="126" cy="58" r="3.5"/><circle cx="182" cy="30" r="3.5"/><circle cx="230" cy="36" r="3.5"/><path d="m272 10 12 0 0 12"/><circle cx="56" cy="22" r="9" opacity=".6"/>',
}


def art(k):
    return f'<svg viewBox="0 0 320 80" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{ART[k]}</svg>'


STOPS = [
    dict(title='Discover', note='Week 1', art='discover', pier='stop-1', w=1882,
         desc='I learn your audience, your numbers and what’s already working before I touch a single page or ad.',
         get='A one-page brief: the audience, the goal and the number we’ll track.'),
    dict(title='Design', note='Week 2', art='design', pier='stop-2', w=1795,
         desc='Journey maps and wireframes for the path people actually take, with the real copy roughed in.',
         get='Wireframes and a content plan you can react to.'),
    dict(title='Build', note='Weeks 3 and 4', art='build', pier='stop-3', w=1822,
         desc='Pages, posters, reels and ad sets get made and tracked, and each piece is tracked from the first day.',
         get='Live pages and campaigns, tracked from day one.'),
    dict(title='Launch', note='Week 5', art='launch', pier='stop-4', w=1489,
         desc='A fixed budget with a daily spend check. Nothing is spent without your OK.',
         get='A launch checklist and a daily budget check.'),
    dict(title='Grow', note='Ongoing', art='grow', pier='stop-5', w=1617,
         desc='A plain monthly read-out: what moved, what didn’t, and what we try next.',
         get='A monthly read-out and clear next steps.'),
]

FERRY = '<svg viewBox="0 0 40 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 15h34l-5 6H8z" fill="#ea5f27" stroke="#ea5f27"/><rect x="11" y="7" width="18" height="8" rx="1.5" fill="#f4f0e7"/><path d="M24 7V2"/></svg>'

HOME_FAQ = [
    ('Are you freelance, or looking for a full-time role?', 'Both are open. I take on project work for small businesses, and I’m open to full-time marketing, UX and business development roles in Ontario.'),
    ('Which of these projects were for paying clients?', 'Aura Films is a live client, and Bitlane Relocations is a client website still in preview. The City of Kingston, Kingston Transit, Sandy Pines and Kasador projects were done in my St. Lawrence College programs. The sponsorship decks and brand pitches come from my agency role at Alchemist in Mumbai, and IMPACT 2K26 was design work for a church camp. Every case study says which is which.'),
    ('What does a small project look like?', 'Usually one problem with one number attached: more booking enquiries, a clearer path through a website, or a month of posts. I scope it in writing before anything starts.'),
    ('How do you handle ad budgets?', 'Every campaign gets a hard cap and a daily spend check, and nothing is spent without your sign-off. You see where each dollar went.'),
    ('Do you work outside Kingston?', 'Yes. I’m based in Kingston and work remotely with people across Ontario.'),
    ('What tools do you use?', 'Figma and Miro for UX, Meta Ads and Google Ads for paid, Canva, CapCut, Photoshop and Premiere Pro for content, and Claude and Gemini to speed up the busywork.'),
]



GLINTS = [(6, 80, 3), (14, 86, 4), (23, 92, 3.5), (31, 83, 2.5), (9, 95, 4), (36, 90, 3), (44, 96, 3.5), (55, 78.5, 2.5), (58, 84, 3), (27, 77.5, 2), (48, 87, 2.5), (18, 99, 3)]


def live():
    gl = ''.join(f'<i style="left:{x}%;top:{y}%;width:{w}%;--d:{(k * 0.83) % 5:.2f}s"></i>' for k, (x, y, w) in enumerate(GLINTS))
    return ('<div class="hx-live" data-hx="live" aria-hidden="true"><i class="hx-sun"></i>'
            f'<div class="hx-glints">{gl}</div>'
            '<div class="hx-lane"><div class="hx-boat"><div class="hx-bob"><i class="hx-wake"></i><i class="hx-foam"></i>'
            '<img src="media/hero/ferry.webp" alt="" width="520" height="221" decoding="async" draggable="false"></div></div></div></div>')


def _rivets():
    """Rivet heads along the board frame (board-local units)."""
    pts = [(x, 60.5) for x in range(96, 430, 47)] + [(x, 283.5) for x in range(96, 430, 47)]
    pts += [(57, y) for y in (112, 170, 228)] + [(451, y) for y in (112, 170, 228)]
    return ''.join(f'<circle cx="{x}" cy="{y}" r="2.3"/>' for x, y in pts)


def board():
    """The ferry-terminal departures board on the pier, drawn as vectors so it stays sharp during the push-in.
    Board-local units: 480 x 680, placed over the 1920 x 1080 harbour scene at (1000, 230)."""
    ticks = ''.join(f'<line x1="0" y1="-{40 if k % 3 == 0 else 38.5}" x2="0" y2="-34" transform="rotate({k * 30})" '
                    f'stroke-width="{3.2 if k % 3 == 0 else 1.6}"/>' for k in range(12))
    return f'''<svg class="hx-board" data-hx="board" viewBox="0 0 480 680" aria-hidden="true" focusable="false">
<defs><linearGradient id="hxb-leg" x1="0" x2="1"><stop offset="0" stop-color="#47604f"/><stop offset=".4" stop-color="#2f4438"/><stop offset="1" stop-color="#1c2a22"/></linearGradient>
<linearGradient id="hxb-fr" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#5a6f62"/><stop offset=".55" stop-color="#455a4e"/><stop offset="1" stop-color="#33463c"/></linearGradient>
<radialGradient id="hxb-dial" cx=".42" cy=".36" r=".75"><stop offset="0" stop-color="#fdfbf6"/><stop offset="1" stop-color="#e7e0d1"/></radialGradient>
<radialGradient id="hxb-sh" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#000" stop-opacity=".38"/><stop offset="1" stop-color="#000" stop-opacity="0"/></radialGradient></defs>
<ellipse cx="130" cy="652" rx="34" ry="7" fill="url(#hxb-sh)"/><ellipse cx="383" cy="672" rx="34" ry="7" fill="url(#hxb-sh)"/>
<rect x="121" y="288" width="18" height="361" fill="url(#hxb-leg)"/><rect x="374" y="288" width="18" height="381" fill="url(#hxb-leg)"/>
<rect x="115" y="642" width="30" height="9" rx="2" fill="#1a251f"/><rect x="368" y="662" width="30" height="9" rx="2" fill="#1a251f"/>
<rect x="117" y="300" width="26" height="7" rx="1.5" fill="#22322a"/><rect x="370" y="300" width="26" height="7" rx="1.5" fill="#22322a"/>
<path d="M465 54 474 60V290L465 296Z" fill="#26362e"/>
<rect x="48" y="51" width="417" height="245" rx="7" fill="url(#hxb-fr)"/>
<rect x="48.75" y="51.75" width="415.5" height="243.5" rx="6.5" fill="none" stroke="#7d9283" stroke-opacity=".35" stroke-width="1.5"/>
<rect x="62" y="66" width="379" height="208" rx="3" fill="#1a2420"/>
<rect x="66" y="70" width="371" height="200" rx="2" fill="#13171a"/>
<path d="M38 53 44 41H470L476 53Z" fill="#2c3d35"/><path d="M44 41H470L471 43H43Z" fill="#7d9283" fill-opacity=".45"/>
<g fill="#7f9486" fill-opacity=".8">{_rivets()}</g>
<g class="hx-clk" transform="translate(54 58)">
<circle r="51" fill="#3a4f45"/><circle r="51" fill="none" stroke="#7d9283" stroke-opacity=".4" stroke-width="1.5"/><circle r="46.5" fill="#1d2924"/><circle r="43" fill="url(#hxb-dial)"/>
<g stroke="#13171a">{ticks}</g>
<line class="hx-hh" x1="0" y1="5" x2="0" y2="-21" stroke="#13171a" stroke-width="4.6" stroke-linecap="round"/>
<line class="hx-mh" x1="0" y1="6" x2="0" y2="-32" stroke="#13171a" stroke-width="3" stroke-linecap="round"/>
<line class="hx-sh" x1="0" y1="9" x2="0" y2="-35" stroke="#e1531e" stroke-width="1.3" stroke-linecap="round"/>
<circle r="3.6" fill="#13171a"/><circle r="1.4" fill="#e1531e"/></g>
</svg>'''


def _tile():
    half = '<div class="hx-h {c}"><span class="g"><span class="gl"></span></span></div>'
    return ('<div class="hx-t">' + ''.join(half.format(c=c) for c in ('ht', 'hb', 'lt', 'lb'))
            + '<i class="hx-hinge"></i><span class="g gw"><span class="gl"></span></span></div>')


def hero():
    inds = {}
    for w in WHEEL:
        inds[w['ind']] = inds.get(w['ind'], 0) + 1
    chips = ('<button type="button" aria-pressed="true">All<span>{n}</span></button>'.format(n=len(WHEEL))
             + ''.join(f'<button type="button" data-ind="{E(k)}" aria-pressed="false">{E(k)}<span>{v}</span></button>' for k, v in inds.items()))
    cards = ''.join(
        f'<div class="hx-cd" data-i="{i}"><div class="hx-fp"><div class="hx-fc hx-back"><div class="hx-bar"><i></i><i></i><i></i><b></b></div></div>'
        f'<div class="hx-fc hx-front"><div class="hx-bar"><i></i><i></i><i></i><b></b></div>'
        f'<img data-src="{w["img"]}" alt="" width="1600" height="1000" decoding="async" draggable="false"></div></div></div>'
        for i, w in enumerate(WHEEL))
    data = json.dumps([dict(title=w['title'], ind=w['ind'], res=w['res'], href=w['href']) for w in WHEEL], ensure_ascii=False)
    w0 = WHEEL[0]
    dots = '<i></i>' * len(WHEEL)
    morph = ''.join('<polygon/>' for _ in range(8))
    return f'''<section class="hx" id="top" data-theme="light" aria-label="Introduction">
<div class="hx-stage" data-hx="stage">
<div class="hx-cv" data-hx="cv">
<div class="hx-scene" data-hx="scene"><img class="hx-img" src="media/hero/scene.webp" srcset="media/hero/scene-1280.webp 1280w, media/hero/scene.webp 1920w" sizes="(min-aspect-ratio:1/1) 100vw, 180vh" alt="" fetchpriority="high" decoding="async">
{live()}</div>
{board()}
<div class="hx-dark" data-hx="dark"></div>
<div class="hx-face" data-hx="face" aria-hidden="true"><div class="hx-fh"><span>Now boarding</span><span>Dock 1</span></div>{_tile() * 4}</div>
<div class="hx-haze" data-hx="haze"></div>
<img class="hx-win" data-hx="win" src="media/hero/cabin.webp" srcset="media/hero/cabin-1280.webp 1280w, media/hero/cabin.webp 1920w" sizes="(min-aspect-ratio:1/1) 100vw, 180vh" alt="A ferry cabin window looking out at a departures board on a Kingston pier" decoding="async">
<div class="hx-copy" data-hx="copy"><h1>Marketing you can see <em>working.</em></h1>
<p class="hx-sub">I’m Joel, a Kingston-based marketer and UX designer. I plan the ads, shape the website and write the posts, then check what actually moved.</p>
<div class="hx-ctas"><a class="hx-go" href="#start" data-mag><span class="lbl">Work with me →</span></a><a class="hx-ghost" href="portfolio.html">See my portfolio</a></div>
<p class="hx-loc"><i aria-hidden="true"></i><b>Kingston, Ontario</b><span aria-hidden="true">·</span>Open to roles and projects</p></div>
</div>
<p class="hx-beat" data-hx="beat" aria-hidden="true"></p>
<div class="hx-big" data-hx="big" aria-hidden="true">{mark(big=True)}</div>
<svg class="hx-morph" data-hx="morph" aria-hidden="true" focusable="false">{morph}</svg>
<div class="hx-cards" data-hx="cards" aria-hidden="true">{cards}</div>
<div class="hx-ui" data-hx="ui" role="region" aria-labelledby="hx-h2">
<div class="hx-head"><h2 id="hx-h2">Projects, on <em>rotation.</em></h2><div class="hx-chips" data-hx="chips" role="group" aria-label="Filter projects by industry">{chips}</div></div>
<div class="hx-panel" data-hx="panel" aria-live="polite"><p class="hx-num" data-hx="num">01 / {len(WHEEL):02d} · {E(w0["ind"])}</p><h3 data-hx="name">{E(w0["title"])}</h3><p class="hx-res" data-hx="res">{E(w0["res"])}</p>
<div class="hx-btns"><a class="hx-btn" data-hx="view" href="{w0["href"]}">View case study →</a><a class="hx-btn o" href="portfolio.html">Full portfolio</a></div></div>
<div class="hx-ctl"><button type="button" data-hx="prev" aria-label="Previous project">←</button><div class="hx-dots" data-hx="dots" aria-hidden="true">{dots}</div><button type="button" data-hx="next" aria-label="Next project">→</button></div>
</div>
<a class="hx-skip" data-hx="skip" href="#skills">Skip the intro <svg width="10" height="10" viewBox="0 0 10 10" aria-hidden="true"><path d="M5 1v8M1.5 5.5 5 9l3.5-3.5" stroke="currentColor" stroke-width="1.6" fill="none"/></svg></a>
</div>
<template data-hx="cmp">{mark(big=True)}</template>
<script type="application/json" data-hx="data">{data}</script>
</section>'''


def deck():
    n = len(DECK)
    slots = []
    for i, c in enumerate(DECK):
        chips = ''.join(f'<li>{E(x)}</li>' for x in c['chips'])
        slots.append(f'<li class="dk-slot"><article class="dk-card"><div class="dk-face"><div class="dk-art">{img(c["img"], c["alt"], 800, 1000, extra=" draggable=\"false\"")}</div>'
                     f'<div class="dk-shade"></div><div class="dk-dim"></div><div class="dk-glare"></div><span class="dk-tag" aria-hidden="true"><b>{i+1:02d}</b>{E(c["name"])}</span>'
                     f'<div class="dk-body"><h3 class="dk-name"><b>{i+1:02d}<i>/ {n:02d}</i></b><span>{E(c["name"])}</span></h3><p class="dk-bf">Best for</p><p class="dk-q">{E(c["q"])}</p>'
                     f'<p class="dk-hd">{c["hd"]}</p><p class="dk-d">{E(c["d"])}</p><ul class="dk-chips" aria-label="What you get">{chips}</ul>'
                     f'<a class="dk-go" href="service-{c["slug"]}.html">Explore {E(c["name"])} <i aria-hidden="true">→</i></a></div></div>'
                     f'<div class="dk-face dk-bk" aria-hidden="true"><span class="dk-bt"><span>Skill {i+1:02d} / {n:02d}</span>{mark()}</span><span class="dk-bnum">{i+1:02d}</span><span class="dk-bname">{E(c["name"])}</span></div></article></li>')
    roll = ''.join(f'<b>{i+1:02d}</b>' for i in range(n))
    rail = ''.join(f'<li><button type="button"><b>{i+1:02d}</b><span>{E(c["name"])}</span></button></li>' for i, c in enumerate(DECK))
    sh = '<span class="dk-sh"></span>' * n
    return f'''<section class="dk" id="skills" data-theme="light" aria-label="What I do"><div class="dk-stage" data-theme="light"><div class="dk-night" aria-hidden="true"></div><div class="dk-glow" aria-hidden="true"></div>
<div class="dk-intro"><div class="dk-intro-in">{eb("What I do")}<h2 class="dk-h2" data-split>Five skills. <em>One</em> system.</h2>
<p class="dk-lead" data-rv>Each skill feeds the next, so the work adds up instead of starting over. Bring me in for one, or for the whole loop.</p><p class="dk-hint" aria-hidden="true"><i></i>Scroll to deal the deck</p></div></div>
<div class="dk-floor" aria-hidden="true">{sh}</div>
<ol class="dk-deck" aria-label="The five skills">{"".join(slots)}</ol>
<div class="dk-hud"><div class="dk-hud-row"><div class="dk-cnt"><span class="dk-roll"><span>{roll}</span></span><small aria-hidden="true">/ {n:02d}</small><span class="vh dk-sr">Skill 1 of {n}</span></div>
<span class="dk-cap">Five skills,<br>one system</span><ul class="dk-rail">{rail}</ul></div><div class="dk-bar"><i></i></div></div></div></section>'''


def wk_media(w):
    if w.get('vid'):
        return (f'{img(w["img"], w["alt"], 960, 600)}<video muted loop playsinline preload="none" poster="{w["img"]}" aria-hidden="true"><source data-src="{w["vid"]}" type="video/mp4"></video>'
                f'<span class="wk-logo" aria-hidden="true"><img src="{w["logo"]}" alt="" width="900" height="900" loading="lazy" decoding="async"></span>')
    return img(w["img"], w["alt"], 1600, 1000)


def work_cards(items, title='Four projects, told <em>straight.</em>', lead='A live client, a client website, a City research project and agency work from Mumbai. The rest are filed in the archive.', eyebrow='From the portfolio', all_link=True):
    lis = []
    for i, w in enumerate(items):
        lis.append(f'<li class="wk-c wk-c{i%4}"><a class="wk-card" href="{w["href"]}"><span class="wk-frame"><span class="wk-bar" aria-hidden="true"><i></i><i></i><i></i><span class="wk-url">{E(w["url"])}</span></span>'
                   f'<span class="wk-shot"><span class="wk-ph" aria-hidden="true"><span class="wk-ph-t">{E(w["title"])}</span></span><span class="wk-shot-in">{wk_media(w)}</span></span></span>'
                   f'<span class="wk-body"><span class="wk-tag">{E(w["tag"])}</span><span class="wk-title">{E(w["title"])}</span><span class="wk-desc">{E(w["desc"])}</span>'
                   f'<span class="wk-go">Read the case study{ARROW}</span></span></a></li>')
    link = '<a class="pill-link" href="portfolio.html" data-rv><span>See the full portfolio</span><span class="ar">→</span></a>' if all_link else ''
    return (f'<section class="wk" data-theme="light" aria-labelledby="wk-h"><div class="wrap"><header class="sh-head"><div class="sh-head-l">{eb(eyebrow)}'
            f'<h2 class="sh-h2" id="wk-h" data-split>{title}</h2><p class="sh-lead" data-rv>{lead}</p></div>{link}</header>'
            f'<ul class="wk-grid">{"".join(lis)}</ul></div></section>')


CLOUD = '<svg viewBox="0 0 160 66" aria-hidden="true"><path fill="url(#rdcl)" d="M16 64C3 64 2 45 17 45C15 30 33 24 43 32C47 13 76 9 84 28C94 17 115 22 115 38C129 33 143 44 137 56C144 58 144 64 136 64Z"/></svg>'
CLOUD_DEFS = '<svg width="0" height="0" style="position:absolute" aria-hidden="true"><defs><linearGradient id="rdcl" x1="0" y1="0" x2="0" y2="1"><stop offset=".45" stop-color="#fff"/><stop offset="1" stop-color="#deebf3"/></linearGradient></defs></svg>'
GULL = '<svg viewBox="0 0 24 10" aria-hidden="true"><path d="M1 7Q6 1 12 6Q18 1 23 7" fill="none" stroke="#33414e" stroke-width="1.7" stroke-linecap="round"/></svg>'
VWAKE = ('<svg viewBox="0 0 100 100" preserveAspectRatio="none" aria-hidden="true"><defs><linearGradient id="rdvw" x1="0" y1="0" x2="0" y2="1">'
         '<stop offset="0" stop-color="#fff" stop-opacity=".7"/><stop offset=".55" stop-color="#fff" stop-opacity=".22"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient></defs>'
         '<path d="M48.8 0h2.4L59 100H41z" fill="url(#rdvw)" opacity=".75"/><path d="M49.7 0h.6L9 100H6z" fill="url(#rdvw)" opacity=".55"/><path d="M49.7 0h.6L94 100h-3z" fill="url(#rdvw)" opacity=".55"/></svg>')


def ride():
    n = len(STOPS)
    rows = ''.join(f'<span class="rd-dot{" on" if i == 0 else ""}"><em>{s["title"]}</em></span>' for i, s in enumerate(STOPS))
    data = json.dumps([dict(title=s['title'], note=s['note'], desc=s['desc'], get=s['get'], art=art(s['art'])) for s in STOPS], ensure_ascii=False)
    s0 = STOPS[0]
    piers = ''.join(f'<div class="rd-pier" style="--i:{i};--a:{s["w"] / 720:.4f}"><img src="media/ride/{s["pier"]}.webp" alt="" width="{s["w"]}" height="720" loading="lazy" decoding="async" draggable="false"><i></i></div>'
                    for i, s in enumerate(STOPS))
    clouds = ''.join(f'<i class="rd-cloud" style="left:{x}%;top:{y}%;width:{w}%;--d:{dur}s">{CLOUD}</i>'
                     for x, y, w, dur in ((4, 6, 11, 70), (29, 2.5, 7, 90), (52, 8, 9, 80), (78, 3.5, 12, 100), (104, 7, 8, 75), (128, 3, 10, 95)))
    gulls = ''.join(f'<i class="rd-gull" style="left:{x}%;top:{y}%;--d:{d}s;--f:{f}s">{GULL}</i>' for x, y, d, f in ((18, 17, 46, .9), (23, 14, 52, 1.1), (64, 21, 60, 1)))
    lst = ''.join(f'<li><div class="rd-li-art">{img(f"media/ride/{s['pier']}.webp", "", s["w"], 720)}</div><div><small>{E(s["note"])}</small><b>{i+1:02d} · {E(s["title"])}</b><p>{E(s["desc"])}</p><p><b>You get:</b> {E(s["get"])}</p></div></li>' for i, s in enumerate(STOPS))
    pic = lambda m, d, w, h, k: (f'<picture><source media="(max-width: 760px)" srcset="media/ride/{m}"><img src="media/ride/{d}" alt="" width="{w}" height="{h}" loading="lazy" decoding="async" draggable="false"{k}></picture>')
    return f'''<header class="rd-intro" data-theme="light"><div class="rd-intro-in"><div class="rd-intro-l"><h2 class="rd-intro-h" data-split>One crossing, <em>five</em> stops.</h2></div>
<p class="rd-intro-sub" data-rv>Like the Wolfe Island ferry: same route every time, no surprises. Keep scrolling and the boat makes every stop.</p></div></header>
<section class="rd" style="--stops:{n}" data-theme="light" aria-label="How I work, step by step"><div class="rd-stage" data-rd="stage">
<div class="rd-scene" aria-hidden="true"><i class="rd-sky"></i><div class="rd-clouds" data-rd="clouds">{CLOUD_DEFS}{clouds}</div>
<div class="rd-shore" data-rd="shore">{pic("shore-m.webp", "shore.webp", 6000, 750, "")}</div>
<i class="rd-water"></i><div class="rd-gulls">{gulls}</div><div class="rd-rip rd-rip-mid" data-rd="rip1"></div>
<div class="rd-world" data-rd="world">{piers}</div>
<div class="rd-ferry" data-rd="ferry"><div class="rd-fb"><div class="rd-fp" data-rd="pitch"><img src="media/ride/ferry.webp" alt="" width="1200" height="511" loading="lazy" decoding="async" draggable="false"></div></div></div>
<i class="rd-near"></i><div class="rd-rip rd-rip-near" data-rd="rip2"></div>
<div class="rd-wake" data-rd="wake"><i class="rd-trail" data-rd="trail"></i><i class="rd-bow" data-rd="bow"></i><i class="rd-lap"></i></div>
<i class="rd-warm" data-rd="warm"></i>
<div class="rd-end" data-rd="end"><div class="rd-end-bg" data-rd="endbg">{pic("end-m.webp", "end.webp", 1920, 1080, "")}</div><div class="rd-vw" data-rd="vw">{VWAKE}</div>
<div class="rd-stern" data-rd="stern"><div class="rd-sb"><img src="media/ride/stern.webp" alt="" width="617" height="700" loading="lazy" decoding="async" draggable="false"></div></div></div></div>
<article class="rd-card" data-rd="card" aria-live="polite"><div class="rd-frame"><div class="rd-paper"><span class="rd-bul" data-rd="bul">01</span><h3 data-rd="title">{s0["title"]}</h3><span class="rd-note" data-rd="note">{s0["note"]}</span>
<p class="rd-desc" data-rd="desc">{E(s0["desc"])}</p><p class="rd-get" data-rd="get"><b>You get</b><span>{E(s0["get"])}</span></p><div class="rd-art" data-rd="art">{art(s0["art"])}</div></div></div><i class="rd-base" aria-hidden="true"></i></article>
<div class="rd-map" data-rd="map" aria-hidden="true"><div class="rd-track"><i class="rd-fill" data-rd="fill"></i>{rows}<b class="rd-mk" data-rd="mk">{FERRY}</b></div></div>
<div class="rd-hint" data-rd="hint" aria-hidden="true">All aboard <span>↓</span></div></div>
<ol class="rd-list">{lst}</ol>
<script type="application/json" data-rd="data">{data}</script></section>'''


def notes_section(notes):
    areas = ['a', 'b', 'c']
    cls = ['nt-feature', 'nt-tall', 'nt-tall']
    tiles = []
    for i, n in enumerate(notes[:3]):
        tiles.append(f'<li class="nt-t {cls[i]}" style="--area:{areas[i]}"><a class="nt-card" href="note-{n["slug"]}.html"><div class="nt-art"><span class="nt-ph" aria-hidden="true"><span>{n["ph"]}</span></span>'
                     f'<span class="nt-art-in">{img(n["img"], "", 1200, 800)}</span><span class="nt-shade" aria-hidden="true"></span></div>'
                     f'<div class="nt-body"><span class="nt-meta"><span class="nt-chip">{n["chip"]}</span><span class="nt-rt">{n["rt"]} min read</span></span><h3 class="nt-title">{n["title"]}</h3><p class="nt-ex">{E(n["ex"])}</p></div>'
                     f'<span class="nt-go" aria-hidden="true">{ARROW}</span></a></li>')
    return (f'<section class="nt" data-theme="light" aria-labelledby="nt-h"><div class="wrap"><header class="sh-head"><div class="sh-head-l">{eb("Insights")}'
            f'<h2 class="sh-h2" id="nt-h" data-split>Notes from the <em>desk.</em></h2><p class="sh-lead" data-rv>Short, useful write-ups from live work, class projects and research.</p></div>'
            f'<a class="pill-link" href="insights.html" data-rv><span>All notes</span><span class="ar">→</span></a></header>'
            f'<ul class="nt-grid" style="--areas:\'a a b c\' \'a a b c\'">{"".join(tiles)}</ul></div></section>')


def build_home(notes):
    person = {
        "@context": "https://schema.org", "@type": "Person", "name": "Joel Varghese",
        "jobTitle": "Marketer and UX designer", "address": {"@type": "PostalAddress", "addressLocality": "Kingston", "addressRegion": "ON", "addressCountry": "CA"},
        "sameAs": ["https://www.linkedin.com/in/joel-varghese-604a51184/"],
        "knowsAbout": ["Digital marketing", "UX design", "Meta Ads", "Google Ads", "Local SEO", "Social media content", "Brand partnerships", "Marketing automation"],
        "alumniOf": [{"@type": "CollegeOrUniversity", "name": "St. Lawrence College"}, {"@type": "CollegeOrUniversity", "name": "University of Mumbai"}],
    }
    extra = f'<script type="application/ld+json">{json.dumps(person, ensure_ascii=False)}</script>\n'
    body = '\n'.join([hero(), deck(), work_cards(WORK), ride(), faq(HOME_FAQ), notes_section(notes)])
    return page('index.html', 'Joel Varghese · Marketing you can see working', 'Kingston-based marketer and UX designer. Ads, websites, social content and automation, checked against real numbers.', body, extra)
