"""Tara, Pappu Chacha and Dadi in 3D (Blender, free): stylized feature-animation humans built from code.

build(spec, x=0) -> rig; pose(rig, ...) for head, eyes, blink, mouth, brows, arms, lean, walk.
Run directly to render a test line-up:  python3 people3d.py
"""
import bpy, bmesh, math, sys, time, os
from mathutils import Vector, Euler
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kaalu3d import mat, _blob, _sphere, _empty, stage, frame_cam

R = math.radians


def hexc(h):
    h = h.lstrip('#'); c = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    return tuple(x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4 for x in c)   # sRGB -> linear


def skin_mat(name, col):
    m = mat(name, tuple(c * 0.78 for c in hexc(col)), rough=0.48, sss=0.25)
    b = m.node_tree.nodes['Principled BSDF']
    b.inputs['Subsurface Radius'].default_value = (1.0, 0.4, 0.25); b.inputs['Subsurface Scale'].default_value = 0.06
    return m


def cloth_mat(name, col, col2=None, pattern=None, scale=10.0, rough=0.75):
    """Soft cloth with sheen; pattern 'check' (Pappu's shirt), 'stripe' (saree border), 'dots' (Tara's print)."""
    m = mat(name, hexc(col), rough=rough, sheen=0.5, sheen_tint=(1, 1, 1))
    if pattern:
        nt = m.node_tree; b = nt.nodes['Principled BSDF']
        tc = nt.nodes.new('ShaderNodeTexCoord')
        mp = nt.nodes.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value = (scale, scale, scale)
        nt.links.new(tc.outputs['Object'], mp.inputs['Vector'])
        mix = nt.nodes.new('ShaderNodeMix'); mix.data_type = 'RGBA'
        mix.inputs[6].default_value = (*hexc(col), 1); mix.inputs[7].default_value = (*hexc(col2), 1)
        if pattern == 'check':
            w = nt.nodes.new('ShaderNodeTexWave'); w.wave_type = 'BANDS'; w.bands_direction = 'X'
            w2 = nt.nodes.new('ShaderNodeTexWave'); w2.wave_type = 'BANDS'; w2.bands_direction = 'Z'
            for x in (w, w2):
                x.inputs['Scale'].default_value = 1.0; x.wave_profile = 'SAW'
                nt.links.new(mp.outputs['Vector'], x.inputs['Vector'])
            mx = nt.nodes.new('ShaderNodeMath'); mx.operation = 'MAXIMUM'
            g1 = nt.nodes.new('ShaderNodeMath'); g1.operation = 'GREATER_THAN'; g1.inputs[1].default_value = 0.82
            g2 = nt.nodes.new('ShaderNodeMath'); g2.operation = 'GREATER_THAN'; g2.inputs[1].default_value = 0.82
            nt.links.new(w.outputs['Fac'], g1.inputs[0]); nt.links.new(w2.outputs['Fac'], g2.inputs[0])
            nt.links.new(g1.outputs[0], mx.inputs[0]); nt.links.new(g2.outputs[0], mx.inputs[1])
            nt.links.new(mx.outputs[0], mix.inputs['Factor'])
        elif pattern == 'stripe':
            w = nt.nodes.new('ShaderNodeTexWave'); w.wave_type = 'BANDS'; w.bands_direction = 'Z'; w.wave_profile = 'SAW'
            w.inputs['Scale'].default_value = 1.0; nt.links.new(mp.outputs['Vector'], w.inputs['Vector'])
            g = nt.nodes.new('ShaderNodeMath'); g.operation = 'GREATER_THAN'; g.inputs[1].default_value = 0.7
            nt.links.new(w.outputs['Fac'], g.inputs[0]); nt.links.new(g.outputs[0], mix.inputs['Factor'])
        elif pattern == 'dots':
            v = nt.nodes.new('ShaderNodeTexVoronoi'); v.inputs['Scale'].default_value = 1.0
            nt.links.new(mp.outputs['Vector'], v.inputs['Vector'])
            g = nt.nodes.new('ShaderNodeMath'); g.operation = 'LESS_THAN'; g.inputs[1].default_value = 0.12
            nt.links.new(v.outputs['Distance'], g.inputs[0]); nt.links.new(g.outputs[0], mix.inputs['Factor'])
        nt.links.new(mix.outputs[2], b.inputs['Base Color'])
    return m


