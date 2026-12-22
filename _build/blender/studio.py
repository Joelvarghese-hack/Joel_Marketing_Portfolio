"""Influencer marketing: Kip's little creator studio in clay. The camera glides from the whole room to the phone that is filming.
python studio.py --view d|p|card --frames 0:47:1 --size 1280x720 --out dir"""
import bpy, sys, os, math, random, json, argparse
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
bpy.ops.wm.read_factory_settings(use_empty=True)
import clay as CL
from ferry import *
from world import city_hall
from bpy_extras.object_utils import world_to_camera_view

ap = argparse.ArgumentParser()
ap.add_argument('--view', default='d')
ap.add_argument('--frames', default='0:47:1')
ap.add_argument('--size', default='1280x720')
ap.add_argument('--spp', type=int, default=10)
ap.add_argument('--out', default='.')
a = ap.parse_args(sys.argv[1:])
N = 48
p = pal()
S = bpy.context.scene


def ease(t):
    return t * t * (3 - 2 * t)


def lerp3(A, B, t):
    return [x + (y - x) * t for x, y in zip(A, B)]


# ---- the room
wall = clay('wall', '#2473a8', rough=.75, bump=.9, scale=.55, var=.08)
trim = clay('trim', '#f3e6cc', bump=.5)
floor = clay('floor', '#c9935c', rough=.6, bump=.5, scale=.7, var=.16, rnd=.12)
for i in range(26):
    rbox('plank', .84, 13, .22, floor, .05, None, (-11.2 + i * .87, -3.2, -.11), lump=.015, seed=i)
WX, WZ, WW, WH = 1.35, 3.05, 2.5, 2.5       # the window
for n, (x, z, w, h) in enumerate(((-6.9, 6.3, 14, 13), (8.6, 6.3, 12, 13), (WX, .9, WW + .02, 1.84), (WX, 8.55, WW + .02, 8.5))):
    rbox('wall', w, .3, h, wall, .03, None, (x, 2.0, z), lump=.02, seed=n)
for x, z, w, h in ((WX - WW / 2, WZ, .2, WH + .2), (WX + WW / 2, WZ, .2, WH + .2), (WX, WZ + WH / 2, WW + .3, .2), (WX, WZ, .09, WH), (WX, WZ + .1, WW, .09)):
    rbox('frame', w, .3, h, trim, .05, None, (x, 1.86, z), lump=.012)
rbox('sill', WW + .7, .6, .16, trim, .06, None, (WX, 1.72, WZ - WH / 2 - .06), lump=.015)
C = city_hall(p, (WX + .1, 6.4, 1.35))
C.scale = (.115,) * 3
# a sunset outside
sm = bpy.data.materials.new('sunset')
sm.use_nodes = True
nt = sm.node_tree
nt.nodes.clear()
sep = nt.nodes.new('ShaderNodeSeparateXYZ')
nt.links.new(nt.nodes.new('ShaderNodeTexCoord').outputs['Generated'], sep.inputs[0])
rp = nt.nodes.new('ShaderNodeValToRGB')
for q, (pos, c) in zip([rp.color_ramp.elements[0], rp.color_ramp.elements[1], rp.color_ramp.elements.new(.45), rp.color_ramp.elements.new(.7)], ((0, '#ffd9a8'), (1, '#4f93c9'), (.4, '#f9b38f'), (.68, '#a9a6cf'))):
    q.position, q.color = pos, hexc(c)
nt.links.new(sep.outputs[2], rp.inputs[0])
em = nt.nodes.new('ShaderNodeEmission')
em.inputs[1].default_value = .95
nt.links.new(rp.outputs[0], em.inputs[0])
nt.links.new(em.outputs[0], nt.nodes.new('ShaderNodeOutputMaterial').inputs[0])
rbox('dusk', 9, .1, 5.4, sm, .02, None, (WX, 9.4, 3.3), lump=0)
w = bpy.data.worlds.new('w')
S.world = w
w.use_nodes = True
w.node_tree.nodes['Background'].inputs[0].default_value = hexc('#3c79b4')
w.node_tree.nodes['Background'].inputs[1].default_value = .75
bulb = clay('bulb', '#ffd9a0', emit='#ffb65c', es=9)
wire = clay('wire', '#23313d')
for a0, b0, s in ((-5.6, -1.6, 5.35), (-1.6, 3.1, 5.35), (3.1, 6.6, 5.35)):
    P = [(a0 + (b0 - a0) * t / 12, 1.7, s - .55 * (1 - (2 * t / 12 - 1) ** 2)) for t in range(13)]
    tube('wire', P, wire, .018)
    for q in P[1::2]:
        blob('bulb', .075, bulb, None, (q[0], q[1] - .02, q[2] - .1), sub=2, lump=0, sq=(1, 1, 1.25))

