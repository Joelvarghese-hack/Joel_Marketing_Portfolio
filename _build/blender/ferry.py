"""The ferry and Kip, modelled in clay. The bow and Kip's face point along +Y."""
from clay import *

FONT = None


def pal():
    return dict(
        white=clay('white', '#f2eadb', prints=.18, var=.07), cream=clay('cream', '#e9dcc0', prints=.15), org=clay('org', '#e3561d', prints=.2, rough=.52),
        dorg=clay('dorg', '#c2410f', rough=.55), blue=clay('blue', '#1f6fa8', prints=.2, rough=.55), sky=clay('skyb', '#7fbcdc', rough=.6), navy=clay('navy', '#12344f', rough=.55),
        win=clay('win', '#173a56', rough=.22, spec=.6, coat=.6, bump=.15, emit='#ffc779', es=.0), wood=clay('wood', '#a8703f', scale=1.4, rnd=.14), dwood=clay('dwood', '#6d4427', scale=1.4, rnd=.12),
        grey=clay('grey', '#8d9296'), dark=clay('dark', '#24282c'), rope=clay('rope', '#d8bd8c', scale=3), brass=clay('brass', '#c99a3e', rough=.35, spec=.6),
        bulb=clay('bulb', '#ffe2a6', emit='#ffc46b', es=5.0), yellow=clay('yellow', '#f0b02f'), red=clay('red', '#cc3b2a'), green=clay('green', '#5d8f3a', rnd=.2), pink=clay('pink', '#ec8fa0'))


