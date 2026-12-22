"""The 3D scroll scene on each skill page. Every piece is a solid object with keyframes; js/45-x3.js plays them with the scroll.
Units: the stage is about 1000 wide and 880 high, 0,0 is the middle, y points down, z points at the visitor."""
import json, math
from b_core import E

M = 'media/cases/'


def K(t, x=0, y=0, z=0, rx=0, ry=0, rz=0, s=1, o=1):
    return [round(float(v), 3) for v in (t, x, y, z, rx, ry, rz, s, o)]


def turn(v, rx, ry, rz):
    """Where a point on a tilted board ends up (same order as the browser: X, then Y, then Z)."""
    x, y, z = v
    a, b, c = (math.radians(q) for q in (rx, ry, rz))
    x, y = x * math.cos(c) - y * math.sin(c), x * math.sin(c) + y * math.cos(c)
    x, z = x * math.cos(b) + z * math.sin(b), -x * math.sin(b) + z * math.cos(b)
    y, z = y * math.cos(a) - z * math.sin(a), y * math.sin(a) + z * math.cos(a)
    return x, y, z


class Scene:
    def __init__(self, side, at, length):
        self.k, self.side, self.at, self.len = {}, side, at, length

    def p(self, k, w, h, f, html='', cls='', th=0, a=0, lin=False, c=None, kids='', zi=None, nk=False):
        """One piece: size in units, keyframes, content, thickness (layers), idle float, linear timing, wipe, child pieces."""
        d = {'f': f}
        if a:
            d['a'] = a
        if lin:
            d['l'] = 1
        if c:
            d['c'] = c
        if zi is not None:
            d['zi'] = zi
        if nk:      # keep the full width on phones
            d['nk'] = 1
        self.k[k] = d
        rim = ''.join(f'<i class="x3-th" style="--n:{n + 1}"></i>' for n in range(th))
        return f'<div class="x3-p {cls}" data-k="{k}" style="--w:{w};--h:{h};--t2:{th}">{rim}{html}{kids}</div>'


def pic(src, w=0, h=0, cls='', lab=''):
    return f'<span class="x3-f {cls}"><img data-src="{src}" alt="" draggable="false"></span>' + (f'<b class="x3-lab">{E(lab)}</b>' if lab else '')


def phone(inner):
    return f'<span class="x3-f x3-ph"><span class="x3-scr">{inner}</span></span>'


def scr(src):
    return f'<img data-src="{src}" alt="" draggable="false">'


def clip(src, poster):
    return f'<video data-src="{src}" poster="{poster}" muted loop playsinline preload="none"></video>'


BACK = '<span class="x3-f x3-bk"></span>'
ICON = {
    'cook': '<path d="M5 26h26a13 13 0 0 1-26 0zM31 27h12M12 17c0-3 3-3 3-6M20 17c0-3 3-3 3-6"/>',
    'travel': '<path d="M8 14h32v24H8zM18 14V9h12v5M8 24h32"/>',
    'fix': '<path d="M10 10h20v9H10zM20 19v22M30 13h8"/>',
    'music': '<path d="M18 36V11l20-4v25"/><circle cx="13" cy="36" r="5"/><circle cx="33" cy="32" r="5"/>',
    'run': '<path d="M7 34h34v-6L28 23l-6-11H7zM7 28h34M17 16h5M19 21h5"/>',
    'laugh': '<circle cx="24" cy="24" r="17"/><path d="M15 27a9 9 0 0 0 18 0zM17 18v2M31 18v2"/>',
    'book': '<path d="M24 13c-5-4-11-4-16-3v27c5-1 11-1 16 3 5-4 11-4 16-3V10c-5-1-11-1-16 3zM24 13v27"/>',
    'home': '<path d="M7 24 24 9l17 15M12 21v19h24V21M20 40V29h8v11"/>',
    'cup': '<path d="M9 17h25v12a11 11 0 0 1-11 11h-3A11 11 0 0 1 9 29zM34 21h3a5 5 0 0 1 0 10h-3M16 7v4M23 7v4"/>',
    'bulb': '<path d="M24 6a13 13 0 0 0-7 24v5h14v-5a13 13 0 0 0-7-24zM19 41h10"/>',
    'tick': '<path d="m11 25 9 9 18-20"/>',
}


def ic(n, cls=''):
    return f'<svg class="x3-ic {cls}" viewBox="0 0 48 48" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round">{ICON[n]}</svg>'


HEART = '<svg viewBox="0 0 48 44" aria-hidden="true"><path d="M24 42C10 32 3 24 3 14.500A11 11 0 0 1 24 9.500 11 11 0 0 1 45 14.500C45 24 38 32 24 42z" fill="currentColor"/></svg>'.replace('.500', '.5')


def heart(s, k, f, w, cls=''):
    return s.p(k, w, w * .92, f, f'<i class="x3-h b">{HEART}</i><i class="x3-h m">{HEART}</i><i class="x3-h">{HEART}</i>', 'x3-heart ' + cls, a=7)


