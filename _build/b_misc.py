"""About (Kingston scene that draws itself), Insights + three notes, Contact, Privacy."""
import re
from b_core import E, eb, img, sk, page, mark, wordmark, LOON, EMAIL, PHONE, TEL, LINKEDIN, ARROW

# ---------------------------------------------------------------- notes
NOTES = [
    dict(slug='grant-forms', k='ux', chip='UX', ph='Ux', img='media/insights/grants-portal-ux.webp',
         title='Grant forms fail at the <em>handoff,</em> not the form.',
         ex='What a semester of research on a grants process taught me: the problems lived between the tools, not inside the form.',
         lede='A semester of UX research on a city grants process, and the one finding that changed how I think about forms.',
         alt='Illustration of wireframes, sticky notes and a laptop on a wooden desk',
         body=[('h2', 'The brief said “portal”'),
               ('p', 'In my St. Lawrence College UX program, I worked on a grants portal project with the City of Kingston. The obvious place to start was the screens: the form, the fields, the buttons.'),
               ('p', 'Interviews and focus groups pointed somewhere else. The process actually ran on three everyday tools: Excel, email and a shared Drive.'),
               ('h2', 'Where forms really break'),
               ('p', 'A form is only the first step of a longer journey. After someone presses submit, the application still has to be saved, tracked, discussed and answered. When those steps live in different tools, problems tend to show up in the gaps, for example:'),
               ('ul', ['Information gets copied from one place to another by hand.', 'Nobody can see the status of an application in one place.', 'Questions go back and forth by email, away from the application itself.']),
               ('h2', 'What I do differently now'),
               ('p', 'Before I touch a form, I map the whole journey, including the parts that happen in inboxes and spreadsheets. Then I ask three questions:'),
               ('ul', ['Where does this information go after submit?', 'Who has to touch it next, and with what tool?', 'How does the person who applied find out what’s happening?']),
               ('p', 'The answers usually show that the fix isn’t a prettier form. It’s fewer handoffs.'),
               ('note', 'This note comes from a college project, January to April 2026. It describes research and wireframes, not a launched system.')]),
    dict(slug='daily-ad-check', k='ads', chip='Ads', ph='Ad', img='media/insights/local-ads-checks.webp',
         title='Small ad budgets need a <em>daily</em> check.',
         ex='Why a hard cap and five minutes a day matter more than clever targeting when the budget is tiny.',
         lede='When the budget is tiny, a hard cap and five minutes a day matter more than clever targeting.',
         alt='Illustration of a phone showing a map pin on a desk by a window, with a lit shopfront across the street',
         body=[('h2', 'Small budgets break quietly'),
               ('p', 'With a large budget, one bad day is a rounding error. With a small one, a single ad set that runs hot can eat a week of spend before anyone notices.'),
               ('p', 'That’s why every campaign I run starts with two rules: one total cap across every platform, and a check every day.'),
               ('h2', 'What the daily check looks at'),
               ('ul', ['Spend so far against the total cap, across Google and Meta together.', 'Anything spending much faster than planned.', 'Ads that aren’t serving at all, which often means a setting or approval problem.', 'Which creative gets clicks most cheaply, so the budget can follow it.']),
               ('h2', 'The rules that make it work'),
               ('p', 'The check only helps if you act on it. These are the rules I agree with clients before launch:'),
               ('ul', ['Nothing new runs, and no budget goes up, without the owner’s yes.', 'Every campaign has an end date, so nothing runs forever by accident.', 'No fake urgency or invented claims in the ads. Small brands can’t afford to lose trust.']),
               ('h2', 'Why it’s worth it'),
               ('p', 'Five minutes a day is cheap insurance. It turns a small budget from a gamble into something you can steer, and it builds the habit of reading the numbers before spending more.'),
               ('note', 'Based on how I run ads for a live client and in agency work. No client figures are shared here.')]),
    dict(slug='nonprofit-month', k='content', chip='Content', ph='Co', img='media/insights/nonprofit-content-month.webp',
         title='Planning a month of <em>nonprofit</em> content.',
         ex='One name, one ask per post and targets you can check: a simple way to plan a month that asks for help without guilt.',
         lede='One name, one ask per post and targets you can check: a simple way to plan a month of posts for a cause.',
         alt='Illustration of a colourful content calendar pinned to a corkboard, with animal photos on it',
         body=[('h2', 'Start with one name'),
               ('p', 'For a spring campaign with Sandy Pines Wildlife Centre, a college project, everything sat under one name: Spring Into Action. A name gives every post a home, and gives people something to remember.'),
               ('h2', 'Give every post one job'),
               ('p', 'Nonprofits need many kinds of help at once, which tempts every post to ask for all of it. I plan each post around a single ask:'),
               ('ul', ['Give: a donation, with a clear sense of what it makes possible.', 'Volunteer: a specific role, and how to sign up.', 'Share: a story worth passing on, with no other ask.']),
               ('h2', 'Fit the platform'),
               ('p', 'The campaign was planned for Facebook, Instagram and TikTok. Same name and look on each, but different shapes: what works as a Facebook post rarely works as a TikTok.'),
               ('h2', 'Write the targets down'),
               ('p', 'Before launch, the campaign set three targets: $10,000 raised, 10 volunteers and a 25% lift in engagement. Writing them down first means the team can check honestly afterwards, and nobody mistakes a goal for a result.'),
               ('h2', 'Keep the schedule realistic'),
               ('p', 'Small teams can’t post all day. A plan the team can keep up beats an ambitious one that stops after a week.'),
               ('note', 'From a St. Lawrence College project in May 2026. The numbers above were targets, not results.')]),
]


