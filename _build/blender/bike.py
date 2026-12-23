"""Kip on a clay cargo bike, seen from the side, for the three stops on each skill page.
python bike.py --what bike|c1|c2|c3 --frames 0:20 --size 760x560 --out dir      (20 frames = one full turn of the pedals and the back wheel)"""
import bpy, sys, os, math, argparse, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
bpy.ops.wm.read_factory_settings(use_empty=True)
from ferry import *
from mathutils import Vector

q = argparse.ArgumentParser()
q.add_argument('--what', default='bike')
q.add_argument('--frames', default='0')
q.add_argument('--size', default='760x560')
q.add_argument('--spp', type=int, default=20)
q.add_argument('--out', default='.')
q.add_argument('--font', default='C:/Windows/Fonts/arialbd.ttf')
a = q.parse_args()
N = 20
S = bpy.context.scene
p = pal()
tyre = clay('tyre', '#f3e8d2', rough=.62, bump=.5, prints=.1)
frame = clay('frame', '#6db6de', rough=.5, bump=.35, prints=.12)
kg = clay('kgrey', '#cfccc6', rough=.5, bump=.3)
sh = clay('kshell', '#ebe4d6', rough=.5, bump=.3, prints=.12, var=.05)
RR, FR = .54, .45                       # wheel radii: the small one turns 1.2 times as often, so both land on a spoke after 20 frames
RH, FH, CR = Vector((-1.24, 0, RR + .07)), Vector((2.12, 0, FR + .07)), Vector((-.3, 0, .6))


def wheel(c, r):
    W = empty('w', None, c)
    torus('ty', r, .075, [tyre], W, (0, 0, 0), (PI / 2, 0, 0), segs=40)
    torus('rim', r - .085, .026, [p['org']], W, (0, 0, 0), (PI / 2, 0, 0), segs=36)
    for k in range(5):
        t = 2 * PI * k / 5
        tube('sp', [(0, 0, 0), ((r - .08) * math.cos(t), 0, (r - .08) * math.sin(t))], p['brass'], .021, W)
    lathe('hub', [(0, -.1), (.085, -.1), (.085, .1), (0, .1)], p['org'], W, (0, 0, 0), (PI / 2, 0, 0), segs=16)
    return W


def bend(A, B, l1, l2, d):
    """Where the knee or elbow goes: two bones between A and B, bending towards d."""
    v = B - A
    L = min(v.length, (l1 + l2) * .995)
    u = v.normalized()
    x = (L * L + l1 * l1 - l2 * l2) / (2 * L)
    n = (d - u * d.dot(u)).normalized()
    return A + u * x + n * math.sqrt(max(0, l1 * l1 - x * x))


def limb(name, r):
    """A straight clay bone from z 0 to 1, stretched between two points later."""
    return lathe(name, [(0, -.02), (r, .04), (r * .92, .5), (r, .96), (0, 1.02)], kg, None, segs=14)


def span(o, A, B):
    o.location = A
    o.rotation_euler = (B - A).to_track_quat('Z', 'Y').to_euler()
    o.scale = (1, 1, (B - A).length)


