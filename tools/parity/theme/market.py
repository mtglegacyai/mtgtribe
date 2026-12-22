"""The Living Market (22 Dec 2026): two markets built from Parity's own logo tiles in dark polished glass, rising and falling like prices, and a
river of gold light in the gap between them. A real 3D scene, rendered with Blender (pip install bpy) and played on the page as a small looping clip.
  python market.py wide|tall OUT_DIR FIRST LAST STEP SAMPLES SCALE     (frames of a LOOP-frame loop that closes on itself)"""
import bpy, sys, math, os, random
from bpy_extras.object_utils import world_to_camera_view
from mathutils import Vector
view, out, f0, f1, step, spp, scale = sys.argv[1], sys.argv[2], *map(int, sys.argv[3:7]), float(sys.argv[7])
LOOP = 240; TAU = math.tau
bpy.ops.wm.read_factory_settings(use_empty=True)
S = bpy.context.scene; S.render.engine = 'CYCLES'; C = S.cycles
C.device = 'CPU'; C.samples = spp; C.use_denoising = True; C.denoiser = 'OPENIMAGEDENOISE'; C.denoising_quality = 'BALANCED'; C.denoising_prefilter = 'FAST'; C.use_adaptive_sampling = True; C.adaptive_threshold = .03
C.max_bounces = 3; C.diffuse_bounces = 1; C.glossy_bounces = 2; C.transmission_bounces = 0; C.sample_clamp_indirect = 4; C.caustics_reflective = False
S.render.threads_mode = 'FIXED'; S.render.threads = int(os.environ.get('THREADS', '4')); S.render.use_persistent_data = True
S.render.resolution_x, S.render.resolution_y = (1600, 900) if view == 'wide' else (810, 1440)
S.render.resolution_percentage = int(100 * scale)
S.view_settings.view_transform = 'AgX'; S.view_settings.look = 'AgX - Medium High Contrast'; S.view_settings.exposure = 0
S.render.image_settings.file_format = 'PNG'

def lin(h): return [(c / 12.92 if c <= .04045 else ((c + .055) / 1.055) ** 2.4) for c in (int(h[i:i + 2], 16) / 255 for i in (1, 3, 5))] + [1]
def haze(m, shader):                                              # distance melts into the page's navy
    N, L = m.node_tree.nodes, m.node_tree.links; o = N.get('Material Output') or N.new('ShaderNodeOutputMaterial')
    cd = N.new('ShaderNodeCameraData'); r = N.new('ShaderNodeMapRange'); r.interpolation_type = 'SMOOTHSTEP'
    r.inputs[1].default_value, r.inputs[2].default_value = HAZE; L.new(cd.outputs['View Distance'], r.inputs[0])
    e = N.new('ShaderNodeEmission'); e.inputs[0].default_value = lin('#0a1a30'); e.inputs[1].default_value = .55
    x = N.new('ShaderNodeMixShader'); L.new(r.outputs[0], x.inputs[0]); L.new(shader.outputs[0], x.inputs[1]); L.new(e.outputs[0], x.inputs[2]); L.new(x.outputs[0], o.inputs[0])
HAZE = (15, 34)
def mat(name, col, rough, metal=0, coat=.6):
    m = bpy.data.materials.new(name); m.use_nodes = True; b = m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = lin(col); b.inputs['Roughness'].default_value = rough; b.inputs['Metallic'].default_value = metal
    b.inputs['Coat Weight'].default_value = coat; b.inputs['Coat Roughness'].default_value = .08; haze(m, b); return m
MATS = [mat('ink', '#0a1830', .32), mat('navy', '#1d3c6b', .3), mat('teal', '#4f9db0', .3), mat('sage', '#8fb0b4', .34), mat('gold', '#ff9a2e', .2, 1, .2)]
WEIGHT = [.80, .10, .055, .03, .015]

def tile(m):                                                     # one of the logo's rounded squares, as a tall column
    bpy.ops.mesh.primitive_cube_add(size=1); o = bpy.context.object; o.scale = (.9, .9, 7); bpy.ops.object.transform_apply(scale=True)
    b = o.modifiers.new('r', 'BEVEL'); b.width = .24; b.segments = 5; b.limit_method = 'ANGLE'; b.affect = 'EDGES'
    v = [e for e in o.data.edges if abs(o.data.vertices[e.vertices[0]].co.z - o.data.vertices[e.vertices[1]].co.z) > 1]
    attr = o.data.attributes.new('bevel_weight_edge', 'FLOAT', 'EDGE')
    for e in o.data.edges: attr.data[e.index].value = 1 if e in v else .2
    b.limit_method = 'WEIGHT'; bpy.ops.object.modifier_apply(modifier='r'); bpy.ops.object.shade_smooth_by_angle(angle=.6)
    me = o.data; me.materials.append(m); bpy.data.objects.remove(o); return me
