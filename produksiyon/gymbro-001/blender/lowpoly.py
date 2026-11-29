"""Low-poly PS2-era building blocks for the Gym Bro series (Blender bpy, headless).

Everything is built from boxes and low-segment cylinders with flat colours,
rendered with Workbench (fast, deterministic, no GPU). Characters are
hierarchies of empties (pivots) so limbs can be keyframed by rotation.
"""
import math
import bpy
from mathutils import Vector

FPS = 24


def reset(res=(270, 480)):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    _mats.clear()
    s = bpy.context.scene
    s.render.engine = 'BLENDER_WORKBENCH'
    s.render.resolution_x, s.render.resolution_y = res
    s.render.fps = FPS
    sh = s.display.shading
    sh.light = 'STUDIO'
    sh.color_type = 'MATERIAL'
    sh.show_shadows = True
    sh.shadow_intensity = 0.35
    sh.show_cavity = False
    sh.show_object_outline = False
    sh.show_specular_highlight = False
    s.display.light_direction = (0.45, -0.35, 0.82)
    s.render.film_transparent = False
    s.view_settings.view_transform = 'Standard'
    s.world = bpy.data.worlds.new('w')
    sh.background_type = 'VIEWPORT'
    sh.background_color = (0.08, 0.08, 0.1)
    return s


_mats = {}


def mat(hexcol):
    if hexcol in _mats:
        return _mats[hexcol]
    h = hexcol.lstrip('#')
    rgb = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    m = bpy.data.materials.new(hexcol)
    m.diffuse_color = (*rgb, 1)
    m.roughness = 1.0
    _mats[hexcol] = m
    return m


def empty(name, loc=(0, 0, 0), parent=None):
    e = bpy.data.objects.new(name, None)
    bpy.context.scene.collection.objects.link(e)
    e.parent = parent
    e.location = loc
    e.empty_display_size = 0.05
    return e


def _finish(o, color, parent, name):
    o.name = name
    o.data.materials.append(mat(color))
    for p in o.data.polygons:
        p.use_smooth = False
    if parent:
        o.parent = parent
    return o


def box(name, size, loc, color, parent=None, taper=None):
    """Box of size (x,y,z) centred at loc (local to parent). taper=(sx,sy) scales the top face."""
    bpy.ops.mesh.primitive_cube_add(size=1)
    o = bpy.context.active_object
    for v in o.data.vertices:
        v.co.x *= size[0]
        v.co.y *= size[1]
        v.co.z *= size[2]
        if taper and v.co.z > 0:
            v.co.x *= taper[0]
            v.co.y *= taper[1]
    o.location = loc
    return _finish(o, color, parent, name)


def cyl(name, r, depth, loc, color, parent=None, verts=6, rot=(0, 0, 0), r2=None):
    if r2 is None:
        bpy.ops.mesh.primitive_cylinder_add(vertices=verts, radius=r, depth=depth)
    else:
        bpy.ops.mesh.primitive_cone_add(vertices=verts, radius1=r, radius2=r2, depth=depth)
    o = bpy.context.active_object
    o.location = loc
    o.rotation_euler = rot
    return _finish(o, color, parent, name)


def text(name, body, loc, size, color, parent=None, rot=(math.radians(90), 0, 0), align='CENTER', extrude=0.0):
    cu = bpy.data.curves.new(name, 'FONT')
    cu.body = body
    cu.size = size
    cu.align_x = align
    cu.extrude = extrude
    o = bpy.data.objects.new(name, cu)
    bpy.context.scene.collection.objects.link(o)
    o.location = loc
    o.rotation_euler = rot
    o.data.materials.append(mat(color))
    o.parent = parent
    return o


def camera(name='cam', lens=28):
    c = bpy.data.objects.new(name, bpy.data.cameras.new(name))
    bpy.context.scene.collection.objects.link(c)
    c.data.lens = lens
    c.data.clip_end = 200
    bpy.context.scene.camera = c
    return c


def look_at(obj, target):
    d = Vector(target) - obj.location
    obj.rotation_euler = d.to_track_quat('-Z', 'Y').to_euler()


def key(obj, frame, **props):
    """key(obj, 12, location=(..), rotation_euler=(..)) — sets and keyframes."""
    for k, v in props.items():
        setattr(obj, k, v)
        obj.keyframe_insert(k, frame=frame)


def constant_interp(obj):
    """PS2 cutscene 'stepped' feel for an object's animation."""
    ad = obj.animation_data
    if ad and ad.action:
        for fc in _fcurves(ad.action):
            for kp in fc.keyframe_points:
                kp.interpolation = 'CONSTANT'


def _fcurves(action):
    fcs = getattr(action, 'fcurves', None)
    if fcs is not None:
        return list(fcs)
    out = []
    for layer in action.layers:
        for strip in layer.strips:
            for cb in strip.channelbags:
                out.extend(cb.fcurves)
    return out


