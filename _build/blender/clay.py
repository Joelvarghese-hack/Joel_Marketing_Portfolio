"""Clay building blocks for Blender: soft hand-made shapes and matte clay materials. Everything is made in code."""
import bpy, math, random
import numpy as np
from mathutils import Vector, Matrix, Euler

SC = bpy.context.scene
MATS = {}
PI = math.pi


def hexc(h, k=1.0):
    h = h.lstrip('#')
    v = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    return tuple(min(1, k * (c / 12.92 if c <= .04045 else ((c + .055) / 1.055) ** 2.4)) for c in v) + (1,)


def _noise(nt, vec, scale, detail=2.0, rough=.5, dist=0.0):
    n = nt.nodes.new('ShaderNodeTexNoise')
    n.inputs['Scale'].default_value = scale
    n.inputs['Detail'].default_value = detail
    n.inputs['Roughness'].default_value = rough
    n.inputs['Distortion'].default_value = dist
    nt.links.new(vec, n.inputs['Vector'])
    return n.outputs[0]


def _math(nt, op, a, b=None, c=None):
    m = nt.nodes.new('ShaderNodeMath')
    m.operation = op
    for i, v in enumerate((a, b, c)):
        if v is None:
            continue
        if isinstance(v, (int, float)):
            m.inputs[i].default_value = v
        else:
            nt.links.new(v, m.inputs[i])
    return m.outputs[0]


def _mix(nt, f, a, b, mode='MIX'):
    m = nt.nodes.new('ShaderNodeMix')
    m.data_type = 'RGBA'
    m.blend_type = mode
    for i, v in ((0, f), (6, a), (7, b)):
        if isinstance(v, (int, float, tuple)):
            m.inputs[i].default_value = v
        else:
            nt.links.new(v, m.inputs[i])
    return m.outputs[2]


