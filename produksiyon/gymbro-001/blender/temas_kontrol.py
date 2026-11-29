"""Contact check: min world-space distance between two characters' meshes per frame (bbox-vertex based).
Usage: python3 temas_kontrol.py SHOT prefixA prefixB  -> prints min distance (m) and frame."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bpy, shots
import numpy as np
shot, pa, pb = sys.argv[1:4]
getattr(shots, shot)()
sc = bpy.context.scene
n = shots.nframes(shot)
def pts(prefix):
    out = []
    for o in bpy.data.objects:
        if o.type == 'MESH' and o.name.startswith(prefix) and not o.hide_render:
            m = o.matrix_world
            out += [tuple(m @ v.co) for v in o.data.vertices]
    return np.array(out)
best = (9e9, 0)
for f in range(1, n + 1):
    sc.frame_set(f)
    A, B = pts(pa), pts(pb)
    if len(A) and len(B):
        d = np.sqrt(((A[:, None, :] - B[None, :, :]) ** 2).sum(-1)).min()
        best = min(best, (d, f))
print(f'{shot} {pa}<->{pb} min vertex distance {best[0]:.3f} m at frame {best[1]}')