# ---- the stage, Kip, a product on a stand
lathe('stage', [(0, 0), (1.75, 0), (1.78, .1), (1.75, .2), (0, .2)], p['org'], None, (0, 0, 0), segs=44, lump=.012)
lathe('stage2', [(0, .18), (1.55, .18), (1.58, .27), (1.54, .36), (0, .36)], trim, None, (0, 0, 0), segs=44, lump=.012)
K = kip(None, (-.12, .05, .36), 1.14)
K.rotation_euler = (0, 0, PI + .1)
O = bpy.data.objects
lathe('stand', [(0, 0), (.36, 0), (.36, .08), (.2, .14), (.17, .8), (.34, .88), (.34, .97), (0, .97)], trim, None, (1.02, -.3, .36), segs=26, lump=.01)
bl = clay('bottle', '#3d9bd6', rough=.32, coat=.4, bump=.3)
lathe('bottle', [(0, 0), (.17, 0), (.19, .05), (.19, .38), (.13, .5), (.075, .56), (.075, .66), (0, .66)], bl, None, (1.02, -.3, 1.33), segs=26)
lathe('cap', [(0, 0), (.09, 0), (.09, .1), (0, .11)], p['org'], None, (1.02, -.3, 1.98), segs=20)
torus('label', .186, .06, [trim], None, (1.02, -.3, 1.52), segs=26)

# ---- ring light
RX_, RY_, RZ_ = -1.95, -.55, 2.62
glow = clay('glow', '#fff3dc', emit='#ffe2b4', es=5.5)
R = empty('ring', None, (RX_, RY_, RZ_))
R.rotation_euler = (0, 0, -.42)
torus('rg', .62, .085, [glow], R, (0, 0, 0), (PI / 2, 0, 0), segs=40, bands=10)
torus('rgb', .62, .1, [wire], R, (0, .06, 0), (PI / 2, 0, 0), segs=40, bands=10)
tube('pole', [(RX_, RY_ + .06, .1), (RX_, RY_ + .06, RZ_ - .7)], wire, .045)
for k in range(3):
    an = k * 2 * PI / 3 + .5
    tube('leg', [(RX_, RY_ + .06, .62), (RX_ + .5 * math.cos(an), RY_ + .06 + .5 * math.sin(an), .04)], wire, .035)

# ---- the phone that films
PX_, PY_, PZ_ = (1.62, -1.5, 1.55) if a.view in ('card', 't1', 't2', 't3') else (1.02, -3.7, 1.72)
PH = empty('phone', None, (PX_, PY_, PZ_))
PH.rotation_euler = (0, 0, -.05)
body = clay('body', '#0f2f4a', rough=.35, coat=.3, bump=.25)
scr = clay('screen', '#f7efdf', rough=.6, bump=.04, var=0.0, emit='#f7efdf', es=.42)
slab('ph', rrect(1.62, .98, .17), -.07, .07, body, .045, PH, (0, 0, 0), (PI / 2, 0, 0), rings=5)
SW, SH = 1.44, .8
slab('sc', rrect(SW, SH, .1), 0, .03, scr, .01, PH, (0, -.06, 0), (PI / 2, 0, 0))
rbox('clamp', .3, .16, .24, wire, .04, PH, (0, .02, -.56))
tube('tp', [(PX_, PY_, PZ_ - .6), (PX_, PY_, .75)], wire, .05)
for k in range(3):
    an = k * 2 * PI / 3 + PI / 2
    tube('tl', [(PX_, PY_, .95), (PX_ + .72 * math.cos(an), PY_ + .62 * math.sin(an), .04)], wire, .042)

# ---- a brief on a clipboard, and a plant for scale
CB = empty('clip', None, (-1.62, -1.75, .62))
CB.rotation_euler = (.32, 0, -.3)
rbox('cb', .82, .07, 1.06, p['org'], .06, CB, (0, .05, 0))
rbox('pp', .7, .03, .92, trim, .03, CB, (0, 0, -.03))
for k in range(4):
    rbox('ln', (.5, .42, .5, .3)[k], .02, .055, bl if k else p['org'], .02, CB, ((-.0, -.04, 0, -.1)[k], -.03, .24 - k * .17))
