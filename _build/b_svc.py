"""Services hub (sailings board + sideways ferry cards + two tools) and the five skill pages."""
import json, os
from b_core import E, eb, img, sk, page, faq, mark, ARROW, SEARCH, SKILLS
from b_home import DECK

AREAS = ['Kingston', 'Belleville', 'Napanee', 'Gananoque', 'Brockville', 'Ottawa', 'Toronto', 'Remote across Ontario']
WHAT = {'ux-web': 'Sites that confuse', 'ads-local': 'Ads you can’t measure', 'social-content': 'Feeds that go quiet',
        'brand-partnerships': 'Partners to pitch', 'ai-automation': 'Weeks lost to busywork'}
# what each sailing "calls at" on the departures board (deliverables, max 18 characters)
CALLS = {'ux-web': 'Interviews · Figma', 'ads-local': 'Meta · Google ads', 'social-content': 'Calendars · reels',
         'brand-partnerships': 'Research · pitches', 'ai-automation': 'Prompts · reports'}

S = {}
S['ux-web'] = dict(
    h1='Pages people <em>can actually use.</em>',
    lede='I research how people use your site, map the path they should take, then design and build pages that get them there.',
    pill='My UX work comes from my St. Lawrence College UX program and a live client site. Each case study says which is which.',
    ui=('Example · usability check', [('Find the booking form', '2 TAPS'), ('Pick a date', '1 SCREEN'), ('Send the enquiry', 'DONE')]),
    why_h='Good pages <em>do the selling.</em>', why_l='Most visitors decide in seconds whether a site is worth their time. Clear pages keep them long enough to act.',
    why=[('Clarity', 'One job per page', 'Each page answers one question and points to one next step.'),
         ('Speed', 'Fast on a phone', 'Light pages that load quickly on a bus, not just on office Wi-Fi.'),
         ('Proof', 'Checked with people', 'Usability checks with real people before anything is called done.')],
    dlv=[('User interviews', 'Conversations with the people who use the site, or should.'), ('Journey maps', 'The path people take today, and the one they should.'),
         ('Wireframes in Figma', 'Page layouts to react to before anything is built.'), ('Usability checks', 'Real people trying real tasks, with notes on what tripped them up.')],
    turns=[('Listen', 'Interviews and analytics show where people get stuck.'), ('Shape', 'Journey maps and wireframes, reviewed with you.'), ('Check', 'Usability checks and fixes, then launch.')],
    faq=[('Do you build the site too, or only design it?', 'Both. I design in Figma and build simple, fast sites myself. For bigger builds I hand over clear, developer-ready designs.'),
         ('How many people does a usability check need?', 'Fewer than you’d think. A handful of people trying the same tasks usually shows the biggest problems. I’d rather test small and often than once, late.'),
         ('Can you work with my current website?', 'Yes. Often the fastest win is fixing the pages you already have, not starting over.')],
    mq='USER INTERVIEWS ✳ JOURNEY MAPS ✳ WIREFRAMES ✳ USABILITY CHECKS ✳ FIGMA ✳ MIRO ✳ ',
)
S['ads-local'] = dict(
    dlv=[('Meta Ads', 'Campaigns for people who aren’t searching yet, built from your own photos.'), ('Google Search ads', 'Ads for people already looking, grouped by service.'),
         ('Local SEO', 'Your Google Business Profile, local pages and the basics search engines read.'), ('Budget guardrails', 'One total cap, a daily spend check, and nothing new without your yes.')],
    turns=[('Set up', 'Profile, pages, tracking and ad accounts, checked before a dollar is spent.'), ('Run', 'Capped campaigns with a daily spend check.'), ('Read out', 'What moved, what didn’t and what we try next, in plain words.')],
    faq=[('How small can a budget be?', 'Small. I’ve run campaigns on a few dollars a day. The trick is a hard cap and moving the money to what’s working.'),
         ('Do you need access to my ad accounts?', 'Yes, as a partner or admin on your own accounts, so you keep ownership of everything, including the data.'),
         ('Will you guarantee first place on Google?', 'No, and be wary of anyone who does. I’ll set things up properly, show you what changed and keep improving it.'),
         ('How soon will I see results?', 'Ads can bring clicks within days. Local search builds over weeks and months, especially reviews.')],
    mq='META ADS ✳ GOOGLE SEARCH ADS ✳ GOOGLE BUSINESS PROFILE ✳ LOCAL SEO ✳ BUDGET GUARDRAILS ✳ ',
)
S['social-content'] = dict(
    h1='Posts that <em>sound like you.</em>',
    lede='A content calendar you can actually keep, with posters, reels and captions written in your voice and made from your own photos.',
    pill='I don’t buy followers or chase every trend. Steady, useful posts beat one viral week.',
    ui=('Example · this week’s plan', [('Mon · Poster', 'READY'), ('Wed · Silent reel', 'EDITING'), ('Fri · Behind the scenes', 'DRAFT')]),
    why_h='A steady feed <em>builds trust.</em>', why_l='People check your social before they book, buy or donate. A quiet or messy feed costs you, even if nobody says so.',
    why=[('Rhythm', 'A calendar you can keep', 'Fewer, better posts on a schedule that fits your week.'),
         ('Voice', 'Words that sound like you', 'Captions and on-screen text written the way you’d say it.'),
         ('Reuse', 'One shoot, many posts', 'Posters, reels and stories cut from the same real photos.')],
    dlv=[('Content calendars', 'A month at a glance: what goes out, where and when.'), ('Reels & posters', 'Seasonal posters and silent reels with on-screen text.'),
         ('Copywriting', 'Captions, hooks and calls to action in your voice.'), ('Canva + CapCut', 'Templates you can reuse on your own.')],
    turns=[('Plan', 'Content pillars, a calendar and the shots we need.'), ('Make', 'Posters, reels and captions, approved before anything posts.'), ('Learn', 'A monthly look at what people saved, shared and clicked.')],
    faq=[('Do you post for me?', 'I can schedule and post once you’ve approved each piece, or hand everything over ready to go. Nothing goes out without your OK.'),
         ('Which platforms should I be on?', 'Usually fewer than you think. Pick the one or two where your customers already are, and do them well.'),
         ('Do you use AI to write posts?', 'I use AI tools to speed up drafts and ideas, but every caption is edited by me and approved by you.')],
    mq='CONTENT CALENDARS ✳ POSTERS ✳ SILENT REELS ✳ CAPTIONS ✳ CANVA ✳ CAPCUT ✳ ',
)
S['brand-partnerships'] = dict(
    h1='Two brands, <em>one story.</em>',
    lede='I find partners whose audiences overlap with yours, build a deal that’s fair to both sides, and write the pitch and the launch plan.',
    pill='My partnership work so far is a college project and agency pitch work. The case study says exactly what it was.',
    ui=('Example · partner fit check', [('Audience overlap', 'HIGH'), ('Shared values', 'YES'), ('Deal terms', 'DRAFT')]),
    why_h='The right partner <em>lends you trust.</em>', why_l='A good partnership puts you in front of people who already trust someone else. That’s hard to buy with ads.',
    why=[('Reach', 'New, warm audiences', 'Their fans meet you through someone they already like.'),
         ('Fairness', 'Deals that last', 'Clear money and rules, agreed before launch.'),
         ('Story', 'One message, two voices', 'A launch that sounds like both brands.')],
    dlv=[('Audience research', 'Who each brand reaches, and where they overlap.'), ('Pitch decks', 'A deck that shows each side what they get.'),
         ('Deal frameworks', 'Profit sharing, exclusivity and timing, written down.'), ('Launch plans', 'One shared plan for both brands’ channels.')],
    turns=[('Research', 'Find partners whose audience matches yours.'), ('Frame', 'A fair deal and a pitch both sides can say yes to.'), ('Launch', 'A shared plan, then a joint read-out.')],
    faq=[('Do you find the partner, or do I?', 'Either. I can research a shortlist, or help you pitch a partner you already have in mind.'),
         ('Do you write contracts?', 'No. I build the business framework, like profit sharing and exclusivity, and you take it to a lawyer to make it binding.'),
         ('What makes a good partner?', 'An audience that overlaps with yours, values that match, and something useful you can offer each other.')],
    mq='AUDIENCE RESEARCH ✳ PITCH DECKS ✳ DEAL FRAMEWORKS ✳ LAUNCH PLANS ✳ CO-BRANDING ✳ ',
)
S['ai-automation'] = dict(
    h1='Busywork that <em>runs itself.</em>',
    lede='I turn the small, repeating marketing jobs into prompt workflows, reports and alerts, so you spend minutes reviewing instead of hours doing.',
    pill='Automation supports judgement, it doesn’t replace it. Anything that spends money or posts publicly still waits for a person.',
    ui=('Example · morning check', [('Ad spend vs cap', 'ON TRACK'), ('New enquiries', '2 NEW'), ('Posts due today', '1 READY')]),
    why_h='Hours back, <em>every week.</em>', why_l='Small teams lose hours to checking, copying and reporting. A few small automations give that time back.',
    why=[('Checks', 'Spend alerts', 'A daily look at ad spend against the cap, before it becomes a surprise.'),
         ('Reports', 'Read-outs that write themselves', 'The same monthly numbers, pulled together and summarised in plain words.'),
         ('Search', 'Ready for AI search', 'Schema, FAQ markup and an llms.txt file, so AI assistants can describe you correctly.')],
    dlv=[('Prompt workflows', 'Reusable prompts for captions, briefs and replies, written for your voice.'), ('Reporting', 'Monthly numbers pulled together and explained.'),
         ('Spend alerts', 'A daily check of ad spend against your cap.'), ('AI search setup', 'Schema, FAQ markup and llms.txt for AI assistants and search.')],
    turns=[('Spot', 'Find the jobs you repeat every week.'), ('Build', 'Small workflows, with a person checking the output.'), ('Hand over', 'Notes and training, so it keeps running without me.')],
    faq=[('Which AI tools do you use?', 'Mostly Claude and Gemini, plus the reporting built into the ad platforms. I pick the simplest tool that does the job.'),
         ('Is my data safe?', 'I keep automations inside tools you already use and control, and I don’t paste private customer data into public AI tools.'),
         ('Will AI post for me?', 'Not without you. Drafts can be automatic. Publishing and spending stay a human decision.')],
    mq='PROMPT WORKFLOWS ✳ REPORTING ✳ SPEND ALERTS ✳ SCHEMA ✳ LLMS.TXT ✳ CLAUDE ✳ GEMINI ✳ ',
)

