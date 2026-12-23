"""Work archive (folder with tabs) and the case-study pages (browser frame, numbers, chapters, galleries, diagrams)."""
from b_core import E, eb, img, sk, page, ARROW, ARROW_UR, SEARCH, CASES

# ---------------------------------------------------------------- vector diagrams (honest schematics, no fake screenshots)
MK = ('<defs><marker id="ah" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="ah" d="M0 0L10 5L0 10z"/></marker>'
      '<marker id="ao" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="ah o" d="M0 0L10 5L0 10z"/></marker></defs>')


def bx(x, y, w, h, label='', sub='', cls='', lc='t', r=12):
    s = f'<rect class="bx {cls}" x="{x:g}" y="{y:g}" width="{w:g}" height="{h:g}" rx="{r}"/>'
    cx = x + w / 2
    if label and sub:
        s += f'<text class="{lc}" x="{cx:g}" y="{y + h/2 - 4:g}" text-anchor="middle">{label}</text><text x="{cx:g}" y="{y + h/2 + 16:g}" text-anchor="middle">{sub}</text>'
    elif label:
        s += f'<text class="{lc}" x="{cx:g}" y="{y + h/2 + 6:g}" text-anchor="middle">{label}</text>'
    return s


def ln(d, cls='', head=True):
    m = (' marker-end="url(#ao)"' if 'o' in cls.split() else ' marker-end="url(#ah)"') if head else ''
    return f'<path class="ln {cls}" d="{d}"{m}/>'


def g(i, inner):
    return f'<g class="s" style="--d:{i}">{inner}</g>'


def svg(vb, body, label):
    return f'<svg class="dg" viewBox="{vb}" role="img" aria-label="{E(label)}">{MK}{body}</svg>'


def dg_city():
    tools = ['Email', 'Excel', 'SharePoint', 'Drive', 'Dropbox']
    b = [g(0, '<text x="0" y="26">TODAY</text><text x="1000" y="26" text-anchor="end">FIVE PLACES, NO SINGLE VIEW</text>'),
         g(1, bx(0, 60, 130, 60, 'Applicant') + bx(870, 60, 130, 60, 'City staff')),
         g(2, '<rect class="bx g" x="168" y="46" width="664" height="88" rx="18"/>')]
    for i, t in enumerate(tools):
        b.append(g(3 + i, bx(184 + i * 128, 66, 112, 48, t, r=10)))
    b.append(g(8, ln('M136 90H160') + ln('M840 90H862')))
    b.append(g(9, '<path class="ln" d="M0 196H1000" stroke-dasharray="2 8" opacity=".5"/>'))
    b.append(g(10, '<text x="0" y="262">WHAT THE PROTOTYPE TESTED</text>'))
    b.append(g(11, bx(0, 290, 150, 60, 'Applicant') + bx(330, 278, 340, 84, 'One portal', 'COMPLETENESS CHECKS · ADAPTIVE FORMS', 'o', 't w') + bx(850, 290, 150, 60, 'City staff')))
    b.append(g(12, ln('M156 320H322', 'o s') + ln('M678 320H842', 'o s')))
    return svg('0 0 1000 370', ''.join(b), 'Diagram: today a grant application passes through email, Excel, SharePoint, Google Drive and Dropbox. The prototype tested one portal with completeness checks and adaptive forms.')


def dg_transit():
    b = [g(0, '<text x="0" y="22">BEFORE</text><text x="540" y="22">AFTER</text>')]
    b.append(g(1, bx(180, 44, 100, 36, 'Home')))
    kids = [12, 66, 120, 174, 228, 282, 336, 390]
    depth = [3, 1, 4, 0, 2, 3, 1, 2]
    s = ''
    for x, d in zip(kids, depth):
        s += f'<path class="ln s" d="M230 80V104H{x+18:g}V128" opacity=".55"/>'
        s += f'<rect class="bx" x="{x}" y="128" width="36" height="22" rx="5"/>'
        for k in range(d):
            y = 170 + k * 40
            s += f'<path class="ln s" d="M{x+18:g} {y-20 if k else 150:g}V{y:g}" opacity=".4"/><rect class="bx" x="{x+4}" y="{y}" width="28" height="20" rx="4" opacity="{.95 - k*.18:.2f}"/>'
    b.append(g(2, s))
    b.append(g(3, bx(720, 44, 100, 36, 'Home')))
    cx = [600, 770, 940]
    s2 = ''
    for i, x in enumerate(cx):
        s2 += f'<path class="ln o s" d="M770 80V104H{x:g}V128"/>' + f'<rect class="bx o" x="{x-62:g}" y="128" width="124" height="36" rx="9"/><text class="t w" x="{x:g}" y="152" text-anchor="middle">Task {i+1}</text>'
        for k in range(3):
            xx = x - 54 + k * 38
            s2 += f'<path class="ln s" d="M{x:g} 164V180H{xx+16:g}V196" opacity=".55"/><rect class="bx" x="{xx}" y="196" width="32" height="22" rx="5"/>'
    b.append(g(4, s2))
    b.append(g(5, '<text x="0" y="380">DEEP AND UNEVEN</text><text x="540" y="380">GROUPED BY RIDER TASK</text>'))
    return svg('0 0 1000 392', ''.join(b), 'Schematic: a deep, uneven site map before, and a shallow site map grouped into three rider tasks after.')


def dg_kasador():
    steps = [('TikTok', '22K+ FOLLOWERS'), ('Second look', 'VIEWERS SEE THEM AGAIN'), ('Email', 'MAILCHIMP SEGMENTS'), ('Shows', 'TOUR · SPOTIFY · MERCH')]
    b = [g(0, '<text x="0" y="26">THE FAN PATH THE PLAN BUILT</text>')]
    for i, (t, s) in enumerate(steps):
        b.append(g(1 + i, bx(i * 260, 52, 220, 76, t, s, 'o' if i == 3 else '', 't w' if i == 3 else 't')))
    b.append(g(5, ln('M226 90H252', 's') + ln('M486 90H512', 's') + ln('M746 90H772', 'o s')))
    b.append(g(6, '<path class="ln" d="M0 170H1000" stroke-dasharray="2 8" opacity=".5"/><text x="0" y="222">ALONGSIDE IT</text>'))
    b.append(g(7, bx(0, 244, 480, 64, 'North Roast bundles', 'CO-BRANDED COFFEE WITH A KINGSTON ROASTER') + bx(520, 244, 480, 64, 'SEO fixes', 'PAGE TEXT · SPEED · ALT TEXT · BLOG')))
    return svg('0 0 1000 320', ''.join(b), 'Diagram: the fan path in the plan, from TikTok to a second look at the band to segmented email to shows, Spotify and merch, alongside North Roast co-branded coffee bundles and SEO fixes.')


def dg_sandy():
    items = [(170, '$10K', 'RAISED BY MAY 31'), (500, '10', 'VOLUNTEERS BY JULY 31'), (830, '+25%', 'ENGAGEMENT')]
    b = []
    for i, (x, big, lab) in enumerate(items):
        r = 104
        b.append(g(i, f'<circle cx="{x}" cy="150" r="{r}" fill="none" stroke="#f1ece11f" stroke-width="10"/>'
                      f'<circle cx="{x}" cy="150" r="{r}" fill="none" stroke="#ea5f27" stroke-width="10" stroke-dasharray="2 14" stroke-linecap="round"/>'
                      f'<text class="big" x="{x}" y="160" text-anchor="middle">{big}</text><text x="{x}" y="190" text-anchor="middle">{lab}</text>'
                      f'<text class="k" x="{x}" y="{150 - r - 20}" text-anchor="middle">TARGET</text>'))
    s = ''
    for x, t in [(230, 'FACEBOOK'), (430, 'INSTAGRAM'), (630, 'TIKTOK')]:
        s += f'<rect class="bx" x="{x}" y="300" width="140" height="40" rx="20"/><text x="{x+70}" y="325" text-anchor="middle">{t}</text>'
    b.append(g(3, s))
    b.append(g(4, '<text x="500" y="374" text-anchor="middle">SPRING INTO ACTION · SPRING 2025</text>'))
    return svg('0 0 1000 384', ''.join(b), 'Diagram: the three campaign targets, $10,000 raised by May 31, 10 volunteers by July 31 and a 25% engagement lift, across Facebook, Instagram and TikTok.')


def dg_bitlane():
    steps = [('JUN 12', 'First build', 'V1 + INNER PAGES'), ('JUL 11', 'Black redesign', 'VIDEO HERO · LEGAL'), ('JUL 12 TO 29', 'Rounds of polish', 'TRUCK · TAPE · MAP'),
             ('AUG 3', 'Content refresh', 'HERO · SERVICES'), ('SEP 28 TO OCT 28', 'Motion pass', '3D BOX · GSAP')]
    b = [g(0, '<path class="ln" d="M90 40H910" stroke-dasharray="2 8" opacity=".5"/>')]
    for i, (d, t, s) in enumerate(steps):
        x = i * 205
        last = i == len(steps) - 1
        b.append(g(1 + i, f'<circle class="bx{" o" if last else ""}" cx="{x + 90}" cy="40" r="8"/><text class="k" x="{x + 90}" y="18" text-anchor="middle">{d}</text>'
                          + bx(x, 74, 180, 76, t, s, 'o' if last else '', 't w' if last else 't')))
    return svg('0 0 1000 160', ''.join(b), 'Timeline: first build on June 12, 2026, a black redesign on July 11, rounds of polish from July 12 to 29, a content refresh on August 3, and a motion pass from September 28 to October 28.')


def dg_nightwood():
    t = lambda x, y, w, l, c='', lc='t b': bx(x, y, w, 58, l, '', c, lc)
    top = ['About', 'Shows', 'Tickets', 'Support', 'Contact']
    b = [g(0, t(300, 0, 160, 'Home', 'o', 't b w'))]
    b.append(g(1, ''.join(f'<path class="ln s" d="M380 58V88H{70 + i * 155}V118"/>' for i in range(5))))
    b.append(g(2, ''.join(t(i * 155, 118, 140, l, 'o' if l == 'Shows' else '', 't b w' if l == 'Shows' else 't b') for i, l in enumerate(top))))
    b.append(g(3, ''.join(f'<path class="ln s" d="M225 176V206H{x}V236"/>' for x in (110, 350, 610))))
    b.append(g(4, t(0, 236, 220, 'Current season', 'o', 't b w') + t(250, 236, 200, 'Upcoming') + t(480, 236, 260, 'Past productions')))
    b.append(g(5, ''.join(f'<path class="ln s" d="M110 294V324H{70 + i * 155}V354"/>' for i in range(3))))
    b.append(g(6, ''.join(t(i * 155, 354, 140, f'Show {i + 1}') for i in range(3))))
    return svg('0 0 760 414', ''.join(b), 'Site map: Home leads to About, Shows, Tickets, Support and Contact. Shows opens to Current season, Upcoming and Past productions. Current season opens to each show.')


# ---------------------------------------------------------------- figures
# ('img'|'wide', src, alt, w, h, cap) · ('win', src, alt, w, h, url, cap[, 'wide']) · ('vid', src, poster, alt, w, h, cap[, 'wide'])
# ('shelf', cap, rows, id) where a tile is ('img'|'vid'|'ph', src, poster, alt, w, h) · ('dg', fn, cap)
def media(kind, src, poster, alt, w, h, lazy=True):
    ar = f'style="aspect-ratio:{w}/{h}"'
    if kind == 'vid':
        return (f'<span class="sk sk-v" {ar}>{img(poster, alt, w, h, lazy=lazy)}'
                f'<video muted loop playsinline preload="none" aria-hidden="true"><source data-src="{src}" type="video/mp4"></video></span>')
    return f'<span class="sk" {ar}>{img(src, alt, w, h, lazy=lazy)}</span>'


