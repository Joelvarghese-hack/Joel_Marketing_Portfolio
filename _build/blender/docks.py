"""The five docks. a = distance out from the ferry's centre line, y = along the route. side +1 is screen left while the camera looks back."""
from world import *


class Dock:
    def __init__(self, p, k, side, y0=-11.0, y1=20.0, edge='org'):
        self.p, self.k, self.side = p, k, side
        x, y, _ = at(S[k])
        self.D = empty(f'dock{k}', None, (x, y, 0))
        self.y0, self.y1 = y0, y1
        r = random.Random(k * 7 + 1)
        lime = clay('limeb', '#e4d4b0', scale=1.1, rnd=.09, var=.12, bump=.75, prints=.12)
        rbox('core', 5.5, y1 - y0 - .5, 1.5, clay('lime', '#e6d6b2', stone=.9), .15, self.D, (self.X(5.75), (y0 + y1) / 2, .02), m=5, lump=.03)
        y = y0
        while y < y1 - .3:                                   # limestone edge along the ferry
            w = min(r.uniform(1.15, 1.75), y1 - y)
            for z, q in ((.72, .5), (.2, .55)):
                rbox('eb', .62 if z > .5 else .5, w - .05, q, lime, .1, self.D, (self.X(2.72 + (0 if z > .5 else .08) + r.uniform(-.03, .03)), y + w / 2, z), (0, 0, r.uniform(-.02, .02)), m=1, lump=.03, seed=r.randint(0, 99))
            y += w
        for e in (y0 + .2, y1 - .2):
            a = 3.1
            while a < 8.3:
                w = min(r.uniform(1.0, 1.5), 8.5 - a)
                rbox('ee', w - .05, .55, .5, lime, .1, self.D, (self.X(a + w / 2), e, .72), m=1, lump=.03, seed=r.randint(0, 99))
                a += w
        wd = [clay('pl%d' % i, c, scale=1.3, rnd=.12, bump=.7, prints=.1) for i, c in enumerate(('#b98352', '#a8713f', '#c79663'))]
        y = y0 + .55
        while y < y1 - .55:
            rbox('pk', 5.35, .56, .16, wd[r.randint(0, 2)], .06, self.D, (self.X(5.75) + r.uniform(-.04, .04), y, .93), (0, 0, r.uniform(-.012, .012)), m=2, lump=.018, seed=r.randint(0, 99))
            y += .6
        # piles and a rope along the edge
        ys = np.arange(y0 + 1.2, y1, 4.7)
        for y in ys:
            lathe('pile', [(.2, -1.2), (.2, 1.6), (.13, 1.74), (0, 1.76)], p['dwood'], self.D, (self.X(2.62), y, 0), segs=14, lump=.02, seed=int(y * 3) % 50, sub=1)
            lathe('pcap', [(.225, 1.3), (.225, 1.55)], p[edge], self.D, (self.X(2.62), y, 0), segs=14, sub=1)
        for a, b in zip(ys, ys[1:]):
            tube('rope', [(self.X(2.62), a + (b - a) * t, 1.24 - .3 * 4 * t * (1 - t)) for t in np.linspace(0, 1, 13)], p['rope'], .055, self.D, segs=7)

    def X(self, a):
        return self.side * a

    def lamps(self, ys, a=3.4):
        p = self.p
        for y in ys:
            q = (self.X(a), y, .95)
            lathe('lb', [(.2, 0), (.2, .12), (.09, .3), (.065, .5), (.06, 1.95), (.1, 3.0)], p['navy'], self.D, q, segs=12, sub=1)
            blob('lg', .24, p['bulb'], self.D, (q[0], q[1], 4.12), sub=3, lump=0)
            lathe('lt', [(.26, 0), (.14, .14), (0, .2)], p['navy'], self.D, (q[0], q[1], 4.3), segs=14, sub=2)

    def lights(self, A, B, n=9, sag=.55):
        A, B = Vector((self.X(A[0]), A[1], A[2])), Vector((self.X(B[0]), B[1], B[2]))
        P = [A.lerp(B, t) - Vector((0, 0, sag * 4 * t * (1 - t))) for t in np.linspace(0, 1, 2 * n + 1)]
        tube('lw', P, self.p['dark'], .016, self.D, segs=5)
        for q in P[1::2]:
            blob('lbul', .075, self.p['bulb'], self.D, (q.x, q.y, q.z - .09), sub=2, lump=0)

    def canopy(self, label, y0=-10.0, y1=2.4, roof=None, board='white', ink='org', z=4.35, face=1, post='wood', size=.76, trim='blue'):
        """Pitched timber roof with the stop's name on the gable that faces the camera."""
        p, D = self.p, self.D
        roof = roof or clay('slate', '#48627a', scale=.7)
        c, w = 6.55, 4.2
        for y in np.arange(y0 + .6, y1, (y1 - y0 - 1.2) / 3 - .001):
            for a in (4.85, 8.25):
                rbox('post', .26, .26, z - .85, p[post], .06, D, (self.X(a), y, .95 + (z - .85) / 2), lump=.015, m=2)
                for s in (1, -1):
                    tube('br', [(self.X(a), y, z - .85), (self.X(a), y + s * .75, z)], p['dwood'], .075, D, segs=7)
        for a in (4.85, 8.25):
            rbox('beam', .26, y1 - y0, .26, p[post], .06, D, (self.X(a), (y0 + y1) / 2, z + .1), lump=.015)
        V, F = gable(w, y1 - y0, 1.35, .35, .03, self.k + 2)
        add('roof', V, F, roof, D, (self.X(c), (y0 + y1) / 2, z + .2))
        e = y1 if face > 0 else y0
        yb = e + face * .32
        V, F = gable(w - .5, .12, 1.12, .1, .01, 3)
        add('gb', V, F, p[trim], D, (self.X(c), e + face * .24, z + .22))
        bw = {'Discover': 4.1, 'Design': 3.4, 'Build': 3.0, 'Launch': 3.6, 'Grow': 3.0}[label]
        slab('sb', rrect(bw, 1.12, .3), 0, .2, p[board], .06, D, (self.X(c), yb, z + .42), (-face * PI / 2, 0, 0), lump=.012)
        torus_ = [(bw / 2 * math.copysign(1, q[0]) * 0 + q[0], q[1], .1) for q in rrect(bw + .06, 1.18, .32)]
        tube('sbr', torus_, p[ink], .07, D, (self.X(c), yb, z + .42), (-face * PI / 2, 0, 0), closed=True, segs=8)
        text('sign', label, p['navy'], size, .07, .025, D, (self.X(c), yb + face * .22, z + .42), (PI / 2, 0, PI if face > 0 else 0), fr.FONT)

    def pot(self, a, y, col='org', plant='g', sc=1.0, z=.98):
        p = self.p
        lathe('pot', [(0, 0), (.24, 0), (.33, .42), (.38, .44), (.38, .54), (.3, .54), (.28, .46), (0, .46)], p[col], self.D, (self.X(a), y, z), segs=16, sub=1, lump=.01).scale = (sc,) * 3
        r = random.Random(int(a * 31 + y * 17))
        if plant == 'g':
            for i in range(5):
                blob('pl', .2 * sc, clay('leafg1', '#5f9440'), self.D, (self.X(a) + r.uniform(-.16, .16) * sc, y + r.uniform(-.16, .16) * sc, z + (.62 + r.uniform(0, .25)) * sc), sub=2, lump=.2, seed=i, freq=2)
        for i in range(5):
            an, q = r.uniform(0, 6.28), r.uniform(.05, .22) * sc
            blob('fl', .085 * sc, p[('yellow', 'pink', 'white', 'org')[(i + int(a)) % 4]], self.D, (self.X(a) + q * math.cos(an), y + q * math.sin(an), z + (.9 + r.uniform(0, .14)) * sc), sub=2, lump=.1)

    def crate(self, a, y, z=.98, s=.8, rot=.2):
        p = self.p
        c = empty('crate', self.D, (self.X(a), y, z + s / 2))
        c.rotation_euler = (0, 0, rot)
        rbox('cb', s * .92, s * .92, s * .92, p['dwood'], .03, c, m=1)
        for ax in range(2):
            for sg in (1, -1):
                for t in (-.33, 0, .33):
                    rbox('cs', *((s, .07, s * .28) if ax == 0 else (.07, s, s * .28)), p['wood'], .025, c, ((0, sg * s * .47, t * s) if ax == 0 else (sg * s * .47, 0, t * s)), m=1)

    def bench(self, a, y, rot=0):
        p = self.p
        b = empty('bench', self.D, (self.X(a), y, .98))
        b.rotation_euler = (0, 0, rot + (PI / 2) * self.side)
        for i in range(3):
            rbox('bs', 1.7, .16, .08, p['wood'], .03, b, (0, -.2 + i * .19, .48), m=1)
        for i in range(2):
            rbox('bb', 1.7, .08, .17, p['wood'], .03, b, (0, -.34, .7 + i * .22), m=1)
        for s in (1, -1):
            rbox('bl', .1, .5, .48, p['navy'], .04, b, (s * .68, 0, .24), m=1)