# ---------------------------------------------------------------- 1. UX & web: a page taken apart, layer by layer, and put back together
def ux():
    s = Scene('l', [0, .26, .45, .69], 4.7)
    note = lambda k, t, x, y, r, txt, c: s.p(k, 150, 118, [K(0, x, y, 1100, 0, 0, r + 50), K(t, x, y, 1100, 0, 0, r + 50), K(t + .05, x, y, 26, 0, 0, r), K(1, x, y, 26, 0, 0, r)], f'<span class="x3-f"><b>{txt}</b></span>', 'x3-note ' + c, th=1)
    notes = note('n1', .07, -205, -70, -7, 'Who uses it?', 'c1') + note('n2', .095, 20, 55, 5, 'Where do they stop?', 'c2') + note('n3', .12, 235, -80, 9, 'What do they need?', 'c3')
    layers = (s.p('proto', 720, 450, [K(0, z=0), K(.03, z=0), K(.15, z=-150), K(.25, z=-150), K(.36, z=-14), K(.449, z=-14), K(.45, z=16), K(1, z=16)],
                  pic(M + 'kingston/proto-dashboard.webp', lab='Prototype'), 'x3-screen', c=[[0, 1], [.44, 1], [.45, 0], [.47, 0], [.62, 1], [1, 1]])
              + s.p('wire', 720, 450, [K(0, z=22), K(.03, z=22), K(.15, z=60), K(.25, z=60), K(.36, z=0), K(1, z=0)], pic(M + 'kingston/wire-dashboard.webp', lab='Wireframe'), 'x3-screen', th=3)
              + s.p('scan', 8, 500, [K(0, -360, 0, 30, o=0), K(.462, -360, 0, 30, o=0), K(.47, -360, 0, 30), K(.62, 360, 0, 30), K(.632, 360, 0, 30, o=0), K(1, 360, 0, 30, o=0)], '<span class="x3-f"></span>', 'x3-scan', lin=True)
              + s.p('map', 720, 450, [K(0, z=44), K(.03, z=44), K(.15, z=270), K(.25, z=270), K(.36, 260, -1150, 420, -30, 20, 14), K(.362, 260, -1150, 420, -30, 20, 14, 1, 0), K(1, 260, -1150, 420, 0, 0, 0, 1, 0)], pic(M + 'kingston/journey-map.webp', lab='Journey map'), 'x3-screen', th=3, kids=notes))
    h = s.p('slab', 0, 0, [K(0, 0, 70, 0, 60, 0, -40, .84), K(.05, 0, 90, 0, 60, 0, -32, .82), K(.17, 0, 110, 0, 57, 0, -30, .8), K(.25, 0, 100, 0, 50, 0, -26, .84), K(.36, 0, 0, 0, 16, -20, -2, 1.12), K(.46, 0, 0, 0, 8, -16, 0, 1.16),
                           K(.63, 0, 0, 0, 5, 15, 0, 1.16), K(.67, 0, 0, 0, 3, 8, 0, 1.12), K(.79, 0, -1000, -500, 40, 0, 0, 1), K(1, 0, -1000, -500, 40, 0, 0, 1)], kids=layers)
    h += s.p('live', 760, 475, [K(0, 1300, 0, -500, 0, -60, o=0), K(.64, 1300, 0, -500, 0, -60, o=0), K(.645, 1300, 0, -500, 0, -60), K(.79, 0, -60, -60, 0, -9), K(1, 0, -60, -60, 0, 9)], pic(M + 'aura/site-home.webp'), 'x3-screen x3-lap', th=4)
    h += s.p('ph1', 216, 456, [K(0, 300, 1000, 200, o=0), K(.72, 300, 1000, 200, 0, -70, o=0), K(.725, 300, 1000, 200, 0, -70), K(.86, 318, 92, 210, 0, -20), K(1, 318, 92, 210, 0, -6)], phone(scr(M + 'aura/site-phone.webp')), 'x3-phone', th=6)
    h += s.p('ph2', 216, 456, [K(0, -300, 1000, 200, o=0), K(.76, -300, 1000, 200, 0, 70, o=0), K(.765, -300, 1000, 200, 0, 70), K(.9, -318, 112, 210, 0, 22), K(1, -318, 112, 210, 0, 12)], phone(scr(M + 'bitlane/site-phone.webp')), 'x3-phone', th=6)
    return s, h