TARA = dict(name='tara', h=2.45, head=0.5, skin='#c98a5c', hair='#2a1a14', style='braids', ribbon='#e0393e',
            top='#f2b630', top2='#e0532b', top_pat='dots', bottom='#1f8f8a', shoe='#f4efe6', iris='#5a3218',
            belly=0.0, kid=True, eye=1.2, book=True)
PAPPU = dict(name='pappu', h=3.2, head=0.56, skin='#b97a4c', hair='#1d1612', style='bald', mustache=True,
             top='#7fb3d9', top2='#4a77a3', top_pat='check', bottom='#6b4a32', shoe='#3a2418', iris='#3e2412',
             belly=1.0, eye=1.0, nose=1.35)
DADI = dict(name='dadi', h=2.85, head=0.5, skin='#b8835a', hair='#d8d3cc', style='bun', glasses=True, bindi=True,
            top='#8c2230', saree='#e6d3ad', border='#9c2433', bottom='#e6d3ad', shoe='#8c5a3a', iris='#3a2414',
            belly=0.4, eye=0.92, hunch=0.08)


def build(S, x=0.0):
    n = S['name']; s = S['h'] / 3.2          # everything is laid out for a 3.2-tall adult, then scaled
    kid = S.get('kid')
    M = dict(skin=skin_mat(n + '_skin', S['skin']), hair=mat(n + '_hair', hexc(S['hair']), rough=0.45, sheen=0.6, coat=0.2),
             top=cloth_mat(n + '_top', S['top'], S.get('top2'), S.get('top_pat'), 3.2 if S.get('top_pat') == 'check' else 7),
             bottom=cloth_mat(n + '_bottom', S['bottom']), shoe=mat(n + '_shoe', hexc(S['shoe']), rough=0.5, coat=0.3),
             sclera=mat(n + '_sclera', (0.93, 0.92, 0.88), rough=0.35, sss=0.2),
             iris=mat(n + '_iris', hexc(S['iris']), rough=0.3, emit=hexc(S['iris']), emit_k=0.3),
             pupil=mat(n + '_pupil', (0, 0, 0), rough=0.2), cornea=mat(n + '_cornea', (1, 1, 1), rough=0.0, coat=1.0, transmit=1.0),
             mouth=mat(n + '_mouth', (0.16, 0.03, 0.05), rough=0.6), teeth=mat(n + '_teeth', (0.92, 0.9, 0.85), rough=0.3),
             lip=skin_mat(n + '_lip', '#a85a4a'), cheek=skin_mat(n + '_blush', '#d86a55'))
    M['cornea'].node_tree.nodes['Principled BSDF'].inputs['IOR'].default_value = 1.01
    root = _empty(n, (x, 0, 0)); root.scale = (s, s, s)
    belly = S.get('belly', 0)
    hip_z = 1.15 if not kid else 1.0
    # legs (pivots at the hips so they can walk); Dadi's saree hides hers
    legs = []
    for side in (1, -1):
        hp = _empty(f'{n}_hip{side}', (0.2 * side, 0, hip_z), root)
        if not S.get('saree'):
            lw = 1.0 if kid else 1.2
            lg = _blob(f'{n}_leg{side}', [((0, 0, -0.3), (0.17 * lw, 0.17 * lw, 0.36)), ((0, 0, -0.75), (0.14 * lw, 0.14 * lw, 0.4))], M['bottom'])
            lg.parent = hp
        sh = _sphere(f'{n}_shoe{side}', (0, -0.1, -hip_z + 0.07), (0.15, 0.27, 0.1), M['shoe'], hp)
        legs.append(hp)
    # torso
    spine = _empty(n + '_spine', (0, 0, hip_z), root)
    if S.get('saree'):
        dress = _blob(n + '_saree', [((0, 0, 0.6), (0.5, 0.4, 0.55)), ((0, -0.04, 0.1), (0.56, 0.46, 0.5)),
                                      ((0, 0, -0.5), (0.58, 0.48, 0.6)), ((0, 0, -0.98), (0.56, 0.48, 0.2))], M['bottom'])
        dress.parent = spine
        nt = M['bottom'].node_tree; bsdf = nt.nodes['Principled BSDF']
        wv = nt.nodes.new('ShaderNodeTexWave'); wv.wave_type = 'BANDS'; wv.bands_direction = 'X'; wv.inputs['Scale'].default_value = 9
        wv.inputs['Distortion'].default_value = 2; bp = nt.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value = 0.5
        nt.links.new(wv.outputs['Fac'], bp.inputs['Height']); nt.links.new(bp.outputs['Normal'], bsdf.inputs['Normal'])
        border = mat(n + '_border', hexc(S['border']), rough=0.5, sheen=0.4)
        bpy.ops.mesh.primitive_torus_add(major_radius=0.56, minor_radius=0.05, location=(0, 0, 0))
        b = bpy.context.object; b.scale = (1, 0.86, 1); b.data.materials.append(border); b.parent = spine
        b.location = (0, 0, -1.08); b.select_set(False)
        gold2 = mat(n + '_border2', (0.85, 0.55, 0.12), rough=0.35)
        for zz, rr, mm in ((-0.92, 0.585, gold2), (0.05, 0.585, border)):
            bpy.ops.mesh.primitive_torus_add(major_radius=rr, minor_radius=0.03, location=(0, 0, 0))
            b2 = bpy.context.object; b2.scale = (1, 0.84, 1); b2.data.materials.append(mm); b2.parent = spine
            b2.location = (0, 0, zz); b2.select_set(False)
        # the pallu: a draped band over the left shoulder
        pm = cloth_mat(n + '_pallu', S['saree'], S['border'], 'stripe', 5)
        pallu = _blob(n + '_pallu', [((0.25, -0.05, 0.95), (0.25, 0.48, 0.12)), ((0.38, -0.2, 0.55), (0.18, 0.4, 0.4))], pm)
        pallu.parent = spine; pallu.rotation_euler = (0, R(-25), 0)
        blouse = _blob(n + '_blouse', [((0, 0, 0.82), (0.52, 0.4, 0.42))], M['top'])
        blouse.parent = spine
    else:
        if kid:   # Tara's kurta: slim, a little flared at the hem
            el_ = [((0, 0, 0.72), (0.34, 0.27, 0.4)), ((0, 0, 0.38), (0.31, 0.25, 0.3)), ((0, 0, 0.06), (0.39, 0.31, 0.22))]
        else:
            el_ = [((0, 0.02, 0.85), (0.55, 0.38, 0.5)), ((0, -0.08 * belly, 0.45), (0.5 + 0.12 * belly, 0.36 + 0.2 * belly, 0.48)),
                   ((0, 0, 0.1), (0.46, 0.34, 0.25))]
        torso = _blob(n + '_torso', el_, M['top'], smooth=30)
        torso.parent = spine
        pants = _blob(n + '_pelvis', [((0, 0, 0.0), (0.45 if not kid else 0.32, 0.34 if not kid else 0.25, 0.2))], M['bottom']); pants.parent = spine
    neck = _empty(n + '_neck', (0, 0, 1.3 if not kid else 1.15), spine)
    _blob(n + '_neckm', [((0, 0, 0), (0.16, 0.16, 0.18))], M['skin']).parent = neck
    # head
    H = S['head'] / 0.56
    head = _empty(n + '_head', (0, 0, 0.12), neck)
    skull = _blob(n + '_skull', [((0, 0, 0.55 * H), (0.52 * H, 0.5 * H, 0.56 * H)),
                                 ((0, -0.08 * H, 0.32 * H), (0.47 * H, 0.42 * H, 0.38 * H)),      # cheeks and jaw
                                 ((0.5 * H, 0.02, 0.5 * H), (0.08, 0.06, 0.13)),               # ears
                                 ((-0.5 * H, 0.02, 0.5 * H), (0.08, 0.06, 0.13))], M['skin'])
    skull.parent = head
    nz = S.get('nose', 1.0)
    _sphere(n + '_nose', (0, -0.5 * H, 0.47 * H), (0.1 * nz * H, 0.1 * nz * H, 0.1 * nz * H), M['skin'], head)
    for side in (1, -1):
        _sphere(n + '_blush', (0.28 * side * H, -0.38 * H, 0.36 * H), (0.1 * H, 0.04, 0.06 * H), M['cheek'], head)
    mouth = _sphere(n + '_mouth', (0, -0.46 * H, 0.24 * H), (0.13 * H, 0.04, 0.025 * H), M['mouth'], head)
    teeth = _sphere(n + '_teeth', (0, -0.47 * H, 0.27 * H), (0.1 * H, 0.03, 0.015 * H), M['teeth'], head)
    eyes, ups, los, irs, brows = [], [], [], [], []
    E = S.get('eye', 1.0) * H
    for side in (1, -1):
        piv = _empty(f'{n}_eye{side}', (0.2 * side * H, -0.4 * H, 0.62 * H), head)
        _sphere(n + '_sclera', (0, 0, 0), (0.13 * E, 0.1 * E, 0.15 * E), M['sclera'], piv)
        ir = _empty(n + '_irp', (0, 0, 0), piv)
        _sphere(n + '_iris', (0, -0.07 * E, 0), (0.095 * E, 0.04 * E, 0.105 * E), M['iris'], ir)
        _sphere(n + '_pupil', (0, -0.095 * E, 0), (0.05 * E, 0.02 * E, 0.055 * E), M['pupil'], ir)
        _sphere(n + '_cornea', (0, -0.01, 0), (0.135 * E, 0.105 * E, 0.155 * E), M['cornea'], piv)
        up = _sphere(n + '_lidup', (0, 0, 0), (0.145 * E, 0.115 * E, 0.165 * E), M['skin'], piv)
        lo = _sphere(n + '_lidlo', (0, 0, 0), (0.145 * E, 0.115 * E, 0.165 * E), M['skin'], piv)
        for lid, sd in ((up, 1), (lo, -1)):
            bm = bmesh.new(); bm.from_mesh(lid.data)
            bmesh.ops.delete(bm, geom=[v for v in bm.verts if v.co.z * sd < -1e-4], context='VERTS')
            bm.to_mesh(lid.data); bm.free()
        bp = _empty(n + '_browp', (0.2 * side * H, -0.45 * H, 0.84 * H), head)
        bw = _sphere(n + '_brow', (0, 0, 0), (0.11 * H, 0.03, 0.025 * H), M['hair'], bp)
        eyes.append(piv); ups.append(up); los.append(lo); irs.append(ir); brows.append(bp)
    # hair
    st = S.get('style')
    if st == 'bald':   # a horseshoe of hair round the back and sides, and a shine on top
        hr = _blob(n + '_hair', [((0, 0.2 * H, 0.5 * H), (0.5 * H, 0.38 * H, 0.2 * H)),
                                 ((0.42 * H, -0.05, 0.6 * H), (0.12 * H, 0.25 * H, 0.15 * H)),
                                 ((-0.42 * H, -0.05, 0.6 * H), (0.12 * H, 0.25 * H, 0.15 * H))], M['hair'])
        hr.parent = head
    elif st == 'braids':
        hr = _blob(n + '_hair', [((0, 0.04, 0.68 * H), (0.55 * H, 0.53 * H, 0.5 * H)),
                                 ((0, -0.3 * H, 0.95 * H), (0.42 * H, 0.2 * H, 0.14 * H))], M['hair'])   # cap and fringe
        hr.parent = head
        rib = mat(n + '_ribbon', hexc(S['ribbon']), rough=0.4, sheen=0.4)
        for side in (1, -1):
            bd = _blob(n + '_braid', [((0.42 * side * H, 0.15, 0.15 * H), (0.1, 0.1, 0.14)),
                                      ((0.45 * side * H, 0.12, -0.08 * H), (0.09, 0.09, 0.13)),
                                      ((0.47 * side * H, 0.1, -0.3 * H), (0.08, 0.08, 0.12))], M['hair'])
            bd.parent = head
            _sphere(n + '_ribbon', (0.47 * side * H, 0.1, -0.44 * H), (0.1, 0.05, 0.06), rib, head)
    elif st == 'bun':
        hr = _blob(n + '_hair', [((0, 0.05, 0.66 * H), (0.55 * H, 0.53 * H, 0.5 * H)),
                                 ((0, 0.45 * H, 0.75 * H), (0.22 * H, 0.2 * H, 0.2 * H))], M['hair'])
        hr.parent = head
    if S.get('mustache'):
        for side in (1, -1):
            ms = _sphere(n + '_must', (0.1 * side * H, -0.5 * H, 0.33 * H), (0.13 * H, 0.05, 0.05 * H), M['hair'], head)
            ms.rotation_euler = (0, R(-14 * side), 0)
    if S.get('bindi'):
        _sphere(n + '_bindi', (0, -0.52 * H, 0.82 * H), (0.03, 0.01, 0.03), mat(n + '_bindic', (0.6, 0.02, 0.04), rough=0.3, coat=0.5), head)
    if S.get('glasses'):
        gold = mat(n + '_frame', (0.7, 0.55, 0.3), rough=0.25); gold.node_tree.nodes['Principled BSDF'].inputs['Metallic'].default_value = 1
        for side in (1, -1):
            bpy.ops.mesh.primitive_torus_add(major_radius=0.13 * H, minor_radius=0.012, location=(0, 0, 0))
            t = bpy.context.object; t.rotation_euler = (R(90), 0, 0); t.data.materials.append(gold); t.parent = head
            t.location = (0.2 * side * H, -0.55 * H, 0.62 * H); t.select_set(False)
    # arms: shoulder pivot -> upper arm (sleeve) -> elbow pivot -> forearm + mitten hand
    arms = []
    sw = (0.62 + 0.08 * belly) if not kid else 0.5
    for side in (1, -1):
        sp = _empty(f'{n}_sh{side}', (sw * side, -0.04, 1.04 if not kid else 0.92), spine)
        up_m = M['top'] if not S.get('saree') else M['top']
        k_ = 1.0 if kid else 1.15
        ua = _blob(f'{n}_uarm{side}', [((0, 0, -0.08), (0.16 * k_, 0.16 * k_, 0.15)), ((0, 0, -0.26), (0.14 * k_, 0.14 * k_, 0.16))], up_m)   # sleeve
        ua.parent = sp
        aw = 1.0 if kid else 1.22
        sk = _blob(f'{n}_uarmskin{side}', [((0, 0, -0.45), (0.115 * aw, 0.115 * aw, 0.22))], M['skin']); sk.parent = sp
        el = _empty(f'{n}_el{side}', (0, 0, -0.62), sp)
        fa = _blob(f'{n}_farm{side}', [((0, 0, -0.04), (0.11 * aw, 0.11 * aw, 0.11)), ((0, 0, -0.26), (0.1 * aw, 0.1 * aw, 0.24))], M['skin']); fa.parent = el
        hand = _blob(f'{n}_hand{side}', [((0, -0.01, -0.58), (0.14 * aw, 0.09 * aw, 0.16 * aw)), ((-0.1 * side, -0.07, -0.52), (0.05, 0.05, 0.09))], M['skin'])
        hand.parent = el
        arms.append((sp, el))
    rig = dict(S=S, root=root, spine=spine, neck=neck, head=head, eyes=eyes, ups=ups, los=los, irs=irs, brows=brows,
               mouth=mouth, teeth=teeth, arms=arms, legs=legs, H=H)
    if S.get('book'):   # Tara's LAB BOOK in her left hand
        bk = mat(n + '_book', (0.08, 0.25, 0.55), rough=0.5)
        bpy.ops.mesh.primitive_cube_add(size=1, location=(0, 0, 0)); b = bpy.context.object
        b.scale = (0.3, 0.05, 0.4); b.data.materials.append(bk); b.parent = arms[1][1]; b.location = (0.05, -0.1, -0.5)
        bv = b.modifiers.new('bev', 'BEVEL'); bv.width = 0.02; bv.segments = 3; b.select_set(False)
        rig['book'] = b
    return rig


