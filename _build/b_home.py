"""Home page: ferry-window hero with a departures board -> six-skill deck -> recent work -> ferry ride -> FAQ -> notes."""
import json, os
from b_core import E, mark, eb, img, sk, faq, ARROW, page

WHEEL = [
    dict(title='Aura Films', ind='Small businesses', res='Website, social media & content · live', href='case-aura-films.html', img='media/thumbs/aura-films.webp'),
    dict(title='Bitlane Relocations', ind='Small businesses', res='Website · design & build', href='case-bitlane.html', img='media/thumbs/bitlane.webp'),
    dict(title='City of Kingston grants portal', ind='Civic & transit', res='UX research & prototype · college project', href='case-city-of-kingston.html', img='media/thumbs/city-of-kingston.webp'),
    dict(title='Alchemist · Au-ntourage', ind='Music & arts', res='Sponsorship decks & brand pitches · Mumbai', href='case-alchemist.html', img='media/thumbs/alchemist.webp'),
    dict(title='Sandy Pines Wildlife Centre', ind='Nonprofits', res='Spring fundraiser plan · college project', href='case-sandy-pines.html', img='media/thumbs/sandy-pines.webp'),
    dict(title='Kasador', ind='Music & arts', res='Band marketing plan · college project', href='case-kasador.html', img='media/thumbs/kasador.webp'),
]

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')