# ---------------------------------------------------------------- 2. Design & brand: a walk through a hanging gallery, ending at a wall of logos
def design():
    s = Scene('b', [0, .3, .5, .74], 4.9)
    wall = [('impact/impact-poster', 1, 384, 480), ('impact/speaker-1', 0, 600, 338), ('impact/worship', 1, 384, 480), ('impact/recap-1', 1, 384, 480),
            ('design/sunday-3', 0, 600, 338), ('design/sunday-1', 0, 600, 338), ('design/church-1', 1, 384, 480),
            ('design/church-2', 1, 400, 463), ('design/fender-poster', 1, 392, 487), ('design/kit-card-1', 0, 520, 317)]
    gap, go, h = 640, 7600, ''
    for i, (src, _, w, hh) in enumerate(wall):
        sd = -1 if i % 2 == 0 else 1
        z0 = -500 - i * gap
        x = sd * (455 if w < 500 else 560)
        z = lambda t: z0 + go * min(t, .84) / .84
        far = max(0, (-3900 - z0) / go * .84)
        near = min(1, (900 - z0) / go * .84)
        f = [K(0, x, -20, z(0), 0, -sd * 34, 0, 1, 0 if far > 0 else 1)]
        if far > 0:
            f += [K(far, x, -20, z(far), 0, -sd * 34, 0, 1, 0), K(far + .06, x, -20, z(far + .06), 0, -sd * 34)]
        f += [K(near, x, -20, z(near), 0, -sd * 34), K(min(1, near + .004), x, -20, z(near), 0, -sd * 34, 0, 1, 0), K(1, x, -20, z(near), 0, -sd * 34, 0, 1, 0)]
        h += s.p(f'g{i}', w, hh, f, '<i class="x3-cord"></i><i class="x3-cord r"></i>' + pic(M + src + '.webp'), 'x3-post', th=3, a=5, lin=True)
    marks = [('nova', -1, -1), ('joel', 1, -1), ('aura', -1, 1), ('bitlane', 1, 1)]
    for i, (m, cx, cy) in enumerate(marks):
        x, y, t = cx * 182, cy * 138, .75 + i * .028
        h += s.p(f'm{i}', 390, 292, [K(0, x, y, -3400, 0, 180, 0, 1, 0), K(.64, x, y, -3400, 0, 180, 0, 1, 0), K(.66, x, y, -3200, 0, 180), K(t, x, y, -700, 0, 180), K(t + .1, x, y, 0, 0, 0, 0, .87), K(1, x, y, 40, 0, 0, 0, .87)],
                 pic(f'{M}design/mark-{m}.webp') + BACK, 'x3-mark', th=4, nk=True)
    return s, h


# ---------------------------------------------------------------- 3. Social & content: a month fills up, the posts lift off and circle the phone
def social():
    s = Scene('r', [0, .29, .55, .74], 4.8)
    A, Y0 = (56, 0, -17), 120
    cells = ''.join(f'<i>{d}</i>' for d in range(1, 29))
    h = s.p('cal', 790, 560, [K(0, 0, Y0, 0, 58, 0, -26), K(.06, 0, Y0, 0, *A), K(.29, 0, Y0, 0, *A), K(.41, 0, 1700, -200, 70, 0, -30), K(.412, 0, 1700, -200, 70, 0, -30, 1, 0), K(1, 0, 1700, -200, 70, 0, -30, 1, 0)],
            f'<span class="x3-f"><b>One month</b><span class="x3-days">{cells}</span></span>', 'x3-cal', th=5)
    posts = [('sandy-pines/post-1', 230, 230, 1, 0), ('sandy-pines/post-7', 200, 250, 4, 0), ('impact/recap-1', 200, 250, 2, 1), ('sandy-pines/post-2', 230, 230, 5, 1),
             ('sandy-pines/post-5', 200, 250, 0, 2), ('sandy-pines/post-3', 230, 230, 3, 2), ('sandy-pines/post-8', 200, 250, 6, 2), ('impact/thank-you', 200, 250, 4, 3)]
    n, R = len(posts), 410
    for i, (src, w, hh, c, r) in enumerate(posts):
        lx, ly, lz = turn((-333 + c * 111, -142 + r * 119, 14), *A)
        ly += Y0
        t0 = .02 + i * .024
        f = [K(0, lx * 1.5, ly - 1000, lz + 300, 10, 40, 60, .6), K(t0, lx * 1.5, ly - 1000, lz + 300, 10, 40, 60, .6), K(t0 + .055, lx, ly, lz, *A, .42), K(.295, lx, ly, lz, *A, .42)]
        a0 = i / n * 360 - 60

        def ring(t, k=1.):
            a = a0 + (t - .3) * 1150
            q = math.radians(a)
            return (R * math.sin(q) * k, -10 + 46 * math.cos(q), R * math.cos(q) * k, 0, a, 0)
        t = .39
        while t < .575 + i * .012:
            f.append(K(t, *ring(t), .92))
            t += .015
        e = ring(t)
        f += [K(t + .075, e[0] * .9 - 60, -960, 260, 30, e[4] + 160, 24, .9), K(min(1, t + .077), e[0], -960, 260, 0, 0, 0, 1, 0), K(1, 0, -900, 500, 0, 0, 0, 1, 0)]
        h += s.p(f'p{i}', w, hh, f, pic(M + src + '.webp') + BACK, 'x3-post', th=2)
    h += s.p('phone', 286, 596, [K(0, 0, 1100, 0, 0, 90, 0, 1, 0), K(.3, 0, 1100, 0, 0, 90, 0, 1, 0), K(.305, 0, 1100, 0, 0, 90), K(.41, 0, 0, 0, 0, -14, 0, .92), K(.56, 0, 0, 0, 0, 14, 0, .92), K(.67, 0, 0, 160, 0, -10, 0, 1.06), K(.735, 0, 0, 160, 0, 6, 0, 1.06), K(.83, -170, 0, 60, 0, 24), K(1, -170, 0, 60, 0, 14)],
             phone(clip(M + 'aura/reel-brand.mp4', M + 'aura/reel-brand.webp')), 'x3-phone', th=7)
    pop = lambda k, t, x, y, z, ry, w, hh, html, cls: s.p(k, w, hh, [K(0, -120, y, 40, 0, 0, 0, .1, 0), K(t, -120, y, 40, 0, 0, 0, .1, 0), K(t + .01, -110, y, 50, 0, 60, 0, .2), K(t + .07, x, y, z, 0, ry), K(1, x + 14, y - 8, z + 30, 0, ry * .5)], html, cls, th=2, a=6)
    h += pop('b1', .75, 190, -210, 130, -18, 330, 104, '<span class="x3-f"><i class="x3-av"></i><span class="x3-ln"><i></i><i></i></span></span>', 'x3-bub')
    h += pop('b2', .79, 236, -70, 170, -14, 330, 104, '<span class="x3-f"><i class="x3-av o"></i><b>Thank you! Talk soon.</b></span>', 'x3-bub me')
    h += pop('b3', .835, 176, 84, 200, -16, 300, 92, f'<span class="x3-f">{ic("tick")}<b>Posted, on time</b></span>', 'x3-bub ok')
    for i, (x, y, w, t) in enumerate([(-10, -330, 92, .78), (330, -330, 66, .82), (120, 250, 76, .84), (-360, 230, 60, .87)]):
        h += heart(s, f'h{i}', [K(0, -150, -60, 40, 0, 0, 0, .1, 0), K(t, -150, -60, 40, 0, 0, 0, .1, 0), K(t + .01, -150, -60, 40, 0, 0, 0, .1), K(t + .09, x, y, 190, 0, 380, -12 + 8 * i), K(1, x, y - 30, 190, 0, 360, -6 + 8 * i)], w)
    return s, h


