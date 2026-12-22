"""Kingston harbour in clay: route, water, sky, skyline, trees, boats and the five docks."""
import ferry as fr
from ferry import *

R = random.Random(11)

# ---------- route ----------
S = [0.0, 48.0, 96.0, 144.0, 214.0]                      # where the ferry stops, in units along the route
AMP = math.radians(13)


def heading(s):
    if s <= 144:
        return AMP * math.sin(PI * s / 48) if s > 0 else 0.0
    return math.radians(9) * math.sin(PI * (s - 144) / 70) * (1 if s < 214 else 0)


_ss = np.arange(-90, 330, .25)
_hh = np.array([heading(s) for s in _ss])
_x = np.concatenate([[0], np.cumsum(np.sin((_hh[1:] + _hh[:-1]) / 2) * .25)])
_y = np.concatenate([[0], np.cumsum(np.cos((_hh[1:] + _hh[:-1]) / 2) * .25)])
_i0 = int(np.argmin(np.abs(_ss)))
_x -= _x[_i0]
_y -= _y[_i0]


def at(s):
    return float(np.interp(s, _ss, _x)), float(np.interp(s, _ss, _y)), float(np.interp(s, _ss, _hh))


# ---------- water ----------
class Water:
    """A sculpted sea that is rebuilt around the camera every frame. The waves repeat every 12 frames."""

    def __init__(self, nr=300, na=210, r0=1.6, r1=520):
        self.nr, self.na = nr, na
        self.rr = r0 * (r1 / r0) ** (np.arange(nr) / (nr - 1))
        V = np.zeros((nr * na, 3))
        F = [[i * na + j, i * na + j + 1, (i + 1) * na + j + 1, (i + 1) * na + j] for i in range(nr - 1) for j in range(na - 1)]
        self.o = add('water', V, F, self.mat())
        me = self.o.data
        me.attributes.new('foam', 'FLOAT', 'POINT')
        me.attributes.new('lift', 'FLOAT', 'POINT')
        self.still = []                                    # (x, y, rx, ry) islands with a foam line

    def mat(self):
        m = bpy.data.materials.new('water')
        m.use_nodes = True
        nt = m.node_tree
        b = nt.nodes['Principled BSDF']
        L = nt.links
        tc = nt.nodes.new('ShaderNodeTexCoord').outputs['Object']

        def attr(n):
            a = nt.nodes.new('ShaderNodeAttribute')
            a.attribute_name = n
            return a.outputs['Fac'] if 'Fac' in a.outputs else a.outputs[2]
        lift, foam = attr('lift'), attr('foam')
        big = _noise(nt, tc, .06, 2, .55, .6)
        base = _mix(nt, _math(nt, 'MINIMUM', _math(nt, 'MAXIMUM', _math(nt, 'MULTIPLY_ADD', big, 2.6, -.8), 0.), 1.), hexc('#155c8d'), hexc('#2a8bbd'))
        cr = _math(nt, 'MINIMUM', _math(nt, 'MAXIMUM', _math(nt, 'MULTIPLY_ADD', lift, 2.2, -1.05), 0.), .8)
        base = _mix(nt, cr, base, hexc('#79c4df'))
        fine = _noise(nt, tc, 2.6, 3, .6, .4)
        fm = _math(nt, 'MINIMUM', _math(nt, 'MAXIMUM', _math(nt, 'MULTIPLY_ADD', _math(nt, 'ADD', foam, _math(nt, 'MULTIPLY_ADD', fine, .7, -.35)), 5.0, -1.9), 0.), 1.)
        base = _mix(nt, fm, base, hexc('#f4f3ec'))
        L.new(base, b.inputs['Base Color'])
        b.inputs['Roughness'].default_value = .38
        b.inputs['Specular IOR Level'].default_value = .45
        b.inputs['Coat Weight'].default_value = .25
        b.inputs['Coat Roughness'].default_value = .3
        bu = nt.nodes.new('ShaderNodeBump')
        bu.inputs['Strength'].default_value = .5
        bu.inputs['Distance'].default_value = .12
        h = _math(nt, 'MULTIPLY_ADD', _noise(nt, tc, 1.2, 2, .5, .5), 1.0, _math(nt, 'MULTIPLY_ADD', fine, .35, _math(nt, 'MULTIPLY', fm, .35)))
        L.new(h, bu.inputs['Height'])
        L.new(bu.outputs[0], b.inputs['Normal'])
        return m

    def update(self, cam, ang, half_fov, s, speed, ph):
        a = ang + np.linspace(half_fov, -half_fov, self.na)
        X = cam[0] + np.outer(self.rr, np.cos(a))
        Y = cam[1] + np.outer(self.rr, np.sin(a))
        D = self.rr[:, None]
        t = 2 * PI * ph / 12
        wob = 1.3 * np.sin(.17 * X + .11 * Y + 1) + .9 * np.sin(.07 * X - .19 * Y)

        def roll(kx, ky, n, p):                            # rounded crest, tight crease: like rolled clay
            return np.abs(np.sin((kx * X + ky * Y + wob + n * t + p) / 2)) ** .85
        w1 = roll(.62, 2.05, 1, 0)
        w2 = roll(-1.0, 2.9, -1, 2.1)
        w3 = roll(1.9, 4.6, 2, .7)
        lift = .6 * w1 + .24 * w2 + .16 * w3
        fade = np.clip(1.12 - D / 120, .12, 1)
        H = (lift - .66) * .3 * fade
        # wake and bow wave follow the real route
        sy = np.interp(Y, _y, _ss)
        b = np.abs((X - np.interp(Y, _y, _x)) * np.cos(np.interp(Y, _y, _hh)))
        al = sy - s                                        # + ahead of the ferry's middle, - behind
        foam = np.zeros_like(X)
        if speed > .01:
            back = np.clip(6.9 - al, 0, None)
            arm = .35 + .46 * back ** .93
            on = np.where(al < 6.9, 1.0, 0.0) * np.clip(back / 1.2, 0, 1)
            ridge = np.exp(-((b - arm) / (.34 + .025 * back)) ** 2) * np.exp(-back / 17) * on
            H += .34 * speed * ridge
            foam += 1.0 * speed * ridge * np.exp(-back / 13)
            hw = np.interp(al, [-6.3, -6.1, 1.3, 4, 6, 7.2], [1.4, 1.9, 1.95, 1.55, .7, 0])
            near = np.exp(-(np.clip(b - hw, 0, None) / .3) ** 2) * np.where((al < 7.1) & (al > -6.6), 1, 0)
            foam += .85 * speed * near
            tail = np.where(al < -5.8, 1, 0) * np.exp(-(b / (1.5 + .05 * np.clip(-al - 6, 0, 80))) ** 4) * np.exp(-np.clip(-al - 6, 0, None) / 20)
            foam += .8 * speed * tail * (.55 + .45 * np.sin(b * 5 + al * .9 + t))
            H += .1 * speed * tail * np.sin(al * 1.9 + 2 * t)
        else:
            hw = np.interp(al, [-6.3, -6.1, 1.3, 4, 6, 7.2], [1.4, 1.9, 1.95, 1.55, .7, 0])
        for x, y, rx, ry in self.still:
            q = np.sqrt(((X - x) / rx) ** 2 + ((Y - y) / ry) ** 2)
            e = (q - 1) * min(rx, ry)
            foam += .62 * np.exp(-((e - .25 - .1 * np.sin(t + X)) / .28) ** 2)
        V = np.stack([X, Y, H], -1).reshape(-1, 3).astype(np.float32)
        me = self.o.data
        me.vertices.foreach_set('co', V.ravel())
        me.attributes['foam'].data.foreach_set('value', np.clip(foam, 0, 1.2).astype(np.float32).ravel())
        me.attributes['lift'].data.foreach_set('value', (lift * fade + .5 * (1 - fade)).astype(np.float32).ravel())
        me.update()


