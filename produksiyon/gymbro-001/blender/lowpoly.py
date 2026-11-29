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


def bro(name, c, scale=1.0):
    """Build a low-poly bodybuilder. c = colour dict. Returns dict of pivots.

    Pivots: root, hips, chest, neck, head, sh_L/sh_R (shoulders), el_L/el_R (elbows),
    hip_L/hip_R, kn_L/kn_R. Height ~1.85 * scale. Faces -Y (towards a camera at -Y).
    """
    P = {}
    root = empty(name, (0, 0, 0))
    root.scale = (scale, scale, scale)
    P['root'] = root
    hips = empty(name + '_hips', (0, 0, 0.95), root)
    P['hips'] = hips
    box(name + '_shorts', (0.40, 0.26, 0.24), (0, 0, -0.04), c['shorts'], hips)
    box(name + '_belt', (0.42, 0.28, 0.08), (0, 0, 0.10), c['belt'], hips)
    chest = empty(name + '_chest', (0, 0, 0.14), hips)
    P['chest'] = chest
    # V-taper torso: narrow waist, wide lats/chest
    box(name + '_abs', (0.36, 0.23, 0.28), (0, 0, 0.13), c['top'], chest, taper=(1.35, 1.1))
    box(name + '_torso', (0.62, 0.30, 0.34), (0, 0, 0.43), c['top'], chest, taper=(1.12, 1.0))
    box(name + '_pecs', (0.50, 0.06, 0.16), (0, -0.16, 0.50), c['top_dark'], chest)
    box(name + '_traps', (0.36, 0.22, 0.10), (0, 0.02, 0.64), c['skin'], chest, taper=(0.6, 0.8))
    neck = empty(name + '_neck', (0, 0, 0.66), chest)
    P['neck'] = neck
    box(name + '_neckm', (0.16, 0.16, 0.10), (0, 0, 0.04), c['skin'], neck)
    head = empty(name + '_head', (0, 0, 0.09), neck)
    P['head'] = head
    box(name + '_skull', (0.25, 0.27, 0.29), (0, 0, 0.13), c['skin'], head, taper=(0.92, 0.95))
    box(name + '_jaw', (0.20, 0.20, 0.07), (0, -0.01, 0.01), c['skin_dark'], head)
    box(name + '_band', (0.235, 0.255, 0.06), (0, 0, 0.21), c['band'], head)
    box(name + '_bandtail', (0.05, 0.10, 0.10), (0.06, 0.15, 0.18), c['band'], head)
    box(name + '_hair', (0.21, 0.23, 0.05), (0, 0.01, 0.265), c['hair'], head)
    box(name + '_shades', (0.21, 0.03, 0.045), (0, -0.125, 0.15), c['shades'], head)
    box(name + '_goatee', (0.06, 0.03, 0.06), (0, -0.115, 0.01), c['hair'], head)
    for side, sx in (('L', 1), ('R', -1)):
        sh = empty(f'{name}_sh_{side}', (0.38 * sx, 0, 0.56), chest)
        P['sh_' + side] = sh
        box(f'{name}_delt_{side}', (0.20, 0.22, 0.18), (0.02 * sx, 0, 0.0), c['skin'], sh)
        box(f'{name}_upper_{side}', (0.17, 0.17, 0.32), (0.03 * sx, 0, -0.20), c['skin'], sh, taper=(1.15, 1.15))
        el = empty(f'{name}_el_{side}', (0.03 * sx, 0, -0.37), sh)
        P['el_' + side] = el
        box(f'{name}_fore_{side}', (0.13, 0.13, 0.30), (0, 0, -0.15), c['skin'], el, taper=(1.2, 1.2))
        box(f'{name}_wrist_{side}', (0.135, 0.135, 0.06), (0, 0, -0.27), c['band'], el)
        box(f'{name}_hand_{side}', (0.10, 0.10, 0.11), (0, 0, -0.35), c['skin_dark'], el)
        hp = empty(f'{name}_hip_{side}', (0.12 * sx, 0, -0.10), hips)
        P['hip_' + side] = hp
        box(f'{name}_thigh_{side}', (0.18, 0.20, 0.42), (0, 0, -0.22), c['skin'], hp, taper=(1.15, 1.1))
        kn = empty(f'{name}_kn_{side}', (0, 0, -0.44), hp)
        P['kn_' + side] = kn
        box(f'{name}_shin_{side}', (0.13, 0.15, 0.36), (0, 0, -0.18), c['skin'], kn)
        box(f'{name}_sock_{side}', (0.135, 0.155, 0.08), (0, 0, -0.33), c['sock'], kn)
        box(f'{name}_shoe_{side}', (0.15, 0.26, 0.09), (0, -0.04, -0.41), c['shoe'], kn)
    return P


GYMBRO_2004 = {
    'skin': '#C98A5E', 'skin_dark': '#A86E46', 'top': '#B3261E', 'top_dark': '#8E1C16',
    'shorts': '#1E3A8A', 'belt': '#3B2A1A', 'band': '#F2F2F2', 'hair': '#2A1A10',
    'shades': '#101418', 'sock': '#F5F5F5', 'shoe': '#E8E8E8',
}