# ---------------------------------------------------------------- 4. Influencer marketing: a casting wall, one match, the brief, the post, the tracker
def influencer():
    s = Scene('l', [0, .28, .51, .75], 4.8)
    kinds = [('travel', 'Travel', 'c1'), ('fix', 'DIY', 'c2'), ('music', 'Music', 'c3'), ('run', 'Fitness', 'c2'), ('cook', 'Home cooking', 'c4'), ('laugh', 'Comedy', 'c1'), ('book', 'Books', 'c3'), ('home', 'Home', 'c1'), ('cup', 'Coffee', 'c2')]
    h = ''
    for i, (icn, nm, c) in enumerate(kinds):
        cx, cy = i % 3 - 1, i // 3 - 1
        x, y, z, ry = cx * 252, cy * 274, abs(cx) * 70, -cx * 20
        off = [K(0, x * 1.25, y * 1.2, -420 + 60 * (i % 4), 0, ry + 40 * (-1) ** i, 8 * (i % 3 - 1)), K(.06 + .005 * i, x, y, z, 0, ry)]
        if i == 4:
            f = off + [K(.2, x, y, z, 0, 0), K(.27, 0, 0, 300, 0, 0), K(.3, 0, 0, 300, 0, 0), K(.4, -330, -170, -40, 0, 26, -4), K(.5, -330, -170, -40, 0, 22, -4), K(.6, -620, -1200, -300, 0, 90, -30), K(.602, -620, -1200, -300, 0, 90, -30, 1, 0), K(1, -620, -1200, -300, 0, 90, -30, 1, 0)]
        else:
            o = [0, 2, 6, 8, 1, 7, 3, 5].index(i)
            t = .125 + o * .011
            f = off + [K(t, x, y, z, 0, ry), K(t + .045, x, y, z + 40, 0, ry + 180), K(t + .07, x, y, z + 40, 0, ry + 180), K(t + .16, x * 1.4, y + 1560, z - 100, 70, ry + 200, cx * 30), K(t + .162, x * 1.4, y + 1560, z - 100, 70, ry + 200, cx * 30, 1, 0), K(1, x * 1.4, y + 1560, z - 100, 70, ry + 200, cx * 30, 1, 0)]
        dots = '<span class="x3-fit"><i></i><i></i><i></i></span>'
        h += s.p(f'c{i}', 226, 250, f, f'<span class="x3-f">{ic(icn)}<b>{nm}</b>{dots}</span>' + BACK, f'x3-cre {c}' + (' pick' if i == 4 else ''), th=3)
    rows = ''.join(f'<li><b>{a}</b><i style="--l:{b}%"></i><i style="--l:{c}%"></i></li>' for a, b, c in (('The goal', 86, 52), ('One message', 72, 40), ('Must-haves', 92, 64), ('Dates', 58, 34)))
    h += s.p('brief', 460, 600, [K(0, 40, 1100, 0, -50, 0, 0, 1, 0), K(.28, 40, 1100, 0, -50, 0, 0, 1, 0), K(.285, 40, 1100, 0, -50, 0, 6), K(.39, 80, 0, 70, 0, -14, 2), K(.5, 80, 0, 110, 0, 8, -1), K(.6, 0, 60, 80, 0, 90, 0, .4), K(.602, 0, 60, 80, 0, 90, 0, .4, 0), K(1, 0, 60, 80, 0, 90, 0, .4, 0)],
             f'<span class="x3-f"><b class="x3-tt">Campaign brief</b><ul>{rows}</ul></span>' + BACK, 'x3-doc x3-brief', th=4)
    ig = f'<span class="x3-ig"><span class="t"><i></i><em>Home cooking</em></span>{clip(M + "alchemist/coolberg-zero.mp4", M + "alchemist/coolberg-zero.webp")}<span class="a">{HEART}<i></i><i></i></span></span>'
    h += s.p('phone', 306, 636, [K(0, 0, 0, 60, 0, -270, 0, .4, 0), K(.595, 0, 60, 80, 0, -90, 0, .4, 0), K(.6, 0, 60, 80, 0, -90, 0, .4), K(.67, 0, 0, 80, 0, 12), K(.75, 0, 0, 100, 0, -12), K(.86, -210, 0, 30, 0, 20), K(1, -210, 0, 30, 0, 12)], phone(ig), 'x3-phone', th=7)
    for i, (x, y, z, w, t) in enumerate([(250, -250, 200, 104, .625), (-270, -210, 160, 84, .64), (300, 40, 120, 70, .655), (-300, 90, 230, 96, .665), (170, -390, 60, 62, .68), (-160, -400, 90, 74, .69)]):
        h += heart(s, f'h{i}', [K(0, 0, 0, 90, 0, 0, 0, .1, 0), K(t, 0, 0, 90, 0, 0, 0, .1, 0), K(t + .004, 0, 0, 90, 0, 0, 0, .1), K(t + .07, x, y, z, 0, 370, -14 + i * 7), K(.76, x * 1.05, y - 60, z, 0, 350, -8 + i * 6), K(.88, x * 1.4 - 100, y - 1100, z, 0, 200, 0), K(.882, x * 1.4 - 100, y - 1100, z, 0, 200, 0, 1, 0), K(1, x * 1.4, y - 1100, z, 0, 0, 0, 1, 0)], w, 'o' if i % 2 else '')
    tr = ''.join(f'<li><i>{ic("tick")}</i><b>{a}</b></li>' for a in ('Draft in', 'Approved', 'Tag and link checked', 'Live on the day'))
    h += s.p('track', 440, 430, [K(0, 1200, 0, 0, 0, -80, 0, 1, 0), K(.75, 1200, 0, 0, 0, -80, 0, 1, 0), K(.755, 1200, 0, 0, 0, -80), K(.86, 216, 10, 90, 0, -18), K(1, 216, 10, 110, 0, -8)], f'<span class="x3-f"><b class="x3-tt">Post tracker</b><ul>{tr}</ul></span>', 'x3-doc x3-track', th=4)
    return s, h