from clay import _noise, _math, _mix  # noqa: E402


# ---------- sky ----------
def sky():
    w = bpy.data.worlds.new('sky')
    SC.world = w
    w.use_nodes = True
    nt = w.node_tree
    bg = nt.nodes['Background']
    tc = nt.nodes.new('ShaderNodeTexCoord').outputs['Generated']
    sep = nt.nodes.new('ShaderNodeSeparateXYZ')
    nt.links.new(tc, sep.inputs[0])
    z = _math(nt, 'ADD', sep.outputs[2], _math(nt, 'MULTIPLY_ADD', _noise(nt, tc, 2.2, 3, .55, .8), .09, -.045))

    def ramp(stops):
        r = nt.nodes.new('ShaderNodeValToRGB')
        e = r.color_ramp.elements
        while len(e) < len(stops):
            e.new(.5)
        for q, (p, c) in zip(e, stops):
            q.position = p
            q.color = hexc(c)
        nt.links.new(z, r.inputs[0])
        return r.outputs[0]
    day = ramp([(0, '#dff0f6'), (.1, '#b5dcef'), (.3, '#74b9e2'), (.75, '#3d8fcb')])
    gold = ramp([(0, '#ffe3ae'), (.05, '#ffd09a'), (.13, '#f4bfa6'), (.22, '#b9bfd4'), (.36, '#6fa6d0'), (.8, '#2f77b0')])
    g = nt.nodes.new('ShaderNodeValue')
    g.name = 'gold'
    g.outputs[0].default_value = 0
    nt.links.new(_mix(nt, g.outputs[0], day, gold), bg.inputs[0])
    bg.name = 'bg'
    bg.inputs[1].default_value = .85
    return w


