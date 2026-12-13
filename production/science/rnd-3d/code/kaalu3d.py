"""Kaalu in 3D (Blender, free). Build once, pose per frame.

build(scene) -> rig dict of objects; pose(rig, **p) sets head turn/tilt, blink, mouth, glasses, ear flick, tail.
Run directly to render test stills:  python3 kaalu3d.py
"""
import bpy, math, sys, time
from mathutils import Vector, Euler

R = math.radians


def mat(name, col, rough=0.5, sss=0.0, sheen=0.0, sheen_tint=(0.55, 0.6, 0.9), coat=0.0, emit=None, emit_k=1.0,
        transmit=0.0, bump=0.0):
    m = bpy.data.materials.new(name); m.use_nodes = True
    nt = m.node_tree; b = nt.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = (*col, 1)
    b.inputs['Roughness'].default_value = rough
    b.inputs['Subsurface Weight'].default_value = sss
    b.inputs['Subsurface Radius'].default_value = (1.0, 0.35, 0.2)
    b.inputs['Subsurface Scale'].default_value = 0.04
    b.inputs['Sheen Weight'].default_value = sheen
    b.inputs['Sheen Tint'].default_value = (*sheen_tint, 1)
    b.inputs['Sheen Roughness'].default_value = 0.35
    b.inputs['Coat Weight'].default_value = coat
    b.inputs['Transmission Weight'].default_value = transmit
    if emit:
        b.inputs['Emission Color'].default_value = (*emit, 1); b.inputs['Emission Strength'].default_value = emit_k
    if bump:   # soft fur grain: fine noise into the normal
        n = nt.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = 180; n.inputs['Detail'].default_value = 4
        bp = nt.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value = bump; bp.inputs['Distance'].default_value = 0.02
        nt.links.new(n.outputs['Fac'], bp.inputs['Height']); nt.links.new(bp.outputs['Normal'], b.inputs['Normal'])
    return m


def _blob(name, elems, m, voxel=0.022, smooth=12):
    """Ellipsoids fused into one smooth organic surface (voxel remesh + smoothing): elems = [(loc, scale), ...]."""
    objs = []
    for loc, sc_ in elems:
        bpy.ops.mesh.primitive_uv_sphere_add(segments=32, ring_count=16, location=loc)
        o = bpy.context.object; o.scale = sc_; objs.append(o)
    bpy.ops.object.select_all(action='DESELECT')
    for o in objs:
        o.select_set(True)
    bpy.context.view_layer.objects.active = objs[0]
    bpy.ops.object.join()
    o = bpy.context.object; o.name = name
    bpy.ops.object.transform_apply(location=True, rotation=False, scale=True)
    r = o.modifiers.new('remesh', 'REMESH'); r.mode = 'VOXEL'; r.voxel_size = voxel
    bpy.ops.object.modifier_apply(modifier='remesh')
    sm = o.modifiers.new('smooth', 'CORRECTIVE_SMOOTH'); sm.iterations = smooth; sm.smooth_type = 'LENGTH_WEIGHTED'
    sm.use_only_smooth = True
    bpy.ops.object.modifier_apply(modifier='smooth')
    bpy.ops.object.shade_smooth(); o.data.materials.append(m); o.select_set(False)
    return o


def _sphere(name, loc, scale, m, parent=None, seg=40):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=seg, ring_count=seg // 2, location=(0, 0, 0))
    o = bpy.context.object; o.name = name; o.scale = scale
    bpy.ops.object.shade_smooth(); o.data.materials.append(m)
    if parent:
        o.parent = parent
    o.location = loc
    o.select_set(False)
    return o


def _empty(name, loc, parent=None):
    e = bpy.data.objects.new(name, None); bpy.context.scene.collection.objects.link(e)
    if parent:
        e.parent = parent
    e.location = loc
    return e