def _words(n):
    t = ' '.join((x if isinstance(x, str) else ' '.join(x)) for _, x in n['body'])
    return len(re.findall(r"\w+", t))


for _n in NOTES:
    _n['rt'] = max(2, round(_words(_n) / 200))

KCHIPS = [('all', 'All'), ('ux', 'UX'), ('ads', 'Ads'), ('content', 'Content')]


def byline(rt):
    return f'<p class="in-by"><i aria-hidden="true">jv</i>Joel Varghese · {rt} min read</p>'


def build_insights():
    lead, rest = NOTES[0], NOTES[1:]
    chips = ''.join(f'<button type="button" data-k="{k}" aria-pressed="{"true" if k == "all" else "false"}">{lab}<span>{len(NOTES) if k == "all" else sum(n["k"] == k for n in NOTES)}</span></button>' for k, lab in KCHIPS)
    meta = lambda n, new=False: f'<p class="in-meta"><span class="k">{n["chip"]}</span><span>Dec 2026</span>{"<span class=new>New</span>" if new else ""}</p>'
    lead_html = (f'<a class="in-lead in-item" data-k="{lead["k"]}" href="note-{lead["slug"]}.html">{sk(lead["img"], lead["alt"], 1200, 800, lazy=False)}<div>{meta(lead, True)}'
                 f'<h2>{lead["title"]}</h2><p>{E(lead["ex"])}</p>{byline(lead["rt"])}<span class="in-read">Read the note <b aria-hidden="true">→</b></span></div></a>')
    cards = ''.join(f'<a class="in-card in-item" data-k="{n["k"]}" href="note-{n["slug"]}.html" data-rv style="transition-delay:{k*90}ms">{sk(n["img"], n["alt"], 1200, 800)}{meta(n)}'
                    f'<h3>{n["title"]}</h3><p>{E(n["ex"])}</p></a>' for k, n in enumerate(rest))
    body = f'''<section class="in-hero" data-theme="light" aria-labelledby="in-h">{eb("Insights")}<h1 class="in-h1" id="in-h" data-split>Notes from <em>the desk.</em></h1>
<p class="lede" data-rv>Short, useful write-ups from live client work and class projects. Each one says where it came from.</p>
<div class="in-bar" role="group" aria-label="Filter notes">{chips}</div><p class="in-count">Showing <span data-in-count>{len(NOTES)}</span> of {len(NOTES)} notes</p></section>
<section class="in-wrap" data-theme="light" aria-label="Notes">{lead_html}<div class="in-grid">{cards}</div><p class="in-foot">That’s every note so far ✳ More on the way</p></section>'''
    return page('insights.html', 'Insights · Joel Varghese', 'Short notes on UX, small ad budgets and nonprofit content, from live work and class projects.', body)


