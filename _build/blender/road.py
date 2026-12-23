"""The clay road for the three stops: one tile that repeats sideways, with a sign at each stop.
python road.py --what road|signs --px 118 --out dir      (px = pixels per unit; the same flat side view as bike.py)"""
import bpy, sys, os, math, argparse
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
bpy.ops.wm.read_factory_settings(use_empty=True)
from ferry import *
from mathutils import Vector

q = argparse.ArgumentParser()
q.add_argument('--what', default='road')
q.add_argument('--px', type=int, default=118)
q.add_argument('--spp', type=int, default=24)
q.add_argument('--out', default='.')
q.add_argument('--font', default='C:/Windows/Fonts/arialbd.ttf')
a = q.parse_args()
S = bpy.context.scene
p = pal()
GAP, P, OVER = 6.6, 19.8, 1.2          # between stops, length of the tile, extra width that is blended over the start
X0, X1 = -P / 2, P / 2 + OVER
Z0, Z1 = -1.95, 3.4                     # what the picture shows, bottom to top


def h(x):
    """Flat at every stop, a dip in between. js/46-loop.js uses the same line."""
    return -.62 * abs(math.sin(PI * x / GAP)) ** 5


grass = clay('grass', '#6f9f45', rough=.7, bump=.8, scale=.8, var=.12, prints=.12)
path = clay('path', '#eccf9f', rough=.7, bump=.6, scale=.9, var=.08)
leaf = clay('leaf', '#4f8a3c', rough=.7, bump=.8, scale=.9, rnd=.16)


def ribbon(name, mat, prof, amp=0, n=260):
    """A cross-section (y, height above the ground line, how much it follows the ground) pulled along the road."""
    xs = np.linspace(X0 - 2, X1 + 2, n)
    m = len(prof)
    V = np.array([(x, y, h(x) * k + z) for x in xs for y, z, k in prof])
    F = [[i * m + j, (i + 1) * m + j, (i + 1) * m + (j + 1) % m, i * m + (j + 1) % m] for i in range(n - 1) for j in range(m)]
    if amp:
        low = np.tile([z < -.35 for y, z, k in prof], n)          # only the front and the underside are uneven
        V[:, 2] += lumps(V, amp, .8, 3) * low
        V[:, 1] += lumps(V, amp, .8, 5) * low
    return add(name, V, F, mat)


def rnd(y0, y1, z0, z1, r, k0, k=6):
    """A slab profile with round corners: the top follows the ground, the underside only a little."""
    O = []
    for cy, cz, a0, f in ((y1 - r, z1 - r, 0, 1), (y0 + r, z1 - r, 90, 1), (y0 + r, z0 + r, 180, k0), (y1 - r, z0 + r, 270, k0)):
        for i in range(k + 1):
            t = math.radians(a0 + 90 * i / k)
            O.append((cy + r * math.cos(t), cz + r * math.sin(t), f))
    return O


if a.what == 'road':
    ribbon('ground', grass, rnd(-1.5, 3.2, -1.25, 0, .3, .55), .1)
    ribbon('path', path, rnd(-.82, .82, -.12, .045, .07, 1))


def sign(x, t):
    e = empty('sign', None, (x, 1.2, h(x) - .05))
    lathe('post', [(0, 0), (.1, 0), (.085, 2.0), (0, 2.0)], p['wood'], e, segs=16, lump=.01)
    lathe('disc', [(0, -.1), (.56, -.1), (.62, -.04), (.62, .04), (.56, .1), (0, .1)], p['org'], e, (0, -.06, 2.5), (PI / 2, 0, 0), segs=40, lump=.012, seed=int(t))
    torus('ring', .55, .045, [p['cream']], e, (0, -.17, 2.5), (PI / 2, 0, 0), segs=36)
    text('n', t, p['white'], .74, .06, .02, e, (0, -.17, 2.5), (PI / 2, 0, 0), a.font)


def tree(x, y, s, k):
    e = empty('tree', None, (x, y, h(x) - .06))
    e.scale = (s,) * 3
    lathe('trunk', [(0, 0), (.13, 0), (.09, .8), (0, .8)], p['wood'], e, segs=12, lump=.01)
    if k:
        for z, r in ((.62, .62), (1.12, .47), (1.56, .3)):
            lathe('cone', [(0, z - .06), (r, z), (r * .55, z + .34), (0, z + .72)], leaf, e, segs=26, lump=.03, seed=int(z * 9))
    else:
        blob('crown', .66, leaf, e, (0, 0, 1.36), sub=4, lump=.07, sq=(1, .9, 1.06))


def bush(x, y, r):
    blob('bush', r, leaf, None, (x, y, h(x) + r * .3), sub=4, lump=.05, sq=(1.35, 1, .8))


for w in (-1, 0, 1):                    # neighbours too, so nothing is cut at the edges of the tile
    for i in range(3 if a.what == 'signs' else 0):
        sign((i - 1) * GAP + w * P + 2.45, str(i + 1))
    for x, y, s, k in () if a.what == 'signs' else ((-3.7, 2.3, .92, 0), (-2.75, 2.7, .7, 1), (3.85, 2.6, .86, 1), (4.6, 2.2, .62, 0), (-9.6, 2.5, .8, 1), (9.35, 2.3, .66, 0)):
        tree(x + w * P, y, s, k)
    for x, y, r in () if a.what == 'signs' else ((-4.35, 1.7, .26), (3.2, 1.8, .24), (-8.9, 1.7, .22), (.35, 2.4, .27)):
        bush(x + w * P, y, r)

L = bpy.data.lights.new('sun', 'SUN')
L.energy, L.angle, L.color = 3.0, .3, hexc('#ffe9cf')[:3]
o = bpy.data.objects.new('sun', L)
o.rotation_euler = Vector((-.45, -.62, .78)).to_track_quat('Z', 'Y').to_euler()
S.collection.objects.link(o)
w = bpy.data.worlds.new('w')
S.world = w
w.use_nodes = True
w.node_tree.nodes['Background'].inputs[0].default_value = hexc('#a9c8e0')
w.node_tree.nodes['Background'].inputs[1].default_value = .7
cam = bpy.data.cameras.new('c')
co = bpy.data.objects.new('c', cam)
S.collection.objects.link(co)
S.camera = co
cam.type, cam.ortho_scale = 'ORTHO', X1 - X0
at = Vector(((X0 + X1) / 2, 0, (Z0 + Z1) / 2 / math.cos(.09)))
co.location = at + Vector((0, -30 * math.cos(.09), 30 * math.sin(.09)))
co.rotation_euler = (co.location - at).to_track_quat('Z', 'Y').to_euler()
r, c = S.render, S.cycles
r.engine, r.film_transparent, c.device, c.samples = 'CYCLES', True, 'CPU', a.spp
c.use_adaptive_sampling, c.adaptive_threshold, c.use_denoising, c.denoiser, c.max_bounces = True, .06, True, 'OPENIMAGEDENOISE', 3
c.use_fast_gi, c.fast_gi_method, c.ao_bounces, c.ao_bounces_render = True, 'REPLACE', 1, 1
w.light_settings.distance = 3
S.view_settings.view_transform = 'Khronos PBR Neutral'
r.image_settings.file_format, r.image_settings.color_mode = 'PNG', 'RGBA'
r.resolution_x, r.resolution_y = round((X1 - X0) * a.px), round((Z1 - Z0) * a.px)
os.makedirs(a.out, exist_ok=True)
r.filepath = os.path.abspath(os.path.join(a.out, a.what + '.png'))
bpy.ops.render.render(write_still=True)
print('ROAD', r.resolution_x, r.resolution_y, flush=True)