def cloud_meshes(p):
    mt = clay('cloud', '#fbfaf6', rough=.85, bump=.7, var=.04, spec=.12, scale=.35, emit='#ffffff', es=.1)
    out = []
    for k in range(5):
        r = random.Random(k + 3)
        parts = []
        for i in range(r.randint(8, 12)):
            t = r.uniform(-1, 1)
            q = r.uniform(.42, .8) * (1.15 - .6 * abs(t))
            V, F = blob_mesh(q, 3, .1, r.randint(0, 99), 1.4)
            V = V + [t * 1.75, r.uniform(-.35, .35), q * .55 + r.uniform(0, .35) * (1 - abs(t))]
            V[:, 2] = np.where(V[:, 2] < .08, .08 + (V[:, 2] - .08) * .15, V[:, 2])
            parts.append((V, F, 0))
        out.append(mesh('cloud', parts, [mt]))
    return out


# ---------- trees, houses, boats ----------
def trees():
    tk = clay('trunk', '#7a4e2c')
    out = []
    for k, (c, n) in enumerate((('#5f9440', 'g1'), ('#78a94a', 'g2'), ('#3f7a4a', 'g3'), ('#8fb64e', 'g4'))):
        r = random.Random(k)
        g = clay('leaf' + n, c, rough=.75, bump=.9, scale=1.6, var=.16, rnd=.1)
        parts = [lathe_mesh([(.2, 0), (.13, .5), (.12, 1.3)], 9, 0, sub=1) + (0,)]
        for i in range(7):
            a = i * 2.4
            q = r.uniform(.5, .78)
            parts.append(move(blob_mesh(q, 3, .16, i + k * 9, 2.2), (math.cos(a) * .55 * (i > 0), math.sin(a) * .5 * (i > 0), 1.75 + r.uniform(-.3, .5) + (.55 if i == 0 else 0))) + (1,))
        out.append(mesh('tree', parts, [tk, g]))
    pine = clay('pine', '#2f6650', rough=.75, bump=.9, scale=1.6, rnd=.12)
    parts = [lathe_mesh([(.14, 0), (.12, .6)], 8, sub=1) + (0,)]
    for i, (q, z) in enumerate(((.95, .5), (.76, 1.15), (.55, 1.8), (.34, 2.45))):
        parts.append(move(lathe_mesh([(0, 0), (q, .02), (q * .9, .16), (q * .4, .7), (0, 1.0)], 14, .07, i, 2.2, 3), (0, 0, z)) + (1,))
    out.append(mesh('pine', parts, [tk, pine]))
    return out