def clay(name, col, rough=.6, bump=.55, scale=1.0, var=.12, spec=.3, coat=0.0, emit=None, es=0.0, rnd=.0, stone=0.0, prints=.0, stripes=None):
    """Matte clay. bump = thumb dents, prints = fingerprint ridges, stone = block joints, rnd = tone change per object."""
    if name in MATS:
        return MATS[name]
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree
    b = nt.nodes['Principled BSDF']
    tc = nt.nodes.new('ShaderNodeTexCoord').outputs['Object']
    big = _noise(nt, tc, 1.5 * scale, 1.5)
    fine = _noise(nt, tc, 7.5 * scale, 2.5, .55)
    base = _mix(nt, _math(nt, 'SMOOTH_MIN', _math(nt, 'MAXIMUM', _math(nt, 'MULTIPLY_ADD', big, 2.2, -.6), 0.0), 1.0, .1), hexc(col, 1 - var), hexc(col, 1 + var * .9))
    if stripes:                                   # (axis, width, second colour)
        ax, wd, c2 = stripes
        sep = nt.nodes.new('ShaderNodeSeparateXYZ')
        nt.links.new(tc, sep.inputs[0])
        f = _math(nt, 'GREATER_THAN', _math(nt, 'PINGPONG', sep.outputs[ax], wd), wd / 2)
        base = _mix(nt, f, base, hexc(c2))
    if rnd:
        oi = nt.nodes.new('ShaderNodeObjectInfo')
        hs = nt.nodes.new('ShaderNodeHueSaturation')
        nt.links.new(_math(nt, 'MULTIPLY_ADD', oi.outputs['Random'], rnd * 2, 1 - rnd), hs.inputs['Value'])
        nt.links.new(_math(nt, 'MULTIPLY_ADD', oi.outputs['Random'], rnd * .12, .5 - rnd * .06), hs.inputs['Hue'])
        nt.links.new(base, hs.inputs['Color'])
        base = hs.outputs[0]
    h = _math(nt, 'MULTIPLY_ADD', big, 1.0, _math(nt, 'MULTIPLY', fine, .32))
    if stone:
        br = nt.nodes.new('ShaderNodeTexBrick')
        mp = nt.nodes.new('ShaderNodeMapping')
        mp.inputs['Rotation'].default_value = (PI / 2, 0, 0)
        nt.links.new(tc, mp.inputs[0])
        nt.links.new(mp.outputs[0], br.inputs['Vector'])
        br.inputs['Scale'].default_value = stone
        br.inputs['Mortar Size'].default_value = .035
        br.inputs['Mortar Smooth'].default_value = .6
        br.inputs['Color1'].default_value = (1, 1, 1, 1)
        br.inputs['Color2'].default_value = (.8, .8, .8, 1)
        br.inputs['Mortar'].default_value = (.35, .35, .35, 1)
        base = _mix(nt, .55, base, br.outputs[0], 'MULTIPLY')
        h = _math(nt, 'ADD', h, _math(nt, 'MULTIPLY', br.outputs[1], -.9))
    if prints:
        w = nt.nodes.new('ShaderNodeTexWave')
        w.wave_type = 'RINGS'
        w.inputs['Scale'].default_value = 5.5
        w.inputs['Distortion'].default_value = 5
        w.inputs['Detail'].default_value = 1
        nt.links.new(tc, w.inputs['Vector'])
        patch = _math(nt, 'MAXIMUM', _math(nt, 'MULTIPLY_ADD', _noise(nt, tc, 1.1, 0), 5, -2.7), 0.0)
        h = _math(nt, 'ADD', h, _math(nt, 'MULTIPLY', _math(nt, 'MULTIPLY', w.outputs[1], _math(nt, 'MINIMUM', patch, 1.0)), prints))
    bu = nt.nodes.new('ShaderNodeBump')
    bu.inputs['Strength'].default_value = bump
    bu.inputs['Distance'].default_value = .09
    nt.links.new(h, bu.inputs['Height'])
    nt.links.new(bu.outputs[0], b.inputs['Normal'])
    nt.links.new(base, b.inputs['Base Color'])
    b.inputs['Roughness'].default_value = rough
    b.inputs['Specular IOR Level'].default_value = spec
    b.inputs['Coat Weight'].default_value = coat
    b.inputs['Coat Roughness'].default_value = .25
    if emit:
        m.cycles.emission_sampling = 'NONE'        # small lamps glow without costing render time
        b.inputs['Emission Color'].default_value = hexc(emit)
        b.inputs['Emission Strength'].default_value = es
    MATS[name] = m
    return m


# ---------- shapes ----------
def lumps(P, amp, freq, seed):
    """Smooth hand-made unevenness: a few random sine waves, same value for the same place."""
    if amp <= 0:
        return np.zeros(len(P))
    r = np.random.RandomState(seed)
    out = np.zeros(len(P))
    for i in range(6):
        d = r.normal(size=3)
        d /= np.linalg.norm(d)
        out += np.sin(P @ d * freq * (1 + .55 * i) * 2 * PI / 3 + r.uniform(0, 6.28)) / (1 + .6 * i)
    return out * amp / 2.4


def add(name, V, F, mat, parent=None, loc=(0, 0, 0), rot=(0, 0, 0), smooth=True, midx=None):
    me = bpy.data.meshes.new(name)
    me.from_pydata([tuple(v) for v in V], [], [tuple(int(i) for i in f) for f in F])
    mats = mat if isinstance(mat, (list, tuple)) else [mat]
    for k in mats:
        me.materials.append(k)
    if midx is not None:
        me.polygons.foreach_set('material_index', np.asarray(midx, dtype=np.int32))
    if smooth:
        me.polygons.foreach_set('use_smooth', np.ones(len(F), dtype=bool))
    me.update()
    return inst(me, name, parent, loc, rot)


def inst(me, name='i', parent=None, loc=(0, 0, 0), rot=(0, 0, 0), sc=1.0):
    o = bpy.data.objects.new(name, me)
    o.location = loc
    o.rotation_euler = rot
    o.scale = (sc, sc, sc) if isinstance(sc, (int, float)) else sc
    SC.collection.objects.link(o)
    if parent:
        o.parent = parent
    return o


