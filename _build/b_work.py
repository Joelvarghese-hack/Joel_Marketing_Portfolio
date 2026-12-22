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
    steps = [('TikTok', '22K+ FOLLOWERS'), ('Meta ads', 'RETARGETING'), ('Email', 'MAILCHIMP SEGMENTS'), ('Shows', 'TOUR · SPOTIFY · MERCH')]
    b = [g(0, '<text x="0" y="26">THE FAN PATH THE PLAN BUILT</text>')]
    for i, (t, s) in enumerate(steps):
        b.append(g(1 + i, bx(i * 260, 52, 220, 76, t, s, 'o' if i == 3 else '', 't w' if i == 3 else 't')))
    b.append(g(5, ln('M226 90H252', 's') + ln('M486 90H512', 's') + ln('M746 90H772', 'o s')))
    b.append(g(6, '<path class="ln" d="M0 170H1000" stroke-dasharray="2 8" opacity=".5"/><text x="0" y="222">ALONGSIDE IT</text>'))
    b.append(g(7, bx(0, 244, 480, 64, 'North Roast bundles', 'CO-BRANDED COFFEE WITH A KINGSTON ROASTER') + bx(520, 244, 480, 64, 'SEO fixes', 'META · SPEED · ALT TEXT · BLOG')))
    return svg('0 0 1000 320', ''.join(b), 'Diagram: the fan path in the plan, from TikTok to Meta retargeting to segmented email to shows, Spotify and merch, alongside North Roast co-branded coffee bundles and SEO fixes.')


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


def dg_alchemist():
    b = [g(0, bx(60, 50, 300, 76, 'Brief', 'ONE GOAL PER CAMPAIGN')),
         g(1, bx(640, 50, 300, 76, 'Creators', 'INSTAGRAM · YOUTUBE')),
         g(2, bx(640, 274, 300, 76, 'Paid ads', 'META · GOOGLE')),
         g(3, bx(60, 274, 300, 76, 'Read-out', 'CTR · CPL · ROAS', 'o', 't w')),
         g(4, ln('M368 88H630', 's') + ln('M790 134V266', 's') + ln('M632 312H370', 's') + ln('M210 266V134', 'o s')),
         g(5, '<text x="500" y="205" text-anchor="middle">EVERY CAMPAIGN</text><text x="500" y="227" text-anchor="middle">GOES ROUND ONCE</text><text class="k" x="226" y="206">NEXT ROUND</text>')]
    return svg('0 0 1000 400', ''.join(b), 'Diagram: a loop from brief to creators on Instagram and YouTube, to paid ads on Meta and Google, to a read-out on CTR, CPL and ROAS, and back to the next brief.')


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


def anchor(fid, label):
    """Small titled break inside a gallery, used as a link target from the archive."""
    return ('sec', fid, label)


