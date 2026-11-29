"""Render all 3D shots of 'Need a Spot?' (EP.1) with Blender Workbench, headless.

Usage: python3 shots.py OUTDIR [--preview] [S01 S02 ...]
Writes OUTDIR/<shot>/0001.png ... at 360x640, 15 fps (PS2 stepped motion).
Timeline v2 (after 2 blind table reads): S07 cut, S03 shortened, total 31.5 s.
"""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bpy  # noqa: E402
import lowpoly as L  # noqa: E402

FPS = 15
RES = (360, 640)
R = math.radians

# shot: (start, duration)
TIMELINE = {
    'S01': (0.0, 2.0), 'S02': (2.0, 2.5), 'S03': (4.5, 1.5), 'S04A': (6.0, 1.0), 'S04B': (7.0, 1.5),
    'S05': (8.5, 3.0), 'S06': (11.5, 3.0), 'S08': (14.5, 3.5), 'S09B': (19.3, 2.4),
    'S10': (21.7, 3.0), 'S11': (24.7, 3.0), 'S12': (27.7, 3.0), 'S13': (30.7, 2.5),
}
# S09A (18.0-19.3) is a pure UI phone insert, made in post.


def nframes(shot):
    return round(TIMELINE[shot][1] * FPS)


def scene(bg='#14161C'):
    s = L.reset(RES)
    s.render.fps = FPS
    h = bg.lstrip('#')
    s.display.shading.background_color = tuple(int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))
    return s


# ---------- props ----------
def plate(name, loc, r=0.22, color='#1C1C1C', rot=(R(90), 0, 0), parent=None):
    return L.cyl(name, r, 0.05, loc, color, parent, verts=8, rot=rot)


def dumbbell(name, parent, loc=(0, 0, -0.36), w=0.06):
    g = L.empty(name, loc, parent)
    L.cyl(name + '_bar', 0.018, 0.22, (0, 0, 0), '#9CA3AF', g, verts=6, rot=(0, R(90), 0))
    for sx in (1, -1):
        L.cyl(f'{name}_w{sx}', w, 0.05, (0.08 * sx, 0, 0), '#2563EB', g, verts=6, rot=(0, R(90), 0))
    return g


def barbell(name, loc, plates=True):
    g = L.empty(name, loc)
    L.cyl(name + '_bar', 0.02, 2.0, (0, 0, 0), '#A1A1AA', g, verts=6, rot=(0, R(90), 0))
    if plates:
        for sx in (1, -1):
            L.cyl(f'{name}_p{sx}', 0.22, 0.06, (0.8 * sx, 0, 0), '#1C1C1C', g, verts=8, rot=(0, R(90), 0))
    return g


def rack(name, loc):
    g = L.empty(name, loc)
    for sx in (1, -1):
        for sy in (1, -1):
            L.box(f'{name}_post{sx}{sy}', (0.07, 0.07, 2.2), (0.6 * sx, 0.5 * sy, 1.1), '#3F3F46', g)
    L.box(name + '_top', (1.3, 1.07, 0.06), (0, 0, 2.2), '#3F3F46', g)
    for sx in (1, -1):
        L.box(f'{name}_hook{sx}', (0.1, 0.12, 0.05), (0.6 * sx, -0.55, 1.35), '#E11D48', g)
    return g


def bench(name, loc, rot=0):
    g = L.empty(name, loc)
    g.rotation_euler = (0, 0, rot)
    L.box(name + '_pad', (0.35, 1.2, 0.1), (0, 0, 0.45), '#111827', g)
    for sy in (0.45, -0.45):
        L.box(f'{name}_leg{sy}', (0.3, 0.08, 0.4), (0, sy, 0.2), '#52525B', g)
    return g


def plate_tree(name, loc):
    g = L.empty(name, loc)
    L.box(name + '_base', (0.5, 0.5, 0.05), (0, 0, 0.025), '#3F3F46', g)
    L.box(name + '_pole', (0.06, 0.06, 1.1), (0, 0, 0.55), '#3F3F46', g)
    for i, z in enumerate((0.4, 0.75)):
        L.cyl(f'{name}_peg{i}', 0.025, 0.25, (0, -0.12, z), '#71717A', g, verts=6, rot=(R(90), 0, 0))
    return g