def note_page(n):
    parts = []
    for kind, x in n['body']:
        if kind == 'h2':
            parts.append(f'<h2>{E(x)}</h2>')
        elif kind == 'p':
            parts.append(f'<p>{E(x)}</p>')
        elif kind == 'ul':
            parts.append('<ul>' + ''.join(f'<li>{E(li)}</li>' for li in x) + '</ul>')
        elif kind == 'note':
            parts.append(f'<p class="note"><b>Context</b>{E(x)}</p>')
    i = NOTES.index(n)
    nxt = NOTES[(i + 1) % len(NOTES)]
    plain = n['title'].replace('<em>', '').replace('</em>', '')
    body = f'''<header class="ar-head" data-theme="light"><p class="eb" data-rv><i aria-hidden="true"></i><a href="insights.html">Insights</a>&nbsp;/&nbsp;{n["chip"]}</p>
<h1 data-split>{n["title"]}</h1><p class="lede" data-rv>{E(n["lede"])}</p><div data-rv><p class="in-meta"><span class="k">{n["chip"]}</span><span>Dec 2026</span></p>{byline(n["rt"])}</div></header>
<figure class="ar-fig" data-rv>{sk(n["img"], n["alt"], 1200, 800, lazy=False)}<figcaption>Illustration</figcaption></figure>
<article class="ar-body">{"".join(parts)}<div class="ar-end"><a class="arrow-link" href="insights.html">← All notes</a><a class="arrow-link" href="note-{nxt["slug"]}.html">Next: {nxt["title"].replace("<em>", "").replace("</em>", "")} →</a></div></article>'''
    return page(f'note-{n["slug"]}.html', f'{plain} · Joel Varghese', n['lede'], body)


# ---------------------------------------------------------------- about
BOARD = [('2026', 'Aura Films, Kingston', 'Marketing: ads, web, social', 'NOW'),
         ('2025', 'Donald Gordon Hotel', 'Front desk concierge', 'NOW'),
         ('2025–26', 'St. Lawrence College', 'UX Design program', 'PAST'),
         ('2024–25', 'St. Lawrence College', 'Digital marketing, with distinction', 'PAST'),
         ('2023–24', 'Alchemist, Mumbai', 'Digital marketing associate', 'PAST'),
         ('2023', 'University of Mumbai', 'MBA', 'PAST')]
HATS = [('media/svc/ux.webp', 'Painted desk by a limestone window with a wireframe on the screen', 'The researcher', 'UX · Interviews · Journey maps', 'Talks to people first, then designs the page.'),
        ('media/svc/ads.webp', 'Painted street corner at dusk with a map pin over a small shop', 'The ads person', 'Meta · Google · Local search', 'Runs capped campaigns and checks them every day.'),
        ('media/svc/social.webp', 'Painted desk with a phone on a tripod, a ring light and photos in the air', 'The writer', 'Content · Captions · Reels', 'Writes posts that sound like the business, not a robot.'),
        ('media/svc/ai.webp', 'Painted night desk with two monitors and a small clay loon', 'The automator', 'AI · Reports · Alerts', 'Turns weekly busywork into a five-minute review.')]
VALUES = [('Plain numbers', 'Every project starts with one number we agree on, reported in plain words.'),
          ('People before pixels', 'Research and real conversations come before any screen or ad.'),
          ('Small budgets, big care', 'A hard cap, a daily check, and no surprise spending.'),
          ('Honest about what’s unknown', 'College projects are labelled. Targets are called targets. Guesses are called guesses.'),
          ('Kingston first, Ontario wide', 'Based here, working with people anywhere in the province.'),
          ('Keep learning', 'New tools get tested on my own work before they touch yours.')]


def offices(title='Kingston × <em>anywhere.</em>'):
    return f'''<section class="ofc dark" data-theme="dark" aria-labelledby="ofc-h"><div class="ab-in">{eb("Where I work")}<h2 class="h-l" id="ofc-h" data-split>{title}</h2>
<div class="ofc-grid"><article class="ofc-card" data-rv><small>Based in</small><b>Kingston</b><p>Limestone, lake and a lot of small businesses worth knowing. Local time <span class="tm" data-kclock>--:--</span></p></article>
<article class="ofc-card" data-rv style="transition-delay:110ms"><small>Working with</small><b>All of Ontario</b><p>Belleville, Napanee, Ottawa, Toronto and everywhere in between, remotely or in person.</p></article></div>
<p class="ofc-foot"><a href="mailto:{EMAIL}">{EMAIL}</a><a href="tel:{TEL}">{PHONE}</a><a href="{LINKEDIN}" target="_blank" rel="noopener">LinkedIn ↗</a></p></div></section>'''


