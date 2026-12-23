"""Skills hub (sailings board + sideways ferry cards + Spend guard) and the six skill pages: a clay scene, what Joel can do, how the work goes."""
import os
from b_core import E, page, faq, mark, img, SKILLS
from b_home import DECK
from b_clay import clay, rounds

# what each sailing "calls at" on the departures board (max 18 characters)
CALLS = {'ux-web': 'Interviews · Figma', 'design-brand': 'Logos · posters', 'social-content': 'Calendars · reels',
         'influencer': 'Creators · briefs', 'brand-partnerships': 'Research · pitches', 'ai-automation': 'Content · reports'}

C = 'media/cases/'
# can = tiles: (what I can do, one plain line, the work behind it, link, picture, width, extra class)
S = {}
S['ux-web'] = dict(
    lede='I design websites and I code them, fast: research, wireframes, words, pictures and the finished page.',
    pill='My UX work comes from my St. Lawrence College UX program and live websites. Each case study says which is which.',
    can_h='What I can do <em>for your site.</em>',
    can=[('Design and build the website', 'Designed, written and coded by me, with AI-assisted coding, so it looks expensive and gets done fast.', 'Aura Films, live now', 'case-aura-films.html', C + 'aura/site-gallery.webp', 7, ''),
         ('Make it work on a phone first', 'Big buttons, short pages, and forms you can finish with one thumb.', 'Bitlane, in preview', 'case-bitlane.html', 'media/thumbs/bitlane.webp', 5, 'solid'),
         ('Design it in Figma', 'Wireframes and clickable prototypes that people can try before anyone writes code.', 'Ten-screen prototype', 'case-city-of-kingston.html', C + 'kingston/proto-review-scoring.webp', 5, ''),
         ('Talk to the people who use it', 'I plan and run interviews and focus groups, then turn the notes into a short list of what to fix first.', 'City of Kingston, college project', 'case-city-of-kingston.html', C + 'kingston/journey-map.webp', 7, ''),
         ('Write the words on it', 'Headings, buttons and forms in plain language, so nobody has to guess what happens next.', 'Bitlane services page', 'case-bitlane.html', C + 'bitlane/site-services.webp', 6, ''),
         ('Untangle a messy process', 'Five tools and a lot of email became one clear path, with every step on one map.', 'City of Kingston grants portal', 'case-city-of-kingston.html', C + 'kingston/proto-grant-details.webp', 6, '')],
    turns=[('Listen', 'Interviews, focus groups and analytics show where people get stuck.'), ('Shape', 'Journey maps and wireframes, reviewed with the team.'), ('Check', 'Usability checks and fixes, then launch.')],
    tools=['Figma', 'Miro', 'Claude Code', 'HTML & CSS'], see=('Aura Films', 'case-aura-films.html'),
    faq=[('Do you build pages too, or only design them?', 'Both. I design in Figma and build simple, fast sites myself with AI-assisted coding. For bigger builds I hand developers clear, labelled designs.'),
         ('What’s the biggest research project you’ve run?', 'The City of Kingston grants portal: six municipalities compared, a focus group with five City staff, an 11-phase journey map and a 10-screen prototype.'),
         ('How do you test a design?', 'Small and often. A handful of people trying the same tasks usually shows the biggest problems early, while they’re cheap to fix.')],
    mq='WEB DESIGN ✳ WEB CODING ✳ WIREFRAMES ✳ USER INTERVIEWS ✳ JOURNEY MAPS ✳ FIGMA ✳ CLAUDE CODE ✳ ',
)
S['design-brand'] = dict(
    lede='I design logos, style guides, posters, stage screens and social graphics, and I keep them all looking like one family.',
    pill='Aura Films, Bitlane and my own come first. The design page says which pieces were live and which were practice.',
    can_h='Brands I’ve <em>built.</em>',
    can=[('Aura Films, a photography studio', 'A soft, cinematic mark and warm colours, carried from the logo to the website and every post.', 'See the Aura Films brand', 'case-aura-films.html', C + 'design/mark-aura.webp', 7, ''),
         ('Bitlane, a moving company', 'A name you read, then a truck you spot. Two colours that stand out on a busy road.', 'See the Bitlane identity', 'case-design.html#bitlane-identity', C + 'tiles/bitlane-kit.webp', 5, 'solid'),
         ('Joel, my own brand', 'A J that stands alone, four colours, one typeface, and a card you’d keep.', 'See my brand kit', 'case-design.html#brand-kit', C + 'design/kit-card-1.webp', 5, ''),
         ('A whole event, start to finish', 'Posters, speaker cards, stage screens, recaps and thank-you posts that clearly belong together.', 'IMPACT 2K26, eleven pieces', 'case-design.html#impact', C + 'impact/speaker-2.webp', 7, ''),
         ('A logo that holds up anywhere', 'Tiny, huge and in one colour, with rules for using it.', 'Nova Solutions mark', 'case-design.html#logos', C + 'design/mark-nova.webp', 6, ''),
         ('One idea, a full set', 'A poster, a cover and a row of posts that say the same thing in different ways.', 'Fender, practice work', 'case-design.html#fender', C + 'design/fender-set.webp', 6, 'fit')],
    turns=[('Brief', 'Who it’s for, where it will be seen and what it has to say.'), ('Explore', 'A few honest directions, then one gets sharper.'), ('Finish', 'Final files, sized and named so anyone can use them.')],
    tools=['Photoshop', 'Canva', 'Figma', 'Premiere Pro'], see=('Design work', 'case-design.html'),
    faq=[('What have you designed?', 'Eleven event graphics for the IMPACT 2K26 camp, live-stream screens for Sunday services, invitation and event posters, my own brand kit, and the Nova Solutions mark. The Design work page shows them all.'),
         ('Can you follow an existing brand guide?', 'Yes, and I enjoy it. A clear guide makes the work faster and the results more consistent.'),
         ('Which files do you hand over?', 'Print-ready PDFs, web-ready images and the editable source, named so the next person can find them.')],
    mq='LOGOS ✳ STYLE GUIDES ✳ POSTERS ✳ EVENT SCREENS ✳ SOCIAL GRAPHICS ✳ PHOTOSHOP ✳ CANVA ✳ ',
)
S['social-content'] = dict(
    lede='I plan the calendar, make the posters and reels, write the captions and answer the people who reply.',
    pill='I look after social media and posts for Aura Films, a Kingston photography studio, right now.',
    can_h='What I can do <em>for your feed.</em>',
    can=[('Run the page day to day', 'I plan it, post it and answer the people who write back.', 'Aura Films, live now', 'case-aura-films.html', C + 'aura/hero.webp', 7, ''),
         ('Edit the reels', 'Short, tall videos with words on screen, so they work with the sound off.', 'Aura Films reels', 'case-aura-films.html', C + 'tiles/reels.webp', 5, 'solid'),
         ('Write lines people remember', '“Mr. Owl is watching you.” One idea, one clear ask, in the brand’s own voice.', 'Sandy Pines, college project', 'case-sandy-pines.html', C + 'tiles/owl.webp', 5, ''),
         ('Plan a whole campaign', 'Every post on one calendar, from the first announcement to the last-day reminder.', 'Sandy Pines spring fundraiser', 'case-sandy-pines.html', C + 'sandy-pines/deck-calendar.webp', 7, ''),
         ('Design posts that match', 'An eagle, a bear, a duck and a fawn. Four posts, clearly one campaign.', 'Sandy Pines posts', 'case-sandy-pines.html', C + 'tiles/sandy-posts.webp', 6, ''),
         ('Cover an event', 'Speaker announcements before, session recaps during and thank-you posts after.', 'IMPACT 2K26', 'case-design.html#impact', C + 'tiles/impact-set.webp', 6, '')],
    turns=[('Plan', 'Content pillars, a calendar and the shots we need.'), ('Make', 'Posters, reels and captions, approved before anything posts.'), ('Read', 'A monthly look at what worked, and what to change.')],
    tools=['Hootsuite', 'Canva', 'CapCut', 'Premiere Pro'], see=('Aura Films', 'case-aura-films.html'),
    faq=[('Which platforms do you know best?', 'Instagram and Facebook day to day, plus TikTok planning for Sandy Pines and Kasador. I’m certified in Hootsuite and social media marketing.'),
         ('Do you make the content or only plan it?', 'Both. I write captions, design posters and edit short reels, then put them on a calendar.'),
         ('Do you use AI to write posts?', 'For ideas and first drafts, yes. I edit every caption, and a person approves it before it goes out.')],
    mq='CONTENT CALENDARS ✳ POSTERS ✳ SILENT REELS ✳ CAPTIONS ✳ HOOTSUITE ✳ CANVA ✳ CAPCUT ✳ ',
)
S['influencer'] = dict(
    lede='I find creators who fit the audience, write the brief, and keep track of every post until it’s live.',
    pill='I did this at Alchemist in Mumbai, for client brands on Instagram and YouTube.',
    can_h='What I can do <em>with creators.</em>',
    can=[('Find creators who fit', 'Who follows them, how they talk, and whether the brand would feel at home there. Follower counts come last.', 'Alchemist, Mumbai', 'case-alchemist.html', 'media/skills/influencer/tile-1.webp', 7, ''),
         ('Reach out', 'A short, personal first message: who we are, why them, and what we have in mind.', 'Alchemist, Mumbai', 'case-alchemist.html', 'media/skills/influencer/tile-2.webp', 5, 'solid'),
         ('Write the brief', 'The goal, the message, the must-haves and the dates on one page. Never a script.', 'Alchemist, Mumbai', 'case-alchemist.html', 'media/skills/influencer/tile-3.webp', 5, ''),
         ('Keep every post on schedule', 'Drafts, approvals, links and go-live dates in one place, so nothing goes missing.', 'Alchemist, Mumbai', 'case-alchemist.html', 'media/skills/influencer/end.webp', 7, ''),
         ('Build a pitch around creators', 'Creator videos that show the product at work, backed by a competitor review and a channel audit.', 'Kärcher pitch', 'case-alchemist.html#karcher', C + 'alchemist/karcher-goals.webp', 6, 'fit'),
         ('Mix creators into the bigger plan', 'Social posts, creators and offline events that all carry one message.', 'Coolberg pitch', 'case-alchemist.html#coolberg', C + 'alchemist/coolberg-1.webp', 6, '')],
    turns=[('Match', 'A short list of creators, with a reason next to every name.'), ('Brief', 'One page they can read in two minutes, and a person to call.'), ('Track', 'Every draft, date and link, followed until the post is live.')],
    tools=['Instagram', 'YouTube', 'Canva', 'PowerPoint', 'Claude'], see=('Alchemist · Au-ntourage', 'case-alchemist.html'),
    faq=[('Where have you done this?', 'At Alchemist in Mumbai, from 2023 to 2024. I worked on influencer campaigns for client brands on Instagram and YouTube: creator outreach, written briefs, and keeping track of deliverables and deadlines.'),
         ('How do you choose a creator?', 'Audience first, then tone, then size. I’d rather pick a smaller creator people trust than a big one they scroll past.'),
         ('Do you write the script for them?', 'No. I write the goal, the one message and the must-haves. The words should sound like the creator.')],
    mq='CREATOR RESEARCH ✳ OUTREACH ✳ CAMPAIGN BRIEFS ✳ DELIVERABLES ✳ INSTAGRAM ✳ YOUTUBE ✳ ',
)
S['brand-partnerships'] = dict(
    lede='I find partners who share an audience, work out what each side gets, and write the deck that makes it easy to say yes.',
    pill='I wrote sponsorship decks at Alchemist in Mumbai, and a full partnership plan for Kasador at college.',
    can_h='What I can <em>put together.</em>',
    can=[('A sponsorship deck', 'The story, the audience, the plan and what each sponsor gets, in an order that makes sense.', 'Anoushka Shankar, five-city tour', 'case-alchemist.html#anoushka', C + 'alchemist/anoushka-map.webp', 8, ''),
         ('Audience research', 'Who they are, where they go and what they already love.', 'Kärcher pitch', 'case-alchemist.html#karcher', C + 'alchemist/karcher-audience.webp', 4, 'fit'),
         ('A version for one sponsor', 'Same event, new angle, written for the one person who has to say yes.', 'Anoushka Shankar tour', 'case-alchemist.html#anoushka', C + 'alchemist/anoushka-stage.webp', 4, 'solid'),
         ('A festival pitch', 'Three days of theatre, explained so a brand can see its own place in it.', 'Delhi Theatre Festival', 'case-alchemist.html#dtf', C + 'alchemist/dtf-elements.webp', 8, ''),
         ('A pairing of two brands', 'A Kingston band and a coffee roaster, with one plan for both.', 'Kasador, college project', 'case-kasador.html', 'media/thumbs/kasador.webp', 6, ''),
         ('A brand pitch', 'The problem, the insight and the plan, in that order, with sample work at the end.', 'Coolberg pitch', 'case-alchemist.html#coolberg', C + 'alchemist/coolberg-cover.webp', 6, '')],
    turns=[('Research', 'Find partners whose audience matches.'), ('Frame', 'A fair offer and a pitch both sides can say yes to.'), ('Launch', 'A shared plan, then a joint read-out.')],
    tools=['PowerPoint', 'Canva', 'Miro', 'Claude'], see=('Alchemist · Au-ntourage', 'case-alchemist.html'),
    faq=[('What have you pitched?', 'A five-city India tour for sitarist Anoushka Shankar, season four of the Delhi Theatre Festival, a music podcast concept, and brand pitches for Kärcher and Coolberg.'),
         ('What was your role?', 'Project Associate at Alchemist in Mumbai, 2023 to 2024. I researched, wrote and built the decks, and I was the contact person on proposals.'),
         ('What makes a good partner?', 'An audience that overlaps with yours, values that match, and something useful to offer each other.')],
    mq='AUDIENCE RESEARCH ✳ SPONSORSHIP DECKS ✳ BRAND PITCHES ✳ LAUNCH PLANS ✳ CO-BRANDING ✳ ',
)
S['ai-automation'] = dict(
    lede='I build automations that move the small weekly jobs along, and assistants that answer the easy questions, with a person checking anything that matters.',
    pill='The jobs that come back every week are the ones worth handing over. This website is an example too: I directed it and built it with AI-assisted coding.',
    can_h='Assistants and <em>automations.</em>',
    can=[('Automations for the weekly busywork', 'New message in, reply drafted, sheet filled, report on Friday. Nothing goes out until a person says yes.', 'Spend guard, in progress', 'skills.html#pr-h', 'media/clay/tile-flow.webp', 7, ''),
         ('Assistants that know your notes', 'They answer the easy questions from your own pages, and hand the tricky ones to a person.', 'Ask me about one', 'contact.html', 'media/clay/tile-assistant.webp', 5, 'solid'),
         ('Websites and small tools', 'From design to a working site with AI-assisted coding, checked page by page on a phone.', 'Bitlane, in preview', 'case-bitlane.html', C + 'bitlane/site-hero.webp', 5, ''),
         ('3D scenes and scroll films', 'The ferry ride on the home page is a clay world made in Blender with AI-written code, and me directing.', 'Take the ferry ride', 'index.html#ride', 'media/ride/d-poster.webp', 7, ''),
         ('One idea, many formats', 'One brief becomes captions, a poster idea and a video script. I edit every version.', 'How I run social', 'skill-social-content.html', 'media/clay/tile-month.webp', 6, ''),
         ('Research, faster', 'Long reports and notes, sorted and summed up, with the sources kept so anyone can check.', 'Notes from the desk', 'insights.html', 'media/insights/ai-in-marketing.webp', 6, '')],
    turns=[('Spot', 'Find the jobs that repeat every week.'), ('Build', 'A small workflow with clear steps and a person checking the output.'), ('Share', 'Notes the whole team can follow, so it doesn’t live in one person’s head.')],
    tools=['Claude', 'Claude Code', 'Gemini', 'Blender', 'Canva', 'CapCut'], see=('Bitlane Relocations', 'case-bitlane.html'),
    faq=[('Which AI tools do you use every day?', 'Claude for writing, planning and summaries. Claude Code for websites and small tools. Gemini for research and image work. Canva and CapCut to finish the pieces.'),
         ('How do you keep quality up?', 'AI writes the first draft, never the last one. I check facts, rewrite for voice, and label concept images as concepts.'),
         ('What about private information?', 'Customer details and confidential files stay out of public AI tools.')],
    mq='AUTOMATIONS ✳ ASSISTANTS ✳ WEEKLY REPORTS ✳ AI-ASSISTED WEBSITES ✳ 3D SCENES ✳ CLAUDE ✳ GEMINI ✳ BLENDER ✳ ',
)
SLUGS = [s for s, _, _ in SKILLS]
DK = {d['slug']: d for d in DECK}
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')