def build():
    M = dict(
        fur=mat('k_fur', (0.014, 0.014, 0.02), rough=0.5, sss=0.08, sheen=0.45, bump=0.25),
        muzzle=mat('k_muzzle', (0.035, 0.034, 0.042), rough=0.55, sheen=0.4, bump=0.2),
        inner=mat('k_inner', (0.42, 0.17, 0.2), rough=0.55, sss=0.5),
        sclera=mat('k_sclera', (0.93, 0.93, 0.88), rough=0.35, sss=0.2),
        iris=mat('k_iris', (0.98, 0.7, 0.08), rough=0.35, emit=(0.5, 0.3, 0.0), emit_k=0.6),
        pupil=mat('k_pupil', (0.0, 0.0, 0.0), rough=0.25),
        cornea=mat('k_cornea', (1, 1, 1), rough=0.0, coat=1.0, transmit=1.0),  # IOR set below: no refraction, just shine
        nose=mat('k_nose', (0.22, 0.1, 0.12), rough=0.3, coat=0.6),
        mouth=mat('k_mouth', (0.12, 0.02, 0.04), rough=0.6),
        tongue=mat('k_tongue', (0.75, 0.25, 0.3), rough=0.4, sss=0.4),
        whisker=mat('k_whisker', (0.8, 0.8, 0.8), rough=0.4),
        gold=mat('k_gold', (0.95, 0.68, 0.25), rough=0.2),
        glass=mat('k_glass', (1, 1, 1), rough=0.0, transmit=1.0),
    )
    M['gold'].node_tree.nodes['Principled BSDF'].inputs['Metallic'].default_value = 1.0
    M['cornea'].node_tree.nodes['Principled BSDF'].inputs['IOR'].default_value = 1.01
    M['glass'].node_tree.nodes['Principled BSDF'].inputs['IOR'].default_value = 1.05
    root = _empty('kaalu', (0, 0, 0))
    # body: one continuous sitting shape (chest, belly, haunches, front legs, paws)
    body = _blob('k_body', [
        ((0, 0.05, 0.8), (0.6, 0.55, 0.78)),          # chest and belly (a soft pear)
        ((0.3, 0.2, 0.4), (0.38, 0.5, 0.38)),         # haunches
        ((-0.3, 0.2, 0.4), (0.38, 0.5, 0.38)),
        ((0.2, -0.3, 0.4), (0.15, 0.15, 0.4)),        # front legs
        ((-0.2, -0.3, 0.4), (0.15, 0.15, 0.4)),
        ((0.22, -0.42, 0.08), (0.19, 0.25, 0.11)),    # paws
        ((-0.22, -0.42, 0.08), (0.19, 0.25, 0.11)),
        ((0, 0.0, 1.38), (0.32, 0.3, 0.3)),           # neck
    ], M['fur'])
    body.parent = root
    neck = _empty('k_neck', (0, -0.02, 1.5), root)
    head = _empty('k_head', (0, 0, 0), neck)
    hm = _blob('k_headmesh', [
        ((0, 0, 0.42), (0.78, 0.68, 0.64)),            # skull: big head = appeal
        ((0.28, -0.36, 0.22), (0.32, 0.24, 0.22)),     # cheek fluff
        ((-0.28, -0.36, 0.22), (0.32, 0.24, 0.22)),
        ((0.66, -0.05, 0.22), (0.16, 0.14, 0.16)),     # side tufts
        ((-0.66, -0.05, 0.22), (0.16, 0.14, 0.16)),
    ], M['fur'])
    hm.location = neck.location; hm.parent = head; hm.location = (0, 0, 0)
    _sphere('k_muzzle', (0, -0.6, 0.2), (0.3, 0.16, 0.16), M['muzzle'], head)
    _sphere('k_nose', (0, -0.74, 0.3), (0.075, 0.045, 0.05), M['nose'], head)
    mouth = _sphere('k_mouth', (0, -0.7, 0.1), (0.11, 0.04, 0.015), M['mouth'], head)
    tongue = _sphere('k_tongue', (0, -0.7, 0.07), (0.07, 0.035, 0.01), M['tongue'], head)
    eyes, lids_up, lids_lo, irises = [], [], [], []
    for s in (1, -1):
        piv = _empty(f'k_eye{s}', (0.27 * s, -0.55, 0.5), head)
        _sphere('k_sclera', (0, 0, 0), (0.2, 0.14, 0.23), M['sclera'], piv)
        ir = _empty('k_irisp', (0, 0, 0), piv)
        _sphere('k_iris', (0, -0.105, 0), (0.15, 0.05, 0.18), M['iris'], ir)
        _sphere('k_pupil', (0, -0.14, 0), (0.085, 0.03, 0.115), M['pupil'], ir)
        _sphere('k_cornea', (0, -0.02, 0), (0.205, 0.145, 0.235), M['cornea'], piv)
        # eyelids: fur shells that close over the eye (blink, sleepy, squint)
        up = _sphere('k_lidup', (0, 0.0, 0.0), (0.225, 0.165, 0.255), M['fur'], piv)
        lo = _sphere('k_lidlo', (0, 0.0, 0.0), (0.225, 0.165, 0.255), M['fur'], piv)
        for lid, side in ((up, 1), (lo, -1)):   # keep only one half of the shell: the lid cap
            import bmesh
            bm = bmesh.new(); bm.from_mesh(lid.data)
            bmesh.ops.delete(bm, geom=[v for v in bm.verts if v.co.z * side < -1e-4], context='VERTS')
            bm.to_mesh(lid.data); bm.free()
        eyes.append(piv); lids_up.append(up); lids_lo.append(lo); irises.append(ir)
        # ear: flattened cone with a pink inner, on a pivot so it can flick
        ep = _empty(f'k_ear{s}', (0.42 * s, 0.02, 0.92), head)
        bpy.ops.mesh.primitive_cone_add(vertices=32, radius1=0.27, depth=0.52, location=(0, 0, 0.2))
        e = bpy.context.object; e.scale = (1, 0.5, 1); bpy.ops.object.shade_smooth(); e.data.materials.append(M['fur'])
        e.parent = ep; e.location = (0, 0, 0.2)
        sm = e.modifiers.new('s', 'SUBSURF'); sm.levels = sm.render_levels = 2; e.select_set(False)
        bpy.ops.mesh.primitive_cone_add(vertices=32, radius1=0.19, depth=0.4, location=(0, 0, 0))
        i = bpy.context.object; i.scale = (1, 0.12, 1); bpy.ops.object.shade_smooth(); i.data.materials.append(M['inner'])
        i.parent = ep; i.location = (0, -0.1, 0.16); i.select_set(False)
        ep.rotation_euler = (R(-6), R(-20 * s), 0)
        # whiskers
        for k in range(3):
            bpy.ops.mesh.primitive_cylinder_add(radius=0.006, depth=0.6, location=(0, 0, 0))
            w = bpy.context.object; w.data.materials.append(M['whisker']); w.parent = head
            w.location = (0.42 * s, -0.66, 0.2 - 0.05 * k)
            w.rotation_euler = (0, R(90 + s * (k - 1) * 9), R(-14 * s)); w.select_set(False)
    # lab glasses: two gold rings and lenses, on their own pivot so they can drop in
    gl = _empty('k_glasses', (0, -0.72, 0.5), head)
    for s in (1, -1):
        bpy.ops.mesh.primitive_torus_add(major_radius=0.2, minor_radius=0.018, location=(0, 0, 0))
        t = bpy.context.object; t.rotation_euler = (R(90), 0, 0); t.data.materials.append(M['gold']); bpy.ops.object.shade_smooth()
        t.parent = gl; t.location = (0.27 * s, 0, 0); t.select_set(False)
        bpy.ops.mesh.primitive_cylinder_add(radius=0.195, depth=0.01, location=(0, 0, 0))
        g = bpy.context.object; g.rotation_euler = (R(90), 0, 0); g.data.materials.append(M['glass'])
        g.parent = gl; g.location = (0.27 * s, 0, 0); g.select_set(False)
    bpy.ops.mesh.primitive_cylinder_add(radius=0.016, depth=0.14, location=(0, 0, 0))
    br = bpy.context.object; br.rotation_euler = (0, R(90), 0); br.data.materials.append(M['gold']); br.parent = gl
    br.location = (0, 0, 0.02); br.select_set(False)
    # tail: a bevelled curve whose tip can swish
    cd = bpy.data.curves.new('k_tail', 'CURVE'); cd.dimensions = '3D'; cd.bevel_depth = 0.085; cd.bevel_resolution = 6
    cd.use_fill_caps = True
    sp = cd.splines.new('BEZIER'); sp.bezier_points.add(2)
    tail = bpy.data.objects.new('k_tail', cd); bpy.context.scene.collection.objects.link(tail); tail.parent = root
    tail.data.materials.append(M['fur'])
    # taper: thick at the base, rounded tip
    for k, r in enumerate((1.0, 0.9, 0.75)):
        sp.bezier_points[k].radius = r
    return dict(root=root, neck=neck, head=head, eyes=eyes, irises=irises, lids_up=lids_up, lids_lo=lids_lo, mouth=mouth,
                tongue=tongue, ears=[o for o in bpy.data.objects if o.name.startswith('k_ear')], glasses=gl, tail=sp, M=M)