def build_about():
    rows = ''.join(f'<div class="sb-row"><span class="no"><span class="flap" data-text="{E(w)}" data-delay="{k*90}"></span></span><span class="flap" data-text="{E(a.upper())}" data-delay="{k*90+60}"></span>'
                   f'<span class="what">{E(b.upper())}</span><span class="st"><span class="flap" data-text="{s}" data-delay="{k*90+160}"></span></span></div>' for k, (w, a, b, s) in enumerate(BOARD))
    hats = ''.join(f'<article class="hat" data-rv style="transition-delay:{k*90}ms">{sk(src, alt, 800, 1000)}<b>{t}</b><small>{sm}</small><p>{p}</p></article>' for k, (src, alt, t, sm, p) in enumerate(HATS))
    vals = ''.join(f'<li><i>{k+1:02d}</i><b>{E(t)}</b><p>{E(p)}</p></li>' for k, (t, p) in enumerate(VALUES))
    body = f'''<section class="ab-hero" data-frames="91" data-base="media/about/frames/" data-theme="light" aria-labelledby="ab-h"><div class="ab-stage"><canvas aria-hidden="true"></canvas><div class="ab-dim"></div>
<div class="ab-copy">{eb("About", rv=False)}<h1 class="h-xl" id="ab-h">Hi, I’m <em>Joel.</em></h1><p class="lede">A marketer and UX designer in Kingston, Ontario. I came from Mumbai to study here, and now I help small businesses get found, booked and remembered.</p></div>
<p class="ab-cue" aria-hidden="true">Scroll and Kingston draws itself ↓</p>
<div class="ab-board"><div class="sb" data-theme="dark"><div class="sb-top"><p class="sb-name"><i aria-hidden="true">{mark(' width="15" height="15"')}</i>Where I’ve been</p><p class="sb-time"><span>Kingston<br>local time</span><b data-kclock>--:--</b></p></div>
<div class="sb-cols" aria-hidden="true"><span>When</span><span>Where</span><span class="what">What</span><span>Status</span></div>{rows}<p class="sb-foot">Every stop so far · scroll on</p></div></div></div></section>
<section class="ab-intro" data-theme="light"><div class="ab-in">{eb("The short version")}<div class="duo" style="margin-top:22px"><h2 class="h-l" data-split>A one-person team, <em>on purpose.</em></h2><div class="body" data-rv>
<p>You work with me directly. The person who plans the campaign is the person who builds the page and checks the numbers, so nothing gets lost between a strategist, a designer and an account manager.</p>
<p>My background is a useful mix: a BA in history and philosophy and an MBA from the University of Mumbai, then digital marketing and UX design at St. Lawrence College in Kingston.</p>
<p>Day to day, I run marketing for <strong>Aura Films</strong>, a Kingston photography studio, and work the front desk at the <strong>Donald Gordon Hotel</strong>, which is a daily lesson in listening to people.</p></div></div></div></section>
<section class="hats" data-theme="light" aria-labelledby="hats-h"><div class="ab-in"><div class="hats-head"><div>{eb("Four hats")}<h2 class="h-m" id="hats-h" data-split>One person, <em>four jobs.</em></h2></div>
<p class="lede" data-rv>Small businesses rarely need four agencies. They need one person who can switch hats without dropping the thread.</p></div><div class="hats-grid">{hats}</div></div></section>
<section class="tab" data-theme="light" aria-labelledby="tab-h"><small data-rv>The mark, in motion</small><h2 class="h-l" id="tab-h" data-split>Watch it <em>move.</em></h2>
<div class="tab-dev"><div class="tab-scr"><span class="tab-orb a"><i></i></span><span class="tab-orb b"><i></i></span><span class="tab-logo" aria-label="joel">{wordmark()}</span><a class="tab-pill" href="work.html">See the work →</a></div></div></section>
<section class="vals dark" data-theme="dark" aria-labelledby="vals-h"><div class="ab-in"><div class="vals-head"><div>{eb("Values")}<h2 class="h-l" id="vals-h" data-split>What I <em>work by.</em></h2></div><span>06 VALUES</span></div><ol>{vals}</ol></div></section>
<section class="mis" data-theme="light"><div class="ab-in"><div data-rv>{sk("media/about/ferry.webp", "Illustration of the Wolfe Island ferry crossing in front of Kingston’s waterfront", 1920, 1072)}</div>
<div>{eb("Why I do this")}<h2 class="h-l" data-split>Marketing that <em>listens</em> before it <em>talks.</em></h2>
<p class="lede" data-rv>Most small businesses don’t need more noise. They need the right people to find them, understand them quickly and book. That’s the whole job, and it starts with listening.</p></div></div></section>
{offices()}'''
    return page('about.html', 'About · Joel Varghese', 'Joel Varghese is a marketer and UX designer in Kingston, Ontario, working on ads, websites, content and automation.', body)