# ---------------------------------------------------------------- 5. Partnerships: two audiences meet, then the pitch flips page by page
def partner():
    s = Scene('r', [0, .27, .5, .78], 4.9)
    disc = lambda k, sx, z, t1, t2, cls: s.p(k, 400, 400, [K(0, sx * 300, 0, z, 0, -sx * 46), K(.06, sx * 262, 0, z, 0, -sx * 22), K(.1, sx * 262, 0, z, 0, -sx * 22), K(.2, sx * 128, 0, z, 0, -sx * 8), K(.25, sx * 128, 0, z, 0, sx * 6), K(.35, sx * 128, -1050, z - 200, 60, sx * 200), K(1, sx * 128, -1050, z, 0, 0, 0, 1, 0)],
                                              f'<span class="x3-f"><b>{t1}</b><small>{t2}</small></span>' + BACK, 'x3-disc ' + cls, th=6)
    h = disc('d1', -1, 0, 'Kasador', 'the band’s fans', 'a') + disc('d2', 1, -40, 'North Roast', 'the coffee regulars', 'b')
    h += s.p('match', 176, 176, [K(0, 0, 0, 80, 0, -200, 0, .1, 0), K(.185, 0, 0, 80, 0, -200, 0, .1, 0), K(.19, 0, 0, 80, 0, -200, 0, .1), K(.235, 0, 0, 90, 0, 0, -8), K(.255, 0, 0, 90, 0, 0, -8), K(.35, 0, -1100, 0, 0, 300, 0), K(1, 0, -1100, 0, 0, 300, 0, 1, 0)], f'<span class="x3-f"><b>Same<br>people</b></span>' + BACK, 'x3-disc x3-match', th=4)
    pages = ['alchemist/anoushka-cover', 'alchemist/anoushka-map', 'alchemist/anoushka-stage', 'alchemist/dtf-cover', 'alchemist/coolberg-cover', 'kasador/nova-intro']
    leaves, n = '', len(pages)
    for i in reversed(range(n)):
        z = (n - i) * 5
        t = .405 + i * .068
        f = [K(0, 0, 0, z), K(1, 0, 0, z)] if i == n - 1 else [K(0, 0, 0, z), K(t, 0, 0, z), K(t + .03, 0, 0, z, 105), K(t + .058, 0, 0, z - 20, 262), K(t + .074, 0, 0, -60 - i * 3, 346), K(1, 0, 0, -60 - i * 3, 346)]
        leaves += s.p(f'l{i}', 760, 428, f, pic(M + pages[i] + '.webp') + BACK, 'x3-leaf')
    stand = s.p('leg1', 24, 640, [K(0, -330, 120, -46, 9, 0, 5), K(1, -330, 120, -46, 9, 0, 5)], '<span class="x3-f"></span>', 'x3-leg', th=2) + s.p('leg2', 24, 640, [K(0, 330, 120, -46, 9, 0, -5), K(1, 330, 120, -46, 9, 0, -5)], '<span class="x3-f"></span>', 'x3-leg', th=2)
    board = s.p('board', 800, 460, [K(0, 0, 4, -6), K(1, 0, 4, -6)], '<span class="x3-f"></span><i class="x3-bar"></i>', 'x3-board', th=5)
    h += s.p('easel', 0, 0, [K(0, 0, 1200, 0, 0, -50, 0, 1, 0), K(.225, 0, 1200, 0, 0, -50, 0, 1, 0), K(.227, 0, 1200, 0, 0, -50), K(.35, -20, 0, 0, 0, -20, 0, .94), K(.55, -20, 0, 20, 0, 14, 0, .94), K(.76, -20, 0, 20, 0, -10, 0, .94), K(.87, 0, -130, -330, 0, 0), K(1, 0, -130, -330, 0, 6)], 'x', kids=stand + board + leaves).replace('>x<', '><')
    for i, (x, hh, nm, sub, c, t) in enumerate([(-262, 170, 'Partner', 'A place at the event', 'c1', .785), (0, 270, 'Lead sponsor', 'Their name on the tour', 'c4', .81), (262, 120, 'Supporter', 'A thank-you in every post', 'c3', .835)]):
        y = 352 - hh / 2
        box = ''.join(f'<span class="x3-fc {d}"></span>' for d in ('sl', 'sr', 'st')) + f'<span class="x3-f"><b>{nm}</b><small>{sub}</small></span>'
        h += s.p(f'v{i}', 250, hh, [K(0, x, 1200, 120, 0, 0, 0, 1, 0), K(t - .012, x, 1200, 120, 0, 0, 0, 1, 0), K(t - .01, x, 1200, 120, 0, -14), K(t + .085, x, y, 120, 0, -14), K(1, x, y, 120, 0, -6)], box, 'x3-box ' + c)
    h += s.p('yes', 210, 210, [K(0, 0, -900, 260, 0, 700, 0, .4, 0), K(.88, 0, -900, 260, 0, 700, 0, .4, 0), K(.882, 0, -900, 260, 0, 700, 0, .4), K(.965, 0, 20, 190, 0, 0, -8), K(1, 0, 20, 190, 0, 0, -8)], '<span class="x3-f"><b>Yes!</b></span>' + BACK, 'x3-disc x3-yes', th=5)
    return s, h