SLUGS = [s for s, _, _ in SKILLS]
DK = {d['slug']: d for d in DECK}


def svn(cur):
    return '<nav class="svn" aria-label="Skills">' + ''.join(
        f'<a href="service-{s}.html"{" aria-current=\"page\"" if s == cur else ""}>{E(n)}</a>' for s, n, _ in SKILLS) + '</nav>'


def svb(slug):
    s = S[slug]
    dl = ''.join(f'<li><i>{k+1:02d}</i><b>{E(t)}</b><p>{E(p)}</p></li>' for k, (t, p) in enumerate(s['dlv']))
    tu = ''.join(f'<li><i>{k+1:02d}</i><b>{E(t)}</b><p>{E(p)}</p></li>' for k, (t, p) in enumerate(s['turns']))
    ar = ''.join(f'<span>{E(a)}</span>' for a in AREAS)
    return (f'<section class="svb" data-theme="dark" aria-label="Details"><div class="svb-mq" aria-hidden="true"><div class="mq" style="--dur:40s"><span>{s["mq"]*3}</span><span>{s["mq"]*3}</span></div></div>'
            f'<div class="svb-in">{svn(slug)}'
            f'<div class="svb-sec"><p class="svb-kick">What you get</p><h2 data-split>The <em>deliverables.</em></h2><ul class="dlv" data-rv>{dl}</ul></div>'
            f'<div class="svb-sec"><p class="svb-kick">How it runs</p><h2 data-split>Three turns of <em>the loop.</em></h2><ol class="turns" data-rv>{tu}</ol></div>'
            f'{faq(s["faq"])}'
            f'<div class="svb-sec"><p class="svb-kick">Where I work</p><div class="areas" data-rv>{ar}</div></div></div></section>')