if a.what == 'bike':
    W1, W2 = wheel(RH, RR), wheel(FH, FR)
    seat = Vector((-.74, 0, 1.13))
    neck = Vector((1.84, 0, 1.02))
    for A, B, r in ((RH + Vector((0, .1, 0)), CR + Vector((0, .1, 0)), .04), (RH - Vector((0, .1, 0)), CR - Vector((0, .1, 0)), .04), (RH, seat, .045), (CR, seat - Vector((0, 0, .05)), .055),
                    (CR, Vector((.35, 0, .47)), .07), (Vector((.3, 0, .47)), Vector((1.62, 0, .47)), .07), (Vector((1.58, 0, .47)), neck, .06), (CR + Vector((.02, 0, .02)), Vector((.12, 0, .98)), .05), (Vector((.12, 0, .9)), Vector((.02, 0, 1.52)), .045)):
        tube('fr', [tuple(A + (B - A) * t / 4) for t in range(5)], frame, r)
    for y in (-.11, .11):
        tube('fork', [(1.84, y * .4, 1.0), (1.94, y, .82), (2.12, y, FR + .07)], frame, .038)
    G = [(RH.x + (RR + .15) * math.cos(t), 0, RH.z + (RR + .15) * math.sin(t)) for t in [math.radians(28 + k * 13) for k in range(12)]]
    tube('guard', G, p['org'], .05)
    rbox('saddle', .46, .3, .12, p['navy'], .06, None, tuple(seat + Vector((0, 0, .03))), lump=.01)
    tube('bar', [(-.1, -.36, 1.5), (.03, -.27, 1.54), (.05, 0, 1.54), (.03, .27, 1.54), (-.1, .36, 1.5)], p['navy'], .035)
    # the box: the front wall hides whatever is dropped in behind it
    rbox('front', 1.42, .1, .68, p['org'], .06, None, (.99, -.47, .87), lump=.012, seed=2)
    rbox('back', 1.42, .1, .5, p['dorg'], .05, None, (.99, .47, .78), lump=.01, seed=3)
    for x in (.33, 1.65):
        rbox('end', .1, .94, .6, p['org'], .05, None, (x, 0, .83), lump=.01, seed=4)
    rbox('floor', 1.4, .94, .1, p['dorg'], .04, None, (.99, 0, .57), lump=.01)
    rbox('rim', 1.5, .14, .1, p['cream'], .045, None, (.99, -.47, 1.2), lump=.008)
    text('jo', 'joel', p['cream'], .5, .05, .02, None, (.99, -.535, .85), (PI / 2, 0, 0), a.font)
    lathe('lamp', [(0, 0), (.12, 0), (.14, .08), (.11, .16), (0, .17)], p['bulb'], None, (1.74, -.2, 1.0), (0, PI / 2, 0), segs=18)
    # Kip
    K = kip(None, (-.72, 0, .75), .88)
    K.rotation_euler = (0, 0, -PI / 2)
    O = bpy.data.objects
    for s in (1, -1):
        for nm in (f'kip_leg{s}', f'kip_arm{s}'):
            for c in O[nm].children_recursive:
                c.hide_render = True
    B, H = O['kip_body'], O['kip_head']
    cog = lathe('cog', [(0, -.03), (.13, -.03), (.13, .03), (0, .03)], p['brass'], None, tuple(CR + Vector((0, -.15, 0))), (PI / 2, 0, 0), segs=20)
    L = {}
    for s in (1, -1):
        L[s] = dict(th=limb('th', .095), sn=limb('sn', .085), kn=blob('kn', .115, p['org'], sub=3, lump=.01), ua=limb('ua', .075), fa=limb('fa', .07), el=blob('el', .085, p['org'], sub=3, lump=.01),
                    hd=blob('hd', .125, p['org'], sub=3, lump=.02), cr=tube('cr', [(0, 0, 0), (0, 0, .5), (0, 0, 1)], p['navy'], .04), pd=rbox('pd', .26, .16, .06, p['navy'], .025, lump=0), bt=rbox('bt', .42, .25, .19, sh, .085, lump=.008),
                    so=rbox('so', .45, .27, .07, p['org'], .03, lump=0))
else:
    if a.what == 'c1':                  # the brief: rolled plans and a note
        for k, (x, y, r, t) in enumerate(((.5, .12, -.2, 1.06), (.68, -.1, .1, 1.2), (.58, .2, .02, .96))):
            e = empty('r', None, (x, y, .72))
            e.rotation_euler = (0, r, 0)
            lathe('roll', [(0, 0), (.1, 0), (.105, t * .5), (.1, t), (.055, t), (.05, t - .12), (0, t - .12)], sh, e, segs=22, lump=.006, seed=k)
            torus('band', .108, .022, [[p['org']], [p['blue']], [p['yellow']]][k], e, (0, 0, t * .74), segs=22)
    if a.what == 'c2':                  # the making: blocks and a big pencil
        rbox('b1', .36, .36, .36, frame, .07, None, (.95, -.12, 1.32), (0, .08, .1), lump=.012, seed=1)
        rbox('b0', .4, .4, .5, p['green'], .07, None, (.93, 0, .95), lump=.012, seed=5)
        e = empty('pen', None, (1.2, .16, .74))
        e.rotation_euler = (0, .2, 0)
        lathe('pn', [(0, 0), (.075, 0), (.075, .82), (0, .82)], p['yellow'], e, segs=6, sub=1)
        lathe('pt', [(.075, .82), (.028, 1.0), (0, 1.0)], p['wood'], e, segs=12, sub=1)
        lathe('pl', [(.028, 1.0), (.0, 1.08)], p['dark'], e, segs=10, sub=1)
    if a.what == 'c3':                  # the finished thing: a parcel with a bow
        rbox('pa', .5, .5, .74, p['cream'], .06, None, (1.37, -.04, 1.16), lump=.012, seed=8)
        rbox('ri', .13, .53, .76, p['red'], .03, None, (1.37, -.04, 1.162), lump=.004)
        rbox('ri', .53, .53, .11, p['red'], .03, None, (1.37, -.04, 1.33), lump=.004)
        for s in (1, -1):
            torus('bow', .1, .042, [p['red']], None, (1.37 + s * .115, -.06, 1.62), (PI / 2, s * .5, 0), segs=20)
        blob('kn', .07, p['red'], None, (1.37, -.08, 1.58), sub=3, lump=.01)