# ---------------------------------------------------------------- 6. AI & automation: one idea rides through the machine, four drafts come out, a person checks each one
def ai():
    s = Scene('l', [0, .235, .6, .79], 4.8)
    face = '<span class="x3-fc sl"><i class="x3-hole"></i></span><span class="x3-fc sr"><i class="x3-hole"></i></span><span class="x3-fc st"></span>'
    cog = '<svg viewBox="0 0 100 100" aria-hidden="true"><path fill="currentColor" d="M43 4h14l3 13 9 4 11-7 10 10-7 11 4 9 13 3v14l-13 3-4 9 7 11-10 10-11-7-9 4-3 13H43l-3-13-9-4-11 7-10-10 7-11-4-9-13-3V47l13-3 4-9-7-11 10-10 11 7 9-4z"/><circle cx="50" cy="52" r="15" fill="#0b2438"/></svg>'
    mach = s.p('mach', 380, 400, [K(0, -120, 10, 0, 0, -20), K(.18, -160, 10, 0, 0, -20)] + [K(.2 + .016 * k, -210, 10 - 7 * (k % 2), 0, 0, -20, (1.6 if k % 2 else -1.6)) for k in range(18)] + [K(.51, -210, 10, 0, 0, -20), K(.572, -238, 900, -122, 0, -32), K(.584, -243, 1090, -146, 0, -34, 0, 1, 0), K(1, -243, 1090, -146, 0, -34, 0, 1, 0)],
               face + f'<span class="x3-f"><i class="x3-win"><i class="g1">{cog}</i><i class="g2">{cog}</i></i><span class="x3-lts"><i></i><i></i><i></i></span><b>Drafts</b></span><i class="x3-pipe"></i>', 'x3-box x3-mach', zi=60)
    belt = s.p('belt', 1500, 250, [K(0, 80, 226, 0, 84, 0, 0), K(.51, 80, 226, 0, 84, 0, 0), K(.61, 80, 1800, -200, 84), K(.612, 80, 1800, -200, 84, 0, 0, 1, 0), K(1, 80, 1800, -200, 84, 0, 0, 1, 0)], '<span class="x3-f"></span>', 'x3-belt', th=3, zi=-400)
    idea = s.p('idea', 176, 176, [K(0, -415, 116, 0, 0, 16), K(.05, -400, 116, 0, 0, 16), K(.2, -230, 116, 0, 0, 16), K(.202, -230, 116, 0, 0, 16, 0, 1, 0), K(1, -230, 116, 0, 0, 16, 0, 1, 0)], f'<span class="x3-f">{ic("bulb")}<b>One idea</b></span>', 'x3-note c2 x3-idea', th=3, lin=True)
    txt = '<span class="x3-f x3-cap3"><b>Caption</b><i style="--l:92%"></i><i style="--l:78%"></i><i style="--l:86%"></i><i style="--l:40%"></i></span>'
    outs = [('o0', 300, 300, txt, 'x3-doc'), ('o1', 260, 325, pic('media/svc/social.webp', lab='Picture'), 'x3-post'), ('o2', 384, 216, pic('media/skills/ai-automation/poster.webp', cls='x3-playf', lab='Short film'), 'x3-post'), ('o3', 384, 240, pic(M + 'bitlane/site-hero.webp', lab='Web page'), 'x3-post')]
    o = ''
    for i, (k, w, hh, html, cls) in enumerate(outs):
        t, sm = .235 + i * .05, .62
        y1 = 222 - hh / 2 * sm
        seal = s.p(f's{i}', 112, 112, [K(0, w / 2 - 14, hh / 2 - 10, 900, 0, 0, 160, 2, 0), K(.625 + i * .034, w / 2 - 14, hh / 2 - 10, 900, 0, 0, 160, 2, 0), K(.627 + i * .034, w / 2 - 14, hh / 2 - 10, 900, 0, 0, 160, 2), K(.67 + i * .034, w / 2 - 14, hh / 2 - 10, 16, 0, 0, -12), K(1, w / 2 - 14, hh / 2 - 10, 16, 0, 0, -12)], f'<span class="x3-f">{ic("tick")}</span>', 'x3-disc x3-seal')
        gx, gy = (-225, 225, -225, 225)[i], (-190, -178, 170, 176)[i]
        a = i - 1.5
        o += s.p(k, w, hh, [K(0, -190, y1, -20, 0, -16, 0, sm, 0), K(t - .002, -190, y1, -20, 0, -16, 0, sm, 0), K(t, -190, y1, -20, 0, -16, 0, sm), K(t + .085, 170, y1, 10 + i, 0, -10, 0, sm), K(t + .1, 190, y1, 10 + i, 0, -10, 0, sm), K(t + .165, 345, -318 + i * 168, 10 + i, 0, -14, 0, .46), K(max(.515, t + .17), 345, -318 + i * 168, 10 + i, 0, -14, 0, .46), K(.61, gx, gy, 0, 0, 0, a * 1.5, .9), K(.8, gx, gy, 0, 0, 0, a * 1.5, .9),
                            K(.87, gx * .96, gy * .97, 30, 0, (26, -26)[i % 2], 0, .9), K(.94, gx, gy, 120, 0, (-11, 11)[i % 2], 0, .92), K(1, gx, gy, 140, 0, (-7, 7)[i % 2], 0, .92)], html, cls, kids=seal, zi=None)
    h = belt + idea + mach + o
    return s, h