def nx(slug):
    i = SLUGS.index(slug)
    n = SKILLS[(i + 1) % len(SKILLS)]
    return f'<a class="nx" href="service-{n[0]}.html" data-theme="dark"><span class="nx-in"><small>Next skill →</small><b>{E(n[1])} <em>next.</em></b></span></a>'


def hero(slug):
    s, d = S[slug], DK[slug]
    i = SLUGS.index(slug)
    rows = ''.join(f'<div class="row"><i></i><b>{E(a)}</b><span>{E(b)}</span></div>' for a, b in s['ui'][1])
    return f'''<section class="sh" data-theme="light"><div class="sh-in"><div>
<p class="sh-kick" data-rv>Skill {i+1:02d} · {E(d["name"])}</p><h1 class="sh-h1" data-split>{s["h1"]}</h1><p class="lede" data-rv>{E(s["lede"])}</p>
<div class="sh-ctas" data-rv><a class="btn" href="#start" data-mag><span class="lbl">Start a project →</span></a><a class="btn btn-ghost" href="portfolio.html"><span class="lbl">See the work</span></a></div>
<p class="sh-pill" data-rv><b>Honest note</b>{E(s["pill"])}</p></div>
<div class="sh-fig" data-rv="scale"><div class="sh-art">{img(d["img"], d["alt"], 800, 1000, lazy=False)}<span class="sh-cap">Illustration</span></div>
<div class="sh-ui" aria-hidden="true"><small>{E(s["ui"][0])}</small>{rows}</div></div></div></section>'''