def win(src, alt, w, h, url, kind='img', poster=None, lazy=True):
    return (f'<span class="cs-fwin"><span class="cs-fwin-bar" aria-hidden="true"><i></i><i></i><i></i><span>{E(url)}</span></span>'
            f'{media(kind, src, poster, alt, w, h, lazy)}</span>')


def figure(f):
    cap = lambda c: f'<figcaption>{E(c)}</figcaption>' if c else ''
    k = f[0]
    if k in ('img', 'wide'):
        _, src, alt, w, h, c = f
        return f'<figure class="cs-f{" wide" if k == "wide" else ""}" data-rv>{media("img", src, None, alt, w, h)}{cap(c)}</figure>'
    if k == 'win':
        src, alt, w, h, url, c = f[1:7]
        wide = len(f) > 7 and f[7] == 'wide'
        return f'<figure class="cs-f{" wide" if wide else ""}" data-rv>{win(src, alt, w, h, url)}{cap(c)}</figure>'
    if k == 'vid':
        src, poster, alt, w, h, c = f[1:7]
        wide = len(f) > 7 and f[7] == 'wide'
        return f'<figure class="cs-f{" wide" if wide else ""}" data-rv>{media("vid", src, poster, alt, w, h)}{cap(c)}</figure>'
    if k == 'shelf':
        _, c, rows, fid, *opt = f
        sums = [sum(t[4] / t[5] for t in row) for row in rows]
        top = max(sums)
        n_top = len(rows[sums.index(top)])
        rs = ''
        for row, s in zip(rows, sums):
            ts = ''
            for kind, src, poster, alt, w, h in row:
                ts += f'<div class="tile{" ph" if kind == "ph" else ""}" style="--f:{w / h:.4f}">{media("vid" if kind == "vid" else "img", src, poster, alt, w, h)}</div>'
            # 'even' shelves keep one tile size: a shorter row is narrowed and centred instead of stretched to full width
            ev = 'even' in opt and s < top
            rw = f' ev" style="--rw:calc((100% - {12 * (n_top - 1)}px) * {s / top:.4f} + {12 * (len(row) - 1)}px)' if ev else ''
            rs += f'<div class="cs-shelf-row{rw}">{ts}</div>'
        idattr = f' id="{fid}"' if fid else ''
        return f'<figure class="cs-f cs-shelf wide"{idattr} data-rv>{rs}{cap(c)}</figure>'
    _, fn, c = f
    return f'<figure class="dgf wide" data-rv>{fn()}{cap(c)}</figure>'


def T(kind, src, alt, w, h, poster=None):
    return (kind, src, poster, alt, w, h)


def sec(fid, title, what, goal, did, outcome):
    """One project inside a case page: what it was, the goal, what I did and where it ended up."""
    return ('sec', fid, title, what, goal, did, outcome)