def confetti(p, D, n, box, seed):
    r = random.Random(seed)
    out = []
    for i in range(n):
        O = rrect(r.uniform(.1, .2), r.uniform(.06, .1), .02, 2)
        o = slab('cf', O, -.012, .012, p[r.choice(('org', 'yellow', 'blue', 'pink', 'white', 'skyb' if 'skyb' in p else 'sky'))], .008, D, (r.uniform(*box[0]), r.uniform(*box[1]), r.uniform(*box[2])), rings=1)
        o['ph'] = r.uniform(0, 1)
        o['spin'] = r.choice((1, -1, 2, -2))
        out.append(o)
    return out


def dock_discover(p):
    d = Dock(p, 0, 1)
    d.canopy('Discover', trim='blue')
    d.lamps([6.6, -4.0])
    d.lights((4.85, 2.4, 4.4), (3.4, 6.6, 4.0), 7)
    d.lights((4.85, -4.0, 4.4), (3.4, -4.0, 4.0), 3, .2)
    D, X = d.D, d.X
    # map table with a big magnifying glass
    t = empty('maptable', D, (X(6.3), 5.0, .98))
    t.rotation_euler = (0, 0, .25)
    for a, b in ((.8, .5), (-.8, .5), (.8, -.5), (-.8, -.5)):
        rbox('tl', .12, .12, .95, p['dwood'], .04, t, (a, b, .47), m=1)
    b = empty('mt', t, (0, 0, 1.05))
    b.rotation_euler = (-.42, 0, 0)
    rbox('mtop', 2.1, 1.5, .1, p['wood'], .05, b)
    rbox('sea', 1.9, 1.3, .06, p['blue'], .04, b, (0, 0, .06), lump=.01)
    for i, (x, y, q) in enumerate(((-.5, .2, .3), (.3, -.25, .36), (.55, .33, .2), (-.35, -.4, .16))):
        blob('isl', q, clay('grass', '#86b04f'), b, (x, y, .09), sub=3, lump=.2, seed=i, freq=2, sq=(1.2, .8, .22))
    for x, y, c in ((-.5, .2, 'org'), (.3, -.2, 'yellow'), (.55, .35, 'org')):
        blob('pin', .075, p[c], b, (x, y, .34), sub=2, lump=0)
        tube('pins', [(x, y, .1), (x, y, .3)], p['white'], .016, b, segs=5)
    m = empty('mag', D, (X(4.55), 4.4, 1.12))
    m.rotation_euler = (.12, -.32 * d.side, .25)
    torus('mr', .52, .085, [p['org']], m, (0, 0, 1.55), (PI / 2, 0, 0), segs=30)
    slab('ml', rrect(.98, .98, .48), -.02, .02, clay('glass', '#bfe3f0', rough=.08, spec=.8, coat=1, bump=.02), .015, m, (0, 0, 1.55), (PI / 2, 0, 0))
    tube('mh', [(0, 0, 1.02), (0, 0, 0)], p['navy'], .1, m, taper=lambda q: 1 + .35 * q)
    # a clay question mark, cases, telescope
    for i, (w, h, c) in enumerate(((1.0, .42, 'blue'), (.85, .36, 'org'), (.7, .3, 'yellow'))):
        rbox('case', w, .6, h, p[c], .1, D, (X(4.55), 8.6, .98 + (.21, .62, .97)[i]), (0, 0, .2 * i - .3), lump=.015)
    tp = empty('tele', D, (X(6.75), 8.3, .98))
    for a in (0, 2.09, 4.18):
        tube('tg', [(0, 0, 1.25), (.45 * math.cos(a), .45 * math.sin(a), 0)], p['wood'], .045, tp, segs=6)
    lathe('tt', [(0, -.62), (.1, -.6), (.1, -.2), (.13, -.18), (.13, .3), (.17, .32), (.18, .72), (0, .72)], p['navy'], tp, (0, 0, 1.38), (1.25, 0, -.9 * d.side), segs=18, sub=1)
    for z0, z1, q in ((-.24, -.12, .145), (.28, .38, .185), (.6, .74, .2)):
        lathe('ttb', [(q, z0), (q, z1)], p['org'] if z0 > .5 else p['brass'], tp, (0, 0, 1.38), (1.25, 0, -.9 * d.side), segs=18, sub=1)
    d.pot(5.2, 3.2, 'org')
    d.pot(8.1, 9.6, 'blue', sc=1.2)
    d.bench(8.0, 12.2)
    d.crate(7.4, 14.6)
    d.crate(6.5, 15.0, s=.65, rot=.7)
    return d