def why(slug):
    s = S[slug]
    cards = ''.join(f'<article class="why-card"><span class="num">{k+1:02d}</span><div class="tx"><small>{E(a)}</small><b>{E(b)}</b><p>{E(c)}</p></div></article>' for k, (a, b, c) in enumerate(s['why']))
    return (f'<section class="why" data-theme="light"><div class="why-in"><p class="why-kick" data-rv>Why it matters</p><h2 data-split>{s["why_h"]}</h2>'
            f'<p class="lede" data-rv>{E(s["why_l"])}</p><div class="why-grid" data-rv>{cards}</div></div></section>')


def shop_scene():
    seo = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'media', 'seo')
    scr = json.load(open(os.path.join(seo, 'screen.json')))
    # phones get a tall 9:16 version of the same flight (tablets and desktop keep the 16:9 one)
    scp = json.load(open(os.path.join(seo, 'screen-p.json')))
    ring, ring_p, DOOR_P = [48.6, 60], scp.pop('ring'), scp.pop('door')
    PQ = '(max-width: 600px) and (max-aspect-ratio: 4/5)'
    sty = ';'.join(f'--s{k[0]}:{v}%' for k, v in scr.items()) + ';' + ';'.join(f'--s{k[0]}-p:{v}%' for k, v in scp.items())
    alts = ''.join(f'<li data-sc-alt><i></i>{t}</li>' for t in ['The whole city', 'Your neighbourhood', 'Your front door', 'On their screen'])
    lev = ''.join(f'<span><b>{k+1}</b>{t}</span>' for k, t in enumerate(['Google Business Profile', 'Local landing page', 'Search ads']))
    return f'''<section class="sc" data-theme="light" data-screen='{json.dumps(scr)}' data-screen-p='{json.dumps(scp)}' data-pq="{PQ}" data-query="coffee shop near me" data-door="5.9" data-door-p="{DOOR_P}" data-pin=".5" aria-label="Ads and local search">
<div class="sc-fly" data-sc="fly"><div class="sc-stage">
<div class="sc-cam" data-sc="cam"><div class="sc-plate" data-sc="plate" style="--pin:.5">
<picture><source media="{PQ}" srcset="media/seo/poster-p.webp" width="1080" height="1920"><img class="sc-poster" src="media/seo/poster.webp" alt="" width="1280" height="720" decoding="async" fetchpriority="high"></picture>
<picture><source media="{PQ}" srcset="media/seo/inside-p.webp" width="1080" height="1920"><img class="sc-still" src="media/seo/inside.webp" alt="" width="1920" height="1080" loading="lazy" decoding="async"></picture>
<video class="sc-video" data-sc="video" muted playsinline preload="none" aria-hidden="true"><source data-src="media/seo/fly-p.mp4" type="video/mp4" media="{PQ}"><source data-src="media/seo/fly-480.mp4" type="video/mp4" media="(max-width: 900px) and (max-height: 500px)"><source data-src="media/seo/fly.mp4" type="video/mp4"></video>
<i class="sc-ring" style="--rx:{ring[0]}%;--ry:{ring[1]}%;--rx-p:{ring_p[0]}%;--ry-p:{ring_p[1]}%" aria-hidden="true"></i>
<div class="sc-screen" data-sc="screen" style="{sty}" aria-hidden="true"><div class="sc-screen-ui" data-sc="screen-ui">
<p class="sc-q">{SEARCH}<span data-sc="typed"></span><i class="sc-caret"></i></p>
<div class="sc-hit" data-sc="hit"><b>1</b><div><strong>Your café</strong><small>Open now · 2 min away</small></div></div>
<div class="sc-levers">{lev}</div></div></div></div></div>
<div class="sc-shade" data-sc="shade"></div>
<div class="sc-copy" data-sc="copy"><div class="wrap"><p class="kick">Skill 02 · Ads &amp; local search</p><h1>Be the one they <em>find.</em></h1>
<p class="lead">When someone nearby searches for what you do, your name should be one of the first they tap. I set up the profile, the page and the ads that make that happen.</p>
<div class="ctas"><a class="btn" href="#start" data-mag><span class="lbl">Start a project →</span></a><a class="btn btn-ghost" href="#why"><span class="lbl">How it works</span></a></div>
<p class="sc-pill"><b>Honest note</b>I don’t promise rankings. I set things up properly, check them daily and report what moved.</p></div></div>
<div class="sc-alt" data-sc="alt" aria-hidden="true"><small>Where they’re searching</small><ol>{alts}</ol></div>
<p class="sc-cap" data-sc="cap">Illustration, not a client result</p>
<p class="sc-hint" data-sc="hint" aria-hidden="true">Scroll to zoom in<span>↓</span></p>
</div></div></section>
<section class="sc-why" id="why" data-theme="light"><div class="wrap">{eb("Why it matters")}<h2 data-split>Search is a <em>map</em> now.</h2>
<p class="lead" data-rv>People don’t just search for a business. They search for one near them, open right now. Three things decide whether that’s you.</p>
<ol data-rv>{"".join(f'<li><figure>{sk(f"media/seo/{f}.webp", "", 1920, 1080)}</figure><div class="tx"><small>{k+1:02d} · {a}</small><b>{b}</b><p>{c}</p></div></li>' for k, (f, a, b, c) in enumerate([
        ("aerial", "The profile", "Google Business Profile", "Hours, photos, services and reviews, kept current so the map shows you at your best."),
        ("door", "The page", "A local landing page", "One page per service and area, with the answers people actually search for."),
        ("inside", "The ads", "Search ads with a cap", "Ads for the searches that matter most, with a hard budget and a daily check.")]))}</ol></div></section>'''