# ---------------------------------------------------------------- case data
A, B, K, SP, KA, AL, IM, D, X, NW = ('media/cases/' + d for d in ('aura', 'bitlane', 'kingston', 'sandy-pines', 'kasador', 'alchemist', 'impact', 'design', 'extras', 'nightwood'))
C = {}
C['aura-films'] = dict(
    name='Aura Films', kind='Social media and website', client='Aura Films · Kingston, Ontario', thumb='media/thumbs/aura-films.webp',
    h1='A photo studio’s social media, <em>looked after post by post.</em>',
    meta=[('Client', 'Aura Films, a photography studio serving Ontario'), ('Role', 'Social media, content and the website'), ('When', '2026, ongoing'), ('Tools', 'Canva, CapCut, Claude Code, schema markup')],
    shot=('vid', f'{A}/hero.mp4', f'{A}/hero.webp', 'The looping photo reel from the Aura Films home page', 960, 600), url='itsaurafilms.com',
    cap='The home page reel on itsaurafilms.com',
    links=[('Website ↗', 'https://itsaurafilms.com'), ('Instagram ↗', 'https://www.instagram.com/aura.filmsca/'), ('Facebook ↗', 'https://www.facebook.com/1527634730427526')],
    glance=[('The goal', 'Help people in Kingston and across Ontario find the studio, like what they see and book a session.'),
            ('What I did', 'I run the studio’s social media: I plan the posts, write the captions and make the posters and reels. I built the website too, and I keep it up to date.'),
            ('What I made', 'Seasonal posters, reels that work with the sound off, a gallery of 128 photos, holiday pages that close themselves and a booking form that goes straight to the studio’s inbox.'),
            ('How it ended', 'The website is live and the posts keep going out. Booking numbers belong to the studio, so they stay private.')],
    nums=[(128, '', '', 'photos sorted into the website gallery', True), (8, '', '', 'kinds of shoot the posts and pages cover, from weddings to architecture', False),
          (31, '', '', 'December, the day the holiday page closes itself', False)],
    nnote='These are facts about the work. Results belong to the studio, so they stay with the studio.',
    prob_h='Strong photos. A quiet <em>online presence.</em>',
    prob=['Albin shoots weddings, couples, families, newborns and seasonal mini sessions across Ontario. The photos speak for themselves, once someone finds them.',
          'The studio had a handful of Google reviews while the local leaders had dozens. Its feed and its website also had to keep up with every season without constant edits.'],
    built_h='The posts and the pages, <em>pulling together.</em>',
    built='Each piece hands people to the next. A post leads to the right page, the page answers the questions, and the booking form lands straight in the studio’s inbox.',
    cards=[('A feed with a plan', 'Posts follow the studio’s real year: snow minis, holidays, engagements and wedding season, each planned before it is needed.'),
           ('Posters and silent reels', 'Seasonal posters and reels with on-screen text, made from the studio’s own photos. No countdowns and no fake urgency.'),
           ('Captions that sound like the studio', 'Warm, short and specific, with one clear next step.'),
           ('Seasonal pages that close themselves', 'Holiday minis open for any day in December and close on their own after the 31st. The date list only shows days that are still open.'),
           ('Booking that reaches the inbox', 'Every form goes straight to the studio’s email. I tested it end to end before sharing the link.'),
           ('Readable by search and AI', 'Clear titles and descriptions, business and FAQ markup, an llms.txt summary and honest sitemap dates.')],
    figs=[sec('reels', 'The social side', 'Reels and posters for Instagram and Facebook, cut from real sessions.',
              'Make someone stop, recognise the feeling and tap through.',
              'Picked the photos, wrote the on-screen lines, edited the reels and set up the posts for approval.',
              'A set of reels that work with the sound off, so music can be added when each one is posted.'),
          ('shelf', 'Two of the silent reels, and the site on a phone.',
           [[T('vid', f'{A}/reel-brand.mp4', 'Aura Films brand reel with on-screen text', 540, 960, f'{A}/reel-brand.webp'),
             T('vid', f'{A}/reel-couples.mp4', 'Aura Films couples reel with on-screen text', 540, 960, f'{A}/reel-couples.webp'),
             T('ph', f'{A}/site-phone.webp', 'The Aura Films home page on a phone', 780, 1688)]], ''),
          sec('site', 'The website', 'The place every post points to: itsaurafilms.com.',
              'Answer the questions people ask before they book, on any phone.',
              'Built the gallery, the seasonal pages, the FAQ and the booking form, then wrote the text for search and AI answers.',
              'A site that updates itself with the season, so nobody lands on a session that has ended.'),
          ('win', f'{A}/site-seasonal.webp', 'The Aura Films seasonal mini sessions page', 1440, 900, 'itsaurafilms.com/seasonal', 'Seasonal minis: the page that closes itself'),
          ('win', f'{A}/site-gallery.webp', 'The Aura Films gallery page with filters by kind of shoot', 1440, 900, 'itsaurafilms.com/gallery', 'The gallery, sorted by kind of shoot'),
          ('win', f'{A}/site-home.webp', 'The Aura Films home page photo mosaic', 1440, 900, 'itsaurafilms.com', 'The home page'),
          ('win', f'{A}/site-homes.webp', 'The architecture section of the Aura Films home page', 1440, 900, 'itsaurafilms.com', 'Homes and spaces, one of the newer services')],
    strip='WEDDINGS ✳ ENGAGEMENTS ✳ FAMILY ✳ NEWBORN ✳ PORTRAITS ✳ SEASONAL MINIS ✳ ',
    quote='Nothing gets posted or published until the owner says <em>yes.</em>', qcap='The rule I work by on Aura Films',
    hard_h='Beautiful photos are <em>only the start.</em>', hard='A small studio competes with everyone in the feed. These were the calls that mattered most:',
    hcards=[('Real photos only', 'Everything comes from the studio’s own sessions, so what people see is what they book.'),
            ('Simple beats busy', 'One photo, one line and one next step reads faster than a crowded poster.'),
            ('Timing around real dates', 'Seasonal posts have to stop before sessions fill or dates pass, so each set has an end date from the start.'),
            ('Reviews, the free win', 'Happy clients who leave a Google review help the studio more than any post, so asking for them is part of the plan.')],
    take_h='Good social media is <em>a habit,</em> not a burst.',
    take=['Real photos, clear pages, steady posts and a second pair of eyes on everything. That is how I would look after any brand’s channels.'],
    tbtn=('Visit itsaurafilms.com ↗', 'https://itsaurafilms.com', True),
    tags=['Live client', 'Social media', 'Website', 'Content'],
)
C['bitlane'] = dict(
    name='Bitlane Relocations', kind='Website design & build', client='Bitlane Relocations · Kingston, Ontario', thumb='media/thumbs/bitlane.webp',
    h1='A moving company’s website, built to feel <em>as solid as the move.</em>',
    meta=[('Client', 'Bitlane Relocations, a moving company based in Kingston'), ('Role', 'Web design and build, with AI-assisted coding'), ('When', 'June to October 2026'), ('Stack', 'Next.js, Tailwind, GSAP, Three.js, Leaflet')],
    shot=('img', f'{B}/site-hero.webp', 'The Bitlane Relocations home page: “Kingston’s most trusted movers”, with a quote form', 1440, 900), url='joelvarghese-hack.github.io/Bitlane-Website',
    cap='The preview build on GitHub Pages', links=[('See the preview ↗', 'https://joelvarghese-hack.github.io/Bitlane-Website/')],
    glance=[('The goal', 'Get people who are planning a move to ask Bitlane for a quote.'),
            ('What I did', 'I designed and built the whole website: the page plan, the words, every screen and the code, with AI-assisted coding.'),
            ('What I made', 'Seven pages, with a quote form on the first screen, a map of every city they serve, a side-by-side comparison with other movers and a truck that drives in as you scroll.'),
            ('How it ended', 'The full site is built and in preview. It goes live once the client sends the final phone number, reviews and photos.')],
    nums=[(7, '', '', 'pages, from the home page to a PIPEDA-aligned privacy policy', False), (13, '', '', 'sections on the home page, from the quote form to the FAQ', False),
          (4, '', '', 'regions on the service map: the GTA, Eastern Ontario, Ottawa and Montreal', False), (5, '', '', 'months of build rounds, June to October 2026', True)],
    nnote='A preview build, not launched yet. The phone number, ratings and some photos are placeholders until the client sends real ones.',
    prob_h='Moving is stressful. The website <em>shouldn’t add to it.</em>',
    prob=['Bitlane moves homes and offices from Kingston across the Greater Toronto Area, Eastern Ontario, Ottawa and Montreal. People about to move want three answers fast: can you do it, what will it roughly take, and can I trust you.',
          'The site had to give all three on the first screen, look premium enough to earn the call, and stay easy to use on a phone.'],
    built_h='One dark, confident site, <em>quote form first.</em>',
    built='I designed the whole site around the quote: a form in the hero, proof right under it, and every section after that answering one worry people have before they book movers. I built it with AI-assisted coding, then refined it round by round.',
    cards=[('A quote form up front', 'Pick-up and drop-off postal codes on the first screen, with the same form on the contact page and a thank-you page after it.'),
           ('The brand, carried through', 'The client’s red and near-black, their logo and their truck film, used the same way on every page.'),
           ('Motion with a job', 'A truck that drives in on scroll, a slanted tape marquee, a 3D moving box and count-up stats.'),
           ('A service-area map', 'A Leaflet map with the cities they serve, so people can check coverage without calling.'),
           ('A straight comparison', 'A “don’t settle for less” section: what goes wrong with other movers, and what Bitlane does instead.'),
           ('Privacy, terms and a clean pass', 'A PIPEDA-aligned privacy policy and terms page, plus a security, accessibility and SEO pass.')],
    figs=[('vid', f'{B}/film.mp4', f'{B}/film.webp', 'A Bitlane moving truck driving down a tree-lined street', 1280, 720, 'The client’s own brand film, used as the site’s hero video', 'wide'),
          ('win', f'{B}/site-services.webp', 'The moving services section under the slanted tape marquee', 1440, 900, 'bitlane · services', 'Services, under the tape marquee'),
          ('win', f'{B}/site-compare.webp', 'The “Don’t settle for less” comparison section', 1440, 900, 'bitlane · comparison', 'Other movers on the left, Bitlane on the right'),
          ('win', f'{B}/site-areas.webp', 'The “Areas we serve” map and city list', 1440, 900, 'bitlane · areas we serve', 'Every city they serve, on a live map', 'wide'),
          ('shelf', 'The same site on a phone', [[T('ph', f'{B}/site-phone.webp', 'The Bitlane home page on a phone', 780, 1688), T('ph', f'{B}/site-phone-work.webp', 'The Bitlane work gallery on a phone', 780, 1688)]], ''),
          ('dg', dg_bitlane, 'How the build went, from the first version to the latest pass.')],
    strip='QUOTE FORM ✳ TRUCK REVEAL ✳ TAPE MARQUEE ✳ 3D BOX ✳ SERVICE MAP ✳ PIPEDA PRIVACY ✳ ',
    quote='Answer the worry, then ask for the <em>booking.</em>', qcap='The rule I built by',
    hard_h='Premium, but <em>never slow.</em>', hard='A moving site has to impress and still load fast on a phone in a hurry. These were the calls that mattered:',
    hcards=[('Motion that earns its place', 'Every animation shows something real: the truck, the tape, the box. Nothing moves just to move.'),
            ('Phones first, in practice', 'Most people check movers on a phone, so every section was checked at phone size before it shipped.'),
            ('No dashes, no fluff', 'Plain, confident copy in the brand’s voice, with no filler between people and the quote form.'),
            ('Honest placeholders', 'Where real details weren’t ready yet, the build marks them as placeholders to swap before launch.')],
    take_h='A good service site is a <em>list of worries,</em> answered in order.',
    take=['Can you do it, what will it take, can I trust you. Put those answers in that order, make the quote one tap away, and let the design carry the confidence.'],
    tbtn=('See the preview ↗', 'https://joelvarghese-hack.github.io/Bitlane-Website/', True),
    tags=['Client website', 'Web design', 'Build'],
)
C['city-of-kingston'] = dict(
    name='City of Kingston', kind='UX research · College project', client='City of Kingston · St. Lawrence College project', thumb='media/thumbs/city-of-kingston.webp',
    h1='A grants process that lived in <em>five different tools.</em>',
    meta=[('Client', 'City of Kingston, through my St. Lawrence College UX program'), ('Role', 'Lead UX researcher: journey maps and wireframes'), ('Team', 'Four students'), ('When', 'January to April 2026')],
    shot=('img', f'{K}/proto-dashboard.webp', 'Prototype staff dashboard for a City grants portal, with counts of active grants and applications that need action', 1440, 900), url='student concept · grants portal',
    cap='Student concept prototype, not an official City of Kingston site', links=[],
    glance=[('The goal', 'Make the City’s community grants easier to apply for, and easier for staff to review.'),
            ('What I did', 'I led the research on a team of four, then worked on the journey map and the wireframes.'),
            ('What I made', 'A comparison of six municipalities, a focus group with five City staff, partner interviews, a map of all 11 steps in a grant cycle and a 10-screen prototype.'),
            ('How it ended', 'One clear idea for a single grants portal, shown as a working prototype. It is a student concept, so the City has not launched it.')],
    nums=[(6, '', '', 'municipalities compared, from Thunder Bay to Halifax', False), (5, '', '', 'City staff in the focus group, from three departments', False),
          (11, '', '', 'phases in the staff journey map', False), (10, '', '', 'screens in the working prototype', True)],
    nnote='A college project with the City as a real client. Staff and partners stay unnamed, and no live results are claimed.',
    prob_h='Before redesigning the portal, find out <em>where the work really happens.</em>',
    prob=['The City asked how its community grants could run better, for the groups applying and for the staff reviewing them. We started with a literature review and a look at how six other municipalities run grants: Thunder Bay, Kamloops, Belleville, Vancouver, Ottawa and Halifax.',
          'Then we listened. A focus group on March 6, 2026 brought five City staff from three departments together for over an hour, and interviews with the Kingston Arts Council and the City’s United Way liaison filled in the partner side.'],
    built_h='A journey map first, <em>then</em> a prototype.',
    built='I led the research and turned what staff told us into an 11-phase journey map of a full grant cycle. Every screen in the prototype answers a problem on that map.',
    cards=[('A six-city scan', 'How other municipalities take, score and report on applications, including a Thunder Bay case with one program on email and another on SurveyMonkey Apply.'),
           ('The focus group', 'Five staff, three departments, one table: where the time goes, what breaks and what they work around.'),
           ('The journey map', 'Eleven phases of a grant cycle, from setting up a program to reporting on impact, with the touchpoints, pain points and feelings at each step.'),
           ('Partner interviews', 'The Kingston Arts Council and the United Way liaison, on how the process looks from outside City Hall.'),
           ('Wireframes', 'Low-fidelity screens to test the structure before any visual design.'),
           ('A 10-screen prototype', 'A semi-functional portal: dashboard, grants, applications, review and scoring, reporting, payments and user management.')],
    figs=[('wide', f'{K}/journey-map.webp', 'The internal grant staff journey map: eleven phases with touchpoints, pain points and emotions', 2000, 1125, 'The staff journey map: eleven phases of one grant cycle'),
          ('win', f'{K}/wire-dashboard.webp', 'Grey low-fidelity wireframe of the staff dashboard', 1440, 900, 'wireframe · dashboard', 'First pass: the dashboard as a lo-fi wireframe'),
          ('win', f'{K}/proto-review-scoring.webp', 'Prototype review and scoring screen', 1440, 900, 'prototype · review & scoring', 'Review and scoring, with each reviewer’s progress'),
          ('win', f'{K}/proto-applications-list.webp', 'Prototype applications list with eligibility shown for each application', 1440, 900, 'prototype · applications', 'Applications, with eligibility flagged up front'),
          ('win', f'{K}/proto-grant-details.webp', 'Prototype grant program details with a timeline', 1440, 900, 'prototype · grant details', 'One program, its budget and its timeline'),
          ('win', f'{K}/proto-reporting.webp', 'Prototype reporting and outcomes screen', 1440, 900, 'prototype · reporting', 'Reporting, after the money goes out'),
          ('win', f'{K}/proto-payments.webp', 'Prototype payments and funding decisions screen', 1440, 900, 'prototype · payments', 'Payments and funding decisions'),
          ('dg', dg_city, 'Simplified from the research. The bottom row is what the prototype tested, not a launched system.')],
    strip='LITERATURE REVIEW ✳ SIX MUNICIPALITIES ✳ FOCUS GROUP ✳ JOURNEY MAP ✳ INTERVIEWS ✳ WIREFRAMES ✳ PROTOTYPE ✳ ',
    quote='Map the whole journey, including the parts that happen in someone’s <em>inbox.</em>', qcap='The rule I worked by',
    hard_h='What staff told us, <em>in plain words.</em>', hard='The findings that shaped the prototype:',
    hcards=[('Up to a week of screening', 'Checking applications by hand could take up to a week each cycle. Missing signatures were the most common gap.'),
            ('No single view', 'Work lived across Excel, SharePoint, email, Google Drive and Dropbox, so departments couldn’t see each other’s grants. Duplicates were found by accident.'),
            ('After the award', 'Reporting and follow-up after the money goes out took more work than anyone planned for.'),
            ('Trust holds the jury', 'Keeping jury scoring confidential relied on people, not the system. A portal has to protect it by design.')],
    take_h='Fix the process first. <em>The portal follows.</em>',
    take=['The prototype’s biggest ideas came straight off the journey map: automatic completeness checks so nobody screens for missing signatures by hand, and adaptive forms that only ask what each grant needs.'],
    tbtn=('Read the note on grant forms', 'note-grant-forms.html', False),
    tags=['College project', 'UX research'],
)
C['alchemist'] = dict(
    name='Alchemist · Au-ntourage', kind='Agency role · Mumbai', client='Alchemist Marketing and Talent Solutions · Mumbai', thumb='media/thumbs/alchemist.webp',
    h1='Tours, festivals and brands, <em>pitched one deck at a time.</em>',
    meta=[('Agency', 'Alchemist Marketing and Talent Solutions, and its entertainment arm, Au-ntourage'), ('Role', 'Project Associate'), ('When', '2023 to 2024, Mumbai'), ('Work', 'Sponsorship proposals, brand pitches, research and creator outreach')],
    shot=('img', 'media/thumbs/alchemist.webp', 'Three proposal covers from Alchemist: Anoushka Shankar, Delhi Theatre Festival and Coolberg', 1600, 1000), url='case file · agency work',
    cap='Three of the seven decks on this page', links=[],
    glance=[('The goal', 'Win sponsors and brand work for the agency. Show each company why this tour, festival or idea is the right place for its name.'),
            ('What I did', 'I was a Project Associate. I researched and built the proposals and pitches, and I was the contact person named on them.'),
            ('What I made', 'Seven decks: a five-city tour, a theatre festival, a concert series, a podcast, two brand pitches and a music research deck.'),
            ('How it ended', 'All seven were finished and ready to present. Which sponsors signed, and for how much, is the agency’s to share.')],
    nums=[(7, '', '', 'decks on this page, from tours to brand pitches', True), (5, '', '', 'cities in the Anoushka Shankar India Tour 2024 proposal', False),
          (8, '', '', 'shows across six plays in the Delhi Theatre Festival deck', False), (6, '', '', 'episodes planned for the podcast concept', False)],
    nnote='Fees, budgets and contacts in these decks stay private. The agency’s earlier case studies aren’t claimed as mine.',
    prob_h='Big stages need sponsors. Sponsors need <em>a reason to say yes.</em>',
    prob=['Alchemist is a Mumbai marketing and talent agency, and Au-ntourage is its entertainment and celebrity arm. As a Project Associate I worked on the proposals that took concerts, festivals and new formats to sponsors and brands.',
          'A sponsorship deck has a hard job. It has to make a brand see its own audience in the crowd, and show exactly what it gets for being there.'],
    built_h='Seven decks. <em>Here is each one.</em>',
    built='For every project below: what it was, what it had to do, what I did and where it ended up.',
    cards=[('Research', 'The artist, the audience, the market and the competitors, before a single slide.'),
           ('Structure', 'The story in the order a sponsor asks: who, why now, who is in the room, what do I get.'),
           ('The deck', 'Slides that read in seconds, with the detail one page behind.'),
           ('Follow-through', 'I was the contact person on the proposals, so questions came back to me.')],
    figs=[sec('anoushka', 'Anoushka Shankar, India Tour 2024', 'A five-city tour with her quintet: Bangalore, Hyderabad, Mumbai, Pune and Delhi, from January 22 to 28, 2024.',
              'Find sponsors for the tour, city by city or for the whole route.',
              'Built the proposal around the artist’s profile, her past India tours and her press, with three sponsor levels. Then made a second version tailored to one prospective sponsor.',
              'Two finished proposals: one for the open market and one written for a single brand.'),
          ('wide', f'{AL}/anoushka-map.webp', 'Map slide: a five city tour across Mumbai, Pune, Bangalore, Hyderabad and Delhi with dates', 1600, 774, 'The route slide: five cities in seven days'),
          ('img', f'{AL}/anoushka-cover.webp', 'Anoushka Shankar India Tour 2024 proposal cover', 1600, 900, 'The cover'),
          ('img', f'{AL}/anoushka-stage.webp', 'Proposal slide with the quintet on stage', 1600, 900, 'The quintet on stage'),
          sec('dtf', 'Delhi Theatre Festival · Season 4', 'Three days of theatre in New Delhi and Gurugram, planned for the first week of August 2023 at Siri Fort Auditorium and Orana Conventions.',
              'Bring sponsors to the festival’s biggest season yet: six plays, eight shows and a target audience of 15,000.',
              'Put together the sponsorship proposal: how the festival grew over three seasons, the suggested plays, the show flow, the talks, workshops and art, and where a sponsor’s name appears.',
              'A finished proposal with a day-by-day show flow and a branding template sponsors could picture themselves in.'),
          ('img', f'{AL}/dtf-cover.webp', 'Delhi Theatre Festival Season 4 sponsorship proposal cover', 1600, 900, 'The cover'),
          ('img', f'{AL}/dtf-elements.webp', 'Slide of festival elements: theatre, curator, panel discussion, art exhibition and workshops', 1600, 900, 'More than plays: the festival elements'),
          sec('soul-strings', 'Soul Strings', 'A concept tour with Ustad Amjad Ali Khan and his sons, Amaan and Ayaan Ali Bangash: Delhi, Mumbai, Pune, Bangalore and Kolkata.',
              'Turn one family of sarod players into a five-city tour a sponsor could back.',
              'Introduced each artist, gathered their awards and press, mapped the cities and set out what a sponsor would receive at each show.',
              'A finished concept proposal, ready to share with sponsors.'),
          ('img', f'{AL}/soul-amjad.webp', 'Soul Strings slide introducing Ustad Amjad Ali Khan', 1600, 900, 'Ustad Amjad Ali Khan'),
          ('img', f'{AL}/soul-amaan.webp', 'Soul Strings slide introducing Amaan Ali Bangash', 1600, 900, 'Amaan Ali Bangash'),
          sec('legacy', 'Lighting up the Legacy', 'A podcast concept hosted by Amaan and Ayaan Ali Bangash: six weekend episodes on YouTube about childhood, upbringing and music.',
              'Find brands to sponsor the first season.',
              'Shaped the pitch: the purpose of the show, the season format, what sponsors get on set and in the episodes, and how each episode travels across YouTube, Spotify, Instagram and the press.',
              'A finished season-one concept deck with a sponsor package.'),
          ('img', f'{AL}/legacy-cover.webp', 'Lighting up the Legacy podcast concept cover', 1600, 900, 'The cover'),
          ('img', f'{AL}/legacy-media.webp', 'Slide showing how episodes spread across Spotify, YouTube and Instagram', 1600, 900, 'How each episode travels'),
          sec('coolberg', 'Coolberg', 'A digital pitch for a non-alcoholic beer brand in India.',
              'Grow online sales and make it the go-to drink for young adults, designated drivers and people who don’t drink.',
              'Worked on the audience (21 to 40, big cities), the challenge (social stigma and few occasions) and the insight (less pressure to drink, and months like Dry January). Then the plan across social, creators and offline, with sample posts and videos.',
              'A finished pitch with topical posts and short videos the brand could judge at a glance.'),
          ('img', f'{AL}/coolberg-cover.webp', 'Coolberg pitch deck cover', 1600, 900, 'The cover'),
          ('img', f'{AL}/coolberg-comms.webp', 'Communication design slide: audience, challenge, insight, strategy, ideation, execution, measurement', 1600, 900, 'How the communication was built'),
          ('shelf', 'Sample posts and short videos from the pitch', [[T('img', f'{AL}/coolberg-1.webp', 'Coolberg beach post', 900, 900), T('vid', f'{AL}/coolberg-xmas.mp4', 'Coolberg holiday video post', 720, 720, f'{AL}/coolberg-xmas.webp'),
                                                             T('img', f'{AL}/coolberg-2.webp', 'Coolberg “Love is love” post', 900, 900), T('vid', f'{AL}/coolberg-zero.mp4', 'Coolberg refreshment video post', 720, 720, f'{AL}/coolberg-zero.webp')]], ''),
          sec('karcher', 'Kärcher', 'A pitch to introduce Kärcher to Indian homes as an everyday cleaning brand, not only a professional one.',
              'Raise awareness, show how easy the products are to use, and send people to stores and dealers.',
              'Worked on the audience (25 to 50, dual-income homes in big cities), a review of four competitors and an audit of the brand’s own channels, which showed irregular posting and content aimed at other markets.',
              'A finished pitch built on creator videos that show the products at work.'),
          ('img', f'{AL}/karcher-goals.webp', 'Kärcher pitch slide with communication goals and campaign message', 1600, 900, 'The brief on one slide'),
          ('img', f'{AL}/karcher-audience.webp', 'Kärcher pitch slide describing the target audience', 1600, 900, 'Who the pitch was talking to'),
          sec('folk', 'Folk music research', 'A short research deck on India’s leading folk artists.',
              'Help the team choose artists for future shows.',
              'Profiled each act on one page: where they come from, what they are known for, their film work and their awards.',
              'A quick reference the team could open in a planning meeting.'),
          ('img', f'{AL}/folk-mame.webp', 'Research slide on folk singer Mame Khan', 1600, 900, 'Mame Khan'),
          ('img', f'{AL}/folk-papon.webp', 'Research slide on singer Papon', 1600, 900, 'Papon')],
    strip='ANOUSHKA SHANKAR ✳ DELHI THEATRE FESTIVAL ✳ SOUL STRINGS ✳ LIGHTING UP THE LEGACY ✳ COOLBERG ✳ KÄRCHER ✳ ',
    quote='Show a sponsor its own audience, and the deck <em>writes itself.</em>', qcap='The rule I worked by',
    hard_h='Making big ideas <em>add up.</em>', hard='Agency work moves fast. These habits kept the decks honest:',
    hcards=[('Audience first', 'Every proposal shows who will be in the room, because that is what a sponsor is really buying.'),
            ('One deck, one reader', 'A version written for one sponsor beats a single deck sent to everyone.'),
            ('Creators aren’t billboards', 'Creator content works when it sounds like the creator, so briefs set goals, not scripts.'),
            ('Say what is still open', 'Dates and names that weren’t final were marked as indicative, so nobody was sold a promise.')],
    take_h='A good pitch answers one question: <em>what’s in it for them?</em>',
    take=['A concert tour and a soft drink sell the same way. The pitch works when the other side can see exactly what they get. I still work that way.'],
    tbtn=('See the social and content skill', 'skill-social-content.html', False),
    tags=['Agency', 'Sponsorship', 'Pitches'],
)
C['sandy-pines'] = dict(
    name='Sandy Pines Wildlife', kind='Social campaign · College project', client='Sandy Pines Wildlife Centre · St. Lawrence College project', thumb='media/thumbs/sandy-pines.webp',
    h1='<em>Spring Into Action:</em> a baby-season fundraiser, planned post by post.',
    meta=[('Client', 'Sandy Pines Wildlife Centre, a wildlife charity near Napanee'), ('Role', 'Social media plan and campaign posts'), ('Team', 'Three students'), ('When', 'Spring 2025')],
    shot=('img', 'media/thumbs/sandy-pines.webp', 'Sandy Pines Wildlife Centre logo with the campaign’s fundraiser and Mother’s Day posts', 1600, 1000), url='case file · spring campaign',
    cap='Campaign posts from the plan', links=[],
    glance=[('The goal', 'Raise $10,000 by May 31 and find 10 new volunteers by July 31, right when spring brings in the most injured and orphaned animals.'),
            ('What I did', 'I worked on the social media plan and designed the campaign posts, on a team of three.'),
            ('What I made', 'A check of the centre’s channels, a plan for Facebook, Instagram and TikTok, a dated calendar for May and nine finished posts.'),
            ('How it ended', 'A campaign that was ready to run. It was a college project, so the numbers here are targets, not results.')],
    nums=[(10, '$', 'K', 'raised by May 31, the fundraising target', True), (10, '', '', 'new volunteers by July 31, target', False),
          (25, '', '%', 'engagement lift, target', False), (9, '', '', 'post designs across three platforms', False)],
    nnote='Targets from the plan, dated March 31, 2025. A college project, so no results are claimed.',
    prob_h='Spring is baby season. The centre needs <em>money and hands</em> at once.',
    prob=['Sandy Pines rehabilitates injured and orphaned wildlife near Napanee. Every spring the number of animals coming in jumps, so a spring campaign has to raise money and find volunteers at the same time.',
          'Our plan set clear targets: $10,000 raised by May 31, 10 new volunteers by July 31, a 25% lift in engagement, and follower growth of 15% on Facebook and 20% on Instagram.'],
    built_h='One name, three platforms, <em>one ask</em> per post.',
    built='Every post carried the Spring Into Action name and look, but each platform got its own job: Facebook for reach and loyal donors, Instagram for the fundraiser, and TikTok for new eyes and volunteers.',
    cards=[('Five content pillars', 'Rescue stories, education, the Mother’s Day fundraiser, urgency and behind the scenes, so the feed never runs dry.'),
           ('A job for each platform', 'Facebook anchors the campaign, Instagram drives donations, and TikTok brings in younger supporters and volunteers.'),
           ('A dated calendar', 'From the May 1 launch carousel to the Mother’s Day post and the May 12 final call, every post has a day.'),
           ('Posts that ask for one thing', 'Give, volunteer or share. Each design carries one clear ask.'),
           ('Numbers to check against', 'Followers, engagement, dollars and volunteers, each with a starting point and a target.'),
           ('Fixing what the audit found', 'Uneven posting on Instagram and TikTok, dated Facebook visuals and weak calls to action. Each one has an answer in the plan.')],
    figs=[sec('posts', 'The nine posts', 'A month of posts in three waves: the fundraiser launch, Mother’s Day and the final call.',
              'Give people one clear reason to act each time they see the centre in their feed.',
              'Designed the set in the Spring Into Action look: orange fundraiser posts, softer Mother’s Day posts and playful reminders for the last days.',
              'Nine posts, each with one ask, one animal and the centre’s own web address.'),
          ('shelf', 'Top row: the fundraiser launch, May 1 to 7. Bottom row: Mother’s Day, then the final call.',
           [[T('img', f'{SP}/post-{n}.webp', a, 800, 800) for n, a in ((1, 'Spring fundraiser post with an eagle'), (2, 'Fundraiser post with a bear cub'), (3, 'Post with a duckling'), (4, 'Post with a fawn'))],
            [T('img', f'{SP}/post-6.webp', 'Happy Mother’s Day post with a deer', 800, 800)] + [T('img', f'{SP}/post-{n}.webp', a, 800, 1000) for n, a in ((5, 'Mother’s Day fundraiser post'), (7, 'Donation reminder with an owl'), (8, 'Deadline post with a possum'), (9, 'Donation post with a fox kit'))]], ''),
          sec('plan', 'The plan behind them', 'A 2025 social media plan for the centre, written with two classmates.',
              'Give a small team something it can keep up: who to reach, where, and when.',
              'Matched each audience to a platform. Local women over 40 on Facebook, donors on Instagram and younger volunteers on TikTok. Then put every post on a date.',
              'Four phases: launch on May 1, Mother’s Day from May 8, education and volunteers from May 13, and the final drive from May 25 to 31.'),
          ('img', f'{SP}/deck-platforms.webp', 'Platform strategy slide with a role for Facebook, Instagram and TikTok', 1600, 900, 'A job for each platform'),
          ('img', f'{SP}/deck-calendar.webp', 'Sample content calendar slide for May', 1600, 900, 'The May calendar'),
          ('img', f'{SP}/deck-kpis.webp', 'Measurement and KPI table with start points and targets', 1600, 900, 'Measurement: start points and targets'),
          ('img', f'{SP}/deck-cover.webp', 'Cover of the Sandy Pines social media plan', 1600, 900, 'The plan, March 31, 2025'),
          ('dg', dg_sandy, 'Targets, not results. Written down before the campaign, so they can be checked after it.')],
    strip='SPRING INTO ACTION ✳ FACEBOOK ✳ INSTAGRAM ✳ TIKTOK ✳ GIVE ✳ VOLUNTEER ✳ SHARE ✳ ',
    quote='Every post should ask for <em>one</em> thing.', qcap='The rule I worked by',
    hard_h='Asking for help without <em>guilt-tripping.</em>', hard='Nonprofit content walks a fine line. These were the hard calls:',
    hcards=[('Three platforms, three habits', 'What works as a Facebook post rarely works as a TikTok. Same campaign, different shapes.'),
            ('Hope over guilt', 'Show what help makes possible, not just what goes wrong without it.'),
            ('Honest targets', 'A target is labelled as a target, so nobody mistakes a goal for a result.'),
            ('A schedule that lasts', 'Small teams can’t post all day. The plan had to be something the centre could keep up.')],
    take_h='Set targets you can check, and <em>call them targets.</em>',
    take=['Good nonprofit marketing is specific: one name, one ask per post, and numbers written down before launch, so the team knows what success looks like.'],
    tbtn=('Read the note on nonprofit content', 'note-nonprofit-month.html', False),
    tags=['College project', 'Campaign', 'Nonprofit'],
)
C['kasador'] = dict(
    name='Kasador', kind='Marketing plan · College project', client='Kasador · St. Lawrence College project, as Nova Solutions', thumb='media/thumbs/kasador.webp',
    h1='An indie band blew up on TikTok. <em>Now what?</em>',
    meta=[('Client', 'Kasador, an indie rock band from Kingston'), ('Team', 'Nova Solutions, a three-person student agency'), ('Role', 'Copywriter'), ('When', '2025')],
    shot=('img', 'media/thumbs/kasador.webp', 'Kasador and Nova Solutions logos beside two slides from the Nova Solutions pitch deck', 1600, 1000), url='case file · marketing plan',
    cap='From the Nova Solutions pitch deck', links=[],
    glance=[('The goal', 'Turn the band’s 22,000 TikTok followers into people who stream the songs, open the emails and come to the shows.'),
            ('What I did', 'I was the copywriter on a team of three. I wrote the words in the marketing plan and the pitch deck.'),
            ('What I made', 'A marketing plan with a fan profile, goals with deadlines, emails sorted by city and a coffee partnership, plus the deck to pitch it.'),
            ('How it ended', 'A finished plan and pitch. It was a college project, so the goals are goals, not results.')],
    nums=[(22000, '', '+', 'TikTok followers the band had before the plan, up from about 500', False), (15, '+', '%', 'Spotify monthly listeners, goal for 60 days', False),
          (25, '+', '%', 'Instagram engagement, goal for 6 weeks', False), (20, '+', '%', 'May tour attendance, goal by the end of April', True)],
    nnote='The follower count is where the band started. The rest are goals from the plan, and as a college project, no results are claimed.',
    prob_h='Big on TikTok. Quiet <em>everywhere else.</em>',
    prob=['Kasador, an up-and-coming indie rock band from Kingston, had grown on TikTok from about 500 followers to more than 22,000. The attention was real, but it wasn’t reaching the places that pay a band: streams, tickets and merch.',
          'Two problems stood out in the research: fans didn’t follow the band from one platform to the next, and people kept missing the tour updates.'],
    built_h='A plan to turn <em>viewers into fans.</em>',
    built='Three of us wrote the plan as Nova Solutions. I was the team’s copywriter, and the plan pulls together our audience research, goals and tactics, including the band’s partnership with North Roast Coffee.',
    cards=[('Audience research', 'A customer research bible and a persona, “Indie Emma”, 28, from Toronto: where she finds new music and what gets her to a show.'),
           ('SMART goals', 'Goals with numbers and deadlines, from Spotify listeners to May tour attendance and organic web traffic.'),
           ('A second look', 'Bring back people who already watched on TikTok, with exclusive concert footage and music previews.'),
           ('Segmented email', 'Mailchimp lists split by city, so tour dates reach the fans who can actually come.'),
           ('The North Roast partnership', 'Co-branded coffee bundles with North Roast Coffee, a Kingston roaster, with an agreement covering profit sharing and exclusivity.'),
           ('SEO fixes', 'Page descriptions, page speed, image alt text and a blog, so search sends fans to the band’s own site.')],
    figs=[sec('nova', 'Nova Solutions, the agency we made', 'A student agency with its own name, logo, mission and process, set up to pitch the band like a real client.',
              'Show the band a team it could trust with its next step.',
              'Wrote the agency’s copy: who we are, the mission, the research page and the four-step process.',
              'A finished pitch deck under one line: “Your Vision, Innovated”.'),
          ('wide', f'{KA}/nova-intro.webp', 'Nova Solutions pitch deck slide: who we are, our mission and vision', 1600, 900, 'Nova Solutions: “Your Vision, Innovated”'),
          ('img', f'{KA}/nova-research.webp', 'Research slide on blog content, SEO and competitors', 1600, 900, 'Research: blog, search and competitors'),
          ('img', f'{KA}/nova-process.webp', 'Process slide: understanding the brand, tailored design, collaboration, delivery', 1600, 900, 'The process we pitched'),
          sec('plan', 'The plan for Kasador', 'A marketing plan for a band with a big TikTok following and quiet channels everywhere else.',
              '15% more Spotify listeners in 60 days, 25% more Instagram engagement in six weeks and 20% more people at the May shows.',
              'Helped shape the fan path and wrote it up: TikTok to a second look, to email by city, to a ticket.',
              'One plan the band could follow, with a number and a deadline on every goal.'),
          ('dg', dg_kasador, 'The plan, simplified. Goals and tactics, not results.')],
    strip='KASADOR ✳ NOVA SOLUTIONS ✳ TIKTOK ✳ SECOND LOOK ✳ MAILCHIMP ✳ NORTH ROAST ✳ SEO ✳ ',
    quote='Followers are borrowed. An email list and a plan are <em>yours.</em>', qcap='The idea behind the plan',
    hard_h='Turning attention into <em>something that lasts.</em>', hard='Viral reach is easy to love and hard to keep. These were the hard calls:',
    hcards=[('Fans across platforms', 'A TikTok follower isn’t a Spotify listener yet. Every tactic had to move people one step along.'),
            ('Warm before cold', 'The plan talks first to people who already know the band, then to strangers.'),
            ('A local partner', 'North Roast gave the band a Kingston product to sell, with the terms agreed up front.'),
            ('Goals you can check', 'Every goal has a number and a deadline, so the band can tell what worked.')],
    take_h='Viral is a starting point, <em>not a plan.</em>',
    take=['The band already had the hardest part: attention. The plan’s job was to give that attention somewhere to go, from TikTok to email to a ticket.'],
    tbtn=('See the social and content skill', 'skill-social-content.html', False),
    tags=['College project', 'Strategy', 'Social'],
)
C['kingston-transit'] = dict(
    name='Kingston Transit', kind='Information architecture · College project', client='Kingston Transit · St. Lawrence College project', thumb='media/thumbs/kingston-transit.webp',
    h1='A transit website, re-sorted around <em>what riders do.</em>',
    meta=[('Client', 'Kingston Transit, through my St. Lawrence College UX program'), ('Role', 'Information architecture and user flows'), ('When', '2025 to 2026 UX program'), ('Work', 'IA review, task analysis, user flows, site map')],
    shot=('img', 'media/thumbs/kingston-transit.webp', 'Kingston Transit logo beside a site map grouped by rider task', 1600, 1000), url='case file · site map',
    cap='Cover graphic, not project material', links=[],
    glance=[('The goal', 'Help riders find what they came for faster: the next bus, how to pay and what has changed today.'),
            ('What I did', 'I reviewed how the website was organised, listed what riders come to do and redrew the paths to get there.'),
            ('What I made', 'A review of the site’s structure, a task analysis, new user flows and a new site map.'),
            ('How it ended', 'One simpler site map, grouped by what riders do. It was a college project, so it is not live.')],
    nums=[(4, '', '', 'deliverables: an IA review, a task analysis, new user flows and a site map', True), (1, '', '', 'site map, restructured from the top level down', False)],
    nnote='College project. No live results are claimed.',
    prob_h='A transit site has one job: <em>get people moving.</em>',
    prob=['Riders open a transit website for quick answers: when the next bus comes, how to pay, whether a route is changing. The project asked how well Kingston Transit’s site was organised for those jobs.',
          'I reviewed its information architecture, analysed the tasks riders come to do, and redesigned the flows and the site map around them.'],
    built_h='Four pieces of work, <em>one site map.</em>',
    built='Each step fed the next: the review showed where things lived, the task analysis showed what riders needed, and the flows and site map joined the two.',
    cards=[('IA review', 'How the site’s pages and menus were organised and labelled.'),
           ('Task analysis', 'The jobs riders come to do, broken into the steps each one takes.'),
           ('User-flow redesign', 'Shorter, clearer paths through the most common tasks.'),
           ('Restructured site map', 'A new site map built around those rider tasks.')],
    figs=[('dg', dg_transit, 'Schematic of the change in shape, not the real page list.')],
    strip='IA REVIEW ✳ TASK ANALYSIS ✳ USER FLOWS ✳ SITE MAP ✳ ',
    quote='Organise the site around what riders are trying to <em>do.</em>', qcap='The rule I worked by',
    hard_h='Designing for someone about to <em>miss a bus.</em>', hard='Transit information gets used in a hurry, often on a phone. That shaped every decision:',
    hcards=[('Speed over completeness', 'The answer a rider needs right now goes first. The full detail sits one tap away.'),
            ('Words riders use', 'Labels should match how riders talk, not how the organisation is structured.'),
            ('Changes up front', 'Detours and alerts matter most on the day, so they can’t be buried.'),
            ('Flows before visuals', 'The structure was worked out in flows and site maps before any visual design.')],
    take_h='Good navigation is a <em>list of jobs,</em> in the right order.',
    take=['Start from what people come to do, then build the menus. It works for transit, and for any site with more pages than patience.'],
    tbtn=('See the UX and web skill', 'skill-ux-web.html', False),
    tags=['College project', 'UX', 'IA'],
)
C['nightwood-theatre'] = dict(
    name='Nightwood Theatre', kind='Information architecture · College project', client='Nightwood Theatre · St. Lawrence College project', thumb='media/thumbs/nightwood.webp',
    h1='A theatre’s website, sorted by <em>the people who use it.</em>',
    meta=[('Subject', 'Nightwood Theatre, a women-led theatre company in Toronto'), ('Role', 'Card sorting, site map and wireframes'), ('Team', 'Three students for the research, then my own menu and prototype'), ('When', 'September to November 2025')],
    shot=('img', f'{NW}/wire-show.webp', 'Wireframe of a show page with a menu, a path back to the season and a list of current shows', 1440, 902), url='college project · wireframe',
    cap='My wireframe of a show page. A college project, not the theatre’s real site', links=[],
    glance=[('The goal', 'Help people find a show, buy a ticket or support the theatre without hunting through the menu.'),
            ('What I did', 'I ran card sorts with real people on a team of three. Then, on my own, I redrew the site map and built the menu as a wireframe in Figma.'),
            ('What I made', 'Two card sorts with 33 cards each, a shared report on how people group things, a three-level site map and a clickable wireframe.'),
            ('How it ended', 'A menu with five clear choices, with every show under one of them. It was a college project, so it is not live.')],
    nums=[(33, '', '', 'cards, one for each thing on the site', True), (2, '', '', 'card sorts I ran myself', False), (7, '', '', 'groups the team agreed on, from Shows to Support', False), (5, '', '', 'choices in the final menu', False)],
    nnote='A college project. The theatre did not commission it and no live results are claimed.',
    prob_h='A theatre serves many people. <em>One menu has to fit them all.</em>',
    prob=['Someone wants a ticket for Friday. An actor is looking for a residency. A teacher needs a school program, and a company wants to sponsor a show. They all arrive at the same menu.',
          'So we didn’t guess how to sort it. We wrote every item on a card and asked people outside our class to group them in a way that made sense to them.'],
    built_h='Cards on a table first, <em>screens second.</em>',
    built='Each of us ran our own sessions and stayed quiet while people sorted. Then we compared the piles, and the patterns became the menu.',
    cards=[('Listen', 'People grouped 33 cards their own way. No hints, and no wrong answers.'),
           ('Compare', 'We looked for the piles that kept coming back, like Donate and Support Our Theatre.'),
           ('Redraw', 'I turned the groups into a site map with three levels and five choices at the top.'),
           ('Try it', 'I built the menu in Figma, with dropdowns and a trail that shows where you are.')],
    figs=[sec('sorting', 'The card sort', 'Real index cards on a real table. White cards are the pages, pink titles are the groups people made.',
              'Learn how visitors would sort the site, not how the theatre would.',
              'Ran two sessions, took notes on where people paused, and compared my results with the team’s.',
              'Seven groups that made sense to most people, and a short list of labels that confused them.'),
          ('shelf', 'My two sessions. Two people, two different ways to sort the same site', [[T('img', f'{NW}/cards-1.webp', 'Handwritten index cards sorted into seven columns on a table', 1199, 747), T('img', f'{NW}/cards-2.webp', 'The same cards sorted another way by a second person', 1199, 747)]], ''),
          sec('new-menu', 'The new menu', 'The site map and a simple wireframe, in grey on purpose, so the talk stays on the structure.',
              'Get anyone to the right show without guessing.',
              'Cut the top level to five choices, put the shows by season under one of them, and added a trail so people can step back.',
              'A clickable wireframe of the menu, the dropdown and a show page.'),
          ('dg', dg_nightwood, 'The site map: five choices, then the season, then the show.'),
          ('win', f'{NW}/wire-menu.webp', 'Wireframe of the home page with the Shows menu open', 1440, 890, 'wireframe · shows menu', 'The Shows menu, open'),
          ('win', f'{NW}/wire-show.webp', 'Wireframe of a show page', 1440, 902, 'wireframe · show page', 'A show page, with the trail at the top')],
    strip='CARD SORTING ✳ SITE MAP ✳ DROPDOWNS ✳ WIREFRAMES ✳ FIGMA ✳ ',
    quote='If people keep putting two cards together, <em>so should the menu.</em>', qcap='The rule I worked by',
    hard_h='Where people <em>got stuck.</em>', hard='The labels that made people pause were the most useful part:',
    hcards=[('Support or donate?', '“Support Our Theatre” and “Corporate Donations” sounded like the same thing, so they belong under one label.'),
            ('Two kinds of accessibility', 'Some people read it as help with tickets and seats. Others read it as a legal page.'),
            ('Our Team, Our Staff', 'Two names for almost the same page. One clear name is better.'),
            ('Hard to place', 'Contact Us and Privacy Policy never settled in one pile, so they need a fixed spot people already expect.')],
    take_h='Ask people to sort it, <em>then draw it.</em>',
    take=['A menu is a promise about where things are. An hour with a stack of cards tells you more about that promise than a week of moving boxes around on a screen.'],
    tbtn=('See the UX and web skill', 'skill-ux-web.html', False),
    tags=['College project', 'UX', 'IA'],
)
C['design'] = dict(
    name='Design work', kind='Brand, event and print design', client='Selected design work · 2022 to 2026', thumb='media/thumbs/design.webp',
    h1='Logos, posters and whole event looks, <em>made to be noticed.</em>',
    meta=[('What it is', 'My design work in one place'), ('For', 'A church community, a summer camp, a moving company, college briefs, friends and my own brand'), ('When', '2022 to 2026'), ('Work', 'Logos, brand guides, posters, banners, invitations, live-stream screens')],
    shot=('img', 'media/thumbs/design.webp', 'Three posters side by side: IMPACT 2K26 worship, Fender and IMPACT 2K26 Uncompromised', 1600, 1000), url='case file · design',
    cap='Three posters from the sets below', links=[],
    glance=[('The goal', 'Make every piece easy to spot and quick to read, on a phone, a projector or a wall.'),
            ('What I did', 'I designed each piece, from the first layout to the finished file.'),
            ('What I made', 'Event looks, live-stream screens, logos, brand guides, posters, invitations, a pitch night campaign and a T-shirt.'),
            ('How it ended', 'Finished work that was posted, projected, printed or handed in. Each set below says what it was for.')],
    nums=[(11, '', '', 'designs for one summer camp', True), (4, '', '', 'Sunday Service screens, each with its own look', False), (4, '', '', 'logos', False), (6, '', '', 'pages in my own brand guide', False)],
    nnote='The Fender set is practice work, not a job for Fender. The pitch night, the Brew Tour and health posters, Aeternum and the T-shirt are college projects.',
    prob_h='People give a design <em>about a second.</em>',
    prob=['Most of this work gets seen in a feed, on a projector or taped to a door. People decide in a second whether to read on.',
          'So every piece starts with the same questions. What must they see first, what should they do next, and will they know who it is from?'],
    built_h='Many sets, <em>one habit.</em>',
    built='Big type, one focus and a layout that holds together when the size changes.',
    cards=[('One thing first', 'A name, a date or a face leads. Everything else waits its turn.'),
           ('Type that carries', 'Lettering does most of the work, so it is chosen before the background.'),
           ('A system, not a one-off', 'Sets share type, colour and spacing, so the next piece is quicker and still looks related.'),
           ('Checked small', 'If it reads at thumbnail size, it reads anywhere.')],
    figs=[sec('impact', 'IMPACT 2K26 · Summer camp', 'Canada Spiritual Group’s annual camp, July 24 to 26, 2026, at Maple Grove Christian Retreat Centre in Thamesford, Ontario.',
              'Tell people who is speaking and what is on before they arrive, then show them what happened after.',
              'Designed the full set as one system: four speaker banners, four session posters, two recaps and a thank-you post.',
              'Eleven designs with one look, from the first banner to the last thank-you.'),
          ('shelf', 'Speaker banners', [[T('img', f'{IM}/speaker-1.webp', 'IMPACT 2K26 speaker banner', 1600, 900), T('img', f'{IM}/speaker-2.webp', 'IMPACT 2K26 speaker banner', 1600, 900)],
                                         [T('img', f'{IM}/speaker-3.webp', 'IMPACT 2K26 speaker banner', 1600, 900), T('img', f'{IM}/speaker-4.webp', 'IMPACT 2K26 speaker banner', 1600, 900)]], ''),
          ('shelf', 'Session posters, a recap and the thank-you post',
           [[T('img', f'{IM}/{n}.webp', a, 900, 1125) for n, a in (('worship', 'Worship session poster'), ('uncompromised', 'Uncompromised Generation session poster'), ('strings-coffee', 'Strings and Coffee 8 AM poster'))],
            [T('img', f'{IM}/{n}.webp', a, 900, 1125) for n, a in (('impact-poster', 'IMPACT 2K26 camp poster'), ('recap-1', 'Session recap post with a quote'), ('thank-you', 'Thank-you post with the Junior Impact 2026 group photo'))]], ''),
          sec('sunday', 'Sunday Service · Live-stream screens', 'Screens for Kingston Prayer Fellowship’s Sunday services and live streams.',
              'Invite people to the service and tell them the day, the time, the place and who is speaking.',
              'Designed a new look for each date while the logo, the live badge and the address stay where people expect them.',
              'Four screens, for November 16, 2025 and January 4, January 11 and April 12, 2026.'),
          ('shelf', 'Four services, four looks, the same information in the same place', [[T('img', f'{D}/sunday-1.webp', 'Sunday Service screen in navy and pink, November 16, 2025', 1280, 720), T('img', f'{D}/sunday-2.webp', 'Sunday Service screen in green and yellow, January 4, 2026', 1280, 720)],
                         [T('img', f'{D}/sunday-3.webp', 'Sunday Service screen in orange, January 11, 2026', 1280, 720), T('img', f'{D}/sunday-4.webp', 'Sunday Service screen in dark red, April 12, 2026', 1280, 720)]], ''),
          sec('church', 'Prayer meeting posters', 'Posters for two church events: 21 days of prayer in Kingston in December 2025, and a seven-day meeting near Mumbai in December 2022.',
              'Get a lot of detail onto one poster and keep it readable: speakers, dates, times and place.',
              'Set the title big, grouped the speakers and kept the practical details in one band.',
              'Two finished posters, three years apart. Phone numbers are removed here.'),
          ('shelf', '', [[T('img', f'{D}/church-1.webp', '21 Days Fasting Prayer Meeting poster', 1000, 1250), T('img', f'{D}/church-2.webp', '7 Days Fasting Prayer poster', 1000, 1157)]], ''),
          sec('posters', 'Two posters · Brew Tour and SLC Health', 'College briefs with real names on them: a brewery tour for Fine Balance Brewing in Kingston, and the student health service at St. Lawrence College.',
              'Stop someone walking past, then tell them where to go and when.',
              'For the Brew Tour I had to work in black and white, so one tilted glass and its splash carry the whole page. For the health service I led with a friendly face and a promise, “Your health is covered. We’ve got you.”, with the five services in a list you can read in seconds.',
              'Two finished posters: an 11 by 17 inch print for the brewery, shown here in a display case, and a portrait poster for campus.'),
          ('shelf', 'The Brew Tour poster in a display case, and the SLC Health Services poster', [[T('img', f'{D}/brew-display.webp', 'Brew Tour 2024 poster in a lit display case', 1600, 1067), T('img', f'{D}/health-poster.webp', 'SLC Health Services poster: Your health is covered. We’ve got you.', 1200, 1600)]], ''),
          sec('pitch-night', 'Innovate for Impact · Pitch night', 'A pitch night for the Innovation Hub at St. Lawrence College, planned by a team of four students in April 2025: six teams, three judges and a $500 prize.',
              'Get students and local founders to sign up and pitch their idea live.',
              'Designed the four pieces people would meet on the way: the registration page, the LinkedIn post, the email and the Instagram post. Each one says it the way that channel talks.',
              'Four designs that all lead to one button: register. It was a class project, so there are no sign-up numbers.'),
          ('shelf', 'The registration page, then the email, the LinkedIn post and the Instagram post', [[T('img', 'media/cases/pitch-night/landing.webp', 'Innovate for Impact registration page with a Register now button', 1280, 800), T('img', 'media/cases/pitch-night/email.webp', 'Email: You have the idea. We have the stage.', 1080, 1080)],
                         [T('img', 'media/cases/pitch-night/linkedin.webp', 'LinkedIn post for the pitch night with the date, time and place', 1080, 1080), T('img', 'media/cases/pitch-night/instagram.webp', 'Instagram post for the pitch night with a code to scan', 1080, 1080)]], ''),
          sec('fender', 'Fender · Designed to be Louder', 'A practice campaign built around the Fender name. It was not commissioned by Fender.',
              'Give one idea, “Designed to be Louder”, a look that works on a poster, a billboard and a web banner.',
              'Set heavy slanted type against rough concrete, let the guitars bring the colour, and resized the idea for each format.',
              'A poster, a wide billboard and three web banners that clearly belong together.'),
          ('wide', f'{D}/fender-cover.webp', 'Fender billboard: Designed to be Louder, with a guitar headstock', 1800, 685, 'The billboard'),
          ('img', f'{D}/fender-set.webp', 'The full Fender set: poster, billboard and web banners', 1800, 914, 'The full set'),
          ('img', f'{D}/fender-poster-crop.webp', 'Fender poster with three guitars and the word Louder', 1600, 813, 'The poster, up close'),
          sec('logos', 'Logos', 'Marks for Bitlane, Nova Solutions, Aura Films and myself.',
              'Give each name a shape people remember.',
              'Bitlane’s last letter turns into a moving truck. Nova’s N folds like a ribbon in three colours. Aura’s wide, thin letters leave room for the photos. My J is one brush stroke.',
              'Four marks in use: on a moving company’s website and truck, on a pitch deck, on a photo studio’s channels and on my first portfolio.'),
          ('shelf', '', [[T('img', f'{D}/mark-bitlane.webp', 'Bitlane logo, where the last letter is a moving truck', 1200, 900), T('img', f'{D}/mark-nova.webp', 'Nova Solutions logo', 1200, 900)],
                         [T('img', f'{D}/mark-aura.webp', 'Aura Films logo', 1200, 900), T('img', f'{D}/mark-joel.webp', 'Joel Varghese logo with the J mark', 1200, 900)]], ''),
          sec('bitlane-identity', 'Bitlane · Brand identity', 'The full look of a moving and logistics company: logo, colours, type, truck, photos and voice.',
              'Make Bitlane easy to recognize on a truck, a phone and an app icon, and hard to mix up with other movers.',
              'Built one system around the truck letter. One loud red does the pointing, near-black does the reading, and every size of the logo has its own version.',
              'An eight-page identity. The logo, colours and type are the ones the Bitlane website I built uses.'),
          ('shelf', '', [[T('img', f'{D}/bitlane-1.webp', 'Bitlane brand identity cover: a white logo on red', 1800, 1012), T('img', f'{D}/bitlane-2.webp', 'The Bitlane logo, with the truck-shaped E marked', 1800, 1012)],
                         [T('img', f'{D}/bitlane-3.webp', 'Four versions of the Bitlane logo: on white, on black, on red and the truck alone', 1800, 1012), T('img', f'{D}/bitlane-4.webp', 'Bitlane colours: red #FE4436, black #163f60 and their support shades', 1800, 1012)],
                         [T('img', f'{D}/bitlane-5.webp', 'Bitlane type: Montserrat ExtraBold for titles, Open Sauce Sans for the rest', 1800, 1012), T('img', f'{D}/bitlane-6.webp', 'The Bitlane truck wrapped in packing-tape lettering, seen from both sides', 1800, 1012)],
                         [T('img', f'{D}/bitlane-7.webp', 'The Bitlane identity on a website, a phone and an app icon', 1800, 1012), T('img', f'{D}/bitlane-8.webp', 'Bitlane photo style and brand lines', 1800, 1012)]], ''),
          sec('aeternum', 'Aeternum · A brand from scratch', 'A made-up luxury watch reseller, built for a college brief: the name, the logo, the look and the voice.',
              'Make a brand nobody has heard of feel like it has been trusted for years.',
              'Wrote the mission and the brand voice, and designed a logo that works like a watch dial, with infinity signs in place of the numbers, because Aeternum is Latin for eternal. Then I set the type, five colours and the reason for each one.',
              'An 11-page brand guide and a one-page infographic on the watch market.'),
          ('shelf', 'The cover, the logo, the type and the colours', [[T('img', f'{D}/aeternum-1.webp', 'Aeternum brand guide cover: Crafting Moments of Timeless Luxury', 1600, 900), T('img', f'{D}/aeternum-2.webp', 'The Aeternum logo: a dial with infinity signs in place of numbers', 1600, 900)],
                         [T('img', f'{D}/aeternum-3.webp', 'Aeternum typography page: Gamgote and Montserrat', 1600, 900), T('img', f'{D}/aeternum-4.webp', 'Aeternum colours: midnight blue, ivory, charcoal, burgundy and gold', 1600, 900)]], ''),
          ('wide', f'{X}/watch-infographic.webp', 'Aeternum infographic on watch investments', 1600, 1280, 'The infographic'),
          sec('brand-kit', 'My first brand kit', 'The brand guide I made for myself before this website.',
              'Set rules I could follow without thinking: logo, colours, type and pattern.',
              'Drew the J mark, chose four colours, paired the type, made two patterns and laid it out as a guide.',
              'A six-page guide and a business card. This site has since moved to a new look.'),
          ('shelf', 'Cover, colours, pattern and type', [[T('img', f'{D}/kit-1.webp', 'Brand Style Guides cover', 1500, 843), T('img', f'{D}/kit-4.webp', 'Colour system page with four colours', 1500, 837)],
                         [T('img', f'{D}/kit-5.webp', 'Logo and pattern page', 1500, 843), T('img', f'{D}/kit-6.webp', 'Typography page', 1500, 843)]], ''),
          sec('invites', 'Save the date', 'A set of announcements for a couple’s wedding on March 21, 2026.',
              'Share the date with family and friends in a way that feels like the couple.',
              'Made four versions from their own photos, from a quiet close-up to a film strip.',
              'Four finished designs that clearly belong to one couple.'),
          ('shelf', '', [[T('img', f'{D}/invite-{n}.webp', a, 1000, 1401) for n, a in ((1, 'Mark your calendar design'), (2, 'Save the date design'), (3, 'Portrait announcement design'), (4, 'Film strip announcement design'))]], ''),
          sec('college', 'DMC · Program T-shirt', 'A T-shirt for the Digital Marketing Communications program at St. Lawrence College.',
              'Give the program a mark students would want to wear.',
              'Turned the program’s initials into a winning line of tic-tac-toe, with the words “Choose the master-stroke”.',
              'A one-colour version and a full-colour version.'),
          ('wide', f'{X}/dmc-thumb.webp', 'DMC program T-shirt with the tic-tac-toe mark', 1600, 1000, 'The program T-shirt')],
    strip='IMPACT 2K26 ✳ SUNDAY SERVICE ✳ PITCH NIGHT ✳ FENDER ✳ LOGOS ✳ BRAND KIT ✳ POSTERS ✳ INVITATIONS ✳ ',
    quote='Design is a system, <em>not a pile of posters.</em>', qcap='The rule I worked by',
    hard_h='Small space, <em>big job.</em>', hard='The same choices come up in every set:',
    hcards=[('Read it on a phone', 'Names, dates and titles have to be clear at thumbnail size.'),
            ('Faces first', 'People come for people, so speakers and couples lead the layout.'),
            ('One system, many formats', 'Wide banners and tall posters share the same type, colour and mark.'),
            ('Leave some room', 'Empty space is what makes the important line look important.')],
    take_h='Give it one look, and every piece <em>does double duty.</em>',
    take=['When each poster, banner and screen shares one system, every new post also reminds people of the last one.'],
    tbtn=('See the design and brand skill', 'skill-design-brand.html', False),
    tags=['Design', 'Brand', 'Events'],
)

