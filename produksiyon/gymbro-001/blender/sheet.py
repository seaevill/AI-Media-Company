"""Character reference sheet for Slab Corrigan (+ NPC palette) — reusable series asset.

Usage: python3 sheet.py OUTDIR   -> slab_sheet.png, npc_sheet.png, slab.blend
"""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bpy  # noqa: E402
import lowpoly as L  # noqa: E402
from PIL import Image, ImageDraw, ImageEnhance, ImageFont  # noqa: E402

R = math.radians
out = sys.argv[1]
os.makedirs(out, exist_ok=True)
F = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'


def shoot(name, rot_z, cam_loc, target, lens, face='N', res=(360, 640), build=None):
    L.reset(res)
    bpy.context.scene.display.shading.background_color = (0.30, 0.32, 0.38)
    P = build() if build else L.slab()
    P['root'].rotation_euler = (0, 0, R(rot_z))
    if 'faces' in P:
        L.set_face(P, face, 1)
    c = L.camera(lens=lens)
    c.location = cam_loc
    L.look_at(c, target)
    s = bpy.context.scene
    s.frame_set(1)
    s.render.filepath = os.path.join(out, name + '.png')
    bpy.ops.render.render(write_still=True)
    im = Image.open(s.render.filepath).convert('RGB')
    return ImageEnhance.Color(ImageEnhance.Brightness(im).enhance(1.3)).enhance(1.3)


views = [('FRONT', 0), ('3/4', -35), ('SIDE', -90), ('BACK', 180)]
body = [shoot(f'v{i}', r, (0, -5.2, 1.05), (0, 0, 1.0), 60) for i, (_, r) in enumerate(views)]
faces = [shoot(f'f{f}', 0, (0, -1.5, 1.86), (0, 0, 1.84), 50, face=f, res=(240, 240)) for f in L.FACES]

W = 360 * 4
sheet = Image.new('RGB', (W, 640 + 240 + 170), (24, 26, 34))
d = ImageDraw.Draw(sheet)
f1, f2 = ImageFont.truetype(F, 22), ImageFont.truetype(F, 15)
for i, im in enumerate(body):
    sheet.paste(im, (i * 360, 60))
    d.text((i * 360 + 12, 70), views[i][0], font=f1, fill=(255, 210, 63))
d.text((12, 14), 'SLAB CORRIGAN — "Need a spot?"  ·  2004 SAVE FILE  ·  low-poly ref v1 (Blender, 0 credit)', font=f1, fill=(255, 255, 255))
labels = {'N': 'NEUTRAL', 'S': 'STERN', 'A': 'AWE', 'X': 'SHOCK', 'SMILE': 'SMILE (rare)'}
for i, (f, im) in enumerate(zip(L.FACES, faces)):
    x = 20 + i * 280
    sheet.paste(im, (x, 710))
    d.text((x, 955), labels[f], font=f2, fill=(255, 255, 255))
pal = [(k, v) for k, v in L.SLAB.items() if k not in ('skin_leg', 'arm')]
for i, (k, v) in enumerate(pal):
    x, y = 20 + (i % 9) * 156, 985 + (i // 9) * 30
    d.rectangle((x, y, x + 22, y + 22), fill=v, outline=(255, 255, 255))
    d.text((x + 28, y + 3), f'{k} {v}', font=ImageFont.truetype(F, 11), fill=(220, 220, 220))
sheet.save(os.path.join(out, 'slab_sheet.png'))

npcs = [('BUD', L.BUD), ('SCROLL', L.SCROLL), ('YOU', L.YOU)]
ims = [shoot(f'n{i}', 0, (0, -5.2, 1.05), (0, 0, 0.95), 55, build=lambda c=c, n=n: L.npc(n.lower(), c, build=0.7))
       for i, (n, c) in enumerate(npcs)]
ns = Image.new('RGB', (360 * 3, 700), (24, 26, 34))
dn = ImageDraw.Draw(ns)
for i, im in enumerate(ims):
    ns.paste(im, (i * 360, 50))
    dn.text((i * 360 + 12, 14), 'NPC: ' + npcs[i][0], font=f1, fill=(255, 210, 63))
ns.save(os.path.join(out, 'npc_sheet.png'))

# reusable rig file
L.reset()
L.slab()
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(out, 'slab.blend'))
for f in os.listdir(out):
    if f.startswith(('v', 'f', 'n')) and f.endswith('.png') and len(f) < 12:
        os.remove(os.path.join(out, f))
print('ok')