# ---------------------------------------------------------------- case data
A, B, K, SP, KA, AL, IM = ('media/cases/' + d for d in ('aura', 'bitlane', 'kingston', 'sandy-pines', 'kasador', 'alchemist', 'impact'))
C = {}
C['aura-films'] = dict(
    name='Aura Films', kind='Live client', client='Aura Films · Kingston, Ontario', thumb=f'{A}/thumb.webp',
    h1='A photo studio’s marketing, run on a <em>fixed budget.</em>',
    meta=[('Client', 'Aura Films, a photography studio serving Ontario'), ('Role', 'Marketing: social, ads and the website'), ('When', '2026, ongoing'), ('Tools', 'Meta Ads, Google Ads, Canva, CapCut, schema markup')],
    shot=('vid', f'{A}/hero.mp4', f'{A}/hero.webp', 'The looping photo reel from the Aura Films home page', 960, 600), url='itsaurafilms.com',
    cap='The home page reel on itsaurafilms.com',
    links=[('Website ↗', 'https://itsaurafilms.com'), ('Instagram ↗', 'https://www.instagram.com/aura.filmsca/'), ('Facebook ↗', 'https://www.facebook.com/1527634730427526')],
    nums=[(128, '', '', 'photos in the website gallery', False), (2, '', '', 'ad platforms working together: Meta and Google', False),
          (3, '', '', 'search ad groups, one for each kind of shoot', False), (0, '$', '', 'spent without the owner’s yes', True)],
    nnote='Build facts, not performance claims. Results stay between me and the studio unless they say otherwise.',
    prob_h='Strong photos. A quiet <em>online presence.</em>',
    prob=['Albin shoots weddings, couples, families, newborns and seasonal mini sessions across Ontario. The photos speak for themselves, once someone finds them.',
          'The studio had a handful of Google reviews while the local leaders had dozens, a website that had to sell seasonal sessions without constant edits, and a small, fixed ad budget for the winter.'],
    built_h='The site, the ads and the posts, <em>pulling together.</em>',
    built='Each piece hands people to the next: a post or an ad leads to the right page, the page answers the questions, and the booking form lands straight in the studio’s inbox.',
    cards=[('Seasonal pages that close themselves', 'Holiday minis open for any day in December and close on their own after the 31st. The date list only shows days that are still open.'),
           ('Booking that reaches the inbox', 'Every booking form goes straight to the studio’s email. I tested it end to end before a single ad ran.'),
           ('Search ads in three groups', 'Weddings and engagements, family and newborn, and snow minis, each with its own keywords, exclusions and links.'),
           ('Posters and silent reels', 'Seasonal posters and reels with on-screen text, made from the studio’s own photos. No prices, countdowns or fake urgency in the ads.'),
           ('One cap, checked daily', 'Google and Meta share one season budget. I check spend every day, and nothing new runs without a yes.'),
           ('Readable by search and AI', 'Clear titles and descriptions, business and FAQ markup, an llms.txt summary and honest sitemap dates.')],
    figs=[('shelf', 'Two of the silent reels, cut from the studio’s own photos, and the site on a phone. Music goes on when a reel is posted.',
           [[T('vid', f'{A}/reel-brand.mp4', 'Aura Films brand reel with on-screen text', 540, 960, f'{A}/reel-brand.webp'),
             T('vid', f'{A}/reel-couples.mp4', 'Aura Films couples reel with on-screen text', 540, 960, f'{A}/reel-couples.webp'),
             T('ph', f'{A}/site-phone.webp', 'The Aura Films home page on a phone', 780, 1688)]], 'reels'),
          ('win', f'{A}/site-seasonal.webp', 'The Aura Films seasonal mini sessions page', 1440, 900, 'itsaurafilms.com/seasonal', 'Seasonal minis: the page that closes itself'),
          ('win', f'{A}/site-gallery.webp', 'The Aura Films gallery page with filters by kind of shoot', 1440, 900, 'itsaurafilms.com/gallery', 'The gallery, sorted by kind of shoot'),
          ('win', f'{A}/site-home.webp', 'The Aura Films home page photo mosaic', 1440, 900, 'itsaurafilms.com', 'The home page'),
          ('win', f'{A}/site-homes.webp', 'The architecture section of the Aura Films home page', 1440, 900, 'itsaurafilms.com', 'Homes and spaces, one of the newer services')],
    strip='WEDDINGS ✳ ENGAGEMENTS ✳ FAMILY ✳ NEWBORN ✳ PORTRAITS ✳ SEASONAL MINIS ✳ ',
    quote='Nothing gets spent, posted or published until the owner says <em>yes.</em>', qcap='The rule I work by on Aura Films',
    hard_h='Small money, <em>two platforms,</em> one season.', hard='A tight budget can’t afford to be spread thin. These were the calls that mattered most:',
    hcards=[('Splitting one small cap', 'Google catches people already searching. Meta reaches people who aren’t yet. The budget has to feed both without starving either.'),
            ('Letting results pick', 'Early on, the simple posters drew clicks more cheaply than the reels, so the money followed the posters.'),
            ('Timing around real dates', 'Seasonal ads have to stop before sessions fill or dates pass, so every ad set runs on a fixed window.'),
            ('Reviews, the free win', 'The cheapest boost is more Google reviews from happy clients, so asking for them is part of the plan.')],
    take_h='Small budgets don’t need tricks. They need <em>a cap and a daily look.</em>',
    take=['The studio’s marketing now runs as one loop: real photos, clear pages, capped ads and a check every day. It’s the same loop I’d bring to any small business.'],
    tbtn=('Visit itsaurafilms.com ↗', 'https://itsaurafilms.com', True),
    tags=['Live client', 'Ads', 'Website', 'Content'],
)
C['bitlane'] = dict(
    name='Bitlane Relocations', kind='Website design & build', client='Bitlane Relocations · Kingston, Ontario', thumb=f'{B}/thumb.webp',
    h1='A moving company’s website, built to feel <em>as solid as the move.</em>',
    meta=[('Client', 'Bitlane Relocations, a moving company based in Kingston'), ('Role', 'Web design and build, with AI-assisted coding'), ('When', 'June to October 2026'), ('Stack', 'Next.js, Tailwind, GSAP, Three.js, Leaflet')],
    shot=('img', f'{B}/site-hero.webp', 'The Bitlane Relocations home page: “Kingston’s most trusted movers”, with a quote form', 1440, 900), url='joelvarghese-hack.github.io/Bitlane-Website',
    cap='The preview build on GitHub Pages', links=[('See the preview ↗', 'https://joelvarghese-hack.github.io/Bitlane-Website/')],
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
    name='City of Kingston', kind='UX research · College project', client='City of Kingston · St. Lawrence College project', thumb=f'{K}/thumb.webp',
    h1='A grants process that lived in <em>five different tools.</em>',
    meta=[('Client', 'City of Kingston, through my St. Lawrence College UX program'), ('Role', 'Lead UX researcher: journey maps and wireframes'), ('Team', 'Four students'), ('When', 'January to April 2026')],
    shot=('img', f'{K}/proto-dashboard.webp', 'Prototype staff dashboard for a City grants portal, with counts of active grants and applications that need action', 1440, 900), url='student concept · grants portal',
    cap='Student concept prototype, not an official City of Kingston site', links=[],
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
    name='Alchemist · Au-ntourage', kind='Agency role · Mumbai', client='Alchemist Marketing and Talent Solutions · Mumbai', thumb=f'{AL}/thumb.webp',
    h1='Tours, festivals and brands, <em>pitched one deck at a time.</em>',
    meta=[('Agency', 'Alchemist Marketing and Talent Solutions, and its entertainment arm, Au-ntourage'), ('Role', 'Project Associate'), ('When', '2023 to 2024, Mumbai'), ('Work', 'Sponsorship proposals, brand pitches, influencer and paid campaigns')],
    shot=('img', f'{AL}/thumb.webp', 'Alchemist and Au-ntourage logos with a concert photo and three proposal covers', 1600, 1000), url='case file · agency work',
    cap='Logos and proposal covers from my time at the agency', links=[],
    nums=[(5, '', '', 'cities in the Anoushka Shankar India Tour 2024 proposal', True), (8, '', '', 'shows across six plays in the Delhi Theatre Festival deck', False),
          (2, '', '', 'brand pitches: Karcher and Coolberg', False), (3, '', '', 'numbers every paid campaign answered to: CTR, CPL and ROAS', False)],
    nnote='Agency role. Fees, budgets and contacts in these decks stay private, and the agency’s earlier case studies aren’t claimed as mine.',
    prob_h='Big stages need sponsors. Sponsors need <em>a reason to say yes.</em>',
    prob=['Alchemist is a Mumbai marketing and talent agency, and Au-ntourage is its entertainment and celebrity arm. As a Project Associate I worked on the proposals that took concerts, festivals and new formats to sponsors and brands, and I was the contact person on them.',
          'A sponsorship deck has a hard job. It has to make a brand see its own audience in the crowd, and show exactly what it gets for being there.'],
    built_h='Decks that sold the stage, and <em>campaigns that showed the numbers.</em>',
    built='My work ran from research to the finished deck and, on the digital side, from creator briefs to the numbers at the end.',
    cards=[('Anoushka Shankar India Tour 2024', 'A sponsorship proposal for a five-city tour, Bengaluru, Hyderabad, Mumbai, Pune and Delhi, from January 22 to 28, 2024, plus a version tailored to one prospective sponsor.'),
           ('Delhi Theatre Festival, Season 4', 'Three days in August 2023 at Siri Fort Auditorium and Orana Conventions: six plays, eight shows and a 15,000-person audience target.'),
           ('New formats', 'Concept decks for Soul Strings, a five-city tour with Ustad Amjad Ali Khan, Amaan Ali Bangash and Ayaan Ali Bangash, and Lighting up the Legacy, a six-episode YouTube podcast.'),
           ('Brand pitches', 'Digital pitches for Karcher and Coolberg: a social audit and competitor review, influencer and programmatic plans, and topical posts.'),
           ('Research decks', 'A folk music deck on leading folk artists, to help plan future shows.'),
           ('Influencer and paid campaigns', 'Creator outreach and briefs on Instagram and YouTube, and Meta and Google ads tracked on CTR, CPL and ROAS.')],
    figs=[('sec', 'anoushka', 'Anoushka Shankar · India Tour 2024'),
          ('wide', f'{AL}/anoushka-map.webp', 'Map slide: a five city tour across Mumbai, Pune, Bangalore, Hyderabad and Delhi with dates', 1600, 774, 'The route: five cities, January 22 to 28, 2024'),
          ('shelf', 'Proposal covers, including the tailored version', [[T('img', f'{AL}/anoushka-cover.webp', 'Anoushka Shankar India Tour 2024 proposal cover', 1600, 900), T('img', f'{AL}/anoushka-stage.webp', 'Proposal slide with the quintet on stage', 1600, 900), T('img', f'{AL}/anoushka-taj.webp', 'Cover of the tailored version of the tour proposal', 1600, 900)]], ''),
          ('shelf', 'The quintet on stage, from the tour deck', [[T('img', f'{AL}/live-2.webp', 'Clarinet player on stage', 1600, 1067), T('img', f'{AL}/live-4.webp', 'Anoushka Shankar playing sitar on stage', 1600, 1067), T('img', f'{AL}/live-3.webp', 'Drummer on stage', 1600, 1067)]], ''),
          ('sec', 'dtf', 'Festivals and new formats'),
          ('img', f'{AL}/dtf-cover.webp', 'Delhi Theatre Festival Season 4 sponsorship proposal cover', 1600, 900, 'Delhi Theatre Festival, Season 4'),
          ('img', f'{AL}/legacy-cover.webp', 'Lighting up the Legacy podcast concept cover', 1600, 900, 'Lighting up the Legacy, a podcast concept'),
          ('sec', 'coolberg', 'Coolberg · Digital pitch'),
          ('img', f'{AL}/coolberg-cover.webp', 'Coolberg pitch deck cover', 1600, 900, 'The Coolberg pitch'),
          ('img', f'{AL}/coolberg-comms.webp', 'Communication design slide: audience, challenge, insight, strategy, ideation, execution, measurement', 1600, 900, 'How the communication was built'),
          ('shelf', 'Posts and short videos from the pitch', [[T('img', f'{AL}/coolberg-1.webp', 'Coolberg beach post', 900, 900), T('vid', f'{AL}/coolberg-xmas.mp4', 'Coolberg holiday video post', 720, 720, f'{AL}/coolberg-xmas.webp'),
                                                             T('img', f'{AL}/coolberg-2.webp', 'Coolberg “Love is love” post', 900, 900), T('vid', f'{AL}/coolberg-zero.mp4', 'Coolberg refreshment video post', 720, 720, f'{AL}/coolberg-zero.webp')]], ''),
          ('dg', dg_alchemist, 'How the paid and influencer work fitted together, simplified.')],
    strip='SPONSORSHIP DECKS ✳ ANOUSHKA SHANKAR ✳ DELHI THEATRE FESTIVAL ✳ COOLBERG ✳ KARCHER ✳ INSTAGRAM ✳ YOUTUBE ✳ ',
    quote='Show a sponsor its own audience, and the deck <em>writes itself.</em>', qcap='The rule I worked by',
    hard_h='Making big ideas <em>add up.</em>', hard='Agency work moves fast. These were the habits that kept it honest:',
    hcards=[('Audience first', 'Every proposal opened with who would be in the room, because that is what a sponsor is really buying.'),
            ('One deck, many readers', 'A tailored version for a specific sponsor beats one deck sent to everyone.'),
            ('Creators aren’t ad slots', 'Influencer content works when it sounds like the creator, so briefs set goals, not scripts.'),
            ('Pick the numbers early', 'CTR, CPL and ROAS were agreed before money was spent, so reports had something to answer to.')],
    take_h='Pick the numbers <em>before</em> the campaign starts.',
    take=['Whether it is a concert tour or a beer brand, the pitch works when the other side can see exactly what they get. I still work that way.'],
    tbtn=('See the ads & local skill', 'service-ads-local.html', False),
    tags=['Agency', 'Sponsorship', 'Influencer'],
)
C['sandy-pines'] = dict(
    name='Sandy Pines Wildlife', kind='Social campaign · College project', client='Sandy Pines Wildlife Centre · St. Lawrence College project', thumb=f'{SP}/thumb.webp',
    h1='<em>Spring Into Action:</em> a baby-season fundraiser, planned post by post.',
    meta=[('Client', 'Sandy Pines Wildlife Centre, a wildlife charity near Napanee'), ('Role', 'Social media plan and campaign posts'), ('Team', 'Three students'), ('When', 'Spring 2025')],
    shot=('img', f'{SP}/thumb.webp', 'Sandy Pines Wildlife Centre logo with the campaign’s fundraiser and Mother’s Day posts', 1600, 1000), url='case file · spring campaign',
    cap='Campaign posts from the plan', links=[],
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
           ('A budget a charity can keep', 'A small monthly ad budget, spent where the plan expects the most return.')],
    figs=[('shelf', 'Campaign posts: the fundraiser launch, Mother’s Day and the final call',
           [[T('img', f'{SP}/post-{n}.webp', a, 800, 800) for n, a in ((1, 'Spring fundraiser post with an eagle'), (2, 'Fundraiser post with a bear cub'), (3, 'Post with a duckling'), (4, 'Post with a fawn'), (6, 'Happy Mother’s Day post with a deer'))],
            [T('img', f'{SP}/post-{n}.webp', a, 800, 1000) for n, a in ((5, 'Mother’s Day fundraiser post'), (7, 'Donation reminder with an owl'), (8, 'Deadline post with a possum'), (9, 'Donation post with a fox kit'))]], ''),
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
    name='Kasador', kind='Marketing plan · College project', client='Kasador · St. Lawrence College project, as Nova Solutions', thumb=f'{KA}/thumb.webp',
    h1='An indie band blew up on TikTok. <em>Now what?</em>',
    meta=[('Client', 'Kasador, an indie rock band from Kingston'), ('Team', 'Nova Solutions, a three-person student agency'), ('Role', 'Copywriter'), ('When', '2025')],
    shot=('img', f'{KA}/thumb.webp', 'Kasador and Nova Solutions logos beside two slides from the Nova Solutions pitch deck', 1600, 1000), url='case file · marketing plan',
    cap='From the Nova Solutions pitch deck', links=[],
    nums=[(22000, '', '+', 'TikTok followers the band had before the plan, up from about 500', False), (15, '+', '%', 'Spotify monthly listeners, goal for 60 days', False),
          (25, '+', '%', 'Instagram engagement, goal for 6 weeks', False), (20, '+', '%', 'May tour attendance, goal by the end of April', True)],
    nnote='The follower count is where the band started. The rest are goals from the plan, and as a college project, no results are claimed.',
    prob_h='Big on TikTok. Quiet <em>everywhere else.</em>',
    prob=['Kasador, an up-and-coming indie rock band from Kingston, had grown on TikTok from about 500 followers to more than 22,000. The attention was real, but it wasn’t reaching the places that pay a band: streams, tickets and merch.',
          'The plan named three problems to fix: Meta ads that weren’t paying back, fans who didn’t follow the band from one platform to the next, and tour updates people kept missing.'],
    built_h='A plan to turn <em>viewers into fans.</em>',
    built='Three of us wrote the plan as Nova Solutions. I was the team’s copywriter, and the plan pulls together our audience research, goals and tactics, including the band’s partnership with North Roast Coffee.',
    cards=[('Audience research', 'A customer research bible and a persona, “Indie Emma”, 28, from Toronto: where she finds new music and what gets her to a show.'),
           ('SMART goals', 'Goals with numbers and deadlines, from Spotify listeners to May tour attendance and organic web traffic.'),
           ('Retargeting on Meta', 'Reach people who already watched on TikTok, with exclusive concert footage and music previews.'),
           ('Segmented email', 'Mailchimp lists split by city, so tour dates reach the fans who can actually come.'),
           ('The North Roast partnership', 'Co-branded coffee bundles with North Roast Coffee, a Kingston roaster, with an agreement covering profit sharing and exclusivity.'),
           ('SEO fixes', 'Meta descriptions, page speed, image alt text and a blog, so search sends fans to the band’s own site.')],
    figs=[('wide', f'{KA}/nova-intro.webp', 'Nova Solutions pitch deck slide: who we are, our mission and vision', 1600, 900, 'Nova Solutions: “Your Vision, Innovated”'),
          ('img', f'{KA}/nova-research.webp', 'Research slide on blog content, SEO and competitors', 1600, 900, 'Research: blog, SEO and competitors'),
          ('img', f'{KA}/nova-process.webp', 'Process slide: understanding the brand, tailored design, collaboration, delivery', 1600, 900, 'The process we pitched'),
          ('dg', dg_kasador, 'The plan, simplified. Goals and tactics, not results.')],
    strip='KASADOR ✳ NOVA SOLUTIONS ✳ TIKTOK ✳ META RETARGETING ✳ MAILCHIMP ✳ NORTH ROAST ✳ SEO ✳ ',
    quote='Followers are borrowed. An email list and a plan are <em>yours.</em>', qcap='The idea behind the plan',
    hard_h='Turning attention into <em>something that lasts.</em>', hard='Viral reach is easy to love and hard to keep. These were the hard calls:',
    hcards=[('Fans across platforms', 'A TikTok follower isn’t a Spotify listener yet. Every tactic had to move people one step along.'),
            ('Ads that pay back', 'Meta money had to go to people who already knew the band, not strangers.'),
            ('A local partner', 'North Roast gave the band a Kingston product to sell, with the terms agreed up front.'),
            ('Goals you can check', 'Every goal has a number and a deadline, so the band can tell what worked.')],
    take_h='Viral is a starting point, <em>not a plan.</em>',
    take=['The band already had the hardest part: attention. The plan’s job was to give that attention somewhere to go, from TikTok to email to a ticket.'],
    tbtn=('See the social & content skill', 'service-social-content.html', False),
    tags=['College project', 'Strategy', 'Social'],
)
C['kingston-transit'] = dict(
    name='Kingston Transit', kind='Information architecture · College project', client='Kingston Transit · St. Lawrence College project', thumb='media/cases/transit/thumb.webp',
    h1='A transit website, re-sorted around <em>what riders do.</em>',
    meta=[('Client', 'Kingston Transit, through my St. Lawrence College UX program'), ('Role', 'Information architecture and user flows'), ('When', '2025 to 2026 UX program'), ('Work', 'IA review, task analysis, user flows, site map')],
    shot=('img', 'media/cases/transit/thumb.webp', 'Kingston Transit logo beside a site map grouped by rider task', 1600, 1000), url='case file · site map',
    cap='Cover graphic, not project material', links=[],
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
    tbtn=('See the UX & web skill', 'service-ux-web.html', False),
    tags=['College project', 'UX', 'IA'],
)
C['impact-2k26'] = dict(
    name='IMPACT 2K26', kind='Event design · Faith & community', client='Canada Spiritual Group · IMPACT 2K26 Annual Summer Camp', thumb=f'{IM}/thumb.webp',
    h1='A summer camp’s look, from <em>speaker banners to the last recap.</em>',
    meta=[('Client', 'Canada Spiritual Group'), ('Event', 'IMPACT 2K26 Annual Summer Camp, July 24 to 26, 2026'), ('Venue', 'Maple Grove Christian Retreat Centre, Thamesford, Ontario'), ('Work', 'Speaker banners, session posters, recaps and a thank-you post')],
    shot=('img', f'{IM}/thumb.webp', 'IMPACT 2K26 speaker banners and session posters', 1600, 1000), url='case file · camp media',
    cap='Designs for the camp', links=[('canadaspiritualgroup.com ↗', 'https://canadaspiritualgroup.com/')],
    nums=[(11, '', '', 'designs for one camp', True), (4, '', '', 'speaker banners', False), (2, '', '', 'session recaps', False), (3, '', '', 'days, July 24 to 26, 2026', False)],
    nnote='Design work for a church community event. No reach or attendance numbers are claimed.',
    prob_h='Three days, many sessions, <em>one look</em> people recognise.',
    prob=['IMPACT 2K26 was Canada Spiritual Group’s annual summer camp: three days at Maple Grove Christian Retreat Centre near Thamesford, Ontario.',
          'People needed to know who was speaking and what was on before they came, and the community wanted to see what happened once it had. All of it had to read at a glance on a phone.'],
    built_h='Before, during and <em>after</em> the camp.',
    built='I designed the set as one system: the same type, colour and IMPACT mark from the first speaker banner to the final thank-you.',
    cards=[('Speaker banners', 'Four banners introducing the speakers, each with the camp name, the dates and the speaker front and centre.'),
           ('Session posters', 'Worship, Strings and Coffee at 8 AM, and the Uncompromised Generation session.'),
           ('Recaps', 'Session recaps built around one line from the speaker.'),
           ('A thank-you', 'A closing post with the Junior Impact 2026 group photo.')],
    figs=[('shelf', 'Speaker banners', [[T('img', f'{IM}/speaker-1.webp', 'IMPACT 2K26 speaker banner', 1600, 900), T('img', f'{IM}/speaker-2.webp', 'IMPACT 2K26 speaker banner', 1600, 900)],
                                         [T('img', f'{IM}/speaker-3.webp', 'IMPACT 2K26 speaker banner', 1600, 900), T('img', f'{IM}/speaker-4.webp', 'IMPACT 2K26 speaker banner', 1600, 900)]], ''),
          ('shelf', 'Session posters, recaps and the thank-you post',
           [[T('img', f'{IM}/{n}.webp', a, 900, 1125) for n, a in (('worship', 'Worship session poster'), ('uncompromised', 'Uncompromised Generation session poster'), ('strings-coffee', 'Strings and Coffee 8 AM poster'), ('impact-poster', 'IMPACT 2K26 camp poster'))],
            [T('img', f'{IM}/{n}.webp', a, 900, 1125) for n, a in (('recap-1', 'Session recap post with a quote'), ('recap-3', 'Session recap post'), ('thank-you', 'Thank-you post with the Junior Impact 2026 group photo'))]], '', 'even')],
    strip='IMPACT 2K26 ✳ SPEAKERS ✳ WORSHIP ✳ STRINGS AND COFFEE ✳ RECAPS ✳ THANK YOU ✳ ',
    quote='Event design is a system, <em>not a pile of posters.</em>', qcap='The rule I worked by',
    hard_h='Eleven pieces, <em>one voice.</em>', hard='Event graphics get seen for a second in a busy feed. These were the hard calls:',
    hcards=[('Read it on a phone', 'Names, dates and session titles had to be clear at thumbnail size.'),
            ('Faces first', 'People come for the speakers, so each banner puts the speaker in front.'),
            ('One system, many formats', 'Wide banners and tall posters share the same type, colour and mark.'),
            ('Room for the message', 'Recaps leave space for the line people remember, not decoration.')],
    take_h='Give an event one look, and every post <em>does double duty.</em>',
    take=['When every banner, poster and recap shares one system, each new post also reminds people of the whole event.'],
    tbtn=('See the social & content skill', 'service-social-content.html', False),
    tags=['Event design', 'Community'],
)