# ---------------------------------------------------------------- words next to each scene: what Joel does, and where the piece on screen comes from
WORDS = {
    'ux-web': ('How a page <em>gets made.</em>', [
        ('I map the journey', 'I ask the people who use it, then put every step and every dead end on one page.', ('City of Kingston journey map', 'case-city-of-kingston.html')),
        ('I sketch the page', 'Grey boxes in Figma first, so everyone can react while changes are easy.', ('City of Kingston wireframe', 'case-city-of-kingston.html')),
        ('I design the real screen', 'Same page, now with real words, colour and buttons. People try it before anyone writes code.', ('City of Kingston prototype', 'case-city-of-kingston.html')),
        ('I build it, phones first', 'Two websites I designed and built myself. One is live and one is in preview.', ('Aura Films website', 'case-aura-films.html'))]),
    'design-brand': ('A walk through <em>the work.</em>', [
        ('I design whole events', 'Posters, speaker cards, session recaps and thank-you posts that clearly belong together.', ('IMPACT 2K26', 'case-design.html#impact')),
        ('I make screens people can read', 'Live-stream and stage graphics, checked from the back row and on a phone.', ('Sunday service screens', 'case-design.html#sunday')),
        ('I set up print', 'Posters, invitations and business cards, with every edge and margin looked after.', ('Posters and invitations', 'case-design.html#invites')),
        ('I look after the logo', 'Marks that still work when they’re tiny, huge or in one colour, with rules for using them.', ('Logos', 'case-design.html#logos'))]),
    'social-content': ('From an empty month <em>to posted.</em>', [
        ('I plan the month', 'What goes out, on which day, and why. A calendar the team can really keep.', ('Sandy Pines spring campaign', 'case-sandy-pines.html')),
        ('I design every post', 'Different days, different animals, one look. That’s how people know it’s you.', ('Sandy Pines and IMPACT 2K26', 'case-sandy-pines.html')),
        ('I edit the reels', 'Short, tall and clear with the sound off, cut from the client’s own footage.', ('Aura Films reel', 'case-aura-films.html')),
        ('I post it and answer people', 'On time, with the caption checked. Then I read the comments and write back.', ('Aura Films, live now', 'case-aura-films.html'))]),
    'influencer': ('From a long list <em>to a live post.</em>', [
        ('I find the right match', 'Who already talks to the people we want, and would the brand feel at home there? Follower counts come last.', ('Creator outreach at Alchemist', 'case-alchemist.html')),
        ('I write the brief', 'The goal, one message, the must-haves and the dates, on a single page. Never a script.', ('Campaign briefs at Alchemist', 'case-alchemist.html')),
        ('They make it their own', 'Creator posts work when they sound like the creator. The clip on this phone is a concept from the Coolberg pitch.', ('Coolberg pitch', 'case-alchemist.html#coolberg')),
        ('I track it until it’s live', 'Drafts, approvals, tags, links and dates in one place, so every post goes out when it should.', ('How I worked at Alchemist', 'case-alchemist.html'))]),
    'brand-partnerships': ('From two crowds <em>to one yes.</em>', [
        ('I look for a shared crowd', 'Two brands, the same people. A Kingston band and a coffee roaster was one of my pairings.', ('Kasador plan, college project', 'case-kasador.html')),
        ('I build the pitch', 'A story people can follow, with a map, a plan and a clear offer.', ('Anoushka Shankar tour deck', 'case-alchemist.html#anoushka')),
        ('I turn it for each reader', 'A concert tour, a theatre festival, a drinks brand. Each deck is written for the person who has to decide.', ('Decks from Alchemist', 'case-alchemist.html')),
        ('I make it easy to say yes', 'Clear levels, clear benefits, and nothing hidden in small print.', ('Delhi Theatre Festival', 'case-alchemist.html#dtf'))]),
    'ai-automation': ('One idea in, <em>four drafts out.</em>', [
        ('I start with a clear idea', 'What we want to say, who it’s for and the facts AI is allowed to use. That part is still my job.', ('The clay ferry ride', 'index.html#ride')),
        ('AI makes the first drafts', 'A caption, a picture, a short film, a web page. Minutes instead of days.', ('Bitlane website', 'case-bitlane.html')),
        ('I check every single one', 'Facts, spelling, brand voice, odd-looking hands. If it isn’t right, it goes back.', ('How I use AI', '#can')),
        ('Then it goes out', 'One idea, ready for every channel, with a person’s name behind it.', ('Bitlane website', 'case-bitlane.html'))]),
}
MAKE = {'ux-web': ux, 'design-brand': design, 'social-content': social, 'influencer': influencer, 'brand-partnerships': partner, 'ai-automation': ai}
DARK = {'design-brand', 'ai-automation', 'social-content'}


def scene(slug):
    s, pieces = MAKE[slug]()
    h2, words = WORDS[slug]
    caps = ''.join(f'<li class="x3-cap{" on" if i == 0 else ""}"><h3>{E(a)}</h3><p>{E(b)}</p><a href="{l[1]}">{E(l[0])}<span aria-hidden="true">&nbsp;→</span></a></li>' for i, (a, b, l) in enumerate(words))
    data = json.dumps({'side': s.side, 'at': s.at, 'len': s.len, 'k': s.k}, separators=(',', ':'))
    return (f'<section class="x3 x3-{slug} side-{s.side}" data-theme="{"dark" if slug in DARK else "light"}" data-beat="0" aria-labelledby="x3-h"><div class="x3-stage">'
            f'<div class="x3-eye" aria-hidden="true"><div class="x3-cam">{pieces}</div></div>'
            f'<div class="x3-side"><h2 id="x3-h">{h2}</h2><ol class="x3-caps">{caps}</ol><div class="x3-segs" aria-hidden="true">{"<span><i></i></span>" * 4}</div></div>'
            f'</div><script type="application/json" data-x3>{data}</script></section>')