rbox('cc', .3, .12, .1, wire, .03, CB, (0, .0, .52))

# ---- hearts, stars and chat bubbles that float up
red = clay('red', '#e8542a', rough=.42, coat=.25, bump=.35)
yel = clay('yel', '#ffc34d', rough=.45, coat=.2, bump=.35)
sky_ = clay('skyc', '#8fd0f2', rough=.45, coat=.2, bump=.35)
heart = [(math.sin(t) ** 3 * .5, (13 * math.cos(t) - 5 * math.cos(2 * t) - 2 * math.cos(3 * t) - math.cos(4 * t)) / 32) for t in [2 * PI * (k + .5) / 40 for k in range(40)]][::-1]
star = [((.52 if k % 2 == 0 else .25) * math.cos(PI / 2 + k * PI / 5), (.52 if k % 2 == 0 else .25) * math.sin(PI / 2 + k * PI / 5)) for k in range(10)]
bub = rrect(.95, .62, .24)


def puff(O, d, mat, parent, seed=0):
    """A soft clay shape from an outline: the rings shrink towards the middle, so notches and points never tear."""
    V, F, n, K_ = [], [], len(O), 9
    for k in range(K_):
        q = -PI / 2 * .93 + PI * .93 * k / (K_ - 1)
        c = max(0.0, math.cos(q)) ** .42
        V += [(x * c, -d * math.sin(q), y * c) for x, y in O]
    for k in range(K_ - 1):
        F += [(k * n + i, k * n + (i + 1) % n, (k + 1) * n + (i + 1) % n, (k + 1) * n + i) for i in range(n)]
    for k, r in ((0, -d), (K_ - 1, d)):
        V.append((0, -r, 0))
        c = len(V) - 1
        F += [((k * n + (i + 1) % n, k * n + i, c) if k == 0 else (k * n + i, k * n + (i + 1) % n, c)) for i in range(n)]
    return add('puff', V, F, mat, parent)


random.seed(4)
FL = []
for k in range(17):
    kind = ('h', 'h', 's', 'b', 'h', 's')[k % 6]
    e = empty('fl', None, (0, 0, 0))
    m = {'h': (red, sky_, red)[k % 3], 's': yel, 'b': trim}[kind]
    puff({'h': heart, 's': star, 'b': bub}[kind], .13, m, e, k)
    if kind == 'b':
        for d in (-1, 0, 1):
            blob('dt', .055, p['org'], e, (d * .2, -.13, 0), sub=2, lump=0)
    side = -1 if k % 2 else 1
    FL.append((e, side * random.uniform(.75, 2.9) + (.2 if side > 0 else -.3), random.uniform(-1.5, .9), random.random(), random.uniform(.34, .62), random.uniform(-.5, .5)))

# ---- light
def lamp(kind, loc, look, e, col, size=1.0):
    L = bpy.data.lights.new('l', kind)
    L.energy = e
    L.color = hexc(col)[:3]
    if kind == 'AREA':
        L.size = size
    o = bpy.data.objects.new('l', L)
    o.location = loc
    o.rotation_euler = (Vector(loc) - Vector(look)).to_track_quat('Z', 'Y').to_euler()
    S.collection.objects.link(o)


from mathutils import Vector
lamp('AREA', (-4.2, -6.2, 6.2), (0, 0, 1.4), 620, '#ffdfb8', 2.6)
lamp('AREA', (5.2, -5.4, 4.2), (.4, 0, 1.5), 210, '#a9d4ff', 3.0)
lamp('AREA', (RX_ + .1, RY_ - .25, RZ_), (0, 0, 1.9), 55, '#ffe6c0', 1.0)
lamp('AREA', (WX - 1.2, 3.0, 4.6), (WX, 6.4, 2.4), 160, '#ffd7a6', 1.6)
lamp('AREA', (.5, 1.2, 5.2), (0, 0, 1.6), 120, '#ffc98a', 1.4)

