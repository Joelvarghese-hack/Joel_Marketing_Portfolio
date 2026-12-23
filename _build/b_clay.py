"""The clay scene that opens each skill page: the words, the stops and the colours. The objects live in clay/*.js, the scroll in js/45-clay.js."""
from b_core import E

BUOY = 'case-'
# th = light or dark words per stop, bg = the wall behind each stop
SC = {
    'ux-web': dict(bg='#dceaf3 #dceaf3 #e9dcc6 #e9dcc6 #0b2438', th='light light light light dark', tabs=['Start', 'Structure', 'Words', 'Pictures', 'Live'],
        h1='Websites that feel <em>expensive.</em>', lede='I design them and I code them, fast. Scroll, and one of mine goes from clay to live.',
        caps=[('First, the bones.', 'I talk to the people who’ll use it, then block out the page: what comes first, what can wait and what can go.', []),
              ('Then the words.', 'Headlines, buttons and forms in plain language, set in type that sounds like the brand.', []),
              ('Then the pictures.', 'Colour, photos and motion, picked so it looks like this brand and nobody else.', []),
              ('Then it’s live.', 'This is Aura Films, a Kingston photography studio. I designed it, built it and run its social too.', [('See Aura Films', 'case-aura-films.html'), ('Bitlane, in preview', 'case-bitlane.html')])]),
    'design-brand': dict(bg='#dceaf3 #2c1f10 #1a1617 #eef8f7', th='light dark dark light', tabs=['All three', 'Aura Films', 'Bitlane', 'Joel'],
        h1='One look, <em>everywhere.</em>', lede='A logo, a few colours, the right type, and rules that hold them together. I made the three brands on this table.',
        caps=[('Aura Films', 'A soft, cinematic mark for a Kingston photography studio, with warm colours that let the photos do the talking.', [('See the Aura Films work', 'case-aura-films.html')]),
              ('Bitlane', 'The last letter is a moving truck. You read the name first, then you spot it, and then you can’t unsee it.', [('See the Bitlane identity', 'case-design.html#bitlane-identity')]),
              ('And my own', 'A J that can stand alone, four colours and one typeface, used on everything from a business card to this portfolio’s first kit.', [('See my brand kit', 'case-design.html#brand-kit')])]),
    'social-content': dict(bg='#dceaf3 #c5deec #dceaf3 #f4e6d2', th='light light light light', tabs=['The wheel', 'One idea', 'The month', 'The replies'],
        h1='One idea, <em>a month of posts.</em>', lede='I plan the calendar, make the posters and reels, write the captions and answer the people who reply.',
        caps=[('It starts with one idea.', 'For Sandy Pines Wildlife, a college project, it was this: spring babies need help. Every post hangs off that.', []),
              ('It fills the calendar.', 'The announcement, the faces, the reminders and the last-day nudge, each on the day it does the most good.', []),
              ('Then I answer people.', 'Comments get a real reply in the brand’s own voice. The ones you see here are examples.', [('See the Sandy Pines campaign', 'case-sandy-pines.html'), ('Aura Films, live now', 'case-aura-films.html')])]),
    'influencer': dict(bg='#0b2438 #0b2438 #113350 #113350', th='dark dark dark dark', tabs=['The crowd', 'The match', 'The brief', 'Live'],
        h1='The right creator, <em>in their own words.</em>', lede='Somewhere in this crowd are the few people your audience already listens to. Finding them is my job.',
        caps=[('Find the fit.', 'Who follows them, how they talk, and whether the brand would feel at home there. Follower counts come last.', []),
              ('Brief them well.', 'One page: the goal, the message, the must-haves and the dates. The words stay theirs.', []),
              ('Keep it on schedule.', 'Every draft, link and date, tracked until the post is live. I did this at Alchemist in Mumbai, on Instagram and YouTube.', [('See the Alchemist work', 'case-alchemist.html')])]),
    'brand-partnerships': dict(bg='#a9d6ec #a9d6ec #a9d6ec #14405f', th='light light light dark', tabs=['Two shores', 'Shared crowd', 'The pitch', 'The bridge'],
        h1='Two brands, <em>one story.</em>', lede='A coffee roaster and a band don’t look like neighbours, until you notice they share the same people.',
        caps=[('Find the shared crowd.', 'I research who each brand’s people are, where they go and what they already love.', []),
              ('Make it easy to say yes.', 'One deck that shows what each side gives and gets. These two are real: a five-city tour and a theatre festival.', [('See the decks', 'case-alchemist.html#anoushka')]),
              ('Build the bridge.', 'One plan, one date, one story told from both sides. I wrote one like this for Kasador, a Kingston band, at college.', [('See the Kasador plan', 'case-kasador.html')])]),
    'ai-automation': dict(bg='#0b2438 #0b2438 #0b2438 #0f2d45 #14405f', th='dark dark dark dark dark', tabs=['Loose ends', 'Wired up', 'Your yes', 'Friday', 'Assistant'],
        h1='The busywork, <em>handled.</em>', lede='I build automations that move the small jobs along, and assistants that answer the easy questions.',
        caps=[('Small jobs, joined up.', 'A message comes in, gets sorted, and there’s already a reply drafted by the time you see it.', []),
              ('Nothing leaves without a yes.', 'A person checks anything that matters. Until then, the line stays dark.', []),
              ('On Friday, it reports back.', 'The replies go out, the sheet fills itself in, and the week becomes one page you can read in a minute.', []),
              ('And an assistant for the rest.', 'It answers from your own notes. When it isn’t sure, it asks a person. Both of these are examples of what I build.', [('A tool I’m building now', 'skills.html#pr-h')])]),
}