DECK = [  # can = what Joel can do (back of the plate), did = where it has been done: (name, what, link, thumbnail)
    dict(slug='ux-web', name='UX & web', img='media/svc/ux.webp', alt='Kip the robot beside a laptop and a board of research notes, Kingston City Hall in the window',
         q='The site looks fine, but people leave before they find what they came for.', hd='Pages people can actually <em>use.</em>',
         d='I talk to the people who use it, find where they get stuck, then design and build the page that fixes it.',
         chips=['User interviews', 'Journey maps', 'Wireframes in Figma', 'Websites, phones first'],
         can=['Run interviews and focus groups', 'Map the journey and find where people get stuck', 'Design wireframes and clickable prototypes in Figma', 'Build the website, phones first'],
         did=[('City of Kingston', 'Research and a 10-screen prototype', 'case-city-of-kingston.html', 'city-of-kingston'), ('Aura Films', 'Website, live now', 'case-aura-films.html', 'aura-films'), ('Bitlane', 'Website, in preview', 'case-bitlane.html', 'bitlane')]),
    dict(slug='design-brand', name='Design & brand', img='media/svc/design.webp', alt='Kip the robot painting a colourful poster on an easel in a small studio',
         q='Every poster, post and page looks like it came from a different company.', hd='One look, <em>everywhere.</em>',
         d='Logos, style guides, posters, stage screens and social graphics that clearly belong together.',
         chips=['Logos & marks', 'Style guides', 'Posters & print', 'Event screens'],
         can=['Design logos and the rules that go with them', 'Make posters, event graphics and stage screens', 'Build templates a team can reuse', 'Keep web, print and social in one look'],
         did=[('IMPACT 2K26', 'Eleven event graphics', 'case-design.html#impact', 'impact'), ('Bitlane identity', 'Colours, type and layouts', 'case-design.html#bitlane-identity', 'bitlane'), ('Logos', 'Nova Solutions, Aura Films and mine', 'case-design.html#logos', 'logos')]),
    dict(slug='social-content', name='Social & content', img='media/svc/social.webp', alt='Kip the robot filming a croissant with a phone on a tripod and a ring light',
         q='The feed goes quiet for weeks, then everything posts at once.', hd='Posts that sound like <em>a person.</em>',
         d='A calendar a team can keep, with posters, silent reels and captions in the brand’s own voice.',
         chips=['Content calendars', 'Reels & posters', 'Copywriting', 'Canva + CapCut'],
         can=['Run the page: plan it, post it, reply', 'Edit reels and short videos', 'Design posts and write the captions', 'Plan a whole campaign, post by post'],
         did=[('Aura Films', 'Social media and posts, live now', 'case-aura-films.html', 'aura-films'), ('Sandy Pines Wildlife', 'Spring campaign, post by post', 'case-sandy-pines.html', 'sandy-pines'), ('IMPACT 2K26', 'Speaker posts and recaps', 'case-design.html#impact', 'impact')]),
    dict(slug='influencer', name='Influencer marketing', img='media/svc/influencer.webp', alt='Kip the robot on a small stage, filming with a phone and a ring light while clay hearts float up',
         q='People scroll past the brand, but they stop for a creator they trust.', hd='The right creator, in <em>their own words.</em>',
         d='I find creators who fit the audience, write the brief, and keep track of every post until it is live.',
         chips=['Creator research', 'Outreach', 'Campaign briefs', 'Tracking'],
         can=['Find creators who fit the audience', 'Reach out and write the brief', 'Track deliverables so posts go live on time', 'Build a pitch around creator videos'],
         did=[('Alchemist, Mumbai', 'Creator outreach, briefs, tracking', 'case-alchemist.html', 'alchemist'), ('Kärcher', 'A pitch built on creator videos', 'case-alchemist.html#karcher', 'karcher'), ('Coolberg', 'Social, creators and offline', 'case-alchemist.html#coolberg', 'coolberg')]),
    dict(slug='brand-partnerships', name='Partnerships', img='media/svc/brand.webp', alt='Kip the robot shaking hands with a shop owner over coffee and a pitch deck',
         q='A good idea needs a sponsor, or a second brand, to happen.', hd='Two brands, one <em>story.</em>',
         d='Audience research, sponsorship decks and pitches, from a five-city concert tour to a three-day theatre festival.',
         chips=['Audience research', 'Sponsorship decks', 'Brand pitches', 'Launch plans'],
         can=['Research the audience and the competition', 'Build sponsorship decks and brand pitches', 'Rewrite one pitch for one sponsor', 'Plan a launch with a partner brand'],
         did=[('Anoushka Shankar', 'Sponsorship deck, five-city tour', 'case-alchemist.html#anoushka', 'anoushka'), ('Delhi Theatre Festival', 'Sponsorship proposal, season 4', 'case-alchemist.html#dtf', 'dtf'), ('Kasador', 'Band and coffee roaster, one plan', 'case-kasador.html', 'kasador')]),
    dict(slug='ai-automation', name='AI & automation', img='media/svc/ai.webp', alt='Kip the robot running a small conveyor belt that sorts letters and blocks',
         q='The same small marketing jobs eat the whole week.', hd='AI that handles the <em>busywork.</em>',
         d='First drafts, images, video and whole websites made faster with AI, with a person checking every result.',
         chips=['First drafts', 'AI image & video', 'AI-assisted websites', 'A person checks'],
         can=['Turn one idea into drafts for every channel', 'Make images and short videos with AI', 'Build websites with AI-assisted coding', 'Check every result before it goes out'],
         did=[('Bitlane', 'Website built with AI-assisted coding', 'case-bitlane.html', 'bitlane'), ('This website', 'Clay art and films, made with AI', 'skill-ai-automation.html', 'this-site')]),
]

WORK = [  # home "recent work" chrome-tab cards
    dict(href='case-aura-films.html', url='itsaurafilms.com', img='media/cases/aura/hero.webp', vid='media/cases/aura/hero.mp4', logo='media/cases/aura/logo-white.webp', alt='The Aura Films photo reel with the studio logo',
         tag='Live now', title='Aura Films', desc='The website, social media and posts for a Kingston photography studio, all in one look and one voice.'),
    dict(href='case-bitlane.html', url='bitlane · preview', img='media/thumbs/bitlane.webp', alt='The Bitlane Relocations website on a laptop and a phone',
         tag='Website', title='Bitlane Relocations', desc='A calm, dark website for a Kingston relocation company, designed and built with AI-assisted coding.'),
    dict(href='case-city-of-kingston.html', url='student concept · grants portal', img='media/thumbs/city-of-kingston.webp', alt='Kingston City Hall with the City crest and the grants portal prototype',
         tag='UX research · college', title='City of Kingston', desc='A focus group, an 11-phase journey map and a 10-screen prototype for a grants process spread across five tools.'),
    dict(href='case-alchemist.html', url='case file · agency work', img='media/thumbs/alchemist.webp', alt='Alchemist and Au-ntourage logos with sponsorship proposal covers',
         tag='Agency · Mumbai', title='Alchemist · Au-ntourage', desc='Sponsorship decks for the Anoushka Shankar India Tour 2024 and the Delhi Theatre Festival, plus brand pitches.'),
]