ARMS = {   # (raise sideways, swing forward, elbow bend forward, elbow bend inward) in degrees, for (screen-right, screen-left) arm
    'down': ((9, 0, 8, 0), (9, 0, 8, 0)), 'hips': ((42, -5, 0, -105), (42, -5, 0, -105)),
    'point': ((10, 0, 8, 0), (20, 80, 5, 0)), 'up': ((150, 10, 20, 0), (150, 10, 20, 0)),
    'shrug': ((30, 15, 70, -20), (30, 15, 70, -20)), 'book': ((10, 0, 8, 0), (12, 30, 80, 20)),
    'cheer': ((140, 0, 30, 0), (140, 0, 30, 0)), 'wave': ((10, 0, 8, 0), (125, 15, 55, 0)),
    'give': ((12, 60, 25, 0), (12, 60, 25, 0)), 'pray': ((18, 35, 95, 40), (18, 35, 95, 40)),
    'chin': ((10, 0, 8, 0), (12, 40, 125, 25)),
}


def pose(rig, turn=0.0, tilt=0.0, nod=0.0, look=(0, 0), blink=0.0, lid=0.15, mouth=0.0, smile=0.4, brows=0.0,
         arms='down', lean=0.0, walk=0.0):
    """brows -1 angry..1 surprised; walk = phase in cycles (0 = standing)."""
    rig['neck'].rotation_euler = Euler((R(-12 * nod + 6 * rig['S'].get('hunch', 0) * 10), R(12 * tilt), R(-30 * turn)))
    rig['spine'].rotation_euler = (R(-6 * lean), 0, R(-6 * turn))
    f = min(max(max(blink, lid), 0), 1); g = min(0.05 + 0.25 * max(smile, 0) + 0.3 * blink, 1)
    for up, lo, ir in zip(rig['ups'], rig['los'], rig['irs']):
        up.rotation_euler = (-math.asin(1 - 2 * f), 0, 0); lo.rotation_euler = (math.asin(1 - 2 * g), 0, 0)
        ir.location = (0.03 * look[0], 0, 0.03 * look[1])
    H = rig['H']
    for k, bp in enumerate(rig['brows']):
        side = 1 if k == 0 else -1
        bp.location = (0.2 * side * H, -0.45 * H, (0.84 + 0.06 * brows) * H)
        bp.rotation_euler = (0, R(12 * side * min(brows, 0)), 0)
    rig['mouth'].scale = ((0.11 + 0.05 * max(smile, 0)) * H, 0.04, (0.02 + 0.09 * mouth) * H)
    rig['mouth'].location = (0, -0.46 * H, (0.24 - 0.04 * mouth) * H)
    rig['teeth'].hide_render = mouth < 0.25
    a = ARMS[arms] if isinstance(arms, str) else arms
    for (sp, el), (raise_, fwd, bend, inward), side in zip(rig['arms'], a, (1, -1)):
        raise_ += 9 * rig['S'].get('belly', 0) * (1 if raise_ < 60 else 0)   # arms clear a round belly
        sp.rotation_euler = Euler((R(-fwd), R(-raise_ * side), 0), 'XYZ')
        el.rotation_euler = Euler((R(-bend), R(-inward * side), 0), 'XYZ')
    for k, hp in enumerate(rig['legs']):
        ph = math.sin(2 * math.pi * walk + k * math.pi) if walk else 0
        hp.rotation_euler = (R(25 * ph), 0, 0)
    rig['root'].location.z = 0.06 * abs(math.sin(2 * math.pi * walk)) if walk else 0