# work archive files
X = 'media/cases/extras'
FILES = [
    dict(t='Aura Films · Ads, social & website', d='Meta and Google ads under one cap, silent reels and posters, and a site with seasonal pages that close themselves.', kind='smallbiz', img=(f'{A}/thumb.webp', 1600, 1000), href='case-aura-films.html', tags=[('Live client', 'live'), ('Ads', ''), ('Website', '')]),
    dict(t='Bitlane Relocations · Website', d='A dark, premium site for a Kingston moving company: quote form first, a service-area map and a truck that drives in on scroll.', kind='smallbiz', img=(f'{B}/thumb.webp', 1600, 1000), href='case-bitlane.html', tags=[('Client website', ''), ('Web design', '')]),
    dict(t='City of Kingston · Grants portal', d='A focus group, an 11-phase journey map and a 10-screen prototype for a grants process spread across five tools.', kind='civic', img=(f'{K}/thumb.webp', 1600, 1000), href='case-city-of-kingston.html', tags=[('College project', ''), ('UX research', '')]),
    dict(t='Kingston Transit · Site map', d='An IA review, a task analysis, new user flows and a site map built around what riders come to do.', kind='civic', img=('media/cases/transit/thumb.webp', 1600, 1000), href='case-kingston-transit.html', tags=[('College project', ''), ('IA', '')]),
    dict(t='Kasador · Marketing plan', d='A plan to turn a Kingston band’s TikTok following into listeners and ticket sales, with a North Roast Coffee co-brand.', kind='arts', img=(f'{KA}/thumb.webp', 1600, 1000), href='case-kasador.html', tags=[('College project', ''), ('Strategy', '')]),
    dict(t='Anoushka Shankar · India Tour 2024', d='A sponsorship proposal for a five-city tour, with a version tailored to one prospective sponsor.', kind='arts', img=(f'{AL}/anoushka-cover.webp', 1600, 900), href='case-alchemist.html#anoushka', tags=[('Agency', ''), ('Sponsorship', '')]),
    dict(t='Delhi Theatre Festival · Season 4', d='A sponsorship proposal for three days, six plays and eight shows in New Delhi and Gurugram.', kind='arts', img=(f'{AL}/dtf-cover.webp', 1600, 900), href='case-alchemist.html#dtf', tags=[('Agency', ''), ('Sponsorship', '')]),
    dict(t='Coolberg · Digital pitch', d='A social, influencer and programmatic pitch for a non-alcoholic beer brand, with topical posts and short videos.', kind='brands', img=(f'{AL}/coolberg-cover.webp', 1600, 900), href='case-alchemist.html#coolberg', tags=[('Agency', ''), ('Social', '')]),
    dict(t='Sandy Pines · Spring Into Action', d='A three-platform baby-season fundraiser plan with nine post designs and a $10,000 target.', kind='nonprofit', img=(f'{SP}/thumb.webp', 1600, 1000), href='case-sandy-pines.html', tags=[('College project', ''), ('Campaign', '')]),
    dict(t='IMPACT 2K26 · Camp media', d='Speaker banners, session posters and recaps for a three-day church summer camp.', kind='faith', img=(f'{IM}/thumb.webp', 1600, 1000), href='case-impact-2k26.html', tags=[('Event design', ''), ('Community', '')]),
    dict(t='Aeternum · Brand infographic', d='A one-page infographic for a luxury watch reseller concept: the experience, the market, top models and key data.', kind='brands', img=(f'{X}/aeternum-thumb.webp', 1600, 1000), href=f'{X}/watch-infographic.webp', ext=True, tags=[('College project', ''), ('Design', '')]),
    dict(t='DMC · Program T-shirt', d='“Choose the master-stroke”: a tic-tac-toe mark for the Digital Marketing Communications program tee.', kind='brands', img=(f'{X}/dmc-thumb.webp', 1600, 1000), href=f'{X}/dmc-logo.webp', ext=True, tags=[('College project', ''), ('Design', '')]),
]
KINDS = [('all', 'All files'), ('smallbiz', 'Small businesses'), ('civic', 'Civic & transit'), ('arts', 'Music & arts'), ('brands', 'Brands & design'), ('nonprofit', 'Nonprofits'), ('faith', 'Faith & community')]


