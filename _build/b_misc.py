"""About (Kingston scene that draws itself), Insights + three notes, Contact, Terms, Privacy."""
import re
from b_core import E, eb, img, sk, page, mark, wordmark, room, EMAIL, PHONE, TEL, LINKEDIN, ARROW, head, nav, menu, modal, LOADER_JS

# ---------------------------------------------------------------- notes
NOTES = [
    # Researched notes (December 2026). Every figure and rule below was checked against the source in the note's 'src' list.
    dict(slug='kingston-on-screen', k='kingston', chip='Kingston', ph='Ki', img='media/insights/kingston-on-screen.webp',
         title='Kingston is having a <em>film moment.</em>',
         ex='A Muhammad Ali series at the old penitentiary, Netflix on the streets and 34 productions in one year. Here’s what’s going on, and what it means for the rest of us.',
         lede='A Muhammad Ali series at the old penitentiary, Netflix on the streets and 34 productions in one year. Here’s what’s going on, and what local businesses can do with it.',
         alt='Kip the robot filming a street of limestone buildings at dusk',
         body=[('h2', 'You’ve probably seen the trucks'),
               ('p', 'Tourism Kingston’s 2025 annual report counts 34 productions in the city that year. Six of them were big ones that stayed longer than a week. Together they brought $10.4 million in economic impact and 248 hires of local vendors and crew.'),
               ('h2', 'What was filmed here'),
               ('p', 'Visit Kingston’s 2025 recap reads like a streaming menu:'),
               ('ul', ['The Greatest, an Amazon series about Muhammad Ali, filmed at the Kingston Penitentiary.', 'I Will Find You, a Netflix mini-series.', 'Devil in Disguise: John Wayne Gacy, a mini-series for Peacock.', 'The Amazing Race Canada, for CTV.', 'Burps, Butts and Bones, a children’s show for TVO.']),
               ('h2', 'Why Kingston'),
               ('p', 'Limestone streets, a waterfront and a real, empty prison are hard to build on a set. The city also sits between Toronto, Ottawa and Montréal. And there’s a film office that helps crews find places and get permits.'),
               ('h2', 'What’s being built'),
               ('ul', ['A $20 million film studio with two large soundstages, announced in late 2024 for the east end.', 'Limestone Animations, an animation studio that’s making Kingston its home. YGK News reported that the City’s support includes free space and up to $250,000 toward start-up costs.', 'A plan from Kingston Economic Development to grow film work in mid-sized cities. It points to Victoria, B.C., which went from $3 million a year in production in 2014 to more than $50 million.']),
               ('p', 'One caution: I couldn’t confirm that the east-end studio has opened, so treat it as a plan for now.'),
               ('h2', 'What a small business can do with it'),
               ('ul', ['Show your street. A short clip of a place people just saw on screen is an easy, honest post.', 'Get on the list. Crews need food, rooms, printing, flowers and storage. Ask the film office how local vendors are found.', 'Think like a location. Good light, a tidy shopfront and a few clear photos on your website help more than film crews.', 'Be careful with names. Talk about the place, not the show’s logo or its actors, unless you have permission.']),
               ('note', 'Researched in December 2026 from the sources below.'),
               ('src', [('Tourism Kingston: 2025 annual report', 'https://www.visitkingston.ca/media/images/2025-AnnualReport.pdf'),
                        ('Visit Kingston: 2025 recap, productions in Kingston', 'https://www.visitkingston.ca/stories/2025-productions-in-kingston'),
                        ('Global News: Kingston aims to become a film industry hub with $20M studio project', 'https://globalnews.ca/news/10903316/kingston-film-industry-hub-studio-project'),
                        ('YGK News: New studio ready to turn Kingston into hub for animation', 'https://ygknews.ca/?p=75161'),
                        ('Kingston Economic Development: Mid-sized cities and Ontario’s film industry (July 2025)', 'https://www.investkingston.ca/new-report-details-how-mid-sized-cities-like-kingston-are-key-to-future-proofing-ontarios-film-and-television-industry/')])]),
    dict(slug='kingston-visitors', k='kingston', chip='Kingston', ph='Ki', img='media/insights/kingston-visitors.webp',
         title='Millions visit Kingston. <em>Be ready</em> for them.',
         ex='Close to 2.8 million people came in 2025 and spent more than half a billion dollars. A few simple habits help a local business get noticed by them.',
         lede='Close to 2.8 million people came in 2025 and spent more than half a billion dollars. Here’s who they are, and a few simple habits that help a local business get noticed.',
         alt='Kip the robot with a map and a small suitcase on the Kingston waterfront, City Hall behind',
         body=[('h2', 'The size of it'),
               ('p', 'Tourism Kingston’s 2025 annual report counts 2.8 million visitors who spent $566 million. Its website gives slightly lower figures for the same year: 2.65 million visitors and $538.9 million. Either way, it’s a lot of people for a city this size.'),
               ('h2', 'Who’s coming'),
               ('ul', ['46% stayed at least one night, according to the annual report. That’s dinner, breakfast and a second day to fill.', 'More than 14.5 million Canadians live within a three-hour drive, so many trips are planned late and close to home.', 'Sports bring crowds of their own. The report puts sport tourism at $44.8 million in 2025, with events like the Little League Canadian Championships.']),
               ('h2', 'What visitors need from you'),
               ('ul', ['Hours they can trust, holidays included, in the same words everywhere you list them.', 'One photo of the front door, so they know they’ve found it.', 'A short answer to “is it worth the walk?” Say what you’re known for in one sentence.', 'Parking, washrooms and whether kids are welcome. It isn’t glamorous, but it’s what people ask.']),
               ('h2', 'Three posts worth making'),
               ('ul', ['An honest afternoon: your place plus two neighbours you like, in walking order.', 'A rainy-day version of the same thing.', 'A “just off the ferry” or “just off the train” post, with how long it takes to reach you.']),
               ('h2', 'Plan around the calendar'),
               ('p', 'Move-in weekend, tournaments, festivals and the first warm Saturday all bring different people. Write the big dates down in January, then make one post for each, two weeks ahead.'),
               ('note', 'Researched in December 2026. The two sets of 2025 figures both come from Tourism Kingston. The tips are mine.'),
               ('src', [('Tourism Kingston: 2025 annual report', 'https://www.visitkingston.ca/media/images/2025-AnnualReport.pdf'),
                        ('Visit Kingston: The impact of tourism in Kingston', 'https://www.visitkingston.ca/about/the-impact-of-tourism-in-kingston/')])]),
    dict(slug='reels-people-share', k='social', chip='Social', ph='So', img='media/insights/reels-people-share.webp',
         title='Make reels people <em>watch</em> and share.',
         ex='Meta publishes how Instagram ranks Reels. Read closely, it points to two habits that matter more than posting every day.',
         lede='Meta publishes how Instagram ranks Reels. Read closely, it points to two habits that matter more than posting every day.',
         alt='Clay-style scene of a phone on a small tripod filming a pastry and a coffee on a bakery counter',
         body=[('h2', 'Instagram tells you what it predicts'),
               ('p', 'Meta’s Transparency Center explains how Instagram decides which reels show up in Reels, and in what order. It gathers reels from accounts you follow and reels similar to ones you’ve recently engaged with, then ranks them using predictions about what you’ll do. Among them, in Meta’s words, how likely you are to:'),
               ('ul', ['watch less than three seconds of a reel;', 'watch more of a reel than 95% of users who watched reels of the same length;', 'share a reel off of Instagram, or reshare it;', 'comment on a reel, or follow its author.']),
               ('p', 'Two of those are about attention. Two are about people passing it on. That’s your brief.'),
               ('h2', 'Habit one: earn the first three seconds'),
               ('p', 'Quick skips are one of the things the system tries to predict, so open on the most interesting moment, not a logo or a slow pan. For a café, that’s the pour, not the storefront. For a salon, it’s the reveal, not the chair.'),
               ('ul', ['Show the payoff, or a glimpse of it, in the first second.', 'Add on-screen text so the reel still works with the sound off.', 'Cut every second that doesn’t move the idea forward. Meta compares your watch time with people who watched reels of the same length, so a tight edit matters more than a short one.']),
               ('h2', 'Habit two: make something worth sharing'),
               ('p', 'Sharing shows up twice in Meta’s list. Before you post, ask who a viewer would send this to, and why. Useful, funny or very local usually wins:'),
               ('ul', ['A 20-second tip a customer would forward to a friend.', 'A behind-the-scenes moment that shows the care in the work.', 'Something only Kingston people would get, like the first patio day downtown or the summer ferry line.']),
               ('h2', 'Measure the right things'),
               ('p', 'Likes aren’t on Meta’s list of predictions, so don’t judge a reel by likes alone. In Instagram’s insights, look at shares and watch time for each reel. When one gets shared, make another like it. And pick a schedule you can keep. Every rushed reel is a quick skip waiting to happen, so three good ones a week are worth more than seven thrown together.'),
               ('note', 'Based on Meta’s published explanation of Instagram Reels ranking, updated November 2025 and read in December 2026. Meta can change its systems at any time.'),
               ('src', [('Meta Transparency Center: Instagram Reels Chaining', 'https://transparency.meta.com/features/explaining-ranking/ig-reels-chaining/'),
                        ('Meta Transparency Center: Our approach to explaining ranking', 'https://transparency.meta.com/features/explaining-ranking/')])]),
    dict(slug='local-creators-canada', k='social', chip='Creators', ph='Cr', img='media/insights/local-creators-canada.webp',
         title='Working with local creators, the <em>Canadian</em> way.',
         ex='A free product counts, and #collab doesn’t cut it. What Canada’s Competition Bureau and Ad Standards expect when a small business works with creators.',
         lede='A free product counts, and #collab doesn’t cut it. What Canadian rules expect when a small business works with creators.',
         alt='Clay-style scene of a phone on a shop counter filming a candle, with a small #ad tag on screen and a handwritten brief beside it',
         body=[('h2', 'Small creators, same rules'),
               ('p', 'For a Kingston shop or studio, a creator with a few thousand local followers is often a better fit than a big name. The rules are the same either way, and they’re stricter than many people assume.'),
               ('h2', 'What counts as a material connection'),
               ('p', 'Canada’s Competition Bureau says its deceptive marketing rules apply to anyone promoting a product, service or business interest, and that creators should disclose all material connections with the business. Its examples include:'),
               ('ul', ['payment in money or commissions;', 'free products or services;', 'discounts;', 'free trips or tickets to events;', 'a personal or family relationship.']),
               ('p', 'So a free meal, a gifted product or a discount all count. Ad Standards, the advertising industry’s self-regulatory body, adds that the responsibility is shared between the brand, the creator and any agency or PR firm involved.'),
               ('h2', 'How to disclose clearly'),
               ('p', 'The Bureau says disclosures should be prominent, visible on all devices without tapping to expand the post, made on each platform, and written in plain language. Tagging the brand or posting a discount code is unlikely to be enough. Ad Standards’ Fall 2025 guidelines get more specific:'),
               ('ul', ['#ad, used on its own, is the gold standard. #sponsored, #Gifted and #InvitedGuest are also widely accepted, where they fit.', 'Vague tags like #collab, #partner, #spon, #PR or #promo don’t make the connection clear.', 'A disclosure buried in a long list of hashtags isn’t clear either.', 'For video, the disclosure belongs in the video itself, not only in the caption: near the start, said out loud, shown on screen, or both.', 'Use the platform’s paid partnership label where it exists, and check that it shows on every device.']),
               ('h2', 'A simple brief for a local collab'),
               ('ul', ['What the creator gets, whether product, payment or both, in writing.', 'What you’re hoping for, such as one reel or a few stories, and the one thing to show.', 'The disclosure you’ll both use, like #ad plus the paid partnership label.', 'Whether you can reuse the content on your own channels, and for how long.', 'One number to judge it by, such as bookings through a unique link or code.']),
               ('p', 'Keep the brief short and leave the creative to the creator. People follow them for their voice, not yours.'),
               ('note', 'General information, not legal advice. Researched in December 2026: the Competition Bureau page was last modified in January 2022, and the Ad Standards guidelines are the Fall 2025 update.'),
               ('src', [('Competition Bureau Canada: Influencer marketing and the Competition Act', 'https://competition-bureau.canada.ca/deceptive-marketing-practices/types-deceptive-marketing-practices/influencer-marketing-and-competition-act'),
                        ('Ad Standards: Influencer Marketing Disclosure Guidelines, Update Fall 2025 (PDF)', 'https://adstandards.ca/wp-content/uploads/Ad-Standards-Influencer-Marketing-Disclosure-Guidelines-2025-10-08.pdf'),
                        ('Ad Standards: Influencer marketing program', 'https://adstandards.ca/programs/influencer-marketing/')])]),
    dict(slug='grant-forms', k='ux', chip='UX', ph='Ux', img='media/insights/grants-portal-ux.webp',
         title='Grant forms fail at the <em>handoff,</em> not the form.',
         ex='What a semester of research on a grants process taught me: the problems lived between the tools, not inside the form.',
         lede='A semester of UX research on a city grants process, and the one finding that changed how I think about forms.',
         alt='Clay-style scene of wireframes, sticky notes and a laptop on a wooden desk',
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
    dict(slug='ai-in-marketing', k='ai', chip='AI', ph='Ai', img='media/insights/ai-in-marketing.webp',
         title='What marketers are <em>really</em> using AI for.',
         ex='The biggest use isn’t replacing writers. It’s keeping up with how much personal content people now expect.',
         lede='The biggest use isn’t replacing writers. It’s keeping up with how much personal content people now expect.',
         alt='A hand stacking wooden blocks with small marketing icons beside Kip the robot at a desk',
         body=[('h2', 'The problem AI is being asked to solve'),
               ('p', 'Salesforce surveyed 4,450 marketing decision makers between October 8 and November 17, 2025, for its State of Marketing report. 83% said customers now expect two-way conversations with brands, and 69% said they struggle to respond promptly.'),
               ('p', 'There’s a content gap too. 78% said they need more personalized content than they can produce, and 75% are turning to AI to close it. Personalizing content was the most common way they use AI.'),
               ('h2', 'What gets in the way'),
               ('p', 'Almost everyone in the survey, 98%, runs into barriers to personalization, and most of those are about data. A tool can’t write to the right person if nobody knows who that person is.'),
               ('h2', 'Where I’d start'),
               ('ul', ['Pick one job that repeats every week, such as turning a single post into versions for email, Instagram and the website.', 'Write down the brand’s voice in half a page: words it uses, words it avoids, and two good examples.', 'Let AI draft, then have a person check the facts and the tone.', 'Keep the versions people reply to, and use them as the next examples.']),
               ('h2', 'What stays human'),
               ('p', 'Choosing what to say, checking that it’s true, and noticing when something sounds off. AI makes more drafts. It doesn’t decide which one is right.'),
               ('note', 'The survey is Salesforce’s own, and Salesforce sells marketing and AI software. Read the figures with that in mind.'),
               ('src', [('Salesforce: State of Marketing, Tenth Edition', 'https://www.salesforce.com/news/stories/state-of-marketing-2026/')])]),
    dict(slug='nonprofit-month', k='content', chip='Content', ph='Co', img='media/insights/nonprofit-content-month.webp',
         title='Planning a month of <em>nonprofit</em> content.',
         ex='One name, one ask per post and targets you can check: a simple way to plan a month that asks for help without guilt.',
         lede='One name, one ask per post and targets you can check: a simple way to plan a month of posts for a cause.',
         alt='Clay-style scene of a colourful content calendar pinned to a corkboard, with animal photos on it',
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
    t = ' '.join((x if isinstance(x, str) else ' '.join(x)) for k, x in n['body'] if k != 'src')
    return len(re.findall(r"\w+", t))


for _n in NOTES:
    _n['rt'] = max(2, round(_words(_n) / 200))

KCHIPS = [('all', 'All'), ('kingston', 'Kingston'), ('social', 'Social'), ('content', 'Content'), ('ai', 'AI'), ('ux', 'UX')]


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
<p class="lede" data-rv>Short, useful write-ups on marketing, design and AI. The sources are linked, so you can check them.</p>
<div class="in-bar" role="group" aria-label="Filter notes">{chips}</div><p class="in-count">Showing <span data-in-count>{len(NOTES)}</span> of {len(NOTES)} notes</p></section>
<section class="in-wrap" data-theme="light" aria-label="Notes">{lead_html}<div class="in-grid">{cards}</div><p class="in-foot">That’s every note so far ✳ More on the way</p></section>'''
    return page('insights.html', 'Insights · Joel Varghese', 'Notes on Kingston, AI in marketing, Instagram, working with creators and UX, with sources.', body)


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
        elif kind == 'src':
            parts.append('<section class="ar-src" aria-labelledby="ar-src-h"><h2 id="ar-src-h">Sources</h2><ol>'
                         + ''.join(f'<li><a href="{u}" target="_blank" rel="noopener">{E(t)}</a></li>' for t, u in x) + '</ol></section>')
    i = NOTES.index(n)
    nxt = NOTES[(i + 1) % len(NOTES)]
    plain = n['title'].replace('<em>', '').replace('</em>', '')
    body = f'''<header class="ar-head" data-theme="light"><a class="ar-back" href="insights.html" data-rv>← All insights</a>
<h1 data-split>{n["title"]}</h1><p class="lede" data-rv>{E(n["lede"])}</p><div data-rv><p class="in-meta"><span class="k">{n["chip"]}</span><span>Dec 2026</span></p>{byline(n["rt"])}</div></header>
<figure class="ar-fig" data-rv>{sk(n["img"], n["alt"], 1200, 800, lazy=False)}<figcaption>Illustration</figcaption></figure>
<article class="ar-body">{"".join(parts)}<div class="ar-end"><a class="arrow-link" href="insights.html">← All notes</a><a class="arrow-link" href="note-{nxt["slug"]}.html">Next: {nxt["title"].replace("<em>", "").replace("</em>", "")} →</a></div></article>'''
    return page(f'note-{n["slug"]}.html', f'{plain} · Joel Varghese', n['lede'], body)


# ---------------------------------------------------------------- about
# Where I've been: oldest first, grouped by city. (when, where, what, link, status)
ROUTE = [('Mumbai, India', [
            ('2023 to 2024', 'Alchemist Marketing and Talent Solutions', 'Project Associate: sponsorship decks, brand pitches and influencer campaigns', 'case-alchemist.html', '')]),
         ('Kingston, Ontario', [
            ('2025 to now', 'Donald Gordon Hotel', 'Front desk concierge: check-ins, guest questions and quick fixes', '', 'Now'),
            ('2025 to 2026', 'St. Lawrence College', 'Lead UX researcher on a grants portal project with the City of Kingston', 'case-city-of-kingston.html', '')])]
CERTS = [('Hootsuite', 'Platform Certification', 'Jan 2025', 'media/certs/hootsuite-platform.pdf'),
         ('Hootsuite', 'Social Media Marketing Certification', 'Jan 2025', 'media/certs/hootsuite-social.pdf'),
         ('LinkedIn Learning', 'Five Digital Marketing Strategies to Drive Conversions', 'Feb 2025', 'media/certs/digital-marketing.pdf'),
         ('LinkedIn Learning', 'Advertising on Facebook', 'Jan 2025', 'media/certs/facebook-ads.pdf')]
HATS = [('media/svc/ux.webp', 'Kip the robot with a laptop and a board of research notes', 'The researcher', 'UX · Interviews · Journey maps', 'Talks to people first, then designs the page.'),
        ('media/svc/design.webp', 'Kip the robot painting a colourful poster on an easel', 'The designer', 'Logos · Posters · Style guides', 'Keeps every piece looking like one family.'),
        ('media/svc/social.webp', 'Kip the robot filming a croissant with a phone and a ring light', 'The writer', 'Content · Captions · Reels', 'Writes posts that sound like a person, because a person wrote them.'),
        ('media/svc/ai.webp', 'Kip the robot running a small conveyor belt that sorts letters', 'The automator', 'AI drafts · Reports · Images', 'Hands the busywork to AI, then checks its homework.')]
VALUES = [('Listen first', 'Interviews, reviews and comments come before any screen, slide or post.'),
          ('Keep it simple', 'One page, one job. One post, one ask.'),
          ('Say what’s true', 'College projects are labelled. Targets are called targets. Guesses are called guesses.'),
          ('Sweat the details', 'Alignment, spelling, alt text and phone sizes are part of the work, not extras.'),
          ('Show it early', 'A rough version on Tuesday beats a perfect one three weeks later.'),
          ('Use AI with judgement', 'It drafts, I decide. Nothing goes out until a person has checked it.')]


def offices(title='Based in Kingston, at home across <em>Ontario.</em>'):
    return f'''<section class="ofc dark" data-theme="dark" aria-labelledby="ofc-h"><div class="ab-in">{eb("Where I work")}<h2 class="h-l" id="ofc-h" data-split>{title}</h2>
<div class="ofc-grid"><article class="ofc-card" data-rv><small>Based in</small><b>Kingston</b><p>Limestone, a lake and a ferry that sets the pace. Local time <span class="tm" data-kclock>--:--</span></p></article>
<article class="ofc-card" data-rv style="transition-delay:110ms"><small>Set up for</small><b>Any team</b><p>On site, hybrid or remote. I’ve worked with teams in Mumbai and in Kingston.</p></article></div>
<p class="ofc-foot"><a href="mailto:{EMAIL}">{EMAIL}</a><a href="tel:{TEL}">{PHONE}</a><a href="{LINKEDIN}" target="_blank" rel="noopener">LinkedIn ↗</a></p></div></section>'''


def build_about():
    def stop(w, a, b, href, st):
        tag = f'<span class="rt-st{" open" if st == "Open" else ""}">{st}</span>' if st else ''
        name = f'<a href="{href}">{E(a)} <span aria-hidden="true">→</span></a>' if href else E(a)
        return f'<li class="rt-stop"><i aria-hidden="true"></i><p class="rt-yr">{E(w)}{tag}</p><b>{name}</b><p class="rt-what">{E(b)}</p></li>'
    route = ''.join(f'<li class="rt-city" data-city="{k}"><span>{E(city)}</span></li>' + ''.join(stop(*s) for s in stops)
                    for k, (city, stops) in enumerate(ROUTE))
    certs = ''.join(f'<li><a href="{u}" target="_blank" rel="noopener"><small>{E(org)}</small><b>{E(n)}</b><span>{d} · PDF ↗</span></a></li>'
                    for org, n, d, u in CERTS)
    hats = ''.join(f'<article class="hat" data-rv style="transition-delay:{k*90}ms">{sk(src, alt, 800, 1000)}<b>{t}</b><small>{sm}</small><p>{p}</p></article>' for k, (src, alt, t, sm, p) in enumerate(HATS))
    vals = ''.join(f'<li><i>{k+1:02d}</i><b>{E(t)}</b><p>{E(p)}</p></li>' for k, (t, p) in enumerate(VALUES))
    body = f'''<section class="ab-hero" data-frames="91" data-base="media/about/frames/" data-theme="light" aria-labelledby="ab-h"><div class="ab-stage"><canvas aria-hidden="true"></canvas><div class="ab-dim"></div>
<div class="ab-copy">{eb("About", rv=False)}<h1 class="h-xl" id="ab-h">Hi, I’m <em>Joel.</em></h1><p class="lede">A marketer and UX designer in Kingston, Ontario. I came from Mumbai to study here, and stayed to make things people notice, understand and use.</p></div>
<p class="ab-cue" aria-hidden="true">Scroll and Kingston draws itself ↓</p>
<div class="ab-board"><div class="bb" data-theme="light"><figure class="bb-ph">{img("media/about/joel.webp", "Joel Varghese smiling on a park bench at night", 1200, 1600)}</figure>
<div class="bb-tx"><p class="bb-open"><span aria-hidden="true"></span>Open to full-time roles</p><p class="bb-h">Mumbai-made.<br><em>Kingston-based.</em></p>
<p class="bb-p">I research the audience, design the page, write the words, make the posts, and let AI take the busywork.</p>
<p class="bb-meta"><span>Kingston, Ontario</span><span>Local time <b data-kclock>--:--</b></span></p></div></div></div></div></section>
<section class="rt" data-theme="light" aria-labelledby="rt-h"><div class="ab-in rt-grid"><div class="rt-side"><h2 class="h-l" id="rt-h" data-split>Where I’ve <em>been.</em></h2>
<p class="lede" data-rv>Two cities, one habit: listen first, then build.</p><p class="rt-now" aria-hidden="true"><span>Mumbai</span><span>Kingston</span></p></div>
<ol class="rt-line">{route}</ol></div>
<div class="ab-in rt-certs"><p class="rt-certs-h" data-rv>Certificates</p><ul>{certs}</ul></div></section>
<section class="ab-intro" data-theme="light"><div class="ab-in">{eb("The short version")}<div class="duo" style="margin-top:22px"><h2 class="h-l" data-split>One person, <em>start to finish.</em></h2><div class="body" data-rv>
<p>I can take an idea from the first interview to the finished page and the posts that announce it. That makes me useful to a small team, and easy to work with in a big one, because I know what the next person needs from me.</p>
<p>My background is a useful mix: a BA in history and philosophy and an MBA from the University of Mumbai, then digital marketing and UX design at St. Lawrence College in Kingston.</p>
<p>Right now I look after the website, social media and posts for <strong>Aura Films</strong>, a Kingston photography studio. I also work at the front desk of the <strong>Donald Gordon Hotel</strong>, checking guests in, answering questions and solving problems on the spot.</p></div></div></div></section>
<section class="hats" data-theme="light" aria-labelledby="hats-h"><div class="ab-in"><div class="hats-head"><div>{eb("Four hats")}<h2 class="h-m" id="hats-h" data-split>Four hats, <em>one head.</em></h2></div>
<p class="lede" data-rv>Most marketing jobs ask for a bit of everything. These are the hats I’m comfortable in.</p></div><div class="hats-grid">{hats}</div></div></section>
<section class="tab" data-theme="light" aria-labelledby="tab-h"><small data-rv>A minute of my work</small><h2 class="h-l" id="tab-h" data-split>See it <em>moving.</em></h2>
<div class="tab-dev reel"><div class="tab-scr"><video class="tab-vid" muted loop playsinline preload="none" poster="media/about/showreel.webp" aria-label="Showreel of my project work: Aura Films, Sandy Pines Wildlife Centre, Bitlane Relocations, City of Kingston, Kasador, IMPACT 2K26, Kingston Transit, Coolberg and Alchemist, ending on the compass logo"><source data-src="media/about/showreel-640.mp4" type="video/mp4" media="(max-width: 760px)"><source data-src="media/about/showreel.mp4" type="video/mp4"></video><a class="tab-pill" href="portfolio.html">See my portfolio →</a></div></div></section>
<section class="vals dark" data-theme="dark" aria-labelledby="vals-h"><div class="ab-in"><div class="vals-head"><div>{eb("Values")}<h2 class="h-l" id="vals-h" data-split>What I <em>work by.</em></h2></div></div><ol>{vals}</ol></div></section>
<section class="mis" data-theme="light"><div class="ab-in"><div data-rv>{sk("media/about/listen.webp", "Kip the robot with headphones on, listening to a young café owner on a Kingston dock at dusk", 1800, 1200)}</div>
<div>{eb("Why I do this")}<h2 class="h-l" data-split>Marketing that <em>listens</em> before it <em>talks.</em></h2>
<p class="lede" data-rv>Nobody needs more noise. The best line in a campaign is usually something a customer already said, so I ask questions first and write second.</p></div></div></section>
{offices()}'''
    return page('about.html', 'About · Joel Varghese', 'Joel Varghese is a marketer and UX designer in Kingston, Ontario, with skills in research, websites, design, content and AI.', body)


# ---------------------------------------------------------------- contact
NEEDS = ['UX & web', 'Design & brand', 'Social & content', 'Partnerships', 'AI in marketing']


def build_contact():
    chips = ''.join(f'<label><input type="checkbox" name="need" value="{E(n)}"><i aria-hidden="true"></i>{E(n)}</label>' for n in NEEDS)
    body = f'''<section class="ct" data-theme="light" aria-labelledby="ct-h"><div>{eb("Contact")}<h1 class="h-xl ct-h1" id="ct-h" data-split>Start with a <em>hello.</em></h1>
<p class="lede" data-rv>Tell me about the team, the role or something you saw here. I read every message myself.</p>
<div class="ct-art" data-rv data-theme="dark">{room(lazy=False, sizes="(max-width: 860px) 92vw, 46vw")}</div>
<p class="ct-lines" data-rv><a href="mailto:{EMAIL}">{EMAIL}</a><a href="tel:{TEL}">{PHONE}</a><a href="{LINKEDIN}" target="_blank" rel="noopener">LinkedIn ↗</a></p></div>
<form class="ct-form" data-mailto="{EMAIL}" data-rv><div class="ct-form-top"><h2>Tell me about it</h2><span>Replies in 1 business day</span></div>
<div class="ct-grid"><div class="ct-f"><label for="cf-name">Name</label><input id="cf-name" name="name" autocomplete="name" required></div>
<div class="ct-f"><label for="cf-email">Email</label><input id="cf-email" name="email" type="email" autocomplete="email" required></div>
<div class="ct-f"><label for="cf-co">Company <small>(optional)</small></label><input id="cf-co" name="company" autocomplete="organization"></div>
<div class="ct-f"><label for="cf-about">What’s this about?</label><select id="cf-about" name="about"><option>A job opening</option><option>A question about my work</option><option>Just saying hi</option></select></div>
<fieldset class="ct-f w"><legend>What would I be doing? <small>(choose any)</small></legend><div class="ct-chips">{chips}</div></fieldset>
<div class="ct-f w"><label for="cf-msg">Message</label><textarea id="cf-msg" name="message" rows="5" placeholder="The role, the team, the timing."></textarea></div></div>
<div class="ct-send"><p>This opens your email app. Nothing is stored on this site. <a href="privacy.html">Privacy</a></p>
<button class="btn" type="submit" data-busy="Opening your email…" data-done="Draft ready ✳"><span class="lbl">Send it →</span></button></div>
<p class="ct-ok" role="status">Your email app should open with the message filled in. If it didn’t, write to {EMAIL}.</p></form></section>
{offices()}'''
    return page('contact.html', 'Contact · Joel Varghese', 'Get in touch with Joel Varghese, a marketer and UX designer in Kingston, Ontario.', body)


# ---------------------------------------------------------------- legal (terms, privacy)
# Written for how this site actually works: mailto forms only, one session-storage key, no analytics. Have a lawyer review before relying on it.
LEGAL_DATE = ('2026-12-22', 'December 22, 2026')
LEGAL_TABS = (('terms.html', 'Terms & conditions'), ('privacy.html', 'Privacy policy'))
MAIL = f'<a href="mailto:{EMAIL}">{EMAIL}</a>'


def _ul(items):
    return '<ul>' + ''.join(f'<li>{x}</li>' for x in items) + '</ul>'


def legal_page(file, title_html, plain, desc, intro, sections, contact):
    tabs = []
    for f, t in LEGAL_TABS:
        on = ' aria-current="page" data-on="true"' if f == file else ''
        tabs.append(f'<a href="{f}"{on}>{t}</a>')
    toc = ''.join(f'<li><a href="#{sid}">{h}</a></li>' for sid, h, _ in sections) + '<li><a href="#contact">Contact</a></li>'
    secs = ''.join(f'<section class="lg-sec" id="{sid}" aria-labelledby="{sid}-h"><h2 id="{sid}-h">{h}</h2>{b}</section>' for sid, h, b in sections)
    body = (f'<article class="lg" data-theme="light"><div class="lg-in">'
            f'<h1 class="h-l lg-h" data-split>{title_html}</h1>'
            f'<div class="lg-bar"><nav class="lg-tabs" aria-label="Legal pages">{"".join(tabs)}</nav>'
            f'<p class="lg-date">Last updated: <time datetime="{LEGAL_DATE[0]}">{LEGAL_DATE[1]}</time></p></div>'
            f'<div class="lg-grid"><aside class="lg-toc" aria-label="On this page"><p>On this page</p><ol>{toc}</ol></aside>'
            f'<div class="lg-body"><p class="lg-intro">{intro}</p>{secs}'
            f'<section class="lg-card" id="contact" aria-labelledby="contact-h"><h2 id="contact-h">Contact</h2><p>{contact}</p></section>'
            f'</div></div></div></article>')
    return page(file, f'{plain} · Joel Varghese', desc, body, with_cta=False)


WHO = 'the portfolio of Joel Varghese, a marketer and UX designer based in Kingston, Ontario (“I”, “me”)'

PRIVACY = [
    ('collect', 'What I collect',
     '<p>This site has no accounts, no sign up and no forms that send information to a server. I only receive personal information when you choose to contact me:</p>'
     + _ul(['<b>By email.</b> The contact form and the Let’s talk window open your own email app with a draft message. Nothing is sent until you press send there. When you do, I receive your name, email address, message and anything else you include, such as attachments or a signature.',
            '<b>By phone or text.</b> If you call or text me, I receive your phone number and whatever you share.',
            '<b>Through LinkedIn or another platform.</b> Messages you send me there are also handled by that platform under its own privacy policy.'])
     + '<p>Like every website, the services that deliver this one receive basic technical details with each visit, such as your IP address, browser type and the page you asked for. I don’t use these details to identify you.</p>'),
    ('use', 'How I use it',
     '<p>I use the information you send me only to:</p>'
     + _ul(['reply to you and discuss the role or question you contacted me about;',
            'keep a record of our conversation while it’s active; and',
            'meet my legal and tax obligations.'])
     + '<p>I won’t add you to a mailing list or send you promotional messages unless you ask me to, in line with Canada’s Anti-Spam Legislation (CASL). I don’t sell, rent or trade personal information, and I don’t use it for advertising or profiling.</p>'),
    ('sharing', 'Sharing',
     '<p>I don’t share your personal information with anyone else unless you ask me to or the law requires it. A few service providers handle information on my behalf, or so that this site can load:</p>'
     + _ul(['<b>Cloudflare</b> hosts this site and protects it from abuse, so it processes the technical details of each visit.',
            '<b>Google</b> provides my email (Gmail), so messages you send me are stored there. Google Fonts also delivers this site’s typefaces.',
            '<b>jsDelivr</b> delivers one small open source script that makes scrolling smooth.'])
     + '<p>When your browser loads files from Google Fonts or jsDelivr, those providers receive your IP address and browser details so they can send the files. These providers may store or process information outside Canada, including in the United States, where it may be accessible to courts and government authorities under the laws of that country.</p>'
     + '<p>Links on this site, such as LinkedIn and the websites I’ve worked on, take you to other sites. Their own privacy policies apply there.</p>'),
    ('cookies', 'Cookies',
     '<p>This site sets no advertising or tracking cookies, and no analytics run on it today. It keeps one small note in your browser’s session storage, called <code>jv:ld</code>, so the opening animation doesn’t replay on every page. It doesn’t identify you, it isn’t sent to anyone, and it’s gone when you close the tab.</p><p>If its bot protection is switched on, my host, Cloudflare, can set strictly necessary security cookies. You can read more in <a href="https://developers.cloudflare.com/fundamentals/reference/policies-compliances/cloudflare-cookies/" target="_blank" rel="noopener">Cloudflare’s cookie documentation</a>.</p>'),
    ('security', 'Security',
     '<p>I protect personal information with sensible safeguards: password-protected accounts that only I use, and no extra copies kept where they aren’t needed. No way of sending or storing information online is completely secure, so please don’t email me highly sensitive details such as banking information or government ID numbers.</p>'
     '<p>If a breach of security safeguards involving your information creates a real risk of significant harm, I’ll notify you and report it to the Office of the Privacy Commissioner of Canada, as PIPEDA requires.</p>'),
    ('rights', 'Retention and your rights',
     '<p>I keep personal information only as long as I need it for the purposes above. I delete our conversation within 24 months of our last contact, unless the law requires me to keep it.</p>'
     '<p>You can ask me at any time to:</p>'
     + _ul(['tell you what personal information I hold about you and how I’ve used it;',
            'correct anything that is inaccurate or incomplete;',
            'withdraw your consent, for example by asking me to stop contacting you; or',
            'delete your information, unless the law requires me to keep it.'])
     + '<p>Email me with your request and I’ll respond within 30 days. I may ask you to confirm your identity first. If you’re not satisfied with my response, you can file a complaint with the <a href="https://www.priv.gc.ca/en/" target="_blank" rel="noopener">Office of the Privacy Commissioner of Canada</a>.</p>'),
    ('changes', 'Children and changes',
     '<p>This site is meant for employers and people interested in my work. It isn’t directed at children, and I don’t knowingly collect their personal information. If you believe a child has sent me personal information, email me and I’ll delete it.</p>'
     '<p>If I change how this site handles personal information, I’ll update this page and the date at the top.</p>'),
    ('copying', 'Copying this site',
     '<p>This policy covers your information. The rules for reusing mine, including this site’s words, design, code, artwork and animation, are in the <a href="terms.html#copying">No copying</a> section of the Terms.</p>'),
]

TERMS = [
    ('use', 'Use of the site',
     '<p>You’re welcome to browse this site, share links to it, and print or save pages for your own reference, including when you’re considering me for a role.</p>'
     '<p>Please don’t misuse it. Don’t try to gain unauthorized access, disrupt or overload it, or copy its design or content and present it as your own.</p>'),
    ('content', 'Content and ownership',
     '<p>Unless noted otherwise, the writing, design, code, illustrations and videos made for this site belong to me and are protected by copyright. You may quote short excerpts if you credit me and link back.</p>'
     '<p>Client and partner names, logos, trademarks and work samples belong to their owners. They appear only to describe work I did or contributed to, and they don’t mean those organizations endorse this site. If you own something shown here and want it changed or removed, email me and I’ll act on it promptly.</p>'
     '<p>Projects from my college programs are labelled as St. Lawrence College projects on their pages. Some illustrations were made with the help of AI image tools and then edited; project photos, screenshots and documents come from the projects themselves.</p>'),
    ('results', 'Results',
     '<p>Case studies describe real projects with the figures that were available at the time. Results depend on many things, including budget, timing, audience and the market, so past results don’t guarantee future ones.</p>'),
    ('warranty', 'No warranty',
     '<p>I work to keep this site accurate and current, but it’s provided “as is”, without warranties of any kind. I don’t promise that it will be complete, error free or always available.</p>'),
    ('liability', 'Liability',
     '<p>To the fullest extent the law allows, I’m not liable for any indirect, incidental or consequential loss arising from your use of this site or the sites it links to. Nothing in these terms limits any rights you have that can’t be limited by law.</p>'),
    ('links', 'Links to other sites',
     '<p>Links to other websites are there for convenience. I don’t control those sites, and I’m not responsible for their content, products or privacy practices.</p>'),
    ('law', 'Governing law and changes',
     '<p>These terms are governed by the laws of the Province of Ontario and the federal laws of Canada that apply there, and the courts of Ontario will handle any dispute. I may update these terms from time to time; the date at the top shows when they last changed. How I handle personal information is explained in the <a href="privacy.html">Privacy policy</a>.</p>'),
    ('copying', 'No copying',
     '<p>All content, design, code, artwork and animation on this site belong to Joel Varghese unless stated otherwise. You may not copy, reproduce or republish the site, or any part of its design, without written permission.</p>'
     '<p>That covers the layout, the scroll scenes, the compass mark, Kip the robot and the illustrated harbour views. Sharing a link is always fine, and short quotes with credit are welcome, as set out above. If you’d like to use anything else, email me first.</p>'),
]


def build_legal():
    return {
        'privacy.html': legal_page('privacy.html', 'Privacy <em>policy.</em>', 'Privacy policy',
                                   'How Joel Varghese’s portfolio handles personal information under Canada’s PIPEDA: what is collected, why, who helps run the site and your rights.',
                                   f'This is {WHO}. This policy explains what personal information I collect through this website, why I collect it, how I protect it and the choices you have. I handle personal information in line with Canada’s <i>Personal Information Protection and Electronic Documents Act</i> (PIPEDA).',
                                   PRIVACY, f'I’m Joel Varghese, and I’m responsible for personal information handled through this site. For questions or requests, email {MAIL}.'),
        'terms.html': legal_page('terms.html', 'Terms & <em>conditions.</em>', 'Terms and conditions',
                                 'The terms for using Joel Varghese’s portfolio website: content ownership, copying, liability and Ontario law.',
                                 f'These terms apply to your use of this website, {WHO}. By using the site, you accept them. If you don’t agree, please don’t use it.',
                                 TERMS, f'Questions about these terms: {MAIL}.'),
    }


def build_404():
    """Page not found. Kip packs a bindle, walks the dock, shakes his head and heads off; the compass in the 0 finds the way home.
    It can be served at any depth (/a/b/missing), so a <base> written first makes every relative link point at the site root."""
    base = ('<script>(function(){var b="/",s=location.pathname.split("/")[1];'
            'if(/\\.github\\.io$/.test(location.hostname)&&s)b="/"+s+"/";document.write(\'<base href=\'+JSON.stringify(b)+\'>\')})()</script>')
    water = ''.join(f'<i style="--y:{18 + (i * 29) % 62}%;--w:{3 + (i * 37) % 5}%;--d:{50 / (.6 + ((i * 13) % 7) / 10):.1f}s;--x:{(i * 71) % 100}"></i>' for i in range(14))
    posts = ''.join(f'<i class="nf-post" style="left:{x}%"></i>' for x in (12, 38, 64, 90))
    body = (f'<section class="nf" data-theme="light" aria-labelledby="nf-h"><div class="nf-in">'
            f'<p class="nf-num" aria-hidden="true"><span>4</span><span class="nf-zero">{mark(big=True)}</span><span>4</span></p>'
            '<p class="nf-tag"><b>Error 404</b> · Page not found</p>'
            '<h1 class="nf-h" id="nf-h">This page has <em>sailed.</em></h1>'
            '<p class="nf-p">Kip checked every dock and couldn’t find it. The link may be old, or the page has moved. Let’s get you back on course.</p>'
            '<p class="nf-btns"><span class="nf-hw"><a class="btn nf-home" href="index.html" data-mag><span class="lbl">Take me home <i aria-hidden="true">→</i></span></a><i class="nf-ring" aria-hidden="true"></i></span>'
            '<a class="btn btn-ghost nf-port" href="portfolio.html" data-mag><span class="lbl">See my portfolio</span></a></p></div>'
            f'<div class="nf-scene" aria-hidden="true"><div class="nf-water">{water}</div>{posts}<i class="nf-dock"></i><i class="nf-bol"></i><i class="nf-sh"></i>'
            '<div class="nf-kip"><img src="media/robot/kip-bindle.webp" alt="" width="385" height="520" loading="lazy" decoding="async" draggable="false"></div>'
            '<div class="nf-bub"><i></i><i></i><i></i></div></div></section>')
    h = head('Page not found · Joel Varghese', 'This page has sailed. Head back to Joel Varghese’s portfolio.', '<meta name="robots" content="noindex">\n')
    # the site's own css and js are written by script, after the <base>, so the browser never fetches them from the wrong folder first
    late = lambda tag: '<script>document.write(' + repr(tag).replace('</', '<\\/') + ')</script>'
    h = (h.replace(f'<script>{LOADER_JS}</script>\n', '', 1).replace('<meta charset="utf-8">', '<meta charset="utf-8">\n' + base, 1)
          .replace('<link rel="stylesheet" href="assets/site.css">', late('<link rel="stylesheet" href="assets/site.css">'), 1)
          .replace('<script defer src="assets/site.js"></script>', late('<script defer src="assets/site.js"></script>'), 1))
    return (h + '\n<body class="nf-page">\n' + nav() + '\n' + menu('404.html') + '\n'
            + f'<main id="main">\n{body}\n</main>\n' + modal() + '\n</body>\n</html>\n')


def build_misc():
    out = {'about.html': build_about(), 'insights.html': build_insights(), 'contact.html': build_contact(), **build_legal(), '404.html': build_404()}
    for n in NOTES:
        out[f'note-{n["slug"]}.html'] = note_page(n)
    return out