# work archive files: every file has a thumbnail from _build/thumbs/make.py, coloured by category
TH = 'media/thumbs'


def fl(t, d, kind, key, href, *tags):
    return dict(t=t, d=d, kind=kind, img=(f'{TH}/{key}.webp', 1600, 1000), href=href, tags=[(x, 'live' if x == 'Live client' else '') for x in tags])


FILES = [
    fl('Aura Films · Social media and website', 'Managing a photo studio’s posts, reels and posters, and the website they lead to.', 'smallbiz', 'aura-films', 'case-aura-films.html', 'Live client', 'Social media'),
    fl('Bitlane Relocations · Website', 'A seven-page site for a Kingston moving company, with the quote form first and a live service map.', 'smallbiz', 'bitlane', 'case-bitlane.html', 'Client website', 'Web design'),
    fl('City of Kingston · Grants portal', 'A staff focus group, an 11-phase journey map and a 10-screen prototype for a scattered grants process.', 'civic', 'city-of-kingston', 'case-city-of-kingston.html', 'College project', 'UX research'),
    fl('Kingston Transit · Site map', 'A transit website re-sorted around what riders come to do.', 'civic', 'kingston-transit', 'case-kingston-transit.html', 'College project', 'UX'),
    fl('Nightwood Theatre · Menu redesign', 'A theatre’s website, sorted by the people who use it, then redrawn as a simpler menu.', 'arts', 'nightwood', 'case-nightwood-theatre.html', 'College project', 'UX'),
    fl('Kasador × Nova Solutions · Marketing plan', 'A plan to turn a Kingston band’s 22,000 TikTok followers into listeners and ticket buyers.', 'arts', 'kasador', 'case-kasador.html', 'College project', 'Strategy'),
    fl('Anoushka Shankar · India Tour 2024', 'A sponsorship proposal for a five-city tour, plus a version tailored to one sponsor.', 'arts', 'anoushka', 'case-alchemist.html#anoushka', 'Agency', 'Sponsorship'),
    fl('Delhi Theatre Festival · Season 4', 'A sponsorship proposal for three days, six plays and eight shows.', 'arts', 'dtf', 'case-alchemist.html#dtf', 'Agency', 'Sponsorship'),
    fl('Soul Strings · Concert tour', 'A concept proposal for a five-city tour with three sarod masters from one family.', 'arts', 'soul-strings', 'case-alchemist.html#soul-strings', 'Agency', 'Concept'),
    fl('Lighting up the Legacy · Podcast', 'A season-one concept and sponsor package for a six-episode YouTube podcast.', 'arts', 'legacy', 'case-alchemist.html#legacy', 'Agency', 'Concept'),
    fl('Folk music · Research deck', 'One-page profiles of leading Indian folk artists, made to help plan future shows.', 'arts', 'folk', 'case-alchemist.html#folk', 'Agency', 'Research'),
    fl('Coolberg · Digital pitch', 'Audience, insight, plan and sample posts for a non-alcoholic beer brand.', 'brands', 'coolberg', 'case-alchemist.html#coolberg', 'Agency', 'Pitch'),
    fl('Kärcher · Digital pitch', 'A competitor review, a channel audit and a creator plan to bring Kärcher into Indian homes.', 'brands', 'karcher', 'case-alchemist.html#karcher', 'Agency', 'Pitch'),
    fl('Sandy Pines Wildlife · Spring Into Action', 'A three-platform fundraiser plan with nine finished posts and a $10,000 target.', 'nonprofit', 'sandy-pines', 'case-sandy-pines.html', 'College project', 'Campaign'),
    fl('IMPACT 2K26 · Summer camp', 'Eleven designs for one camp: speaker banners, session posters, recaps and a thank-you.', 'design', 'impact', 'case-design.html#impact', 'Event design'),
    fl('Sunday Service · Live-stream screens', 'Four services, four looks, with the details always in the same place.', 'design', 'sunday', 'case-design.html#sunday', 'Event design'),
    fl('Fender · Designed to be Louder', 'A practice campaign: a poster, a billboard and three web banners from one idea.', 'design', 'fender', 'case-design.html#fender', 'Practice work'),
    fl('Logos · Bitlane, Nova Solutions, Aura Films, Joel', 'Four marks, with Bitlane’s full brand identity.', 'design', 'logos', 'case-design.html#logos', 'Logo design'),
    fl('Joel Varghese · Brand kit', 'My first brand guide: logo, colours, type, patterns and a business card.', 'design', 'brand-kit', 'case-design.html#brand-kit', 'Brand design'),
    fl('Prayer meeting posters', 'Two event posters that keep five speakers and a full schedule readable.', 'design', 'church', 'case-design.html#church', 'Poster design'),
    fl('Save the date · Wedding set', 'Four announcements made from the couple’s own photos.', 'design', 'invites', 'case-design.html#invites', 'Invitations'),
    fl('DMC · Program T-shirt', 'A tic-tac-toe mark for the Digital Marketing Communications program.', 'design', 'dmc', 'case-design.html#college', 'College project'),
    fl('Aeternum · Brand guide', 'A made-up watch reseller with a full brand: name, logo, type, colours and voice.', 'design', 'aeternum', 'case-design.html#aeternum', 'College project', 'Brand design'),
    fl('Innovate for Impact · Pitch night', 'A registration page, an email and two social posts that all lead to one button.', 'design', 'pitch-night', 'case-design.html#pitch-night', 'College project', 'Campaign'),
    fl('Brew Tour and SLC Health · Posters', 'A black-and-white brewery poster and a friendly campus health poster.', 'design', 'posters', 'case-design.html#posters', 'College project', 'Poster design'),
]
KINDS = [('all', 'All files'), ('smallbiz', 'Small businesses'), ('civic', 'Civic and transit'), ('arts', 'Music and arts'), ('brands', 'Brand pitches'), ('nonprofit', 'Nonprofits'), ('design', 'Design')]