# ---------------------------------------------------------------- contact
NEEDS = ['UX & web', 'Ads & local', 'Social & content', 'Partnerships', 'AI & automation', 'Hiring for a role']


def build_contact():
    chips = ''.join(f'<label><input type="checkbox" name="need" value="{E(n)}"><i aria-hidden="true"></i>{E(n)}</label>' for n in NEEDS)
    body = f'''<section class="ct" data-theme="light" aria-labelledby="ct-h"><div>{eb("Contact")}<h1 class="h-xl ct-h1" id="ct-h" data-split>Let’s build <em>momentum.</em></h1>
<p class="lede" data-rv>Tell me what you’re working on, or the role you’re hiring for. I read every message myself.</p>
<div class="ct-art" data-rv data-theme="dark">{LOON()}<span class="glow" aria-hidden="true"></span><span class="microtag">Loonie · awaiting your brief</span></div>
<p class="ct-lines" data-rv><a href="mailto:{EMAIL}">{EMAIL}</a><a href="tel:{TEL}">{PHONE}</a><a href="{LINKEDIN}" target="_blank" rel="noopener">LinkedIn ↗</a></p></div>
<form class="ct-form" data-mailto="{EMAIL}" data-rv><div class="ct-form-top"><h2>Tell me about it</h2><span>Replies in 1 business day</span></div>
<div class="ct-grid"><div class="ct-f"><label for="cf-name">Name</label><input id="cf-name" name="name" autocomplete="name" required></div>
<div class="ct-f"><label for="cf-email">Email</label><input id="cf-email" name="email" type="email" autocomplete="email" required></div>
<div class="ct-f"><label for="cf-co">Company <small>(optional)</small></label><input id="cf-co" name="company" autocomplete="organization"></div>
<div class="ct-f"><label for="cf-about">What’s this about?</label><select id="cf-about" name="about"><option>A project</option><option>A job opening</option><option>Just saying hi</option></select></div>
<fieldset class="ct-f w"><legend>What do you need? <small>(pick any)</small></legend><div class="ct-chips">{chips}</div></fieldset>
<div class="ct-f w"><label for="cf-msg">Message</label><textarea id="cf-msg" name="message" rows="5" placeholder="The goal, the timing, what isn’t working today."></textarea></div></div>
<div class="ct-send"><p>This opens your email app. Nothing is stored on this site. <a href="privacy.html">Privacy</a></p>
<button class="btn" type="submit" data-busy="Opening your email…" data-done="Draft ready ✳"><span class="lbl">Send it →</span></button></div>
<p class="ct-ok" role="status">Your email app should open with the message filled in. If it didn’t, write to {EMAIL}.</p></form></section>
{offices("Kingston × <em>anywhere.</em>")}'''
    return page('contact.html', 'Contact · Joel Varghese', 'Start a project or talk about a role with Joel Varghese, a marketer and UX designer in Kingston, Ontario.', body)


def build_privacy():
    body = f'''<article class="prose" data-theme="light">{eb("Privacy")}<h1 class="h-l" data-split>Privacy, in <em>plain words.</em></h1><p>Last updated December 2026.</p>
<h2>What this site collects</h2><p>Nothing, on purpose. There are no analytics, ad trackers or tracking cookies on this site.</p>
<h2>The contact forms</h2><p>The forms here don’t send anything to a server. Pressing send opens your own email app with the message filled in, and you decide whether to send it.</p>
<h2>Third parties</h2><ul><li>Fonts load from Google Fonts, which receives your IP address like any web request.</li><li>A small smooth-scrolling script (Lenis) loads from the jsDelivr network.</li><li>Links to LinkedIn and client websites leave this site and follow their own policies.</li></ul>
<h2>Your browser</h2><p>For this visit only, the site remembers that you’ve already seen the opening animation. It uses your browser’s session storage, which clears when you close the tab.</p>
<h2>Questions</h2><p>Email me at <a href="mailto:{EMAIL}">{EMAIL}</a>.</p></article>'''
    return page('privacy.html', 'Privacy · Joel Varghese', 'What this site collects (nothing), how the contact forms work and which third parties load.', body, with_cta=False)


def build_misc():
    out = {'about.html': build_about(), 'insights.html': build_insights(), 'contact.html': build_contact(), 'privacy.html': build_privacy()}
    for n in NOTES:
        out[f'note-{n["slug"]}.html'] = note_page(n)
    return out