def dock_design(p):
    d = Dock(p, 1, -1, edge='blue')
    stripes = clay('awn', '#2f86bd', stripes=(0, .62, '#f3ead9'), rough=.7, scale=1)
    d.canopy('Design', roof=stripes, trim='yellow', ink='blue', post='white')
    d.lamps([6.6, -4.0])
    d.lights((4.85, 2.4, 4.4), (3.4, 6.6, 4.0), 7)
    D, X = d.D, d.X
    # giant pencils in a pot
    lathe('pp', [(0, 0), (.62, 0), (.72, .9), (.78, .95), (.78, 1.1), (.66, 1.1), (.62, .9), (0, .9)], p['cream'], D, (X(7.75), 4.9, .98), segs=22, sub=1, lump=.02)
    for i, (c, x, y, tx, ty, h) in enumerate((('org', .2, .1, .1, .05, 1.75), ('blue', -.25, .15, -.14, .06, 1.95), ('yellow', .02, -.25, .02, -.13, 1.5), ('pink', .3, -.2, .2, -.1, 1.35))):
        q = empty('pc', D, (X(7.75) + x, 4.9 + y, 1.5))
        q.rotation_euler = (-ty, tx, 0)
        lathe('pb', [(.17, 0), (.17, h)], p[c], q, segs=7, sub=1)
        lathe('pw', [(.17, h), (.055, h + .42)], p['cream'], q, segs=10, sub=1)
        lathe('pt', [(.06, h + .4), (0, h + .6)], p['dark'], q, segs=10, sub=1)
    # easel with a page layout
    e = empty('easel', D, (X(4.9), 4.7, .98))
    e.rotation_euler = (0, 0, -.35 * d.side)
    for x in (-.55, .55):
        tube('el', [(x, .1, 0), (x * .35, -.12, 2.35)], p['wood'], .055, e)
    tube('el', [(0, -.75, 0), (0, -.1, 1.35)], p['wood'], .05, e)
    c = empty('cv', e, (0, .1, 1.42))
    c.rotation_euler = (-.09, 0, PI)
    rbox('cvb', 1.55, .09, 1.6, p['white'], .04, c, lump=.01)
    for x, z, w, h, k in ((0, .56, 1.3, .2, 'navy'), (-.33, .1, .62, .56, 'org'), (.36, .27, .56, .18, 'sky'), (.36, .02, .56, .18, 'sky'), (0, -.42, 1.3, .3, 'blue'), (-.33, -.67, .62, .1, 'yellow')):
        rbox('ly', w, .07, h, p[k], .035, c, (x, -.06, z), m=1)
    rbox('tray', 1.4, .22, .08, p['wood'], .03, e, (0, .14, .6))
    # paint tins, colour swatches, set square
    for i, (a, y, k) in enumerate(((5.6, 7.1, 'org'), (6.15, 7.7, 'blue'), (5.45, 8.0, 'yellow'), (6.5, 6.8, 'pink'))):
        lathe('tin', [(0, 0), (.27, 0), (.27, .52), (.3, .55), (.27, .58), (.24, .53), (0, .5)], p['cream'], D, (X(a), y, .98), segs=18, sub=1)
        lathe('pa', [(0, .5), (.25, .5), (.25, .565), (0, .58)], p[k], D, (X(a), y, .98), segs=18, sub=1)
        blob('dr', .13, p[k], D, (X(a) - .12, y + .25, 1.36), sub=2, sq=(.7, .5, 1.6), lump=.1)
    for i, k in enumerate(('org', 'yellow', 'pink', 'sky', 'blue', 'navy')):
        s = empty('sw', D, (X(7.1), 9.6, 1.02 + i * .035))
        s.rotation_euler = (0, 0, -.6 + i * .28)
        rbox('swc', .5, 1.9, .05, p['white'], .06, s, (0, .7, 0), m=2)
        rbox('swp', .42, 1.2, .05, p[k], .05, s, (0, .95, .02), m=2)
    text('Aa', 'Aa', p['navy'], 1.5, .2, .05, D, (X(6.6), 12.0, 1.55), (PI / 2, 0, PI + .15), fr.FONT)
    d.pot(5.2, 2.9, 'blue')
    d.pot(8.2, 3.3, 'yellow', sc=1.1)
    d.bench(8.0, 13.6)
    return d


