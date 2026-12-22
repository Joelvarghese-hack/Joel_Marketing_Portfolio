"""Skills hub (sailings board + sideways ferry cards + Spend guard) and the five skill pages, each with its own scroll film."""
import json, os
from b_core import E, page, faq, mark, img, SEARCH, SKILLS
from b_home import DECK

# what each sailing "calls at" on the departures board (max 18 characters)
CALLS = {'ux-web': 'Interviews · Figma', 'design-brand': 'Logos · posters', 'social-content': 'Calendars · reels',
         'brand-partnerships': 'Research · pitches', 'ai-automation': 'Content · reports'}

S = {}
S['ux-web'] = dict(
    h1='Pages people can <em>actually use.</em>',
    lede='I find out how people really use a site, map the path they should take, then design and build the pages that get them there.',
    pill='My UX work comes from my St. Lawrence College UX program and live websites. Each case study says which is which.',
    steps=('From notes to page', ['The research', 'The wireframe', 'The screen', 'The test']),
    q='Find the booking form', hit=('✓', 'Found in two taps', 'Example usability check'), lev=['Ask', 'Sketch', 'Test'],
    why_h='Good pages answer <em>one question.</em>', why_l='Most visitors decide in seconds whether a page is worth their time. Clear pages keep them long enough to act.',
    why=[('Clarity', 'One job per page', 'Each page answers one question and points to one next step.'),
         ('Speed', 'Fast on a phone', 'Light pages that load quickly on a bus, not only on office Wi-Fi.'),
         ('Proof', 'Checked with people', 'Real people try real tasks before anything is called done.')],
    dlv=[('User interviews', 'Conversations with the people who use the site, or should.'), ('Journey maps', 'The path people take today, and the one they should.'),
         ('Wireframes in Figma', 'Page layouts the team can react to before anything is built.'), ('Usability checks', 'Real tasks, with notes on what tripped people up.')],
    turns=[('Listen', 'Interviews, focus groups and analytics show where people get stuck.'), ('Shape', 'Journey maps and wireframes, reviewed with the team.'), ('Check', 'Usability checks and fixes, then launch.')],
    tools=['Figma', 'Miro', 'Claude Code', 'HTML & CSS'], see=('City of Kingston grants portal', 'case-city-of-kingston.html'),
    faq=[('Do you build pages too, or only design them?', 'Both. I design in Figma and build simple, fast sites myself with AI-assisted coding. For bigger builds I hand developers clear, labelled designs.'),
         ('What’s the biggest research project you’ve run?', 'The City of Kingston grants portal: six municipalities compared, a focus group with five City staff, an 11-phase journey map and a 10-screen prototype.'),
         ('How do you test a design?', 'Small and often. A handful of people trying the same tasks usually shows the biggest problems early, while they’re cheap to fix.')],
    mq='USER INTERVIEWS ✳ JOURNEY MAPS ✳ WIREFRAMES ✳ USABILITY CHECKS ✳ FIGMA ✳ MIRO ✳ ',
)
S['design-brand'] = dict(
    h1='One look, <em>everywhere.</em>',
    lede='I design logos, style guides, posters, stage screens and social graphics, and I keep them all looking like one family.',
    pill='Some of these pieces were live, some were concept work. The design page labels each one.',
    steps=('From sketch to system', ['The sketch', 'The mark', 'The poster', 'The style guide']),
    q='One logo, every size', hit=('✓', 'Style guide ready', 'Colour, type, spacing, logo rules'), lev=['Mark', 'Colour', 'Type'],
    why_h='People trust what they <em>recognize.</em>', why_l='When every poster, page and post shares one look, people know who it’s from before they read a word.',
    why=[('System', 'Rules before pieces', 'Colours, type and spacing are set once, so every new piece starts halfway done.'),
         ('Distance', 'Readable from the back row', 'Posters and stage screens are checked at the size and distance people really see them.'),
         ('Care', 'The small things', 'Spacing, alignment and spelling get the same attention as the big idea.')],
    dlv=[('Logos and marks', 'Drawn to work in one colour, at any size.'), ('Style guides', 'Logo rules, colours and type on a few clear pages.'),
         ('Posters and print', 'Event posters, invitations, business cards and T-shirts.'), ('Event screens', 'Speaker banners, stage slides and live-stream graphics.')],
    turns=[('Brief', 'Who it’s for, where it will be seen and what it has to say.'), ('Explore', 'A few honest directions, then one gets sharper.'), ('Finish', 'Final files, sized and named so anyone can use them.')],
    tools=['Photoshop', 'Canva', 'Figma', 'Premiere Pro'], see=('Design work', 'case-design.html'),
    faq=[('What have you designed?', 'Eleven event graphics for the IMPACT 2K26 camp, live-stream screens for Sunday services, invitation and event posters, my own brand kit, and the Nova Solutions mark. The Design work page shows them all.'),
         ('Can you follow an existing brand guide?', 'Yes, and I enjoy it. A clear guide makes the work faster and the results more consistent.'),
         ('Which files do you hand over?', 'Print-ready PDFs, web-ready images and the editable source, named so the next person can find them.')],
    mq='LOGOS ✳ STYLE GUIDES ✳ POSTERS ✳ EVENT SCREENS ✳ SOCIAL GRAPHICS ✳ PHOTOSHOP ✳ CANVA ✳ ',
)
S['social-content'] = dict(
    h1='Posts that sound like <em>a person.</em>',
    lede='I plan the calendar, make the posters and reels, and write the captions, so a feed stays steady and sounds like the people behind it.',
    pill='I look after social media and posts for Aura Films, a Kingston photography studio, right now.',
    steps=('From shoot to post', ['The shoot', 'The edit', 'The caption', 'The post']),
    q='Write it the way you’d say it', hit=('✓', 'Friday’s post is ready', 'Example, waiting for a yes'), lev=['Plan', 'Make', 'Post'],
    why_h='A steady feed <em>builds trust.</em>', why_l='People check a brand’s social before they book, buy or donate. A quiet or messy feed costs trust, even if nobody says so.',
    why=[('Rhythm', 'A calendar that lasts', 'Fewer, better posts on a schedule the team can really keep.'),
         ('Voice', 'Words that sound human', 'Captions and on-screen text written the way the brand would say it out loud.'),
         ('Reuse', 'One shoot, many posts', 'Posters, reels and stories cut from the same real photos.')],
    dlv=[('Content calendars', 'A month at a glance: what goes out, where and when.'), ('Reels and posters', 'Seasonal posters and silent reels with on-screen text.'),
         ('Copywriting', 'Captions, hooks and calls to action, one clear ask each.'), ('Monthly read-out', 'What people saved, shared and replied to, in plain words.')],
    turns=[('Plan', 'Content pillars, a calendar and the shots we need.'), ('Make', 'Posters, reels and captions, approved before anything posts.'), ('Read', 'A monthly look at what worked, and what to change.')],
    tools=['Hootsuite', 'Canva', 'CapCut', 'Premiere Pro'], see=('Aura Films', 'case-aura-films.html'),
    faq=[('Which platforms do you know best?', 'Instagram and Facebook day to day, plus TikTok planning for Sandy Pines and Kasador. I’m certified in Hootsuite and social media marketing.'),
         ('Do you make the content or only plan it?', 'Both. I write captions, design posters and edit short reels, then put them on a calendar.'),
         ('Do you use AI to write posts?', 'For ideas and first drafts, yes. I edit every caption, and a person approves it before it goes out.')],
    mq='CONTENT CALENDARS ✳ POSTERS ✳ SILENT REELS ✳ CAPTIONS ✳ HOOTSUITE ✳ CANVA ✳ CAPCUT ✳ ',
)
S['brand-partnerships'] = dict(
    h1='Two brands, <em>one story.</em>',
    lede='I find partners who share an audience, work out what each side gets, and write the deck that makes it easy to say yes.',
    pill='I wrote sponsorship decks at Alchemist in Mumbai, and a full partnership plan for Kasador at college.',
    steps=('From city to table', ['The city', 'The street', 'The partner', 'The pitch']),
    q='Who shares our audience?', hit=('✓', 'A strong match', 'Same people, same values'), lev=['Research', 'Pitch', 'Launch'],
    why_h='The right partner <em>lends trust.</em>', why_l='A good partnership puts a brand in front of people who already trust someone else.',
    why=[('Reach', 'New, warm audiences', 'Their fans meet you through someone they already like.'),
         ('Fairness', 'Both sides win', 'Each partner can see exactly what they give and what they get.'),
         ('Story', 'One message, two voices', 'A launch that sounds like both brands.')],
    dlv=[('Audience research', 'Who each brand reaches, and where they overlap.'), ('Sponsorship decks', 'Clear levels, clear benefits, and a reason to care.'),
         ('Brand pitches', 'The problem, the insight and the plan, told in order.'), ('Launch plans', 'One shared plan for both brands’ channels.')],
    turns=[('Research', 'Find partners whose audience matches.'), ('Frame', 'A fair offer and a pitch both sides can say yes to.'), ('Launch', 'A shared plan, then a joint read-out.')],
    tools=['PowerPoint', 'Canva', 'Miro', 'Claude'], see=('Alchemist · Au-ntourage', 'case-alchemist.html'),
    faq=[('What have you pitched?', 'A five-city India tour for sitarist Anoushka Shankar, season four of the Delhi Theatre Festival, a music podcast concept, and brand pitches for Karcher and Coolberg.'),
         ('What was your role?', 'Project Associate at Alchemist in Mumbai, 2023 to 2024. I researched, wrote and built the decks, and I was the contact person on proposals.'),
         ('What makes a good partner?', 'An audience that overlaps with yours, values that match, and something useful to offer each other.')],
    mq='AUDIENCE RESEARCH ✳ SPONSORSHIP DECKS ✳ BRAND PITCHES ✳ LAUNCH PLANS ✳ CO-BRANDING ✳ ',
)
S['ai-automation'] = dict(
    h1='AI that handles <em>the busywork.</em>',
    lede='I use AI for the parts of marketing that eat the week: first drafts, images and video, report summaries and getting found in AI search.',
    pill='This website is an example. I directed the art, wrote with AI drafts and built it with AI-assisted coding.',
    steps=('From task to done', ['The task', 'The workflow', 'The draft', 'The approval']),
    q='Five captions, in our voice', hit=('✓', 'Drafts ready to review', 'A person approves every one'), lev=['Draft', 'Check', 'Approve'],
    why_h='Where AI in marketing is <em>heading.</em>',
    why_l='In Salesforce’s latest State of Marketing survey of 4,450 marketing decision makers, 78% said they need more personalized content than they can produce, and 75% are turning to AI to close that gap.',
    why_src=('Source: Salesforce, State of Marketing, Tenth Edition', 'https://www.salesforce.com/news/stories/state-of-marketing-2026/'),
    why=[('Content', 'One idea, many versions', 'A single post becomes a reel script, an email and five captions, each written for its own audience.'),
         ('Search', 'Being the answer', 'Clear facts, FAQ markup and schema help AI assistants describe a brand correctly.'),
         ('Creative', 'Images and video in hours', 'AI image and video tools turn a rough idea into something the team can see the same day.')],
    dlv=[('Content workflows', 'Reusable prompts for captions, emails and briefs, written in the brand’s voice.'), ('AI image and video', 'Concept art, product scenes and short clips, art-directed and checked.'),
         ('Report summaries', 'The month’s numbers, explained in a few plain sentences.'), ('AI search setup', 'Schema, FAQ markup and llms.txt, so assistants get the facts right.')],
    turns=[('Spot', 'Find the jobs that repeat every week.'), ('Build', 'A small workflow with clear steps and a person checking the output.'), ('Share', 'Notes the whole team can follow, so it doesn’t live in one person’s head.')],
    tools=['Claude', 'Claude Code', 'Gemini', 'Canva', 'CapCut'], see=('Bitlane Relocations', 'case-bitlane.html'),
    faq=[('Which AI tools do you use every day?', 'Claude for writing, planning and summaries. Claude Code for websites and small tools. Gemini for research and image work. Canva and CapCut to finish the pieces.'),
         ('How do you keep quality up?', 'AI writes the first draft, never the last one. I check facts, rewrite for voice, and label concept images as concepts.'),
         ('What about private information?', 'Customer details and confidential files stay out of public AI tools.')],
    mq='CONTENT WORKFLOWS ✳ AI IMAGE & VIDEO ✳ REPORT SUMMARIES ✳ AI SEARCH ✳ CLAUDE ✳ GEMINI ✳ ',
)