def gable(w, d, h, over=.3, lump=.02, seed=0):
    """Pitched roof: ridge along X when used on a house front that faces Y."""
    a = w / 2 + over
    O = [(-a, 0), (-a * .3, 0), (a * .3, 0), (a, 0), (a, .16), (a * .5, h * .5 + .1), (.09, h), (-.09, h), (-a * .5, h * .5 + .1), (-a, .16)]
    return move(slab_mesh(O, -d / 2 - over * .6, d / 2 + over * .6, .07, 2, lump, seed), rot=(PI / 2, 0, 0))


def house_mesh(k, w, d, h, wall, roof, p, side=False, chim=True):
    r = random.Random(k)
    parts = [move(rbox_mesh(w, d, h, .1, 3, .035, k), (0, 0, h / 2)) + (0,)]
    g = gable(d if side else w, w if side else d, r.uniform(.9, 1.5) * (.7 if side else 1), .22, .03, k)
    parts.append(move(g, (0, 0, h - .03), (0, 0, PI / 2 if side else 0)) + (1,))
    win = slab_mesh(rrect(.44, .6, .08), 0, .07, .02, 2)
    fr_ = slab_mesh(rrect(.58, .74, .1), 0, .04, .02, 2)
    nx, nz = max(1, int(w / 1.05)), max(1, int(h / 1.25))
    for i in range(nx):
        for j in range(nz):
            x = (i - (nx - 1) / 2) * w / (nx + .15)
            z = .85 + j * 1.25
            if j == 0 and i == nx // 2:
                parts.append(move(slab_mesh(rrect(.6, 1.15, .1), 0, .08, .02, 2), (x, d / 2, .6), (-PI / 2, 0, 0)) + (3,))
                continue
            parts.append(move(fr_, (x, d / 2, z), (-PI / 2, 0, 0)) + (2,))
            parts.append(move(win, (x, d / 2 + .02, z), (-PI / 2, 0, 0)) + (4,))
    if chim:
        parts.append(move(rbox_mesh(.4, .4, 1.2, .07, 1, .02, k), (w * .28, -d * .1, h + .9)) + (5,))
    return mesh('house', parts, [wall, roof, p['white'], p['org'] if k % 2 else p['blue'], p['win'], clay('brick2', '#a9512f')])