def tagpills(tags):
    return ''.join(f'<span class="tagpill{" " + c if c else ""}">{E(t)}</span>' for t, c in tags)


def build_work():
    chips = ''.join(f'<button type="button" data-kind="{k}" aria-pressed="{"true" if k == "all" else "false"}"><span class="n">{i+1:02d}</span>{E(lab)}</button>' for i, (k, lab) in enumerate(KINDS))
    cards = []
    for i, f in enumerate(FILES):
        src, w, h = f['img']
        shot = f'<span class="wa-shot sk">{img(src, "", w, h)}</span>'
        inner = f'{shot}<span class="wa-b"><span class="wa-t">{E(f["t"]).replace(" · ","\u00a0· ")}</span><span class="wa-d">{E(f["d"])}</span><span class="wa-meta">{tagpills(f["tags"])}</span></span>'
        ext = ' target="_blank" rel="noopener"' if f.get('ext') else ''
        cards.append(f'<li class="wa-item" data-kind="{f["kind"]}" data-rv style="transition-delay:{(i % 5) * 70}ms"><a class="wa-card" href="{f["href"]}"{ext}>{inner}</a></li>')
    dd = []
    for i, (slug, short) in enumerate(CASES):
        c = C[slug]
        dd.append(f'<li data-rv style="transition-delay:{(i % 3) * 90}ms"><a class="dd-card" href="case-{slug}.html">{sk(c["thumb"], "", 1600, 1000)}<span class="dd-b"><span class="dd-tag">{E(c["kind"])}</span>'
                  f'<span class="dd-name">{E(c["name"])}</span><span class="dd-l"><b>The goal</b>{E(c["glance"][0][1])}</span><span class="dd-l"><b>What I did</b>{E(c["glance"][1][1])}</span><span class="dd-go">Read the case study →</span></span></a></li>')
    body = f'''<section class="pf" data-theme="dark" aria-labelledby="pf-h"><div class="pf-hero">
<div class="pf-row"><h1 class="pf-h1" id="pf-h" data-split>The full <em>archive.</em></h1>
<div class="pf-r" data-rv><p>Client work, agency work from Mumbai, college projects and design. Every file opens to what the project was, what I did and how it ended up.</p></div></div>
<p class="pf-note" data-rv>College projects carry a <span class="tagpill">College project</span> tag, so you always know what you are looking at.</p></div></section>
<section class="wa" data-theme="dark" aria-label="Full portfolio"><div class="wa-folder">
<div class="wa-chips" role="group" aria-label="Filter by kind of organisation">{"".join(chips)}</div>
<div class="wa-sheet" data-theme="light"><div class="wa-tools"><div class="wa-tools-l"><span><b data-wa-count>{len(FILES)}</b> files</span><span>Updated Dec 2026</span></div>
<div class="wa-tools-r"><div class="wa-search"><button type="button" aria-expanded="false" aria-label="Search the files">{SEARCH}</button><input type="search" placeholder="Search files" aria-label="Search files" autocomplete="off"></div>
<div class="wa-view" role="group" aria-label="View"><button type="button" data-view="grid" aria-pressed="true"><svg viewBox="0 0 16 16" aria-hidden="true"><path d="M2 2h5v5H2zM9 2h5v5H9zM2 9h5v5H2zM9 9h5v5H9z"/></svg>Grid</button><button type="button" data-view="list" aria-pressed="false"><svg viewBox="0 0 16 16" aria-hidden="true"><path d="M2 3h12v2H2zM2 7h12v2H2zM2 11h12v2H2z"/></svg>List</button></div></div></div>
<ul class="wa-grid">{"".join(cards)}</ul><p class="wa-empty" hidden>No projects match that. Clear the search to see everything.</p></div></div></section>
<section class="dd" data-theme="dark" aria-labelledby="dd-h"><div class="dd-in"><h2 class="h-l dd-h2" id="dd-h" data-split>Inside each <em>project.</em></h2>
<ul class="dd-grid">{"".join(dd)}</ul></div></section>'''
    return page('portfolio.html', 'Portfolio · Joel Varghese', 'Social media, websites, UX research, sponsorship decks, campaigns and design by Joel Varghese, each with the goal, the work and the outcome.', body)