def gym():
    """Generic 2026 gym (no business name; v1 name dropped after Bekçi found real gyms with similar names). Back wall mirror at y=+4, door at y=-6."""
    L.box('floor', (16, 16, 0.02), (0, 0, -0.01), '#2B2E34')
    for i in range(-7, 8):
        L.box(f'tile{i}', (0.02, 16, 0.021), (i, 0, -0.005), '#24272C')
    L.box('wall_back', (16, 0.2, 5), (0, 4.1, 2.5), '#3B4250')
    L.box('mirror', (9, 0.05, 2.2), (0, 3.98, 1.5), '#8FB8CC')
    L.box('neon', (12, 0.06, 0.08), (0, 3.95, 3.2), '#FF2E88')
    L.box('neon2', (12, 0.06, 0.05), (0, 3.95, 0.25), '#22D3EE')
    L.box('wall_L', (0.2, 16, 5), (-6, 0, 2.5), '#353B47')
    L.box('wall_R', (0.2, 16, 5), (6, 0, 2.5), '#353B47')
    for i, x in enumerate((-4.5, -1.5, 1.5, 4.5)):
        L.box(f'lamp{i}', (1.6, 0.25, 0.05), (x, 0, 4.2), '#F5F5F4')
    rack('rack1', (-4.0, 2.4, 0))
    barbell('bb1', (-4.0, 1.85, 1.38))
    rack('rack2', (4.0, 2.4, 0))
    barbell('bb2', (4.0, 1.85, 1.38))
    plate_tree('tree1', (-2.3, 3.2, 0))
    L.box('dbrack', (2.5, 0.5, 0.7), (2.0, 3.3, 0.35), '#3F3F46')
    for i in range(6):
        dumbbell(f'rackdb{i}', None, loc=(1.0 + i * 0.4, 3.2, 0.78))


def living_room():
    L.box('lr_floor', (10, 10, 0.02), (0, 0, -0.01), '#4A3B30')
    L.box('lr_rug', (3, 2.2, 0.025), (0, 0.6, 0.0), '#6B2737')
    L.box('lr_wall', (10, 0.2, 4), (0, 3.0, 2), '#4E5D52')
    L.box('lr_wallL', (0.2, 10, 4), (-4, 0, 2), '#465349')
    L.box('lr_tv_stand', (1.8, 0.45, 0.5), (0, 2.6, 0.25), '#2F2A26')
    L.box('lr_tv', (1.7, 0.08, 0.95), (0, 2.6, 1.05), '#0B0B0C')
    L.box('lr_win', (1.2, 0.05, 1.3), (-2.4, 2.88, 1.8), '#1E2A4A')
    L.box('lr_lamp_pole', (0.05, 0.05, 1.5), (2.3, 2.2, 0.75), '#2F2A26')
    L.box('lr_lamp', (0.4, 0.4, 0.35), (2.3, 2.2, 1.6), '#F2D49B', taper=(0.6, 0.6))
    L.box('lr_plant_pot', (0.3, 0.3, 0.35), (-2.6, 2.3, 0.17), '#9A3412')
    L.cyl('lr_plant', 0.3, 0.7, (-2.6, 2.3, 0.7), '#3F6212', verts=5, r2=0.05)
    g = L.empty('couch', (0, -0.4, 0))
    L.box('couch_seat', (2.2, 0.9, 0.42), (0, 0, 0.21), '#3F5E5A', g)
    L.box('couch_back', (2.2, 0.25, 0.55), (0, -0.4, 0.55), '#35504C', g)
    for sx in (1, -1):
        L.box(f'couch_arm{sx}', (0.25, 0.9, 0.62), (1.1 * sx, 0, 0.31), '#35504C', g)
    return g


# ---------- poses ----------
def pose_spotter(P):
    for sd, sx in (('L', 1), ('R', -1)):
        P['sh_' + sd].rotation_euler = (R(-70), R(-8 * sx), 0)
        P['el_' + sd].rotation_euler = (R(-25), 0, 0)


def pose_sit(P):
    P['hips'].location.z = 0.55
    for sd in ('L', 'R'):
        P['hip_' + sd].rotation_euler = (R(-85), 0, 0)
        P['kn_' + sd].rotation_euler = (R(85), 0, 0)