def _limbs(name, P, c, chest, hips, arm_w=0.17, fore_w=0.13, leg_w=0.18, sh_x=0.38, sh_z=0.56,
           wrist=None, glove=None, shorts_len=None, sock_stripe=None):
    for side, sx in (('L', 1), ('R', -1)):
        sh = empty(f'{name}_sh_{side}', (sh_x * sx, 0, sh_z), chest)
        P['sh_' + side] = sh
        box(f'{name}_delt_{side}', (arm_w + 0.03, arm_w + 0.05, 0.18), (0.02 * sx, 0, 0.0), c['arm'], sh)
        box(f'{name}_upper_{side}', (arm_w, arm_w, 0.32), (0.03 * sx, 0, -0.20), c['arm'], sh, taper=(1.15, 1.15))
        el = empty(f'{name}_el_{side}', (0.03 * sx, 0, -0.37), sh)
        P['el_' + side] = el
        box(f'{name}_fore_{side}', (fore_w, fore_w, 0.30), (0, 0, -0.15), c['skin'], el, taper=(1.2, 1.2))
        if wrist:
            box(f'{name}_wrist_{side}', (fore_w + 0.01, fore_w + 0.01, 0.07), (0, 0, -0.26), wrist, el)
        box(f'{name}_hand_{side}', (fore_w - 0.03, fore_w - 0.03, 0.11), (0, 0, -0.35), glove or c['skin_dark'], el)
        hp = empty(f'{name}_hip_{side}', (0.12 * sx, 0, -0.10), hips)
        P['hip_' + side] = hp
        box(f'{name}_thigh_{side}', (leg_w, leg_w + 0.02, 0.42), (0, 0, -0.22), c['skin'], hp, taper=(1.15, 1.1))
        if shorts_len:
            box(f'{name}_shortleg_{side}', (leg_w + 0.04, leg_w + 0.06, shorts_len), (0, 0, -shorts_len / 2 + 0.02), c['shorts'], hp)
            if c.get('stripe'):
                box(f'{name}_shortstripe_{side}', (0.012, leg_w + 0.065, shorts_len), (sx * (leg_w / 2 + 0.021), 0, -shorts_len / 2 + 0.02), c['stripe'], hp)
        kn = empty(f'{name}_kn_{side}', (0, 0, -0.44), hp)
        P['kn_' + side] = kn
        box(f'{name}_shin_{side}', (leg_w - 0.05, leg_w - 0.03, 0.36), (0, 0, -0.18), c['skin_leg'], kn)
        box(f'{name}_sock_{side}', (leg_w - 0.045, leg_w - 0.025, 0.09), (0, 0, -0.33), c['sock'], kn)
        if sock_stripe:
            box(f'{name}_sockstripe_{side}', (leg_w - 0.04, leg_w - 0.02, 0.018), (0, 0, -0.30), sock_stripe, kn)
        box(f'{name}_shoe_{side}', (leg_w - 0.03, 0.27, 0.10), (0, -0.04, -0.41), c['shoe'], kn)
        if c.get('shoe_line'):
            box(f'{name}_shoeline_{side}', (leg_w - 0.025, 0.2, 0.015), (0, -0.04, -0.40), c['shoe_line'], kn)


FACES = ('N', 'S', 'A', 'X', 'SMILE')


def _face(name, P, head, eye='#14110F', mouth='#5A2E22', brow='#2A1B12', z=0.13, front=-0.136):
    """Face as separate box sets per expression; switch with set_face()."""
    P['faces'] = {}
    for f in FACES:
        g = empty(f'{name}_face_{f}', (0, 0, 0), head)
        P['faces'][f] = g
        ey, ew = (0.03, 0.022) if f in ('A', 'X') else (0.018, 0.03)
        for sx in (1, -1):
            box(f'{name}_{f}_eye{sx}', (ew, 0.01, ey), (0.055 * sx, front, z + 0.03), eye, g)
            bz = z + 0.07 + (0.02 if f in ('A', 'X') else 0) - (0.012 if f == 'S' else 0)
            tilt = math.radians(-14 * sx) if f == 'S' else 0
            b = box(f'{name}_{f}_brow{sx}', (0.07, 0.012, 0.022), (0.055 * sx, front - 0.003, bz), brow, g)
            b.rotation_euler = (0, tilt, 0)
        if f == 'A':
            box(f'{name}_{f}_mouth', (0.03, 0.01, 0.03), (0, front, z - 0.07), mouth, g)
        elif f == 'X':
            box(f'{name}_{f}_mouth', (0.045, 0.01, 0.045), (0, front, z - 0.075), mouth, g)
        elif f == 'SMILE':
            box(f'{name}_{f}_mouth', (0.07, 0.01, 0.014), (0, front, z - 0.065), mouth, g)
            for sx in (1, -1):
                box(f'{name}_{f}_corner{sx}', (0.014, 0.01, 0.014), (0.04 * sx, front, z - 0.055), mouth, g)
        else:
            box(f'{name}_{f}_mouth', (0.06, 0.01, 0.012), (0, front, z - 0.07), mouth, g)
    return P