def city_hall(p, loc, rot=0):
    """Kingston City Hall: limestone front, columns, green dome with a clock."""
    C = empty('cityhall', None, loc)
    C.rotation_euler = (0, 0, rot)
    st = clay('lime', '#e6d6b2', stone=.9, bump=.5, scale=.6)
    st2 = clay('lime2', '#efe3c6', scale=.7)
    cop = clay('copper', '#7fb0a2', rough=.55, scale=.8)
    roof = clay('slate', '#48627a', scale=.7)
    rbox('m', 27, 7, 5.6, st, .18, C, (0, 0, 2.8), m=6, lump=.03)
    rbox('mc', 27.6, 7.6, .4, st2, .15, C, (0, 0, 5.7), m=6, lump=.03)
    for s in (1, -1):
        rbox('pav', 5.2, 8.6, 6.6, st, .18, C, (s * 11.6, .2, 3.3), m=4, lump=.03)
        rbox('pavc', 5.7, 9.1, .4, st2, .15, C, (s * 11.6, .2, 6.65), m=3)
        V, F = gable(5.4, 8.8, 1.5, .1, .03, 3)
        add('pr', V, F, roof, C, (s * 11.6, .2, 6.8))
    rbox('mr', 17.5, 6.4, 1.0, roof, .4, C, (0, -.2, 6.2), m=4, lump=.04)
    rbox('port', 9.4, 3.4, 1.0, st2, .12, C, (0, 5, .4))
    for i in range(3):
        rbox('step', 9.8 + i * .7, .7, .28, st2, .08, C, (0, 6.9 + i * .55, .62 - i * .24))
    for i in range(6):
        lathe('col', [(.42, 0), (.42, .2), (.31, .35), (.28, 3.9), (.4, 4.1), (.42, 4.4)], st2, C, ((i - 2.5) * 1.62, 6.0, .85), segs=14, sub=1)
    rbox('ent', 9.6, 3.6, .7, st2, .12, C, (0, 5, 5.55))
    V, F = gable(9.6, 3.5, 2.0, .15, .02, 5)
    add('ped', V, F, st2, C, (0, 5, 5.85))
    blob('pedr', .52, p['org'], C, (0, 6.95, 6.65), sq=(1, .3, 1), sub=2, lump=0)
    win = mesh('chw', [slab_mesh(rrect(1.0, 1.75, .3), 0, .06, .02) + (0,), slab_mesh(rrect(.78, 1.5, .24), .03, .1, .02) + (1,)], [p['white'], p['win']])
    for j, z in enumerate((1.65, 4.1)):
        for x in (-8.2, -6.4, 6.4, 8.2, -5.0 + 9.9, -4.9):
            inst(win, 'w', C, (x, 3.52, z), (-PI / 2, 0, 0))
        for x in (-12.8, -10.4, 10.4, 12.8):
            inst(win, 'w', C, (x, 4.52, z + .1), (-PI / 2, 0, 0))
    lathe('drum0', [(4.0, 0), (4.0, 1.2), (3.6, 1.3)], st2, C, (0, 0, 6.2), segs=28, sub=1)
    lathe('drum', [(3.1, 0), (3.1, 3.4), (3.45, 3.55), (3.45, 3.9), (3.1, 4.0)], st, C, (0, 0, 7.4), segs=28, sub=1)
    for i in range(12):
        a = i * PI / 6 + PI / 12
        lathe('dc', [(.22, 0), (.2, 2.9), (.28, 3.1)], st2, C, (3.25 * math.cos(a), 3.25 * math.sin(a), 7.6), segs=8, sub=1)
    lathe('dome', [(3.2, 0), (3.12, .9), (2.6, 2.3), (1.6, 3.4), (.8, 3.85)], cop, C, (0, 0, 11.3), segs=32, lump=.02)
    for a in (0, PI / 2, PI, -PI / 2):
        x, y = math.sin(a), math.cos(a)
        slab('ck', rrect(1.9, 1.9, .94), 0, .16, st2, .05, C, (x * 2.85, y * 2.85, 12.75), (-PI / 2 + .35, 0, -a))
        slab('ck2', rrect(1.5, 1.5, .74), .1, .22, p['white'], .03, C, (x * 2.85, y * 2.85, 12.75), (-PI / 2 + .35, 0, -a))
        for ln, an in ((.5, .6), (.62, 3.9)):
            tube('hand', [(0, 0, .24), (ln * math.sin(an), ln * math.cos(an), .24)], p['navy'], .05, C, (x * 2.85, y * 2.85, 12.75), (-PI / 2 + .35, 0, -a), segs=6)
    lathe('lan', [(.95, 0), (.95, .25), (.7, .35), (.68, 1.5), (.9, 1.6), (.85, 1.8), (.5, 2.3), (.1, 2.7), (.06, 4.0)], cop, C, (0, 0, 15.0), segs=18, sub=1)
    blob('fin', .2, p['brass'], C, (0, 0, 19.0), sub=2, lump=0)
    return C


def tower(p, loc, r=3.2, h=4.2):
    """Round limestone Martello tower standing in the harbour."""
    T = empty('martello', None, loc)
    st = clay('lime', '#e6d6b2', stone=.9)
    lathe('mt', [(r * 1.08, -.6), (r * 1.05, .4), (r, h * .55), (r * .96, h - .5), (r * 1.06, h - .35), (r * 1.06, h), (r * .8, h), (r * .8, h - .3), (0, h - .3)], st, T, segs=32, lump=.05, sub=1)
    lathe('mr', [(r * .98, h), (r * .5, h + 1.0), (0, h + 1.5)], clay('redroof', '#b8492b', scale=.8), T, segs=28, lump=.04, sub=2)
    for a in (-.7, .2, 1.1):
        rbox('sl', .35, .4, .8, p['navy'], .08, T, (r * math.sin(a), r * math.cos(a), h * .55), (0, 0, -a))
    return T