def pose(f):
    t = 2 * PI * f / N
    W1.rotation_euler = (0, t, 0)
    W2.rotation_euler = (0, t * 1.2, 0)
    cog.rotation_euler = (PI / 2, t, 0)
    B.rotation_euler = (-.13, .035 * math.sin(t), 0)
    B.scale = (1, 1, 1 + .01 * math.cos(2 * t))
    H.rotation_euler = (.06 + .02 * math.cos(2 * t), .03 * math.sin(t), -.72)
    for s in (1, -1):                   # 1 = the side nearest the camera
        y, u = -s * .2, t + (0 if s > 0 else PI)
        c = CR + Vector((0, y * .9, 0))
        pd = c + Vector((math.sin(u) * .17, 0, math.cos(u) * .17))
        l = L[s]
        span(l['cr'], c, pd)
        l['pd'].location = pd + Vector((.02, y * .55, 0))
        ft = pd + Vector((.03, y * .55, .07))
        l['so'].location, l['bt'].location = ft, ft + Vector((-.01, 0, .11))
        an, hip = ft + Vector((-.08, 0, .19)), Vector((-.7, y * .85, 1.24))
        kn = bend(hip, an, .47, .44, Vector((1, 0, .5)))
        span(l['th'], hip, kn)
        span(l['sn'], kn, an)
        l['kn'].location = kn
        shd, hd = Vector((-.6, -s * .31, 1.66)), Vector((-.07, -s * .36, 1.53))
        el = bend(shd, hd, .33, .33, Vector((-.2, -s * .6, -1)))
        span(l['ua'], shd, el)
        span(l['fa'], el, hd)
        l['el'].location, l['hd'].location = el, hd


def lamp(loc, look, e, col, size):
    l = bpy.data.lights.new('l', 'AREA')
    l.energy, l.color, l.size = e, hexc(col)[:3], size
    o = bpy.data.objects.new('l', l)
    o.location, o.rotation_euler = loc, (Vector(loc) - Vector(look)).to_track_quat('Z', 'Y').to_euler()
    S.collection.objects.link(o)


lamp((-3.4, -5.4, 6.4), (.4, 0, 1.1), 640, '#ffe4c2', 2.4)
lamp((5.4, -4.6, 3.4), (.6, 0, 1.0), 190, '#b5dcff', 3.0)
lamp((.6, 4.2, 4.2), (.4, 0, 1.4), 260, '#ffd3a0', 2.2)
w = bpy.data.worlds.new('w')
S.world = w
w.use_nodes = True
w.node_tree.nodes['Background'].inputs[0].default_value = hexc('#a9c8e0')
w.node_tree.nodes['Background'].inputs[1].default_value = .55
cam = bpy.data.cameras.new('c')
co = bpy.data.objects.new('c', cam)
S.collection.objects.link(co)
S.camera = co
cam.type, cam.ortho_scale = 'ORTHO', 4.8
at = Vector((.36, 0, 1.42))
co.location = at + Vector((0, -12 * math.cos(.09), 12 * math.sin(.09)))
co.rotation_euler = (co.location - at).to_track_quat('Z', 'Y').to_euler()
r, c = S.render, S.cycles
r.engine, r.film_transparent, c.device, c.samples = 'CYCLES', True, 'CPU', a.spp
c.use_adaptive_sampling, c.adaptive_threshold, c.use_denoising, c.denoiser, c.max_bounces = True, .06, True, 'OPENIMAGEDENOISE', 3
c.use_fast_gi, c.fast_gi_method, c.ao_bounces, c.ao_bounces_render = True, 'REPLACE', 1, 1
w.light_settings.distance = 3
r.use_persistent_data = True
S.view_settings.view_transform = 'Khronos PBR Neutral'
r.image_settings.file_format, r.image_settings.color_mode = 'PNG', 'RGBA'
r.resolution_x, r.resolution_y = (int(z) for z in a.size.split('x'))
os.makedirs(a.out, exist_ok=True)
b = [int(z) for z in a.frames.split(':')]
for f in (range(*b) if len(b) > 1 else b):
    t0 = time.time()
    if a.what == 'bike':
        pose(f)
    r.filepath = os.path.abspath(os.path.join(a.out, f'{a.what}_{f:02d}.png'))
    bpy.ops.render.render(write_still=True)
    print(f'FRAME {a.what} {f} {time.time() - t0:.1f}s', flush=True)
