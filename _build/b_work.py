"""Work archive (folder with tabs) and the six case-study pages (browser frame, numbers, chapters, diagrams)."""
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
    xs = [0, 212.5, 425, 637.5, 850]
    top = ['Applicant', 'Email', 'Excel', 'Drive', 'City staff']
    b = [g(0, '<text x="0" y="26">TODAY</text><text x="1000" y="26" text-anchor="end">WHERE THE WORK REALLY HAPPENED</text>'),
         g(1, '<rect class="bx g" x="196" y="44" width="608" height="92" rx="18"/>')]
    for i, (x, t) in enumerate(zip(xs, top)):
        b.append(g(2 + i, bx(x, 60, 150, 60, t)))
    for i in range(4):
        b.append(g(6 + i, ln(f'M{xs[i]+156:g} 90H{xs[i+1]-8:g}')))
    b.append(g(10, '<path class="ln" d="M0 196H1000" stroke-dasharray="2 8" opacity=".5"/>'))
    b.append(g(11, '<text x="0" y="262">THE DIRECTION THE WIREFRAMES EXPLORED</text>'))
    b.append(g(12, bx(0, 290, 150, 60, 'Applicant') + bx(400, 284, 200, 72, 'One portal', 'APPLY · TRACK · REVIEW', 'o', 't w') + bx(850, 290, 150, 60, 'City staff')))
    b.append(g(13, ln('M156 320H392', 'o s') + ln('M606 320H842', 'o s')))
    return svg('0 0 1000 370', ''.join(b), 'Diagram: today a grant application moves through email, Excel and Drive; the wireframes explored one portal between applicants and City staff.')


def dg_transit():
    b = [g(0, '<text x="0" y="22">BEFORE</text><text x="540" y="22">AFTER</text>')]
    # before: deep, uneven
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
    # after: shallow, grouped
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
    lens = 'M500 80A150 150 0 0 1 500 260A150 150 0 0 1 500 80Z'
    b = [g(0, '<circle class="bx" cx="380" cy="170" r="150"/><text class="t" x="320" y="166" text-anchor="middle">Kasador</text><text x="320" y="190" text-anchor="middle">KINGSTON BAND</text>'),
         g(1, '<circle class="bx" cx="620" cy="170" r="150"/><text class="t" x="680" y="166" text-anchor="middle">North Roast</text><text x="680" y="190" text-anchor="middle">KINGSTON ROASTER</text>'),
         g(2, f'<path class="bx o" d="{lens}"/><text class="w2" x="500" y="168" text-anchor="middle">CO-</text><text class="w2" x="500" y="186" text-anchor="middle">BRAND</text>')]
    boxes = [(40, 'Fan research'), (370, 'Profit share + exclusivity'), (700, 'Social activation')]
    s = ''
    for x, t in boxes:
        s += bx(x, 352, 260, 56, t)
    b.append(g(3, s))
    b.append(g(4, ln('M170 346C170 300 470 300 492 266', 's') + ln('M500 346V270', 'o s') + ln('M830 346C830 300 530 300 508 266', 's')))
    return svg('0 0 1000 420', ''.join(b), 'Diagram: Kasador and North Roast overlap in a co-brand, built on fan research, a profit-sharing and exclusivity framework, and a social activation plan.')


def dg_sandy():
    import math
    items = [(170, '$10K', 'RAISED'), (500, '10', 'VOLUNTEERS'), (830, '+25%', 'ENGAGEMENT')]
    b = []
    for i, (x, big, lab) in enumerate(items):
        r = 104
        b.append(g(i, f'<circle cx="{x}" cy="150" r="{r}" fill="none" stroke="#f3ede11f" stroke-width="10"/>'
                      f'<circle cx="{x}" cy="150" r="{r}" fill="none" stroke="#e85526" stroke-width="10" stroke-dasharray="2 14" stroke-linecap="round"/>'
                      f'<text class="big" x="{x}" y="160" text-anchor="middle">{big}</text><text x="{x}" y="190" text-anchor="middle">{lab}</text>'
                      f'<text class="k" x="{x}" y="{150 - r - 20}" text-anchor="middle">TARGET</text>'))
    s = ''
    for k, (x, t) in enumerate([(230, 'FACEBOOK'), (430, 'INSTAGRAM'), (630, 'TIKTOK')]):
        s += f'<rect class="bx" x="{x}" y="300" width="140" height="40" rx="20"/><text x="{x+70}" y="325" text-anchor="middle">{t}</text>'
    b.append(g(3, s))
    b.append(g(4, '<text x="500" y="374" text-anchor="middle">SPRING INTO ACTION · MAY 2026</text>'))
    return svg('0 0 1000 384', ''.join(b), 'Diagram: the three campaign targets, $10,000 raised, 10 volunteers and a 25% engagement lift, across Facebook, Instagram and TikTok.')