def empty(name, parent=None, loc=(0, 0, 0)):
    o = bpy.data.objects.new(name, None)
    o.location = loc
    SC.collection.objects.link(o)
    if parent:
        o.parent = parent
    return o


def weld(V, F):
    k = np.round(V, 4)
    _, first, inv = np.unique(k, axis=0, return_index=True, return_inverse=True)
    inv = inv.reshape(-1)
    F2 = []
    for f in F:
        g = [int(inv[i]) for i in f]
        g = [x for i, x in enumerate(g) if x != g[i - 1]]
        if len(set(g)) >= 3:
            F2.append(g)
    return V[first], F2


def rbox_mesh(w, d, h, r=.12, m=3, lump=.02, seed=0, freq=1.0):
    """Box with rounded edges, slightly uneven. Centre at the origin."""
    H = np.array([w / 2, d / 2, h / 2])
    r = min(r, *(H * .96))

    def ax(hh):
        e = [-hh, -hh + r * .3, -hh + r * .65, -hh + r]
        mid = list(np.linspace(-hh + r, hh - r, m + 2)[1:-1]) if hh - r > 1e-4 else []
        return np.array(e + mid + [-x for x in reversed(e)])
    A = [ax(H[0]), ax(H[1]), ax(H[2])]
    V, F = [], []
    for a in range(3):
        u, v = (a + 1) % 3, (a + 2) % 3
        for s in (-1, 1):
            U, W = np.meshgrid(A[u], A[v], indexing='ij')
            P = np.zeros(U.shape + (3,))
            P[..., a] = s * H[a]
            P[..., u] = U
            P[..., v] = W
            n0, n1 = U.shape
            base = sum(len(x) for x in V)
            V.append(P.reshape(-1, 3))
            for i in range(n0 - 1):
                for j in range(n1 - 1):
                    q = [base + i * n1 + j, base + (i + 1) * n1 + j, base + (i + 1) * n1 + j + 1, base + i * n1 + j + 1]
                    F.append(q if s > 0 else q[::-1])
    V = np.concatenate(V)
    V, F = weld(V, F)
    C = np.clip(V, -(H - r), H - r)
    N = V - C
    N /= np.maximum(np.linalg.norm(N, axis=1, keepdims=True), 1e-6)
    V = C + N * r
    V = V + N * lumps(V + seed * 3.1, lump, freq, seed)[:, None]
    return V, F


def rbox(name, w, d, h, mat, r=.12, parent=None, loc=(0, 0, 0), rot=(0, 0, 0), m=3, lump=.02, seed=0, freq=1.0):
    V, F = rbox_mesh(w, d, h, r, m, lump, seed, freq)
    return add(name, V, F, mat, parent, loc, rot)


def rrect(w, d, r, n=5):
    """Rounded rectangle outline, counter-clockwise."""
    r = min(r, w / 2 * .999, d / 2 * .999)
    out = []
    for cx, cy, a0 in ((w / 2 - r, d / 2 - r, 0), (-w / 2 + r, d / 2 - r, 90), (-w / 2 + r, -d / 2 + r, 180), (w / 2 - r, -d / 2 + r, 270)):
        for i in range(n + 1):
            a = math.radians(a0 + 90 * i / n)
            out.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    return np.array(out)