cam = bpy.data.cameras.new('c')
co = bpy.data.objects.new('c', cam)
S.collection.objects.link(co)
S.camera = co
cam.sensor_width = 36
V = {'d': dict(l0=33, l1=33, A=(-1.75, -10.2, 2.75), a=(-1.6, 0, 2.2), B=(.12, -7.2, 2.35), b=(.12, -3.7, 2.2)),
     'p': dict(l0=30, l1=30, A=(.05, -13.2, 3.1), a=(.05, 0, 3.05), B=(1.0, -7.9, 2.35), b=(1.0, -3.7, 2.3)),
     't1': dict(l0=62, l1=62, A=(-.9, -8.2, 2.5), a=(-.62, 0, 2.2), B=(-.9, -8.2, 2.5), b=(-.62, 0, 2.2)),
     't2': dict(l0=70, l1=70, A=(1.9, -7.6, 2.9), a=(.45, 0, 2.55), B=(1.9, -7.6, 2.9), b=(.45, 0, 2.55)),
     't3': dict(l0=62, l1=62, A=(-2.5, -6.6, 1.75), a=(-1.45, -1.5, .92), B=(-2.5, -6.6, 1.75), b=(-1.45, -1.5, .92)),
     'card': dict(l0=40, l1=40, A=(.1, -7.7, 2.35), a=(-.05, 0, 1.92), B=(.1, -7.7, 2.35), b=(-.05, 0, 1.92))}[a.view]


def state(f):
    t = f / (N - 1)
    e = ease(ease(t)) * .5 + ease(t) * .5
    A, B = lerp3(V['A'], V['B'], e), lerp3(V['a'], V['b'], e)
    A[0] += math.sin(e * PI) * (-.55 if a.view == 'd' else -.3)
    co.location = A
    co.rotation_euler = (Vector(A) - Vector(B)).to_track_quat('Z', 'Y').to_euler()
    cam.lens = V['l0'] + (V['l1'] - V['l0']) * e
    for (o, x, y, ph, s, r) in FL:
        u = (ph + t * .62) % 1
        k = min(1, u * 6, (1 - u) * 7)
        o.location = (x + math.sin(u * 7 + ph * 9) * .16, y, .5 + u * 4.6)
        o.rotation_euler = (0, r * .5 + math.sin(u * 5 + ph * 6) * .2, r + math.sin(u * 6) * .35)
        o.scale = (max(.001, s * ease(max(0, k))),) * 3
    O['kip_arm-1'].rotation_euler = (0, 2.5 + math.sin(t * PI * 6) * .26, 0)
    O['kip_arm1'].rotation_euler = (.35, -.42, 0)
    O['kip_head'].rotation_euler = (.02, math.sin(t * PI * 3) * .07, .16 - t * .1)


s = S
s.render.engine = 'CYCLES'
s.cycles.device = 'CPU'
s.cycles.samples = a.spp
s.cycles.use_adaptive_sampling = True
s.cycles.adaptive_threshold = .08
s.cycles.use_denoising = True
s.cycles.denoiser = 'OPENIMAGEDENOISE'
s.cycles.max_bounces = 3
s.cycles.use_fast_gi = True
s.cycles.fast_gi_method = 'REPLACE'
s.cycles.ao_bounces_render = 1
w.light_settings.distance = 3
s.render.use_persistent_data = True
s.view_settings.view_transform = 'Khronos PBR Neutral'
s.render.image_settings.file_format = 'PNG'
s.render.resolution_x, s.render.resolution_y = map(int, a.size.split('x'))
for m in bpy.data.materials:
    m.cycles.emission_sampling = 'NONE'
os.makedirs(a.out, exist_ok=True)
import time
F = []
for part in a.frames.split(','):
    q = [int(x) for x in part.split(':')]
    F += [q[0]] if len(q) == 1 else list(range(q[0], q[1] + 1, q[2] if len(q) > 2 else 1))
for f in F:
    out = os.path.abspath(os.path.join(a.out, f'{a.view}_{f:04d}.png'))
    if os.path.exists(out):
        continue
    state(f)
    t0 = time.time()
    s.render.filepath = out
    bpy.ops.render.render(write_still=True)
    print(f'FRAME {f} {time.time() - t0:.1f}s', flush=True)
state(N - 1)
bpy.context.view_layer.update()
M = PH.matrix_world
P = [world_to_camera_view(S, co, M @ Vector((x * SW / 2, -.09, z * SH / 2))) for x in (-1, 1) for z in (-1, 1)]
x0, x1, y0, y1 = min(q.x for q in P), max(q.x for q in P), min(1 - q.y for q in P), max(1 - q.y for q in P)
json.dump(dict(left=round(x0 * 100, 2), top=round(y0 * 100, 2), width=round((x1 - x0) * 100, 2), height=round((y1 - y0) * 100, 2)), open(os.path.join(a.out, f'screen-{a.view}.json'), 'w'))
print('DONE', x0, y0, x1, y1)
