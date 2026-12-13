import bpy, math, time, sys
from mathutils import Vector
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
def mat(name, col, rough=0.5, sss=0.0, sheen=0.0, spec=0.5, emit=None, coat=0.0):
    m = bpy.data.materials.new(name); m.use_nodes = True
    b = m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = (*col, 1)
    b.inputs['Roughness'].default_value = rough
    b.inputs['Subsurface Weight'].default_value = sss
    b.inputs['Subsurface Radius'].default_value = (1.0, 0.4, 0.25)
    b.inputs['Subsurface Scale'].default_value = 0.05
    b.inputs['Sheen Weight'].default_value = sheen
    b.inputs['Sheen Tint'].default_value = (0.6, 0.6, 0.9, 1)
    b.inputs['Coat Weight'].default_value = coat
    if emit:
        b.inputs['Emission Color'].default_value = (*emit, 1); b.inputs['Emission Strength'].default_value = 1.0
    return m
def sphere(name, loc, scale, m, seg=48, smooth=True, parent=None):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=seg, ring_count=seg//2, location=loc)
    o = bpy.context.object; o.name = name; o.scale = scale
    if smooth: bpy.ops.object.shade_smooth()
    o.data.materials.append(m)
    if parent: o.parent = parent
    return o
fur = mat('fur', (0.012, 0.012, 0.016), rough=0.45, sss=0.1, sheen=0.35)
inner = mat('inner', (0.55, 0.25, 0.3), rough=0.6, sss=0.4)
white = mat('sclera', (0.95, 0.95, 0.92), rough=0.3, sss=0.2)
iris = mat('iris', (0.95, 0.72, 0.1), rough=0.3, emit=(0.4, 0.25, 0.0))
pupil = mat('pupil', (0.0, 0.0, 0.0), rough=0.2)
cornea = mat('cornea', (1, 1, 1), rough=0.02, coat=1.0)
cornea.node_tree.nodes['Principled BSDF'].inputs['Transmission Weight'].default_value = 1.0
nose = mat('nose', (0.25, 0.12, 0.14), rough=0.35, coat=0.5)
floor = mat('floor', (0.55, 0.45, 0.35), rough=0.8)
# body + head (big head, small body: appeal proportions)
body = sphere('body', (0, 0, 0.75), (0.62, 0.55, 0.78), fur)
head = sphere('head', (0, -0.05, 1.85), (0.78, 0.68, 0.66), fur)
cheekL = sphere('cheekL', (0.32, -0.42, 1.62), (0.28, 0.22, 0.2), fur)
cheekR = sphere('cheekR', (-0.32, -0.42, 1.62), (0.28, 0.22, 0.2), fur)
for s in (1, -1):
    bpy.ops.mesh.primitive_cone_add(vertices=32, radius1=0.3, depth=0.55, location=(0.45 * s, 0.0, 2.42))
    e = bpy.context.object; e.rotation_euler = (math.radians(-8), math.radians(-24 * s), 0); e.scale = (1, 0.55, 1)
    bpy.ops.object.shade_smooth(); e.data.materials.append(fur)
    m = e.modifiers.new('sub', 'SUBSURF'); m.levels = 2; m.render_levels = 2
    bpy.ops.mesh.primitive_cone_add(vertices=32, radius1=0.21, depth=0.42, location=(0.44 * s, -0.13, 2.4))
    i = bpy.context.object; i.rotation_euler = e.rotation_euler; i.scale = (1, 0.12, 1); bpy.ops.object.shade_smooth(); i.data.materials.append(inner)
    # eye: sclera, iris, pupil, glossy cornea (the big readable eyes)
    ex, ey, ez = 0.27 * s, -0.56, 1.92
    sphere('eye', (ex, ey, ez), (0.21, 0.13, 0.24), white)
    sphere('iris', (ex, ey - 0.1, ez), (0.16, 0.05, 0.19), iris)
    sphere('pupil', (ex, ey - 0.135, ez), (0.075, 0.03, 0.15), pupil)
    sphere('cornea', (ex, ey - 0.03, ez), (0.215, 0.14, 0.245), cornea)
    sphere('paw', (0.28 * s, -0.42, 0.12), (0.2, 0.25, 0.13), fur)