STOPS = [
    dict(title='Discover', note='Week 1',
         desc='I start with the audience, the numbers and what’s already been tried. Questions first, opinions later.',
         get='A one-page brief: who it’s for, the goal and how we’ll know it worked.'),
    dict(title='Design', note='Week 2',
         desc='Journey maps, wireframes and rough layouts, with the real words in them from the start.',
         get='Something the team can react to early, while changes are easy.'),
    dict(title='Build', note='Weeks 3 and 4',
         desc='Pages, posters, reels and captions get made, in one look and one voice.',
         get='Finished work, ready for review.'),
    dict(title='Launch', note='Week 5',
         desc='Links, spelling, phone sizes and alt text all get checked before anything goes live.',
         get='A launch checklist with every box ticked.'),
    dict(title='Grow', note='Ongoing',
         desc='I read the numbers, say plainly what moved and what didn’t, and choose the next thing to try.',
         get='A short read-out and a clear next step.'),
]

BOAT = ('<svg viewBox="0 0 34 19" aria-hidden="true"><path d="M1.5 11.5h31l-4 6.2H5.2z" fill="#f4f0e7"/>'
        '<path d="M3.6 14.5h27" stroke="#e1531e" stroke-width="1.3"/><rect x="7" y="6.8" width="20" height="4.7" rx="1" fill="#f4f0e7"/>'
        '<path d="M9 9.2h16" stroke="#0b2438" stroke-width="1.6" stroke-dasharray="1.6 1.4"/><rect x="10.5" y="3.2" width="12.5" height="3.6" rx=".8" fill="#f4f0e7"/>'
        '<rect x="16.4" y="0" width="3.6" height="3.6" fill="#e1531e"/><rect x="16.4" y="1.3" width="3.6" height="1" fill="#f4f0e7"/></svg>')

HOME_FAQ = [
    ('What kind of role are you looking for?', 'A full-time role in marketing, content, design or UX. I’m strongest where they overlap: I can research the audience, design the page, write the words and make the posts that go with it.'),
    ('Which of these projects were real, and which were coursework?', 'Aura Films is live: I look after its website, social media and posts. Bitlane Relocations is a client website still in preview. The sponsorship decks and brand pitches come from my agency role at Alchemist in Mumbai. City of Kingston, Kingston Transit, Sandy Pines and Kasador were done in my St. Lawrence College programs. Every case study says which is which.'),
    ('How do you use AI at work?', 'Every day, as a fast first draft and a second pair of eyes. It helps me draft captions, make images and video, sum up reports and build pages like this one. I check every result before anyone else sees it.'),
    ('Which tools do you work in?', 'Figma and Miro for UX. Photoshop, Premiere Pro, Canva and CapCut for design and content. Hootsuite for planning posts. Claude, Claude Code and Gemini for AI work.'),
    ('Where are you based?', 'Kingston, Ontario. On site, hybrid and remote all work for me.'),
]


GLINTS = [(6, 80, 3), (14, 86, 4), (23, 92, 3.5), (31, 83, 2.5), (9, 95, 4), (36, 90, 3), (44, 96, 3.5), (55, 78.5, 2.5), (58, 84, 3), (27, 77.5, 2), (48, 87, 2.5), (18, 99, 3)]