def dg_alchemist():
    b = [g(0, bx(60, 50, 300, 76, 'Brief', 'ONE GOAL PER CAMPAIGN')),
         g(1, bx(640, 50, 300, 76, 'Creators', 'INSTAGRAM · YOUTUBE')),
         g(2, bx(640, 274, 300, 76, 'Paid ads', 'META · GOOGLE')),
         g(3, bx(60, 274, 300, 76, 'Read-out', 'CTR · CPL · ROAS', 'o', 't w')),
         g(4, ln('M368 88H630', 's') + ln('M790 134V266', 's') + ln('M632 312H370', 's') + ln('M210 266V134', 'o s')),
         g(5, '<text x="500" y="205" text-anchor="middle">EVERY CAMPAIGN</text><text x="500" y="227" text-anchor="middle">GOES ROUND ONCE</text><text class="k" x="226" y="206">NEXT ROUND</text>')]
    return svg('0 0 1000 400', ''.join(b), 'Diagram: a loop from brief to creators on Instagram and YouTube, to paid ads on Meta and Google, to a read-out on CTR, CPL and ROAS, and back to the next brief.')


# ---------------------------------------------------------------- case data (all copy drafted from Joel's resume and project notes)
C = {}
C['aura-films'] = dict(
    name='Aura Films', kind='Live client', client='Aura Films · Kingston, Ontario',
    h1='A photo studio’s marketing, run on a <em>fixed budget.</em>',
    meta=[('Client', 'Aura Films, a photography studio serving Ontario'), ('Role', 'Marketing: social, ads and the website'), ('When', '2026, ongoing'), ('Tools', 'Meta Ads, Google Ads, Canva, CapCut, schema markup')],
    shot=('media/work/aura-gallery.webp', 'The Aura Films website gallery page, showing wedding photos', 1440, 900), url='itsaurafilms.com',
    cap='The live gallery page on itsaurafilms.com', link=('Visit the site ↗', 'https://itsaurafilms.com'),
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
    figs=[('img', 'media/work/aura-portraits.webp', 'The portraits page on the Aura Films website', 1440, 900, 'The portraits page'),
          ('img', 'media/work/aura-type.webp', 'The Aura Films home page headline, “Photographs”', 1440, 900, 'The home page')],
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
C['city-of-kingston'] = dict(
    name='City of Kingston', kind='UX research · College project', client='City of Kingston · St. Lawrence College project',
    h1='A grants “portal” that was really <em>three tools.</em>',
    meta=[('Client', 'City of Kingston, through my St. Lawrence College UX program'), ('Role', 'UX research and wireframes'), ('When', 'January to April 2026'), ('Tools', 'Interviews, focus groups, Miro, Figma')],
    shot=('media/work/city-of-kingston.webp', 'Illustration of a meeting table with a user journey map, sticky notes and a tablet wireframe', 1264, 848), url='case file · grants portal',
    cap='Illustration, not project material', link=None,
    nums=[(3, '', '', 'tools the process really ran on: Excel, email and Drive', True), (4, '', '', 'months of research and design, January to April 2026', False),
          (2, '', '', 'ways I listened: interviews and focus groups', False)],
    nnote='College project. No live results are claimed.',
    prob_h='Fix the portal, they said. But where was the portal <em>really?</em>',
    prob=['The brief was to improve how people apply for City grants. Before drawing a single screen, I wanted to see how an application actually moved from start to finish.',
          'Interviews and focus groups gave a clear answer: the process lived across three everyday tools. Excel, email and a shared Drive.'],
    built_h='Research first, <em>then</em> wireframes.',
    built='I turned what people told me into a journey map of the whole process, then sketched wireframes for a portal built around that journey.',
    cards=[('Interviews', 'One-on-one conversations about how applications are made, tracked and decided.'),
           ('Focus groups', 'Group sessions to check whether the pain points were shared or personal.'),
           ('Journey maps', 'Every step from first question to final answer, including the steps that happen in inboxes and spreadsheets.'),
           ('Wireframes', 'Low-fidelity screens in Figma for one place to apply, track and review.')],
    figs=[('dg', dg_city, 'Simplified from the research. The bottom row is the direction the wireframes explored, not a launched system.')],
    strip='INTERVIEWS ✳ FOCUS GROUPS ✳ JOURNEY MAPS ✳ WIREFRAMES ✳ ',
    quote='Map the whole journey, including the parts that happen in someone’s <em>inbox.</em>', qcap='The rule I worked by',
    hard_h='The real process was <em>invisible</em> on screen.', hard='Most of the work happened in places a portal redesign never looks:',
    hcards=[('Looking past the screen', 'The brief said portal. The research said process. I followed the process.'),
            ('Two sides to every form', 'A grant has the person applying and the person reviewing. A fix has to work for both.'),
            ('Respecting everyday tools', 'Excel, email and Drive are used for a reason. The point was to see what job each one was doing.'),
            ('A semester-sized scope', 'Four months is enough for research and wireframes, not a launch. I kept the deliverables honest to that.')],
    take_h='Before you redesign a form, find out <em>where the work happens.</em>',
    take=['Here it happened in Excel, email and Drive. A new portal has to take over those jobs one by one, or people will keep the old way running beside it.'],
    tbtn=('Read the note on grant forms', 'note-grant-forms.html', False),
    tags=['College project', 'UX research'],
)
C['sandy-pines'] = dict(
    name='Sandy Pines Wildlife', kind='Nonprofit campaign · College project', client='Sandy Pines Wildlife Centre · St. Lawrence College project',
    h1='<em>Spring Into Action:</em> one campaign, three platforms.',
    meta=[('Client', 'Sandy Pines Wildlife Centre, a wildlife charity in Napanee'), ('Role', 'Campaign planning and content'), ('When', 'May 2026'), ('Platforms', 'Facebook, Instagram, TikTok')],
    shot=('media/work/sandy-pines.webp', 'Illustration of a fox and a raccoon resting by a fence among spring wildflowers', 1600, 1073), url='case file · spring campaign',
    cap='Illustration, not campaign material', link=None,
    nums=[(10, '$', 'K', 'fundraising target', True), (10, '', '', 'volunteer sign-ups, target', False), (25, '', '%', 'engagement lift, target', False), (3, '', '', 'platforms: Facebook, Instagram and TikTok', False)],
    nnote='These are the targets the campaign was built around. College project, so no results are claimed.',
    prob_h='A wildlife centre runs on <em>two things:</em> donations and volunteers.',
    prob=['Sandy Pines rehabilitates injured and orphaned wildlife near Napanee. Spring is baby season, when wildlife centres get busiest, so a spring campaign had to ask for money and hands at the same time.',
          'The plan: one name for the whole season, a clear job for each platform, and targets we could check. $10,000 raised, 10 volunteers and a 25% lift in engagement.'],
    built_h='One name, three platforms, <em>one ask</em> per post.',
    built='Every piece of the campaign carried the same name and look, but each platform got the kind of post it rewards.',
    cards=[('The campaign idea', '“Spring Into Action” ties the season to the ask: spring is when the animals, and the centre, need the most help.'),
           ('A plan for each platform', 'Facebook, Instagram and TikTok each got posts shaped for how people use them.'),
           ('A clear ask', 'Each post asks for one thing: give, volunteer or share.'),
           ('Targets you can check', '$10,000, 10 volunteers and a 25% engagement lift, written down before launch.')],
    figs=[('dg', dg_sandy, 'Targets, not results. Written down before the campaign, so they can be checked after it.')],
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
    name='Kasador × North Roast', kind='Brand partnership · College project', client='Kasador × North Roast Coffee · St. Lawrence College project',
    h1='A Kingston band and a Kingston roaster, <em>one launch.</em>',
    meta=[('Client', 'Kasador, a Kingston rock band, and North Roast Coffee, a Kingston roaster'), ('Role', 'Partnership strategy and pitch'), ('When', '2025'), ('Work', 'Fan research, deal framework, pitch decks')],
    shot=('media/work/kasador.webp', 'Illustration of a coffee bag, a guitar and a vinyl record on a café counter', 1600, 1073), url='case file · co-brand',
    cap='Illustration, not project material', link=None,
    nums=[(2, '', '', 'Kingston brands, one shared story', False), (2, '', '', 'deal terms framed up front: profit sharing and exclusivity', True), (1, '', '', 'social activation plan to launch it', False)],
    nnote='College project. No sales results are claimed.',
    prob_h='Two local favourites. Could they share <em>one audience?</em>',
    prob=['Kasador is an indie rock band from Kingston. North Roast is a Kingston craft coffee roaster. The project asked whether a co-branded product could make sense for both, and how the deal would work.',
          'The question wasn’t only creative. A partnership needs fair money and clear rules, or it falls apart after launch.'],
    built_h='Research, a fair deal and a <em>launch plan.</em>',
    built='I started with the fans, then built the deal and the pitch around what both sides would get.',
    cards=[('Fan research', 'Who listens to Kasador, who buys North Roast, and where those two groups overlap.'),
           ('The co-brand concept', 'One product that carries both stories: the band’s sound and the roaster’s craft.'),
           ('Profit sharing', 'How money from the co-branded product is split, agreed before anything launches.'),
           ('Exclusivity', 'What each brand can and can’t do with other partners while the deal runs.'),
           ('Pitch decks', 'Decks that show each side what they get, in language they’d use themselves.'),
           ('Social activation', 'A launch plan for both brands’ channels, so the news reaches both audiences at once.')],
    figs=[('dg', dg_kasador, 'How the partnership fits together, simplified.')],
    strip='KASADOR ✳ NORTH ROAST ✳ FAN RESEARCH ✳ PROFIT SHARING ✳ EXCLUSIVITY ✳ PITCH DECKS ✳ ',
    quote='A partnership pitch works when both sides can see exactly what they <em>get.</em>', qcap='The rule I worked by',
    hard_h='Fair money, clear rules, <em>one voice.</em>', hard='The creative part was easy to love. The hard part was making it fair:',
    hcards=[('Fair money', 'Profit sharing has to feel fair to a band and to a business, which measure value differently.'),
            ('Exclusivity without lock-in', 'Enough exclusivity to protect the launch, not so much that it blocks either brand.'),
            ('Two voices, one campaign', 'A rock band and a coffee roaster sound different. The launch had to sound like both.'),
            ('Proof before the pitch', 'Fan research came first, so the pitch could lead with evidence instead of enthusiasm.')],
    take_h='The best partnerships are <em>written down</em> before they’re announced.',
    take=['Fans, money and rules, in that order. Get those right and the creative work has something solid to stand on.'],
    tbtn=('See the partnerships skill', 'service-brand-partnerships.html', False),
    tags=['College project', 'Partnership'],
)
C['kingston-transit'] = dict(
    name='Kingston Transit', kind='Information architecture · College project', client='Kingston Transit · St. Lawrence College project',
    h1='A transit website, re-sorted around <em>what riders do.</em>',
    meta=[('Client', 'Kingston Transit, through my St. Lawrence College UX program'), ('Role', 'Information architecture and user flows'), ('When', '2025–26 UX program'), ('Work', 'IA review, task analysis, user flows, site map')],
    shot=('media/work/kingston-transit.webp', 'Illustration of a laptop showing a transit map, a notebook of user flows and a bus outside the window', 1264, 848), url='case file · site map',
    cap='Illustration, not project material', link=None,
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
C['alchemist'] = dict(
    name='Alchemist Marketing', kind='Agency role · Mumbai', client='Alchemist Marketing Solutions · Mumbai',
    h1='Influencer campaigns that had to answer to <em>three numbers.</em>',
    meta=[('Agency', 'Alchemist Marketing Solutions, Mumbai'), ('Role', 'Digital marketing associate'), ('When', '2023 to 2024'), ('Tools', 'Meta Ads, Google Ads, Instagram, YouTube')],
    shot=('media/work/alchemist.webp', 'Illustration of a home desk with a ring light and a laptop, looking out at a sea bridge in Mumbai', 1600, 1073), url='case file · agency work',
    cap='Illustration, not client material', link=None,
    nums=[(2, '', '', 'creator platforms: Instagram and YouTube', False), (2, '', '', 'ad platforms: Meta and Google', False), (3, '', '', 'numbers every campaign answered to: CTR, CPL and ROAS', True)],
    nnote='Agency role. Client names and figures aren’t shared here.',
    prob_h='Clients wanted reach from creators and <em>proof</em> from the ads.',
    prob=['At Alchemist I worked on campaigns for agency clients: influencer work on Instagram and YouTube, alongside paid ads on Meta and Google.',
          'Reach on its own wasn’t enough. Every campaign had to show what it did, in numbers a client could act on.'],
    built_h='Campaigns, decks and reports that <em>told one story.</em>',
    built='My job sat between the creative and the numbers: planning the work, pitching it, and reporting what it did.',
    cards=[('Influencer campaigns', 'Creator partnerships on Instagram and YouTube, each planned around one clear goal.'),
           ('Paid ads', 'Meta and Google campaigns tracked on click-through rate, cost per lead and return on ad spend.'),
           ('Pitch decks', 'Decks and presentations that won the work and set expectations early.'),
           ('Competitor reports', 'Research on what competitors were doing, so plans started from the market, not a guess.'),
           ('Campaign tracking', 'CTR, CPL and ROAS followed through each campaign, not checked once at the end.'),
           ('Client follow-through', 'Clear, regular updates that helped keep clients coming back.')],
    figs=[('dg', dg_alchemist, 'How the work fitted together, simplified.')],
    strip='INSTAGRAM ✳ YOUTUBE ✳ META ADS ✳ GOOGLE ADS ✳ CTR ✳ CPL ✳ ROAS ✳ ',
    quote='Reach is nice. A number you can act on is <em>better.</em>', qcap='The rule I worked by',
    hard_h='Making creative work <em>add up.</em>', hard='Agency work moves fast. These were the habits that kept it honest:',
    hcards=[('Creators aren’t ad slots', 'Influencer content works when it sounds like the creator, so briefs set goals, not scripts.'),
            ('One goal, two kinds of media', 'Creator posts and paid ads were planned together, not as separate projects.'),
            ('Reports people read', 'Three numbers explained in plain words beat a dashboard nobody opens.'),
            ('Pitch with evidence', 'Competitor research kept the pitch about the client’s market, not about the agency.')],
    take_h='Pick the numbers <em>before</em> the campaign starts.',
    take=['CTR, CPL and ROAS aren’t magic. They make everyone agree on what success means before money is spent. I still work that way.'],
    tbtn=('See the ads & local skill', 'service-ads-local.html', False),
    tags=['Agency', 'Influencer', 'Paid'],
)

# work archive files (9)
FILES = [
    dict(t='Aura Films · Website & search', d='A fast site with seasonal pages that close themselves, booking forms that reach the inbox, and search basics done right.', kind='studio', img=('media/work/aura-type.webp', 1440, 900), href='case-aura-films.html', tags=[('Live client', 'live'), ('Website', '')]),
    dict(t='Aura Films · Gallery & booking', d='A 128-photo gallery sorted by kind of shoot, so couples and families see their own day before they book.', kind='studio', img=('media/work/aura-gallery.webp', 1440, 900), href='case-aura-films.html', tags=[('Live client', 'live'), ('UX', '')]),
    dict(t='Aura Films · Ads, posters & reels', d='Meta and Google campaigns under one hard cap, with seasonal posters and silent reels made from the studio’s own photos.', kind='studio', ph=('Ads', 'Live client · Ads'), href='case-aura-films.html', tags=[('Live client', 'live'), ('Ads', '')]),
    dict(t='City of Kingston · Grants portal', d='Interviews, focus groups and journey maps for a grants process that really ran on Excel, email and Drive.', kind='civic', img=('media/work/city-of-kingston.webp', 1264, 848), href='case-city-of-kingston.html', tags=[('College project', ''), ('UX research', '')]),
    dict(t='Kingston Transit · Site map', d='An IA review, a task analysis, new user flows and a site map built around what riders come to do.', kind='civic', img=('media/work/kingston-transit.webp', 1264, 848), href='case-kingston-transit.html', tags=[('College project', ''), ('IA', '')]),
    dict(t='Kasador × North Roast', d='A co-brand pitch for a Kingston band and a Kingston roaster, with fan research and a fair deal framework.', kind='food', img=('media/work/kasador.webp', 1600, 1073), href='case-kasador.html', tags=[('College project', ''), ('Partnership', '')]),
    dict(t='Sandy Pines · Spring Into Action', d='A three-platform spring campaign for a wildlife charity, built around a $10,000 fundraising target.', kind='nonprofit', img=('media/work/sandy-pines.webp', 1600, 1073), href='case-sandy-pines.html', tags=[('College project', ''), ('Campaign', '')]),
    dict(t='Alchemist Marketing · Mumbai', d='Influencer campaigns on Instagram and YouTube, with Meta and Google ads tracked on CTR, CPL and ROAS.', kind='agency', img=('media/work/alchemist.webp', 1600, 1073), href='case-alchemist.html', tags=[('Agency', ''), ('Paid & influencer', '')]),
    dict(t='Church media · Thumbnails & posters', d='Video thumbnails and event posters for church media, designed to read at a glance on a phone.', kind='faith', ph=('Ch', 'Freelance · Design'), href=None, tags=[('Freelance', ''), ('Design', '')]),
]
KINDS = [('all', 'All files'), ('studio', 'Creative studios'), ('civic', 'Civic & transit'), ('food', 'Food & drink'), ('nonprofit', 'Nonprofits'), ('agency', 'Agencies'), ('faith', 'Faith & community')]


def tagpills(tags):
    return ''.join(f'<span class="tagpill{" " + c if c else ""}">{E(t)}</span>' for t, c in tags)


def build_work():
    chips = ''.join(f'<button type="button" data-kind="{k}" aria-pressed="{"true" if k == "all" else "false"}"><span class="n">{i+1:02d}</span>{E(lab)}'
                    f'<span class="c">{len(FILES) if k == "all" else sum(f["kind"] == k for f in FILES)}</span></button>' for i, (k, lab) in enumerate(KINDS))
    cards = []
    for i, f in enumerate(FILES):
        if 'img' in f:
            src, w, h = f['img']
            shot = f'<span class="wa-shot sk">{img(src, "", w, h)}</span>'
        else:
            shot = f'<span class="wa-shot"><span class="wa-ph" aria-hidden="true">{E(f["ph"][0])}<b>{E(f["ph"][1])}</b></span></span>'
        inner = f'{shot}<span class="wa-b"><span class="wa-t">{E(f["t"])}</span><span class="wa-d">{E(f["d"])}</span><span class="wa-meta">{tagpills(f["tags"])}</span></span>'
        card = f'<a class="wa-card" href="{f["href"]}">{inner}</a>' if f['href'] else f'<div class="wa-card">{inner}</div>'
        cards.append(f'<li class="wa-item" data-kind="{f["kind"]}" data-rv style="transition-delay:{(i % 5) * 70}ms">{card}</li>')
    dd = []
    for i, (slug, short) in enumerate(CASES):
        c = C[slug]
        src, alt, w, h = c['shot']
        dd.append(f'<li data-rv style="transition-delay:{(i % 3) * 90}ms"><a class="dd-card" href="case-{slug}.html">{sk(src, "", w, h)}<span class="dd-b"><span class="dd-tag">{E(c["kind"])}</span>'
                  f'<span class="dd-name">{E(c["name"])}</span><p>{strip_em(c["h1"])}</p><span class="dd-go">Read the case study →</span></span></a></li>')
    live = sum(1 for f in FILES if any(t == 'Live client' for t, _ in f['tags']))
    college = sum(1 for f in FILES if any(t == 'College project' for t, _ in f['tags']))
    body = f'''<section class="pf" data-theme="dark" aria-labelledby="pf-h"><div class="pf-hero">{eb("The archive")}
<div class="pf-row"><h1 class="pf-h1" id="pf-h" data-split>{len(FILES)} files. <em>Take your pick.</em></h1>
<div class="pf-r" data-rv><p>Live client work, college projects and an agency role, filed by the kind of organisation they were for.</p>
<ul class="pf-stats"><li><b>{len(FILES)}</b>Files</li><li><b>{live}</b>Live client</li><li><b>{college}</b>College</li></ul></div></div>
<p class="pf-note" data-rv>College projects are marked <span class="tagpill">College project</span> and illustrations say so in their captions. Nothing here is passed off as paid client work.</p></div></section>
<section class="wa" data-theme="dark" aria-label="All work"><div class="wa-folder">
<div class="wa-chips" role="group" aria-label="Filter by kind of organisation">{"".join(chips)}</div>
<div class="wa-sheet" data-theme="light"><div class="wa-tools"><div class="wa-tools-l"><span><b data-wa-count>{len(FILES)}</b> files</span><span>Updated Dec 2026</span></div>
<div class="wa-tools-r"><div class="wa-search"><button type="button" aria-expanded="false" aria-label="Search the files">{SEARCH}</button><input type="search" placeholder="Search files" aria-label="Search files" autocomplete="off"></div>
<button class="wa-toggle" type="button" role="switch" aria-checked="false" aria-label="Show as a list"><i aria-hidden="true"></i><span>Grid</span><span>List</span></button></div></div>
<ul class="wa-grid">{"".join(cards)}</ul><p class="wa-empty" hidden>Nothing matches that yet. Try another word or tab.</p></div></div></section>
<section class="dd" data-theme="dark" aria-labelledby="dd-h"><div class="dd-in">{eb("Deep dives")}<h2 class="h-l dd-h2" id="dd-h" data-split>Read how it <em>actually</em> went.</h2>
<ul class="dd-grid">{"".join(dd)}</ul></div></section>'''
    return page('portfolio.html', 'Portfolio · Joel Varghese', 'Live client work, college projects and an agency role: ads, UX research, partnerships and campaigns.', body)


def strip_em(s):
    return s.replace('<em>', '').replace('</em>', '')


def case_page(slug):
    c = C[slug]
    i = [s for s, _ in CASES].index(slug)
    nslug, nname = CASES[(i + 1) % len(CASES)]
    meta = ''.join(f'<div><dt>{E(k)}</dt><dd>{E(v)}</dd></div>' for k, v in c['meta'])
    src, alt, w, h = c['shot']
    link = f'<a href="{c["link"][1]}" target="_blank" rel="noopener">{c["link"][0]}</a>' if c['link'] else ''
    nums = ''.join(f'<li{" class=\"o\"" if o else ""}><b data-count="{v}"{f" data-pre=\"{pre}\"" if pre else ""}{f" data-suf=\"{suf}\"" if suf else ""}>{pre}{v}{suf}</b><small>{E(lab)}</small></li>'
                   for v, pre, suf, lab, o in c['nums'])
    ps = lambda arr: ''.join(f'<p>{p}</p>' for p in arr)
    cards = ''.join(f'<article class="cs-card"><i>{k+1:02d}</i><h3>{E(t)}</h3><p>{E(d)}</p></article>' for k, (t, d) in enumerate(c['cards']))
    four = ' four' if len(c['cards']) == 4 else ''
    figs = []
    for f in c['figs']:
        if f[0] == 'img':
            _, fsrc, falt, fw, fh, fcap = f
            figs.append(f'<figure data-rv>{sk(fsrc, falt, fw, fh)}</figure>')
        else:
            _, fn, fcap = f
            figs.append(f'<figure class="dgf wide" data-rv>{fn()}<figcaption>{E(fcap)}</figcaption></figure>')
    hcards = ''.join(f'<article class="cs-card"><i>{k+1:02d}</i><h3>{E(t)}</h3><p>{E(d)}</p></article>' for k, (t, d) in enumerate(c['hcards']))
    tl, th, ext = c['tbtn']
    tb = f'<a class="btn btn-ghost" href="{th}"{" target=\"_blank\" rel=\"noopener\"" if ext else ""}><span class="lbl">{E(tl)}</span></a>'
    body = f'''<header class="cs-head" data-theme="light"><div class="cs-top"><p class="eb" data-rv><i aria-hidden="true"></i>Case study — {E(c["kind"])}</p><a class="cs-back" href="portfolio.html">← All work</a></div>
<p class="cs-client" data-rv>{E(c["client"])}</p><h1 class="cs-h1" data-split>{c["h1"]}</h1><dl class="cs-meta" data-rv>{meta}</dl></header>
<section class="cs-shot" data-theme="light" aria-label="Project view"><div class="cs-win"><div class="cs-win-bar" aria-hidden="true"><i></i><i></i><i></i><span>{E(c["url"])}</span></div>{sk(src, alt, w, h, lazy=False)}</div>
<p class="cs-cap"><span>{E(c["cap"])}</span>{link}</p></section>
<section class="cs-nums dark" data-theme="dark" aria-label="Key numbers"><div class="cs-nums-in">{eb("By the numbers")}<ul style="--n:{len(c["nums"])}">{nums}</ul><p class="cs-nums-note">{E(c["nnote"])}</p></div></section>
<section class="cs-ch" data-theme="light"><div class="cs-ch-in">{eb("01 — The problem")}<div class="duo"><h2 class="h-m" data-split>{c["prob_h"]}</h2><div class="body" data-rv>{ps(c["prob"])}</div></div></div></section>
<section class="cs-ch dark" data-theme="dark"><div class="cs-ch-in">{eb("02 — What I built")}<div class="duo"><h2 class="h-m" data-split>{c["built_h"]}</h2><div class="body" data-rv><p>{c["built"]}</p></div></div>
<div class="cs-cards{four}" data-rv>{cards}</div><div class="cs-figs">{"".join(figs)}</div><p class="cs-strip" aria-hidden="true"><span class="mq" style="--dur:46s"><span>{c["strip"] * 3}</span><span>{c["strip"] * 3}</span></span></p></div></section>
<section class="cs-quote" data-theme="light"><q data-split>{c["quote"]}</q><p data-rv>{E(c["qcap"])}</p></section>
<section class="cs-ch cs-light" data-theme="light"><div class="cs-ch-in">{eb("03 — The hard part")}<div class="duo"><h2 class="h-m" data-split>{c["hard_h"]}</h2><div class="body" data-rv><p>{c["hard"]}</p></div></div>
<div class="cs-cards four" data-rv>{hcards}</div></div></section>
<section class="cs-ch cs-paper cs-take" data-theme="light"><div class="cs-ch-in">{eb("04 — The takeaway")}<div class="duo"><h2 class="h-m" data-split>{c["take_h"]}</h2><div class="body" data-rv>{ps(c["take"])}{tb}</div></div></div></section>
<a class="cs-next" href="case-{nslug}.html" data-theme="dark"><span class="cs-next-in"><span><small>More work →</small><b>{E(nname)} <em>next.</em></b></span><span class="go">{ARROW_UR}</span></span></a>'''
    return page(f'case-{slug}.html', f'{c["name"]} · Case study · Joel Varghese', strip_em(c['h1']), body)


def build_cases():
    return {f'case-{slug}.html': case_page(slug) for slug, _ in CASES}