def clay(slug, name, see):
    s = SC[slug]
    n = len(s['caps']) + 1
    assert len(s['bg'].split()) == len(s['th'].split()) == len(s['tabs']) == n, slug
    caps = ''
    for h, p, links in s['caps']:
        a = ''.join(f'<a class="btn{" btn-ghost" if k else ""}" href="{u}"><span class="lbl">{E(t)} →</span></a>' for k, (t, u) in enumerate(links))
        caps += f'<div class="clay-cap"><h2>{E(h)}</h2><p>{E(p)}</p>{f"<div class=ctas>{a}</div>" if a else ""}</div>'
    tabs = ''.join(f'<button type="button"{" aria-current=\"true\"" if k == 0 else ""}>{E(t)}</button>' for k, t in enumerate(s['tabs']))
    return f'''<section class="clay" data-sk="{slug}" data-theme="{s['th'].split()[0]}" data-bg="{s['bg']}" data-th="{s['th']}" style="--bg:{s['bg'].split()[0]};--n:{n}" aria-label="{E(name)}"><div class="clay-stage">
<img class="clay-still" src="media/clay/{slug}.webp" alt="" width="1280" height="800" loading="lazy" decoding="async"><canvas class="clay-cv" aria-hidden="true"></canvas>
<div class="clay-w"><div class="clay-cap clay-hero"><h1>{s['h1']}</h1><p>{E(s['lede'])}</p><div class="ctas"><a class="btn" href="{see[1]}"><span class="lbl">See the work →</span></a><a class="btn btn-ghost" href="#can"><span class="lbl">What I can do</span></a></div></div>{caps}</div>
<div class="clay-tabs" role="group" aria-label="Steps">{tabs}</div></div></section>'''


def rounds(turns):
    """Three stops, then round again: Kip rides a clay cargo bike and the box fills up on the way (js/46-loop.js)."""
    li = ''.join(f'<li><b>{E(t)}</b><p>{E(p)}</p></li>' for t, p in turns)
    pic = lambda k: f'<i class="rn-in rn-{k}"></i>'
    return (f'<div class="rn"><div class="rn-stage"><div class="rn-head"><h2 data-split>Three stops, <em>then round again.</em></h2><p>Kip picks up the work at every stop, so the box is fuller each time.</p></div>'
            f'<div class="rn-world" aria-hidden="true"><div class="rn-road"></div><div class="rn-road rn-signs"></div><i class="rn-sh"></i><div class="rn-bike">{pic("c1")}{pic("c2")}{pic("c3")}<i class="rn-film"></i></div></div>'
            f'<div class="rn-foot"><ol class="rn-cards">{li}</ol><p class="rn-back">What I learn at stop three starts the next trip.</p></div><div class="rn-bar" aria-hidden="true"><i></i></div></div></div>')
