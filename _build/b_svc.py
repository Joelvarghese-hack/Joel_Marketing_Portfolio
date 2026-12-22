"""Skills hub (sailings board + sideways ferry cards + Spend guard) and the five skill pages, each with its own scroll film."""
import json, os
from b_core import E, page, faq, mark, img, SEARCH, SKILLS
from b_home import DECK

# what each sailing "calls at" on the departures board (max 18 characters)
CALLS = {'ux-web': 'Interviews · Figma', 'design-brand': 'Logos · posters', 'social-content': 'Calendars · reels',
         'brand-partnerships': 'Research · pitches', 'ai-automation': 'Content · reports'}

S = {}
S['ux-web'] = dict(pin=.66,
    h1='Pages people can <em>actually use.</em>',
    lede='I find out how people really use a site, map the path they should take, then design and build the pages that get them there.',
    pill='My UX work comes from my St. Lawrence College UX program and live websites. Each case study says which is which.',
    steps=('From notes to page', [('The research', 'I talk to the people who use the site and write down where they get stuck.'), ('The wireframe', 'I sketch the path in Figma, so the team can react before anything is built.'), ('The screen', 'The sketch becomes a real page, checked on a phone first.'), ('The test', 'People try a few real tasks. Whatever trips them up gets fixed before launch.')]),
    q='Find the booking form', hit=('✓', 'Found in two taps', 'Example usability check'), lev=['Ask', 'Sketch', 'Test'],
    why_h='Clear pages matter <em>more now.</em>', why_l='Employers are asking for UX by name, and Ontario sets a legal bar for accessible websites. Both come down to the same thing: pages people can use.',
    stats=[('AA', 'The WCAG 2.0 accessibility level Ontario requires on public websites of organizations with 50 or more employees.', ('Government of Ontario', 'https://www.ontario.ca/page/how-make-websites-accessible')), ('66%', 'of Canadian marketing and creative leaders say missing skills are delaying projects. UX and UI design is on the list of skills employers want.', ('Robert Half Canada, 2027 Salary Guide', 'https://www.roberthalf.com/ca/en/insights/research/marketing-and-creative-salary-guide-trends'))],
    why=[('Clarity', 'One job per page', 'Each page answers one question and points to one next step.'), ('Research', 'Decisions with a reason', 'For the City of Kingston project, we studied six municipalities and ran a focus group with City staff before drawing a screen.'), ('Access', 'Works for everyone', 'Contrast, text size, alt text and keyboard use are checked while the page is being made, not after.'), ('Speed', 'Fast on a phone', 'Light pages that load quickly on a bus, not only on office Wi-Fi.'), ('Build', 'From Figma to a live page', 'I build simple sites myself with AI-assisted coding, so a good design doesn’t sit in a queue.'), ('Proof', 'Checked with people', 'Real people try real tasks before anything is called done.')],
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
    steps=('From sketch to system', [('The sketch', 'I start with a few honest directions, not one polished guess.'), ('The mark', 'The best idea gets simpler until it works tiny, large and in one colour.'), ('The poster', 'Then it goes to work on a poster, a stage screen and a post.'), ('The style guide', 'Colours, type and spacing go into a short guide, so the next piece matches.')]),
    q='One logo, every size', hit=('✓', 'Style guide ready', 'Colour, type, spacing, logo rules'), lev=['Mark', 'Colour', 'Type'],
    why_h='Design work is <em>growing up.</em>', why_l='Teams need fewer one-off graphics and more systems: one look that works on a phone, a poster, a stage screen and a short video.',
    stats=[('66%', 'of Canadian marketing and creative leaders say missing skills are delaying their projects.', ('Robert Half Canada, 2027 Salary Guide', 'https://www.roberthalf.com/ca/en/insights/research/marketing-and-creative-salary-guide-trends')), ('Top 10', 'Motion design, creative direction and brand strategy are among the skills Canadian employers say they want.', ('Robert Half Canada, 2027 Salary Guide', 'https://www.roberthalf.com/ca/en/insights/research/marketing-and-creative-salary-guide-trends'))],
    why=[('System', 'Rules before pieces', 'Colours, type and spacing are set once, so every new piece starts halfway done.'), ('Range', 'One idea, every size', 'The same look carries from a phone post to a poster to a wide screen at the back of a hall.'), ('Motion', 'Designs that move', 'Live-stream screens, silent reels and logo reveals, made to be read in a few seconds.'), ('Distance', 'Readable from the back row', 'Posters and stage screens are checked at the size and distance people really see them.'), ('Handover', 'Files others can use', 'Clear names, editable sources and layouts the next person can open and change.'), ('Care', 'The small things', 'Spacing, alignment and spelling get the same attention as the big idea.')],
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
    steps=('From shoot to post', [('The shoot', 'One visit, planned around the photos and clips the month needs.'), ('The edit', 'Posters and short reels, cut for phones and clear with the sound off.'), ('The caption', 'Written the way the brand would say it out loud, with one clear ask.'), ('The post', 'Approved first, then scheduled. The replies get read too.')]),
    q='Write it the way you’d say it', hit=('✓', 'Friday’s post is ready', 'Example, waiting for a yes'), lev=['Plan', 'Make', 'Post'],
    why_h='Short video is <em>everyday media now.</em>', why_l='Most Canadians online watch short clips, and the big platforms are still where people check a brand before they book, buy or donate.',
    stats=[('72%', 'of Canadians online watch short vertical video on apps like YouTube, Instagram and TikTok.', ('Media Technology Monitor, 2026', 'https://www.newswire.ca/news-releases/mtm-fall-2025-sneak-peek-highlights-streaming-competition-multitasking-and-short-form-video-growth-in-canada-863836805.html')), ('71%', 'use Facebook every week. YouTube follows with 61% and Instagram with 52%.', ('Angus Reid Institute, 2026', 'https://angusreid.org/the-state-of-social-media-in-canada/'))],
    why=[('Video', 'Short, tall, sound off', 'Reels with on-screen text, so the message lands on a bus or in a waiting room.'), ('Rhythm', 'A calendar that lasts', 'Fewer, better posts on a schedule the team can really keep.'), ('Voice', 'Words that sound human', 'Captions written the way the brand would say it out loud.'), ('Season', 'Posts that match the moment', 'Mother’s Day, graduation, holiday minis: planned weeks ahead, not the night before.'), ('Reuse', 'One shoot, many posts', 'Posters, reels and stories cut from the same real photos.'), ('Reading', 'What people did with it', 'Saves, shares and replies tell me more than likes, so they decide what we make next.')],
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
    steps=('From city to table', [('The city', 'Who lives here, what they love, and which brands they already trust.'), ('The street', 'Where two audiences meet: an event, a shop, a playlist.'), ('The partner', 'The same people, the same values, and something to offer each other.'), ('The pitch', 'One deck that shows what each side gives and what it gets.')]),
    q='Who shares our audience?', hit=('✓', 'A strong match', 'Same people, same values'), lev=['Research', 'Pitch', 'Launch'],
    why_h='Partnerships are <em>on the rise.</em>', why_l='Canadian brands put billions into sponsorship and plan to spend more next year. They all expect a clear answer to one question: what do we get for it?',
    stats=[('$4.7B', 'was spent on sponsorship in Canada, according to the latest national study.', ('Canadian Sponsorship Landscape Study, via Retail Insider, 2026', 'https://retail-insider.com/retail-insider/2026/08/canadian-sponsorship-spending-reaches-4-7b-as-industry-study-marks-20-years/')), ('+12%', 'is how much sponsors and event owners expect spending to grow next year.', ('Canadian Sponsorship Landscape Study, via Retail Insider, 2026', 'https://retail-insider.com/retail-insider/2026/08/canadian-sponsorship-spending-reaches-4-7b-as-industry-study-marks-20-years/'))],
    why=[('Fit', 'The right match first', 'Overlapping audiences and shared values come before any logo goes on a banner.'), ('Fairness', 'Both sides win', 'Each partner can see exactly what they give and what they get.'), ('Experience', 'More than a logo', 'Ideas people can join in with at the event, not only a name on the wall.'), ('Story', 'One message, two voices', 'A launch that sounds like both brands.'), ('Proof', 'A read-out at the end', 'What we’ll count is agreed before the event, so the results are easy to share.'), ('Local', 'Kingston has the crowds', 'Tourism Kingston counted 2.8 million visitors in 2025. That’s an audience worth sharing.')],
    dlv=[('Audience research', 'Who each brand reaches, and where they overlap.'), ('Sponsorship decks', 'Clear levels, clear benefits, and a reason to care.'),
         ('Brand pitches', 'The problem, the insight and the plan, told in order.'), ('Launch plans', 'One shared plan for both brands’ channels.')],
    turns=[('Research', 'Find partners whose audience matches.'), ('Frame', 'A fair offer and a pitch both sides can say yes to.'), ('Launch', 'A shared plan, then a joint read-out.')],
    tools=['PowerPoint', 'Canva', 'Miro', 'Claude'], see=('Alchemist · Au-ntourage', 'case-alchemist.html'),
    faq=[('What have you pitched?', 'A five-city India tour for sitarist Anoushka Shankar, season four of the Delhi Theatre Festival, a music podcast concept, and brand pitches for Karcher and Coolberg.'),
         ('What was your role?', 'Project Associate at Alchemist in Mumbai, 2023 to 2024. I researched, wrote and built the decks, and I was the contact person on proposals.'),
         ('What makes a good partner?', 'An audience that overlaps with yours, values that match, and something useful to offer each other.')],
    mq='AUDIENCE RESEARCH ✳ SPONSORSHIP DECKS ✳ BRAND PITCHES ✳ LAUNCH PLANS ✳ CO-BRANDING ✳ ',
)
S['ai-automation'] = dict(pin=.6,
    h1='AI that handles <em>the busywork.</em>',
    lede='I use AI for the parts of marketing that eat the week: first drafts, images and video, monthly reports and sorting what customers say.',
    pill='This website is an example. I directed the art, wrote with AI drafts and built it with AI-assisted coding.',
    steps=('From task to done', [('The task', 'A job that comes back every week: captions, a report, a pile of reviews.'), ('The workflow', 'I write the steps, the brand voice and the facts the AI is allowed to use.'), ('The draft', 'AI makes the first version in minutes: words, images or a summary of the numbers.'), ('The approval', 'I check the facts and fix the voice, and a person signs off.')]),
    q='Five captions, in our voice', hit=('✓', 'Drafts ready to review', 'A person approves every one'), lev=['Draft', 'Check', 'Approve'],
    why_h='What Canada uses AI for <em>in marketing.</em>', why_l='Canadian marketers are past the testing stage. This is where AI is being used now, and what I do with it.',
    stats=[('51%', 'of Canadian marketers use AI at work every day or more often, up from 41% a year earlier.', ('Canadian Marketing Association, 2026', 'https://techintelpro.com/news/AI/Enterprise-AI/cma-launches-2026-ai-readiness-report-for-marketers')), ('29%', 'now use it for advanced work, up from 19%. Only 22% still stick to the basics.', ('Canadian Marketing Association, 2026', 'https://techintelpro.com/news/AI/Enterprise-AI/cma-launches-2026-ai-readiness-report-for-marketers')), ('3×', 'The share of Canadian businesses using AI has tripled in two years, from 6.1% to 19.2%.', ('Statistics Canada, 2026', 'https://www150.statcan.gc.ca/n1/pub/11-621-m/11-621-m2026010-eng.htm'))],
    why_src=('Card figures: Statistics Canada, second quarter of 2026', 'https://www150.statcan.gc.ca/n1/pub/11-621-m/11-621-m2026010-eng.htm'), why_src2=('Ipsos for TD, June 2025', 'https://www.ipsos.com/en-ca/canadian-small-business-owners-embracing-ai-wide-variety-functions'),
    why=[('Content', 'First drafts in the brand’s voice', 'Marketing content was the top AI use (49%) in a 2025 Ipsos survey of Canadian small business owners. I write the prompts, supply the facts and edit every line.'), ('Numbers', 'Reports people will read', 'Data analysis is the most common AI use in Canadian businesses that have it (36.6%). I turn a month of numbers into a short, plain summary, then check it against the source.'), ('Listening', 'Reviews and comments, sorted', 'Text analysis comes second (34.5%). AI groups comments by theme, and I read the ones that matter.'), ('Automation', 'Routine jobs that run themselves', 'Among young Canadian businesses that use AI, 52% use it to automate marketing. I set up small workflows for calendars, captions and monthly reports.'), ('Answers', 'Chat replies that stay true', '28.2% use chat assistants. They’re only as good as what they’re told, so I write the clear facts, the FAQs and the limits.'), ('Creative', 'Images and video to react to', 'Rough ideas become pictures and short clips the same day. The art and films on this site were made this way, with me directing.')],
    dlv=[('Content workflows', 'Reusable prompts for captions, emails and briefs, written in the brand’s voice.'), ('AI image and video', 'Concept art, product scenes and short clips, art-directed and checked.'),
         ('Report summaries', 'The month’s numbers, explained in a few plain sentences.'), ('Customer feedback, sorted', 'Reviews and comments grouped by theme, with the few that need a reply on top.')],
    turns=[('Spot', 'Find the jobs that repeat every week.'), ('Build', 'A small workflow with clear steps and a person checking the output.'), ('Share', 'Notes the whole team can follow, so it doesn’t live in one person’s head.')],
    tools=['Claude', 'Claude Code', 'Gemini', 'Canva', 'CapCut'], see=('Bitlane Relocations', 'case-bitlane.html'),
    faq=[('Which AI tools do you use every day?', 'Claude for writing, planning and summaries. Claude Code for websites and small tools. Gemini for research and image work. Canva and CapCut to finish the pieces.'),
         ('How do you keep quality up?', 'AI writes the first draft, never the last one. I check facts, rewrite for voice, and label concept images as concepts.'),
         ('What about private information?', 'Customer details and confidential files stay out of public AI tools.')],
    mq='CONTENT WORKFLOWS ✳ AI IMAGE & VIDEO ✳ REPORT SUMMARIES ✳ CUSTOMER FEEDBACK ✳ CLAUDE ✳ GEMINI ✳ ',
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
    cards = ''.join(f'<article class="why-card"><div class="tx"><small>{E(a)}</small><b>{E(b)}</b><p>{E(c)}</p></div></article>' for k, (a, b, c) in enumerate(s['why']))
    stats = ''.join(f'<li><b>{E(n)}</b><p>{E(t)}</p><a href="{u}" target="_blank" rel="noopener">{E(l)} ↗</a></li>' for n, t, (l, u) in s['stats'])
    src = ''.join(f'<a href="{s[k][1]}" target="_blank" rel="noopener">{E(s[k][0])} ↗</a>' for k in ('why_src', 'why_src2') if s.get(k))
    return (f'<section class="why" id="why" data-theme="light"><div class="why-in"><h2 data-split>{s["why_h"]}</h2>'
            f'<p class="lede" data-rv>{E(s["why_l"])}</p><ul class="why-st n{len(s["stats"])}" data-rv>{stats}</ul>'
            f'<div class="why-grid" data-rv>{cards}</div>{f"""<p class="why-src" data-rv>{src}</p>""" if src else ""}</div></section>')


def film(slug):
    """The scroll film that opens every skill page: the camera moves through a clay scene and lands on a screen, where the words type themselves."""
    s = S[slug]
    shop = slug == 'brand-partnerships'     # the harbour to shop flight, in daylight; the others are Kip's evening rooms
    d = 'media/seo' if shop else f'media/skills/{slug}'
    scr = json.load(open(os.path.join(ROOT, d, 'screen.json')))
    scp = json.load(open(os.path.join(ROOT, d, 'screen-p.json')))
    door_p = scp.pop('door', 0); scp.pop('ring', None)
    rgb = scr.pop('rgb', None); scp.pop('rgb', None)
    PQ = '(max-aspect-ratio: 4/5)'
    sty = ';'.join(f'--s{k[0]}:{v}%' for k, v in scr.items()) + ';' + ';'.join(f'--s{k[0]}-p:{v}%' for k, v in scp.items())
    sts = ''.join(f'<li class="sc-step{" on" if k == 0 else ""}"><b>{E(t)}</b><p>{E(p)}</p></li>' for k, (t, p) in enumerate(s['steps'][1]))
    lev = ''.join(f'<span><b>{k+1}</b>{E(t)}</span>' for k, t in enumerate(s['lev']))
    mode = f'data-door="{5.9 / 11.875:.3f}" data-door-p="{(door_p or 5.9) / 11.875:.3f}"' if shop else ''
    for f, a in (('fly', ''), ('fly-p', '-p')):     # frames packed by tools/film.py; without them the scene still moves, from the opening picture to the last one
        j = os.path.join(ROOT, d, f + '.json')
        if os.path.exists(j):
            mode += f' data-film{a}="{d}/{f}" data-n{a}="{json.load(open(j))["n"]}"'
    still = 'inside' if shop else 'end'
    return f'''<section class="sc{"" if shop else " dk"}" data-theme="{"light" if shop else "dark"}" data-screen='{json.dumps(scr)}' data-screen-p='{json.dumps(scp)}' data-pq="{PQ}" data-query="{E(s["q"])}" {mode} data-pin="{s.get('pin', .5)}" data-rgb="{','.join(map(str, rgb or (244, 240, 231)))}" aria-label="{E(DK[slug]["name"])}">
<div class="sc-fly" data-sc="fly"><div class="sc-stage">
<div class="sc-cam" data-sc="cam"><div class="sc-plate" data-sc="plate" style="--pin:.5">
<picture><source media="{PQ}" srcset="{d}/poster-p.webp" width="1080" height="1920"><img class="sc-poster" src="{d}/poster.webp" alt="" width="1280" height="720" decoding="async" fetchpriority="high"></picture>
<picture><source media="{PQ}" srcset="{d}/{still}-p.webp" width="1080" height="1920"><img class="sc-still" src="{d}/{still}.webp" alt="" width="1920" height="1080" loading="lazy" decoding="async"></picture>
<canvas class="sc-film" data-sc="film" width="1280" height="720" aria-hidden="true"></canvas>
<div class="sc-screen" data-sc="screen" style="{sty}" aria-hidden="true"><div class="sc-screen-ui" data-sc="screen-ui">
<p class="sc-q">{SEARCH}<span data-sc="typed"></span><i class="sc-caret"></i></p>
<div class="sc-hit" data-sc="hit"><b>{s["hit"][0]}</b><div><strong>{E(s["hit"][1])}</strong><small>{E(s["hit"][2])}</small></div></div>
<div class="sc-levers">{lev}</div></div></div></div></div>
<div class="sc-shade" data-sc="shade"></div>
<div class="sc-copy" data-sc="copy"><div class="wrap"><h1>{s["h1"]}</h1><p class="lead">{E(s["lede"])}</p>
<div class="ctas"><a class="btn" href="{s["see"][1]}" data-mag><span class="lbl">See the work →</span></a><a class="btn btn-ghost" href="#why"><span class="lbl">Why it matters</span></a></div>
<p class="sc-pill">{E(s["pill"])}</p></div></div>
<div class="sc-steps" data-sc="steps"><p class="sc-st">{E(s["steps"][0])}</p><ol>{sts}</ol><div class="sc-segs" aria-hidden="true"><span><i></i></span><span><i></i></span><span><i></i></span><span><i></i></span></div></div>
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