def pose(rig, turn=0.0, tilt=0.0, nod=0.0, look=(0.0, 0.0), blink=0.0, lid=0.25, mouth=0.0, smile=0.3, glasses=1.0,
         ear=0.0, tail=0.0, breathe=0.0):
    """turn/tilt/nod in radians-ish units (-1..1), look = iris offset (-1..1), blink 0 open..1 shut, lid = resting upper lid,
    mouth 0..1 open (lip-sync), smile -1 frown..1 grin, glasses 0 off..1 on, ear flick 0..1, tail swish -1..1."""
    rig['neck'].rotation_euler = Euler((R(-12 * nod), R(14 * tilt), R(-28 * turn)))
    rig['root'].scale = (1 + 0.012 * breathe, 1 + 0.012 * breathe, 1 - 0.008 * breathe)
    shut = max(blink, lid)
    for up, lo, ir in zip(rig['lids_up'], rig['lids_lo'], rig['irises']):
        f = min(max(shut, 0.0), 1.0)                       # share of the eye the upper lid covers
        g = min(0.05 + 0.22 * max(smile, 0) + 0.3 * blink, 1.0)   # lower lid pushes up when smiling
        up.rotation_euler = (-math.asin(1 - 2 * f), 0, 0)
        lo.rotation_euler = (math.asin(1 - 2 * g), 0, 0)
        ir.location = (0.045 * look[0], 0, 0.045 * look[1])
    rig['mouth'].scale = (0.1 + 0.03 * max(smile, 0), 0.04, 0.012 + 0.07 * mouth)
    rig['mouth'].location = (0, -0.7, 0.1 - 0.035 * mouth)
    rig['tongue'].scale = (0.065, 0.03, 0.008 + 0.03 * mouth)
    rig['tongue'].location = (0, -0.705, 0.08 - 0.05 * mouth)
    rig['glasses'].location = (0, -0.72, 0.5 + 1.6 * (1 - glasses))
    rig['glasses'].hide_render = glasses < 0.01
    for e in rig['ears']:
        s = 1 if e.location.x > 0 else -1
        e.rotation_euler = (R(-6 - 25 * ear), R(-20 * s), R(10 * ear * s))
    sp = rig['tail']
    sw = tail
    pts = [((0.35, 0.55, 0.12), (0.0, 0.5, 0.12), (0.8, 0.75, 0.1)),
           ((0.95 + 0.15 * sw, 0.55, 0.7), (1.05 + 0.15 * sw, 0.7, 0.35), (0.85 + 0.2 * sw, 0.45, 1.05)),
           ((0.7 + 0.45 * sw, 0.35, 1.35), (0.85 + 0.4 * sw, 0.4, 1.2), (0.55 + 0.5 * sw, 0.3, 1.5))]
    for p, (co, hl, hr) in zip(sp.bezier_points, pts):
        p.co, p.handle_left, p.handle_right = co, hl, hr