def set_face(P, expr, frame):
    for f, g in P['faces'].items():
        hidden = f != expr
        for ch in g.children:
            ch.hide_render = hidden
            ch.keyframe_insert('hide_render', frame=frame)


def slab(name='slab'):
    """Wade 'Slab' Corrigan — the 2004 save file. Bible: produksiyon/gymbro-001/konsept.txt §2."""
    c = SLAB
    P = {}
    root = empty(name, (0, 0, 0))
    P['root'] = root
    hips = empty(name + '_hips', (0, 0, 0.95), root)
    P['hips'] = hips
    box(name + '_shorts', (0.42, 0.27, 0.24), (0, 0, -0.04), c['shorts'], hips)
    box(name + '_belt', (0.44, 0.29, 0.12), (0, 0, 0.12), c['belt'], hips)
    box(name + '_buckle', (0.10, 0.02, 0.08), (0, -0.15, 0.12), c['buckle'], hips)
    chest = empty(name + '_chest', (0, 0, 0.14), hips)
    P['chest'] = chest
    box(name + '_abs', (0.36, 0.23, 0.28), (0, 0, 0.13), c['top'], chest, taper=(1.35, 1.1))
    box(name + '_torso', (0.64, 0.31, 0.34), (0, 0, 0.43), c['top'], chest, taper=(1.12, 1.0))
    for sx in (1, -1):
        box(name + f'_tstripe{sx}', (0.035, 0.32, 0.60), (0.12 * sx, -0.001, 0.30), c['top_stripe'], chest)
    box(name + '_traps', (0.40, 0.24, 0.12), (0, 0.02, 0.64), c['skin'], chest, taper=(0.6, 0.8))
    neck = empty(name + '_neck', (0, 0, 0.68), chest)
    P['neck'] = neck
    box(name + '_neckm', (0.19, 0.18, 0.10), (0, 0, 0.03), c['skin'], neck)
    head = empty(name + '_head', (0, 0, 0.07), neck)
    P['head'] = head
    box(name + '_skull', (0.25, 0.27, 0.29), (0, 0, 0.13), c['skin'], head, taper=(0.92, 0.95))
    box(name + '_jaw', (0.23, 0.23, 0.08), (0, -0.005, 0.0), c['skin'], head)
    box(name + '_band', (0.26, 0.28, 0.065), (0, 0, 0.215), c['band'], head)
    for i, (dx, dz) in enumerate(((-0.08, 0.2), (0.0, 0.225), (0.08, 0.205))):
        box(name + f'_dot{i}', (0.025, 0.005, 0.02), (dx, -0.141, dz), c['band_dot'], head)
    box(name + '_knot', (0.08, 0.06, 0.06), (0, 0.15, 0.21), c['band'], head)
    box(name + '_tail', (0.05, 0.03, 0.13), (0.03, 0.17, 0.13), c['band'], head)
    for i, (dx, dy) in enumerate(((-0.08, -0.06), (0, -0.07), (0.08, -0.06), (-0.06, 0.05), (0.03, 0.06), (0.09, 0.03))):
        cyl(name + f'_spike{i}', 0.04, 0.09, (dx, dy, 0.29), c['hair'], head, verts=4, r2=0.0)
        cyl(name + f'_tip{i}', 0.016, 0.035, (dx, dy, 0.325), c['hair_tip'], head, verts=4, r2=0.0)
    box(name + '_soul', (0.03, 0.012, 0.03), (0, -0.137, 0.02), c['hair'], head)
    _face(name, P, head)
    _limbs(name, P, c, chest, hips, arm_w=0.19, fore_w=0.14, leg_w=0.19, sh_x=0.40,
           wrist=c['wrap'], glove=c['glove'], shorts_len=0.36, sock_stripe=c['sock_stripe'])
    return P