def sailboat(p, loc, rot=0, sc=1.0, col='org'):
    B = empty('sail', None, loc)
    B.rotation_euler = (0, 0, rot)
    B.scale = (sc,) * 3
    O = [(0, 1.75), (.28, 1.2), (.5, .5), (.55, -.4), (.42, -1.35), (-.42, -1.35), (-.55, -.4), (-.5, .5), (-.28, 1.2)]
    slab('sh', O, -.2, .42, p[col], .16, B, lump=.01)
    slab('sd', np.array(O) * .84, .38, .47, p['wood'], .03, B)
    tube('sm', [(0, .15, .4), (0, .15, 4.3)], p['wood'], .055, B)
    for V2, mt in ((((.02, .5), (.02, 4.15), (.35, 2.9), (.72, 1.6), (1.35, .62)), 'white'), (((-.08, .65), (-.08, 3.5), (-.5, 1.9), (-1.05, .7)), 'cream')):
        s = slab_mesh(np.array(V2)[::-1 if V2[2][0] > 0 else 1], -.035, .035, .03, 2)
        V, F = s
        V = V.copy()
        V[:, 2] += .22 * np.sin(np.clip(np.abs(V[:, 0]) / 1.3, 0, 1) * PI)
        add('sl', V, F, p[mt], B, (0, .15, .1), (PI / 2, 0, -PI / 2))
    return B


def buoy(p, loc, col='red'):
    B = empty('buoy', None, loc)
    lathe('b1', [(0, -.4), (.55, -.3), (.62, 0), (.55, .22), (.3, .34)], p[col], B, segs=20)
    lathe('b2', [(.3, .25), (.24, 1.3), (.1, 1.75)], p['white'], B, segs=16, sub=1)
    lathe('b3', [(.27, .7), (.255, 1.05)], p[col], B, segs=16, sub=1)
    blob('b4', .15, p['bulb'], B, (0, 0, 1.88), sub=2, lump=0)
    return B


def gull(p, i):
    G = empty(f'gull{i}')
    blob('gb', .24, p['white'], G, sub=2, sq=(.75, 1.7, .7), lump=.02)
    blob('gh', .13, p['white'], G, (0, .42, .1), sub=2, lump=0)
    lathe('gk', [(.05, 0), (0, .16)], p['yellow'], G, (0, .52, .09), (-PI / 2, 0, 0), segs=8, sub=1)
    for s in (1, -1):
        W = empty(f'gull{i}_w{s}', G, (s * .12, .05, .08))
        O = [(0, .2), (.5, .24), (1.05, .0), (.95, -.12), (.45, -.08), (0, -.16)]
        V, F = slab_mesh(np.array(O)[::-1], -.03, .03, .025, 2)
        V[:, 2] += .16 * np.sin(np.clip(V[:, 0] / 1.05, 0, 1) * PI * .8)
        V[:, 0] *= s
        add('gw', V, F if s < 0 else [f[::-1] for f in F], p['white'], W)
    return G


def island(p, W, T, loc, rx, ry, h=.9, seed=0, n=8, house=None):
    I = empty('island', None, loc)
    r = random.Random(seed)
    rock = clay('rock', '#d3c4a2', bump=.9, scale=.7, var=.16)
    grass = clay('grass', '#86b04f', rough=.8, bump=.8, var=.14)
    blob('ir', 1, rock, I, (0, 0, -.25), sub=4, lump=.13, seed=seed, freq=2.4, sq=(rx, ry, h + .35))
    blob('ig', 1, grass, I, (0, 0, h * .52), sub=4, lump=.1, seed=seed + 1, freq=2, sq=(rx * .8, ry * .8, h * .62))
    for i in range(n):
        a, q = r.uniform(0, 6.28), r.uniform(.1, .68) ** .7
        inst(T[r.choice((0, 1, 2, 3, 4, 4))], 't', I, (rx * q * math.cos(a), ry * q * math.sin(a), h * .78), (0, 0, r.uniform(0, 6)), r.uniform(.8, 1.35))
    for i in range(5):
        a = r.uniform(0, 6.28)
        blob('is', r.uniform(.35, .8), rock, I, (rx * 1.02 * math.cos(a), ry * 1.02 * math.sin(a), 0), sub=3, lump=.16, seed=i, sq=(1.2, 1, .7))
    if house:
        inst(house, 'h', I, (0, 0, h * .85), (0, 0, r.uniform(-.4, .4)))
    W.still.append((loc[0], loc[1], rx * .97, ry * .97))
    return I