def live():
    gl = ''.join(f'<i style="left:{x}%;top:{y}%;width:{w}%;--d:{(k * 0.83) % 5:.2f}s"></i>' for k, (x, y, w) in enumerate(GLINTS))
    return ('<div class="hx-live" data-hx="live" aria-hidden="true"><i class="hx-sun"></i>'
            f'<div class="hx-glints">{gl}</div>'
            '<div class="hx-lane"><div class="hx-boat"><div class="hx-bob"><i class="hx-wake"></i><i class="hx-foam"></i>'
            '<img src="media/hero/ferry.webp" alt="" width="520" height="229" decoding="async" draggable="false"></div></div></div></div>')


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
<rect x="66" y="70" width="371" height="200" rx="2" fill="#0b2438"/>
<path d="M38 53 44 41H470L476 53Z" fill="#2c3d35"/><path d="M44 41H470L471 43H43Z" fill="#7d9283" fill-opacity=".45"/>
<g fill="#7f9486" fill-opacity=".8">{_rivets()}</g>
<g class="hx-clk" transform="translate(54 58)">
<circle r="51" fill="#3a4f45"/><circle r="51" fill="none" stroke="#7d9283" stroke-opacity=".4" stroke-width="1.5"/><circle r="46.5" fill="#1d2924"/><circle r="43" fill="url(#hxb-dial)"/>
<g stroke="#0b2438">{ticks}</g>
<line class="hx-hh" x1="0" y1="5" x2="0" y2="-21" stroke="#0b2438" stroke-width="4.6" stroke-linecap="round"/>
<line class="hx-mh" x1="0" y1="6" x2="0" y2="-32" stroke="#0b2438" stroke-width="3" stroke-linecap="round"/>
<line class="hx-sh" x1="0" y1="9" x2="0" y2="-35" stroke="#e1531e" stroke-width="1.3" stroke-linecap="round"/>
<circle r="3.6" fill="#0b2438"/><circle r="1.4" fill="#e1531e"/></g>
</svg>'''


def _tile():
    half = '<div class="hx-h {c}"><span class="g"><span class="gl"></span></span></div>'
    return ('<div class="hx-t">' + ''.join(half.format(c=c) for c in ('ht', 'hb', 'lt', 'lb'))
            + '<i class="hx-hinge"></i><span class="g gw"><span class="gl"></span></span></div>')


def hero():
    inds = {}
    for w in WHEEL:
        inds[w['ind']] = inds.get(w['ind'], 0) + 1
    chips = ('<button type="button" aria-pressed="true">All</button>'
             + ''.join(f'<button type="button" data-ind="{E(k)}" aria-pressed="false">{E(k)}</button>' for k, v in inds.items()))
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
<div class="hx-scene" data-hx="scene"><picture><source media="(max-aspect-ratio: 4/5)" srcset="media/hero/scene-p.webp" width="1080" height="1920"><img class="hx-img" src="media/hero/scene.webp" srcset="media/hero/scene-1280.webp 1280w, media/hero/scene.webp 1920w" sizes="(min-aspect-ratio:1/1) 100vw, 180vh" alt="" fetchpriority="high" decoding="async"></picture>
{live()}</div>
{board()}
<div class="hx-dark" data-hx="dark"></div>
<div class="hx-face" data-hx="face" aria-hidden="true"><div class="hx-fh"><span>Now boarding</span><span>Dock 1</span></div>{_tile() * 4}</div>
<div class="hx-haze" data-hx="haze"></div>
<picture><source media="(max-aspect-ratio: 4/5)" srcset="media/hero/cabin-p.webp" width="1080" height="1920"><img class="hx-win" data-hx="win" src="media/hero/cabin.webp" srcset="media/hero/cabin-1280.webp 1280w, media/hero/cabin.webp 1920w" sizes="(min-aspect-ratio:1/1) 100vw, 180vh" alt="A ferry cabin window looking out at a departures board on a Kingston pier" decoding="async"></picture>
<div class="hx-copy" data-hx="copy"><h1>Marketing you can see <em>working.</em></h1>
<p class="hx-sub">I’m Joel, a marketer and UX designer in Kingston. I research the audience, design the page, write the words and make the posts that go with it.</p>
<div class="hx-ctas"><a class="hx-go" href="portfolio.html" data-mag><span class="lbl">See my work →</span></a><a class="hx-ghost" href="#start">Let’s talk</a></div>
<p class="hx-loc"><i aria-hidden="true"></i><b>Kingston, Ontario</b><span class="sep" aria-hidden="true">·</span><span class="open">Open to full-time roles</span></p></div>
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


PLATE = ['#1b6aa5', '#155a8c', '#1f74b0', '#134f7c', '#1b6aa5', '#0f466e']


def did_links(d, n=3):
    return ''.join(f'<a href="{h}"><img src="media/plates/{t}.webp" alt="" width="240" height="150" loading="lazy" decoding="async"><span><b>{E(a)}</b><small>{E(w)}</small></span><i aria-hidden="true">→</i></a>' for a, w, h, t in d['did'][:n])


def deck():
    """Skills: six clay plates in 3D. The front shows the skill, the back shows what Joel can do and the work that proves it."""
    n = len(DECK)
    ps = []
    for i, c in enumerate(DECK):
        can = ''.join(f'<li>{E(x)}</li>' for x in c['can'])
        ps.append(f'<li class="pl-p" data-name="{E(c["name"])}" style="--c:{PLATE[i % 6]}"><div class="pl-f pl-front"><div class="pl-pic">{img(c["img"], c["alt"], 800, 1000, extra=" draggable=\"false\"")}</div><b class="pl-no" aria-hidden="true">{i+1}</b>'
                  f'<div class="pl-tx"><h3 class="pl-nm">{E(c["name"])}</h3><p class="pl-hd">{c["hd"]}</p><button class="pl-turn" type="button">Turn it over <i aria-hidden="true">↻</i></button></div><i class="pl-dim" aria-hidden="true"></i></div>'
                  f'<div class="pl-f pl-back"><span class="pl-big" aria-hidden="true">{i+1}</span><div class="pl-in"><h4>What I can do</h4><ul class="pl-can">{can}</ul>'
                  f'<div class="pl-wk"><h4>Where I’ve done it</h4>{did_links(c)}</div><p class="pl-go"><a class="btn" href="skill-{c["slug"]}.html"><span class="lbl">Open {E(c["name"])} →</span></a></p></div><i class="pl-dim" aria-hidden="true"></i></div></li>')
    tabs = ''.join(f'<button type="button" aria-label="Go to {E(c["name"])}">{E(c["name"])}</button>' for c in DECK)
    return f'''<section class="pl" id="skills" data-theme="light" aria-labelledby="pl-h"><div class="pl-track"><div class="pl-stage"><div class="pl-night" aria-hidden="true"></div><div class="pl-glow" aria-hidden="true"></div>