MESH = [tile(m) for m in MATS]
E = lambda k, d: float(os.environ.get(k, d))
# the camera: looking across the tiles corner first, so they read as a skyline and not as a keyboard
cam = bpy.data.cameras.new('c'); co = bpy.data.objects.new('c', cam); S.collection.objects.link(co); S.camera = co
AZ = math.radians(E('AZ', 33)); FW, RT = Vector((math.sin(AZ), math.cos(AZ), 0)), Vector((math.cos(AZ), -math.sin(AZ), 0))
if view == 'wide': P, A, cam.lens = -FW * 9.5 + Vector((0, 0, 8.2)), FW * 3.6, 27
else: P, A, cam.lens = -FW * 8 + Vector((0, 0, 10.5)), FW * 4.2, 31
cam.sensor_fit = 'HORIZONTAL' if view == 'wide' else 'VERTICAL'; cam.dof.use_dof = True; cam.dof.aperture_fstop = E('FSTOP', .09)
def place(t):
    p = P + RT * math.sin(TAU * t) * .5 + Vector((0, 0, math.cos(TAU * t) * .16)); co.location = p; co.rotation_euler = (A - p).to_track_quat('-Z', 'Y').to_euler()
    cam.dof.focus_distance = (A - FW * E('FOCUS', 2.2) - p).length
place(0); bpy.context.view_layer.update()

def river(v):                                                     # where the gap runs, sideways from the middle, for a distance v into the picture
    if view == 'wide': return -6.0 + 17.5 / (1 + math.exp(-(v - 5.0) * .40)) + math.sin(v * .55) * .5
    return 2.35 + .15 * (v + 3) + math.sin(v * .5 + 1) * .45      # a phone: along the right edge, clear of the words
random.seed(11); T = []
for x in range(-34, 48):
    for y in range(-34, 48):
        g = Vector((x, y, 0)); c = world_to_camera_view(S, co, g)
        if not (c.z > .5 and -.16 < c.x < 1.16 and -.22 < c.y < 1.1 and c.z < 40): continue
        u, v = g.dot(RT), g.dot(FW); d = u - river(v); left = d < 0
        k = random.choices(range(5), [.74, .10, .13, .01, .02] if left else [.74, .13, .02, .09, .02])[0]
        if abs(d) / math.hypot(1, (river(v + .1) - river(v - .1)) / .2) < 2.6: k = 0                                        # gold light on a blue or teal tile turns green: only dark glass beside the gap
        o = bpy.data.objects.new('t', MESH[k]); S.collection.objects.link(o); T.append((o, x, y, random.random(), d, u, v))
print('tiles', len(T))
def smooth(a, b, z): z = max(0, min(1, (z - a) / (b - a))); return z * z * (3 - 2 * z)
def height(u, v, r, d, t):                                        # whole cycles only, so the last frame meets the first
    a = math.sin(TAU * (t + u * .055 + v * .035)) * .42 + math.sin(TAU * (t * 2 - u * .09 + v * .06)) * .16 + math.sin(TAU * (t + r)) * .24 + (r - .5) * .8
    bank = math.exp(-abs(d) / 2.6) * (1.15 if d < 0 else .1) * (1 + .4 * math.sin(TAU * t))      # two prices: one bank stands higher than the other
    w = .95 + .22 * math.sin(TAU * (t + .1) + v * .3)                                            # the gap breathes
    return a + bank - 5.2 * (1 - smooth(w * .55, w * 1.25, abs(d)))

# the river of light in the gap, and a faint glow under everything
def light(name, col, power, scale, lo, hi):
    m = bpy.data.materials.new(name); m.use_nodes = True; N, L = m.node_tree.nodes, m.node_tree.links; N.clear()
    em = N.new('ShaderNodeEmission'); cm = N.new('ShaderNodeMix'); cm.data_type = 'RGBA'; cm.inputs[6].default_value = lin(col); cm.inputs[7].default_value = lin('#ffb325'); L.new(cm.outputs[2], em.inputs[0]); tc = N.new('ShaderNodeTexCoord'); mp = N.new('ShaderNodeMapping'); L.new(tc.outputs['Object'], mp.inputs[0])
    ns = N.new('ShaderNodeTexNoise'); ns.noise_dimensions = '4D'; ns.inputs['Scale'].default_value = scale; ns.inputs['Detail'].default_value = 2; L.new(mp.outputs[0], ns.inputs['Vector'])
    r = N.new('ShaderNodeMapRange'); r.inputs[1].default_value, r.inputs[2].default_value, r.inputs[3].default_value, r.inputs[4].default_value = .35, .7, lo * power, hi * power
    L.new(ns.outputs[0], r.inputs[0])
    lp = N.new('ShaderNodeLightPath'); see = N.new('ShaderNodeMapRange'); see.inputs[3].default_value = 1; see.inputs[4].default_value = SEEN; L.new(lp.outputs['Is Camera Ray'], see.inputs[0]); L.new(lp.outputs['Is Camera Ray'], cm.inputs[0])
    mu = N.new('ShaderNodeMath'); mu.operation = 'MULTIPLY'; L.new(r.outputs[0], mu.inputs[0]); L.new(see.outputs[0], mu.inputs[1]); L.new(mu.outputs[0], em.inputs[1]); haze(m, em); return m, ns, mp