def pose_phone(P, name):
    """Both forearms up holding a phone, head down."""
    for sd, sx in (('L', 1), ('R', -1)):
        P['sh_' + sd].rotation_euler = (R(-20), R(10 * sx), 0)
        P['el_' + sd].rotation_euler = (R(-95), R(-25 * sx), 0)
    P['head'].rotation_euler = (R(28), 0, 0)
    L.phone(name + '_phone', P['el_R'], loc=(0.06, -0.05, -0.38))


def walk(P, f0, f1, step=4, amp=22, root_from=None, root_to=None):
    """Heavy Strut: stepped 2-pose walk + shoulder sway."""
    k = 0
    for f in range(f0, f1 + 1, step):
        s = 1 if k % 2 == 0 else -1
        L.key(P['hip_L'], f, rotation_euler=(R(amp * s), 0, 0))
        L.key(P['hip_R'], f, rotation_euler=(R(-amp * s), 0, 0))
        L.key(P['sh_L'], f, rotation_euler=(R(-10 * s), R(8), 0))
        L.key(P['sh_R'], f, rotation_euler=(R(10 * s), R(-8), 0))
        L.key(P['chest'], f, rotation_euler=(0, R(3 * s), 0))
        k += 1
    if root_from is not None:
        L.key(P['root'], f0, location=root_from)
        L.key(P['root'], f1, location=root_to)


def cam(loc, target, lens=28):
    c = L.camera(lens=lens)
    c.location = loc
    t = L.empty('cam_target', target)
    con = c.constraints.new('TRACK_TO')
    con.target = t
    con.track_axis = 'TRACK_NEGATIVE_Z'
    con.up_axis = 'UP_Y'
    c['_t'] = t.name
    return c


def cam_move(c, f0, f1, loc0, loc1, target0, target1):
    t = bpy.data.objects[c['_t']]
    L.key(c, f0, location=loc0)
    L.key(c, f1, location=loc1)
    L.key(t, f0, location=target0)
    L.key(t, f1, location=target1)


# ---------- shots ----------
def S01():
    scene('#0E1640')
    L.cyl('pedestal', 0.75, 0.2, (0, 0, 0.1), '#1B2A6B', verts=8)
    P = L.slab()
    pose_spotter(P)
    L.set_face(P, 'N', 1)
    n = nframes('S01')
    L.key(P['root'], 1, rotation_euler=(0, 0, R(-30)))
    L.key(P['root'], n, rotation_euler=(0, 0, R(330)))
    cam((0, -4.2, 1.6), (0, 0, 1.15), lens=50)


def S02():
    scene()
    gym()
    L.box('door_light', (1.6, 0.05, 2.6), (0, -6.0, 1.3), '#FFF7E0')
    L.box('door_frame', (1.9, 0.12, 2.8), (0, -5.95, 1.4), '#1F2937')
    L.box('door_light2', (1.6, 0.05, 2.6), (0, -5.88, 1.3), '#FFF7E0')
    P = L.slab()
    P['root'].rotation_euler = (0, 0, R(180))
    L.set_face(P, 'S', 1)
    n = nframes('S02')
    walk(P, 1, n, root_from=(0, -5.5, 0), root_to=(0, -4.3, 0))
    c = cam((0.35, -0.9, 0.25), (0, -4.6, 1.3), lens=24)
    cam_move(c, 1, n, (0.35, -2.0, 0.22), (0.3, -2.6, 0.28), (0, -5.3, 1.55), (0, -4.4, 1.45))


def S03():
    scene()
    gym()
    spots = [(-3.5, 0.5), (-2.4, 1.6), (-1.2, -0.2), (0.2, 1.2), (1.4, 0.2), (2.6, 1.5), (3.6, -0.3),
             (-4.6, -1.2), (-0.4, 2.3), (1.0, -1.4), (3.0, 2.6), (-2.8, -1.6), (4.6, 1.0), (-1.8, 2.8)]
    for i, (x, y) in enumerate(spots):
        Pn = L.npc(f'c{i}', L.CROWD[i % len(L.CROWD)], build=0.6 + 0.1 * (i % 3))
        Pn['root'].location = (x, y, 0)
        Pn['root'].rotation_euler = (0, 0, R((i * 47) % 120 - 60))
        if i % 4 == 1:
            pose_sit(Pn)
        pose_phone(Pn, f'c{i}')
        L.set_face(Pn, 'N', 1)
    n = nframes('S03')
    c = cam((-5, -5.5, 2.6), (0, 1, 1))
    cam_move(c, 1, n, (-3.5, -5.6, 2.6), (2.0, -5.6, 2.6), (-1.0, 1.0, 0.9), (1.5, 1.0, 0.9))