<div class="pl-title"><h2 id="pl-h" data-split>Six skills, stacked <em>for your team.</em></h2><p data-rv>Keep scrolling. Each plate comes forward, then turns over to show what I can do and where I’ve done it.</p></div>
<div class="pl-sh" aria-hidden="true"></div><ol class="pl-world" aria-label="The six skills">{"".join(ps)}</ol>
<div class="pl-hud"><p class="pl-num" aria-live="polite"><b>1</b><u>of {n}</u><span>{E(DECK[0]["name"])}</span></p><div class="pl-bar" aria-hidden="true"><i></i></div><div class="pl-tabs">{tabs}</div></div>
</div></div></section>'''


def wk_media(w):
    if w.get('vid'):
        return (f'{img(w["img"], w["alt"], 960, 600)}<video muted loop playsinline preload="none" poster="{w["img"]}" aria-hidden="true"><source data-src="{w["vid"]}" type="video/mp4"></video>'
                f'<span class="wk-logo" aria-hidden="true"><img src="{w["logo"]}" alt="" width="900" height="900" loading="lazy" decoding="async"></span>')
    return img(w["img"], w["alt"], 1600, 1000)


def work_cards(items, title='Four projects, told <em>straight.</em>', lead='A live studio, a relocation website, a City research project and agency work from Mumbai. The rest are in the portfolio.', eyebrow='From the portfolio', all_link=True):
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


# the ferry film is one seamless loop; phones and portrait tablets get the 9:16 cut
RIDE_PQ = '(max-aspect-ratio: 4/5)'


def ride():
    n = len(STOPS)
    data = json.dumps(STOPS, ensure_ascii=False)
    s0 = STOPS[0]
    film = {v: json.load(open(os.path.join(ROOT, f'media/ride/{v}.json'))) for v in 'dp' if os.path.exists(os.path.join(ROOT, f'media/ride/{v}.json'))}
    buoys = ''.join(f'<span class="rd-buoy" style="--x:{4 + (i + .5) * 92 / n:g}%"><em>{s["title"]}</em></span>' for i, s in enumerate(STOPS))
    lst = ''.join(f'<li><div><small>{E(s["note"])}</small><b>{i + 1:02d} · {E(s["title"])}</b>'
                  f'<p>{E(s["desc"])}</p><p><b>What comes out:</b> {E(s["get"])}</p></div></li>' for i, s in enumerate(STOPS))
    return f'''<header class="rd-intro" data-theme="light"><div class="rd-intro-in"><div class="rd-intro-l"><h2 class="rd-intro-h" data-split>Same route, <em>every</em> project.</h2></div>