def strip_em(s):
    return s.replace('<em>', '').replace('</em>', '')


def sec_html(f):
    _, fid, title, what, goal, did, outcome = f
    return (f'<div class="cs-sec" id="{fid}" data-rv><div class="cs-sec-h"><h3>{E(title)}</h3><p>{E(what)}</p></div>'
            f'<dl><div><dt>The goal</dt><dd>{E(goal)}</dd></div><div><dt>What I did</dt><dd>{E(did)}</dd></div><div><dt>How it ended</dt><dd>{E(outcome)}</dd></div></dl></div>')


def figs_html(figs):
    """Half-width figures sit in pairs; a lone one goes full width so the grid never leaves a hole."""
    half = lambda f: f[0] == 'img' or (f[0] in ('win', 'vid') and f[-1] != 'wide')
    out, i = [], 0
    while i < len(figs):
        if not half(figs[i]):
            out.append(sec_html(figs[i]) if figs[i][0] == 'sec' else figure(figs[i]))
            i += 1
            continue
        run = []
        while i < len(figs) and half(figs[i]):
            run.append(figs[i])
            i += 1
        if len(run) % 2:
            last = run[-1]
            run[-1] = ('wide',) + last[1:] if last[0] == 'img' else last + ('wide',)
        out += [figure(f) for f in run]
    return f'<div class="cs-figs">{"".join(out)}</div>'


