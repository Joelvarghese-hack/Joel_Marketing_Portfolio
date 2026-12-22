"""Clay ferry ride: Kingston to Wolfe Island in one unbroken shot. Free, rendered with Blender's Python package.
   python ride.py --view d --frames 0:229 --out out/           (d = desktop 16:9, p = phone 9:16; i0..i4 = the idle motion at each stop)"""
import bpy, sys, os, time, argparse
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
bpy.ops.wm.read_factory_settings(use_empty=True)
from docks import *
import world, ferry as fr

F = [0, 48, 96, 144, 228]                       # the frame where the ferry stands still at each stop
SIDE = [1, -1, 1, -1, -1]
sm = lambda t: (lambda q: q * q * (3 - 2 * q))(min(1, max(0, t)))
lerp = lambda a, b, t: a + (b - a) * t


def build(font):
    fr.FONT = font
    p = pal()
    G = dict(p=p)
    world.sky()
    W = world.W = Water()
    G['W'] = W
    T = trees()
    G['ferry'] = ferry()
    G['kip'] = kip(G['ferry'], (-.62, 4.35, 1.5), .95)
    G['flag'] = inst(bpy.data.meshes.new('flag'), 'flag', G['ferry'], (-1.2, -5.61, 3.72), (0, 0, -PI / 2))
    for m in (p['org'], p['white']):
        G['flag'].data.materials.append(m)
    x5, y5, _ = at(S[4])
    G['docks'] = [dock_discover(p), dock_design(p), dock_build(p), dock_launch(p), dock_grow(p, T)]
    # ---- Kingston shore
    walls = [clay('w%d' % i, c, scale=.7, rnd=.08) for i, c in enumerate(('#ead9b4', '#c9603a', '#f1e8d6', '#8fbdd6', '#e0a24a', '#b95232'))]
    roofs = [clay('r%d' % i, c, scale=.8, rnd=.08) for i, c in enumerate(('#48627a', '#a5482b', '#35536e', '#5e6d77'))]
    H = [house_mesh(k, w, d, h, walls[k % 6], roofs[(k * 3 + 1) % 4], p, side=k % 3 == 2) for k, (w, d, h) in enumerate(((3.4, 3.6, 4.6), (4.4, 4.0, 3.5), (3.0, 3.4, 5.6), (5.4, 3.8, 4.4), (3.6, 4.0, 3.2), (4.2, 3.6, 5.2), (3.2, 3.2, 4.0), (6.0, 4.0, 5.6), (3.8, 3.8, 3.0)))]
    lime = clay('lime', '#e6d6b2')
    grass = clay('grass', '#86b04f')
    rbox('shore', 330, 60, 2.0, lime, .3, None, (0, -72.5, .1), m=30, lump=.05)
    rbox('shoreg', 328, 56, .5, grass, .2, None, (0, -74, 1.2), m=30, lump=.08)
    rbox('prom', 120, 5, .3, clay('pave', '#d9c7a0', scale=.8), .1, None, (-10, -46, 1.25), m=12, lump=.03)
    rbox('pier', 3.6, 32, 1.6, lime, .15, None, (6.0, -27, .1), m=6, lump=.03)
    r = random.Random(21)
    for i, (x, y, s, h) in enumerate(((-120, -118, 60, 13), (-40, -128, 70, 10), (45, -124, 60, 12), (128, -108, 52, 15), (-190, -110, 50, 14), (190, -112, 50, 12))):
        blob('hill', 1, clay('hill%d' % (i % 2), ('#7ea653', '#6c9a5c')[i % 2], scale=.12, bump=.8), None, (x, y, 0), sub=5, lump=.06, seed=i, freq=2, sq=(s, 22, h))
    city_hall(p, (-40, -58, 1.3))
    x = -132
    k = 0
    while x < 140:
        for row, y in ((0, -54), (1, -66), (2, -78)):
            if row < 2 and -57 < x < -23:
                continue
            m = H[(k * 5 + row * 2) % 9]
            inst(m, 'h', None, (x + r.uniform(-.6, .6) + row * 1.7, y + r.uniform(-1.4, 1.4), 1.35 + row * .9), (0, 0, r.uniform(-.07, .07)), r.uniform(.95, 1.2) + row * .12)
            k += 1
        x += r.uniform(4.6, 6.2)
    cop = clay('copper', '#7fb0a2')
    # cathedral with a dome, two spires, Fort Henry on its hill
    rbox('cat', 9, 9, 8, clay('lime', '#e6d6b2'), .3, None, (-78, -62, 5), m=4, lump=.05)
    V, Fc = gable(9.2, 9.4, 3.0, .2, .04, 2)
    add('catr', V, Fc, roofs[0], None, (-78, -62, 9.0))
    lathe('catd', [(3.0, 0), (3.0, 3), (3.3, 3.2), (3.0, 4.6), (2.1, 6.4), (.7, 7.4), (.45, 8.6), (0, 9.6)], cop, None, (-78, -63, 10), segs=26, sub=2, lump=.03)
    for x, y, h in ((-98, -64, 17), (34, -62, 16), (72, -66, 15)):
        rbox('sp', 3.0, 3.0, h * .55, clay('lime', '#e6d6b2'), .25, None, (x, y, h * .275 + 1.2), m=3, lump=.04)
        lathe('spt', [(2.0, 0), (1.5, .4), (.1, h * .55), (0, h * .56)], roofs[2], None, (x, y, h * .55 + 1.1), segs=9, sub=1, lump=.03)
        rbox('spn', 4.6, 8, 5, clay('lime', '#e6d6b2'), .25, None, (x + 3.6, y, 3.5), m=3, lump=.04)
        V, Fc = gable(4.8, 8.4, 2.4, .2, .03, 4)
        add('spr', V, Fc, roofs[0], None, (x + 3.6, y, 5.9))
    rbox('fort', 34, 8, 4.4, clay('lime', '#e6d6b2'), .3, None, (122, -92, 15.4), m=10, lump=.06)
    for q in (-14, 0, 14):
        lathe('ft', [(3.4, 0), (3.2, 5.8), (3.6, 6), (3.6, 6.8), (0, 6.9)], clay('lime', '#e6d6b2'), None, (122 + q, -88, 13.2), segs=20, sub=1, lump=.05)
    for i in range(120):
        x = r.uniform(-135, 140)
        y = r.choice((-48.5, -48, -60, -72, -84))
        if -56 < x < -24 and y > -70:
            y = -48.6
            if -47 < x < -33:
                continue
        inst(T[r.choice((0, 1, 2, 3, 4))], 't', None, (x, y, 1.3 + max(0, -y - 60) * .06), (0, 0, r.uniform(0, 6)), r.uniform(.95, 1.6))
    tower(p, (-19.5, -27, 0))
    W.still.append((-19.5, -27, 3.5, 3.5))
    # ---- islands along the way
    for a in (((-22, 22, 0), 7, 5, 1, 9, 6), ((27, 33, 0), 8, 6, 2, 9, 1), ((-30, 62, 0), 9, 7, 3, 10, None), ((29, 66, 0), 7, 5, 4, 8, 0), ((-23, 96, 0), 7, 6, 5, 9, 4), ((33, 121, 0), 9, 7, 6, 11, 8),
              ((-25, 124, 0), 6, 5, 7, 7, None), ((38, 158, 0), 9, 7, 8, 11, 6), ((46, 196, 0), 11, 7, 9, 13, None)):
        island(p, W, T, a[0], a[1], a[2], 1.0, a[3], a[4], H[a[5]] if a[5] is not None else None)
    # land behind the second, third and fourth docks
    for (k, sx, sy) in ((1, 13, 17), (2, 14, 19), (3, 13, 17)):
        x, y, _ = at(S[k])
        cx = x + SIDE[k] * (8.2 + sx)
        blob('ld', 1, clay('rock', '#d3c4a2'), None, (cx, y - 1, -.4), sub=5, lump=.05, seed=k, freq=2.4, sq=(sx, sy, 1.7))
        blob('lg', 1, grass, None, (cx, y - 1, .25), sub=5, lump=.05, seed=k + 5, freq=2, sq=(sx * .9, sy * .9, 1.35))
        W.still.append((cx, y - 1, sx * .98, sy * .98))
        for i in range(17):
            a, q = r.uniform(0, 6.28), r.uniform(.5, .86)
            tx, ty = cx + sx * q * math.cos(a), y - 1 + sy * q * math.sin(a)
            if abs(tx - x) < 11 or (k == 2 and abs(tx - x) < 20 and ty > y - 12):
                continue
            inst(T[r.choice((0, 1, 3, 4, 2))], 't', None, (tx, ty, .9), (0, 0, r.uniform(0, 6)), r.uniform(1.0, 1.7))
    x, y, _ = at(S[1])                                                     # coloured boathouses behind Design
    for i, (w, rf) in enumerate(((3, 0), (4, 2), (1, 0), (2, 1), (3, 2))):
        inst(house_mesh(20 + i, 3.3, 3.6, 3.7 + (i % 2) * .8, walls[w], roofs[rf], p, chim=False), 'bh', None, (x - 11.6 - (i % 2) * .5, y - 9.5 + i * 4.1, 1.25), (0, 0, PI / 2 - PI * .28))
    x, y, _ = at(S[2])
    inst(H[7], 'shed', None, (x + 18.5, y - 14.5, 1.1), (0, 0, -.25), 1.25)
    x, y, _ = at(S[3])
    for i in range(3):
        inst(H[(i * 2 + 1) % 9], 'fh', None, (x - 13 - i * 1.0, y - 10 + i * 6.4, 1.2), (0, 0, .5), 1.0)
    # ---- boats and buoys
    G['bob'] = []
    for i, (x, y, rot, s, c) in enumerate(((-33, -8, .5, 1.25, 'org'), (-15, 6, -.5, .9, 'blue'), (24, 4, 2.2, 1.0, 'org'), (-15, 44, .8, 1.1, 'yellow'), (18, 52, -.7, 1.0, 'blue'), (-14, 78, .4, 1.1, 'org'), (22, 146, 2.6, 1.2, 'blue'),
                                            (-14, 112, .5, 1.0, 'blue'), (24, 176, .7, 1.3, 'org'), (33, 184, .5, 1.0, 'yellow'), (x5 + 17, 226, .3, 1.15, 'blue'), (x5 + 24, 214, -.4, .95, 'org'))):
        G['bob'].append((sailboat(p, (x, y, 0), rot, s, c), i * 1.3, .05))
    for i, s in enumerate((21, 30, 70, 78, 117, 126, 168, 182)):
        x, y, h = at(s)
        sd = 1 if i % 2 else -1
        G['bob'].append((buoy(p, (x + sd * 7.4 * math.cos(h), y - sd * 7.4 * math.sin(h), .1), ('red', 'green')[i % 2]), i * .8, .09))
    G['gulls'] = [(gull(p, i), q, i * 1.7) for i, q in enumerate(((4.6, -3.5, 7.0), (-4.4, -2.0, 7.7), (-3.2, -7.0, 6.6), (6.4, .5, 7.8), (-7.0, 1.0, 6.7)))]
    # ---- Wolfe Island
    for i, (x, y, a, b, h) in enumerate(((x5 - 34, 226, 27, 32, 2.2), (x5 - 20, 268, 70, 26, 4.5), (x5 + 62, 286, 62, 30, 5.5), (x5 - 70, 300, 60, 34, 11), (x5 + 10, 318, 74, 30, 10), (x5 + 110, 320, 60, 30, 12))):
        if i < 3:
            blob('wr', 1, clay('rock', '#d3c4a2'), None, (x, y, -.8), sub=5, lump=.045, seed=i, freq=2.6, sq=(a * 1.03, b * 1.03, h * .75))
            W.still.append((x, y, a * 1.0, b * 1.0))
        blob('wg', 1, clay('wgr%d' % (i % 3), ('#8db552', '#a5bf58', '#74a457')[i % 3], scale=.16, bump=.8, var=.16), None, (x, y, -.5), sub=5, lump=.045, seed=i + 4, freq=2.6, sq=(a, b, h))
    lav, sunf = clay('lav', '#8b7cc0', bump=1, scale=1.5), clay('sunf', '#f0b437', bump=1, scale=1.5)
    for k in range(9):                                                      # crop rows on the slope
        blob('row', 1, lav if k % 2 else sunf, None, (x5 + 26 + k * 3.4, 268 - k * .3, 3.3 + k * .12), sub=4, lump=.09, seed=k, freq=5, sq=(1.2, 11, 1.0))
    for i, (x, y, m, rot, s) in enumerate(((x5 - 15, 236, 1, .2, 1.05), (x5 - 21, 241, 0, -.1, 1.0), (x5 - 12, 246, 5, .1, 1.1), (x5 - 27, 235, 3, .3, 1.0), (x5 - 5, 252, 8, 0, 1.1), (x5 + 4, 256, 4, -.1, 1.1), (x5 - 20, 252, 7, .1, 1.0))):
        inst(H[m], 'vh', None, (x, y, 1.9 + (y - 236) * .07), (0, 0, PI + rot), s)
    for i in range(70):
        x, y = x5 + r.uniform(-62, 70), r.uniform(240, 300)
        if x5 + 20 < x < x5 + 60 and y < 285:
            continue
        inst(T[r.choice((0, 1, 2, 3, 4))], 't', None, (x, y, 1.6 + (y - 236) * .05), (0, 0, r.uniform(0, 6)), r.uniform(1.1, 2.0))
    for x, y in ((x5 - 13, 214), (x5 - 12, 224), (x5 - 14.5, 205), (x5 - 17, 218), (x5 - 11.5, 231)):
        inst(T[r.choice((0, 1, 3))], 't', None, (x, y, 1.3), (0, 0, r.uniform(0, 6)), r.uniform(1.2, 1.7))
    lh = empty('light', None, (x5 + 21, 249, 1.2))                          # lighthouse
    lathe('lh', [(2.1, 0), (1.9, 2), (1.35, 9.5), (1.7, 9.9), (1.7, 10.3)], p['white'], lh, segs=24, sub=1, lump=.03)
    for z, q in ((2.4, 1.88), (5.6, 1.66)):
        lathe('lb', [(q, 0), (q - .16, 1.7)], p['org'], lh, (0, 0, z), segs=24, sub=1)
    lathe('ll', [(.95, 10.2), (.95, 11.8)], p['bulb'], lh, segs=16, sub=1)
    lathe('lt', [(1.35, 11.7), (.7, 12.7), (.1, 13.3), (0, 13.9)], p['org'], lh, segs=18, sub=1)
    W.still.append((x5 + 21, 249, 5, 5))
    blob('lr', 1, clay('rock', '#d3c4a2'), None, (x5 + 21, 249, -.2), sub=4, lump=.12, freq=2.4, sq=(5, 5, 1.6))
    G['rot'] = []
    for i, (x, y, h) in enumerate(((x5 - 31, 296, 27), (x5 - 3, 308, 30), (x5 + 39, 300, 28), (x5 + 66, 318, 32), (x5 - 62, 318, 30))):
        lathe('tb', [(1.0, 0), (.62, h * .6), (.42, h)], p['white'], None, (x, y, 4), segs=14, sub=1)
        rbox('na', .95, 2.4, .95, p['white'], .3, None, (x, y - .4, h + 4.2))
        q = empty('rotor', None, (x, y - 1.8, h + 4.2))
        blob('hubb', .62, p['white'], q, sub=3, lump=0)
        for b in range(3):
            V, Fc = slab_mesh(np.array([(-.3, .3), (.35, .3), (.75, 3.2), (.28, 12), (0, 12.6), (-.22, 12)]), -.14, .14, .1, 2)
            add('bl', V, Fc, p['white'], q, (0, 0, 0), (PI / 2, b * 2 * PI / 3, 0))
        G['rot'].append((q, i * .5))
    # ---- sky things
    C = cloud_meshes(p)
    for i, (x, y, z, s) in enumerate(((-150, -205, 62, 17), (-72, -230, 78, 15), (6, -225, 60, 16), (70, -215, 84, 14), (150, -205, 64, 18), (-108, -190, 100, 10), (30, -200, 108, 10), (215, -160, 72, 16), (-215, -150, 78, 15),
                                      (-120, 440, 84, 18), (-40, 455, 118, 16), (50, 450, 92, 19), (140, 440, 120, 17), (215, 330, 80, 17), (230, 210, 74, 18), (250, 110, 88, 16), (-190, 380, 80, 18), (100, 460, 62, 12), (-20, 460, 66, 12))):
        inst(C[i % 5], 'cl', None, (x, y, z), (0, 0, 0), s)
    blob('sun', 13, clay('sund', '#f59a2e', emit='#ffa02e', es=1.6, bump=.3, scale=.1), None, (-122, -232, 116), sub=4, lump=.01)
    G['sun2'] = blob('sun2', 21, clay('sung', '#ffb04a', emit='#ffae45', es=3.2, bump=.2, scale=.1), None, (x5 + 78, 470, 34), sub=4, lump=.01)
    balloon(p, (30, 118, 24), 2.4)
    balloon(p, (-34, 146, 31), 1.7)
    L = bpy.data.lights.new('key', 'SUN')
    L.angle = .16
    G['key'] = bpy.data.objects.new('key', L)
    SC.collection.objects.link(G['key'])
    cam = bpy.data.cameras.new('cam')
    cam.clip_end = 900
    G['cam'] = bpy.data.objects.new('cam', cam)
    SC.collection.objects.link(G['cam'])
    SC.camera = G['cam']
    return G


