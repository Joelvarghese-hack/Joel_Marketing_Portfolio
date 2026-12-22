"""Clay plate face (tinted later in CSS) and the lake backdrop for the skill plates.  python plate.py outdir"""
import bpy, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
bpy.ops.wm.read_factory_settings(use_empty=True)
from world import *
out = sys.argv[1]
what = sys.argv[2] if len(sys.argv) > 2 else 'plate'
s = SC
s.render.engine = 'CYCLES'
s.cycles.device = 'CPU'
s.cycles.use_denoising = True
s.cycles.denoiser = 'OPENIMAGEDENOISE'
s.cycles.max_bounces = 3
s.render.image_settings.file_format = 'PNG'
s.view_settings.view_transform = 'Khronos PBR Neutral'
cam = bpy.data.cameras.new('c')
c = bpy.data.objects.new('c', cam)
SC.collection.objects.link(c)
SC.camera = c
L = bpy.data.lights.new('k', 'SUN')
L.angle = .35
k = bpy.data.objects.new('k', L)
SC.collection.objects.link(k)
if what == 'plate':
    w = bpy.data.worlds.new('w')
    s.world = w
    w.use_nodes = True
    w.node_tree.nodes['Background'].inputs[0].default_value = (1, 1, 1, 1)
    w.node_tree.nodes['Background'].inputs[1].default_value = .62
    s.render.film_transparent = True
    m = clay('plate', '#ffffff', rough=.62, bump=1.0, scale=.4, var=.03, spec=.2, prints=0)
    slab('p', rrect(6.9, 10, .62, 10), 0, .5, m, .3, None, rings=7, lump=.02, seed=4)
    cam.type = 'ORTHO'
    cam.ortho_scale = 10
    c.location = (0, 0, 10)
    k.rotation_euler = (-.75, -.62, 0)
    L.energy = 2.05
    s.cycles.samples = 48
    s.render.resolution_x, s.render.resolution_y = 621, 900
else:
    sky()
    W = Water()
    C = cloud_meshes(pal())
    c.location = (0, 0, 2.6)
    c.rotation_euler = (PI / 2 - .11, 0, 0)
    cam.lens = 30
    W.update((0, 0), PI / 2, math.radians(42), 1000, 0, 0)
    for i, (x, y, z, q) in enumerate(((-120, 260, 58, 15), (-20, 300, 88, 13), (90, 270, 62, 16), (170, 280, 104, 13), (-190, 290, 110, 12))):
        inst(C[i % 5], 'cl', None, (x, y, z), (0, 0, 0), q)
    k.rotation_euler = Vector((-.4, .5, .9)).to_track_quat('Z', 'Y').to_euler()
    L.energy = 3.4
    s.cycles.samples = 20
    s.render.resolution_x, s.render.resolution_y = 1600, 900
s.render.filepath = os.path.abspath(os.path.join(out, what + '.png'))
bpy.ops.render.render(write_still=True)
print('OK', what)