def dock_build(p):
    d = Dock(p, 2, 1, edge='yellow')
    d.canopy('Build', roof=clay('tin', '#c9642f', scale=.8, stripes=(1, .8, '#d6783f')), trim='navy', ink='yellow', post='dwood')
    d.lamps([6.6, -4.0])
    d.lights((4.85, 2.4, 4.4), (3.4, 6.6, 4.0), 7)
    D, X = d.D, d.X
    # crane standing behind the dock
    c = empty('crane', D, (X(11.6), -17, 0))
    c.scale = (1, 1, .78)
    rbox('cb', 3.4, 3.4, 1.4, clay('lime', '#e6d6b2'), .15, c, (0, 0, .3))
    for a, b in ((.7, .7), (-.7, .7), (.7, -.7), (-.7, -.7)):
        tube('cm', [(a, b, .8), (a, b, 12.6)], p['blue'], .13, c, segs=7)
    for i in range(9):
        z = 1.2 + i * 1.28
        s = 1 if i % 2 else -1
        for f in (1, -1):
            tube('cx', [(-.7 * s, f * .7, z), (.7 * s, f * .7, z + 1.25)], p['blue'], .07, c, segs=6)
            tube('cy', [(f * .7, -.7 * s, z), (f * .7, .7 * s, z + 1.25)], p['blue'], .07, c, segs=6)
    j = empty('jib', c, (0, 0, 12.9))
    rbox('cab', 1.9, 1.9, 1.5, p['org'], .2, j, (0, 0, .2), lump=.03)
    rbox('cabw', 1.4, .08, .7, p['win'], .08, j, (0, .96, .35))
    L = 12.0
    for y, z in ((.45, 1.1), (-.45, 1.1), (0, 2.0)):
        tube('jt', [(5.0, y, z), (-L, y, z if z < 1.5 else z - .7)], p['blue'], .1, j, segs=7)
    for i in range(15):
        x = 4.6 - i * 1.13
        s = 1 if i % 2 else -1
        tube('jx', [(x, .45 * s, 1.1), (x - 1.1, -.45 * s, 1.1)], p['blue'], .05, j, segs=5)
        tube('jz', [(x, .45, 1.1), (x - .55, 0, 1.95 - .045 * i), (x - 1.1, .45, 1.1)], p['blue'], .05, j, segs=5)
    rbox('cw', 1.7, 1.3, 1.4, p['navy'], .15, j, (4.6, 0, .7))
    h = empty('hook', j, (-7.8, 0, 1.05))
    tube('hw', [(0, 0, 0), (0, 0, -4.3)], p['dark'], .035, h, segs=5)
    lathe('hb', [(0, -4.8), (.2, -4.7), (.24, -4.45), (.1, -4.25)], p['yellow'], h, segs=14)
    ld = empty('load', h, (0, 0, -6.1))
    for x in (-1.1, 1.1):
        tube('sl', [(0, 0, 1.35), (x, 0, .3)], p['dark'], .03, ld, segs=5)
    rbox('ldb', 3.1, .5, .5, p['wood'], .08, ld, (0, 0, .1), lump=.02)
    # a wooden boat on the slip
    b = empty('slip', D, (X(12.6), 4.4, 0))
    b.rotation_euler = (0, 0, .12)
    rbox('sg', 7.6, 12.5, 1.0, clay('lime', '#e6d6b2'), .2, b, (0, 0, .2), lump=.04)
    for y in np.linspace(-4.2, 4.2, 5):
        rbox('sk', 3.0, .4, .55, p['dwood'], .06, b, (0, y, .95), m=1)
    tube('keel', [(0, -4.9, 2.1), (0, -4.6, 1.5), (0, 0, 1.3), (0, 4.6, 1.6), (0, 5.6, 3.7)], p['dwood'], .17, b)
    for i, y in enumerate(np.linspace(-4.2, 4.4, 12)):
        q = 1.75 * (1 - abs((y + .4) / 5.6) ** 2.4)
        h_ = 2.2 + .12 * max(0, y)
        tube('rib', [(s * q * math.sin(a) ** .8 if s * math.sin(a) >= 0 else 0, y, 1.35 + h_ * (1 - math.cos(a)) * .95) for s, a in [(-1, t) for t in np.linspace(PI / 2, .001, 8)] + [(1, t) for t in np.linspace(.001, PI / 2, 8)]], p['wood'], .1, b, segs=7)
    for s in (1, -1):
        for k, z in enumerate((.34, .58, .8)):
            if s * d.side > 0 and k == 2:
                continue
            P = []
            for y in np.linspace(-4.4, 5.0, 16):
                q = 1.75 * max(0, 1 - abs((y + .4) / 5.6) ** 2.4)
                a = z * PI / 2 * 1.12
                P.append((s * (q * math.sin(min(a, PI / 2)) ** .8 + .1), y, 1.35 + (2.2 + .12 * max(0, y)) * (1 - math.cos(a)) * .95))
            tube('pln', P, p['cream' if k == 1 else 'org'], .15, b, segs=7)
    # timber, bricks, toolbox, cones, hammer
    r = random.Random(4)
    for i in range(9):
        rbox('tim', 2.9, .26, .2, p['wood'], .04, D, (X(7.0) + r.uniform(-.1, .1), 5.0 + (i % 3) * .3, 1.09 + (i // 3) * .22), (0, 0, r.uniform(-.04, .04)), m=1, lump=.015, seed=i)
    bk = clay('brick', '#c4562f', rnd=.14)
    for row in range(4):
        for i in range(5 - (row > 2) * 2):
            rbox('bk', .55, .3, .24, bk, .05, D, (X(6.2) + d.side * (i * .58 + (row % 2) * .28), 8.0, 1.1 + row * .26), m=1, lump=.015, seed=i)
    for a, y in ((4.6, 3.6), (4.75, 6.2), (4.5, 11.2)):
        lathe('cone', [(.33, 0), (.33, .06), (.2, .07), (.06, .78), (0, .8)], p['org'], D, (X(a), y, .98), segs=18, sub=1)
        lathe('conw', [(.155, .32), (.118, .48)], p['white'], D, (X(a), y, .98), segs=18, sub=1)
    rbox('tb', 1.1, .55, .5, p['blue'], .08, D, (X(5.6), 10.0, 1.24), (0, 0, .3))
    tube('tbh', [(-.35, 0, .22), (-.3, 0, .42), (.3, 0, .42), (.35, 0, .22)], p['navy'], .05, D, (X(5.6), 10.0, 1.24), (0, 0, .3))
    hm = empty('ham', D, (X(7.5), 11.4, 1.1))
    hm.rotation_euler = (0, .95, .5)
    tube('hh', [(0, 0, 0), (0, 0, 2.3)], p['wood'], .1, hm)
    lathe('hd', [(0, -.6), (.3, -.58), (.3, -.2), (.22, -.12), (.22, .25), (.1, .7), (0, .7)], p['navy'], hm, (0, 0, 2.3), (PI / 2, 0, 0), segs=18, sub=1)
    d.crate(7.6, 14.0, s=.95)
    d.crate(6.6, 14.6, s=.7, rot=.6)
    d.pot(8.2, 3.2, 'org')
    return d


def dock_launch(p):
    d = Dock(p, 3, -1, edge='org')
    d.canopy('Launch', roof=clay('party', '#e3561d', stripes=(0, .62, '#f6ecd8'), rough=.7), trim='blue', ink='org', post='white')
    d.lamps([6.6, -4.0])
    D, X = d.D, d.X
    # bunting
    cols = ['org', 'yellow', 'blue', 'white', 'pink', 'sky']
    for A, B in (((4.85, -9, 4.3), (4.85, 2.6, 4.3)), ((4.85, 2.6, 4.4), (3.4, 6.6, 4.0)), ((3.4, 6.6, 4.0), (3.4, -4.0, 4.0))):
        n = int(math.dist(A, B) / .55)
        P = [(X(A[0] + (B[0] - A[0]) * t), A[1] + (B[1] - A[1]) * t, A[2] + (B[2] - A[2]) * t - .5 * 4 * t * (1 - t)) for t in np.linspace(0, 1, n + 1)]
        tube('bw', P, p['rope'], .022, D, segs=5)
        for i, (a, b) in enumerate(zip(P, P[1:])):
            if i % 1 == 0:
                q = Vector(b) - Vector(a)
                V, F = slab_mesh(np.array([(-.2, 0), (0, -.44), (.2, 0)]), -.018, .018, .012, 1)
                add('bf', V, F, p[cols[i % 6]], D, ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2, (a[2] + b[2]) / 2 - .02), (PI / 2, 0, math.atan2(q.y, q.x)))
    # balloons
    d.balloons = []
    r = random.Random(5)
    for (a, y, n) in ((3.35, 1.2, 8), (9.0, 3.6, 9), (3.3, -7.5, 7)):
        lathe('bwt', [(0, 0), (.22, 0), (.2, .22), (0, .26)], p['navy'], D, (X(a), y, .98), segs=14, sub=1)
        for i in range(n):
            h = 2.3 + (i % 3) * .5 + r.uniform(0, .25)
            an = i * 2.4
            q = .2 + .3 * (i / n) ** .5 * 1.6
            pos = (X(a) + q * math.cos(an), y + q * math.sin(an), .98 + h)
            c = p[('org', 'blue', 'yellow', 'white', 'pink', 'sky')[i % 6]]
            o = lathe('ball', [(0, -.52), (.05, -.46), (.24, -.22), (.36, .06), (.3, .34), (.12, .47), (0, .49)], c, D, pos, segs=18)
            tube('str', [(X(a), y, 1.2), ((X(a) + pos[0]) / 2, (y + pos[1]) / 2, .98 + h * .45), (pos[0], pos[1], pos[2] - .5)], p['white'], .012, D, segs=4)
            d.balloons.append((o, pos, i * .9))
    # ribbon and rosettes, megaphone, star
    for y in (3.3, 9.0):
        lathe('rp', [(.16, 0), (.16, .1), (.06, .2), (.055, 1.2), (.12, 1.28), (0, 1.38)], p['brass'], D, (X(4.45), y, .98), segs=14, sub=1)
    tube('rib', [(X(4.45), 3.3 + 5.7 * t, 2.02 - .28 * 4 * t * (1 - t)) for t in np.linspace(0, 1, 15)], p['org'], .09, D, segs=8)
    for i in range(8):
        a = i * PI / 4
        blob('ros', .17, p['org'], D, (X(4.42), 6.15 + .24 * math.cos(a), 1.76 + .24 * math.sin(a)), sub=2, sq=(.5, 1, 1), lump=0)
    blob('rosc', .15, p['yellow'], D, (X(4.36), 6.15, 1.76), sub=2, lump=0)
    m = empty('mega', D, (X(6.9), 6.6, 1.78))
    m.rotation_euler = (.2, 0, .75 * d.side)
    m.scale = (.72,) * 3
    lathe('mg', [(.12, 0), (.16, .1), (.3, .8), (.62, 1.45), (.66, 1.5), (.55, 1.42), (.25, .8), (0, .7)], p['org'], m, (0, 0, 0), (-PI / 2, 0, 0), segs=24, sub=2)
    lathe('mg2', [(.0, -.12), (.17, -.1), (.17, .16)], p['navy'], m, (0, 0, 0), (-PI / 2, 0, 0), segs=20, sub=1)
    rbox('mgh', .1, .16, .55, p['navy'], .04, m, (0, .3, -.38))
    rbox('mgs', 1.0, 1.0, .5, p['blue'], .1, D, (X(6.9), 6.75, 1.22), lump=.015)
    O = [(math.sin(i * PI / 5) * (.95 if i % 2 == 0 else .42), math.cos(i * PI / 5) * (.95 if i % 2 == 0 else .42)) for i in range(10)][::-1]
    slab('star', O, -.17, .17, p['yellow'], .1, D, (X(7.6), 8.6, 1.95), (PI / 2, 0, .2))
    d.confetti = confetti(p, D, 90, ((min(X(1), X(12)), max(X(1), X(12))), (-6, 13), (2.2, 8.5)), 3)
    d.pot(8.2, 3.3, 'blue', sc=1.1)
    return d


def dock_grow(p, T):
    d = Dock(p, 4, -1, y0=-21.0, y1=15.0, edge='blue')
    d.canopy('Grow', y0=-3.4, y1=9.0, roof=clay('greenroof', '#6f9f4c', scale=1.3, bump=1.0, var=.2), trim='org', ink='org', face=-1, post='white')
    d.lamps([-7.6, 3.0, 11.0])
    d.lights((3.4, -7.6, 4.0), (4.85, -3.4, 4.4), 7)
    d.lights((3.4, -7.6, 4.0), (3.4, 3.0, 4.0), 12, .7)
    D, X = d.D, d.X
    leaf = clay('leafg2', '#78a94a', rough=.75, bump=.9, scale=1.6)
    # five planters, each plant taller than the last: a growth chart you can water
    for i in range(5):
        a, y = 4.75 + i * .78, -5.6 + i * .12
        h = .55 + i * .52
        rbox('pl', .66, .66, .6, p[('blue', 'white', 'blue', 'white', 'org')[i]], .1, D, (X(a), y, 1.28), lump=.015)
        tube('st', [(X(a), y, 1.5), (X(a) + .04, y, 1.55 + h)], clay('stem', '#4f8a3c'), .05, D, segs=6)
        for k in range(1 + i):
            s = 1 if k % 2 else -1
            blob('lf', .24, leaf, D, (X(a) + s * .2, y, 1.7 + k * .42), (0, s * .5, 0), sub=2, sq=(1.1, .6, .28), lump=.05)
        zf = 1.62 + h
        for k in range(9):
            q = k * PI * 2 / 9
            blob('pt', .13 + .012 * i, p['yellow'], D, (X(a) + .23 * math.cos(q), y - .06, zf + .23 * math.sin(q)), sub=2, sq=(1, .4, 1), lump=.04)
        blob('pc', .16, p['dwood'], D, (X(a), y - .1, zf), sub=2, sq=(1, .5, 1), lump=.03)
    wc = empty('can', D, (X(4.5), -7.2, 1.0))
    wc.rotation_euler = (0, 0, .6)
    lathe('wcb', [(0, 0), (.32, 0), (.3, .5), (.22, .56), (0, .56)], p['blue'], wc, segs=20, sub=1)
    tube('wcs', [(.25, 0, .12), (.62, 0, .5), (.8, 0, .62)], p['blue'], .06, wc)
    tube('wch', [(-.26, 0, .12), (-.55, 0, .3), (-.4, 0, .62), (-.05, 0, .62)], p['blue'], .04, wc)
    for a, y, c, s in ((8.1, -8.6, 'org', 1.3), (5.1, -11.2, 'white', 1.1), (8.0, -12.4, 'blue', 1.3), (4.6, -3.0, 'org', 1.0), (6.4, -9.9, 'yellow', 1.0), (5.0, 10.5, 'org', 1.2)):
        d.pot(a, y, c, sc=s)
    d.bench(7.9, -10.6)
    # lemon trees in tubs
    for a, y in ((9.3, -4.6), (4.9, 11.8), (8.0, 12.5)):
        lathe('tub', [(0, 0), (.45, 0), (.55, .6), (.6, .62), (.6, .75), (0, .7)], p['cream'], D, (X(a), y, .98), segs=20, sub=1, lump=.015)
        inst(T[0], 'tr', D, (X(a), y, 1.6), (0, 0, a), 1.0)
        r = random.Random(int(a * 10 + y))
        for i in range(9):
            q = r.uniform(0, 6.28)
            blob('or', .11, p['org' if i % 3 else 'yellow'], D, (X(a) + .85 * math.cos(q), y + .85 * math.sin(q), 3.3 + r.uniform(-.4, .6)), sub=2, lump=.03)
    return d