def npc(name, c, build=0.8):
    """Thin modern gym-goer from the same parts; build<1 = slimmer."""
    P = {}
    root = empty(name, (0, 0, 0))
    P['root'] = root
    hips = empty(name + '_hips', (0, 0, 0.95), root)
    P['hips'] = hips
    box(name + '_shorts', (0.36, 0.24, 0.22), (0, 0, -0.04), c['shorts'], hips)
    chest = empty(name + '_chest', (0, 0, 0.10), hips)
    P['chest'] = chest
    box(name + '_torso', (0.42 * build + 0.06, 0.24, 0.62), (0, 0, 0.30), c['top'], chest, taper=(1.05, 1.0))
    if c.get('hood'):
        box(name + '_hood', (0.30, 0.16, 0.18), (0, 0.15, 0.62), c['top'], chest)
    neck = empty(name + '_neck', (0, 0, 0.62), chest)
    P['neck'] = neck
    box(name + '_neckm', (0.12, 0.12, 0.10), (0, 0, 0.03), c['skin'], neck)
    head = empty(name + '_head', (0, 0, 0.07), neck)
    P['head'] = head
    box(name + '_skull', (0.23, 0.25, 0.28), (0, 0, 0.13), c['skin'], head, taper=(0.92, 0.95))
    box(name + '_hair', (0.24, 0.26, 0.07), (0, 0.01, 0.27), c['hair'], head)
    if c.get('headphones'):
        for sx in (1, -1):
            box(name + f'_cup{sx}', (0.05, 0.10, 0.11), (0.14 * sx, 0, 0.13), c['headphones'], head)
        box(name + '_hpband', (0.30, 0.04, 0.04), (0, 0, 0.32), c['headphones'], head)
    _face(name, P, head)
    cc = dict(c)
    cc.setdefault('arm', c['top'] if c.get('sleeves') else c['skin'])
    _limbs(name, P, cc, chest, hips, arm_w=0.10 + 0.04 * build, fore_w=0.085 + 0.02 * build,
           leg_w=0.14, sh_x=0.25 + 0.06 * build, sh_z=0.56)
    return P


def phone(name, parent, loc=(0, -0.08, -0.36), glow='#D6EEFF'):
    g = empty(name, loc, parent)
    box(name + '_body', (0.09, 0.015, 0.17), (0, 0, 0), '#1A1A1A', g)
    box(name + '_screen', (0.08, 0.004, 0.155), (0, -0.009, 0), glow, g)
    box(name + '_screen_b', (0.08, 0.004, 0.155), (0, 0.009, 0), glow, g)
    return g


SLAB = {
    'skin': '#C98A5E', 'skin_leg': '#C98A5E', 'skin_dark': '#A86E46', 'arm': '#C98A5E',
    'top': '#E8C547', 'top_stripe': '#111111', 'shorts': '#1B1B1F', 'stripe': '#F2F2EC',
    'belt': '#6B3F1F', 'buckle': '#C9A227', 'band': '#1F3FA8', 'band_dot': '#F2F2EC',
    'hair': '#2A1B12', 'hair_tip': '#E6D7A3', 'sock': '#F5F5F5', 'sock_stripe': '#1F3FA8',
    'shoe': '#D9D9D9', 'shoe_line': '#14213D', 'wrap': '#C1121F', 'glove': '#111111',
}
BUD = {'skin': '#E0AC85', 'skin_leg': '#E0AC85', 'skin_dark': '#C68E68', 'top': '#2B2D42', 'shorts': '#2BD96B',
       'hair': '#D8C08A', 'sock': '#FFFFFF', 'shoe': '#F4F4F4', 'headphones': '#F4F4F4'}
SCROLL = {'skin': '#8D5A3B', 'skin_leg': '#1F2933', 'skin_dark': '#74482F', 'top': '#6B7280', 'shorts': '#1F2933',
          'hair': '#1A1A1A', 'sock': '#222222', 'shoe': '#E5E7EB', 'hood': True, 'sleeves': True}
YOU = {'skin': '#D9A07A', 'skin_leg': '#5B7DB1', 'skin_dark': '#BF8762', 'top': '#8D99AE', 'shorts': '#3A3F4B',
       'hair': '#3B2B20', 'sock': '#F5F5F5', 'shoe': '#E5E7EB', 'sleeves': True}
CROWD = [
    {'skin': c1, 'skin_leg': c1, 'skin_dark': c1, 'top': t, 'shorts': sh, 'hair': h, 'sock': '#EEEEEE', 'shoe': '#DDDDDD',
     'sleeves': sl, 'hood': hd}
    for c1, t, sh, h, sl, hd in [
        ('#E0AC85', '#111827', '#374151', '#1A1A1A', True, False), ('#8D5A3B', '#F472B6', '#111827', '#1A1A1A', False, False),
        ('#C68E68', '#0EA5E9', '#1F2937', '#3B2B20', False, False), ('#F1C9A5', '#E5E7EB', '#6B7280', '#D8C08A', True, True),
        ('#5C3A24', '#84CC16', '#111827', '#111111', False, False), ('#D9A07A', '#7C3AED', '#E5E7EB', '#4A3020', True, False),
        ('#E0AC85', '#F97316', '#1F2937', '#2A1B12', False, False), ('#A86E46', '#334155', '#94A3B8', '#111111', True, True),
    ]
]