<p class="rd-intro-sub" data-rv>All aboard the Wolfe Island ferry. Every project I take on makes the same five stops.</p></div></header>
<section class="rd" id="ride" data-theme="light" data-pq="{RIDE_PQ}" data-film=\'{json.dumps(film)}\' aria-label="How I work, step by step"><div class="rd-stage" data-rd="stage">
<div class="rd-film" aria-hidden="true"><picture><source media="{RIDE_PQ}" srcset="media/ride/p-poster.webp" width="648" height="1152"><img src="media/ride/d-poster.webp" alt="" width="1280" height="720" decoding="async" draggable="false"></picture>
<canvas class="rd-cv" data-rd="film" width="1280" height="720"></canvas></div>
<article class="rd-card" data-rd="card" aria-live="polite"><div class="rd-main"><p class="rd-top"><span aria-hidden="true">Boarding pass</span><span data-rd="no">Stop 1 of {n}</span></p>
<div class="rd-tt"><h3 data-rd="title">{s0["title"]}</h3><p data-rd="when">{E(s0["note"])}</p></div>
<p class="rd-desc" data-rd="desc">{E(s0["desc"])}</p></div><div class="rd-stub"><p class="rd-get"><b>What comes out</b><span data-rd="get">{E(s0["get"])}</span></p></div></article>
<div class="rd-route" aria-hidden="true"><div class="rd-line" data-rd="line"><i class="rd-dots"></i><i class="rd-dots rd-done" data-rd="done"></i><i class="rd-start"></i>{buoys}<b class="rd-boat" data-rd="boat">{BOAT}</b></div></div></div>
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
            f'<h2 class="sh-h2" id="nt-h" data-split>Notes from the <em>desk.</em></h2><p class="sh-lead" data-rv>Short, useful write-ups on marketing, design and AI, with the sources linked.</p></div>'
            f'<a class="pill-link" href="insights.html" data-rv><span>All notes</span><span class="ar">→</span></a></header>'
            f'<ul class="nt-grid" style="--areas:\'a a b c\' \'a a b c\'">{"".join(tiles)}</ul></div></section>')


def build_home(notes):
    person = {
        "@context": "https://schema.org", "@type": "Person", "name": "Joel Varghese",
        "jobTitle": "Marketer and UX designer", "address": {"@type": "PostalAddress", "addressLocality": "Kingston", "addressRegion": "ON", "addressCountry": "CA"},
        "sameAs": ["https://www.linkedin.com/in/joel-varghese-604a51184/"],
        "knowsAbout": ["Digital marketing", "UX design", "Graphic design", "Brand identity", "Social media content", "Copywriting", "Brand partnerships", "AI in marketing"],
        "alumniOf": [{"@type": "CollegeOrUniversity", "name": "St. Lawrence College"}, {"@type": "CollegeOrUniversity", "name": "University of Mumbai"}],
    }
    extra = f'<script type="application/ld+json">{json.dumps(person, ensure_ascii=False)}</script>\n'
    body = '\n'.join([hero(), deck(), work_cards(WORK), ride(), faq(HOME_FAQ), notes_section(notes)])
    return page('index.html', 'Joel Varghese · Marketing you can see working', 'Marketer and UX designer in Kingston, Ontario. Research, websites, design, social content and AI, shown in full case studies.', body, extra)