def S04A():
    scene()
    gym()
    plate('lost_plate', (0.35, -1.05, 0.03), r=0.24, color='#B91C1C', rot=(0, 0, 0))
    P = L.slab()
    P['root'].rotation_euler = (0, 0, R(90))
    n = nframes('S04A')
    walk(P, 1, 8, root_from=(-2.4, -1.1, 0), root_to=(-0.55, -1.1, 0))
    L.key(P['hip_L'], 9, rotation_euler=(0, 0, 0))
    L.key(P['hip_R'], 9, rotation_euler=(0, 0, 0))
    L.key(P['root'], n, location=(-0.55, -1.1, 0))
    L.set_face(P, 'S', 1)
    cam((1.6, -1.9, 0.18), (-0.3, -1.0, 0.15), lens=24)


def S04B():
    scene()
    gym()
    t = plate_tree('tree_front', (0.4, -0.2, 0))
    plate('racked', (0.4, -0.34, 0.4), r=0.24, color='#B91C1C')
    P = L.slab()
    n = nframes('S04B')
    walk(P, 1, n, root_from=(-0.6, -0.6, 0), root_to=(-1.0, 1.4, 0))
    P['root'].rotation_euler = (0, 0, R(180))
    L.set_face(P, 'N', 1)
    cam((1.9, -2.6, 0.6), (0.3, -0.2, 0.45), lens=30)
    return t