SLUGS = [s for s, _, _ in SKILLS]
DK = {d['slug']: d for d in DECK}
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')


def svn(cur):
    return '<nav class="svn" aria-label="Skills">' + ''.join(
        f'<a href="skill-{s}.html"{" aria-current=\"page\"" if s == cur else ""}>{E(n)}</a>' for s, n, _ in SKILLS) + '</nav>'


def svb(slug):
    s = S[slug]
    dl = ''.join(f'<li><i>{k+1:02d}</i><b>{E(t)}</b><p>{E(p)}</p></li>' for k, (t, p) in enumerate(s['dlv']))
    tu = ''.join(f'<li><i>{k+1:02d}</i><b>{E(t)}</b><p>{E(p)}</p></li>' for k, (t, p) in enumerate(s['turns']))
    tl = ''.join(f'<span>{E(a)}</span>' for a in s['tools'])
    return (f'<section class="svb" data-theme="dark" aria-label="Details"><div class="svb-mq" aria-hidden="true"><div class="mq" style="--dur:40s"><span>{E(s["mq"])*3}</span><span>{E(s["mq"])*3}</span></div></div>'
            f'<div class="svb-in">{svn(slug)}'
            f'<div class="svb-sec"><h2 data-split>What I <em>bring.</em></h2><ul class="dlv" data-rv>{dl}</ul></div>'
            f'<div class="svb-sec"><h2 data-split>How I work, in <em>three steps.</em></h2><ol class="turns" data-rv>{tu}</ol></div>'
            f'<div class="svb-sec"><h2 data-split>Tools I use <em>every week.</em></h2><div class="areas" data-rv>{tl}</div>'
            f'<p class="svb-see" data-rv><a class="btn" href="{s["see"][1]}" data-mag><span class="lbl">See it in {E(s["see"][0])} →</span></a></p></div>'
            f'{faq(s["faq"])}</div></section>')