SEEN = E('SEEN', .1)                                             # the eye sees rich gold, while the tiles get the full light
rm, rn, rmap = light('river', '#ff9a1f', E('GLOW', 22), .8, .25, 1.6)
um, un, umap = light('under', '#ff9d1f', E('UNDER', 9), .16, -.6, 1)
bpy.ops.mesh.primitive_plane_add(size=140, location=(0, 0, -2.6)); bpy.context.object.data.materials.append(um)
V = [i * .4 - 9 for i in range(110)]; vs = []
for v in V:
    for s in (-1, 1): q = FW * v + RT * (river(v) + s * .62); vs.append((q.x, q.y, -1.15))
me = bpy.data.meshes.new('river'); me.from_pydata(vs, [], [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(len(V) - 1)]); me.materials.append(rm)
S.collection.objects.link(bpy.data.objects.new('river', me))

# gold dust rising out of the gap: out of focus it turns into soft discs of light
bpy.ops.mesh.primitive_uv_sphere_add(segments=12, ring_count=8, radius=1); dust = bpy.context.object.data; bpy.data.objects.remove(bpy.context.object)
dm = bpy.data.materials.new('dust'); dm.use_nodes = True; dm.node_tree.nodes.clear(); de = dm.node_tree.nodes.new('ShaderNodeEmission'); de.inputs[0].default_value = lin('#ffc65c'); de.inputs[1].default_value = E('DUST', 26); haze(dm, de); dust.materials.append(dm)
D = []
for i in range(60):
    o = bpy.data.objects.new('d', dust); S.collection.objects.link(o); v = random.uniform(-6, 17)
    if view == 'wide' and 1.5 < v < 7.5: v += 7                      # no dust behind the headline: it reads as stray full stops
    D.append((o, v, random.gauss(0, .8), random.random(), random.uniform(2.5, 7), random.uniform(.014, .045), random.random()))

def area(loc, aim, size, col, e):
    l = bpy.data.lights.new('a', 'AREA'); l.shape = 'RECTANGLE'; l.size, l.size_y = size; l.color = lin(col)[:3]; l.energy = e; l.use_shadow = True
    o = bpy.data.objects.new('a', l); o.location = loc; o.rotation_euler = (Vector(aim) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler(); S.collection.objects.link(o); o.visible_camera = False
area(FW * 30 - RT * 14 + Vector((0, 0, 13)), FW * 6, (24, 5), '#7fd6ea', E('KEY', 4200))     # a long cool window at the back: it draws every edge
area(FW * 14 + RT * 19 + Vector((0, 0, 10)), FW * 4, (5, 14), '#7fb5d8', E('RIM', 1300))
W = bpy.data.worlds.new('w'); S.world = W; W.use_nodes = True; W.node_tree.nodes['Background'].inputs[0].default_value = lin('#0a1a30'); W.node_tree.nodes['Background'].inputs[1].default_value = .5

for f in range(f0, f1 + 1, step):
    if os.path.exists(os.path.join(out, f'{f:04d}.png')): continue
    t = f / LOOP; place(t); s, c = math.sin(TAU * t), math.cos(TAU * t)
    for o, x, y, r, d, u, v in T: o.location = (x, y, height(u, v, r, d, t) - 3.5)
    for o, v, side, ph, top, size, sw in D:
        p = (t + ph) % 1; q = FW * v + RT * (river(v) + side * (1 + p * 1.5) + .25 * math.sin(TAU * (p + sw))); o.location = (q.x, q.y, -1 + top * p); z = size * math.sin(math.pi * p) ** .6; o.scale = (z, z, z)
    rn.inputs['W'].default_value = 3 + s * .7; rmap.inputs['Location'].default_value = (c * .8, s * .8, 0); un.inputs['W'].default_value = 7 + s * .5; umap.inputs['Location'].default_value = (c * 1.6, s * 1.6, 0)
    S.render.filepath = os.path.join(out, f'{f:04d}.png'); bpy.ops.render.render(write_still=True)