def _bud_curl(B, n, start=1, period=8):
    k = 0
    for f in range(start, n + 1, period // 2):
        up = k % 2 == 0
        L.key(B['el_R'], f, rotation_euler=(R(-120 if up else -15), 0, 0))
        k += 1


def S05():
    scene()
    gym()
    B = L.npc('bud', L.BUD, build=0.7)
    B['root'].location = (0.9, 2.6, 0)
    B['root'].rotation_euler = (0, 0, R(180))
    dumbbell('bud_db', B['el_R'], w=0.05)
    L.set_face(B, 'N', 1)
    n = nframes('S05')
    _bud_curl(B, n)
    P = L.slab()
    P['root'].rotation_euler = (0, 0, R(180))
    walk(P, 1, 12, root_from=(-2.2, 0.3, 0), root_to=(-0.7, 1.7, 0))
    L.key(P['root'], 13, location=(-0.7, 1.7, 0))
    pose_spotter(P)
    for sd in ('sh_L', 'sh_R', 'el_L', 'el_R'):
        P[sd].keyframe_insert('rotation_euler', frame=14)
    L.set_face(P, 'N', 1)
    cam((2.9, 0.4, 1.45), (0.2, 2.25, 1.2), lens=24)


def S06():
    scene()
    gym()
    B = L.npc('bud', L.BUD, build=0.7)
    B['root'].location = (0.0, 2.6, 0)
    B['root'].rotation_euler = (0, 0, R(180))
    dumbbell('bud_db', B['el_R'], w=0.05)
    L.set_face(B, 'X', 1)
    n = nframes('S06')
    _bud_curl(B, n, period=6)
    P = L.slab()
    P['root'].location = (-1.45, 1.85, 0)
    P['root'].rotation_euler = (0, 0, R(190))
    pose_spotter(P)
    L.set_face(P, 'S', 1)
    cam((1.6, 0.5, 1.7), (-0.55, 2.4, 1.3), lens=24)


def S08():
    scene()
    gym()
    bench('sb', (0.6, 1.6, 0), rot=R(90))
    S = L.npc('scroll', L.SCROLL, build=0.6)
    S['root'].location = (0.6, 1.65, 0)
    pose_sit(S)
    pose_phone(S, 'scroll')
    L.set_face(S, 'N', 1)
    n = nframes('S08')
    L.key(S['head'], 1, rotation_euler=(R(28), 0, 0))
    L.key(S['head'], 24, rotation_euler=(R(28), 0, 0))
    L.key(S['head'], 27, rotation_euler=(R(-5), 0, R(25)))
    P = L.slab()
    P['root'].location = (1.3, 2.4, 0)
    P['root'].rotation_euler = (0, 0, R(160))
    pose_spotter(P)
    L.set_face(P, 'N', 1)
    cam((-0.3, -1.4, 1.35), (0.8, 2.0, 1.05), lens=32)


def S09B():
    scene()
    gym()
    P = L.slab()
    P['root'].location = (0, 1.5, 0)
    L.set_face(P, 'A', 1)
    n = nframes('S09B')
    c = cam((0, 0.2, 1.8), (0, 1.5, 1.75), lens=40)
    cam_move(c, 1, n, (0, 0.2, 1.8), (0, 0.45, 1.82), (0, 1.5, 1.75), (0, 1.5, 1.78))


def _you_on_couch():
    Y = L.npc('you', L.YOU, build=0.55)
    Y['root'].location = (0.2, -0.45, 0.02)
    Y['root'].rotation_euler = (0, 0, R(180))
    pose_sit(Y)
    pose_phone(Y, 'you')
    Y['chest'].rotation_euler = (R(8), 0, 0)
    Y['head'].rotation_euler = (R(32), 0, 0)
    ph = bpy.data.objects['you_phone']
    ph.rotation_euler = (R(-30), 0, R(90))
    ph.location = (0.0, -0.09, -0.36)
    L.set_face(Y, 'N', 1)
    return Y


def S10():
    scene('#0B0D12')
    living_room()
    _you_on_couch()
    n = nframes('S10')
    c = cam((0.5, 1.9, 1.5), (0.2, -0.45, 0.95), lens=30)
    cam_move(c, 1, n, (0.55, 2.0, 1.55), (0.45, 1.3, 1.4), (0.2, -0.45, 0.95), (0.2, -0.45, 1.0))


def _slab_behind(appear_frame):
    P = L.slab()
    P['root'].location = (-0.55, -1.55, 0)
    P['root'].rotation_euler = (0, 0, R(180))
    pose_spotter(P)
    for o in bpy.data.objects:
        if o.name.startswith('slab'):
            if appear_frame > 1:
                o.hide_render = True
                o.keyframe_insert('hide_render', frame=1)
            o.hide_render = False
            o.keyframe_insert('hide_render', frame=max(1, appear_frame))
    return P


def S11():
    scene('#0B0D12')
    living_room()
    _you_on_couch()
    P = _slab_behind(appear_frame=7)
    L.set_face(P, 'N', 1)
    cam((1.1, -3.9, 2.4), (-0.2, -0.3, 1.25), lens=24)


def S12():
    scene('#0B0D12')
    living_room()
    _you_on_couch()
    P = _slab_behind(appear_frame=1)
    L.set_face(P, 'S', 1)
    n = nframes('S12')
    c = cam((1.1, -3.9, 2.4), (-0.2, -0.3, 1.25), lens=24)
    cam_move(c, 1, n, (1.1, -3.9, 2.4), (0.8, -3.3, 2.25), (-0.2, -0.3, 1.25), (-0.35, -0.8, 1.45))


def S13():
    scene('#0B0D12')
    living_room()
    P = L.slab()
    P['root'].location = (0, -1.2, 0)
    L.set_face(P, 'N', 1)
    L.set_face(P, 'SMILE', 6)
    L.set_face(P, 'N', 14)
    cam((0, -2.6, 1.75), (0, -1.2, 1.7), lens=40)


def render(shot, outdir, preview=False):
    globals()[shot]()
    s = bpy.context.scene
    n = nframes(shot)
    frames = [1, max(1, n // 2), n] if preview else range(1, n + 1)
    os.makedirs(os.path.join(outdir, shot), exist_ok=True)
    for f in frames:
        s.frame_set(f)
        s.render.filepath = os.path.join(outdir, shot, f'{f:04d}.png')
        bpy.ops.render.render(write_still=True)


if __name__ == '__main__':
    args = sys.argv[1:]
    out = args[0]
    preview = '--preview' in args
    shots = [a for a in args[1:] if a.startswith('S')] or list(TIMELINE)
    for sh in shots:
        render(sh, out, preview)
        print('DONE', sh, flush=True)