def slab_mesh(O, z0, z1, r=.05, rings=3, lump=.0, seed=0, freq=1.0):
    """Extrude an outline with softly rounded top and bottom edges."""
    O = np.asarray(O, float)
    n = len(O)
    e = np.roll(O, -1, 0) - np.roll(O, 1, 0)
    N = np.stack([e[:, 1], -e[:, 0]], 1)
    N /= np.maximum(np.linalg.norm(N, axis=1, keepdims=True), 1e-9)
    r = min(r, (z1 - z0) / 2 * .98)
    L = []
    for i in range(rings + 1):
        a = i / rings * PI / 2
        L.append((r * (1 - math.sin(a)), z0 + r * (1 - math.cos(a))))
    L += [(q, z0 + z1 - z) for q, z in reversed(L)]
    V = []
    for q, z in L:
        p = O - N * q
        V.append(np.column_stack([p, np.full(n, z)]))
    V = np.concatenate(V)
    F = []
    for k in range(len(L) - 1):
        for i in range(n):
            j = (i + 1) % n
            F.append([k * n + i, k * n + j, (k + 1) * n + j, (k + 1) * n + i])
    c = O.mean(0)
    V = np.vstack([V, [[c[0], c[1], z0], [c[0], c[1], z1]]])
    t = (len(L) - 1) * n
    for i in range(n):
        j = (i + 1) % n
        F.append([len(V) - 2, j, i])
        F.append([len(V) - 1, t + i, t + j])
    if lump:
        V[:, :2] += (lumps(V + 5 + seed, lump, freq, seed)[:, None] * np.vstack([np.tile(N, (len(L), 1)), np.zeros((2, 2))]))
        V[:, 2] += lumps(V + 9 + seed, lump * .6, freq, seed + 1)
    return V, F


def slab(name, O, z0, z1, mat, r=.05, parent=None, loc=(0, 0, 0), rot=(0, 0, 0), lump=0.0, seed=0, rings=3, freq=1.0):
    V, F = slab_mesh(O, z0, z1, r, rings, lump, seed, freq)
    return add(name, V, F, mat, parent, loc, rot)


def lathe_mesh(prof, segs=24, lump=0.0, seed=0, freq=1.0, sub=4):
    """Spin a (radius, height) profile; the profile is smoothed first."""
    P = np.array(prof, float)
    if sub > 1 and len(P) > 2:
        tt = np.linspace(0, len(P) - 1, (len(P) - 1) * sub + 1)
        i = np.clip(np.floor(tt).astype(int), 0, len(P) - 2)
        f = (tt - i)[:, None]
        p0, p1, p2, p3 = P[np.maximum(i - 1, 0)], P[i], P[i + 1], P[np.minimum(i + 2, len(P) - 1)]
        P = .5 * (2 * p1 + (p2 - p0) * f + (2 * p0 - 5 * p1 + 4 * p2 - p3) * f ** 2 + (3 * p1 - p0 - 3 * p2 + p3) * f ** 3)
    P[:, 0] = np.maximum(P[:, 0], 0)
    a = np.linspace(0, 2 * PI, segs, endpoint=False)
    V = np.stack([np.outer(P[:, 0], np.cos(a)), np.outer(P[:, 0], np.sin(a)), np.outer(P[:, 1], np.ones(segs))], -1).reshape(-1, 3)
    F = []
    for k in range(len(P) - 1):
        for i in range(segs):
            j = (i + 1) % segs
            F.append([k * segs + i, k * segs + j, (k + 1) * segs + j, (k + 1) * segs + i])
    F.append(list(range(segs))[::-1])
    F.append([(len(P) - 1) * segs + i for i in range(segs)])
    if lump:
        R = V.copy()
        R[:, 2] = 0
        R /= np.maximum(np.linalg.norm(R, axis=1, keepdims=True), 1e-6)
        V = V + R * lumps(V + seed, lump, freq, seed)[:, None]
    return V, F


def lathe(name, prof, mat, parent=None, loc=(0, 0, 0), rot=(0, 0, 0), segs=24, lump=0.0, seed=0, freq=1.0, sub=4, midx=None):
    V, F = lathe_mesh(prof, segs, lump, seed, freq, sub)
    return add(name, V, F, mat, parent, loc, rot, midx=midx)