def case_page(slug):
    c = C[slug]
    i = [s for s, _ in CASES].index(slug)
    nslug, nname = CASES[(i + 1) % len(CASES)]
    meta = ''.join(f'<div><dt>{E(k)}</dt><dd>{E(v)}</dd></div>' for k, v in c['meta'])
    s = c['shot']
    if s[0] == 'vid':
        _, ssrc, sposter, salt, sw, sh = s
        hero = media('vid', ssrc, sposter, salt, sw, sh, lazy=False)
    else:
        _, ssrc, salt, sw, sh = s
        hero = media('img', ssrc, None, salt, sw, sh, lazy=False)
    links = ''.join(f'<a href="{u}" target="_blank" rel="noopener">{E(t)}</a>' for t, u in c['links'])
    nx = lambda x: f'<span class="nu">{x}</span>' if x else ''
    nums = ''.join(f'<li{" class=\"o\"" if o else ""}><b data-count="{v}"{f" data-pre=\"{pre}\"" if pre else ""}{f" data-suf=\"{suf}\"" if suf else ""}>{nx(pre)}{v:,}{nx(suf)}</b><small>{E(lab)}</small></li>'
                   for v, pre, suf, lab, o in c['nums'])
    gl = ''.join(f'<div><dt>{E(k)}</dt><dd>{E(v)}</dd></div>' for k, v in c['glance'])
    ps = lambda arr: ''.join(f'<p>{p}</p>' for p in arr)
    cards = ''.join(f'<article class="cs-card"><i>{k+1:02d}</i><h3>{E(t)}</h3><p>{E(d)}</p></article>' for k, (t, d) in enumerate(c['cards']))
    four = ' four' if len(c['cards']) == 4 else ''
    hcards = ''.join(f'<article class="cs-card"><i>{k+1:02d}</i><h3>{E(t)}</h3><p>{E(d)}</p></article>' for k, (t, d) in enumerate(c['hcards']))
    tl, th, ext = c['tbtn']
    tb = f'<a class="btn btn-ghost" href="{th}"{" target=\"_blank\" rel=\"noopener\"" if ext else ""}><span class="lbl">{E(tl)}</span></a>'
    body = f'''<header class="cs-head" data-theme="light"><div class="cs-top"><a class="cs-back" href="portfolio.html">← Portfolio</a></div>
<p class="cs-client" data-rv>{E(c["client"])}</p><h1 class="cs-h1" data-split>{c["h1"]}</h1><dl class="cs-meta" data-rv>{meta}</dl></header>
<section class="cs-shot" data-theme="light" aria-label="Project view"><div class="cs-win"><div class="cs-win-bar" aria-hidden="true"><i></i><i></i><i></i><span>{E(c["url"])}</span></div>{hero}</div>
<p class="cs-cap"><span>{E(c["cap"])}</span><span class="cs-links">{links}</span></p></section>
<section class="cs-gl" data-theme="light" aria-label="The project at a glance"><dl data-rv>{gl}</dl></section>
<section class="cs-nums dark" data-theme="dark" aria-label="Key numbers"><div class="cs-nums-in"><ul style="--n:{len(c["nums"])}">{nums}</ul><p class="cs-nums-note">{E(c["nnote"])}</p></div></section>
<section class="cs-ch" data-theme="light"><div class="cs-ch-in"><div class="duo"><h2 class="h-m" data-split>{c["prob_h"]}</h2><div class="body" data-rv>{ps(c["prob"])}</div></div></div></section>
<section class="cs-ch dark" data-theme="dark"><div class="cs-ch-in"><div class="duo"><h2 class="h-m" data-split>{c["built_h"]}</h2><div class="body" data-rv><p>{c["built"]}</p></div></div>
<div class="cs-cards{four}" data-rv>{cards}</div>{figs_html(c["figs"])}<p class="cs-strip" aria-hidden="true"><span class="mq" style="--dur:46s"><span>{c["strip"] * 3}</span><span>{c["strip"] * 3}</span></span></p></div></section>
<section class="cs-quote" data-theme="light"><q data-split>{c["quote"]}</q><p data-rv>{E(c["qcap"])}</p></section>
<section class="cs-ch cs-light" data-theme="light"><div class="cs-ch-in"><div class="duo"><h2 class="h-m" data-split>{c["hard_h"]}</h2><div class="body" data-rv><p>{c["hard"]}</p></div></div>
<div class="cs-cards four" data-rv>{hcards}</div></div></section>
<section class="cs-ch cs-paper cs-take" data-theme="light"><div class="cs-ch-in"><div class="duo"><h2 class="h-m" data-split>{c["take_h"]}</h2><div class="body" data-rv>{ps(c["take"])}{tb}</div></div></div></section>
<a class="cs-next" href="case-{nslug}.html" data-theme="dark"><span class="cs-next-in"><span><small>Next project</small><b>{E(nname)} <em>→</em></b></span><span class="go">{ARROW_UR}</span></span></a>'''
    return page(f'case-{slug}.html', f'{c["name"]} · Case study · Joel Varghese', strip_em(c['h1']), body)


def build_cases():
    return {f'case-{slug}.html': case_page(slug) for slug, _ in CASES}