def nx(slug):
    i = SLUGS.index(slug)
    n = SKILLS[(i + 1) % len(SKILLS)]
    return f'<a class="nx" href="skill-{n[0]}.html" data-theme="dark"><span class="nx-in"><small>Next up</small><b>{E(n[1])} <em>→</em></b></span></a>'


def why(slug):
    s = S[slug]
    cards = ''.join(f'<article class="why-card"><span class="num">{k+1:02d}</span><div class="tx"><small>{E(a)}</small><b>{E(b)}</b><p>{E(c)}</p></div></article>' for k, (a, b, c) in enumerate(s['why']))
    src = (f'<p class="why-src" data-rv><a href="{s["why_src"][1]}" target="_blank" rel="noopener">{E(s["why_src"][0])} ↗</a></p>' if s.get('why_src') else '')
    return (f'<section class="why" id="why" data-theme="light"><div class="why-in"><h2 data-split>{s["why_h"]}</h2>'
            f'<p class="lede" data-rv>{E(s["why_l"])}</p>{src}<div class="why-grid" data-rv>{cards}</div></div></section>')


def film(slug):
    """The scroll film that opens every skill page: the camera moves through a clay scene and lands on a screen, where the words type themselves."""
    s = S[slug]
    shop = slug == 'brand-partnerships'     # the harbour to shop flight, in daylight; the others are Kip's evening rooms
    d = 'media/seo' if shop else f'media/skills/{slug}'
    scr = json.load(open(os.path.join(ROOT, d, 'screen.json')))
    scp = json.load(open(os.path.join(ROOT, d, 'screen-p.json')))
    door_p = scp.pop('door', 0); scp.pop('ring', None)
    PQ = '(max-width: 600px) and (max-aspect-ratio: 4/5)'
    sty = ';'.join(f'--s{k[0]}:{v}%' for k, v in scr.items()) + ';' + ';'.join(f'--s{k[0]}-p:{v}%' for k, v in scp.items())
    alts = ''.join(f'<li data-sc-alt><i></i>{E(t)}</li>' for t in s['steps'][1])
    lev = ''.join(f'<span><b>{k+1}</b>{E(t)}</span>' for k, t in enumerate(s['lev']))
    mode = f'data-door="5.9" data-door-p="{door_p}"' if shop else 'data-cont'
    still = 'inside' if shop else 'end'
    vids = ''.join(f'<source data-src="{d}/{f}.mp4" type="video/mp4"{m}>' for f, m in (('fly-p', f' media="{PQ}"'), ('fly-480', ' media="(max-width: 900px) and (max-height: 500px)"'), ('fly', '')))
    return f'''<section class="sc{"" if shop else " dk"}" data-theme="{"light" if shop else "dark"}" data-screen='{json.dumps(scr)}' data-screen-p='{json.dumps(scp)}' data-pq="{PQ}" data-query="{E(s["q"])}" {mode} data-pin=".5" aria-label="{E(DK[slug]["name"])}">
<div class="sc-fly" data-sc="fly"><div class="sc-stage">
<div class="sc-cam" data-sc="cam"><div class="sc-plate" data-sc="plate" style="--pin:.5">
<picture><source media="{PQ}" srcset="{d}/poster-p.webp" width="1080" height="1920"><img class="sc-poster" src="{d}/poster.webp" alt="" width="1280" height="720" decoding="async" fetchpriority="high"></picture>
<picture><source media="{PQ}" srcset="{d}/{still}-p.webp" width="1080" height="1920"><img class="sc-still" src="{d}/{still}.webp" alt="" width="1920" height="1080" loading="lazy" decoding="async"></picture>
<video class="sc-video" data-sc="video" muted playsinline preload="none" aria-hidden="true">{vids}</video>
<div class="sc-screen" data-sc="screen" style="{sty}" aria-hidden="true"><div class="sc-screen-ui" data-sc="screen-ui">
<p class="sc-q">{SEARCH}<span data-sc="typed"></span><i class="sc-caret"></i></p>
<div class="sc-hit" data-sc="hit"><b>{s["hit"][0]}</b><div><strong>{E(s["hit"][1])}</strong><small>{E(s["hit"][2])}</small></div></div>
<div class="sc-levers">{lev}</div></div></div></div></div>
<div class="sc-shade" data-sc="shade"></div>
<div class="sc-copy" data-sc="copy"><div class="wrap"><h1>{s["h1"]}</h1><p class="lead">{E(s["lede"])}</p>
<div class="ctas"><a class="btn" href="{s["see"][1]}" data-mag><span class="lbl">See the work →</span></a><a class="btn btn-ghost" href="#why"><span class="lbl">Why it matters</span></a></div>
<p class="sc-pill">{E(s["pill"])}</p></div></div>
<div class="sc-alt" data-sc="alt" aria-hidden="true"><small>{E(s["steps"][0])}</small><ol>{alts}</ol></div>
<p class="sc-cap" data-sc="cap"></p>
<p class="sc-hint" data-sc="hint" aria-hidden="true">Scroll to step in<span>↓</span></p>
</div></div></section>'''