def tube_mesh(P, r=.04, segs=8, closed=False, taper=None):
    P = [Vector(p) for p in P]
    n = len(P)
    V, F = [], []
    up = Vector((0, 0, 1))
    prev = None
    for i, p in enumerate(P):
        a = P[(i - 1) % n] if (closed or i > 0) else p
        b = P[(i + 1) % n] if (closed or i < n - 1) else p
        t = (b - a).normalized()
        if prev is None:
            x = t.cross(up) if abs(t.dot(up)) < .95 else t.cross(Vector((1, 0, 0)))
        else:
            x = prev - t * prev.dot(t)
        x.normalize()
        prev = x
        y = t.cross(x)
        rr = r * (taper(i / max(1, n - 1)) if taper else 1)
        for k in range(segs):
            an = 2 * PI * k / segs
            V.append(p + (x * math.cos(an) + y * math.sin(an)) * rr)
    for i in range(n if closed else n - 1):
        for k in range(segs):
            j = (k + 1) % segs
            i2 = (i + 1) % n
            F.append([i * segs + k, i2 * segs + k, i2 * segs + j, i * segs + j][::-1])
    if not closed:
        F.append(list(range(segs)))
        F.append([(n - 1) * segs + k for k in range(segs)][::-1])
    return np.array([tuple(v) for v in V]), F


def tube(name, P, mat, r=.04, parent=None, loc=(0, 0, 0), rot=(0, 0, 0), segs=8, closed=False, taper=None):
    V, F = tube_mesh(P, r, segs, closed, taper)
    return add(name, V, F, mat, parent, loc, rot)


_ICO = {}


def ico(sub):
    if sub not in _ICO:
        import bmesh
        bm = bmesh.new()
        bmesh.ops.create_icosphere(bm, subdivisions=sub, radius=1)
        bm.verts.ensure_lookup_table()
        _ICO[sub] = (np.array([v.co[:] for v in bm.verts]), [[v.index for v in f.verts] for f in bm.faces])
        bm.free()
    return _ICO[sub]


def blob_mesh(r=1.0, sub=3, lump=.08, seed=0, freq=1.0, sq=(1, 1, 1)):
    V, F = ico(sub)
    P = V * (1 + lumps(V * 1.3 + seed, lump, freq, seed))[:, None]
    return P * np.array(sq) * r, F


def blob(name, r, mat, parent=None, loc=(0, 0, 0), rot=(0, 0, 0), sub=3, lump=.08, seed=0, freq=1.0, sq=(1, 1, 1)):
    V, F = blob_mesh(r, sub, lump, seed, freq, sq)
    return add(name, V, F, mat, parent, loc, rot)


def join(parts):
    """[(V, F, material index)] -> one mesh, for things that repeat a lot."""
    V, F, M, n = [], [], [], 0
    for v, f, m in parts:
        V.append(np.asarray(v))
        F += [[i + n for i in g] for g in f]
        M += [m] * len(f)
        n += len(v)
    return np.concatenate(V), F, M


def mesh(name, parts, mats):
    V, F, M = join(parts)
    me = bpy.data.meshes.new(name)
    me.from_pydata([tuple(v) for v in V], [], F)
    for k in mats:
        me.materials.append(k)
    me.polygons.foreach_set('material_index', np.array(M, dtype=np.int32))
    me.polygons.foreach_set('use_smooth', np.ones(len(F), dtype=bool))
    me.update()
    return me


def move(VF, loc=(0, 0, 0), rot=(0, 0, 0), sc=(1, 1, 1)):
    V, F = VF
    M = np.array(Euler(rot).to_matrix())
    return (V * np.array(sc)) @ M.T + np.array(loc), F


def text(name, s, mat, size=1.0, depth=.08, bevel=.02, parent=None, loc=(0, 0, 0), rot=(0, 0, 0), font=None, align='CENTER', space=1.0):
    c = bpy.data.curves.new(name, 'FONT')
    c.body = s
    c.size = size
    c.extrude = depth
    c.bevel_depth = bevel
    c.bevel_resolution = 2
    c.align_x = align
    c.align_y = 'CENTER'
    c.space_character = space
    if font:
        c.font = bpy.data.fonts.load(font, check_existing=True)
    o = bpy.data.objects.new(name, c)
    SC.collection.objects.link(o)
    dg = bpy.context.evaluated_depsgraph_get()
    me = bpy.data.meshes.new_from_object(o.evaluated_get(dg))
    bpy.data.objects.remove(o)
    me.materials.clear()
    me.materials.append(mat)
    return inst(me, name, parent, loc, rot)