def service_page(slug):
    d = DK[slug]
    if slug == 'ads-local':
        top = shop_scene()
        desc = 'Meta and Google ads, Google Business Profile and local search for small businesses, on a hard budget cap with a daily spend check.'
    else:
        top = hero(slug) + why(slug)
        desc = S[slug]['lede']
    body = top + svb(slug) + nx(slug)
    return page(f'service-{slug}.html', f'{d["name"]} · Services · Joel Varghese', desc, body)


def build_hub():
    n = len(DECK)
    rows = []
    for i, d in enumerate(DECK):
        st = 'Boarding' if i == 0 else 'On time'
        fl = lambda t, pad, dl: f'<span class="flap" data-text="{E(t.upper())}" data-pad="{pad}" data-delay="{dl}"></span>'
        rows.append(f'<a class="sb-row{" on" if i == 0 else ""}" href="#sail-{d["slug"]}"><span class="no">{fl(f"{i+1:02d}", 2, i*120)}</span>'
                    f'<span class="nm">{fl(d["name"], 16, 60 + i*120)}</span><span class="what">{fl(CALLS[d["slug"]], 18, 140 + i*120)}</span>'
                    f'<span class="st">{fl(st, 8, 260 + i*120)}</span><span class="det">Details <i aria-hidden="true">+</i></span></a>')
    cards = []
    for i, d in enumerate(DECK):
        tk = ''.join(f'<span><b>{k+1:02d}</b> {E(c)}</span>' for k, c in enumerate(d['chips']))
        num = f'{i+1:02d}'
        cards.append(f'<article class="hs-card" id="sail-{d["slug"]}"><div class="hs-art">{img(d["img"], d["alt"], 800, 1000)}</div><div class="hs-body">'
                     f'<div class="hs-top"><span class="hs-flap" aria-hidden="true"><span>{num[0]}</span><span>{num[1]}</span></span><div><small>Sailing {num}</small><b>{E(d["name"])}</b></div>'
                     f'<span class="hs-st">{"Boarding" if i == 0 else "On time"}</span></div><p class="hs-bf">Best for</p><p class="hs-q">{E(d["q"])}</p><h3 class="hs-h">{d["hd"]}</h3><p class="hs-d">{E(d["d"])}</p>'
                     f'<a class="btn" href="service-{d["slug"]}.html" data-mag><span class="lbl">Explore {E(d["name"])} →</span></a><p class="hs-tk">{tk}</p></div></article>')
    tools = [
        dict(cls='', badge='SG', tag=('Live on Aura Films', 'live'), h='Spend <em>guard.</em>',
             p='A daily check of what each campaign has spent against one total cap, so a small budget can’t run away from you.',
             li=['One cap across Google and Meta', 'A spend read-out every day', 'Pause rules agreed in advance', 'Nothing new runs without a yes'],
             link=('See it on Aura Films →', 'case-aura-films.html')),
        dict(cls=' d', badge='AI', tag=('In use', ''), h='AI search <em>kit.</em>',
             p='The markup and files that help search engines and AI assistants understand who you are, what you do and where you do it.',
             li=['Business and service schema', 'FAQ markup', 'An llms.txt summary', 'Honest sitemap dates'],
             link=('See AI & automation →', 'service-ai-automation.html')),
    ]
    tc = ''.join(f'<article class="pr-card{t["cls"]}" data-rv style="transition-delay:{k*110}ms"><div class="pr-top"><span class="pr-badge" aria-hidden="true">{"".join(f"<span>{ch}</span>" for ch in t["badge"])}</span>'
                 f'<span class="tagpill{" " + t["tag"][1] if t["tag"][1] else ""}">{E(t["tag"][0])}</span></div><h3>{t["h"]}</h3><p>{E(t["p"])}</p>'
                 f'<ul class="pr-list">{"".join(f"<li>{E(x)}</li>" for x in t["li"])}</ul><a class="arrow-link" href="{t["link"][1]}">{E(t["link"][0])}</a></article>' for k, t in enumerate(tools))
    body = f'''<section class="sv-hero" data-theme="light" aria-labelledby="sv-h">{eb("Services")}<div class="sv-row"><div><h1 class="h-xl" id="sv-h" data-split>Five skills, <em>one loop.</em></h1>
<p class="lede" data-rv>Each skill feeds the next: research shapes the pages, the pages carry the ads, and the ads and posts show what to fix next. Bring me in for one, or for the whole loop.</p></div>
<p class="sv-pick" data-rv><b aria-hidden="true">↓</b>Pick a sailing, or scroll</p></div>
<div class="sb sb-big" data-rv><div class="sb-top"><p class="sb-name"><i aria-hidden="true">{mark(' width="15" height="15"')}</i>Sailings</p><p class="sb-time"><span>Kingston<br>local time</span><b data-kclock="tiles">--:--</b></p></div>
<div class="sb-cols" aria-hidden="true"><span>Dock</span><span>Sailing to</span><span>Calling at</span><span>Status</span><span></span></div>{"".join(rows)}
<p class="sb-foot"><span>All sailings run on <b>one loop</b></span><span>Departing Kingston, Ontario · or scroll, every skill is below ↓</span></p></div></section>
<section class="hs" data-theme="light" aria-label="The five skills, one by one"><div class="hs-stage"><p class="hs-hint" aria-hidden="true">Keep scrolling →</p><div class="hs-track">{"".join(cards)}</div>
<div class="hs-prog" aria-hidden="true"><i></i></div></div></section>
<section class="pr dark" data-theme="dark" aria-labelledby="pr-h"><div class="pr-in"><div class="pr-head"><div>{eb("In the toolbox")}<h2 class="h-l" id="pr-h" data-split>Two tools I <em>ship</em> with.</h2></div>
<p class="lede" data-rv>Small, practical systems I built for my own client work. They come along on every project.</p></div><div class="pr-grid">{tc}</div></div></section>'''
    return page('services.html', 'Services · Joel Varghese', 'UX and web, ads and local search, social content, brand partnerships and AI automation, from Kingston, Ontario.', body)


def build_services():
    out = {'services.html': build_hub()}
    for s in SLUGS:
        out[f'service-{s}.html'] = service_page(s)
    return out