def svn(cur):
    return '<nav class="svn" aria-label="Skills">' + ''.join(
        f'<a href="skill-{s}.html"{" aria-current=\"page\"" if s == cur else ""}>{E(n)}</a>' for s, n, _ in SKILLS) + '</nav>'


def svb(slug):
    s = S[slug]
    tl = ''.join(f'<span>{E(a)}</span>' for a in s['tools'])
    return (f'<section class="svb" data-theme="dark" aria-label="Details"><div class="svb-mq" aria-hidden="true"><div class="mq" style="--dur:40s"><span>{E(s["mq"])*3}</span><span>{E(s["mq"])*3}</span></div></div>'
            f'<div class="svb-in">{svn(slug)}</div>{rounds(s["turns"])}<div class="svb-in svb-two">'
            f'<div class="svb-sec"><h2 data-split>Tools I use <em>every week.</em></h2><div class="areas" data-rv>{tl}</div>'
            f'<p class="svb-see" data-rv><a class="btn" href="{s["see"][1]}" data-mag><span class="lbl">See it in {E(s["see"][0])} →</span></a></p></div>'
            f'{faq(s["faq"])}</div></section>')


def nx(slug):
    i = SLUGS.index(slug)
    n = SKILLS[(i + 1) % len(SKILLS)]
    return f'<a class="nx" href="skill-{n[0]}.html" data-theme="dark"><span class="nx-in"><small>Next up</small><b>{E(n[1])} <em>→</em></b></span></a>'