def stage(bg=(0.35, 0.45, 0.6), floor=True, transparent=False):
    sc = bpy.context.scene

    def light(name, loc, energy, col, size, target=(0, 0, 1.4)):
        d = bpy.data.lights.new(name, 'AREA'); d.energy = energy; d.color = col; d.size = size
        o = bpy.data.objects.new(name, d); o.location = loc; sc.collection.objects.link(o)
        o.rotation_euler = (Vector(target) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler()
    light('key', (-2.6, -3.6, 4.2), 950, (1.0, 0.9, 0.78), 2.5)
    light('fill', (3.6, -3.2, 2.0), 260, (0.7, 0.8, 1.0), 4)
    light('rim', (1.8, 3.2, 3.6), 1600, (1.0, 0.82, 0.55), 1.5)
    light('rim2', (-2.2, 2.6, 2.8), 900, (0.55, 0.72, 1.0), 1.5)
    light('eyes', (0, -4, 2.4), 60, (1, 1, 1), 0.6, (0, 0, 2.0))   # catch-lights
    w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True
    w.node_tree.nodes['Background'].inputs[0].default_value = (*bg, 1); w.node_tree.nodes['Background'].inputs[1].default_value = 0.45
    if floor:
        bpy.ops.mesh.primitive_plane_add(size=40, location=(0, 0, 0))
        f = bpy.context.object; f.data.materials.append(mat('floor', (0.5, 0.42, 0.34), rough=0.8))
        f.is_shadow_catcher = transparent
    cam = bpy.data.objects.new('cam', bpy.data.cameras.new('cam')); sc.collection.objects.link(cam); sc.camera = cam
    sc.render.engine = 'CYCLES'; sc.cycles.device = 'CPU'; sc.cycles.samples = 14; sc.cycles.use_denoising = True
    sc.cycles.max_bounces = 6; sc.cycles.transmission_bounces = 6
    sc.render.film_transparent = transparent
    sc.view_settings.view_transform = 'AgX'; sc.view_settings.look = 'AgX - Medium High Contrast'
    return cam


def frame_cam(cam, loc, target, lens=55, fstop=2.8):
    cam.location = loc
    cam.rotation_euler = (Vector(target) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler()
    cam.data.lens = lens; cam.data.dof.use_dof = True
    cam.data.dof.focus_distance = (Vector(target) - Vector(loc)).length; cam.data.dof.aperture_fstop = fstop


if __name__ == '__main__':
    bpy.ops.wm.read_factory_settings(use_empty=True)
    rig = build(); cam = stage()
    sc = bpy.context.scene; sc.render.resolution_x, sc.render.resolution_y = 540, 960
    tests = [
        ('neutral', dict(turn=0.15, look=(-0.3, 0.0), smile=0.2, lid=0.3, glasses=0.0), ((1.2, -6.0, 1.9), (0, 0, 1.25))),
        ('lab', dict(turn=-0.25, tilt=0.4, look=(0.3, 0.2), smile=0.8, lid=0.2, glasses=1.0, tail=0.6, mouth=0.15),
         ((-1.0, -4.6, 2.3), (0, 0, 1.75))),
        ('talk', dict(turn=0.1, tilt=-0.2, nod=-0.3, look=(0.0, 0.1), smile=0.4, lid=0.15, mouth=0.75, ear=0.6, glasses=0.0),
         ((0.4, -3.6, 2.1), (0, 0, 1.95))),
    ]
    for name, p, (cl, ct) in tests:
        pose(rig, **p); frame_cam(cam, cl, ct)
        sc.render.filepath = f'/home/claude/wos/p3d/k3d_{name}.png'
        t0 = time.time(); bpy.ops.render.render(write_still=True); print(name, 'render s', round(time.time() - t0, 1))