def tagpills(tags):
    return ''.join(f'<span class="tagpill{" " + c if c else ""}">{E(t)}</span>' for t, c in tags)


def build_work():
    chips = ''.join(f'<button type="button" data-kind="{k}" aria-pressed="{"true" if k == "all" else "false"}"><span class="n">{i+1:02d}</span>{E(lab)}'
                    f'<span class="c">{len(FILES) if k == "all" else sum(f["kind"] == k for f in FILES)}</span></button>' for i, (k, lab) in enumerate(KINDS))
    cards = []
    for i, f in enumerate(FILES):
        src, w, h = f['img']
        shot = f'<span class="wa-shot sk">{img(src, "", w, h)}</span>'
        inner = f'{shot}<span class="wa-b"><span class="wa-t">{E(f["t"])}</span><span class="wa-d">{E(f["d"])}</span><span class="wa-meta">{tagpills(f["tags"])}</span></span>'
        ext = ' target="_blank" rel="noopener"' if f.get('ext') else ''
        cards.append(f'<li class="wa-item" data-kind="{f["kind"]}" data-rv style="transition-delay:{(i % 5) * 70}ms"><a class="wa-card" href="{f["href"]}"{ext}>{inner}</a></li>')
    dd = []
    for i, (slug, short) in enumerate(CASES):
        c = C[slug]
        dd.append(f'<li data-rv style="transition-delay:{(i % 3) * 90}ms"><a class="dd-card" href="case-{slug}.html">{sk(c["thumb"], "", 1600, 1000)}<span class="dd-b"><span class="dd-tag">{E(c["kind"])}</span>'
                  f'<span class="dd-name">{E(c["name"])}</span><p>{strip_em(c["h1"])}</p><span class="dd-go">Read the case study →</span></span></a></li>')
    body = f'''<section class="pf" data-theme="dark" aria-labelledby="pf-h"><div class="pf-hero">
<div class="pf-row"><h1 class="pf-h1" id="pf-h" data-split>The full <em>archive.</em></h1>
<div class="pf-r" data-rv><p>Live client work, a client website, college projects, agency work from Mumbai and community design, filed by the kind of organisation they were for.</p></div></div>
<p class="pf-note" data-rv>College projects are marked <span class="tagpill">College project</span> and cover graphics say so in their captions. Nothing here is passed off as paid client work.</p></div></section>
<section class="wa" data-theme="dark" aria-label="Full portfolio"><div class="wa-folder">
<div class="wa-chips" role="group" aria-label="Filter by kind of organisation">{"".join(chips)}</div>
<div class="wa-sheet" data-theme="light"><div class="wa-tools"><div class="wa-tools-l"><span><b data-wa-count>{len(FILES)}</b> files</span><span>Updated Dec 2026</span></div>
<div class="wa-tools-r"><div class="wa-search"><button type="button" aria-expanded="false" aria-label="Search the files">{SEARCH}</button><input type="search" placeholder="Search files" aria-label="Search files" autocomplete="off"></div>
<button class="wa-toggle" type="button" role="switch" aria-checked="false" aria-label="Show as a list"><i aria-hidden="true"></i><span>Grid</span><span>List</span></button></div></div>
<ul class="wa-grid">{"".join(cards)}</ul><p class="wa-empty" hidden>No projects match that. Clear the search to see all twelve.</p></div></div></section>
<section class="dd" data-theme="dark" aria-labelledby="dd-h"><div class="dd-in"><h2 class="h-l dd-h2" id="dd-h" data-split>Inside each <em>project.</em></h2>
<ul class="dd-grid">{"".join(dd)}</ul></div></section>'''
    return page('portfolio.html', 'Portfolio · Joel Varghese', 'Live client work, a client website, college projects and agency work: ads, websites, UX research, sponsorship decks and campaigns.', body)


def strip_em(s):
    return s.replace('<em>', '').replace('</em>', '')


def figs_html(figs):
    out, run = [], []
    for f in figs:
        if f[0] == 'sec':
            out.append(f'<h3 class="cs-figs-h" id="{f[1]}" data-rv>{E(f[2])}</h3>')
        else:
            out.append(figure(f))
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
    nums = ''.join(f'<li{" class=\"o\"" if o else ""}><b data-count="{v}"{f" data-pre=\"{pre}\"" if pre else ""}{f" data-suf=\"{suf}\"" if suf else ""}>{pre}{v:,}{suf}</b><small>{E(lab)}</small></li>'
                   for v, pre, suf, lab, o in c['nums'])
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