def can(slug):
    s, li = S[slug], []
    for t, p, lab, href, im, w, cls in s['can']:
        pos = ' style="--pos:50% 78%"' if im.endswith('speaker-2.webp') else ''     # keeps the date line in, the half logo out
        pic = f'<span class="cn-im{" fit" if cls == "fit" else ""}"{pos}>{img(im, "", 900, 600)}</span>' if im else ''
        li.append(f'<li class="cn-t w{w} {"solid" if cls == "solid" else ""}{"" if im else " text"}"><a href="{href}">{pic}<span class="cn-tx"><b>{E(t)}</b><span>{E(p)}</span><i>{E(lab)}<span aria-hidden="true">&nbsp;→</span></i></span></a></li>')
    return (f'<section class="cn" id="can" data-theme="light" aria-labelledby="cn-h"><div class="cn-in"><h2 id="cn-h" data-split>{s["can_h"]}</h2><p class="cn-lead" data-rv>{E(s["pill"])}</p><ul class="cn-g" data-rv>{"".join(li)}</ul></div></section>')


def skill_page(slug):
    d = DK[slug]
    return page(f'skill-{slug}.html', f'{d["name"]} · Skills · Joel Varghese', S[slug]['lede'], clay(slug, d['name'], S[slug]['see']) + can(slug) + svb(slug) + nx(slug))