def skill_page(slug):
    d = DK[slug]
    return page(f'skill-{slug}.html', f'{d["name"]} · Skills · Joel Varghese', S[slug]['lede'], film(slug) + why(slug) + svb(slug) + nx(slug))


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
                     f'<span class="hs-st">{"Boarding" if i == 0 else "On time"}</span></div><p class="hs-bf">When it helps</p><p class="hs-q">{E(d["q"])}</p><h3 class="hs-h">{d["hd"]}</h3><p class="hs-d">{E(d["d"])}</p>'
                     f'<a class="btn" href="skill-{d["slug"]}.html" data-mag><span class="lbl">Explore {E(d["name"])} →</span></a><p class="hs-tk">{tk}</p></div></article>')
    spend = ''.join(f'<li>{E(x)}</li>' for x in ['One cap for the month or the project', 'A daily check against it', 'An early flag when things run hot', 'A plain-language update, no spreadsheet needed'])
    body = f'''<section class="sv-hero" data-theme="light" aria-labelledby="sv-h"><div class="sv-row"><div><h1 class="h-xl" id="sv-h" data-split>Five skills, one <em>crew.</em></h1>
<p class="lede" data-rv>Each one feeds the next. Research shapes the page, design gives it a look, content brings people to it, and AI keeps the small jobs moving.</p></div>
<p class="sv-pick" data-rv><b aria-hidden="true">↓</b>Pick a sailing, or scroll</p></div>
<div class="sb sb-big" data-rv><div class="sb-top"><p class="sb-name"><i aria-hidden="true">{mark(' width="15" height="15"')}</i>Sailings</p><p class="sb-time"><span>Kingston<br>local time</span><b data-kclock="tiles">--:--</b></p></div>
<div class="sb-cols" aria-hidden="true"><span>Dock</span><span>Sailing to</span><span>Calling at</span><span>Status</span><span></span></div>{"".join(rows)}
</div></section>
<section class="hs" data-theme="light" aria-label="The five skills, one by one"><div class="hs-stage"><p class="hs-hint" aria-hidden="true">Keep scrolling →</p><div class="hs-track">{"".join(cards)}</div>
<div class="hs-prog" aria-hidden="true"><i></i></div></div></section>
<section class="pr dark" data-theme="dark" aria-labelledby="pr-h"><div class="pr-in"><div class="pr-one"><div><h2 class="h-l" id="pr-h" data-split>On my desk <em>right now.</em></h2>
<p class="lede" data-rv>I’m building Spend guard with the help of AI. It’s a small tool that watches a budget, so nobody finds out about a problem at the end of the month.</p></div>
<article class="pr-card" data-rv><div class="pr-top"><span class="pr-badge" aria-hidden="true"><span>S</span><span>G</span></span><span class="tagpill live">In progress</span></div>
<h3>Spend <em>guard.</em></h3><p>It compares what’s been spent with the cap, every day, and says what it sees in one or two sentences.</p><ul class="pr-list">{spend}</ul>
<a class="arrow-link" href="skill-ai-automation.html">See AI & automation →</a></article></div></div></section>'''
    return page('skills.html', 'Skills · Joel Varghese', 'UX and web, design and brand, social content, partnerships and AI in marketing, by Joel Varghese in Kingston, Ontario.', body)


def build_services():
    out = {'skills.html': build_hub()}
    for s in SLUGS:
        out[f'skill-{s}.html'] = skill_page(s)
    return out