sphere('nose', (0, -0.7, 1.68), (0.075, 0.05, 0.05), nose)
# tail
bpy.ops.curve.primitive_bezier_curve_add(location=(0, 0, 0))
t = bpy.context.object; sp = t.data.splines[0]
sp.bezier_points[0].co = (0.3, 0.45, 0.15); sp.bezier_points[0].handle_right = (0.9, 0.6, 0.1); sp.bezier_points[0].handle_left = (0, 0.3, 0.15)
sp.bezier_points[1].co = (0.85, 0.2, 1.0); sp.bezier_points[1].handle_left = (1.1, 0.5, 0.4); sp.bezier_points[1].handle_right = (0.7, 0.1, 1.3)
t.data.bevel_depth = 0.09; t.data.use_fill_caps = True; t.data.bevel_resolution = 6; t.data.materials.append(fur)
# whiskers
wh = mat('whisker', (0.85, 0.85, 0.85), rough=0.4)
for s in (1, -1):
    for k in range(3):
        bpy.ops.mesh.primitive_cylinder_add(radius=0.006, depth=0.55, location=(0.42 * s, -0.62, 1.66 - 0.05 * k))
        w = bpy.context.object; w.rotation_euler = (0, math.radians(90 + s * (k - 1) * 8), math.radians(-15 * s)); w.data.materials.append(wh)
bpy.ops.mesh.primitive_plane_add(size=30, location=(0, 0, 0)); bpy.context.object.data.materials.append(floor)
# lights: warm key, cool fill, strong rim (the "feature film" lighting)
def light(kind, loc, energy, col, size=1.0):
    d = bpy.data.lights.new(kind + str(energy), 'AREA'); d.energy = energy; d.color = col; d.size = size
    o = bpy.data.objects.new(d.name, d); o.location = loc; sc.collection.objects.link(o)
    o.rotation_euler = (Vector((0, 0, 1.4)) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler()
light('key', (-2.5, -3.5, 4.0), 900, (1.0, 0.9, 0.78), 2.5)
light('fill', (3.5, -3.0, 2.0), 250, (0.7, 0.8, 1.0), 4)
light('rim', (1.5, 3.0, 3.5), 1400, (1.0, 0.85, 0.6), 1.5)
light('rim2', (-2.0, 2.5, 2.5), 700, (0.6, 0.75, 1.0), 1.5)
w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True
w.node_tree.nodes['Background'].inputs[0].default_value = (0.35, 0.45, 0.6, 1); w.node_tree.nodes['Background'].inputs[1].default_value = 0.4
cam = bpy.data.objects.new('cam', bpy.data.cameras.new('cam')); sc.collection.objects.link(cam); sc.camera = cam
cam.location = (0, -6.2, 1.6); cam.rotation_euler = (math.radians(88), 0, 0); cam.data.lens = 55
cam.data.dof.use_dof = True; cam.data.dof.focus_distance = 5.6; cam.data.dof.aperture_fstop = 2.8
sc.render.engine = 'CYCLES'; sc.cycles.device = 'CPU'; sc.cycles.samples = int(sys.argv[-1]) if sys.argv[-1].isdigit() else 32
sc.cycles.use_denoising = True; sc.render.resolution_x, sc.render.resolution_y = 540, 960
sc.view_settings.view_transform = 'AgX'; sc.view_settings.look = 'AgX - Punchy'
sc.render.filepath = '/home/claude/wos/p3d/kaalu_test_%s.png' % sc.cycles.samples
t0 = time.time(); bpy.ops.render.render(write_still=True); print('render s', round(time.time() - t0, 1))