def balloon(p, loc, s):
    B = empty('hot', None, loc)
    B.scale = (s,) * 3
    n = 24
    V, Fc = lathe_mesh([(.32, -1.7), (.6, -1.2), (1.35, -.2), (1.6, .7), (1.3, 1.6), (.6, 2.1), (0, 2.2)], n, .0, sub=4)
    m = [(i % n) // 3 % 2 for i in range(len(Fc) - 2)] + [0, 0]
    add('env', V, Fc, [p['blue'], p['org']], B, midx=m)
    rbox('bsk', .6, .6, .5, p['wood'], .1, B, (0, 0, -2.75))
    for a, b in ((1, 1), (1, -1), (-1, 1), (-1, -1)):
        tube('bl', [(a * .26, b * .26, -2.5), (a * .24, b * .24, -1.6)], p['rope'], .02, B, segs=5)


def state(f):
    """Where everything is on frame f."""
    i = max(k for k in range(5) if f >= F[k])
    if i == 4 or f == F[i]:
        return dict(i=i, t=0.0, s=S[i], v=0.0, j=i, u=0.0)
    t = (f - F[i]) / (F[i + 1] - F[i])
    e = t * t * (3 - 2 * t)
    return dict(i=i, t=t, s=lerp(S[i], S[i + 1], e), v=min(1, 6 * t * (1 - t) / 1.5 * (1.0 if i < 3 else 1.0)), j=i + 1, u=e)


def pose(G, f, ph, view):
    st = state(f)
    i, t, s, v = st['i'], st['t'], st['s'], st['v']
    p = G['p']
    w = 2 * PI * ph / 12
    x, y, h = at(s)
    d = Vector((math.sin(h), math.cos(h), 0))
    n = Vector((math.cos(h), -math.sin(h), 0))
    P = Vector((x, y, 0))
    fe = G['ferry']
    fe.location = (x, y, .05 * math.sin(w) + .02)
    turn = (at(s + 4)[2] - at(s - 4)[2]) * .25 * v
    fe.rotation_euler = (math.radians(.35 * math.sin(w + 1) + 1.1 * v), math.radians(.7 * math.sin(w)) + turn, -h)
    phone = view == 'p'
    A0, H0, B0, TS0, lens, tz, tf = (17.7, 3.55, 3.75, 1.5, 31, 2.75, 2.2) if not phone else (22.0, 4.9, 3.5, 3.0, 30, 1.15, 2.0)
    if i < 3 or (i == 3 and t == 0):
        a = SIDE[i]
        b = SIDE[min(i + 1, 3)]
        m = sm((t - .2) / .6)
        q = lerp(a, b, m) + .26 * a * math.sin(2 * PI * t) * (a != b)
        A, B, H = A0 - .8 * math.sin(PI * t), B0 * q, H0 + .35 * math.sin(PI * t)
        TS, TF, TZ, gold = TS0 * q, tf, tz, 0.0
        wide = 0.0
    else:
        t = t if i == 3 else 1.0
        m = sm((t - .06) / .66)
        bump = math.sin(PI * min(1, max(0, (t - .06) / .66))) ** 2
        wide = bump
        A = lerp(A0, -(A0 + .8), m)
        B = lerp(-B0, -(B0 + .35), m) - (4.7 if not phone else 7.5) * bump
        H = lerp(H0, H0 + .75, m) - (.5 if not phone else 0) * bump
        TS = lerp(-TS0, -TS0 * 1.15, m) * (1 - bump)
        TF, TZ = lerp(tf, 1.5, m), tz + (.35 * m if not phone else .5 * m)
        gold = sm((t - .12) / .6)
    C = P + d * A + n * B + Vector((0, 0, H))
    Q = P + d * TF + n * TS + Vector((0, 0, TZ))
    cam = G['cam']
    cam.location = C
    cam.rotation_euler = (Q - C).to_track_quat('-Z', 'Y').to_euler()
    cd = cam.data
    cd.sensor_fit = 'HORIZONTAL' if not phone else 'VERTICAL'
    cd.sensor_width = cd.sensor_height = 36
    cd.lens = lens
    cd.dof.use_dof = True
    cd.dof.focus_distance = (P + d * (3 if A > 0 else -4) - C).length
    cd.dof.aperture_fstop = .34
    fw = Q - C
    G['W'].update((C.x, C.y), math.atan2(fw.y, fw.x), math.radians(41 if not phone else 27), s, v, ph)
    # light: bright morning on the crossing, golden hour at Wolfe Island
    day, dusk = Vector((-.52, .72, .82)).normalized(), Vector((.86, -.42, .5)).normalized()
    ld = (day.lerp(dusk, gold) + Vector((0, 0, .5 * math.sin(PI * gold)))).normalized()
    G['key'].rotation_euler = ld.to_track_quat('Z', 'Y').to_euler()
    G['key'].data.energy = lerp(3.5, 3.9, gold)
    G['key'].data.color = tuple(lerp(a, b, gold) for a, b in zip((1, .94, .84), (1, .8, .58)))
    nt = SC.world.node_tree
    nt.nodes['gold'].outputs[0].default_value = gold
    nt.nodes['bg'].inputs[1].default_value = lerp(.88, .98, gold)
    p['win'].node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value = 1.7 * min(1, max(0, (gold - .55) / .45)) ** 1.3
    p['bulb'].node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value = lerp(1.6, 6.5, gold)
    # Kip: stands at the bow, waves at every dock; meets us at the stern at the end
    k = G['kip']
    J0, J1 = .15, .46                                        # last leg: one big somersault from the bow to the stern
    jt = 1.0 if i == 4 else (min(1, max(0, (t - J0) / (J1 - J0))) if i == 3 else 0.0)
    end = jt > .5
    k.location = (lerp(-.62, .95, jt), lerp(4.35, -4.75, jt), lerp(1.5, 2.76, jt) + 8.2 * 4 * jt * (1 - jt))
    still = 1 - min(1, v * 1.7)
    side = SIDE[st['i']] if st['t'] < .5 else SIDE[st['j']]
    k.rotation_euler = (-2 * PI * sm(jt), 0, lerp(-.12 * side * still, PI - .16, sm(jt)) if jt else -.12 * side * still)
    hd = bpy.data.objects['kip_head']
    hd.rotation_euler = (.03 * math.sin(w), .05 * math.sin(w), (-.42 * side * still if not end else .15) + .05 * math.sin(w))
    bpy.data.objects['kip_body'].scale = (1, 1, 1 + .012 * math.sin(w))
    arm = side if not end else 1
    for q in (1, -1):
        o = bpy.data.objects[f'kip_arm{q}']
        up = still if q == -arm or (end and q == 1) else 0
        if end:
            up = 1 if q == 1 else 0
        o.rotation_euler = (0, -q * lerp(.32, 2.2 + .34 * math.sin(w), up), 0)
    V, Ff, M = flag_mesh(1.05, .6, w)
    me = G['flag'].data
    if len(me.vertices) != len(V):
        me.from_pydata([tuple(q) for q in V], [], Ff)
        me.polygons.foreach_set('material_index', np.array(M, dtype=np.int32))
        me.polygons.foreach_set('use_smooth', np.ones(len(Ff), dtype=bool))
    me.vertices.foreach_set('co', V.astype(np.float32).ravel())
    me.update()
    bpy.data.objects['radar'].rotation_euler = (0, 0, PI * ph / 12)
    for o, a, am in G['bob']:
        o.location.z = am * math.sin(w + a)
        o.rotation_euler.x = .035 * math.sin(w + a + 1)
        o.rotation_euler.y = .045 * math.sin(w + a)
    for o, a in G['rot']:
        o.rotation_euler = (0, 2 * PI / 3 * (ph / 12) + a, 0)
    for o, q, a in G['gulls']:
        z = P + d * q[1] + n * (q[0] + 10 * wide)
        o.location = (z.x + .25 * math.sin(w + a), z.y, q[2] + .22 * math.sin(w + a))
        o.rotation_euler = (0, .12 * math.sin(w + a), -h + .15)
        for sg in (1, -1):
            bpy.data.objects[f'{o.name}_w{sg}'].rotation_euler = (0, -sg * (.1 + .5 * math.sin(2 * w + a)), 0)
    dk = G['docks'][3]
    for o, q, a in dk.balloons:
        o.location = (q[0] + .06 * math.sin(w + a), q[1], q[2] + .04 * math.sin(w + a + 1))
        o.rotation_euler = (0, .07 * math.sin(w + a), 0)
    for o in dk.confetti:
        if 'z0' not in o:
            o['z0'] = o.location.z
        o.location.z = o['z0'] - 1.1 * ((ph / 12 + o['ph']) % 1)
        o.rotation_euler = (w * o['spin'] + o['ph'] * 6, w + o['ph'] * 9, o['ph'] * 6)
    bpy.data.objects['hook'].rotation_euler = (.05 * math.sin(w), .06 * math.sin(w + 1), 0)


def setup(a):
    s = SC
    s.render.engine = 'CYCLES'
    c = s.cycles
    c.device = 'CPU'
    c.samples = a.spp
    c.use_adaptive_sampling = True
    c.adaptive_threshold = .06
    c.use_denoising = True
    c.denoiser = 'OPENIMAGEDENOISE'
    c.max_bounces, c.diffuse_bounces, c.glossy_bounces, c.transmission_bounces = 3, 2, 1, 1
    c.caustics_reflective = c.caustics_refractive = False
    c.sample_clamp_indirect = 4
    if a.fast:                                              # the second bounce becomes soft ambient light
        c.use_fast_gi, c.fast_gi_method, c.ao_bounces, c.ao_bounces_render = True, 'REPLACE', 1, 1
        SC.world.light_settings.distance = 6
        c.adaptive_threshold = .1
    s.render.use_persistent_data = True
    s.render.resolution_x, s.render.resolution_y = (int(q) for q in a.size.split('x'))
    s.render.image_settings.file_format = 'PNG'
    s.view_settings.view_transform = 'Khronos PBR Neutral'
    s.view_settings.exposure = a.ev


if __name__ == '__main__':
    q = argparse.ArgumentParser()
    q.add_argument('--view', default='d')
    q.add_argument('--frames', default='0')
    q.add_argument('--out', default='out')
    q.add_argument('--size', default='1280x720')
    q.add_argument('--spp', type=int, default=14)
    q.add_argument('--ev', type=float, default=0.0)
    q.add_argument('--fast', type=int, default=0)
    q.add_argument('--font', default=None)
    q.add_argument('--blend', default=None)
    a = q.parse_args()
    t = time.time()
    G = build(a.font)
    setup(a)
    print(f'BUILT {time.time() - t:.1f}s objects {len(bpy.data.objects)}', flush=True)
    os.makedirs(a.out, exist_ok=True)
    if a.blend:
        pose(G, 0, 0, a.view)
        bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath(a.blend))
    L = []
    for k in a.frames.split(','):
        if k.startswith('i'):                               # idle motion: the same place, eleven more moments
            c = int(k[1])
            L += [(F[c], ph, f'i{c}_{ph:02d}') for ph in range(1, 12)]
        elif ':' in k:
            b = [int(z) for z in k.split(':')]
            L += [(f, f % 12, f'{f:04d}') for f in range(*b)]
        else:
            L.append((int(k), int(k) % 12, f'{int(k):04d}'))
    for f, ph, nm in L:
        path = os.path.abspath(os.path.join(a.out, f'{a.view}_{nm}.png'))
        if os.path.exists(path):
            continue
        t = time.time()
        pose(G, f, ph, a.view)
        SC.render.filepath = path + '.tmp.png'
        bpy.ops.render.render(write_still=True)
        os.replace(path + '.tmp.png', path)
        print(f'FRAME {nm} {time.time() - t:.1f}s', flush=True)