if __name__ == '__main__':
    bpy.ops.wm.read_factory_settings(use_empty=True)
    t = build(TARA, -2.4); p = build(PAPPU, 0.0); d = build(DADI, 2.5)
    pose(t, turn=-0.2, look=(0.5, 0.2), smile=0.6, arms='book', brows=0.5, tilt=0.15)
    pose(p, turn=0.1, smile=-0.2, arms='point', brows=-0.6, mouth=0.5, look=(-0.3, 0))
    pose(d, turn=0.25, smile=0.7, arms='pray', lid=0.3, look=(-0.4, 0), tilt=-0.1)
    cam = stage()
    for o in bpy.data.objects:
        if o.type == 'LIGHT':
            o.data.size *= 3; o.data.energy *= 1.6
            o.rotation_euler = (Vector((0, 0, 1.6)) - o.location).to_track_quat('-Z', 'Y').to_euler()
    sc = bpy.context.scene
    shots = [('lineup', 1080, 960, (0, -10.5, 2.4), (0, 0, 1.6), 40),
             ('tara', 540, 960, (-2.0, -4.2, 2.1), (-2.4, 0, 1.7), 55),
             ('pappu', 540, 960, (0.5, -4.6, 2.8), (0, 0, 2.3), 55),
             ('dadi', 540, 960, (2.2, -4.4, 2.5), (2.5, 0, 2.0), 55)]
    for name, w, h, cl, ct, lens in shots:
        sc.render.resolution_x, sc.render.resolution_y = w, h
        frame_cam(cam, cl, ct, lens=lens, fstop=4)
        sc.render.filepath = f'/home/claude/wos/p3d/people_{name}.png'
        t0 = time.time(); bpy.ops.render.render(write_still=True); print(name, 'render s', round(time.time() - t0, 1))