def torus(name, R, r, mats, parent=None, loc=(0, 0, 0), rot=(0, 0, 0), segs=28, bands=8):
    P = [(R * math.cos(2 * PI * i / segs), R * math.sin(2 * PI * i / segs), 0) for i in range(segs)]
    V, F = tube_mesh(P, r, 9, True)
    mid = [int((i // 9) / segs * bands) % 2 for i in range(len(F))] if len(mats) > 1 else None
    return add(name, V, F, mats, parent, loc, rot, midx=mid)


def plan(w, y0, y1, rf, rb, n=7):
    """Cabin outline seen from above: rounded front (rf) and back (rb)."""
    rf, rb = min(rf, w / 2 * .999), min(rb, w / 2 * .999)
    out = []
    for cx, cy, a0, r in ((w / 2 - rf, y1 - rf, 0, rf), (-w / 2 + rf, y1 - rf, 90, rf), (-w / 2 + rb, y0 + rb, 180, rb), (w / 2 - rb, y0 + rb, 270, rb)):
        for i in range(n + 1):
            a = math.radians(a0 + 90 * i / n)
            out.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    O = [out[0]]
    for p in out[1:] + [out[0]]:                       # add points on the long sides so the lumps have something to bend
        q = O[-1]
        k = int(math.dist(p, q) // .7)
        O += [(q[0] + (p[0] - q[0]) * i / (k + 1), q[1] + (p[1] - q[1]) * i / (k + 1)) for i in range(1, k + 1)] + [p]
    return np.array(O[:-1])


HL = 6.1


def half(u):
    if u > .22:
        return 1.88 * (1 - ((u - .22) / .78) ** 2.2) + .08
    if u < -.72:
        return 1.96 - .38 * ((-u - .72) / .28) ** 2
    return 1.96


def sheer(u):
    return 1.22 + .95 * max(0, (u - .05) / .95) ** 2 + .16 * max(0, (-u - .55) / .45) ** 2


def hull(p, F):
    U = np.concatenate([np.linspace(-1, .2, 22), np.linspace(.2, 1, 26)[1:]])
    lo, hi = 5, 7
    V, mi, fc = [], [], []
    ring = 2 * (lo + hi + 1)
    top = []
    for u in U:
        zs = sheer(u)
        b = max(0, (u - .12) / .88)
        vb = (.42 + .6) / (zs + .6)
        vv = list(np.linspace(0, vb, lo + 1)) + list(np.linspace(vb, 1, hi + 1)[1:])
        h = half(u)
        low = .86 - .52 * b
        row = []
        for v in vv:
            w = h * (low + (1 - low) * v ** (.75 + .7 * b))
            row.append((w, u * HL + b ** 1.4 * v * 1.15, -.6 + (zs + .6) * v))
        V += [(-w, y, z) for w, y, z in reversed(row)] + row
        top.append(row[-1])
    V = np.array(V)
    n = len(U)
    lv = lo + hi + 1
    for i in range(n - 1):
        for k in range(ring - 1):
            fc.append([i * ring + k, i * ring + k + 1, (i + 1) * ring + k + 1, (i + 1) * ring + k])
            q = (lv - 1 - k) if k < lv else (k - lv)                # distance from the keel, in rows
            mi.append(0 if (k < lv and lv - 2 - k < lo) or (k >= lv and k - lv < lo) or k == lv - 1 else 1)
    fc.append(list(range(ring))[::-1])
    mi.append(1)
    fc.append([(n - 1) * ring + k for k in range(ring)])
    mi.append(1)
    V += np.array([1, 0, 0]) * lumps(V + 3, .025, 1.1, 5)[:, None] * np.sign(V[:, :1])
    add('hull', V, fc, [p['org'], p['white']], F, midx=mi)
    # deck, rub rail, blue line
    L = [(-w * .97, y - .02, z - .3) for w, y, z in top]
    R = [(w * .97, y - .02, z - .3) for w, y, z in top]
    add('deck', np.array(L + R), [[i, i + 1, n + i + 1, n + i][::-1] for i in range(n - 1)], p['sky'], F)
    edge = [(w, y, z) for w, y, z in top] + [(-w, y, z) for w, y, z in reversed(top)]
    tube('rub', edge, p['org'], .085, F, closed=True, segs=10)
    band = [((w + .03) * (1 - .07 * max(0, (y - 1) / 6)), y - .1, z - .42) for w, y, z in top]
    tube('line', band + [(-a, b, c) for a, b, c in reversed(band)], p['blue'], .05, F, segs=8)


def side_windows(p, F, x, ys, z, w, h, frame):
    a = slab_mesh(rrect(h + .13, w + .13, .18), 0, .05, .02)
    b = slab_mesh(rrect(h, w, .15), .02, .085, .025)
    me = mesh('win_s', [(a[0], a[1], 0), (b[0], b[1], 1)], [frame, p['win']])
    for y in ys:
        inst(me, 'w', F, (x, y, z), (0, PI / 2, 0))
        inst(me, 'w', F, (-x, y, z), (0, -PI / 2, 0))


def front_windows(p, F, xs, y, z, w, h, frame, tilt=0, back=False):
    a = slab_mesh(rrect(w + .13, h + .13, .18), 0, .05, .02)
    b = slab_mesh(rrect(w, h, .15), .02, .085, .025)
    me = mesh('win_f', [(a[0], a[1], 0), (b[0], b[1], 1)], [frame, p['win']])
    for x in xs:
        inst(me, 'wf', F, (x, y, z), ((PI / 2 if back else -PI / 2) + tilt, 0, 0))


def rail(p, F, O, z, h=.5, gap=.62, mat=None, skip=None):
    mat = mat or p['white']
    pts = [(x, y) for x, y in O]
    dense = []
    for i, a in enumerate(pts):
        b = pts[(i + 1) % len(pts)]
        k = max(1, int(math.dist(a, b) / .25))
        dense += [(a[0] + (b[0] - a[0]) * j / k, a[1] + (b[1] - a[1]) * j / k) for j in range(k)]
    if skip:
        dense = [q for q in dense if not skip(*q)]
    parts, acc, last = [], 0, None
    for q in dense:
        acc += math.dist(q, last) if last else gap
        last = q
        if acc >= gap:
            acc = 0
            parts.append(tube_mesh([(q[0], q[1], z), (q[0], q[1], z + h)], .032, 6) + (0,))
    runs, cur = [], [dense[0]]
    for a, b in zip(dense, dense[1:]):
        if math.dist(a, b) > .5:
            runs.append(cur)
            cur = []
        cur.append(b)
    runs.append(cur)
    if len(runs) > 1 and math.dist(runs[-1][-1], runs[0][0]) < .5:
        runs[0] = runs.pop() + runs[0]
    for rn in runs:
        cl = len(runs) == 1 and not skip
        for hh, rr in ((h, .045), (h * .52, .03)):
            parts.append(tube_mesh([(x, y, z + hh) for x, y in rn], rr, 7, cl) + (0,))
    inst(mesh('rail', parts, [mat]), 'rail', F)


def ferry():
    p = pal()
    F = empty('ferry')
    hull(p, F)
    # main cabin, upper deck, upper cabin, roof, wheelhouse
    slab('cab1', plan(3.12, -4.55, 2.55, .5, .3), .9, 2.55, p['white'], .12, F, lump=.02, seed=3)
    slab('deck2', plan(3.62, -5.55, 3.05, 1.2, .5), 2.5, 2.72, p['org'], .09, F, lump=.02, seed=4)
    slab('deck2b', plan(3.4, -5.45, 2.95, 1.1, .45), 2.66, 2.76, p['sky'], .03, F)
    slab('cab2', plan(2.56, -3.0, 1.95, .4, .3), 2.72, 3.98, p['white'], .12, F, lump=.02, seed=6)
    slab('roof2', plan(3.0, -3.35, 2.4, 1.0, .4), 3.94, 4.12, p['blue'], .08, F, lump=.02, seed=7)
    slab('wh', plan(2.16, -.45, 1.72, .32, .3), 4.1, 5.32, p['white'], .1, F, lump=.015, seed=8)
    slab('whr', plan(2.62, -.8, 2.12, .75, .35), 5.28, 5.46, p['org'], .085, F, lump=.02, seed=9)
    side_windows(p, F, 1.55, [-3.7, -2.85, -2.0, -1.15, -.3, .55, 1.35], 1.8, .6, .62, p['cream'])
    side_windows(p, F, 1.27, [-2.35, -1.55, -.75, .05, .85], 3.36, .56, .58, p['cream'])
    side_windows(p, F, 1.07, [.1, .82], 4.72, .55, .55, p['cream'])
    front_windows(p, F, [-.6, .6], 2.54, 1.82, .8, .62, p['cream'])
    front_windows(p, F, [-.45, .45], 1.94, 3.36, .66, .58, p['cream'])
    front_windows(p, F, [-.57, 0, .57], 1.71, 4.66, .42, .56, p['cream'])
    front_windows(p, F, [-.95, .95], -4.54, 1.85, .6, .6, p['cream'], back=True)
    slab('door', rrect(.72, 1.3, .16), 0, .09, p['blue'], .03, F, (0, -4.53, 1.62), (PI / 2, 0, 0))
    blob('knob', .05, p['brass'], F, (.22, -4.66, 1.6), sub=2)
    front_windows(p, F, [-.6, .6], -2.99, 3.4, .6, .56, p['cream'], back=True)
    # name board standing on the wheelhouse roof
    for x in (-.62, .62):
        tube('nbp', [(x, 1.42, 5.35), (x, 1.42, 5.75)], p['navy'], .045, F, segs=8)
    slab('nb', rrect(2.05, .74, .2), 0, .13, p['cream'], .05, F, (0, 1.42, 5.98), (-PI / 2, 0, 0), lump=.01)
    tube('nbr', [(a, b, .065) for a, b in rrect(2.08, .77, .21)], p['org'], .05, F, (0, 1.42, 5.98), (-PI / 2, 0, 0), closed=True, segs=8)
    text('name_f', 'joel', p['navy'], .66, .03, .012, F, (0, 1.57, 5.98), (PI / 2, 0, PI), FONT, space=1.14)
    # railings
    rail(p, F, plan(3.42, -5.45, 2.95, 1.1, .45), 2.74)
    rail(p, F, plan(2.84, -3.25, 2.3, .95, .38), 4.12, .36, .7, skip=lambda x, y: y > -.6)
    # stern rail on the main deck
    st = [(-half(u) * .96, u * HL) for u in np.linspace(-.76, -.985, 6)]
    rail(p, F, st + [(-x, y) for x, y in reversed(st)], sheer(-.9) - .02, .42, .5, skip=lambda x, y: False)
    # funnel, mast, radar, lamps, flag
    lathe('funnel', [(.62, 4.1), (.6, 4.4), (.55, 5.0), (.53, 5.35)], p['org'], F, (0, -2.0, 0), lump=.02)
    lathe('funnel_b', [(.575, 4.62), (.585, 4.66), (.575, 4.92), (.56, 4.95)], p['white'], F, (0, -2.0, 0), sub=1)
    lathe('funnel_t', [(.0, 5.3), (.56, 5.3), (.6, 5.38), (.57, 5.52), (.45, 5.55), (.42, 5.42), (0, 5.4)], p['navy'], F, (0, -2.0, 0), sub=2)
    tube('mast', [(0, .1, 5.4), (0, .06, 7.1)], p['white'], .075, F, taper=lambda t: 1 - .45 * t)
    tube('yard', [(-.6, .08, 6.42), (.6, .08, 6.42)], p['white'], .04, F)
    r = empty('radar', F, (0, .3, 5.95))
    rbox('rad', 1.0, .12, .14, p['cream'], .05, r)
    lathe('radp', [(.12, -.45), (.1, 0)], p['grey'], r, sub=1)
    for x, z in ((-.6, 6.5), (.6, 6.5), (0, 7.16)):
        blob('ml', .085, p['bulb'], F, (x, .08, z), sub=2, lump=0)
    lathe('horn', [(.05, 0), (.06, .25), (.16, .42)], p['brass'], F, (.62, 1.4, 5.56), (-PI / 2, 0, 0), segs=16)
    # life rings, benches, anchor, bollards, fenders
    for s in (1, -1):
        for y, x, z in ((-4.05, 1.62, 3.05), (2.0, 1.72, 3.02)):
            torus('ring', .25, .085, [p['org'], p['white']], F, (s * x, y, z), (0, PI / 2, 0))
        torus('ring', .23, .08, [p['org'], p['white']], F, (s * 1.1, -.25, 4.62), (0, PI / 2, 0))
        for y in (-3.4, -1.0, 1.4):
            lathe('fend', [(0, -.34), (.12, -.3), (.15, 0), (.12, .3), (0, .34)], p['navy'], F, (s * 2.06, y, .62), segs=14)
        a = empty('anch', F, (s * 1.02, 5.35, 1.32))
        a.rotation_euler = (0, 0, s * -.62)
        tube('an1', [(0, 0, .22), (0, 0, -.24)], p['navy'], .04, a)
        tube('an2', [(0, -.2, -.1), (0, -.12, -.24), (0, 0, -.28), (0, .12, -.24), (0, .2, -.1)], p['navy'], .04, a)
        lathe('boll', [(.1, 0), (.09, .16), (.15, .22), (.12, .3), (0, .32)], p['navy'], F, (s * .72, 4.75, 1.48), segs=14)
        for y in (-3.55, -4.2, -4.85):
            rbox('bn', .95, .3, .08, p['wood'], .03, F, (s * .85, y, 3.02), m=1)
            rbox('bnb', .8, .1, .26, p['dwood'], .03, F, (s * .85, y, 2.86), m=1)
    # stern name
    text('name_s', 'joel', p['navy'], .74, .025, .01, F, (0, -6.13, 1.02), (PI / 2, 0, 0), FONT, space=1.12)
    text('name_k', 'KINGSTON', p['blue'], .22, .012, .004, F, (0, -6.13, .54), (PI / 2, 0, 0), FONT, space=1.3)
    # string lights from mast to bow and to stern
    for y1, z1 in ((-5.72, 4.2),):
        P = [(-1.2 * t, .06 + (y1 - .06) * t, 6.9 + (z1 - 6.9) * t - 1.1 * 4 * t * (1 - t) * .55) for t in np.linspace(0, 1, 21)]
        tube('wire', P, p['dark'], .014, F, segs=5)
        for q in P[1:-1:2]:
            blob('bul', .062, p['bulb'], F, (q[0], q[1], q[2] - .08), sub=2, lump=0)
    # flag at the stern
    tube('fp', [(-1.2, -5.35, 2.7), (-1.2, -5.6, 4.3)], p['wood'], .035, F)
    return F


def flag_mesh(w=.95, h=.52, ph=0.0, nx=12, nz=4):
    X, Z = np.meshgrid(np.linspace(0, 1, nx + 1), np.linspace(0, 1, nz + 1), indexing='ij')
    Y = .1 * X * np.sin(X * 5.5 - ph)
    V = np.stack([X * w, Y, Z * h - .06 * X * np.sin(X * 3 - ph)], -1).reshape(-1, 3)
    T = np.vstack([V + [0, .02, 0], V - [0, .02, 0]])
    n, k = len(V), nz + 1
    F, M = [], []
    for i in range(nx):
        for j in range(nz):
            q = [i * k + j, (i + 1) * k + j, (i + 1) * k + j + 1, i * k + j + 1]
            m = 0 if 1 <= j <= 2 else 1
            F += [q[::-1], [a + n for a in q]]
            M += [m, m]
    return T, F, M


def kip(parent, loc, sc=1.0, name='kip'):
    p = pal()
    sh = clay('kshell', '#ebe4d6', rough=.5, bump=.3, prints=.12, var=.05)
    lg = clay('kgrey', '#cfccc6', rough=.5, bump=.3)
    face = clay('kface', '#0b0d11', rough=.16, spec=.7, coat=.9, bump=.04)
    eye = clay('keye', '#ffd9a0', emit='#ffab4a', es=7)
    K = empty(name, parent, loc)
    K.scale = (sc,) * 3
    for s in (1, -1):
        L = empty(f'{name}_leg{s}', K, (s * .2, 0, .5))
        rbox('boot', .3, .46, .2, sh, .1, L, (0, .06, -.36), lump=.01)
        rbox('sole', .33, .5, .08, p['org'], .04, L, (0, .06, -.47), lump=.0)
        lathe('shin', [(.1, -.3), (.13, -.2), (.12, -.05), (.14, .06)], lg, L, segs=16)
        torus('knee', .125, .03, [p['org']], L, (0, 0, -.12), segs=18)
    B = empty(name + '_body', K, (0, 0, .5))
    lathe('tors', [(0, -.02), (.27, 0), (.37, .16), (.36, .36), (.27, .55), (.12, .62), (0, .63)], p['org'], B, segs=28, lump=.008)
    slab('chest', rrect(.2, .2, .099), 0, .05, eye, .02, B, (0, .345, .32), (-PI / 2, 0, 0))
    torus('chestr', .125, .022, [sh], B, (0, .362, .32), (PI / 2, 0, 0), segs=20)
    H = empty(name + '_head', B, (0, 0, .62))
    lathe('neck', [(.12, -.04), (.11, .1)], lg, H, segs=16, sub=1)
    rbox('head', 1.04, .8, .84, sh, .27, H, (0, 0, .48), lump=.012, m=4)
    slab('face', rrect(.82, .6, .2), 0, .06, face, .03, H, (0, .372, .47), (-PI / 2, 0, 0))
    for s in (1, -1):
        blob('eye', .1, eye, H, (s * .18, .435, .48), sub=3, lump=0, sq=(.72, .25, 1.12))
        lathe('ear', [(0, 0), (.19, 0), (.2, .05), (.15, .1), (0, .11)], p['org'], H, (s * .51, 0, .48), (0, s * PI / 2, 0), segs=20, sub=2)
        A = empty(f'{name}_arm{s}', B, (s * .33, 0, .45))
        lathe('up', [(.0, .06), (.1, .04), (.095, -.1), (.08, -.24), (.09, -.3)], lg, A, segs=14)
        torus('elb', .095, .026, [p['org']], A, (0, 0, -.27), segs=16)
        blob('hand', .125, p['org'], A, (0, 0, -.42), sub=3, lump=.03, sq=(.9, .9, 1.1))
        blob('thumb', .055, p['org'], A, (-s * .06, .09, -.4), sub=2, lump=0)
    tube('ant', [(0, 0, .88), (0, 0, 1.12)], lg, .025, H)
    blob('antb', .07, eye, H, (0, 0, 1.17), sub=3, lump=0)
    return K