def build_hub():
    n = len(DECK)
    rows = []
    for i, d in enumerate(DECK):
        st = 'Boarding' if i == 0 else 'On time'
        fl = lambda t, pad, dl: f'<span class="flap" data-text="{E(t.upper())}" data-pad="{pad}" data-delay="{dl}"></span>'
        rows.append(f'<a class="sb-row{" on" if i == 0 else ""}" href="#sail-{d["slug"]}"><span class="no">{fl(f"{i+1:02d}", 2, i*120)}</span>'
                    f'<span class="nm">{fl("Influencers" if d["slug"] == "influencer" else d["name"], 16, 60 + i*120)}</span><span class="what">{fl(CALLS[d["slug"]], 18, 140 + i*120)}</span>'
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
    body = f'''<section class="sv-hero" data-theme="light" aria-labelledby="sv-h"><div class="sv-row"><div><h1 class="h-xl" id="sv-h" data-split>Six skills, one <em>crew.</em></h1>
<p class="lede" data-rv>Each one feeds the next. Research shapes the page, design gives it a look, content and creators bring people to it, and AI keeps the small jobs moving.</p></div>
<p class="sv-pick" data-rv><b aria-hidden="true">↓</b>Pick a sailing, or scroll</p></div>
<div class="sb sb-big" data-rv><div class="sb-top"><p class="sb-name"><i aria-hidden="true">{mark(' width="15" height="15"')}</i>Sailings</p><p class="sb-time"><span>Kingston<br>local time</span><b data-kclock="tiles">--:--</b></p></div>
<div class="sb-cols" aria-hidden="true"><span>Dock</span><span>Sailing to</span><span>Calling at</span><span>Status</span><span></span></div>{"".join(rows)}
</div></section>
<section class="hs" data-theme="dark" aria-label="The six skills, one by one"><div class="hs-stage"><p class="hs-hint" aria-hidden="true">Keep scrolling →</p><div class="hs-track">{"".join(cards)}</div>
<div class="hs-prog" aria-hidden="true"><i></i></div></div></section>
<section class="pr dark" data-theme="dark" aria-labelledby="pr-h"><div class="pr-in"><div class="pr-one"><div><h2 class="h-l" id="pr-h" data-split>On my desk <em>right now.</em></h2>
<p class="lede" data-rv>I’m building Spend guard with the help of AI. It’s a small tool that watches a budget, so nobody finds out about a problem at the end of the month.</p></div>
<article class="pr-card" data-rv><div class="pr-top"><span class="pr-badge" aria-hidden="true"><span>S</span><span>G</span></span><span class="tagpill live">In progress</span></div>
<h3>Spend <em>guard.</em></h3><p>It compares what’s been spent with the cap, every day, and says what it sees in one or two sentences.</p><ul class="pr-list">{spend}</ul>
<a class="arrow-link" href="skill-ai-automation.html">See AI & automation →</a></article></div></div></section>'''
    return page('skills.html', 'Skills · Joel Varghese', 'UX and web, design and brand, social content, influencer marketing, partnerships and AI in marketing, by Joel Varghese in Kingston, Ontario.', body)


def build_services():
    out = {'skills.html': build_hub()}
    for s in SLUGS:
        out[f'skill-{s}.html'] = skill_page(s)
    return out
